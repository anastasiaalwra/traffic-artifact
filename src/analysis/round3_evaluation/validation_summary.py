import os, re, sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score

ROOT   = sys.argv[1] if len(sys.argv) > 1 else "csvs/models"
OUTDIR = sys.argv[2] if len(sys.argv) > 2 else "."
os.makedirs(OUTDIR, exist_ok=True)
GROUPS = ["packet_length", "token_size", "token_size_cleaned", "ipts", "packets_per_sec"]
STAT = ["mean", "std", "min", "max", "median", "p25", "p75"]
feature_names = [f"{s}_{g}" for g in GROUPS for s in STAT]

def stats(a):
    if len(a) == 0: return [0]*7
    a = np.asarray(a, dtype=float)
    return [np.mean(a), np.std(a), np.min(a), np.max(a), np.median(a), np.percentile(a,25), np.percentile(a,75)]

def numK(f):
    m = re.search(r"num_(\d+)", f); return int(m.group(1)) if m else -1

def extract():
    X, y, K = [], [], []
    for m in sorted(os.listdir(ROOT)):
        fol = Path(ROOT)/m
        if not fol.is_dir(): continue
        for c in fol.glob("*.csv"):
            df = pd.read_csv(c); df.columns = df.columns.str.strip()
            pl = df["tcp.len"].dropna().values
            tk = df["token"].dropna().values
            ts = [len(str(t).encode()) for t in tk]
            tsc = [len(str(t).encode()) for t in tk if not re.search(r'(\\.|[\s]|[^\w])', str(t))]
            ip = df["ipt"].dropna().values
            tm = df["frame.time_epoch"].dropna().values
            if len(tm) == 0: continue
            dur = int(np.ceil(tm.max()-tm.min()))
            cnt, _ = np.histogram(tm-tm.min(), bins=np.arange(0, dur+1, 1))
            X.append(stats(pl)+stats(ts)+stats(tsc)+stats(ip)+stats(cnt))
            y.append(m); K.append(numK(c.name))
    return np.array(X), np.array(y), np.array(K)

X, y, K = extract()
le = LabelEncoder(); yv = le.fit_transform(y)
rf = lambda: RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1)

print("="*64); print("VALIDATION SUMMARY"); print("="*64)
print(f"Samples: {len(y)} | Classes: {len(le.classes_)} | Features: {X.shape[1]}")

# data leakage
print("\n 1. Data leakage")
tr, te = train_test_split(np.arange(len(yv)), test_size=0.2, random_state=42, stratify=yv)
c = rf(); c.fit(X[tr], yv[tr]); acc_rand = accuracy_score(yv[te], c.predict(X[te]))
train_set = {tuple(np.round(v, 6)) for v in X[tr]}
dups = sum(tuple(np.round(v, 6)) in train_set for v in X[te])
tri, tei = [], []
for cls in np.unique(yv):
    idx = np.where(yv == cls)[0]; o = idx[np.argsort(K[idx])]; n = max(1, round(0.2*len(o)))
    tei.extend(o[-n:]); tri.extend(o[:-n])
tri, tei = np.array(tri), np.array(tei)
c = rf(); c.fit(X[tri], yv[tri]); acc_size = accuracy_score(yv[tei], c.predict(X[tei]))
print(f"  Ταυτόσημα feature-vectors train<->test: {dups}  (0 = none duplicate leak)")
print(f"  Accuracy random 80/20      : {acc_rand:.3f}")
print(f"  Accuracy size-based 80/20  : {acc_size:.3f}  (leakage-resistant)")

# FEATURE IMPORTANCE / SHORTCUT
print("\n 2. Feature Importance (shortcut check)")
c = rf(); c.fit(X, yv)
imp = c.feature_importances_; order = np.argsort(imp)[::-1]
for i in order[:8]:
    print(f"  {feature_names[i]:28s} {imp[i]:.3f}")
plt.figure(figsize=(12, 6))
plt.bar(range(len(imp)), imp[order])
plt.xticks(range(len(imp)), [feature_names[i] for i in order], rotation=90)
plt.ylabel("Importance"); plt.title("Random Forest Feature Importance (our data)")
plt.tight_layout(); plt.savefig(os.path.join(OUTDIR, "feature_importance_update.png"), dpi=200); plt.close()
print("  -> saved feature_importance_ours.png")
col = {g: list(range(i*7, i*7+7)) for i, g in enumerate(GROUPS)}
sets = {"ALL": list(range(35)),
        "no packet_length": col["token_size"]+col["token_size_cleaned"]+col["ipts"]+col["packets_per_sec"],
        "timing only": col["ipts"]+col["packets_per_sec"]}
print("  Ablation (random / size-split):")
for n, cols in sets.items():
    Xc = X[:, cols]
    a = rf(); a.fit(Xc[tr], yv[tr]); ar = accuracy_score(yv[te], a.predict(Xc[te]))
    a = rf(); a.fit(Xc[tri], yv[tri]); asz = accuracy_score(yv[tei], a.predict(Xc[tei]))
    print(f"    {n:18s} {ar:.3f} / {asz:.3f}")

# cross validation 
print("\n 3. Cross Validation (stability)")
for k in (5, 10):
    sk = StratifiedKFold(n_splits=k, shuffle=True, random_state=42)
    sc = cross_val_score(rf(), X, yv, cv=sk)
    print(f"  {k}-fold: mean={sc.mean():.3f}  std={sc.std():.3f}  folds={np.round(sc, 3)}")
print("="*64)