---
name: theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence
desc: |
  Exact integer cycle verification and 1500-bit flint.arb ball-arithmetic
  constant checks for L13578: uniform sharpness constants, explicit primitive
  (V2) witnesses for m = 1..13 (plus m = 14, 16, 18, 20, 22), and effective
  asymptotic exactness checks with certified floors L(m) across m in [650, 1500].
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-09T06:52:00Z
---

# theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence

[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|..]]

[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs exact arbitrary-precision integer checks and
1500-bit outward-rounded ball-arithmetic checks (`python-flint` `arb`,
assert-free and safe under `python -O`) for
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]:

1. **Clause (a) analytic constants ($m\ge14$).** Verifies
   $|\log_2 3-1054/665|<1/665^2$, $|I(6,1/3)|>0.00742>0.00452>3/665$,
   the exact integer greedy run length $k_{14}=1373\ge665$,
   $\sum_{j=1}^{13}k_j+1=2371$, $S_{14}>1077.57$, $G>m+8>8$,
   $\log_2 y_1<6.8354$, and the monotone lower bound
   $((6-c_*)-664/S_{14})/6.8354>0.287>0.28$.
2. **Clause (a) exact witnesses ($1\le m\le13$, plus spot checks at
   $m=14,16,18,20,22$).** Constructs a primitive $m$-run cycle for each
   $m$ and verifies in exact arbitrary-precision integer arithmetic that
   $\Delta>0$, every head numerator is odd and satisfies
   $\Delta a_j\ge\Delta$, the recurrence closes identically, the cycle
   is primitive, `{1, 2}` attains ratio $1$ exactly at $m=1$, every
   witness with $m\ge2$ has ratio $<1$, and the certified lower bound
   on the minimum ratio over $1\le m\le13$ exceeds $0.399>0.28$.
3. **Clause (b) effective threshold ($m\ge650$).** Verifies in 1500-bit
   ball arithmetic with exact certified integer floors `L(m)` (failing
   loudly if any ball straddles an integer) that $L(650)>10^{120}$,
   $W(650)>1.008>1$, $(1-10^{-100})^{10/133}\alpha^{250/133}>2.3767$,
   the block-step factor exceeds $1.144>1$, $b\Delta_b<1.503<1.55$,
   $(3.79+1.55/26)(25+24/26)<99.8<100$, and $(1-\text{ratio})m<100$
   directly for every integer $m\in[650,1500]$ (`[650, 750]` with
   `--quick`).

## How to run

From the repository root:

    uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence/main.py
