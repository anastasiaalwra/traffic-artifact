import os
import sys
from pathlib import Path
import pandas as pd


def scan(root, with_payload):
    """Read only the needed column(s); return per-model counters."""
    out = {}  # model -> dict(tokens, commas, resp_total, resp_empty)
    if not os.path.isdir(root):
        print(f"  WARNING: not found: {root}")
        return out

    for model in sorted(os.listdir(root)):
        d = Path(root) / model
        if not d.is_dir():
            continue
        c = {"tokens": 0, "commas": 0, "resp_total": 0, "resp_empty": 0}
        files = sorted(d.glob("*.csv"))
        for i, csv in enumerate(files, 1):
            cols = ["token"] + (["payload_text"] if with_payload else [])
            try:
                df = pd.read_csv(csv, usecols=lambda x: x.strip() in cols)
            except Exception as e:
                print(f"    skip {csv.name}: {e}")
                continue
            df.columns = df.columns.str.strip()

            if "token" in df.columns:
                tk = df["token"].dropna().astype(str)
                c["tokens"] += len(tk)
                c["commas"] += int((tk == ",").sum())

            if with_payload and "payload_text" in df.columns:
                for s in df["payload_text"].dropna().astype(str):
                    c["resp_total"] += s.count('"response":')
                    c["resp_empty"] += s.count('"response":""')

            if i % 50 == 0:
                print(f"    {model}: {i}/{len(files)} files", flush=True)
        out[model] = c
        print(f"  done {model}: tokens={c['tokens']} commas={c['commas']}", flush=True)
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    with_payload = "--payload" in sys.argv
    old_root = args[0] if len(args) > 0 else "csvs/models"
    new_root = args[1] if len(args) > 1 else "csvs_interleaved/models"

    print("Scanning BEFORE (old):", old_root)
    before = scan(old_root, with_payload)
    print("Scanning AFTER  (new):", new_root)
    after = scan(new_root, with_payload)

    print("\n Comma-token rate per model")
    hdr = f"{'model':20s} {'BEFORE %':>9s} {'AFTER %':>9s}"
    if with_payload:
        hdr += f" {'empty-resp% (old)':>18s}"
    print(hdr)
    for m in sorted(set(before) | set(after)):
        b = before.get(m, {"tokens": 0, "commas": 0, "resp_total": 0, "resp_empty": 0})
        a = after.get(m, {"tokens": 0, "commas": 0})
        bp = 100 * b["commas"] / max(b["tokens"], 1)
        ap = 100 * a["commas"] / max(a["tokens"], 1)
        line = f"{m:20s} {bp:9.1f} {ap:9.1f}"
        if with_payload:
            ep = 100 * b["resp_empty"] / max(b["resp_total"], 1)
            line += f" {ep:18.1f}"
        print(line)

    print("\n  BEFORE -> old parser |  AFTER -> new parser ")


if __name__ == "__main__":
    main()
