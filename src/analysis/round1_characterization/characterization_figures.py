"""
Outputs (into ./figures/):
    figures/mean_packet_count_per_model.png   (verbosity)
    figures/packets_per_second.png            (token generation rate)
    figures/ipt_cdf.png                       (inter-packet time CDF)


"""

import os
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "axes.titlesize": 15,
    "axes.labelsize": 14,
    "xtick.labelsize": 12,
    "ytick.labelsize": 12,
    "legend.fontsize": 12,
})


MIN_DURATION = 1.0

COLORS = {
    "granite3.1-moe_1b": "#E69F00",   # orange
    "tinyllama":         "#56B4E9",   # sky blue
    "deepseek-r1_1.5b":  "#009E73",   # green
    "qwen_1.8b":         "#CC79A7",   # pink
    "falcon3_1b":        "#0072B2",   # blue
    "gemma2_2b":         "#D55E00",   # vermillion
}
DEFAULT_COLOR = "#888888"


def nice(name):
    """Axis/legend label: the Ollama tag without its size suffix (gemma2_2b -> gemma2)."""
    return name.split("_")[0]


def load(root):
    """
    For every CSV under root/<model>/*.csv collect:
      verbosity (row count), token rate (rows/duration), and the IPT list.
    Returns dict: model -> {"verbosity":[...], "rate":[...], "ipt":[...]}
    """
    data = {}
    for m in sorted(os.listdir(root)):
        d = Path(root) / m
        if not d.is_dir():
            continue
        v, r, allipt = [], [], []
        for c in d.glob("*.csv"):
            import pandas as pd
            df = pd.read_csv(c)
            df.columns = df.columns.str.strip()
            n = len(df)
            if n < 2:
                continue
            tm = df["frame.time_epoch"].dropna().values
            dur = (tm.max() - tm.min()) if len(tm) > 1 else 0
            if dur < MIN_DURATION:          # skip degenerate/broken captures
                continue
            v.append(n)
            r.append(n / dur)
            ip = df["ipt"].dropna().values
            ip = ip[ip > 0]           # drop the leading 0 gap
            allipt.extend(ip.tolist())
        if v:
            data[m] = {"verbosity": np.array(v),
                       "rate": np.array(r),
                       "ipt": np.array(allipt)}
    return data


def col(m):
    return COLORS.get(m, DEFAULT_COLOR)


def save(fig, outdir, stem):
    """Save both a vector PDF (for the thesis) and a PNG (for preview)."""
    fig.savefig(Path(outdir) / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(Path(outdir) / f"{stem}.png", dpi=200, bbox_inches="tight")


def fig_verbosity(data, order, outdir):
    series = [data[m]["verbosity"] for m in order]
    fig, ax = plt.subplots(figsize=(9, 5))
    bp = ax.boxplot(series, showfliers=False,
                    patch_artist=True, widths=0.55,
                    tick_labels=[nice(m) for m in order])
    for patch, m in zip(bp["boxes"], order):
        patch.set_facecolor(col(m))
        patch.set_alpha(0.75)
    for median in bp["medians"]:
        median.set_color("black")
    ax.set_ylim(bottom=0)
    ax.set_ylabel("response packets  (= tokens / response)")
    ax.set_title("Verbosity per model (interleaved)", fontstyle="italic")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    fig.tight_layout()
    save(fig, outdir, "mean_packet_count_per_model")
    plt.close(fig)


def fig_rate(data, order, outdir):
    series = [data[m]["rate"] for m in order]
    fig, ax = plt.subplots(figsize=(9, 5))
    bp = ax.boxplot(series, orientation="vertical", showfliers=False,
                    patch_artist=True, widths=0.55,
                    tick_labels=[nice(m) for m in order])
    for patch, m in zip(bp["boxes"], order):
        patch.set_facecolor(col(m))
        patch.set_alpha(0.75)
    for median in bp["medians"]:
        median.set_color("black")
    allr = np.concatenate([data[m]["rate"] for m in order])
    ax.set_ylim(0, np.percentile(allr, 99) * 1.1)
    ax.set_ylabel("packets/sec  (= token generation rate)")
    ax.set_title("Token generation rate per model (interleaved)", fontstyle="italic")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    fig.tight_layout()
    save(fig, outdir, "packets_per_second")
    plt.close(fig)


def fig_ipt_cdf(data, order, outdir):
    fig, ax = plt.subplots(figsize=(9, 5))
    for m in order:
        ip = np.sort(data[m]["ipt"])
        if len(ip) == 0:
            continue
        cdf = np.arange(1, len(ip) + 1) / len(ip)
        ax.plot(ip, cdf, label=nice(m), color=col(m), linewidth=2)
    ax.set_xlabel("inter-packet time (s)")
    ax.set_ylabel("cumulative probability")
    ax.set_title("Inter-packet time CDF per model (interleaved)", fontstyle="italic")
    ax.set_xlim(0, np.percentile(np.concatenate([data[m]["ipt"] for m in order]), 99))
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    save(fig, outdir, "ipt_cdf")
    plt.close(fig)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "csvs_interleaved/models"
    outdir = "figures"
    os.makedirs(outdir, exist_ok=True)

    data = load(root)
    if not data:
        print(f"No data under {root}")
        return

    # order models by MEDIAN token rate (robust to the degenerate captures)
    order = sorted(data.keys(), key=lambda m: np.median(data[m]["rate"]))

    fig_verbosity(data, order, outdir)
    fig_rate(data, order, outdir)
    fig_ipt_cdf(data, order, outdir)

   
    print("\n=== PASTE THESE INTO SECTION 5 (interleaved) ===\n")
    print(f"{'model':20s} {'mean verb.':>11s} {'median rate':>12s} "
          f"{'mean rate':>10s} {'n':>5s} {'>200 pkt/s':>11s}")
    for m in order:
        rate = data[m]["rate"]
        n_out = int((rate > 200).sum())      # count of degenerate captures left
        print(f"{m:20s} {data[m]['verbosity'].mean():11.0f} "
              f"{np.median(rate):12.1f} {rate.mean():10.1f} "
              f"{len(rate):5d} {n_out:11d}")
    most = max(order, key=lambda m: data[m]["verbosity"].mean())
    least = min(order, key=lambda m: data[m]["verbosity"].mean())
    print(f"\nmost verbose : {most} (~{data[most]['verbosity'].mean():.0f} pkts/response)")
    print(f"least verbose: {least} (~{data[least]['verbosity'].mean():.0f} pkts/response)")
    print("\nQuote the MEDIAN rate column in the text. If '>200 pkt/s' is not 0 "
          "for some model, those few captures are degenerate (near-zero duration).")
    print("\nsaved PDF+PNG: figures/mean_packet_count_per_model, "
          "figures/packets_per_second, figures/ipt_cdf")


if __name__ == "__main__":
    main()
