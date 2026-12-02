'''
The old capture_single_prompt.py did all 100 samples of model 1, then all 100
of model 2, and so on. So each model occupied its own contiguous time-block of
a single session. Over that time the laptop heats up, the CPU throttles,
background tasks come and go, so the token-generation rate drifts.
'''

import os
import sys
import json
import time
import signal
import subprocess
import argparse
import logging
import shlex

import requests


logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(message)s")
log = logging.getLogger(__name__)


try:
    from models.slm_models import MODELS            # preferred: single source of truth
except Exception:
    MODELS = [
        "falcon3:1b",
        "granite3.1-moe:1b",
        "deepseek-r1:1.5b",
        "tinyllama",
        "gemma2:2b",
        "qwen:1.8b",
    ]


INTERFACE = "lo"                        # loopback: all Ollama traffic passes here
OUTROOT = "pcaps_interleaved/slms"      

# Defaults reproduce the original loopback capture. The AWS network / TLS runs
# (plans/aws_network_tls.md) override them from the command line.
URL = "http://localhost:11434"          # Ollama base URL (or the TLS front end)
BPF = None                              # optional tshark capture filter, e.g. "tcp port 11434"
HTTP2 = False                           # use httpx with HTTP/2 instead of requests (HTTP/1.1)
VERIFY = True                           # TLS verification: True, False, or a CA bundle path



def extract_prompts_from_jsonl(path):
    """Read prompts.jsonl and return the list of prompt texts (field 'response')."""
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            if d.get("response") is not None:
                out.append(d["response"])
    return out


def run_tshark(interface, output_file):
    """Start tshark in its own process group so we can stop exactly this one."""
    cmd = f"tshark -i {interface} -w {output_file}"
    if BPF:
        cmd += f" -f {shlex.quote(BPF)}"
    return subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        shell=True,
        preexec_fn=os.setsid,           # own process group -> scoped kill below
    )


def kill_tshark(proc, wait=2):
    """
    Stop ONLY this tshark (its process group). No global `pkill -f tshark`, so we
    never kill an unrelated tshark the user might be running.
    """
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
    except Exception:
        pass
    try:
        proc.wait(timeout=5)
    except Exception:
        pass
    time.sleep(wait)                    # let the OS flush all packets to the .pcap


def send_prompt_http2(payload):
    """Same as send_prompt, over HTTP/2 (httpx). One new connection per prompt."""
    import httpx
    full = ""
    try:
        with httpx.Client(http2=True, verify=VERIFY, timeout=None) as client:
            with client.stream("POST", f"{URL}/api/generate", json=payload) as r:
                for line in r.iter_lines():
                    if not line:
                        continue
                    chunk = json.loads(line)
                    full += chunk.get("response", "")
                    if chunk.get("done", False):
                        break
    except httpx.HTTPError as e:
        log.error(f"  request error: {e}")
    return full


def send_prompt(prompt, model):
    """Send one prompt to Ollama and consume the full streamed response."""
    payload = {"model": model, "prompt": prompt, "stream": True}
    if HTTP2:
        return send_prompt_http2(payload)
    full = ""
    try:
        with requests.post(
            f"{URL}/api/generate",
            json=payload,
            stream=True,
            verify=VERIFY,
        ) as r:
            for line in r.iter_lines(decode_unicode=True):
                if not line:
                    continue
                chunk = json.loads(line)
                full += chunk.get("response", "")
                if chunk.get("done", False):
                    break
    except requests.RequestException as e:
        log.error(f"  request error: {e}")
    return full


def warmup(model):
    """
    Load the model into memory before the real captures, so the first captured
    sample after a model switch is not polluted by the one-off cold-load cost.
    This generation is NOT captured.
    """
    send_prompt("warm up", model)


def capture_one(path, model, prompt,
                start_settle=1.0, close_settle=2.0, kill_wait=2.0):
    """Capture exactly one prompt/response into one .pcap (= one sample)."""
    proc = run_tshark(INTERFACE, path)
    time.sleep(start_settle)            # let tshark be ready
    send_prompt(prompt, model)          # the traffic we care about
    time.sleep(close_settle)            # catch the closing (FIN) packets
    kill_tshark(proc, kill_wait)        # stop -> .pcap is complete



def main():
    global URL, INTERFACE, BPF, HTTP2, VERIFY
    ap = argparse.ArgumentParser()
    ap.add_argument("--passes", type=int, default=5, help="number of interleaved passes")
    ap.add_argument("--per-pass", type=int, default=20, help="samples per model per pass")
    ap.add_argument("--url", default=URL, help="Ollama base URL (default: %(default)s)")
    ap.add_argument("--iface", default=INTERFACE, help="capture interface (default: %(default)s)")
    ap.add_argument("--bpf", default=BPF, help='tshark capture filter, e.g. "tcp port 443"')
    ap.add_argument("--http2", action="store_true", help="send requests over HTTP/2 (needs httpx[http2])")
    ap.add_argument("--insecure", action="store_true", help="do not verify the TLS certificate")
    ap.add_argument("--cacert", help="CA bundle to verify the TLS certificate")
    args = ap.parse_args()

    URL, INTERFACE, BPF, HTTP2 = args.url.rstrip("/"), args.iface, args.bpf, args.http2
    VERIFY = False if args.insecure else (args.cacert or True)

    # Record the capture settings next to the pcaps (outside slms/, so the converter ignores it).
    os.makedirs(OUTROOT, exist_ok=True)
    with open(os.path.join(os.path.dirname(OUTROOT), "capture_config.json"), "w") as f:
        json.dump({"passes": args.passes, "per_pass": args.per_pass, "url": URL,
                   "iface": INTERFACE, "bpf": BPF, "http2": HTTP2, "verify": VERIFY,
                   "models": MODELS}, f, indent=2)

    passes = args.passes
    per_pass = args.per_pass
    total_per_model = passes * per_pass          # e.g. 5 x 20 = 100

    prompts = extract_prompts_from_jsonl("prompts.jsonl")
    assert len(prompts) >= total_per_model, \
        f"need {total_per_model} prompts, prompts.jsonl has {len(prompts)}"

    t0 = time.time()

    for p in range(passes):
        # Rotate the model order each pass so no model is always first or last.
        shift = p % len(MODELS)
        order = MODELS[shift:] + MODELS[:shift]
        log.info(f"=== PASS {p + 1}/{passes}   order = {order} ===")

        for model in order:
            mname = model.replace(":", "_")        
            outdir = f"{OUTROOT}/{mname}"
            os.makedirs(outdir, exist_ok=True)

            # cold-load absorption: load the model once 
            log.info(f"[{model}] warm-up (discarded)")
            warmup(model)

            for j in range(per_pass):
                # Prompt index is stable across models -> enables prompt-grouped split.
                prompt_idx = p * per_pass + j       # 0-based
                path = f"{outdir}/{mname}_single_{prompt_idx + 1}.pcap"

                elapsed = int(time.time() - t0)
                log.info(f"[{model}] pass {p + 1} sample {j + 1}/{per_pass} "
                         f"(prompt {prompt_idx + 1})  elapsed {elapsed}s")

                capture_one(path, model, prompts[prompt_idx])

    log.info(f"DONE. total {int(time.time() - t0)}s   "
             f"({total_per_model} samples x {len(MODELS)} models)")


if __name__ == "__main__":
    main()
