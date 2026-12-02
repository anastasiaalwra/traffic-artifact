# results/multihw_cpu5: confirmatory analysis, five EC2 CPU types, r1 + r2

Amendment 1 of `plans/aws_hardware_transfer.md` tests H1, H3 and H4 over the five CPU types, with
"1...k-1 training types" meaning 1-4 for H4. This run leaves laptop A out, so that every domain
has two sessions and E7 runs in its cross-replicate mode (train on one session of every type, test
on the other). The six-host run with laptop A is [`../multihw/`](../multihw/README.md).

Run on 1 Dec 2026, 53 min on the laptop:

    python src/analysis/round4_transferability/evaluate_multi_hardware.py \
      --root <scratch root with the ten c*_r1 and c*_r2 runs> \
      --out results/multihw_cpu5 --seeds 10 --plots

Script, data and environment as in `../multihw/README.md` (feature caches copied from there).

## Verdicts (prompt-disjoint, mean of 10 seeds)

| | Hypothesis | Result | Verdict |
|---|---|---|---|
| H1 | LOHO all35 >= 0.9 | mean 0.778; c6i 0.945, c7i 0.960, c6g 0.693, c7g 0.684, c7a 0.608 | **fails** |
| H2 | size transfers close to within; timing drops | size LOHO 0.939-0.954 (within 0.914-0.929); timing 0.032-0.727 | **holds** (CPU part) |
| H3 | hardware probe: timing succeeds, size near chance | cross-replicate: timing 0.751, size 0.199, chance 0.200 | **holds** |
| H4 | timing LOHO improves with more training types | 1 -> 4 types: 0.263, 0.296, 0.318, 0.331 (all35: 0.422 -> 0.775) | **holds** (small gain) |

Also: E2 new session timing c6i 0.572, c7i 0.880, c6g 0.967, c7g 0.950, c7a 0.987; E3 timing
4x2 among themselves 0.68, 8x1 0.26, across 0.19; E8 z-score all35 0.88-1.00 (mean 0.96),
timing 0.55-0.87 (mean 0.76). The pooled probe of `../multihw/` (0.93) falls to 0.75 once the
sessions are kept apart.
