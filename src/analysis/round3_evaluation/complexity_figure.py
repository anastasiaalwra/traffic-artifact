import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.preprocessing import LabelEncoder

# match the Section-5 figure 
plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "axes.titlesize": 15,
    "axes.labelsize": 14,
    "xtick.labelsize": 12,
    "ytick.labelsize": 12,
    "legend.fontsize": 12,
})



def load(path):
    """Read capinfos CSV -> rows of (model, packet_count, duration, pps)."""
    rows = []
    for line in open(path):
        p = line.rstrip("\n").split(",")
        if p[0] == "File name" or len(p) < 5:
            continue
        try:
            n, d = float(p[1]), float(p[4])
        except ValueError:
            continue
        if d <= 0:
            continue
        rows.append((p[0].split("/")[2], n, d, n / d))
    return rows


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else \
        "provenance_interleaved/capinfos_pcaps_interleaved.csv"
    os.makedirs("figures", exist_ok=True)

    rows = load(path)
    models = sorted(set(r[0] for r in rows))
    X = np.array([[r[1], r[2], r[3]] for r in rows])     # 3 metadata features
    y = LabelEncoder().fit(models).transform([r[0] for r in rows])
    cv = StratifiedKFold(5, shuffle=True, random_state=42)

    depths = [1, 2, 3, 4, 5, 6, 8, 10]
    accs = [cross_val_score(DecisionTreeClassifier(max_depth=dp, random_state=42),
                            X, y, cv=cv).mean() for dp in depths]
    rf_acc = cross_val_score(
        RandomForestClassifier(200, max_depth=10, random_state=42, n_jobs=-1),
        X, y, cv=cv).mean()

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(depths, accs, "o-", color="#1f3864", linewidth=2,
            label="single decision tree")
    ax.axhline(rf_acc, color="#c0392b", linestyle="--", linewidth=2,
               label=f"Random Forest = {rf_acc:.3f}")
    ax.axhline(1 / len(models), color="gray", linestyle=":",
               label=f"chance = {1/len(models):.3f}")
    ax.annotate("depth-3 (interpretability floor)", xy=(3, accs[2]),
                xytext=(4.5, accs[2] - 0.12),
                arrowprops=dict(arrowstyle="->"), fontsize=9)
    ax.annotate("plateau: more depth stops helping", xy=(10, accs[-1]),
                xytext=(5.5, accs[-1] - 0.20),
                arrowprops=dict(arrowstyle="->"), fontsize=9)
    ax.set_xlabel("decision tree max depth")
    ax.set_ylabel("5-fold CV accuracy")
    ax.set_title("Complexity curve: three metadata features", fontstyle="italic")
    ax.set_ylim(0, 1.02)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig("figures/fig2_tree_depth_complexity.pdf", bbox_inches="tight")
    fig.savefig("figures/fig2_tree_depth_complexity.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    print("depth sweep:")
    for dp, a in zip(depths, accs):
        print(f"  depth={dp:>2}  acc={a:.3f}")
    print(f"  RF(200) acc={rf_acc:.3f}")
    print("saved: figures/fig2_tree_depth_complexity.pdf (+ .png)")


if __name__ == "__main__":
    main()
