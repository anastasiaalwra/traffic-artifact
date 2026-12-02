"""
This file trains RF 4 times and each time with different group of features and compares the accuracy, 
in order to check where the ability to distinguish the models between them is coming from. 
"""

import os, re, csv, sys
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score, GroupKFold
from sklearn.metrics import accuracy_score

ROOT = sys.argv[1] if len(sys.argv) > 1 else "csvs_interleaved/models"
GROUPS = ["packet_length", "token_size", "token_size_cleaned", "ipts", "packets_per_sec"]


# Function that takes a list of numbers and returns 7 statistics:
# mean, std, min, max, median, 25th percentile, 75 percentile
def stats(a):
    if len(a) == 0: # if list is empty, fill with zeros. 
        return [0]*7
    
    a = np.asarray(a, dtype=float)

    return [
        np.mean(a), 
        np.std(a), 
        np.min(a), 
        np.max(a), 
        np.median(a), 
        np.percentile(a,25), 
        np.percentile(a,75),
    ]

# prompt index from filename
def prompt_index(name):
    mm = re.search(r'_single_(\d+)', name)
    return int(mm.group(1)) if mm else -1

# Function that reads csvs and makes an array X (features --> one 
# line of 35 numbers per sample) and y: is the model name per sample.
def extract():
    X, y , groups= [], [], []
    for m in sorted(os.listdir(ROOT)):
        d = Path(ROOT)/m

        if not d.is_dir(): 
            continue

        # For each csv inside the folder
        for c in d.glob("*.csv"):
            df = pd.read_csv(c)
            df.columns = df.columns.str.strip()

            # packet lengths. 
            pl = df["tcp.len"].dropna().values

            # tokens 
            tk = df["token"].dropna().astype(str).values

            # token_size = length (in bytes) of each token
            ts = [len(t.encode()) for t in tk]

            # token_size_cleaned: token without spaces/symbols
            tsc = [len(t.encode()) for t in tk if not re.search(r'(\\.|[\s]|[^\w])', t)]

            # inter-packet times
            ip = df["ipt"].dropna().values

            # packets_per_sec
            tm = df["frame.time_epoch"].dropna().values
            if len(tm) == 0: 
                continue

            # Duration (in sec) from first till last packet.
            if len(tm) > 1:
                dur = int(np.ceil(tm.max() - tm.min()))
            else:
                dur = 1

            # how many packets were in a 1 sec timeline
            bins = np.arange(0, max(dur, 1) + 1, 1)
            cnt, _ = np.histogram(tm - tm.min(), bins=bins)

            # put together all groups in a vector og 35 numbers.
            feature_vector = stats(pl) + stats(ts) + stats(tsc) + stats(ip) + stats(cnt)

            X.append(feature_vector)
            y.append(m)
            groups.append(prompt_index(c.name))
    return np.array(X), np.array(y), np.array(groups)

X, y , groups= extract()
yv = LabelEncoder().fit_transform(y)

# !! fixed: print per-model counts and assert the total
print("!! fix samples per model:", {m: int((y == m).sum()) for m in sorted(set(y))})
EXPECTED = 600  # !! fixed: 600 captures minus 2 known-empty qwen captures (#1, #79) --- in interleaved capturing it is 600 , no loss. 
assert len(y) == EXPECTED, f" Got {len(y)} samples, expected {EXPECTED}"


col = {g: list(range(i*7, i*7+7)) for i, g in enumerate(GROUPS)}
sets = {
    "ALL (35)": list(range(35)),
    "NO packet_length (28)": col["token_size"]+col["token_size_cleaned"]+col["ipts"]+col["packets_per_sec"],
    "TIMING only (14)": col["ipts"]+col["packets_per_sec"],
    "CONTENT only, no timing (21)": col["packet_length"]+col["token_size"]+col["token_size_cleaned"],
}


# Function that returns random forest classifier. 
def rf(): 
    return RandomForestClassifier(
        n_estimators=200, 
        max_depth=10, 
        random_state=42, 
        n_jobs=-1,
    )


rtr, rte = train_test_split(np.arange(len(yv)), test_size=0.2, random_state=42, stratify=yv)
print(f"samples={len(y)}  (τυχαίο επίπεδο ≈ {1/6:.3f})\n")
print(f"{'feature set':32s} {'holdout':>8s} {'CV mean':>8s}")
results = {}
for name, cols in sets.items():
    Xc = X[:, cols]
    c = rf()
    c.fit(Xc[rtr], yv[rtr])
    h = accuracy_score(yv[rte], c.predict(Xc[rte]))

    # cross validation check. 
    cv = cross_val_score(
        rf(), 
        Xc, 
        yv, 
        cv=StratifiedKFold(5, shuffle=True, random_state=42),
    ).mean()
    print(f"{name:32s} {h:8.3f} {cv:8.3f}")
    results[name] = (h, cv) 


# !! fixed: report mean +/- std over 20 seeds instead of a interleaved split
print("\n Variance over 20 seeds (holdout, ALL 35 features):")
accs = []
for seed in range(20):
    tr, te = train_test_split(np.arange(len(yv)), test_size=0.2, random_state=seed, stratify=yv)
    c = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=seed, n_jobs=-1)
    c.fit(X[tr], yv[tr])
    accs.append(accuracy_score(yv[te], c.predict(X[te])))
print(f"  holdout {np.mean(accs):.3f} +/- {np.std(accs):.3f}")

#  GroupKFold with prompt index as the group
print("\n Prompt-held-out (GroupKFold, group = prompt index):")
gkf = GroupKFold(n_splits=5)
for name, cols in sets.items():
    s = cross_val_score(rf(), X[:, cols], yv, groups=groups, cv=gkf)
    print(f"  {name:32s} {s.mean():.3f} +/- {s.std():.3f}")

# write in provenance_interleaved the results
os.makedirs("provenance_interleaved", exist_ok=True)
with open("provenance_interleaved/ablation_results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["feature_set", "holdout", "cv_mean"])
    for name, (h, cv) in results.items():
        w.writerow([name, f"{h:.4f}", f"{cv:.4f}"])
print("\n wrote in provenance_interleaved/ablation_results.csv")