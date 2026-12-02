# results/multihw_gpu_r1: preliminary GPU analysis (r1 only)

The GPU batch of Amendment 1 (`plans/aws_hardware_transfer.md`): g5 (NVIDIA A10G) and g6 (NVIDIA
L4), with the r1 runs of the five CPU types and laptop A. Preliminary: one session per type, and
GPU r2 is still to come, so the CPU <-> GPU clause of H2 is reported as this batch only once r2 is
in. E5 was skipped (H4 is tested in `../multihw_cpu5/`); E2 has no pairs; E7 is session-confounded.

Run on 1 Dec 2026, 68 min on the laptop:

    python src/analysis/round4_transferability/evaluate_multi_hardware.py \
      --root <scratch root with c6g_r1 c6i_r1 c7a_r1 c7g_r1 c7i_r1 g5_r1 g6_r1> \
      --domain laptopA=<git archive of 30cf00f>/datasets/dataset3_interleaved/csvs_interleaved/models \
      --out results/multihw_gpu_r1 --seeds 10 --plots --skip E5

Script and environment as in `../multihw/README.md`. GPU data: `68fc054` (N = 600 and 599).

## Main numbers (prompt-disjoint, mean of 10 seeds)

- E1 within: g5 0.997, g6 1.000 (timing 0.985, 0.999).
- E3 timing: CPU -> GPU 0.19, GPU -> CPU 0.18 (chance 0.167), the same as across the two CPU core
  layouts (0.19); g5 <-> g6 0.36 and 0.45. Size: 0.93 in every direction, CPU <-> GPU included.
- E4 LOHO all35 (eight domains): g5 0.932, g6 0.965; CPU hosts 0.686 (c7a) to 0.983 (c6i).
  Timing LOHO: g5 0.370, g6 0.223.
- E7 (pooled): timing 0.932, size 0.126, chance 0.125.
- E8 z-score all35: 0.85-1.00 on every held-out host (g5 0.981, g6 0.997).

Reading for H2's CPU <-> GPU clause ("most sharply between CPU and GPU"): timing does fall to
chance between CPU and GPU, but no further than between the two CPU core layouts.
