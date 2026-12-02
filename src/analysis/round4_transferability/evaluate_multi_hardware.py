'''
Multi-hardware transfer evaluation (plans/aws_hardware_transfer.md, tests E1-E8).

Generalises evaluate_cross_machine.py from 2 machines to N hardware types,
each captured in one or more runs (replicates, e.g. c7i_r1 and c7i_r2).

A run is a folder <model>/<model>_single_<prompt>.csv, i.e. the output of the
pcap -> csv converters (csvs_interleaved/models, csvs_single/models, ...).
Run names follow <hw>_r<k>; runs that share <hw> are replicates of the same
hardware type. A name without _r<k> is treated as replicate 1.

Usage:
  # auto-discover <root>/<run>/csvs_interleaved/models (or <root>/<run>/models)
  python3 evaluate_multi_hardware.py --root datasets/dataset5_multihw --out results/multihw

  # explicit runs (repeat --domain)
  python3 evaluate_multi_hardware.py \
      --domain A=datasets/dataset2_single_prompt/csvs_single/models \
      --domain B=datasets/dataset2_single_prompt/csvs_single_B/models --out results/ab

Tests (all written to --out as CSV + summary.md):
  E1 within one run, 5-fold CV with folds grouped by prompt     -> ceiling
  E2 same hardware, train on one replicate, test on another     -> session baseline
  E3 pairwise hardware transfer matrix, train i -> test j
  E4 leave-one-hardware-out (LOHO): train on all other hardware, test on the held-out one
  E5 LOHO accuracy vs number of training hardware types         -> diversity curve
  E6 every test above is run per feature set (all35, size21, timing14, meta3, invariant3)
  E7 hardware probe: predict the hardware type (pooled over models)
  E8 unlabelled calibration of the test hardware (per-run z-score / median-IPT scaling), then LOHO

Cross-hardware tests (E2-E5, E7, E8) are run with prompt-disjoint folds: a
fixed split of the 100 prompts into 5 folds, train on 4 folds of the training
hardware, test on the 5th fold of the test hardware. This stops the classifier
from recognising a prompt it already saw on another machine. E3/E4 are also
reported with shared prompts (train on everything, test on everything), which is
what evaluate_cross_machine.py does, for comparison with Section 6.1.
'''

import argparse
import itertools
import os
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score


# ---------------------------------------------------------------------------
# Features: identical 35 to evaluate_cross_machine.py, plus meta3 + invariant3
# ---------------------------------------------------------------------------

SPECIAL = re.compile(r'(\\.|[\s]|[^\w])')
PROMPT_RE = re.compile(r'_single_(\d+)\.csv$')
REPLICATE_RE = re.compile(r'^(.*)_r(\d+)$')

FEATURE_NAMES = (
    [f"{g}_{s}" for g in ["packet_length", "token_size", "token_size_cleaned", "ipts", "packets_per_sec"]
     for s in ["mean", "std", "min", "max", "median", "p25", "p75"]]
    + ["meta_n_packets", "meta_bytes", "meta_duration"]          # CSV-derived (response packets only)
    + ["inv_verbosity", "inv_cv_ipt", "inv_ratio_p75_p25"]       # as analyze_time_feature_..._check.py part 5
)

FEATURE_SETS = {
    "all35": list(range(0, 35)),
    "size21": list(range(0, 21)),      # packet_length, token_size, token_size_cleaned
    "timing14": list(range(21, 35)),   # ipts, packets_per_sec
    "meta3": list(range(35, 38)),
    "invariant3": list(range(38, 41)),
}
IPT_COLS = list(range(21, 28))
PPS_COLS = list(range(28, 35))

N_PROMPT_FOLDS = 5


def stats(a):
    """7 statistics for a list of numbers (empty -> seven zeros)."""
    if len(a) == 0:
        return [0] * 7
    a = np.asarray(a, dtype=float)
    return [np.mean(a), np.std(a), np.min(a), np.max(a),
            np.median(a), np.percentile(a, 25), np.percentile(a, 75)]


def features_of_csv(path):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()

    pl = df["tcp.len"].dropna().values
    tk = df["token"].dropna().astype(str).values
    ts = [len(t.encode()) for t in tk]
    tsc = [len(t.encode()) for t in tk if not SPECIAL.search(t)]
    ip = df["ipt"].dropna().values
    tm = df["frame.time_epoch"].dropna().values
    if len(tm) == 0:
        return None

    dur = int(np.ceil(tm.max() - tm.min())) if len(tm) > 1 else 1
    cnt, _ = np.histogram(tm - tm.min(), bins=np.arange(0, max(dur, 1) + 1, 1))
    f35 = stats(pl) + stats(ts) + stats(tsc) + stats(ip) + stats(cnt)

    meta = [float(len(df)), float(np.nansum(pl)), float(tm.max() - tm.min())]

    ipp = ip[ip > 0]
    if len(ipp) >= 2:
        mean = ipp.mean()
        cv = ipp.std() / mean if mean > 0 else 0.0
        p25, p75 = np.percentile(ipp, [25, 75])
        ratio = p75 / p25 if p25 > 0 else 0.0
    else:
        cv, ratio = 0.0, 0.0
    inv = [float(len(df)), cv, ratio]

    return f35 + meta + inv


def load_run(name, root, cache_dir):
    """Return a DataFrame with one row per sample: model, prompt, features."""
    cache = cache_dir / f"features_{name}.csv" if cache_dir else None
    if cache and cache.exists():
        return pd.read_csv(cache)

    rows = []
    for m in sorted(os.listdir(root)):
        d = Path(root) / m
        if not d.is_dir():
            continue
        for c in sorted(d.glob("*.csv")):
            mm = PROMPT_RE.search(c.name)
            if not mm:
                continue
            f = features_of_csv(c)
            if f is None:
                continue
            rows.append([m, int(mm.group(1))] + f)
    df = pd.DataFrame(rows, columns=["model", "prompt"] + FEATURE_NAMES)
    if cache:
        df.to_csv(cache, index=False)
    return df


def discover(root):
    runs = {}
    for r in sorted(Path(root).iterdir()):
        for sub in ["csvs_interleaved/models", "models"]:
            if (r / sub).is_dir():
                runs[r.name] = r / sub
                break
    return runs


def split_name(name):
    m = REPLICATE_RE.match(name)
    return (m.group(1), int(m.group(2))) if m else (name, 1)


# ---------------------------------------------------------------------------
# Data container
# ---------------------------------------------------------------------------

class Data:
    def __init__(self, runs, cache_dir):
        frames = []
        for name, path in runs.items():
            df = load_run(name, path, cache_dir)
            hw, rep = split_name(name)
            df.insert(0, "run", name)
            df.insert(1, "hw", hw)
            df.insert(2, "rep", rep)
            frames.append(df)
            print(f"  {name:24s} hw={hw:12s} rep={rep}  samples={len(df)}  ({path})")
        self.df = pd.concat(frames, ignore_index=True)
        self.X = self.df[FEATURE_NAMES].to_numpy(dtype=float)
        self.models = sorted(self.df["model"].unique())
        self.y = self.df["model"].map({m: i for i, m in enumerate(self.models)}).to_numpy()
        self.run = self.df["run"].to_numpy()
        self.hw = self.df["hw"].to_numpy()
        self.rep = self.df["rep"].to_numpy()
        self.hws = sorted(self.df["hw"].unique())
        self.runs = list(runs.keys())

        # Fixed prompt -> fold map, shared by every run (seeded permutation).
        prompts = np.array(sorted(self.df["prompt"].unique()))
        perm = np.random.RandomState(0).permutation(prompts)
        fold_of = {p: i % N_PROMPT_FOLDS for i, p in enumerate(perm)}
        self.fold = self.df["prompt"].map(fold_of).to_numpy()

    def runs_of(self, hw):
        return sorted(self.df.loc[self.df["hw"] == hw, "run"].unique())


# ---------------------------------------------------------------------------
# Core evaluation
# ---------------------------------------------------------------------------

def make_rf(seed):
    return RandomForestClassifier(n_estimators=200, max_depth=10, random_state=seed, n_jobs=-1)


def transfer(D, X, y, train_mask, test_mask, cols, seed, disjoint):
    """Train on train_mask rows, predict test_mask rows. Returns (y_true, y_pred)."""
    yt, yp = [], []
    if disjoint:
        for f in range(N_PROMPT_FOLDS):
            tr = train_mask & (D.fold != f)
            te = test_mask & (D.fold == f)
            if tr.sum() == 0 or te.sum() == 0:
                continue
            clf = make_rf(seed).fit(X[tr][:, cols], y[tr])
            yt.append(y[te]); yp.append(clf.predict(X[te][:, cols]))
    else:
        clf = make_rf(seed).fit(X[train_mask][:, cols], y[train_mask])
        yt.append(y[test_mask]); yp.append(clf.predict(X[test_mask][:, cols]))
    return np.concatenate(yt), np.concatenate(yp)


def bootstrap_ci(yt, yp, n=1000, seed=0):
    rng = np.random.RandomState(seed)
    correct = (yt == yp).astype(float)
    idx = rng.randint(0, len(correct), size=(n, len(correct)))
    accs = correct[idx].mean(axis=1)
    return np.percentile(accs, 2.5), np.percentile(accs, 97.5)


def evaluate(D, X, y, train_mask, test_mask, cols, seeds, disjoint):
    """Accuracy / macro-F1 over seeds, plus a bootstrap CI on the first seed."""
    accs, f1s, ci = [], [], (np.nan, np.nan)
    for i, s in enumerate(seeds):
        yt, yp = transfer(D, X, y, train_mask, test_mask, cols, s, disjoint)
        accs.append(accuracy_score(yt, yp))
        f1s.append(f1_score(yt, yp, average="macro"))
        if i == 0:
            ci = bootstrap_ci(yt, yp)
    return {"acc_mean": np.mean(accs), "acc_sd": np.std(accs), "ci_lo": ci[0], "ci_hi": ci[1],
            "f1_mean": np.mean(f1s), "n_test": int(test_mask.sum()), "n_seeds": len(seeds)}


def within_run(D, X, y, run, cols, seeds):
    """E1: prompt-grouped 5-fold CV inside one run."""
    m = D.run == run
    return evaluate(D, X, y, m, m, cols, seeds, disjoint=True)


# ---------------------------------------------------------------------------
# Calibration (E8): unlabelled, per run
# ---------------------------------------------------------------------------

def calibrate(D, X, how):
    Xc = X.copy()
    for r in D.runs:
        m = D.run == r
        if how == "zscore":
            mu = Xc[m].mean(axis=0)
            sd = Xc[m].std(axis=0)
            sd[sd == 0] = 1.0
            Xc[m] = (Xc[m] - mu) / sd
        elif how == "median_ipt":
            # Scale timing by this run's typical gap: IPT stats / k, packets-per-sec stats * k,
            # with k = median over samples of the per-sample median IPT (col ipts_median).
            k = np.median(X[m][:, 25])
            if k > 0:
                Xc[np.ix_(m, IPT_COLS)] = X[np.ix_(m, IPT_COLS)] / k
                Xc[np.ix_(m, PPS_COLS)] = X[np.ix_(m, PPS_COLS)] * k
    return Xc


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", help="folder with one sub-folder per run (<hw>_r<k>)")
    ap.add_argument("--domain", action="append", default=[], metavar="NAME=PATH",
                    help="add a run explicitly (repeatable)")
    ap.add_argument("--out", required=True, help="output folder")
    ap.add_argument("--seeds", type=int, default=5, help="Random Forest seeds (42, 43, ...)")
    ap.add_argument("--feature-sets", default=",".join(FEATURE_SETS),
                    help="comma-separated subset of: " + ", ".join(FEATURE_SETS))
    ap.add_argument("--max-combos", type=int, default=20,
                    help="E5: max training-hardware combinations per (held-out, size)")
    ap.add_argument("--skip", default="", help="comma-separated tests to skip, e.g. E5,E8")
    ap.add_argument("--plots", action="store_true", help="write E3/E5/E7 figures")
    args = ap.parse_args()

    runs = {}
    if args.root:
        runs.update(discover(args.root))
    for spec in args.domain:
        name, path = spec.split("=", 1)
        runs[name] = Path(path)
    if len(runs) < 2:
        sys.exit("need at least two runs (--root or --domain)")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    seeds = [42 + i for i in range(args.seeds)]
    fsets = {k: FEATURE_SETS[k] for k in args.feature_sets.split(",")}
    skip = set(s.strip().upper() for s in args.skip.split(",") if s.strip())

    print("Runs:")
    D = Data(runs, out)
    X, y = D.X, D.y
    print(f"\nhardware types: {D.hws}   models: {D.models}   chance = {1 / len(D.models):.3f}\n")
    summary = []

    def log(df, name, title):
        df.to_csv(out / f"{name}.csv", index=False)
        txt = df.to_string(index=False, float_format=lambda v: f"{v:.3f}")
        print(f"== {title} ==\n{txt}\n")
        summary.append(f"## {title}\n\n```\n{txt}\n```\n")

    # E1 within run ---------------------------------------------------------
    if "E1" not in skip:
        rows = []
        for r in D.runs:
            for fs, cols in fsets.items():
                rows.append({"run": r, "feature_set": fs, **within_run(D, X, y, r, cols, seeds)})
        log(pd.DataFrame(rows), "e1_within", "E1 within run (prompt-grouped 5-fold CV)")

    # E2 same hardware, different replicate --------------------------------
    if "E2" not in skip:
        rows = []
        for hw in D.hws:
            rs = D.runs_of(hw)
            for a, b in itertools.permutations(rs, 2):
                for fs, cols in fsets.items():
                    res = evaluate(D, X, y, D.run == a, D.run == b, cols, seeds, disjoint=True)
                    rows.append({"hw": hw, "train": a, "test": b, "feature_set": fs, **res})
        if rows:
            log(pd.DataFrame(rows), "e2_replicate", "E2 same hardware, new session (prompt-disjoint)")
        else:
            print("E2 skipped: no hardware type has two replicates\n")

    # E3 pairwise matrix -----------------------------------------------------
    if "E3" not in skip:
        rows = []
        for disjoint in [True, False]:
            for i, j in itertools.permutations(D.hws, 2):
                for fs, cols in fsets.items():
                    res = evaluate(D, X, y, D.hw == i, D.hw == j, cols, seeds, disjoint)
                    rows.append({"train_hw": i, "test_hw": j, "prompts": "disjoint" if disjoint else "shared",
                                 "feature_set": fs, **res})
        e3 = pd.DataFrame(rows)
        log(e3, "e3_pairwise", "E3 pairwise hardware transfer")

    # E4 leave-one-hardware-out --------------------------------------------
    if "E4" not in skip and len(D.hws) >= 2:
        rows = []
        for disjoint in [True, False]:
            for h in D.hws:
                for fs, cols in fsets.items():
                    res = evaluate(D, X, y, D.hw != h, D.hw == h, cols, seeds, disjoint)
                    rows.append({"held_out": h, "prompts": "disjoint" if disjoint else "shared",
                                 "feature_set": fs, **res})
        log(pd.DataFrame(rows), "e4_loho", "E4 leave-one-hardware-out")

    # E5 diversity curve -----------------------------------------------------
    if "E5" not in skip and len(D.hws) >= 3:
        rows = []
        rng = np.random.RandomState(0)
        for h in D.hws:
            others = [o for o in D.hws if o != h]
            for k in range(1, len(others) + 1):
                combos = list(itertools.combinations(others, k))
                if len(combos) > args.max_combos:
                    combos = [combos[i] for i in rng.choice(len(combos), args.max_combos, replace=False)]
                for combo in combos:
                    tr = np.isin(D.hw, combo)
                    for fs, cols in fsets.items():
                        res = evaluate(D, X, y, tr, D.hw == h, cols, seeds[:1], disjoint=True)
                        rows.append({"held_out": h, "n_train_hw": k, "train_hw": "+".join(combo),
                                     "feature_set": fs, **res})
        e5 = pd.DataFrame(rows)
        e5.to_csv(out / "e5_diversity_raw.csv", index=False)
        agg = (e5.groupby(["feature_set", "n_train_hw"])["acc_mean"]
                 .agg(["mean", "std", "count"]).reset_index())
        log(agg, "e5_diversity", "E5 LOHO accuracy vs number of training hardware types (prompt-disjoint)")

    # E7 hardware probe ------------------------------------------------------
    if "E7" not in skip:
        yh = pd.Series(D.hw).map({h: i for i, h in enumerate(D.hws)}).to_numpy()
        reps = sorted(set(D.rep))
        cross_rep = len(reps) >= 2 and all(len(D.runs_of(h)) >= 2 for h in D.hws)
        rows = []
        for fs, cols in fsets.items():
            if cross_rep:
                # train on one replicate of every hardware type, test on another (no session leakage)
                accs = []
                for a, b in itertools.permutations(reps[:2], 2):
                    res = evaluate(D, X, yh, D.rep == a, D.rep == b, cols, seeds, disjoint=True)
                    accs.append(res["acc_mean"])
                rows.append({"feature_set": fs, "mode": "cross-replicate", "acc_mean": np.mean(accs)})
            else:
                allm = np.ones(len(yh), bool)
                res = evaluate(D, X, yh, allm, allm, cols, seeds, disjoint=True)
                rows.append({"feature_set": fs, "mode": "pooled CV (session-confounded)", "acc_mean": res["acc_mean"]})
        e7 = pd.DataFrame(rows)
        e7["chance"] = 1 / len(D.hws)
        log(e7, "e7_hw_probe", "E7 hardware probe (label = hardware type)")

    # E8 calibration ---------------------------------------------------------
    if "E8" not in skip and len(D.hws) >= 2:
        rows = []
        for how in ["zscore", "median_ipt"]:
            Xc = calibrate(D, X, how)
            for h in D.hws:
                for fs in [f for f in ["all35", "timing14"] if f in fsets]:
                    res = evaluate(D, Xc, y, D.hw != h, D.hw == h, fsets[fs], seeds, disjoint=True)
                    rows.append({"calibration": how, "held_out": h, "feature_set": fs, **res})
        log(pd.DataFrame(rows), "e8_calibration", "E8 LOHO after unlabelled per-run calibration (prompt-disjoint)")

    (out / "summary.md").write_text(
        "# Multi-hardware evaluation\n\n"
        f"Runs: {', '.join(D.runs)}  \nModels: {', '.join(D.models)}  \n"
        f"Seeds: {seeds}  \nChance (models): {1 / len(D.models):.3f}\n\n" + "\n".join(summary))

    if args.plots:
        make_plots(out, D, fsets)
    print(f"written to {out}/")


def make_plots(out, D, fsets):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    p = out / "e3_pairwise.csv"
    if p.exists():
        e3 = pd.read_csv(p)
        for fs in [f for f in ["all35", "timing14", "size21"] if f in fsets]:
            sub = e3[(e3.prompts == "disjoint") & (e3.feature_set == fs)]
            M = sub.pivot(index="train_hw", columns="test_hw", values="acc_mean").reindex(index=D.hws, columns=D.hws)
            fig, ax = plt.subplots(figsize=(1.1 * len(D.hws) + 2, 1.0 * len(D.hws) + 1.5))
            im = ax.imshow(M.values, vmin=0, vmax=1, cmap="viridis")
            ax.set_xticks(range(len(D.hws)), D.hws, rotation=45, ha="right")
            ax.set_yticks(range(len(D.hws)), D.hws)
            ax.set_xlabel("test hardware"); ax.set_ylabel("train hardware")
            for (i, j), v in np.ndenumerate(M.values):
                if not np.isnan(v):
                    ax.text(j, i, f"{v:.2f}", ha="center", va="center", color="w" if v < 0.6 else "k", fontsize=8)
            fig.colorbar(im, ax=ax, label="accuracy")
            ax.set_title(f"E3 transfer, {fs}")
            fig.tight_layout(); fig.savefig(out / f"e3_heatmap_{fs}.png", dpi=200); plt.close(fig)

    p = out / "e5_diversity.csv"
    if p.exists():
        e5 = pd.read_csv(p)
        fig, ax = plt.subplots(figsize=(5, 3.5))
        for fs, g in e5.groupby("feature_set"):
            ax.errorbar(g.n_train_hw, g["mean"], yerr=g["std"].fillna(0), marker="o", capsize=3, label=fs)
        ax.axhline(1 / len(D.models), ls=":", c="grey", label="chance")
        ax.set_xlabel("training hardware types"); ax.set_ylabel("accuracy on held-out hardware")
        ax.set_ylim(0, 1.02); ax.legend(fontsize=7)
        fig.tight_layout(); fig.savefig(out / "e5_diversity.png", dpi=200); plt.close(fig)

    p = out / "e7_hw_probe.csv"
    if p.exists():
        e7 = pd.read_csv(p)
        fig, ax = plt.subplots(figsize=(5, 3.2))
        ax.bar(e7.feature_set, e7.acc_mean)
        ax.axhline(e7.chance.iloc[0], ls=":", c="grey", label="chance")
        ax.set_ylabel("hardware-ID accuracy"); ax.set_ylim(0, 1.02); ax.legend(fontsize=7)
        fig.tight_layout(); fig.savefig(out / "e7_hw_probe.png", dpi=200); plt.close(fig)


if __name__ == "__main__":
    main()
