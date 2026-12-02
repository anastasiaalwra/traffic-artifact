# Datasets

Four datasets, captured in the order below. Each one fixed a problem in the previous, so reading them in sequence tells the story of how the capture protocol evolved — from a leaky pilot to the clean, canonical dataset used for the results, plus an encrypted variant.


|No. Dataset     |   Folder                 |   Capture Scheme                           |   Thesis            | Used for                                |
|----------------|--------------------------|--------------------------------------------|---------------------|-----------------------------------------|
|       1        |`dataset1_cumulative`     |capture *k* replays prompts 1..*k* (overlap)|    §3.2             |size-split check (signal ≠ capture size) |       
|       2        |`dataset2_single_prompt`  |  1 prompt = 1 capture                      |    §6.1             |cross-machine (machine A + machine B)    |
|       3        |`dataset3_interleaved`    |  **canonical**, N=600                      |    §4, §5, §6.2     |classification/characterization results  |
|       4        |`dataset4_tls`            |like #3, with a TLS proxy                   |    §7               |fingerprint survives TLS                 |


**CSVs are committed** (`csvs*/models/<model>/*.csv`) so the analysis reproduces without re-capturing. **Raw PCAPs are not in Git**. Each capture reads `prompts.jsonl` (first 100 lines of the Kaggle prompt set) at run time; the exact 100 used are frozen in each dataset's `provenance*/prompts_used.jsonl`.

All six models run on CPU via Ollama. Generation uses Ollama's **default** sampling (temperature / `num_predict` not set).


## dataset1_cumulative — pilot (§3.2)

The first capture replayed a growing prompt set: capture *k* contained prompts 1..*k*. This conflated per-prompt traffic and introduced a size dependency. A size-based train/test split (`src/analysis/round2_classification/test1_size_split.py`, `test2_features.py`) confirmed the signal was **not** just an artifact of capture size — which motivated the single-prompt redesign.

- `llm_file_capturing.py` — sends prompts, captures PCAPs (uses `models.py`, `utility_functions.py`).
- `pcap_to_csv_filtering_decrypted.py` — filters `http && tcp.srcport == 11434`, writes `csvs/models/`.
- `models.py`, `utility_functions.py` — model list + tshark helpers (library).

```bash
cd datasets/dataset1_cumulative
python3 llm_file_capturing.py
python3 pcap_to_csv_filtering_decrypted.py
```

## dataset2_single_prompt — single-prompt + cross-machine (§6.1)

One prompt = one PCAP = one sample (N=100/model), removing the overlap. This dataset was **captured on two machines** so we can train on one and test on the other:

- `csvs_single/models/` — machine A
- `csvs_single_B/models/` — machine B (same models/prompts/code, different CPU)

The cross-machine analysis (`src/analysis/round4_transferability/`) runs on these two folders.

- `capture_single_prompt.py` — 1 prompt = 1 PCAP.
- `pcaps_to_csv_single.py` — PCAP → CSV with the fixed JSON parser.

```bash
cd datasets/dataset2_single_prompt
python3 capture_single_prompt.py 100
python3 pcaps_to_csv_single.py
# machine B: repeat on the second machine, place its csvs in csvs_single_B/models/
```

## dataset3_interleaved — canonical dataset, N=600 (§4, §5, §6.2)

To remove any effect of capture order (thermal drift, background load), models are **interleaved**: cycled in rotating order across several passes, with a warm-up capture per model discarded. **This is the dataset behind all the main results** (characterization, classification, ablation, byte decomposition). An interleaved cross-machine run on machine B was attempted but came out degraded on low RAM hardware, so it is **not** used. Thus, the cross-machine result is single-prompt only.

- `capture_interleaved.py` — interleaved single-prompt capture.
- `pcaps_to_csv_interleaved.py` — PCAP → CSV (fixed parser).
- `provenance_interleaved/` — machine A provenance.

```bash
cd datasets/dataset3_interleaved
python3 capture_interleaved.py --passes 5 --per-pass 20   # 5 x 20 = 100/model
python3 pcaps_to_csv_interleaved.py
```

## dataset4_tls — encrypted (§7)

A `socat` TLS proxy (self-signed cert) sits in front of Ollama; the client connects over TLS on port 8443 and the proxy forwards to Ollama's HTTP port. Because the payload is encrypted, the CSVs keep only what an eavesdropper sees: packet size (`tcp.len`) and timing. `classify_tls.py` builds the 21
encryption-visible features and compares TLS vs HTTP accuracy.

First generate your own key/cert (the private key is never committed) and start the proxy:

```bash
openssl req -x509 -newkey rsa:2048 -nodes -keyout tls/key.pem -out tls/cert.pem -days 365 -subj "/CN=localhost"
socat OPENSSL-LISTEN:8443,reuseaddr,fork,cert=tls/cert.pem,key=tls/key.pem,verify=0 TCP:127.0.0.1:11434
```

Then capture and classify:

```bash
cd datasets/dataset4_tls
python3 capture_tls.py 100
python3 pcaps_to_csv_tls.py
python3 classify_tls.py csvs_tls/models ../dataset3_interleaved/csvs_interleaved/models
```


## Provenance

Each dataset stores full provenance under `provenance*/` (hardware, OS, software versions, Ollama model digests, per-file checksums, the exact prompts). It is generated by one parameterized script, run from inside the dataset folder:

```bash
# e.g. for the interleaved dataset (machine A)
cd datasets/dataset3_interleaved
bash ../../src/provenance/collect_provenance.sh 100 provenance_interleaved csvs_interleaved/models pcaps_interleaved/slms experiment_params.md
```

The `PROVENANCE.md` files are what establish the cross-machine equivalence in §6.1: both machines use identical model digests, the same prompt hashes, and the same capture/feature-extraction code.