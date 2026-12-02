# results/multihw: multi-hardware analysis, r1 + r2 (five EC2 CPU types + laptop A)

The analysis of `plans/aws_hardware_transfer.md` §6, on both replicates of the five CPU types plus
laptop A (domains as in Amendment 1). The confirmatory verdicts on H1, H3 and H4 (over the five
CPU types only) are in [`../multihw_cpu5/`](../multihw_cpu5/README.md); this folder feeds the
six-host table and figure of the paper (Section 8.1).

Run on 1 Dec 2026, 75 min on the laptop:

    python src/analysis/round4_transferability/evaluate_multi_hardware.py \
      --root <scratch root with the ten c*_r1 and c*_r2 runs> \
      --domain laptopA=<git archive of 30cf00f>/datasets/dataset3_interleaved/csvs_interleaved/models \
      --out results/multihw --seeds 10 --plots

- Script: as pre-registered in `46ad164` (unchanged since).
- Data: `datasets/dataset5_multihw/<type>_r1` (`c998c1d`) and `<type>_r2` (`34f34c9`), extracted
  with `git archive` from `5e532af`; N = 598-600 per run (12 of 6,000 captures unusable, see
  `datasets/dataset5_multihw/README.md`). Laptop A: the 600 CSVs of `dataset3_interleaved` at `30cf00f`.
- Python 3.12.16, pandas 3.1.1, scikit-learn 1.9.1, numpy 2.5.5, matplotlib 3.11.2.

Laptop A has one session, so E7 here is the session-confounded pooled probe; the cross-session
probe is in `../multihw_cpu5/`.

## Main numbers (prompt-disjoint, mean of 10 seeds)

| host | within all35 | new session all35 / timing | held out all35 / size / timing | z-scored all35 |
|---|---|---|---|---|
| c6i | 0.996 | 0.787 / 0.572 | 0.954 / 0.945 / 0.388 | 0.998 |
| c7i | 0.997 | 0.971 / 0.880 | 0.982 / 0.939 / 0.757 | 0.997 |
| laptopA | 0.990 | - | 0.915 / 0.960 / 0.592 | 0.995 |
| c6g | 0.993 | 0.993 / 0.967 | 0.728 / 0.955 / 0.315 | 0.917 |
| c7g | 0.990 | 0.978 / 0.950 | 0.687 / 0.955 / 0.195 | 0.890 |
| c7a | 0.999 | 0.997 / 0.987 | 0.582 / 0.949 / 0.043 | 0.999 |

"New session" (E2) is the mean of r1 -> r2 and r2 -> r1. Within is the mean of the two runs' E1.

- Held-out all35: mean 0.808. Size: 0.94-0.96. Timing: 0.04-0.76.
- E3 timing, by core layout: 4 cores x 2 threads (c6i, c7i, A) among themselves 0.64; 8 x 1
  (c6g, c7g, c7a) among themselves 0.26; across 0.19. All35: 0.88, 0.48, 0.30.
- E5 (1 -> 5 training types): timing 0.30 -> 0.38, all35 0.44 -> 0.81.
- E7 (pooled, session-confounded): timing 0.93, size 0.18, chance 0.167.
- E8 z-score: all35 0.89-1.00 (mean 0.97), timing 0.55-0.91 (mean 0.79).

Files: `summary.md` has every table; one CSV per test; E3/E5/E7 plots; `features_<run>.csv` caches.
