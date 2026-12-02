# PROVENANCE - Traffic Classification in AI Agents

- Generated: 2026-09-26T18:51:58+03:00
- Hostname: anon
- User: anon
- N samples/model: 100

## 1. Hardware

CPU:
```
Architecture:                         x86_64
CPU(s):                               8
Model name:                           AMD Ryzen 5 7520U with Radeon Graphics
Thread(s) per core:                   2
Core(s) per socket:                   4
```

- Logical cores (nproc): 8
- RAM: 7.4 GB
- Architecture: x86_64
- GPU: no NVIDIA detected -> Ollama ran on CPU

## 2. OS / Environment

- OS: Ubuntu 26.04 LTS
- Kernel: Linux 6.6.87.2-microsoft-standard-WSL2
- Environment: WSL2 (Windows host)

## 3. Software / Versions

- Python: Python 3.14.4
- tshark: TShark (Wireshark) 4.6.4.
- capinfos: Capinfos (Wireshark) 4.6.4.
- ollama (cli): ollama version is 0.32.5
- ollama (server): {"version":"0.32.5"}
- Key libs:
    - joblib==1.5.3
    - matplotlib==3.11.1
    - numpy==2.5.1
    - pandas==3.0.5
    - requests==2.34.2
    - scikit-learn==1.9.0
    - scipy==1.18.0
- Full pip freeze: provenance_interleaved/pip_freeze.txt

## 4. Ollama & Models (versions/digests)

ollama list:
```
NAME                 ID              SIZE      MODIFIED    
qwen:1.8b            b6e8ec2e7126    1.1 GB    8 weeks ago    
gemma2:2b            8ccf136fdd52    1.6 GB    8 weeks ago    
deepseek-r1:1.5b     e0979632db5a    1.1 GB    8 weeks ago    
granite3.1-moe:1b    3269ce3e31ea    1.4 GB    8 weeks ago    
falcon3:1b           5449d006a9c7    1.8 GB    8 weeks ago    
tinyllama:latest     2644915ede35    637 MB    8 weeks ago    
```

- Per-model details: provenance_interleaved/ollama_show/*.txt

## 5. Experiment parameters

- Capture: capture_interleaved.py - 1 prompt = 1 pcap = 1 sample, interface `lo`, N=100/model.
- Ollama API: /api/generate, stream=true. temperature/num_predict were NOT set -> Ollama DEFAULTS.
- Capture timings: start_settle=1.0s, close_settle=2.0s, kill_wait=2.0s.
- Features: 35 = 5 groups x 7 statistics.
  - Groups: packet_length, token_size, token_size_cleaned, ipts, packets_per_sec.
  - Statistics: mean, std, min, max, median, p25, p75.
- Random Forest: n_estimators=200, max_depth=10, random_state=42, n_jobs=-1.
- Split: train_test_split 80/20, random_state=42.
- Cross-validation: StratifiedKFold(5, shuffle=True, random_state=42).
- Parser: json.JSONDecoder().raw_decode() (fixed).

## 6. Prompts used

- prompts.jsonl sha256: 02d0d87e42021599d84b616ad77731e4c8226bcb6833c4b5cfd1b1b004e2c45e
- Total lines: 173574
- The exact first 100 prompts: provenance_interleaved/prompts_used.jsonl
  (sha256: c702ae6d44c9a6dc077bf256c4a31e0862eedd383500a0b14be06cf2ef6b107f)

## 7. Git (code version)

- Commit: 50e7175613f2f452b00669388366fe843dff4382
- Branch: single-prompt-evaluation
- Remote: https://github.com/<org>/<repo>.git

## 8. CSV manifests (checksums)

- csvs_interleaved/models: 600 files, 119.8 MB  ->  provenance_interleaved/manifest_csvs_interleaved.csv
- csvs/models: 577 files, 5692.7 MB  ->  provenance_interleaved/manifest_csvs_old.csv

## 9. PCAP metadata (capinfos)

- pcaps_interleaved/slms: 600 pcaps  ->  provenance_interleaved/capinfos_pcaps_interleaved.csv
- pcaps/slms: 572 pcaps  ->  provenance_interleaved/capinfos_pcaps_old.csv

## 10. Samples per model (csvs_interleaved)

- deepseek-r1_1.5b: 100 CSV
- falcon3_1b: 100 CSV
- gemma2_2b: 100 CSV
- granite3.1-moe_1b: 100 CSV
- qwen_1.8b: 100 CSV
- tinyllama: 100 CSV

