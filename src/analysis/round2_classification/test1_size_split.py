import os, re
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score


ROOT = "csvs/models"
GROUPS = ["packet_length", "token_size", "token_size_cleaned", "ipts", "packets_per_sec"]
STATS  = ["mean", "std", "min", "max", "median", "p25", "p75"]
feature_names = [f"{s}_{g}" for g in GROUPS for s in STATS]

def stats(arr):
    if len(arr) == 0:
        return [0]*7
    a = np.asarray(arr, dtype=float)
    return [np.mean(a), np.std(a), np.min(a), np.max(a),
            np.median(a), np.percentile(a, 25), np.percentile(a, 75)]

def num_prompts_from_name(fname):
    m = re.search(r"num_(\d+)", fname)
    return int(m.group(1)) if m else -1

def extract():
    X, y, K = [], [], []
    for model_name in sorted(os.listdir(ROOT)):
        folder = Path(ROOT) / model_name
        if not folder.is_dir():
            continue
        for csv_file in folder.glob("*.csv"):
            df = pd.read_csv(csv_file)
            df.columns = df.columns.str.strip()
            packet_lengths = df["tcp.len"].dropna().values
            tokens = df["token"].dropna().values
            token_sizes = [len(str(t).encode("utf-8")) for t in tokens]
            token_sizes_cleaned = [len(str(t).encode("utf-8")) for t in tokens
                                   if not re.search(r'(\\.|[\s]|[^\w])', str(t))]
            ipts = df["ipt"].dropna().values
            times = df["frame.time_epoch"].dropna().values
            if len(times) == 0:
                continue
            start = times.min()
            duration = int(np.ceil(times.max() - start))
            bins = np.arange(0, duration + 1, 1)
            counts, _ = np.histogram(times - start, bins=bins)
            vec = (stats(packet_lengths) + stats(token_sizes) +
                   stats(token_sizes_cleaned) + stats(ipts) + stats(counts))
            X.append(vec); y.append(model_name); K.append(num_prompts_from_name(csv_file.name))
    return np.array(X), np.array(y), np.array(K)

X, y, K = extract()
print(f"Total samples: {len(y)}  |  features: {X.shape[1]}")
for m in sorted(set(y)):
    print(f"  {m}: {int(np.sum(y == m))} captures")

le = LabelEncoder()
yv = le.fit_transform(y)

def train_eval(Xtr, Xte, ytr, yte, title):
    clf = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1)
    clf.fit(Xtr, ytr)
    pred = clf.predict(Xte)
    acc = accuracy_score(yte, pred)
    print("\n" + "="*60 + f"\n{title}\n" + "="*60)
    print(f"train={len(ytr)}  test={len(yte)}  ACCURACY = {acc:.3f}")
    print(classification_report(yte, pred, target_names=le.classes_, zero_division=0))
    return acc

# random split
Xtr, Xte, ytr, yte = train_test_split(X, yv, test_size=0.2, random_state=42, stratify=yv)
accA = train_eval(Xtr, Xte, ytr, yte, "A) RANDOM 80/20 split")

# new test -->  size-based split per model
train_idx, test_idx = [], []
for cls in np.unique(yv):
    idx = np.where(yv == cls)[0]
    order = idx[np.argsort(K[idx])]        # sort per number of prompts
    n_test = max(1, round(0.2 * len(order)))
    test_idx.extend(order[-n_test:])       # most -> test
    train_idx.extend(order[:-n_test])      # least -> train
train_idx, test_idx = np.array(train_idx), np.array(test_idx)
accB = train_eval(X[train_idx], X[test_idx], yv[train_idx], yv[test_idx],
                  "B) SIZE-BASED 80/20 split")


print(f"SUMMARY:  random = {accA:.3f}   |   size-split = {accB:.3f}")
drop = accA - accB
print(f"Decrease accuracy: {drop:.3f}  ({(drop/accA*100 if accA else 0):.1f}%)")

