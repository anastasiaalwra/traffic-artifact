# results/multihw_gpu_ec2: host probe across sessions, seven EC2 types

The cross-session hardware probe (E7) over the seven EC2 types, r1 + r2, without laptop A. With
laptop A (one session), `evaluate_multi_hardware.py` falls back to the session-confounded pooled
probe ([`../multihw_gpu/`](../multihw_gpu/README.md)); without it, every domain has two sessions and
E7 trains on one session of every type and tests on the other. The CPU-only version is in
[`../multihw_cpu5/`](../multihw_cpu5/README.md).

Run on 2 Dec 2026, 17 min on the laptop, right after `../multihw_gpu/`:

    python src/analysis/round4_transferability/evaluate_multi_hardware.py \
      --root <scratch root with the fourteen c*_r1, c*_r2, g*_r1, g*_r2 runs> \
      --out results/multihw_gpu_ec2 --seeds 10 --plots --skip E1,E3,E4,E5,E8

Script, data and environment as in `../multihw_gpu/README.md`. E2 is identical to
`../multihw_gpu/` (largest difference 0.0002, in one invariant3 cell).

## E7, cross-replicate (mean of 10 seeds, chance 1/7 = 0.143)

| feature set | seven EC2 types | five CPU types (`../multihw_cpu5/`) |
|---|---|---|
| all35 | 0.835 | |
| timing14 | 0.810 | 0.751 |
| size21 | 0.143 | 0.199 (chance 0.200) |
| meta3 | 0.542 | |
| invariant3 | 0.652 | |

H3 ("a probe that predicts the hardware succeeds from timing features and is near chance from size
features") also holds with the two GPU types added: size is exactly at chance. Pooling the sessions
(`../multihw_gpu/`, eight domains with laptop A) raises timing to 0.936.
