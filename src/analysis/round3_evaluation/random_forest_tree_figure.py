import os
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.preprocessing import LabelEncoder

plt.rcParams.update({"font.family": "serif"})

GROUPS = ["packet_length", "token_size", "token_size_cleaned", "ipts", "packets_per_sec"]
STATS = ["mean", "std", "min", "max", "median", "p25", "p75"]
FEATURE_NAMES = [f"{g}_{s}" for g in GROUPS for s in STATS]   # 35 names
SPECIAL = re.compile(r'(\\.|[\s]|[^\w])')


def stats(a):
    if len(a) == 0:
        return [0] * 7
    a = np.asarray(a, dtype=float)
    return [np.mean(a), np.std(a), np.min(a), np.max(a),
            np.median(a), np.percentile(a, 25), np.percentile(a, 75)]


def extract(root):
    X, y = [], []
    for m in sorted(os.listdir(root)):
        d = Path(root) / m
        if not d.is_dir():
            continue
        for c in d.glob("*.csv"):
            df = pd.read_csv(c)
            df.columns = df.columns.str.strip()
            pl = df["tcp.len"].dropna().values
            tk = df["token"].dropna().astype(str).values
            ts = [len(t.encode()) for t in tk]
            tsc = [len(t.encode()) for t in tk if not SPECIAL.search(t)]
            ip = df["ipt"].dropna().values
            tm = df["frame.time_epoch"].dropna().values
            if len(tm) == 0:
                continue
            dur = int(np.ceil(tm.max() - tm.min())) if len(tm) > 1 else 1
            cnt, _ = np.histogram(tm - tm.min(), bins=np.arange(0, max(dur, 1) + 1, 1))
            X.append(stats(pl) + stats(ts) + stats(tsc) + stats(ip) + stats(cnt))
            y.append(m)
    return np.array(X), np.array(y)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "csvs_interleaved/models"
    os.makedirs("figures", exist_ok=True)

    X, y = extract(root)
    if len(y) == 0:
        print(f"No data under {root}")
        return
    le = LabelEncoder().fit(y)
    clf = DecisionTreeClassifier(max_depth=3, random_state=42)
    clf.fit(X, le.transform(y))

    fig, ax = plt.subplots(figsize=(16, 9))
    plot_tree(clf, feature_names=FEATURE_NAMES, class_names=list(le.classes_),
              filled=True, rounded=True, impurity=False, proportion=True,
              fontsize=10, ax=ax)
    ax.set_title("Interpretable depth-3 decision tree (one tree of the forest)",
                 fontstyle="italic", fontsize=16)
    fig.tight_layout()
    fig.savefig("figures/rf_depth3_tree.pdf", bbox_inches="tight")
    fig.savefig("figures/rf_depth3_tree.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    root_feat = FEATURE_NAMES[clf.tree_.feature[0]]
    print(f"Root split feature: {root_feat}")
    print("saved: figures/rf_depth3_tree.pdf (+ .png)")


if __name__ == "__main__":
    main()
