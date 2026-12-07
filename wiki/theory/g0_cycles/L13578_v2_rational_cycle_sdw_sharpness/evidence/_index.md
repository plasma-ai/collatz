---
name: theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence
desc: |
  Exact integer cycle verification and 100-digit Decimal constant checks for
  L13578: uniform sharpness constants, explicit primitive (V2) witnesses for
  m = 1..13 (plus m = 14, 16, 18, 20, 22), and effective asymptotic exactness
  checks across m in [650, 1500].
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence

[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|..]]

[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs pure-Python exact integer and 100-digit `Decimal`
checks for
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]:

1. **Clause (a) analytic constants ($m\ge14$).** Verifies
   $|\log_2 3-1054/665|<1/665^2$, $|I(6,1/3)|>3/665$, the greedy run
   length $k_{14}=1373\ge665$, $G>8$, $\log_2 y_1<6.8354$, and the
   monotone lower bound $((6-c_*)-664/S_{14})/6.8354>0.28$.
2. **Clause (a) exact witnesses ($1\le m\le13$, plus spot checks at
   $m=14,16,18,20,22$).** Constructs a primitive $m$-run cycle for each
   $m$ and verifies in exact arbitrary-precision integer arithmetic that
   $\Delta>0$, every head numerator is odd and satisfies
   $\Delta a_j\ge\Delta$, the recurrence closes identically, the cycle
   is primitive, and the minimum ratio on $1\le m\le13$ exceeds $0.39$.
3. **Clause (b) effective threshold ($m\ge650$).** Verifies in 100-digit
   `Decimal` arithmetic that $W(650)>1$, the block-step factor exceeds
   $1.14$, $b\Delta_b<1.55$,
   $(3.79+1.55/26)(25+24/26)<100$, and $(1-\text{ratio})m<100$ directly
   for every integer $m\in[650,1500]$ (`[650, 750]` with `--quick`).

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence/main.py
