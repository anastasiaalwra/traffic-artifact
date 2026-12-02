'''
Given two datasets from two different machines (machine=A, machine=B), we build 35 features
foe each and report a table where: 
A->A is train & test within machine A only (5-fold CV)
B->B is train & test within machine B only (5-fold CV)
A->B is train on machine A and test on machine B (the cross-machine test)
B->A is train on machine B and test on machine A 
'''

import os
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score


# 5 feature groups x 7 statistics = 35 features.
GROUPS = ["packet_length", "token_size", "token_size_cleaned", "ipts", "packets_per_sec"]
SPECIAL = re.compile(r'(\\.|[\s]|[^\w])')

# Which columns belong to which feature set.
# Each group takes 7 consecutive columns: group i -> columns [i*7 : i*7+7].
#   0 packet_length , 1 token_size , 2 token_size_cleaned , 3 ipts , 4 packets_per_sec
ALL_COLS = list(range(35))
TIMING_COLS = list(range(21, 35)) # this is for the columns that are relevant to time features only. 

FEATURE_SETS = {
    "ALL (35)": ALL_COLS,
    "TIMING only (14)": TIMING_COLS,
    "SIZE only (7)": list(range(0, 7))
}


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


def make_rf():
    return RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1)


def within_machine(X, y, le):
    """5-fold CV accuracy within one machine."""
    yv = le.transform(y)
    return cross_val_score(make_rf(), X, yv, cv=StratifiedKFold(5, shuffle=True, random_state=42)).mean()


def cross_machine(X_train, y_train, X_test, y_test, le):
    """Train on one machine, test on the other."""
    clf = make_rf()
    clf.fit(X_train, le.transform(y_train))
    return accuracy_score(le.transform(y_test), clf.predict(X_test))


def main():
    A = sys.argv[1] if len(sys.argv) > 1 else "csvs_single/models"
    B = sys.argv[2] if len(sys.argv) > 2 else "csvs_single_B/models"

    XA, yA = extract(A)
    XB, yB = extract(B)

    if len(yA) == 0 or len(yB) == 0:
        print("\nNeed both datasets. A samples:", len(yA), " B samples:", len(yB))
        print("Put machine-B data under", B)
        return

    # shared label encoder so the model classes line up across A and B
    le = LabelEncoder().fit(np.concatenate([yA, yB]))

    print(f"A (this machine) = {A}   samples={len(yA)}")
    print(f"B (other machine) = {B}   samples={len(yB)}\n")

    print(f"{'feature set':18s} {'A->A':>7s} {'B->B':>7s} {'A->B':>7s} {'B->A':>7s}")
    for name, cols in FEATURE_SETS.items():
        aa = within_machine(XA[:, cols], yA, le)
        bb = within_machine(XB[:, cols], yB, le)
        ab = cross_machine(XA[:, cols], yA, XB[:, cols], yB, le)
        ba = cross_machine(XB[:, cols], yB, XA[:, cols], yA, le)
        print(f"{name:18s} {aa:7.3f} {bb:7.3f} {ab:7.3f} {ba:7.3f}")


if __name__ == "__main__":
    main()
