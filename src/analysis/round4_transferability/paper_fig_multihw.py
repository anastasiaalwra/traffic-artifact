"""Paper figure for Section 8.1: pairwise host transfer on the six CPU hosts (r1 + r2).

Reads results/multihw_r1/{e3_pairwise,e1_within}.csv (written by evaluate_multi_hardware.py)
and draws two 6x6 heatmaps, size (21 features) and timing (14), train host on rows, test host on
columns, prompt-disjoint. The diagonal is the within-host prompt-grouped 5-fold CV (E1),
averaged over the runs (sessions) of each host.

usage: python3 src/analysis/round4_transferability/paper_fig_multihw.py [results_dir] [out_stem]
  default: results/multihw  ->  paper/figures/multihw_transfer.pdf and figures/multihw_transfer.{pdf,png}
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import pandas as pd

RES = Path(sys.argv[1] if len(sys.argv) > 1 else "results/multihw")
OUTS = [Path("paper/figures/multihw_transfer.pdf"),
        Path("figures/multihw_transfer.pdf"), Path("figures/multihw_transfer.png")]
if len(sys.argv) > 2:
    OUTS = [Path(sys.argv[2] + ext) for ext in (".pdf", ".png")]

# Grouped by core layout: 4 cores x 2 threads, then 8 cores x 1 thread.
HOSTS = ["c6i", "c7i", "laptopA", "c6g", "c7g", "c7a"]
LABEL = {"laptopA": "A"}
PANELS = [("size21", "size (21)"), ("timing14", "timing (14)")]

# Sequential one-hue ramp (blue 100 -> 700), lightest = near zero.
RAMP = ["#cde2fb", "#b7d3f6", "#9ec5f4", "#86b6ef", "#6da7ec", "#5598e7", "#3987e5",
        "#2a78d6", "#256abf", "#1c5cab", "#184f95", "#104281", "#0d366b"]
CMAP = LinearSegmentedColormap.from_list("seq_blue", RAMP)
INK, INK_ON_DARK = "#1f1f1f", "#ffffff"

e3 = pd.read_csv(RES / "e3_pairwise.csv")
e3 = e3[e3.prompts == "disjoint"]
e1 = pd.read_csv(RES / "e1_within.csv")
e1["hw"] = e1.run.str.replace(r"_r\d+$", "", regex=True)


def matrix(fs):
    m = np.full((len(HOSTS), len(HOSTS)), np.nan)
    for i, a in enumerate(HOSTS):
        for j, b in enumerate(HOSTS):
            if a == b:
                v = e1[(e1.hw == a) & (e1.feature_set == fs)].acc_mean.mean()
            else:
                v = e3[(e3.train_hw == a) & (e3.test_hw == b) & (e3.feature_set == fs)].acc_mean
            m[i, j] = float(v) if np.isscalar(v) else float(v.iloc[0])
    return m


plt.rcParams.update({"font.family": "serif", "font.size": 7, "axes.linewidth": 0.5,
                     "pdf.fonttype": 42})
fig, axes = plt.subplots(1, 2, figsize=(3.45, 1.8), constrained_layout=True)
labels = [LABEL.get(h, h) for h in HOSTS]
for ax, (fs, title) in zip(axes, PANELS):
    m = matrix(fs)
    im = ax.imshow(m, cmap=CMAP, vmin=0, vmax=1)
    for i in range(len(HOSTS)):
        for j in range(len(HOSTS)):
            v = m[i, j]
            txt = f"{v:.2f}".lstrip("0") if v < 1 else "1.0"
            ax.text(j, i, txt, ha="center", va="center", fontsize=5.5,
                    color=INK_ON_DARK if v > 0.6 else INK)
    # 2px-style surface gap between the two core-layout groups
    ax.axhline(2.5, color="white", lw=1.5)
    ax.axvline(2.5, color="white", lw=1.5)
    ax.set_xticks(range(len(HOSTS)), labels)
    ax.set_yticks(range(len(HOSTS)), labels)
    ax.tick_params(length=0, pad=1.5, labelsize=6)
    ax.set_title(title, fontsize=7, pad=3)
    ax.set_xlabel("test host", labelpad=1.5)
    for s in ax.spines.values():
        s.set_visible(False)
axes[0].set_ylabel("train host", labelpad=1.5)
axes[1].tick_params(labelleft=False)
cb = fig.colorbar(im, ax=axes, shrink=0.8, aspect=18, pad=0.02)
cb.ax.tick_params(labelsize=6, length=2, width=0.5)
cb.outline.set_visible(False)
cb.set_label("accuracy", fontsize=6.5, labelpad=2)

for out in OUTS:
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=300)
    print("wrote", out)
