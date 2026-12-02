'''
evaluate_cross_machine.py revealed that the accuracy of 14 time features
slightly dropped when we trained/tested data from different machines:
 A->A = 0.980, B->B = 0.978   (within-machine, high)
 A->B = 0.753, B->A = 0.637   (cross-machine, dropped)


The script contains 5 discrete parts of:
part 1: compare time distribution of machines A vs B per model.
part 2: Recap raw cross-machine timing-only accuracy (baseline).
part 3: apply for each machine standardlization (z-score) to check if
there is still a shift or scale into the cross-machine testing.
part 4:  Confusion matrix for A->B timing only (raw)
part 5: Dimensionless features (verbosity, CV, p75/p25 of IPT):
'''

import os
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score, confusion_matrix


# 5 feature groups x 7 statistics = 35 (same order as ablation / evaluate).
GROUPS = ["packet_length", "token_size", "token_size_cleaned", "ipts", "packets_per_sec"]
SPECIAL = re.compile(r'(\\.|[\s]|[^\w])')

# Timing features = ipts (cols 21..27) + packets_per_sec (cols 28..34).
TIMING_COLS = list(range(21, 35))

# The 7 statistics, in order, so we can label the columns when printing.
STAT_NAMES = ["mean", "std", "min", "max", "median", "p25", "p75"]


def stats(a):
    """7 statistics for a list of numbers (empty -> seven zeros)."""
    if len(a) == 0:
        return [0] * 7
    a = np.asarray(a, dtype=float)
    return [
        np.mean(a), np.std(a), np.min(a), np.max(a),
        np.median(a), np.percentile(a, 25), np.percentile(a, 75),
    ]


def extract(root):
    """Read all CSVs under root/<model>/*.csv and build X (35 features) + y (model)."""
    X, y = [], []

    if not os.path.isdir(root):
        print(f"WARNING: folder not found: {root}")
        return np.zeros((0, 35)), np.array([])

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


# Function to compute dimensionless features that can be transfered to a different machine. 
def extract_invariant(root):
    """
    Per sample, build 3 features that should not depend on the machine's speed:
      - verbosity        = number of response packets.
      - cv_ipt           = std(IPT) / mean(IPT)  (dimensionless burstiness).
                           Uniform machine scaling cancels out (k*std)/(k*mean).
      - ratio_p75_p25    = p75(IPT) / p25(IPT)   (dimensionless shape of the gaps).
    Returns X_inv (n x 3) and y.
    """
    X, y = [], []
    if not os.path.isdir(root):
        print(f"WARNING: folder not found: {root}")
        return np.zeros((0, 3)), np.array([])

    for m in sorted(os.listdir(root)):
        d = Path(root) / m
        if not d.is_dir():
            continue

        for c in d.glob("*.csv"):
            df = pd.read_csv(c)
            df.columns = df.columns.str.strip()

            verbosity = len(df)                          # response packets = tokens
            ip = df["ipt"].dropna().values
            ip = ip[ip > 0]                              # drop the leading 0 gap

            if len(ip) < 2:
                continue

            mean = ip.mean()
            cv = ip.std() / mean if mean > 0 else 0.0
            p25, p75 = np.percentile(ip, [25, 75])
            ratio = p75 / p25 if p25 > 0 else 0.0

            X.append([verbosity, cv, ratio])
            y.append(m)

    return np.array(X, dtype=float), np.array(y)


def make_rf():
    return RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1)


def within(X, y, le):
    """5-fold CV accuracy within one machine."""
    yv = le.transform(y)
    return cross_val_score(make_rf(), X, yv, cv=StratifiedKFold(5, shuffle=True, random_state=42)).mean()


def cross(Xtr, ytr, Xte, yte, le):
    """Train on one machine, test on the other. Returns (accuracy, predictions, true)."""
    clf = make_rf()
    clf.fit(Xtr, le.transform(ytr))
    pred = clf.predict(Xte)
    true = le.transform(yte)
    return accuracy_score(true, pred), pred, true


def main():
    A = sys.argv[1] if len(sys.argv) > 1 else "csvs_single/models"
    B = sys.argv[2] if len(sys.argv) > 2 else "csvs_single_B/models"

    XA, yA = extract(A)
    XB, yB = extract(B)

    if len(yA) == 0 or len(yB) == 0:
        print("Need both datasets. A:", len(yA), " B:", len(yB))
        return

    le = LabelEncoder().fit(np.concatenate([yA, yB]))
    models = list(le.classes_)

    print(f"A = {A}  samples={len(yA)}")
    print(f"B = {B}  samples={len(yB)}\n")

    
    # PART 1: timing distribution shift, per model (A vs B)
    print("=" * 70)
    print("PART 1  Timing per model: A vs B  (is B shifted/scaled?)")
    print("=" * 70)
    COL_MEAN_IPT = 21
    COL_MEAN_PPS = 28
    print(f"{'model':20s} {'meanIPT_A':>10s} {'meanIPT_B':>10s} {'B/A':>6s}   "
          f"{'pps_A':>8s} {'pps_B':>8s} {'B/A':>6s}")
    for m in models:
        a_rows = XA[yA == m]
        b_rows = XB[yB == m]
        if len(a_rows) == 0 or len(b_rows) == 0:
            continue
        ia, ib = a_rows[:, COL_MEAN_IPT].mean(), b_rows[:, COL_MEAN_IPT].mean()
        pa, pb = a_rows[:, COL_MEAN_PPS].mean(), b_rows[:, COL_MEAN_PPS].mean()
        r_ipt = ib / ia if ia else 0
        r_pps = pb / pa if pa else 0
        print(f"{m:20s} {ia:10.4f} {ib:10.4f} {r_ipt:6.2f}   "
              f"{pa:8.2f} {pb:8.2f} {r_pps:6.2f}")
    print("\n  If B/A is consistently >1 or <1 across models, the machines differ")
    print("  by a roughly common speed factor.\n")

    
    # PART 2: baseline cross-machine, TIMING only (raw)
    print("=" * 70)
    print("PART 2  Baseline TIMING-only accuracy (raw, no normalization)")
    print("=" * 70)
    XA_t, XB_t = XA[:, TIMING_COLS], XB[:, TIMING_COLS]
    aa = within(XA_t, yA, le)
    bb = within(XB_t, yB, le)
    ab, pred_ab, true_ab = cross(XA_t, yA, XB_t, yB, le)
    ba, _, _ = cross(XB_t, yB, XA_t, yA, le)
    print(f"  A->A={aa:.3f}  B->B={bb:.3f}  A->B={ab:.3f}  B->A={ba:.3f}\n")

    
    # PART 3: per-machine standardization
    print("=" * 70)
    print("PART 3  After PER-MACHINE standardization (z-score each machine)")
    print("=" * 70)
    XA_tn = StandardScaler().fit_transform(XA_t)
    XB_tn = StandardScaler().fit_transform(XB_t)
    ab_n, _, _ = cross(XA_tn, yA, XB_tn, yB, le)
    ba_n, _, _ = cross(XB_tn, yB, XA_tn, yA, le)
    print(f"  A->B: {ab:.3f}  ->  {ab_n:.3f}   (change {ab_n - ab:+.3f})")
    print(f"  B->A: {ba:.3f}  ->  {ba_n:.3f}   (change {ba_n - ba:+.3f})")
    print("\n  If these RECOVER toward ~0.98, the drop was mostly machine speed.\n")

    
    # PART 4: confusion matrix for A->B timing-only (raw) 
    print("=" * 70)
    print("PART 4  Confusion matrix  A->B  (TIMING only, raw)")
    print("        rows = true model, cols = predicted model")
    print("=" * 70)
    labels = list(range(len(models)))
    cm = confusion_matrix(true_ab, pred_ab, labels=labels)
    short = [m[:10] for m in models]
    header = "true \\ pred".ljust(14) + " ".join(f"{s:>11s}" for s in short)
    print(header)
    for i, s in enumerate(short):
        row = " ".join(f"{cm[i, j]:>11d}" for j in range(len(models)))
        print(f"{s:14s}{row}")
    print("\n  Off-diagonal cells show which models get confused when the machine changes.\n")

    
    # PART 5: Dimensionless features
    print("=" * 70)
    print("PART 5  Dimensionless / invariant features (verbosity, CV, p75/p25 IPT)")
    print("=" * 70)
    XiA, yiA = extract_invariant(A)
    XiB, yiB = extract_invariant(B)

    if len(yiA) == 0 or len(yiB) == 0:
        print("  invariant extraction produced no samples.")
    else:
        i_aa = within(XiA, yiA, le)
        i_bb = within(XiB, yiB, le)
        i_ab, _, _ = cross(XiA, yiA, XiB, yiB, le)
        i_ba, _, _ = cross(XiB, yiB, XiA, yiA, le)
        print(f"  A->A={i_aa:.3f}  B->B={i_bb:.3f}  A->B={i_ab:.3f}  B->A={i_ba:.3f}")
        print()
        print("  Compare cross-machine transfer:")
        print(f"    raw TIMING (14):        A->B={ab:.3f}  B->A={ba:.3f}")
        print(f"    invariant (3):          A->B={i_ab:.3f}  B->A={i_ba:.3f}")

        
        # quick print check for the invariant features, to see the drop individually. 
        # each col is for: 0 = verbosity, 1 = cv_ipt, 2 = ratio_p75_p25
        print()
        print("Invariant features one at a time:")
        for name, cols in [("verbosity only", [0]), ("CV + p75/p25 only", [1, 2])]:
            a, b = XiA[:, cols], XiB[:, cols]
            s_aa = within(a, yiA, le)
            s_bb = within(b, yiB, le)
            s_ab, _, _ = cross(a, yiA, b, yiB, le)
            s_ba, _, _ = cross(b, yiB, a, yiA, le)
            print(f"    {name:20s} A->A={s_aa:.3f}  B->B={s_bb:.3f}  A->B={s_ab:.3f}  B->A={s_ba:.3f}")

        # packets ~ tokens check to be sure about this claim in our dataset: median response packets per model on A and B
        print()
        print("  Median verbosity (response packets) per model:")
        for m in sorted(set(yiA)):
            print(f"    {m:20s} A={np.median(XiA[yiA == m, 0]):6.0f}  B={np.median(XiB[yiB == m, 0]):6.0f}")

if __name__ == "__main__":
    main()
