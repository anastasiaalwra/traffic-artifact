"""
E2 + E3 capture, same design as datasets/dataset3_interleaved/capture_interleaved.py
(one prompt = one pcap, interleaved passes with rotating model order, discarded warm-up).

Conditions
  alias_generate : Ollama /api/generate, every model called through an alias of EQUAL length
                   (slm-a ... slm-f)  -> removes the model-name-length signal        (E2a)
  alias_chat     : same aliases, Ollama /api/chat (final chunk has NO "context" array)
                   -> removes the name AND the context-array signal                  (E2b)
  llamacpp_chat  : llama.cpp `llama-server`, the SAME GGUF weights Ollama uses,
                   OpenAI-style /v1/chat/completions streaming                       (E3)

Usage (from this folder, inside WSL):
  python3 capture_e2e3.py preflight                         # checks everything, creates aliases
  python3 capture_e2e3.py smoke                             # 1 prompt x 6 models x 3 conditions
  python3 capture_e2e3.py run --condition alias_generate --passes 3 --per-pass 10
"""
import os, sys, json, time, signal, shutil, hashlib, argparse, subprocess, datetime
import requests

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PROMPTS = os.path.join(REPO, "datasets/dataset3_interleaved/provenance_interleaved/prompts_used.jsonl")
MODELS = ["falcon3:1b", "granite3.1-moe:1b", "deepseek-r1:1.5b", "tinyllama", "gemma2:2b", "qwen:1.8b"]
ALIAS = {m: f"slm-{c}" for m, c in zip(MODELS, "abcdef")}     # all 5 characters long
OLLAMA = "http://localhost:11434"
LLAMA_PORT = 8080
LLAMA_SERVER = os.environ.get("LLAMA_SERVER", os.path.expanduser("~/llama.cpp/build/bin/llama-server"))
INTERFACE = "lo"
CONDITIONS = {
    "alias_generate": dict(port=11434, kind="ollama"),
    "alias_chat":     dict(port=11434, kind="ollama"),
    "llamacpp_chat":  dict(port=LLAMA_PORT, kind="llamacpp"),
}

def log(*a):
    print(datetime.datetime.now().strftime("%H:%M:%S"), *a, flush=True)

def load_prompts():
    with open(PROMPTS, encoding="utf-8") as f:
        return [json.loads(l)["prompt"] for l in f if l.strip()]

def physical_cores():
    try:
        out = subprocess.run(["lscpu", "-p=core,socket"], capture_output=True, text=True).stdout
        return len({l for l in out.splitlines() if l and not l.startswith("#")})
    except Exception:
        return max(1, (os.cpu_count() or 2) // 2)

# ------------------------------------------------------------------ Ollama helpers
def ollama_tags():
    return requests.get(f"{OLLAMA}/api/tags", timeout=10).json()["models"]

def digest_of(name, tags):
    for t in tags:
        if t["name"] in (name, name + ":latest"):
            return t["digest"]
    return None

def gguf_path(model):
    mf = subprocess.run(["ollama", "show", "--modelfile", model], capture_output=True, text=True).stdout
    for line in mf.splitlines():
        if line.startswith("FROM ") and "sha256" in line:
            return line.split(" ", 1)[1].strip()
    return None

def unload_ollama():
    for m in MODELS + list(ALIAS.values()):
        try:
            requests.post(f"{OLLAMA}/api/generate", json={"model": m, "keep_alive": 0}, timeout=30)
        except Exception:
            pass

# ------------------------------------------------------------------ requests (drain the stream)
def send(condition, model, prompt):
    """Returns the echoed model name (first chunk) so we can verify the alias lengths."""
    echoed = None
    if condition == "alias_generate":
        url, body = f"{OLLAMA}/api/generate", {"model": ALIAS[model], "prompt": prompt, "stream": True}
    elif condition == "alias_chat":
        url, body = f"{OLLAMA}/api/chat", {"model": ALIAS[model], "stream": True,
                                           "messages": [{"role": "user", "content": prompt}]}
    else:
        url, body = f"http://localhost:{LLAMA_PORT}/v1/chat/completions", {
            "stream": True, "messages": [{"role": "user", "content": prompt}]}
    try:
        with requests.post(url, json=body, stream=True, timeout=900) as r:
            r.raise_for_status()
            for line in r.iter_lines():
                if not line:
                    continue
                # Ollama sends application/x-ndjson without a charset, so requests
                # yields bytes even with decode_unicode=True -> decode explicitly.
                if isinstance(line, bytes):
                    line = line.decode("utf-8", errors="replace")
                if line.startswith("data: "):
                    line = line[6:]
                    if line.strip() == "[DONE]":
                        break
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if echoed is None:
                    echoed = obj.get("model")
                if obj.get("done") is True:
                    break
    except requests.RequestException as e:
        log(f"  request error: {e}")
    return echoed

# ------------------------------------------------------------------ llama-server lifecycle
def start_llama(model, threads, logdir):
    gguf = gguf_path(model)
    os.makedirs(logdir, exist_ok=True)
    lf = open(os.path.join(logdir, model.replace(":", "_") + ".log"), "a")
    cmd = [LLAMA_SERVER, "-m", gguf, "--port", str(LLAMA_PORT), "-t", str(threads), "-c", "4096", "--jinja"]
    proc = subprocess.Popen(cmd, stdout=lf, stderr=lf, preexec_fn=os.setsid)
    for _ in range(240):                               # up to 2 minutes to load
        time.sleep(0.5)
        try:
            if requests.get(f"http://localhost:{LLAMA_PORT}/health", timeout=2).status_code == 200:
                return proc
        except Exception:
            pass
        if proc.poll() is not None:
            break
    stop_llama(proc)
    raise RuntimeError(f"llama-server did not start for {model}; see {lf.name}")

def stop_llama(proc):
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
        proc.wait(timeout=20)
    except Exception:
        try: os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
        except Exception: pass
    time.sleep(2)

# ------------------------------------------------------------------ capture (same timing as the thesis)
def capture_one(path, condition, model, prompt, port):
    cmd = ["tshark", "-i", INTERFACE, "-f", f"tcp port {port}", "-w", path]
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, preexec_fn=os.setsid)
    time.sleep(1.0)                 # let tshark be ready
    echoed = send(condition, model, prompt)
    time.sleep(2.0)                 # catch FIN packets
    try: os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
    except Exception: pass
    try: proc.wait(timeout=5)
    except Exception: pass
    time.sleep(2.0)                 # flush pcap
    return echoed

# ------------------------------------------------------------------ provenance
def provenance(condition, outroot, threads):
    p = dict(condition=condition, date=datetime.datetime.now().isoformat(), threads=threads,
             prompts_sha256=hashlib.sha256(open(PROMPTS, "rb").read()).hexdigest(), alias=ALIAS)
    try: p["ollama_version"] = requests.get(f"{OLLAMA}/api/version", timeout=5).json()
    except Exception: pass
    try:
        tags = ollama_tags()
        p["digests"] = {m: digest_of(m, tags) for m in MODELS}
        p["alias_digests"] = {a: digest_of(a, tags) for a in ALIAS.values()}
    except Exception: pass
    if condition == "llamacpp_chat":
        p["llama_server"] = LLAMA_SERVER
        p["llama_server_version"] = subprocess.run([LLAMA_SERVER, "--version"], capture_output=True, text=True).stderr[-300:]
        p["gguf"] = {m: gguf_path(m) for m in MODELS}
    p["uname"] = " ".join(os.uname())
    with open(os.path.join(outroot, "provenance.json"), "w") as f:
        json.dump(p, f, indent=1)

# ------------------------------------------------------------------ commands
def preflight(need_llama=True):
    ok = True
    def check(cond, msg):
        nonlocal ok
        print(("  OK   " if cond else "  FAIL ") + msg); ok &= bool(cond)
    print("PREFLIGHT")
    check(shutil.which("tshark"), "tshark installed")
    check(os.path.exists(PROMPTS), f"prompts file: {PROMPTS}")
    try:
        v = requests.get(f"{OLLAMA}/api/version", timeout=5).json(); check(True, f"Ollama reachable, version {v}")
    except Exception:
        check(False, "Ollama reachable on :11434 (run `ollama serve` in another terminal)"); return False
    tags = ollama_tags()
    for m in MODELS:
        check(digest_of(m, tags), f"model present: {m}")
    # create equal-length aliases (no extra disk: same blobs)
    for m, a in ALIAS.items():
        if not digest_of(a, ollama_tags()):
            subprocess.run(["ollama", "cp", m, a], capture_output=True)
    tags = ollama_tags()
    for m, a in ALIAS.items():
        check(digest_of(a, tags) == digest_of(m, tags), f"alias {a} -> {m} (same digest)")
    # tshark permission: capture 1 second on lo
    t = "/tmp/_tshark_test.pcap"
    r = subprocess.run(["timeout", "3", "tshark", "-i", INTERFACE, "-a", "duration:1", "-w", t], capture_output=True, text=True)
    check(os.path.exists(t), "tshark can capture on lo without sudo" + ("" if os.path.exists(t) else f"  ({r.stderr.strip()[:120]})"))
    if need_llama:
        check(os.access(LLAMA_SERVER, os.X_OK), f"llama-server found: {LLAMA_SERVER}  (or set LLAMA_SERVER=...)")
        for m in MODELS:
            g = gguf_path(m)
            check(g and os.access(g, os.R_OK), f"GGUF readable for {m}: {g}")
    print(f"  INFO physical cores = {physical_cores()} (llama-server -t)")
    free = shutil.disk_usage(".").free / 1e9
    check(free > 5, f"free disk {free:.1f} GB")
    print("PREFLIGHT", "PASSED" if ok else "FAILED")
    return ok

def run(condition, passes, per_pass, tag="", threads=None):
    cfg = CONDITIONS[condition]
    threads = threads or physical_cores()
    prompts = load_prompts()
    outroot = f"pcaps_{condition}{tag}"
    os.makedirs(outroot, exist_ok=True)
    provenance(condition, outroot, threads)
    if cfg["kind"] == "llamacpp":
        unload_ollama()                                   # free RAM/CPU for llama-server
    echo_lengths = {}
    t0 = time.time()
    for p in range(passes):
        shift = p % len(MODELS)
        order = MODELS[shift:] + MODELS[:shift]
        log(f"=== {condition} PASS {p+1}/{passes} order={order}")
        for model in order:
            mname = model.replace(":", "_")
            os.makedirs(f"{outroot}/{mname}", exist_ok=True)
            proc = start_llama(model, threads, f"{outroot}/_server_logs") if cfg["kind"] == "llamacpp" else None
            try:
                send(condition, model, "warm up")         # discarded
                for j in range(per_pass):
                    idx = p * per_pass + j
                    path = f"{outroot}/{mname}/{mname}_{condition}_{idx+1}.pcap"
                    if os.path.exists(path) and os.path.getsize(path) > 0:
                        continue                          # resume support
                    log(f"[{condition}] {model} prompt {idx+1}  elapsed {int(time.time()-t0)}s")
                    e = capture_one(path, condition, model, prompts[idx], cfg["port"])
                    if e is not None:
                        echo_lengths.setdefault(model, set()).add(len(e))
            finally:
                if proc: stop_llama(proc)
            if cfg["kind"] == "ollama":
                lens = {l for s in echo_lengths.values() for l in s}
                if len(lens) > 1:
                    log(f"ABORT: echoed model names have different lengths: {echo_lengths}")
                    sys.exit(2)
    with open(f"{outroot}/echoed_name_lengths.json", "w") as f:
        json.dump({k: sorted(v) for k, v in echo_lengths.items()}, f)
    log(f"DONE {condition}: {int(time.time()-t0)}s, echoed name lengths {echo_lengths}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["preflight", "smoke", "run"])
    ap.add_argument("--condition", choices=list(CONDITIONS))
    ap.add_argument("--passes", type=int, default=3)
    ap.add_argument("--per-pass", type=int, default=10)
    ap.add_argument("--threads", type=int, default=None)
    ap.add_argument("--no-llama", action="store_true", help="skip llama.cpp checks/condition")
    a = ap.parse_args()
    if a.cmd == "preflight":
        sys.exit(0 if preflight(not a.no_llama) else 1)
    if a.cmd == "smoke":
        if not preflight(not a.no_llama): sys.exit(1)
        for c in CONDITIONS:
            if a.no_llama and c == "llamacpp_chat": continue
            run(c, 1, 1, tag="_smoke", threads=a.threads)
    else:
        run(a.condition, a.passes, a.per_pass, threads=a.threads)
