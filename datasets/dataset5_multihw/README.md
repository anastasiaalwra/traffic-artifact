# dataset5_multihw: cross-hardware runs on AWS

Plan: [`plans/aws_hardware_transfer.md`](../../plans/aws_hardware_transfer.md) (Amendments 1 and 2).
Each `<type>_r<k>/` holds `csvs_interleaved/models/` and `provenance_<type>_r<k>/`; the PCAPs,
`run_capture.log` and `boot.log` of each run stay in `s3://<bucket>/<type>_r<k>/`.

## Replicate r1 (30 Nov 2026)

All five runs: commit `ef90f7f`, Ollama 0.32.5, `--passes 5 --per-pass 20` (100 prompts per model),
rc=0, model digests match laptop A. Launched together at 02:02 UTC from CloudShell (us-east-1).

| Run | Instance type | CPU (provenance) | Capture time | Finished (UTC) |
|---|---|---|---|---|
| c6g_r1 | c6g.2xlarge | Graviton2 (Neoverse-N1), 8 cores | 8,901 s | 04:42 |
| c7g_r1 | c7g.2xlarge | Graviton3 (Neoverse-V1), 8 cores | 10,437 s | 05:06 |
| c7a_r1 | c7a.2xlarge | AMD EPYC 9R14, 8 cores, SMT off | 11,659 s | 05:24 |
| c7i_r1 | c7i.2xlarge | Intel Xeon Platinum 8488C, 4 cores × 2 threads | 15,051 s | 06:22 |
| c6i_r1 | c6i.2xlarge | Intel Xeon Platinum 8375C, 4 cores × 2 threads | 15,311 s | 06:27 |

### Usable samples

A sample is usable when its CSV has at least one response packet; `evaluate_multi_hardware.py`
skips the others (`features_of_csv` returns `None`).

| Run | deepseek-r1 | falcon3 | gemma2 | granite3.1-moe | qwen | tinyllama | N |
|---|---|---|---|---|---|---|---|
| c6g_r1 | 100 | 100 | 100 | 100 | 100 | 99 | 599 |
| c6i_r1 | 100 | 99 | 100 | 100 | 100 | 100 | 599 |
| c7a_r1 | 100 | 99 | 100 | 100 | 100 | 100 | 599 |
| c7g_r1 | 100 | 98 | 100 | 100 | 100 | 100 | 598 |
| c7i_r1 | 100 | 100 | 100 | 100 | 100 | 100 | 600 |

5 of 3,000 captures are unusable (machine B in the paper: 6 of 600).

| Run | Sample | What happened |
|---|---|---|
| c7g_r1 | falcon3_1b_single_1 | No pcap was written. The run's first capture; the whole sample took only about 5 s. |
| c7g_r1 | falcon3_1b_single_2 | Capture started about 10 s late: no SYN, no request, only the tail of the response, so the converter found no HTTP packets. |
| c7a_r1 | falcon3_1b_single_1 | Same late start (the run's first capture). |
| c6i_r1 | falcon3_1b_single_1 | Same late start (the run's first capture). |
| c6g_r1 | tinyllama_single_28 | Capture complete (SYN, request, `HTTP/1.1 200`; SHA-256 matches provenance), but tshark 4.2.2 on the instance returned no `http` packets for it. tshark 4.6.8 finds 466. The pcap is in S3, so the CSV could be rebuilt. |

The late starts hit the run's first capture, which is always falcon3 because every run uses the
same seeded model order. Cause not confirmed: tshark started in 0.15-0.22 s in the boot-time
warm-up (`boot.log`), so the delay comes later, when the capture phase begins after the model
downloads. It also happened in smoke run 3 (c7g, 29 Nov), not in smoke run 4 (c7g) or the c7i
smoke run.

Suggested wording for the paper, in the style of the machine-B sentence:
> Of the 3,000 AWS captures in r1, 5 were unusable (N = 598-600 per hardware type): four
> captures, all at the start of a run, began after the request had already been sent, and in one
> the HTTP stream was not dissected although the capture was complete.

## GPU replicate r1 (1 Dec 2026)

The GPU batch of Amendment 1, after AWS raised the G and VT quota to 8 vCPU (case
179593198600264, 30 Nov). Same protocol and commit as the CPU runs: `ef90f7f`, Ollama 0.32.5,
`--passes 5 --per-pass 20`, rc=0, model digests match laptop A. AMI `ami-0ba1ac2e319bff082`
(Deep Learning Base OSS Nvidia Driver GPU AMI, Ubuntu 24.04, 20261120), NVIDIA driver 620.70.06,
CUDA 13.5. Launched together at 03:53 UTC from a laptop with `src/aws/launch.sh`; the first g6
attempt got `InsufficientInstanceCapacity` and the retry 17 s later started. Both passed
`run_capture.sh`'s 100% GPU check before capturing. Smoke test first: `g5_smoke` (1 × 2), passed.

| Run | Instance type | GPU | Host CPU (provenance) | Capture time | Finished (UTC) | N |
|---|---|---|---|---|---|---|
| g5_r1 | g5.xlarge | NVIDIA A10G | AMD EPYC 7R32, 2 cores × 2 threads | 5,127 s | 05:31 | 600 |
| g6_r1 | g6.xlarge | NVIDIA L4 | AMD EPYC 7R13, 2 cores × 2 threads | 5,009 s | 05:28 | 599 |

1 of 1,200 captures is unusable: g6_r1 `falcon3_1b_single_1`, the run's first capture, which began
after the request and also missed the response header, so its CSV is header-only. As in the CPU
runs, the first capture of both GPU runs (and of `g5_smoke`) began after the request had been
sent; in g5_r1 it still holds the whole response, from the `HTTP/1.1 200` header to
`"done":true`, and the converter only reads server-to-client packets, so that CSV is complete.

## Replicate r2, CPU (1 Dec 2026)

The second session of the five CPU types, the r1/r2 control of the plan. Same protocol and commit
as r1: `ef90f7f`, Ollama 0.32.5, `--passes 5 --per-pass 20`, rc=0, model digests match laptop A.
Launched together at 05:44 UTC from a laptop with `src/aws/launch.sh`, on a fresh instance of each
type; the CPU models in provenance are the same as in r1. GPU r2 is in the next section.

| Run | Instance type | CPU (provenance) | Capture time (r1) | Finished (UTC) |
|---|---|---|---|---|
| c7g_r2 | c7g.2xlarge | Graviton3 (Neoverse-V1), 8 cores | 8,399 s (10,437 s) | 08:13 |
| c6g_r2 | c6g.2xlarge | Graviton2 (Neoverse-N1), 8 cores | 9,157 s (8,901 s) | 08:28 |
| c7a_r2 | c7a.2xlarge | AMD EPYC 9R14, 8 cores, SMT off | 12,601 s (11,659 s) | 09:21 |
| c6i_r2 | c6i.2xlarge | Intel Xeon Platinum 8375C, 4 cores × 2 threads | 13,970 s (15,311 s) | 09:46 |
| c7i_r2 | c7i.2xlarge | Intel Xeon Platinum 8488C, 4 cores × 2 threads | 16,614 s (15,051 s) | 10:30 |

### Usable samples

| Run | deepseek-r1 | falcon3 | gemma2 | granite3.1-moe | qwen | tinyllama | N |
|---|---|---|---|---|---|---|---|
| c6g_r2 | 100 | 98 | 100 | 100 | 100 | 100 | 598 |
| c6i_r2 | 100 | 99 | 100 | 100 | 100 | 100 | 599 |
| c7a_r2 | 100 | 99 | 100 | 100 | 100 | 100 | 599 |
| c7g_r2 | 100 | 99 | 100 | 100 | 100 | 100 | 599 |
| c7i_r2 | 100 | 99 | 100 | 100 | 99 | 100 | 598 |

7 of 3,000 captures are unusable (r1: 5).

| Run | Sample | What happened |
|---|---|---|
| c7g_r2 | falcon3_1b_single_1 | No pcap was written (the run's first capture). |
| c6g_r2 | falcon3_1b_single_1 | No pcap was written (the run's first capture). |
| c6g_r2 | falcon3_1b_single_2 | Capture began after the request and missed the `HTTP/1.1 200` header; header-only CSV. |
| c7a_r2 | falcon3_1b_single_1 | Same late start (the run's first capture). |
| c6i_r2 | falcon3_1b_single_1 | Same late start (the run's first capture). |
| c7i_r2 | falcon3_1b_single_1 | Same late start (the run's first capture). |
| c7i_r2 | qwen_1.8b_single_57 | Mid-run (08:23 UTC). Capture complete (SYN, request, `HTTP/1.1 200` up to the connection reset; SHA-256 matches provenance), but the converter's filter `http && tcp.srcport == 11434` matched no packets on the instance (tshark 4.2.2) and matches only 1 with tshark 4.6.8, which shows the response as a single reassembled HTTP message. Unlike `c6g_r1` `tinyllama_single_28`, a newer tshark does not recover it. The pcap is in S3. |

All six falcon3 losses were already visible on the instances 20 minutes into the runs, in a
read-only check of the first pcaps. As in r1, the cause of the late first capture is not
confirmed; it hit the first capture of all five r2 runs.

Suggested wording for the paper, in the style of the r1 sentence:
> Of the 3,000 AWS captures in r2, 7 were unusable (N = 598-599 per hardware type): six captures,
> all at the start of a run, began after the request had already been sent, and in one the HTTP
> stream was not dissected although the capture was complete.

## GPU replicate r2 (1 Dec 2026)

Same protocol, commit, AMI and driver as GPU r1: `ef90f7f`, Ollama 0.32.5,
`--passes 5 --per-pass 20`, rc=0, model digests match laptop A, `ami-0ba1ac2e319bff082`, NVIDIA
driver 620.70.06; both runs passed the 100% GPU check. Launched from a laptop with
`src/aws/launch.sh` on fresh instances in us-east-1f: g5 at 20:31 UTC, g6 at 20:33 UTC (the first
g6 attempt again got `InsufficientInstanceCapacity`; the retry 20 s later started).

**Deviation from the plan.** The plan puts r2 on a different day from r1. GPU r2 started on the
same date as GPU r1 (1 Dec, in UTC and in local time), about 16.6 h after it; the CPU replicates
were about 28 h apart. Launching then, rather than after midnight UTC, was a deliberate choice.

| Run | Instance type | GPU | Host CPU (provenance) | Capture time (r1) | Finished (UTC) | N |
|---|---|---|---|---|---|---|
| g5_r2 | g5.xlarge | NVIDIA A10G | AMD EPYC 7R32, 2 cores × 2 threads | 5,261 s (5,127 s) | 22:12 | 599 |
| g6_r2 | g6.xlarge | NVIDIA L4 | AMD EPYC 7R13, 2 cores × 2 threads | 4,942 s (5,009 s) | 22:06 | 599 |

2 of 1,200 captures are unusable (GPU r1: 1).

| Run | Sample | What happened |
|---|---|---|
| g6_r2 | falcon3_1b_single_1 | The run's first capture: a 344-byte pcap with no request and no response, so the CSV is header-only. Same loss as in g6_r1. |
| g5_r2 | gemma2_2b_single_7 | Mid-run (20:59 UTC). Capture complete (SYN, request, `HTTP/1.1 200` up to the connection reset; SHA-256 matches provenance), but the converter's filter matched no packets on the instance and matches only 1 with tshark 4.6.8: the same case as `c7i_r2` `qwen_1.8b_single_57`. The pcap is in S3. |

g5_r2's first capture again missed the TCP handshake but holds the request and the whole
response, so its CSV is usable, as in g5_r1.

Suggested wording for the paper:
> Of the 1,200 GPU captures in r2, 2 were unusable (N = 599 per GPU type): one capture, at the
> start of a run, began after the request had already been sent, and in one the HTTP stream was
> not dissected although the capture was complete.

## Not in this folder

The smoke-test CSVs (c7g, 29 Nov, run 3; g5, 1 Dec) are in [`../aws_smoke/`](../aws_smoke/),
because `evaluate_multi_hardware.py` treats every folder here as a run.
