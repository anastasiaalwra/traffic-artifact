"""
Tests whether inter-packet times (IPTs) look like a Poisson process.
If token emission were Poisson, IPTs would be EXPONENTIALLY distributed
with coefficient of variation CV = std/mean = 1. Token streaming is
near-constant-rate, so we expect CV < 1 (sub-Poissonian / more regular).

This produces a 2x3 panel: per model, the empirical IPT density with the
fitted exponential (same mean) overlaid, annotated with CV and a
Kolmogorov-Smirnov distance. Decide AFTER looking whether it earns a
place in the thesis (it is worth including only if the deviation from
exponential is clear and consistent).

Run from the repo root:
    python3 ipt_poisson_check.py csvs_interleaved/models

Output:
    figures/ipt_poisson.pdf  (+ .png preview)
"""

import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "axes.titlesize": 16,
    "axes.labelsize": 15,
    "xtick.labelsize": 13,
    "ytick.labelsize": 13,
    "legend.fontsize": 13,
    "figure.titlesize": 15,
})

COLORS = {
    "granite3.1-moe_1b": "#E69F00", "tinyllama": "#56B4E9",
    "deepseek-r1_1.5b": "#009E73", "qwen_1.8b": "#CC79A7",
    "falcon3_1b": "#0072B2", "gemma2_2b": "#D55E00",
}


def ks_distance(sample, mean):
    """KS distance between empirical IPTs and an exponential(mean) CDF."""
    x = np.sort(sample)
    emp = np.arange(1, len(x) + 1) / len(x)
    theo = 1.0 - np.exp(-x / mean)          # exponential CDF
    return np.max(np.abs(emp - theo))


def load_ipts(root):
    data = {}
    for m in sorted(os.listdir(root)):
        d = Path(root) / m
        if not d.is_dir():
            continue
        allipt = []
        for c in d.glob("*.csv"):
            df = pd.read_csv(c)
            df.columns = df.columns.str.strip()
            ip = df["ipt"].dropna().values
            ip = ip[ip > 0]
            allipt.extend(ip.tolist())
        if allipt:
            data[m] = np.array(allipt)
    return data


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "csvs_interleaved/models"
    os.makedirs("figures", exist_ok=True)

    data = load_ipts(root)
    if not data:
        print(f"No data under {root}")
        return

    models = sorted(data.keys(), key=lambda m: data[m].mean())
    fig, axes = plt.subplots(2, 3, figsize=(14, 8))
    axes = axes.ravel()

    print(f"{'model':20s} {'mean(s)':>9s} {'CV':>6s} {'KS':>6s}")
    for ax, m in zip(axes, models):
        ip = data[m]
        mean = ip.mean()
        cv = ip.std() / mean if mean > 0 else 0
        ks = ks_distance(ip, mean)
        print(f"{m:20s} {mean:9.4f} {cv:6.2f} {ks:6.2f}")

        hi = np.percentile(ip, 99)
        xs = np.linspace(0, hi, 200)
        ax.hist(ip, bins=60, range=(0, hi), density=True,
                color=COLORS.get(m, "#888"), alpha=0.6, label="empirical")
        ax.plot(xs, (1.0 / mean) * np.exp(-xs / mean), "k--", linewidth=1.8,
                label="exponential (Poisson)")
        ax.set_title(f"{m.split('_')[0]}\nCV={cv:.2f}, KS={ks:.2f}", fontstyle="italic", fontsize=9)  # tag without size suffix
        ax.set_xlabel("inter-packet time (s)", fontsize=8)
        ax.set_ylabel("density", fontsize=8)
        ax.legend(fontsize=7)

    fig.suptitle("IPT vs exponential (Poisson) fit per model  "
                 "(CV=1 would mean Poisson; CV<1 means more regular)",
                 fontstyle="italic")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig("figures/ipt_poisson.pdf", bbox_inches="tight")
    fig.savefig("figures/ipt_poisson.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print("\nRule of thumb: CV well below 1 and a visible mismatch with the")
    print("dashed exponential => token streaming is sub-Poissonian (regular).")
    print("saved: figures/ipt_poisson.pdf (+ .png)")


if __name__ == "__main__":
    main()
