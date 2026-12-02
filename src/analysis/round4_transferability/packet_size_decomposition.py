'''
Given the pcaps that we collected, in Wireshark in the TCP layer, we spotted
that the bytes of every packet field are the same except the ones that contain
the model name. We want to show that the skeleton of each packet size is 
byte-identical, the timestamp is steady, the response/token field is the lowest
of all and the model name changes based on which SLM is.  
'''

import os, sys, json
from pathlib import Path
from collections import Counter
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "axes.titlesize": 15,
    "axes.labelsize": 14,
    "xtick.labelsize": 12,
    "ytick.labelsize": 12,
    "legend.fontsize": 12,
})




C_SKELETON   = "#5F26D9"   
C_CREATEDAT  = "#D92647"  
C_NAME       = "#A0D926"  
C_RESPONSE   = "#26D9B8"   


def iter_objs(text):
    dec = json.JSONDecoder(); i, n = 0, len(text)
    while i < n:
        j = text.find('{', i)
        if j == -1: break
        try:
            obj, end = dec.raw_decode(text, j)
            if isinstance(obj, dict): yield obj, text[j:end]
            i = end
        except json.JSONDecodeError:
            i = j + 1

def blen(s): return len(str(s).encode("utf-8")) # compute string size in bytes and return as dict.

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "csvs_interleaved/models"
    models = sorted(x for x in os.listdir(root) if (Path(root)/x).is_dir())
    templates = Counter()          # distinct skeletons across all packets
    rows = []
    for m in models:
        nm, ca, rp, sk = [], [], [], []
        for c in (Path(root)/m).glob("*.csv"):
            df = pd.read_csv(c); df.columns = df.columns.str.strip()
            if "payload_text" not in df.columns: continue
            for s in df["payload_text"].dropna().astype(str):
                for obj, orig in iter_objs(s):
                    if "model" not in obj: continue
                    mv = obj.get("model",""); cv = obj.get("created_at",""); rv = obj.get("response","")
                    nm.append(blen(mv)); ca.append(blen(cv)); rv_b = blen(rv); rp.append(rv_b)
                    sk.append(blen(orig) - blen(mv) - blen(cv) - rv_b)   
                    # make a template to see if the structure stays the same. 
                    tmpl = json.dumps({k: ("" if isinstance(v, str) else v) for k, v in obj.items()}, ensure_ascii=False)
                    templates[tmpl] += 1 # write it in Counter
        if nm:
            rows.append((m, int(np.median(nm)), int(np.median(ca)),
                         int(np.median(rp)), int(np.median(sk))))

    print(f"{'model':20s} {'name':>5s} {'created_at':>10s} {'response':>9s} {'skeleton':>9s}")
    for m, n, cc, r, s in rows:
        print(f"{m:20s} {n:5d} {cc:10d} {r:9d} {s:9d}")
    print(f"\nDifferent skeletons of all packets: {len(templates)}")
    for t, cnt in templates.most_common(4):
        print(f"  ({cnt:6d})x  {t[:90]}")

    
    # stacked bar
    os.makedirs("figures", exist_ok=True)
    labels = [r[0] for r in rows]; x = np.arange(len(labels))
    sk = [r[4] for r in rows]; cc = [r[2] for r in rows]
    nn = [r[1] for r in rows]; rr = [r[3] for r in rows]

    b = np.array(sk, dtype=float)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(x, sk, label="skeleton (keys+punct.)", color=C_SKELETON)
    ax.bar(x, cc, bottom=b, label="created_at (timestamp)", color=C_CREATEDAT); b += np.array(cc)
    ax.bar(x, nn, bottom=b, label="model name", color=C_NAME); b += np.array(nn)
    ax.bar(x, rr, bottom=b, label="response (token)", color=C_RESPONSE)
    ax.set_xticks(x); ax.set_xticklabels([l.split("_")[0] for l in labels])  # tag without size suffix
    ax.set_ylabel("median bytes per JSON chunk")
    ax.set_title("Packet byte decomposition", fontstyle="italic")
    ax.legend(loc="lower left", framealpha=0.9)
    fig.tight_layout()
    fig.savefig("figures/packet_size_decomposition.pdf", bbox_inches="tight")
    fig.savefig("figures/packet_size_decomposition.png", dpi=200, bbox_inches="tight")
    print("\nsaved: figures/packet_size_decomposition.pdf (+ .png)")


if __name__ == "__main__":
    main()