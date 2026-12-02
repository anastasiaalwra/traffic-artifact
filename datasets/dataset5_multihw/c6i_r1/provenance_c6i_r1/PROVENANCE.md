# PROVENANCE - Traffic Classification in AI Agents

- Generated: 2026-11-30T06:27:40+00:00
- Hostname: ip-172-31-87-250
- User: root
- N samples/model: 100

## 1. Hardware

CPU:
```
Architecture:                            x86_64
CPU(s):                                  8
Model name:                              Intel(R) Xeon(R) Platinum 8375C CPU @ 2.90GHz
BIOS Model name:                         Intel(R) Xeon(R) Platinum 8375C CPU @ 2.90GHz  CPU @ 2.9GHz
Thread(s) per core:                      2
Core(s) per socket:                      4
```

- Logical cores (nproc): 8
- RAM: 15.3 GB
- Architecture: x86_64
- GPU: no NVIDIA detected -> Ollama ran on CPU

## 2. OS / Environment

- OS: Ubuntu 24.04.5 LTS
- Kernel: Linux 7.0.0-1018-aws

## 3. Software / Versions

- Python: Python 3.12.3
- tshark: TShark (Wireshark) 4.2.2 (Git v4.2.2 packaged as 4.2.2-1.1build3).
- capinfos: Capinfos (Wireshark) 4.2.2 (Git v4.2.2 packaged as 4.2.2-1.1build3).
- ollama (cli): ollama version is 0.32.5
- ollama (server): {"version":"0.32.5"}
- Key libs:
    - joblib==1.6.0
    - matplotlib==3.11.2
    - numpy==2.5.5
    - pandas==3.1.1
    - requests==2.34.2
    - scikit-learn==1.9.1
    - scipy==1.18.1
- Full pip freeze: provenance_c6i_r1/pip_freeze.txt

## 4. Ollama & Models (versions/digests)

ollama list:
```
NAME                 ID              SIZE      MODIFIED    
qwen:1.8b            b6e8ec2e7126    1.1 GB    4 hours ago    
gemma2:2b            8ccf136fdd52    1.6 GB    4 hours ago    
deepseek-r1:1.5b     e0979632db5a    1.1 GB    4 hours ago    
granite3.1-moe:1b    3269ce3e31ea    1.4 GB    4 hours ago    
falcon3:1b           5449d006a9c7    1.8 GB    4 hours ago    
tinyllama:latest     2644915ede35    637 MB    4 hours ago    
```

- Per-model details: provenance_c6i_r1/ollama_show/*.txt

## 5. Experiment parameters

- Run: c6i_r1
- Capture: capture_interleaved.py --passes 5 --per-pass 20 - 1 prompt = 1 pcap = 1 sample, interface `lo`, N=100/model.
- Ollama API: /api/generate, stream=true. temperature/num_predict NOT set -> Ollama DEFAULTS.
- Capture timings: start_settle=1.0s, close_settle=2.0s, kill_wait=2.0s.
- EC2 instance type: c6i.2xlarge
- EC2 AMI: ami-0b9493369813fed42
- EC2 availability zone: us-east-1b
- Ollama version pin: 0.32.5
- Model digests: all 6 model IDs match laptop A (provenance_interleaved/ollama_list.txt)
- Plan: plans/aws_hardware_transfer.md

## 6. Prompts used

- prompts.jsonl sha256: e8739eb732246471f28f1b82fcf7f6129420253fcc109cf67ec7c77c281cc0a7
- Total lines: 100
- The exact first 100 prompts: provenance_c6i_r1/prompts_used.jsonl
  (sha256: c702ae6d44c9a6dc077bf256c4a31e0862eedd383500a0b14be06cf2ef6b107f)

## 7. Git (code version)

- Commit: ef90f7f26ac1a3c5014a4fd9db140fc59e03dfd8
- Branch: HEAD
- Remote: https://github.com/<org>/<repo>.git

## 8. CSV manifests (checksums)

- csvs_interleaved/models: 600 files, 117.2 MB  ->  provenance_c6i_r1/manifest_csvs.csv

## 9. PCAP metadata (capinfos)

- pcaps_interleaved/slms: 600 pcaps  ->  provenance_c6i_r1/capinfos_pcaps.csv

## 10. Samples per model

- deepseek-r1_1.5b: 100 CSV
- falcon3_1b: 100 CSV
- gemma2_2b: 100 CSV
- granite3.1-moe_1b: 100 CSV
- qwen_1.8b: 100 CSV
- tinyllama: 100 CSV

