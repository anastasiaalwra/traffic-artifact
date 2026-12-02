"""
Analysis of E2/E3 against the thesis baseline (interleaved dataset, SAME prompts only).
Only features visible to an observer of encrypted traffic are used (packet size + timing),
built exactly like the thesis features (7 statistics per group).

Usage:  python3 analyze_e2e3.py            (uses every csvs_<condition>/ that exists)
Output: e2e3_out/*.csv and printed tables.
"""
import os, re, json
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, GroupKFold, cross_val_score
from sklearn.metrics import accuracy_score

REPO = Path(__file__).resolve().parent.parent
BASE = REPO / "datasets/dataset3_interleaved/csvs_interleaved/models"
CONDS = ["alias_generate", "alias_chat", "llamacpp_chat"]
OUT = Path("e2e3_out"); OUT.mkdir(exist_ok=True)
SETS = {"size7": list(range(0, 7)), "timing14": list(range(7, 21)), "enc21": list(range(21))}

def st(a):
    if len(a) == 0: return [0.0] * 7
    a = np.asarray(a, float)
    return [a.mean(), a.std(), a.min(), a.max(), np.median(a), np.percentile(a, 25), np.percentile(a, 75)]

def load(root, max_prompt=None):
    rows = []
    for mdir in sorted(p for p in Path(root).iterdir() if p.is_dir()):
        for f in sorted(mdir.glob("*.csv")):
            k = int(re.search(r"(\d+)$", f.stem).group(1))
            if max_prompt and k > max_prompt: continue
            df = pd.read_csv(f, usecols=lambda c: c.strip() in ("frame.time_epoch", "tcp.len", "ipt", "payload_text"))
            df.columns = df.columns.str.strip()
            t = df["frame.time_epoch"].dropna().values
            if len(t) == 0: continue
            pl = df["tcp.len"].values.astype(float)
            ipt = df["ipt"].fillna(0).values
            dur = int(np.ceil(t.max() - t.min())) if len(t) > 1 else 1
            cnt, _ = np.histogram(t - t.min(), bins=np.arange(0, max(dur, 1) + 1, 1))
            pt = df["payload_text"].fillna("").astype(str) if "payload_text" in df else pd.Series([], dtype=str)
            rows.append(dict(model=mdir.name, prompt=k, X=st(pl) + st(ipt) + st(cnt),
                             n_pkts=len(pl), med_pkt=float(np.median(pl[pl > 20])) if (pl > 20).any() else np.nan,
                             max_pkt=float(pl.max()), pps_med=float(np.median(cnt)) if len(cnt) else np.nan,
                             dur=float(t.max() - t.min()),
                             has_context=bool(pt.str.contains('"context":\\[').any())))
    return rows

def arr(rows):
    return (np.array([r["X"] for r in rows]), np.array([r["model"] for r in rows]),
            np.array([r["prompt"] for r in rows]))

rf = lambda: RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, n_jobs=-1)

def main():
    data = {c: load(f"csvs_{c}/models") for c in CONDS if Path(f"csvs_{c}/models").exists()}
    if not data:
        raise SystemExit("no csvs_<condition>/ folders found; run pcaps_to_csv_e2e3.py first")
    nmax = max(r["prompt"] for rows in data.values() for r in rows)
    data = {"baseline_ollama_generate": load(BASE, nmax), **data}
    print(f"prompts used: 1..{nmax}")

    # 1) descriptive: per condition, per model
    desc = []
    for c, rows in data.items():
        df = pd.DataFrame(rows)
        for m, g in df.groupby("model"):
            desc.append(dict(condition=c, model=m, n=len(g), packets=g.n_pkts.median(),
                             token_pkt_bytes=g.med_pkt.median(), last_big_pkt=g.max_pkt.median(),
                             pps_median=g.pps_med.median(), duration_s=g.dur.median(),
                             captures_with_context=int(g.has_context.sum())))
    desc = pd.DataFrame(desc); desc.to_csv(OUT / "descriptive.csv", index=False)
    print("\n== per-model descriptives ==\n" + desc.round(1).to_string(index=False))
    print("\n== generation-rate ranking (slowest -> fastest, median packets/sec) ==")
    for c, g in desc.groupby("condition", sort=False):
        print(f"  {c:26s} " + " < ".join(g.sort_values("pps_median").model))

    # 2) within-condition accuracy
    rows = []
    for c, d in data.items():
        X, y, g = arr(d)
        for s, cols in SETS.items():
            rows.append(dict(condition=c, features=s, n=len(y),
                             kfold5=cross_val_score(rf(), X[:, cols], y, cv=StratifiedKFold(5, shuffle=True, random_state=42)).mean(),
                             prompt_heldout=cross_val_score(rf(), X[:, cols], y, cv=GroupKFold(5), groups=g).mean()))
    within = pd.DataFrame(rows); within.to_csv(OUT / "within_condition.csv", index=False)
    print("\n== within-condition accuracy (encrypted-visible features only) ==\n" + within.round(3).to_string(index=False))

    # 3) transfer: train on one condition, test on another
    pairs = [("baseline_ollama_generate", "llamacpp_chat"), ("llamacpp_chat", "baseline_ollama_generate"),
             ("alias_chat", "llamacpp_chat"), ("llamacpp_chat", "alias_chat"),
             ("baseline_ollama_generate", "alias_chat")]
    rows = []
    for a, b in pairs:
        if a not in data or b not in data: continue
        Xa, ya, _ = arr(data[a]); Xb, yb, _ = arr(data[b])
        for s, cols in SETS.items():
            rows.append(dict(train=a, test=b, features=s,
                             accuracy=accuracy_score(yb, rf().fit(Xa[:, cols], ya).predict(Xb[:, cols]))))
    tr = pd.DataFrame(rows); tr.to_csv(OUT / "transfer.csv", index=False)
    print("\n== transfer (train -> test) ==\n" + tr.round(3).to_string(index=False))

    
    # 3b) size-only confusion matrix within each new condition (which models stay separable?)
    from sklearn.model_selection import cross_val_predict
    from sklearn.metrics import confusion_matrix
    for c in ["alias_chat", "llamacpp_chat"]:
        if c not in data: continue
        X, y, _ = arr(data[c])
        p = cross_val_predict(rf(), X[:, SETS["size7"]], y, cv=StratifiedKFold(5, shuffle=True, random_state=42))
        labs = sorted(set(y))
        cm = pd.DataFrame(confusion_matrix(y, p, labels=labs), index=labs, columns=[l[:6] for l in labs])
        cm.to_csv(OUT / f"confusion_size7_{c}.csv")
        print(f"\n== size-only confusion matrix, {c} (rows = true) ==\n" + cm.to_string())

    # 4) sanity checks
    print("\n== sanity ==")
    for c in CONDS:
        p = Path(f"pcaps_{c}/echoed_name_lengths.json")
        if p.exists(): print(f"  {c}: echoed model-name lengths per model {json.load(open(p))}")
    print("  captures containing a \"context\" array (expected: >0 only for *generate):")
    print("  " + desc.groupby("condition").captures_with_context.sum().to_string().replace("\n", "\n  "))

if __name__ == "__main__":
    main()
