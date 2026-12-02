"""GPU hosts (g5, g6) against the six CPU hosts: packet-length-only size (7 features), a classifier
trained on all six CPU hosts and tested on each GPU host, and per-model token rates. Supplements the
pre-registered E1-E8 of evaluate_multi_hardware.py, from its feature caches (r1 + r2 of the seven EC2
types, plus laptop A). Same protocol as evaluate_invariant_six_hosts.py: fixed prompt->fold map
(seed-0 permutation), 5 prompt folds, RF 200 trees depth 10, seeds 42..51; both sessions pooled.
Usage: python evaluate_gpu_hosts.py results/multihw_gpu results/multihw_gpu_extra"""
import sys, glob, os, re
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestClassifier

root, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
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
hw = D.hw.to_numpy()
GPU = ["g5", "g6"]; CPU = sorted(set(D.hw) - set(GPU))
stat = ["mean", "std", "min", "max", "median", "p25", "p75"]
SETS = {"size7": [f"packet_length_{s}" for s in stat],
        "timing14": [f"{g}_{s}" for g in ["ipts", "packets_per_sec"] for s in stat],
        "all35": [f"{g}_{s}" for g in ["packet_length", "token_size", "token_size_cleaned", "ipts",
                                       "packets_per_sec"] for s in stat]}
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

print("hosts:", sorted(set(hw)), " N:", D.groupby("hw").size().to_dict())
isgpu = np.isin(hw, GPU); iscpu = np.isin(hw, CPU)

print("\n== size7 within host (both sessions) and held out (train on the other seven hosts)")
T = pd.DataFrame([{"host": h, "within size7": acc(hw == h, hw == h, SETS["size7"]),
                   "held-out size7": acc(hw != h, hw == h, SETS["size7"])} for h in GPU]).set_index("host")
print(T.round(3).to_string()); T.to_csv(os.path.join(out, "size7_within_loho_gpu.csv"))

print("\n== size7 new session (E2 protocol: train on one session, test on the other, prompts disjoint)")
rep = D.rep.to_numpy()
N = pd.DataFrame([{"host": h, "train": f"r{a}", "test": f"r{b}",
                   "acc": acc((hw == h) & (rep == a), (hw == h) & (rep == b), SETS["size7"])}
                  for h in GPU for a, b in [(1, 2), (2, 1)]])
print(N.round(3).to_string(index=False)); print(N.groupby("host").acc.mean().round(3).to_string())
N.to_csv(os.path.join(out, "size7_new_session_gpu.csv"), index=False)

print("\n== train on all six CPU hosts, test on each GPU host; and train on both GPUs, test on each CPU host")
rows = [{"train": "six CPU hosts", "test": h, "set": k, "acc": acc(iscpu, hw == h, c)}
        for h in GPU for k, c in SETS.items()]
rows += [{"train": "both GPU hosts", "test": h, "set": k, "acc": acc(isgpu, hw == h, c)}
         for h in CPU for k, c in SETS.items()]
C = pd.DataFrame(rows); print(C.round(3).to_string(index=False))
print(C.groupby(["train", "set"]).acc.agg(["mean", "min", "max"]).round(3).to_string())
C.to_csv(os.path.join(out, "cpu_gpu_pooled.csv"), index=False)

print("\n== size7 pairwise: each CPU host <-> each GPU host, and g5 <-> g6")
pr = []
for a in CPU + GPU:
    for b in CPU + GPU:
        if a == b or (a in CPU and b in CPU): continue
        g = "g5<->g6" if a in GPU and b in GPU else ("CPU->GPU" if a in CPU else "GPU->CPU")
        pr.append({"train": a, "test": b, "group": g, "acc": acc(hw == a, hw == b, SETS["size7"])})
P = pd.DataFrame(pr); print(P.groupby("group").acc.agg(["mean", "min", "max"]).round(3).to_string())
P.to_csv(os.path.join(out, "size7_pairwise_cpu_gpu.csv"), index=False)

print("\n== per-model token rate (response packets / duration), median, and factor relative to laptop A")
D["rate"] = D.meta_n_packets / D.meta_duration
rate = D.groupby(["model", "hw"]).rate.median().unstack()
fac = rate.div(rate["laptopA"], axis=0).drop(columns="laptopA")
print(rate.round(1).to_string()); print(fac.round(2).to_string())
for h in rate.columns:
    print(h, "rate order:", list(rate[h].sort_values(ascending=False).index))
rate.to_csv(os.path.join(out, "rate_median_by_model_host.csv"))
fac.to_csv(os.path.join(out, "speed_factor_vs_laptopA.csv"))
