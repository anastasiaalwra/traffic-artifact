import os, re, sys
from pathlib import Path
from collections import Counter

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

ROOT   = sys.argv[1] if len(sys.argv) > 1 else "csvs/models"
OUTDIR = sys.argv[2] if len(sys.argv) > 2 else "."
os.makedirs(OUTDIR, exist_ok=True)

SPECIAL = re.compile(r'(\\.|[\s]|[^\w])')


def readable(tok):
    return {" ": "[space]", "\n": "[newline]", "\t": "[tab]"}.get(tok, f"[{tok}]")


def dominant_token(tokens, exclude_special=True):
    kept = []
    for t in tokens:
        if t is None:
            continue
        t = str(t)
        if exclude_special and SPECIAL.search(t):
            continue
        kept.append(t)
    if not kept:
        return None, 0.0
    tok, cnt = Counter(kept).most_common(1)[0]
    return tok, 100.0 * cnt / len(kept)


def collect(root):
    """One pass per model: raw tokens + comma / empty-response counters."""
    data = {}
    for m in sorted(os.listdir(root)):
        d = Path(root) / m
        if not d.is_dir():
            continue
        toks, comma, total, empty, resp = [], 0, 0, 0, 0
        for csv in d.glob("*.csv"):
            df = pd.read_csv(csv)
            df.columns = df.columns.str.strip()
            if "token" in df.columns:
                vals = df["token"].dropna().astype(str).values
                toks.extend(vals)
                total += len(vals)
                comma += int(sum(1 for t in vals if t == ","))
            if "payload_text" in df.columns:
                for s in df["payload_text"].dropna().astype(str).values:
                    resp  += s.count('"response":')
                    empty += s.count('"response":""')
        if not toks and not resp:
            continue
        data[m] = {"tokens": toks, "comma": comma, "total": total,
                   "empty": empty, "resp": resp}
    return data


def plot_dominant(data, exclude_special, title):
    rows = []
    for m, d in data.items():
        t, p = dominant_token(d["tokens"], exclude_special)
        if t is not None:
            rows.append((m, t, p))
    if not rows:
        print(f"  no data for: {title}")
        return
    models = [r[0] for r in rows]; toks = [r[1] for r in rows]; pcts = [r[2] for r in rows]

    plt.figure(figsize=(12, 6))
    bars = plt.bar(models, pcts)
    plt.ylabel("Occurrence percentage")
    plt.title(title)
    plt.gca().yaxis.set_major_formatter(mtick.PercentFormatter())
    plt.xticks(rotation=45, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    ymax = max(pcts)
    plt.ylim(0, ymax * 1.25)
    for b, t in zip(bars, toks):
        plt.text(b.get_x() + b.get_width() / 2, b.get_height() + ymax * 0.02,
                 readable(t), ha="center", va="bottom", fontsize=10)
    plt.tight_layout()
    path = os.path.join(OUTDIR, f"{title}.png")
    plt.savefig(path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"  saved -> {path}")


def plot_parser_evidence(data):
    models = list(data.keys())
    empty_pct = [100 * data[m]["empty"] / data[m]["resp"]  if data[m]["resp"]  else 0.0 for m in models]
    comma_pct = [100 * data[m]["comma"] / data[m]["total"] if data[m]["total"] else 0.0 for m in models]

    x, w = np.arange(len(models)), 0.38
    plt.figure(figsize=(10, 5))
    plt.bar(x - w/2, empty_pct, width=w, label='empty "response" packets (root cause)')
    plt.bar(x + w/2, comma_pct, width=w, label="comma tokens after fix")
    plt.xticks(x, models, rotation=45, ha="right")
    plt.ylabel("Percentage (%)")
    plt.title("Parser fix evidence: empty responses vs comma tokens")
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    path = os.path.join(OUTDIR, "parser_evidence.png")
    plt.savefig(path, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"  saved -> {path}")

    print(f"\n{'model':22s} {'empty-resp %':>14s} {'comma-token %':>14s}")
    for m, e, c in zip(models, empty_pct, comma_pct):
        print(f"{m:22s} {e:14.1f} {c:14.2f}")


def main():
    data = collect(ROOT)
    if not data:
        print("No data in", ROOT)
        return
    print("Dominant token per model (excl. special characters):")
    for m, d in data.items():
        t, p = dominant_token(d["tokens"], True)
        print(f"  {m:22s} {readable(t):12s} {p:5.1f}%")
    plot_dominant(data, False, "dominant_token_incl_special")
    plot_dominant(data, True,  "dominant_token_excl_special")
    plot_parser_evidence(data)


if __name__ == "__main__":
    main()