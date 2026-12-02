# results/network_sim: simulated network path on loopback captures (machine A)

All captures in the paper are taken on loopback. This folder asks what a network path between
the server and the observer would do, by perturbing the per-packet timestamps (and optionally
merging packets) of existing captures and recomputing the paper's 35 features.

Run on 2 Dec 2026, 6 min on the laptop:

    python3 src/analysis/round4_transferability/simulate_network.py \
      --models <git archive of HEAD>/datasets/dataset3_interleaved/csvs_interleaved/models \
      --out results/network_sim

- Data: machine A, Ollama-gen, the 600 interleaved captures of `datasets/dataset3_interleaved`.
- Features, prompt -> fold map (5 prompt-disjoint folds) and Random Forest (200 trees, depth 10,
  seed 42) are imported from `evaluate_multi_hardware.py`. The script first checks that its
  features from arrays equal `features_of_csv` on a sample of captures (tolerance 1 us, the float
  precision of the stored epoch timestamps).
- Network models, per capture:
  - **jitter**: each packet gets an extra delay ~ Exponential(scale), delivered in order
    (`arrival_i = max(send_i + d_i, arrival_{i-1})`). A constant base delay cancels and is omitted.
  - **jitter+merge**: jitter, then consecutive packets less than 1 ms apart on arrival are merged
    into one (sizes summed, tokens concatenated), as when a burst released from a queue is coalesced.
- Tests: **realistic** = train on clean loopback captures, test on perturbed ones (the attacker
  records on its own machine); **matched** = train and test on perturbed captures.
- Scales 0, 0.5, 1, 2, 5, 10, 20, 50 ms; 3 noise seeds (std over seeds below 0.02 everywhere).
  For scale: the median gap between response packets is about 45 ms (per-capture median, then median).

## Main numbers (mean of 3 noise seeds, chance 0.167)

Realistic (train clean, test perturbed):

| scale | timing14 | size7 | visible21 | timing14 (+merge) | size7 (+merge) | visible21 (+merge) |
|---|---|---|---|---|---|---|
| 0 ms | 0.942 | 0.870 | 0.992 | 0.933 | 0.850 | 0.992 |
| 2 ms | 0.932 | 0.870 | 0.991 | 0.934 | 0.857 | 0.991 |
| 5 ms | 0.890 | 0.870 | 0.990 | 0.888 | 0.859 | 0.989 |
| 10 ms | 0.864 | 0.870 | 0.989 | 0.861 | 0.826 | 0.989 |
| 20 ms | 0.806 | 0.870 | 0.986 | 0.678 | 0.617 | 0.980 |
| 50 ms | 0.597 | 0.870 | 0.899 | 0.248 | 0.382 | 0.354 |

Matched (train and test perturbed): timing14 stays at 0.91-0.94 up to 50 ms with jitter alone
(0.78 at 50 ms with merging); visible21 at 0.97-0.99 everywhere.

Fraction of packets left after merging: 0.99 up to 10 ms, 0.94 at 20 ms, 0.70 at 50 ms.

## Reading

- Jitter alone leaves size untouched and costs timing little up to a few ms (0.94 -> 0.93 at 2 ms),
  more beyond (0.89 at 5 ms, 0.81 at 20 ms, 0.60 at 50 ms). The visible set holds at 0.99 up to
  10-20 ms because size carries it.
- Merging hurts only when jitter is large enough to bunch packets (20 ms and up); then size and
  timing both fail for a clean-trained classifier (visible 0.35 at 50 ms).
- A classifier trained on captures with the same network conditions recovers almost everything
  (matched), so the network mostly adds a train/test mismatch, as the host does.

## Caveats

- A model, not a network: delays are i.i.d. per packet. Real queueing delays are correlated over
  time, which would distort the gaps less; loss, retransmission and TCP's reaction to delay are
  not modelled. 50 ms of i.i.d. jitter on 45 ms gaps is an extreme case.
- One host (machine A) and one server (Ollama-gen).
- Merging is applied after the 1 ms window only; real coalescing depends on the stack (GRO, Nagle,
  TLS record packing).

Files: `accuracy.csv` (every scenario x scale x seed x subset), `descriptive.csv`, `summary.md`, `run.log`.
