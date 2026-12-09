# Lost in Transfer: What Network Fingerprints of Language Models Actually Measure

This repository contains the capture code, the extracted per-packet CSVs, the
analysis scripts and the result tables behind every number in the paper.

**Setting.** A passive observer sees the traffic between a client and a server that runs one of six
small language models (`falcon3:1b`, `granite3.1-moe:1b`, `deepseek-r1:1.5b`, `tinyllama`, `gemma2:2b`,
`qwen:1.8b`), served by Ollama (and, for one experiment, llama.cpp's `llama-server`). A Random Forest
(200 trees, depth 10) classifies the model from 35 traffic features (5 groups x 7 statistics); 21 of them
(packet length, inter-packet time, packets per second) remain visible under TLS.

**Main finding.** The in-setup accuracy (~99%) does not mean the model is identifiable in general.
Timing features depend on the model *and the host* (they fail across CPU core layouts and between CPU
and GPU); packet-size features mostly reflect *how the server frames each token* (they survive a change
of host but fall to chance on another server or endpoint).

## Repository layout

```
.
├── README.md                    this file
├── datasets/                    captured data (CSVs) + the capture code of each dataset
│   ├── dataset1_cumulative/       pilot (cumulative prompts per capture)
│   ├── dataset2_single_prompt/    1 prompt = 1 capture; earlier two-laptop pilot (not used in the paper)
│   ├── dataset3_interleaved/      canonical in-setup dataset, N = 600 (laptop A)
│   ├── dataset4_tls/              same protocol through a TLS proxy
│   └── dataset5_multihw/          AWS EC2 hosts: 5 CPU types + 2 GPU types, two sessions each (r1, r2)
├── experiments_e2e3/            server / endpoint experiment (Ollama /api/generate, renamed models
│                                + /api/chat, llama.cpp /v1/chat/completions)
├── results/                     result tables of the transfer experiments (CSV + summary.md)
├── figures/                     paper figures (PDF + PNG)
└── src/
    ├── analysis/round1_characterization/   traffic characterization
    ├── analysis/round2_classification/     pilot classification and size-split check
    ├── analysis/round3_evaluation/         ablation, feature importance, parser check, tree
    ├── analysis/round4_transferability/    cross-host, GPU, invariant features, network simulation
    ├── aws/                     scripts that launched the EC2 captures
    ├── setup/                   dependencies and model download
    └── provenance/              provenance generator
```

## Where each part of the paper comes from

| Paper section | Data | Code | Output |
|---|---|---|---|
| §6 Traffic characterization (Figs. on verbosity, rate, IPT, packet size) | `dataset3_interleaved` | `src/analysis/round1_characterization/`, `round4_transferability/packet_size_decomposition.py` | `figures/` |
| §7.1 In-setup identification, ablation, tree | `dataset3_interleaved` | `src/analysis/round3_evaluation/` | printed + `figures/` |
| §7.2 Under TLS | `dataset4_tls`, `dataset3_interleaved` | `datasets/dataset4_tls/classify_tls.py` | printed |
| §8.1 Timing is host dependent | `dataset3_interleaved` (machine A), `dataset5_multihw` (CPU) | `evaluate_multi_hardware.py`, `paper_fig_multihw.py` | `results/multihw*/`, `figures/multihw_transfer.*` |
| §8.2 Timing does not transfer to GPU hosts | `dataset5_multihw` (g5, g6) | `evaluate_gpu_hosts.py` | `results/multihw_gpu*/` |
| §8.3 Size is server dependent | `experiments_e2e3/` | `capture_e2e3.py`, `pcaps_to_csv_e2e3.py`, `analyze_e2e3.py` | `experiments_e2e3/e2e3_out/` |
| §8.4 Simulated network jitter | `dataset3_interleaved` | `simulate_network.py` | `results/network_sim/` |
| §8.5 Simple invariant features | `dataset5_multihw` (CPU) | `evaluate_invariant_six_hosts.py` | `results/multihw_invariant/` |

The `round4_transferability` scripts are in `src/analysis/round4_transferability/`. Each script's
header states its exact usage.

## Data

The analysis reads **CSV files** (one per capture, one row per packet), committed inside each dataset
folder (`csvs*/models/<model>/*.csv`). They reproduce every result **without** re-capturing traffic.
The CSVs of the server experiment are compressed (`experiments_e2e3/csvs_*.tar.xz`); extract them in
place before running `analyze_e2e3.py`.

The raw packet captures (pcaps) are too large for this repository and are available on request.
The CSVs of the pilot dataset (`dataset1_cumulative`, about 7.8 GB, not used in the paper) are not
included in this repository; its capture and conversion code is.

Prompts: the first 100 prompts of the *AI-Generated Prompts Dataset* by Anthony Therrien
(<https://www.kaggle.com/datasets/anthonytherrien/ai-generated-prompts-dataset>), same order for every
model, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The exact prompts
used are in each dataset's `provenance*/prompts_used.jsonl`; the SHA-256 of that file and of the full
dataset are in the corresponding `PROVENANCE.md`.

## Quick start

```bash
pip install -r src/setup/requirements.txt

# in-setup ablation from the committed CSVs (no capture needed)
cd datasets/dataset3_interleaved
python3 ../../src/analysis/round3_evaluation/ablation_single.py
cd ../..

# cross-host transfer on the EC2 CPU hosts
python3 src/analysis/round4_transferability/evaluate_multi_hardware.py \
    --root datasets/dataset5_multihw --out results/multihw

# server / endpoint experiment
cd experiments_e2e3
tar -xJf csvs_alias_chat.tar.xz && tar -xJf csvs_llamacpp_chat.tar.xz
python3 analyze_e2e3.py
```

To capture new data (requires `tshark` and Ollama; `bash src/setup/system_dependencies.sh` and
`bash src/setup/pull_models.sh`), see [`datasets/README.md`](datasets/README.md).

## Provenance

Every capture run records hardware, OS, software versions, Ollama model digests, prompt hashes and
per-file checksums under its `provenance*` folder (`PROVENANCE.md`). Host and user names in these
records were replaced with `anon`. Some files refer to pre-registration plans (`plans/`) and to the
paper sources (`paper/`); these are not included in this repository.

## TLS experiment

The TLS proxy (`dataset4_tls`) uses a self-signed certificate generated locally; the private key is not
committed. See `datasets/README.md` for the two commands that create it.

## Notes

- Section numbers refer to the submitted paper. Some older READMEs inside `src/` and `datasets/`
  refer to the sections of an earlier report; the table above is the authoritative mapping.
- All randomness is seeded (Random Forest seed 42; multi-host experiments seeds 42–51 with a fixed
  prompt-to-fold map).

## License

The prompt files (`**/prompts_used.jsonl`) contain the first 100 prompts of the AI-Generated Prompts
Dataset by Anthony Therrien, stored as JSON lines, and are distributed under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The rest of this repository is licensed
under the terms in [`LICENSE`](LICENSE).
