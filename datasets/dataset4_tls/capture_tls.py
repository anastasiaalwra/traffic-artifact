"""
Capture the encrypted traffic of each SLM through a TLS reverse proxy,
to test whether the fingerprint survives TLS.

Prerequisities:
  1. Ollama running on 127.0.0.1:11434
  2. socat TLS proxy running on :8443  -> forwards to 11434
       socat OPENSSL-LISTEN:8443,reuseaddr,fork,cert=tls/cert.pem,key=tls/key.pem,verify=0 TCP:127.0.0.1:11434
"""

import os
import sys
import time
import json
import signal
import subprocess
from pathlib import Path

import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

try:
    from models import MODELS
except Exception:
    MODELS = ["falcon3:1b", "gemma2:2b", "qwen:1.8b", "tinyllama",
              "granite3.1-moe:1b", "deepseek-r1:1.5b"]

URL        = "https://localhost:8443/api/generate"
IFACE      = "lo"                 # loopback
CAP_FILTER = "tcp port 8443"      # BPF capture filter -> only TLS traffic
N          = int(sys.argv[1]) if len(sys.argv) > 1 else 25   # samples/model
PROMPTS    = "prompts.jsonl"
OUTROOT    = Path("pcaps_tls/slms")
START_SETTLE = 1.0                # let tshark start before the request
CLOSE_SETTLE = 1.0                # let last packets arrive before stop


def load_prompts(path, k):
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                out.append(obj.get("prompt") or obj.get("text") or str(obj))
            except json.JSONDecodeError:
                out.append(line)
            if len(out) >= k:
                break
    return out


def model_dir(m):
    safe = m.replace(":", "_").replace("/", "_")
    d = OUTROOT / safe
    d.mkdir(parents=True, exist_ok=True)
    return d, safe


def one_request(model, prompt):
    """Send one streaming request over TLS and drain the whole response."""
    r = requests.post(URL, json={"model": model, "prompt": prompt, "stream": True},
                      stream=True, verify=False, timeout=600)
    for _ in r.iter_lines():      # drain until the stream ends
        pass
    r.close()


def capture(model, prompt, pcap_path):
    """Start tshark, send the request, stop tshark. pcap = this response only."""
    proc = subprocess.Popen(
        ["tshark", "-i", IFACE, "-f", CAP_FILTER, "-w", str(pcap_path), "-q"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        time.sleep(START_SETTLE)          # tshark must be live before traffic
        one_request(model, prompt)
        time.sleep(CLOSE_SETTLE)          # let trailing packets land
    finally:
        proc.send_signal(signal.SIGINT)   # stop THIS tshark only
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()


def main():
    prompts = load_prompts(PROMPTS, N)
    if len(prompts) < N:
        print(f"Only {len(prompts)} prompts available (<{N}).")
    OUTROOT.mkdir(parents=True, exist_ok=True)

    # warm-up: load each model into memory once (not captured)
    print("warm-up ...")
    for m in MODELS:
        try:
            one_request(m, "hello")
        except Exception as e:
            print(f"  warm-up failed for {m}: {e}")

    t0 = time.time()
    # interleaved order: rotate the model order each sample index
    for i in range(len(prompts)):
        order = MODELS[i % len(MODELS):] + MODELS[:i % len(MODELS)]
        for m in order:
            d, safe = model_dir(m)
            pcap = d / f"{safe}_tls_{i+1}.pcap"
            capture(m, prompts[i], pcap)
        done = (i + 1) * len(MODELS)
        print(f"  sample {i+1}/{len(prompts)}  ({done} pcaps)  "
              f"elapsed {time.time()-t0:.0f}s")

    print(f"\nDONE. pcaps in {OUTROOT}  (total ~{len(prompts)*len(MODELS)})")


if __name__ == "__main__":
    main()