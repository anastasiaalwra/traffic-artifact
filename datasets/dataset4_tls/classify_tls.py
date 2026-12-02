import os
import sys
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import StratifiedKFold, cross_val_score


def stats(a):
    if len(a) == 0:
        return [0.0] * 7
    a = np.asarray(a, dtype=float)
    return [np.mean(a), np.std(a), np.min(a), np.max(a),
            np.median(a), np.percentile(a, 25), np.percentile(a, 75)]


def extract(root):
    """Build 21 features per capture: packet_length (tcp.len),
    ipts (gaps), packets_per_sec (per-second counts)."""
    X, y = [], []
    root = Path(root)
    for m in sorted(os.listdir(root)):
        d = root / m
        if not d.is_dir():
            continue
        for c in d.glob("*.csv"):
            df = pd.read_csv(c)
            df.columns = df.columns.str.strip()
            pl = df["tcp.len"].dropna().values
            tm = df["frame.time_epoch"].dropna().values
            if len(tm) < 2:
                continue
            ip = np.diff(np.sort(tm))                 # inter-packet times
            dur = int(np.ceil(tm.max() - tm.min())) or 1
            cnt, _ = np.histogram(tm - tm.min(), bins=np.arange(0, dur + 1, 1))
            X.append(stats(pl) + stats(ip) + stats(cnt))   # 7+7+7 = 21
            y.append(m)
    return np.array(X), np.array(y)


# column indices within the 21-vector
SIZE   = list(range(0, 7))    # packet_length
TIMING = list(range(7, 21))   # ipts + packets_per_sec


def rf5(X, y):
    le = LabelEncoder()
    yv = le.fit_transform(y)
    clf = RandomForestClassifier(200, max_depth=10, random_state=42, n_jobs=-1)
    cv = StratifiedKFold(5, shuffle=True, random_state=42)
    return cross_val_score(clf, X, yv, cv=cv).mean()


def report(name, X, y):
    print(f"\n{name}  (N={len(y)})")
    print(f"  ALL 21 (size+timing) : {rf5(X, y):.3f}")
    print(f"  timing features (14)     : {rf5(X[:, TIMING], y):.3f}")
    print(f"  size features (7)        : {rf5(X[:, SIZE], y):.3f}")


def main():
    tls_root  = sys.argv[1] if len(sys.argv) > 1 else "csvs_tls/models"
    http_root = sys.argv[2] if len(sys.argv) > 2 else "csvs_interleaved/models"

    Xt, yt = extract(tls_root)
    Xh, yh = extract(http_root)
    if len(yt) == 0:
        print(f"No TLS data under {tls_root}")
        return

    print("=" * 56)
    print("Does the fingerprint survive TLS?  (21 encryption visible features)")
    print("=" * 56)
    report("TLS", Xt, yt)
    if len(yh):
        report("HTTP (cleartext, same features)", Xh, yh)


if __name__ == "__main__":
    main()
