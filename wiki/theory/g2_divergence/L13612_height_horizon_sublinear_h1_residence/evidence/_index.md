---
name: theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/evidence
desc: |
  Exact Python and 133-bit flint.arb certification for L13612: overlap
  interval checks for clause (a), exact b = 16 nmod_poly moment table
  cross-checked against L13537, and continuous 1D arb certificates for
  5603/10000, 4996/10000, and 4835/10000.
tags: []
sources: []
created: 2026-12-07T10:15:00Z
updated: 2026-12-07T10:15:00Z
---

# theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/evidence

[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|..]]

[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs exact integer and 133-bit `flint.arb`
interval-arithmetic checks for
[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]]:

1. **Shift-invariance overlap cover (clause (a)).** Verifies the segment
   start points $t_m = m L_{0,i}$ ($0 \le m \le M_i - 2$),
   $t_{M_i - 1} = q_i - L_{0,i}$ satisfy
   $0 = t_0 < \dots < t_{M_i - 1} = q_i - L_{0,i}$,
   $0 < t_m - t_{m - 1} \le L_{0,i}$, and $M_i \le \lceil 3 L / 4 \rceil + 1$
   across horizons $L \in \{1/2, 4/3, 7/4, 46/25, 3, 5\}$ and $B \in [30, 300]$.
2. **Exact $b = 16$ table cross-check.** Computes $F_{k,16}(z)$ for all
   40 rational tilts and 10 finite orders via exact `flint.nmod_poly`
   multiplication and verifies all 180 shared $(z, k)$ entries against
   `L13537`'s retained `moment_rates_16.txt`.
3. **Continuous 1D `flint.arb` certificates (clause (b)).** Covers
   $a \in [0, 647/1024] \supset [0, p_0]$ and $l \in [0, 1/g_L]$ with exact
   dyadic endpoints and certifies:
   - $a_0 = 2/5$, $L = 46/25 \implies \sigma < 5603/10000 < (4 s^* - 3/5)/3$;
   - $a_0 = 109/250$, $L = 7/4 \implies \sigma < 4996/10000 < 1/2$;
   - $a_0 = 89/200$, $L = 7/4 \implies \sigma < 4835/10000$.

In `--quick` mode, the driver verifies clause (a)'s overlap cover, loads
`L13537`'s table asset, and checks the comparison constants in 133-bit `arb`;
full mode recomputes the exact $b = 16$ table and executes all three
continuous 1D `flint.arb` certificates.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/evidence/main.py
