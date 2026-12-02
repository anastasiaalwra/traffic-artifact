'''
   Reads provenance/capinfos_pcaps_single.csv, builds 3 features per capture,
   and reports 5-fold CV accuracy for a Random Forest and a depth-3 decision
   tree (the tree shows the signal is simple, not black-box). Also prints the
   per-model packets/sec (mean +/- std).
'''

import csv
import sys
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.preprocessing import LabelEncoder


def load(path):
    """Read capinfos csv -> per capture: model, packet_count, duration, pkts/sec."""
    rows = []
    with open(path) as f:
        for line in f:
            p = line.rstrip("\n").split(",")
            # skip the repeated header lines and short lines
            if p[0] == "File name" or len(p) < 5:
                continue
            try:
                n_pkts = float(p[1])          # column: Number of packets
                dur = float(p[4])             # column: Capture duration (seconds)
            except ValueError:
                continue
            if dur <= 0:
                continue
            # path looks like  pcaps_single/slms/<model>/<file>.pcap
            model = p[0].split("/")[2]
            rows.append((model, n_pkts, dur, n_pkts / dur))
    return rows


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "provenance/capinfos_pcaps_single.csv"
    rows = load(path)

    if not rows:
        print("No rows parsed from", path)
        return

    models = [r[0] for r in rows]
    X = np.array([[r[1], r[2], r[3]] for r in rows])   # [packet_count, duration, pkts/sec]
    y = LabelEncoder().fit_transform(models)
    n_classes = len(set(models))

    print(f"samples={len(rows)}  classes={n_classes}  chance={1/n_classes:.3f}\n")

    cv = StratifiedKFold(5, shuffle=True, random_state=42)

    def score_rf(cols):
        clf = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1)
        return cross_val_score(clf, X[:, cols], y, cv=cv).mean()

    def score_tree(cols):
        clf = DecisionTreeClassifier(max_depth=3, random_state=42)
        return cross_val_score(clf, X[:, cols], y, cv=cv).mean()

    print(f"{'feature':24s}{'RF 5-fold':>11s}{'tree depth-3':>14s}")
    for name, cols in [
        ("packets/sec alone", [2]),
        ("duration alone", [1]),
        ("packet count alone", [0]),
        ("all three together", [0, 1, 2]),
    ]:
        print(f"{name:24s}{score_rf(cols):11.3f}{score_tree(cols):14.3f}")

    print("\npackets/sec per model  (= token generation rate, tokens/s):")
    for m in sorted(set(models)):
        v = np.array([r[3] for r in rows if r[0] == m])
        print(f"  {m:20s} {v.mean():7.1f} +/- {v.std():4.1f}")


if __name__ == "__main__":
    main()
