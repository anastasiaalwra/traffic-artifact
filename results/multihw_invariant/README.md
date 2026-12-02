# results/multihw_invariant: invariant features and packet-length size on the six CPU hosts

Feeds Section 8.3 of the paper (simple invariant features), the packet-length-only size range in
Section 8.1 and Figure 10, and the per-model speed factors in the Discussion. It replaces the
two-laptop (machine A / machine B) version of that analysis.

Run on 2 Dec 2026 from the feature caches of `../multihw/` (r1 + r2 of the five EC2 CPU types,
plus laptop A):

    python src/analysis/round4_transferability/evaluate_invariant_six_hosts.py \
      results/multihw results/multihw_invariant

Protocol as `evaluate_multi_hardware.py`: fixed prompt -> fold map (seed-0 permutation), 5 prompt
folds, Random Forest with 200 trees and depth 10, seeds 42-51; both sessions of each EC2 type pooled.
Invariant features as `analyze_time_feature_from_cross_machine_check.py` part 5: verbosity (response
packets), CV of the IPTs, p75/p25 of the IPTs.
Python 3.9.6, scikit-learn 1.6.1, numpy 1.22.0, pandas 1.5.3, scipy 1.11.4 (system Python with user site-packages).

## Main numbers (chance 0.167)

| features | within host | held-out host (leave one out) |
|---|---|---|
| verbosity + CV + p75/p25 | 0.66-0.95 (mean 0.80) | 0.30-0.48 (mean 0.40) |
| verbosity | 0.35-0.38 (0.37) | 0.41-0.46 (0.42) |
| CV + p75/p25 | 0.49-0.90 (0.66) | 0.16-0.28 (0.23) |
| packet length (7) | 0.87-0.90 (0.89) | 0.90-0.91 (0.91) |

- Pairwise, CV + p75/p25: 0.25 between hosts of the same core layout, 0.22 across layouts.
- Median CV per model varies up to 14-fold across hosts; KS p < 0.01 for 14-15 of 15 host pairs
  for every model. On c7g the median CV exceeds 1 for granite3.1-moe and tinyllama.
- Median verbosity per model varies by at most 20% across hosts.
- Speed factor (median token rate relative to laptop A): 0.90-3.27; on c7g 1.45-3.07.

Files: `run.log` (all tables), `invariant6_within_loho.csv`, `invariant6_pairwise.csv`,
`size7_within_loho.csv`, `cv_median_by_model_host.csv`, `cv_ks_pairs.csv`,
`rate_median_by_model_host.csv`, `speed_factor_vs_laptopA.csv`.
