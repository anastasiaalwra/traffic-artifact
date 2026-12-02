import os, re
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

ROOT = "csvs/models"
GROUPS = ["packet_length", "token_size", "token_size_cleaned", "ipts", "packets_per_sec"]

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
            counts, _ = np.histogram(times - start, bins=np.arange(0, duration + 1, 1))
            vec = (stats(packet_lengths) + stats(token_sizes) +
                   stats(token_sizes_cleaned) + stats(ipts) + stats(counts))
            X.append(vec); y.append(model_name); K.append(num_prompts_from_name(csv_file.name))
    return np.array(X), np.array(y), np.array(K)

X, y, K = extract()
le = LabelEncoder(); yv = le.fit_transform(y)

col = {g: list(range(i*7, i*7+7)) for i, g in enumerate(GROUPS)}
sets = {
    "ALL (35)": list(range(35)),
    "NO packet_length (28)": col["token_size"] + col["token_size_cleaned"] + col["ipts"] + col["packets_per_sec"],
    "TIMING ONLY ipts+pkts/sec (14)": col["ipts"] + col["packets_per_sec"],
    "NO timing (21) - only size/content": col["packet_length"] + col["token_size"] + col["token_size_cleaned"],
}

def rf():
    return RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1)

def size_split(yv, K):
    tr, te = [], []
    for cls in np.unique(yv):
        idx = np.where(yv == cls)[0]
        order = idx[np.argsort(K[idx])]
        n = max(1, round(0.2*len(order)))
        te.extend(order[-n:]); tr.extend(order[:-n])
    return np.array(tr), np.array(te)

rtr, rte = train_test_split(np.arange(len(yv)), test_size=0.2, random_state=42, stratify=yv)
str_, ste = size_split(yv, K)

print(f"Total samples: {len(y)}  (random for 6 classes ≈ {1/6:.3f})\n")
print(f"{'Feature set':34s} {'random':>8s} {'size-split':>12s}")
for name, cols in sets.items():
    Xc = X[:, cols]
    c = rf(); c.fit(Xc[rtr], yv[rtr]); a_r = accuracy_score(yv[rte], c.predict(Xc[rte]))
    c = rf(); c.fit(Xc[str_], yv[str_]); a_s = accuracy_score(yv[ste], c.predict(Xc[ste]))
    print(f"{name:34s} {a_r:8.3f} {a_s:12.3f}")
