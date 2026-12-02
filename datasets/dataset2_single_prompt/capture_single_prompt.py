import os
import sys
import json
import time
import signal
import subprocess
import argparse
import logging

import requests

logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(message)s")
log = logging.getLogger(__name__)

MODELS = ["falcon3:1b", "granite3.1-moe:1b", "deepseek-r1:1.5b",
          "tinyllama", "gemma2:2b", "qwen:1.8b"]

# localhost:11434, internal traffic interface. 
INTERFACE = "lo"


# Function that reads prompts.jsonl file and returns 
# a list with the texts of the prompts. Each line of the file 
# is a json object with a field "response".
def extract_responses_from_jsonl(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line: # ignore empty lines. 
                continue
            try:
                d = json.loads(line)
                if d.get("response") is not None:
                    out.append(d["response"])
            except json.JSONDecodeError:
                continue
    return out

# Function that starts tshark as seperate process that captures
# traffic and writes in output_file (.pcap). Tshark runs "background", 
# while prompts are send. 
def run_tshark(interface, output_file):
    cmd = f"tshark -i {interface} -w {output_file}"

    # Run subprocess Popen. 
    # os.setsid: Sets tshark to its own process group,
    # so we can stop it easy and clear. 
    return subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE, 
        stderr=subprocess.PIPE,
        shell=True, 
        preexec_fn=os.setsid,
    )

# Function to kill process of tshark with safety. 
def kill_tshark(proc, wait=2):
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
    except Exception:
        pass
    # In case there is an open tshark, kill it. 
    subprocess.run("pkill -15 -f tshark", shell=True, executable="/bin/bash")

    # Give time to write packets to disk.
    time.sleep(wait)


# Function to send one prompts to Ollama and wait for the whole response. 
# Ollama replies token-token, a small JSON piece each time (stream = True)
def send_prompt(prompt, model):
    payload = {"model": model, "prompt": prompt, "stream": True}
    full = ""
    try:
        with requests.post(
            "http://localhost:11434/api/generate", 
            json=payload, 
            stream=True,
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



def capture_one(path, model, prompt, start_settle=1.0, close_settle=2.0, kill_wait=2.0):
    proc = run_tshark(INTERFACE, path) # begin capturing.
    time.sleep(start_settle)    
    send_prompt(prompt, model) # send prompt.
    time.sleep(close_settle)      # FIN/close packets 'n connection. 
    kill_tshark(proc, kill_wait)  # stop tshark, .pcap ready. 


""" main program """
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", type=int, default=50, help="samples per model")
    args = ap.parse_args()
    N = args.n

    # load prompts. 
    prompts = extract_responses_from_jsonl("prompts.jsonl")
    assert len(prompts) >= N, f"prompts.jsonl has only {len(prompts)} prompts"

    # Main loop: For each SLM model, N samples. 
    t0 = time.time()
    for model in MODELS:
        mname = model.replace(":", "_") # clear model name to be valid in folder. 
        outdir = f"pcaps_single/slms/{mname}" # make folder of model 
        os.makedirs(outdir, exist_ok=True)

        # send N seperate prompts to N seperate pcap. 
        for i in range(N):
            path = f"{outdir}/{mname}_single_{i+1}.pcap"

            # print progress (model, sample, time in sec that passed).
            elapsed = int(time.time() - t0)
            log.info(f"[{model}] {i+1}/{N}  (elapsed {elapsed}s)")
            
            capture_one(path, model, prompts[i])   
    log.info(f"DONE. total {int(time.time()-t0)}s")

if __name__ == "__main__":
    main()