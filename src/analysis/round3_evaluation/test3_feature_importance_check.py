"""
RF Feature Importance Methods
  (A) Gini
  (B) MDA
  (C) Permutation
"""
import os, re, sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.inspection import permutation_importance

ROOT = sys.argv[1] if len(sys.argv) > 1 else "csvs_interleaved/models"
OUTDIR = sys.argv[2] if len(sys.argv) > 2 else "."
os.makedirs(OUTDIR, exist_ok=True)
GROUPS = ["packet_length", "token_size", "token_size_cleaned", "ipts", "packets_per_sec"]
STAT = ["mean", "std", "min", "max", "median", "p25", "p75"]
feature_names = [f"{s}_{g}" for g in GROUPS for s in STAT]

def stats(a):
    if len(a) == 0: return [0]*7
    a = np.asarray(a, dtype=float)
    return [np.mean(a), np.std(a), np.min(a), np.max(a), np.median(a), np.percentile(a,25), np.percentile(a,75)]

def extract():
    X, y = [], []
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
            X.append(stats(pl)+stats(ts)+stats(tsc)+stats(ip)+stats(cnt)); y.append(m)
    return np.array(X), np.array(y)

X, y = extract()
le = LabelEncoder(); yv = le.fit_transform(y)
Xtr, Xte, ytr, yte = train_test_split(X, yv, test_size=0.2, random_state=42, stratify=yv)
clf = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1).fit(Xtr, ytr)


gini = clf.feature_importances_     # method A

# method B / compute mean for stability / 10 repeats
rng = np.random.default_rng(42)
base = accuracy_score(yte, clf.predict(Xte))
mda = np.zeros(X.shape[1])
for i in range(X.shape[1]):
    drops = []
    for _ in range(10):
        Xc = Xte.copy(); rng.shuffle(Xc[:, i])
        drops.append(base - accuracy_score(yte, clf.predict(Xc)))
    mda[i] = np.mean(drops)

# method C / 20 repeats 
perm = permutation_importance(clf, Xte, yte, n_repeats=20, random_state=42, n_jobs=-1).importances_mean

def top(vals, title, k=8):
    order = np.argsort(vals)[::-1]
    print(f"\n{title}")
    for i in order[:k]:
        print(f"  {feature_names[i]:26s} {vals[i]:.4f}")

top(gini, "[A] GINI - top 8 features")
top(mda,  "[B] MDA  - top 8 features")
top(perm, "[C] PERMUTATION (sklearn) - top 8 features")

# normalized % / sum up per group 
col = {g: list(range(i*7, i*7+7)) for i, g in enumerate(GROUPS)}
def agg(v): 
    s = {g: max(v[col[g]].sum(), 0.0) for g in GROUPS}; tot = sum(s.values()) or 1
    return {g: 100*s[g]/tot for g in GROUPS}
A, Bg, Cg = agg(gini), agg(mda), agg(perm)
print("\n Total per Group(normalized %) ===")
print(f"{'group':22s} {'Gini%':>7s} {'MDA%':>7s} {'Perm%':>7s}")
for g in GROUPS:
    print(f"  {g:20s} {A[g]:7.1f} {Bg[g]:7.1f} {Cg[g]:7.1f}")

xx = np.arange(len(GROUPS)); w = 0.27
plt.figure(figsize=(9, 4))
plt.bar(xx-w, [A[g] for g in GROUPS], w, label="Gini")
plt.bar(xx,   [Bg[g] for g in GROUPS], w, label="MDA (manual)")
plt.bar(xx+w, [Cg[g] for g in GROUPS], w, label="Permutation (sklearn lib)")
plt.xticks(xx, GROUPS, rotation=20, ha="right"); plt.ylabel("Contribution (%)")
plt.title("Feature importance by group: Gini vs MDA vs Permutation")
plt.legend(); plt.tight_layout(); plt.savefig(os.path.join(OUTDIR, "fi_three_methods.png"), dpi=200); plt.close()
print("\n-> saved fi_three_methods.png")