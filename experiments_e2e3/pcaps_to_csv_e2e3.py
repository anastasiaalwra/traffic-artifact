"""
pcap -> CSV for the E2/E3 captures, same columns and tshark options as
datasets/dataset3_interleaved/pcaps_to_csv_interleaved.py, except the display filter:
every server->client packet with payload (`tcp.srcport == PORT && tcp.len > 0`), because
llama-server is not on port 11434.

Usage:  python3 pcaps_to_csv_e2e3.py alias_generate      (or alias_chat, llamacpp_chat, *_smoke)
Output: csvs_<condition>/models/<model>/<same name>.csv
"""
import os, sys, subprocess
from io import StringIO
from pathlib import Path
import pandas as pd

PORT = {"alias_generate": 11434, "alias_chat": 11434, "llamacpp_chat": 8080}
FIELDS = ["frame.number", "frame.time_epoch", "tcp.srcport", "tcp.dstport", "tcp.len", "tcp.payload"]

def pcap_to_df(pcap, port):
    cmd = ["tshark", "-r", str(pcap), "-Y", f"tcp.srcport == {port} && tcp.len > 0",
           "-o", "tcp.desegment_tcp_streams:FALSE", "-o", "http.desegment_body:FALSE",
           "-o", "http.desegment_headers:FALSE", "-n", "-T", "fields"]
    for f in FIELDS: cmd += ["-e", f]
    cmd += ["-E", "header=y", "-E", "separator=,", "-E", "quote=d", "-E", "occurrence=f"]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    df = pd.read_csv(StringIO(out))
    df["payload_text"] = df["tcp.payload"].apply(
        lambda x: bytes.fromhex(str(x).replace(":", "")).decode("utf-8", errors="replace") if pd.notnull(x) else "")
    df["ipt"] = df["frame.time_epoch"].diff().fillna(0)
    return df

def main(cond):
    base = cond.replace("_smoke", "")
    src, dst = Path(f"pcaps_{cond}"), Path(f"csvs_{cond}/models")
    if not src.is_dir():
        print(f"{cond}: no folder {src}/ (capture did not run) -> skipped")
        return
    n = 0
    for model_dir in sorted(p for p in src.iterdir() if p.is_dir() and not p.name.startswith("_")):
        (dst / model_dir.name).mkdir(parents=True, exist_ok=True)
        for pcap in sorted(model_dir.glob("*.pcap")):
            df = pcap_to_df(pcap, PORT[base])
            df.to_csv(dst / model_dir.name / (pcap.stem + ".csv"), index=False)
            n += 1
            if len(df) < 5:
                print(f"  WARNING {pcap.name}: only {len(df)} packets")
    print(f"{cond}: {n} csvs -> {dst}")

if __name__ == "__main__":
    for c in sys.argv[1:]:
        main(c)
