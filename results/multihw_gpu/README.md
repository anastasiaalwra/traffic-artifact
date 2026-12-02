# results/multihw_gpu: GPU batch, r1 + r2 (seven EC2 types + laptop A)

The GPU batch of Amendment 1 (`plans/aws_hardware_transfer.md`): g5 (NVIDIA A10G) and g6 (NVIDIA
L4), both sessions, with both sessions of the five CPU types and laptop A. It tests the CPU <-> GPU
clause of H2 and fills the CPU <-> GPU cells of E3. It replaces the preliminary
[`../multihw_gpu_r1/`](../multihw_gpu_r1/README.md) (r1 only). The cross-session host probe over
the seven EC2 types is in [`../multihw_gpu_ec2/`](../multihw_gpu_ec2/README.md); packet-length-only
size, a classifier trained on all six CPU hosts, and the GPU token rates are in
[`../multihw_gpu_extra/`](../multihw_gpu_extra/README.md).

Run on 2 Dec 2026, 121 min on the laptop (alongside another analysis):

    python src/analysis/round4_transferability/evaluate_multi_hardware.py \
      --root <scratch root with the fourteen c*_r1, c*_r2, g*_r1, g*_r2 runs> \
      --domain laptopA=<git archive of 30cf00f>/datasets/dataset3_interleaved/csvs_interleaved/models \
      --out results/multihw_gpu --seeds 10 --plots --skip E5

- Script: as pre-registered in `46ad164` (unchanged since). E5 was skipped: H4 is tested over the
  five CPU types in `../multihw_cpu5/`.
- Data: `datasets/dataset5_multihw/`: CPU r1 `c998c1d`, CPU r2 `34f34c9`, GPU r1 `d6b5928`,
  GPU r2 `6aa4a55`, extracted with `git archive` from `a80efe0`. GPU N: g5_r1 600, g5_r2 599,
  g6_r1 599, g6_r2 599 (3 of 2,400 GPU captures unusable, see `datasets/dataset5_multihw/README.md`).
  Laptop A as in `../multihw/README.md`.
- Python 3.12.16, pandas 3.1.1, scikit-learn 1.9.1, numpy 2.5.5, matplotlib 3.11.2.
- Deviation: the two GPU sessions are on the same day, about 16.6 h apart (the plan puts r2 on a
  different day; the CPU sessions are about 28 h apart).

The CPU rows of E1 and E2 are identical to `../multihw/`. E3, E4 and E8 for the CPU hosts change,
because the GPU hosts are now domains too (for example, held-out all35 on c7a rises from 0.582 to
0.863 with g5 and g6 in training, while held-out timing stays near zero, 0.043 -> 0.028); the paper's
six-host table stays on `../multihw/`. Laptop A has one session, so E7 here is the pooled probe.

## Main numbers for the GPU hosts (prompt-disjoint, mean of 10 seeds, chance 0.167)

| | g5 all35 / size21 / timing14 | g6 all35 / size21 / timing14 |
|---|---|---|
| E1 within (mean of the two runs) | 0.998 / 0.914 / 0.988 | 1.000 / 0.940 / 0.999 |
| E2 new session (mean of r1 -> r2, r2 -> r1) | 0.999 / 0.922 / 0.981 | 0.998 / 0.932 / 0.997 |
| E3 from the other GPU | 0.776 / 0.932 / 0.441 | 0.684 / 0.947 / 0.362 |
| E4 held out (train on the other seven hosts) | 0.898 / 0.949 / 0.365 | 0.973 / 0.967 / 0.203 |
| E8 held out, z-scored | 0.986 / - / 0.531 | 0.999 / - / 0.639 |

- E3 timing, mean over the 12 directed pairs each: CPU -> GPU 0.189 (0.184-0.196), GPU -> CPU
  0.185 (0.180-0.187); CPU hosts across the two core layouts 0.190 (0.184-0.231); g5 <-> g6 0.36 and
  0.44. Size21: 0.93-0.95 in every direction (CPU -> GPU 0.941, GPU -> CPU 0.934, g5 <-> g6 0.939).
  All35: CPU -> GPU 0.282, GPU -> CPU 0.195, g5 <-> g6 0.73.
- E7 pooled (eight domains, session-confounded): timing 0.936, size21 0.132, all35 0.945, chance
  0.125.
- E8 median-IPT scaling, held out: g5 all35 0.998, timing 0.654; g6 0.999, 0.956.

## H2, CPU <-> GPU clause

H2: "size features transfer close to within-machine accuracy; timing features drop, most sharply
between CPU and GPU". Size transfers between CPU and GPU at 0.93-0.95 (size21), against 0.91-0.94
within the GPU hosts. Timing drops to chance between CPU and GPU (0.19), but no further than between
the two CPU core layouts (0.19), and less than between some CPU hosts of the same layout (c7g -> c7a
0.027). **The "most sharply between CPU and GPU" clause does not hold**; the preliminary r1 reading
(`../multihw_gpu_r1/`) is unchanged by r2.

Files: `summary.md` (all tables), `e1_within.csv`, `e2_replicate.csv`, `e3_pairwise.csv`,
`e4_loho.csv`, `e7_hw_probe.csv`, `e8_calibration.csv`, `e3_heatmap_*.png`, `e7_hw_probe.png`,
`features_*.csv` (feature caches), `run.log`.
