import os
import sys
import subprocess
from pathlib import Path

# usage: pcaps_to_csv_tls.py [PCAP_ROOT] [--port PORT]
#   PORT = server side of the TLS front end: 8443 for the socat proxy (default),
#   443 for the AWS nginx / Caddy runs (plans/aws_network_tls.md).
_args = sys.argv[1:]
SRCPORT = "8443"
if "--port" in _args:
    _i = _args.index("--port")
    SRCPORT = _args[_i + 1]
    del _args[_i:_i + 2]
IN_ROOT  = Path(_args[0]) if _args else Path("pcaps_tls/slms")
OUT_ROOT = Path("csvs_tls/models")


def extract(pcap):
    """Return list of (time_epoch, tcp_len) for response payload packets."""
    cmd = [
        "tshark", "-r", str(pcap),
        "-Y", f"tcp.srcport=={SRCPORT} && tcp.len>0",
        "-T", "fields", "-e", "frame.time_epoch", "-e", "tcp.len",
        "-E", "separator=,",
    ]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    rows = []
    for line in out.splitlines():
        line = line.strip()
        if not line or "," not in line:
            continue
        t, n = line.split(",", 1)
        try:
            rows.append((float(t), int(n)))
        except ValueError:
            continue
    return rows


def main():
    if not IN_ROOT.is_dir():
        print(f"Not found: {IN_ROOT}")
        return
    total, empty = 0, 0
    for mdir in sorted(IN_ROOT.iterdir()):
        if not mdir.is_dir():
            continue
        outdir = OUT_ROOT / mdir.name
        outdir.mkdir(parents=True, exist_ok=True)
        for pcap in sorted(mdir.glob("*.pcap")):
            rows = extract(pcap)
            total += 1
            if not rows:
                empty += 1
                print(f"  !! EMPTY: {pcap.name}")
                continue
            t0 = rows[0][0]
            out = outdir / (pcap.stem + ".csv")
            with open(out, "w") as f:
                f.write("frame.time_epoch,tcp.len,ipt\n")
                prev = None
                for t, n in rows:
                    ipt = 0.0 if prev is None else (t - prev)
                    f.write(f"{t:.9f},{n},{ipt:.9f}\n")
                    prev = t
    print(f"\ndone. {total} pcaps -> csvs_tls/models  (empty: {empty})")


if __name__ == "__main__":
    main()
