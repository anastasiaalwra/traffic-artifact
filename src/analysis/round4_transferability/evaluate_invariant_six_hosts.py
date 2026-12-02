"""Invariant features (verbosity, CV of IPTs, p75/p25 of IPTs) and packet-length-only size on the six
CPU hosts, from the feature caches of results/multihw. Same protocol as evaluate_multi_hardware.py: fixed
prompt->fold map (seed-0 permutation), 5 prompt folds, RF 200 trees depth 10, seeds 42..51.
Usage: python evaluate_invariant_six_hosts.py results/multihw results/multihw_invariant"""
import sys, glob, os, re
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestClassifier
from scipy.stats import ks_2samp

root = sys.argv[1]
frames = []
for f in sorted(glob.glob(os.path.join(root, "features_*.csv"))):
    run = os.path.basename(f)[len("features_"):-4]
    m = re.match(r"^(.*)_r(\d+)$", run)
    hw, rep = (m.group(1), int(m.group(2))) if m else (run, 1)
    df = pd.read_csv(f); df.insert(0, "run", run); df.insert(1, "hw", hw); df.insert(2, "rep", rep)
    frames.append(df)
D = pd.concat(frames, ignore_index=True)
models = sorted(D.model.unique()); y = D.model.map({m: i for i, m in enumerate(models)}).to_numpy()
prompts = np.array(sorted(D.prompt.unique())); perm = np.random.RandomState(0).permutation(prompts)
fold = D.prompt.map({p: i % 5 for i, p in enumerate(perm)}).to_numpy()
hw = D.hw.to_numpy(); hws = sorted(D.hw.unique())
SETS = {"invariant3": ["inv_verbosity", "inv_cv_ipt", "inv_ratio_p75_p25"],
        "verbosity": ["inv_verbosity"], "cv+p75/p25": ["inv_cv_ipt", "inv_ratio_p75_p25"]}
SEEDS = [42 + i for i in range(10)]

def acc(tr, te, cols):
    X = D[cols].to_numpy(float); out = []
    for s in SEEDS:
        yt, yp = [], []
        for f in range(5):
            a, b = tr & (fold != f), te & (fold == f)
            clf = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=s, n_jobs=-1).fit(X[a], y[a])
            yt.append(y[b]); yp.append(clf.predict(X[b]))
        out.append(np.mean(np.concatenate(yt) == np.concatenate(yp)))
    return np.mean(out)

print("hosts:", hws, " N:", D.groupby("hw").size().to_dict())
print("\n== within host (prompt-grouped 5-fold, all runs of the host) and leave-one-host-out")
rows = []
for h in hws:
    r = {"host": h}
    for k, c in SETS.items():
        r[f"within {k}"] = acc(hw == h, hw == h, c)
        r[f"held-out {k}"] = acc(hw != h, hw == h, c)
    rows.append(r)
T = pd.DataFrame(rows).set_index("host"); print(T.round(3).to_string()); print("mean\n", T.mean().round(3).to_string())

print("\n== pairwise (train on one host, test on another), by core layout")
L4 = {"c6i", "c7i", "laptopA"}; L8 = {"c6g", "c7g", "c7a"}
pr = []
for a in hws:
    for b in hws:
        if a == b: continue
        g = "same layout" if ({a, b} <= L4 or {a, b} <= L8) else "across layouts"
        for k in ["invariant3", "verbosity", "cv+p75/p25"]:
            pr.append({"train": a, "test": b, "group": g, "set": k, "acc": acc(hw == a, hw == b, SETS[k])})
P = pd.DataFrame(pr)
print(P.groupby(["set", "group"]).acc.agg(["mean", "min", "max"]).round(3).to_string())
P.to_csv(os.path.join(sys.argv[2], "invariant6_pairwise.csv"), index=False)
T.to_csv(os.path.join(sys.argv[2], "invariant6_within_loho.csv"))

print("\n== median CV of IPTs per model and host; KS test of each model's CV, every host pair")
med = D.groupby(["model", "hw"]).inv_cv_ipt.median().unstack().round(3); print(med.to_string())
print("max/min median CV across hosts per model:\n", (med.max(1) / med.min(1)).round(2).to_string())
ks = []
for m in models:
    for i, a in enumerate(hws):
        for b in hws[i + 1:]:
            x = D[(D.model == m) & (D.hw == a)].inv_cv_ipt; z = D[(D.model == m) & (D.hw == b)].inv_cv_ipt
            ks.append({"model": m, "a": a, "b": b, "p": ks_2samp(x, z).pvalue})
K = pd.DataFrame(ks); print("host pairs with KS p<0.01 per model (of 15):\n", K.assign(sig=K.p < 0.01).groupby("model").sig.sum().to_string())
print("\n== median verbosity per model and host")
print(D.groupby(["model", "hw"]).inv_verbosity.median().unstack().astype(int).to_string())

print("\n== size from packet length alone (7 features): within host and leave-one-host-out")
cols = [f"packet_length_{s}" for s in ["mean", "std", "min", "max", "median", "p25", "p75"]]
S7 = pd.DataFrame([{"host": h, "within size7": acc(hw == h, hw == h, cols), "held-out size7": acc(hw != h, hw == h, cols)}
                   for h in hws]).set_index("host")
print(S7.round(3).to_string()); print("mean\n", S7.mean().round(3).to_string())
S7.to_csv(os.path.join(sys.argv[2], "size7_within_loho.csv"))
K.to_csv(os.path.join(sys.argv[2], "cv_ks_pairs.csv"), index=False)
med.to_csv(os.path.join(sys.argv[2], "cv_median_by_model_host.csv"))

print("\n== per-model speed factors: median token rate (response packets / duration) relative to laptop A")
D["rate"] = D.meta_n_packets / D.meta_duration
rate = D.groupby(["model", "hw"]).rate.median().unstack()
fac = rate.div(rate["laptopA"], axis=0).drop(columns="laptopA")
print(rate.round(1).to_string()); print(fac.round(2).to_string())
print("range over all hosts:", round(fac.values.min(), 2), "-", round(fac.values.max(), 2))
for h in rate.columns:
    print(h, "rate order:", list(rate[h].sort_values(ascending=False).index))
rate.to_csv(os.path.join(sys.argv[2], "rate_median_by_model_host.csv"))
fac.to_csv(os.path.join(sys.argv[2], "speed_factor_vs_laptopA.csv"))
