# results/multihw_gpu_extra: GPU hosts, supplementary analyses

Supplements the pre-registered E1-E8 of [`../multihw_gpu/`](../multihw_gpu/README.md) for the
paper's GPU subsection (`sec:gpu`, "Timing Does Not Transfer to GPU Hosts", with Table `tab:gpu`): packet-length-only size, which
`evaluate_multi_hardware.py` does not test (its size21 includes the cleartext token groups), a
classifier trained on all six CPU hosts and tested on each GPU host (and the reverse), and the
per-model token rates on the GPU hosts. Not pre-registered.

Run on 2 Dec 2026 from the feature caches of `../multihw_gpu/` (r1 + r2 of the seven EC2 types,
plus laptop A):

    python -u src/analysis/round4_transferability/evaluate_gpu_hosts.py \
      results/multihw_gpu results/multihw_gpu_extra

Protocol as `evaluate_invariant_six_hosts.py` (`../multihw_invariant/`): fixed prompt -> fold map
(seed-0 permutation), 5 prompt folds, Random Forest with 200 trees and depth 10, seeds 42-51;
both sessions of each EC2 type pooled, except in the new-session test. Same environment as
`../multihw_gpu/` (Python 3.12.16, scikit-learn 1.9.1).

## Main numbers (prompts disjoint, mean of 10 seeds, chance 0.167)

| test | g5 | g6 |
|---|---|---|
| size7 within host (both sessions pooled) | 0.886 | 0.891 |
| size7 new session (mean of r1 -> r2, r2 -> r1) | 0.876 | 0.882 |
| size7 held out (train on the other seven hosts) | 0.912 | 0.912 |
| six CPU hosts -> GPU: all35 / size7 / timing14 | 0.621 / 0.908 / 0.192 | 0.619 / 0.910 / 0.188 |

- Both GPU hosts -> each CPU host: all35 0.184-0.187, timing14 0.184-0.187, size7 0.884-0.909.
  A classifier trained on the GPUs relies on timing alone, so it is at chance on every CPU host
  even with all features.
- size7 for comparison on the six CPU hosts (`../multihw_invariant/`): within 0.87-0.90, held out
  0.90-0.91.

Files: `run.log` (all tables), `size7_within_loho_gpu.csv`, `size7_new_session_gpu.csv`,
`cpu_gpu_pooled.csv`, `size7_pairwise_cpu_gpu.csv`, `rate_median_by_model_host.csv`,
`speed_factor_vs_laptopA.csv`.
