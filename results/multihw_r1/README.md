# results/multihw_r1: preliminary multi-hardware analysis (r1 only)

Output of `evaluate_multi_hardware.py` on replicate r1 of `datasets/dataset5_multihw` plus laptop A.
Preliminary: each hardware type has one session, so E2 (replicate stability) was skipped and the
E7 hardware probe cannot separate hardware from session. The pre-registered analysis
(`plans/aws_hardware_transfer.md`) runs on r1 + r2 and writes to `results/multihw/`.

Run on 30 Nov 2026, 55 min on the laptop:

    python src/analysis/round4_transferability/evaluate_multi_hardware.py \
      --root datasets/dataset5_multihw \
      --domain laptopA=<checkout of 30cf00f>/datasets/dataset3_interleaved/csvs_interleaved/models \
      --out results/multihw_r1 --seeds 10 --plots

- Script: as pre-registered in `46ad164` (unchanged since).
- Data: the five `*_r1` runs from `3701ad3` (N = 598-600 each; the 5 empty CSVs are skipped, see
  `datasets/dataset5_multihw/README.md`). Laptop A: the 600 CSVs of `dataset3_interleaved` at `30cf00f`.
- Python 3.12.16, pandas 3.1.1, scikit-learn 1.9.1, numpy 2.5.5 (as on the AWS instances).

Files: `summary.md` has every table; one CSV per test (`e1_within`, `e3_pairwise`, `e4_loho`,
`e5_diversity` and `_raw`, `e7_hw_probe`, `e8_calibration`); E3/E5/E7 plots. `features_<run>.csv`
are the per-sample feature tables, which the script reuses as a cache when re-run into this folder.
