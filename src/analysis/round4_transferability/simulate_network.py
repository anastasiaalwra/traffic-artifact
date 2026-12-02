'''
Simulated network path on loopback captures.

All captures in the paper are taken on the loopback interface of the serving
host, without network delay or jitter. This script perturbs the per-packet
timestamps (and optionally merges packets) of existing capture CSVs, as a
passive observer behind a network path would see them, recomputes the same 35
features as evaluate_multi_hardware.py, and measures identification accuracy.

Network models (applied to the response packets of one capture):
  jitter        each packet gets an extra delay d ~ Exponential(scale); TCP delivers in
                order, so arrival_i = max(send_i + d_i, arrival_{i-1}). A constant base
                delay cancels in every feature and is omitted.
  jitter+merge  as jitter, then consecutive packets whose arrival gap is below MERGE_MS
                are merged into one (sizes summed, tokens concatenated, time of the last),
                as when a burst released from a queue is coalesced into one segment.

Tests (prompt-disjoint 5-fold, the fixed prompt -> fold map of evaluate_multi_hardware.py):
  realistic     train on clean loopback captures, test on network-perturbed ones
                (the attacker records on its own machine)
  matched       train and test on perturbed captures (what signal is left at all)

Feature subsets (Table 4 of the paper): size7, timing14, visible21, all35.

Usage:
  python3 simulate_network.py --models <run>/csvs_interleaved/models --out results/network_sim
'''

import argparse
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evaluate_multi_hardware import (  # noqa: E402  (same features, folds and classifier)
    N_PROMPT_FOLDS, PROMPT_RE, SPECIAL, features_of_csv, make_rf, stats)

SUBSETS = {
    "size7": list(range(0, 7)),
    "timing14": list(range(21, 35)),
    "visible21": list(range(0, 7)) + list(range(21, 35)),
    "all35": list(range(0, 35)),
}
LEVELS_MS = [0, 0.5, 1, 2, 5, 10, 20, 50]
MERGE_MS = 1.0
NOISE_SEEDS = [0, 1, 2]
RF_SEED = 42


def load(models_dir):
    recs = []
    for f in sorted(Path(models_dir).glob("*/*.csv")):
        m = PROMPT_RE.search(f.name)
        if not m:
            continue
        df = pd.read_csv(f, usecols=lambda c: c.strip() in ("frame.time_epoch", "tcp.len", "token"))
        df.columns = df.columns.str.strip()
        df = df[df["frame.time_epoch"].notna()]
        if len(df) == 0:
            continue
        recs.append(dict(model=f.parent.name, prompt=int(m.group(1)), path=str(f),
                         t=df["frame.time_epoch"].to_numpy(float),
                         L=df["tcp.len"].to_numpy(float),
                         tok=df["token"].to_numpy(object)))
    return recs


def _is_tok(x):
    return not (isinstance(x, float) and np.isnan(x))


def feats(t, L, tok):
    """The 35 features of evaluate_multi_hardware.features_of_csv, from arrays."""
    pl = L[~np.isnan(L)]
    tk = [str(x) for x in tok if _is_tok(x)]
    ts = [len(x.encode()) for x in tk]
    tsc = [len(x.encode()) for x in tk if not SPECIAL.search(x)]
    ip = np.concatenate([[0.0], np.diff(t)])
    dur = int(np.ceil(t.max() - t.min())) if len(t) > 1 else 1
    cnt, _ = np.histogram(t - t.min(), bins=np.arange(0, max(dur, 1) + 1, 1))
    return stats(pl) + stats(ts) + stats(tsc) + stats(ip) + stats(cnt)


def jitter(t, scale_s, rng):
    if scale_s <= 0:
        return t.copy()
    return np.maximum.accumulate(t + rng.exponential(scale_s, size=len(t)))


def merge(t, L, tok, window_s):
    if len(t) < 2:
        return t, L, tok
    start = np.concatenate([[True], np.diff(t) >= window_s])
    gid = np.cumsum(start) - 1
    n = gid[-1] + 1
    t2 = np.zeros(n); L2 = np.zeros(n); tok2 = np.empty(n, dtype=object); tok2[:] = np.nan
    for g in range(n):
        idx = np.where(gid == g)[0]
        t2[g] = t[idx[-1]]
        L2[g] = np.nansum(L[idx])
        parts = [str(x) for x in tok[idx] if _is_tok(x)]
        if parts:
            tok2[g] = "".join(parts)
    return t2, L2, tok2


def perturb(r, scenario, level_ms, rng):
    t = jitter(r["t"], level_ms / 1000.0, rng)
    L, tok = r["L"], r["tok"]
    if scenario == "jitter+merge":
        t, L, tok = merge(t, L, tok, MERGE_MS / 1000.0)
    return t, L, tok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--models", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    recs = load(a.models)
    y = np.array([r["model"] for r in recs])
    prompts = np.array(sorted({r["prompt"] for r in recs}))
    perm = np.random.RandomState(0).permutation(prompts)
    fold_of = {p: i % N_PROMPT_FOLDS for i, p in enumerate(perm)}
    fold = np.array([fold_of[r["prompt"]] for r in recs])
    print(f"{len(recs)} captures, {len(set(y))} models, {len(prompts)} prompts", flush=True)

    # check: features from arrays == features of the paper's extractor, on a few captures.
    # The CSV's stored ipt and the difference of the epoch timestamps differ by up to ~2e-7 s
    # (float precision of the epoch values), hence atol = 1 microsecond.
    for r in recs[:: max(1, len(recs) // 12)]:
        ref = np.array(features_of_csv(r["path"])[:35], dtype=float)
        got = np.array(feats(r["t"], r["L"], r["tok"]), dtype=float)
        assert np.allclose(ref, got, rtol=1e-6, atol=1e-6), ("feature mismatch", r["path"])
    print("feature check passed (array features == features_of_csv)", flush=True)

    Xc = np.array([feats(r["t"], r["L"], r["tok"]) for r in recs], dtype=float)

    # clean-trained forests, one per fold and subset (reused for every perturbation)
    clean = {}
    for k in range(N_PROMPT_FOLDS):
        tr = fold != k
        for s, cols in SUBSETS.items():
            clean[(k, s)] = make_rf(RF_SEED).fit(Xc[tr][:, cols], y[tr])

    rows, desc = [], []
    for scenario in ["jitter", "jitter+merge"]:
        for lev in LEVELS_MS:
            for ns in NOISE_SEEDS:
                rng = np.random.default_rng(1000 * ns + int(lev * 10))
                P = [perturb(r, scenario, lev, rng) for r in recs]
                Xp = np.array([feats(*p) for p in P], dtype=float)
                n_ratio = np.median([len(p[0]) / len(r["t"]) for p, r in zip(P, recs)])
                ipt_med = np.median([np.median(np.diff(p[0])) for p in P if len(p[0]) > 1])
                desc.append(dict(scenario=scenario, level_ms=lev, noise_seed=ns,
                                 median_packets_kept=n_ratio, median_ipt_ms=1000 * ipt_med))
                for s, cols in SUBSETS.items():
                    pr_real = np.empty(len(y), dtype=object); pr_match = np.empty(len(y), dtype=object)
                    for k in range(N_PROMPT_FOLDS):
                        tr, te = fold != k, fold == k
                        pr_real[te] = clean[(k, s)].predict(Xp[te][:, cols])
                        pr_match[te] = make_rf(RF_SEED).fit(Xp[tr][:, cols], y[tr]).predict(Xp[te][:, cols])
                    rows.append(dict(scenario=scenario, level_ms=lev, noise_seed=ns, subset=s,
                                     realistic=accuracy_score(y, pr_real), matched=accuracy_score(y, pr_match)))
                print(f"{scenario:13s} {lev:5.1f} ms seed {ns}  done ({time.time() - t0:.0f} s)", flush=True)

    res = pd.DataFrame(rows); res.to_csv(out / "accuracy.csv", index=False)
    d = pd.DataFrame(desc); d.to_csv(out / "descriptive.csv", index=False)
    agg = (res.groupby(["scenario", "level_ms", "subset"])[["realistic", "matched"]]
           .agg(["mean", "std"]).round(3))
    dd = d.groupby(["scenario", "level_ms"])[["median_packets_kept", "median_ipt_ms"]].mean().round(3)
    with open(out / "summary.md", "w") as fh:
        fh.write(f"# Simulated network path ({len(recs)} captures, chance {1 / len(set(y)):.3f})\n\n")
        fh.write("Accuracy, mean (std) over noise seeds " + str(NOISE_SEEDS) + "\n\n")
        fh.write(agg.to_string() + "\n\n## Descriptive\n\n" + dd.to_string() + "\n")
    print(agg.to_string()); print(dd.to_string())
    print(f"total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
