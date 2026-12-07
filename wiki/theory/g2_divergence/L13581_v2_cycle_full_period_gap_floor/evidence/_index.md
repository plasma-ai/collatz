---
name: theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/evidence
desc: |
  100-digit Decimal verification of every constant in L13581, direct
  fixed-point checks for m = 1..500, and exact phase-by-phase gap counts
  on sample (V2) positive rational cycles.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/evidence

[[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|..]]

[[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs pure-Python 100-digit `Decimal` and exact
cycle-phase checks for
[[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]]:

1. **Clause (1) constants ($m=1$ and $m\ge2$).** Verifies in 100-digit
   `Decimal` arithmetic that $f(97)>0$ and $1-13.3/(97\ln 2)>0.8$,
   $1/(\alpha-1)<1.71$, $\log_2(1.71)<0.78$, $\log_2\alpha<0.665$,
   $360/\ln 2<520$, $\log_2 521<9.03$, $13.3\log_2 100<88.37$,
   $13.3\cdot 0.78<10.38$, $13.3\cdot 0.665<8.85$,
   $107.78+14.3+17.7=139.78<200$,
   $100\alpha/(\alpha-1)+1/(\alpha\ln 2)<273$, and directly verifies
   $S_m\log_2(1+(360/\ln 2)m(100 m S_m)^{13.3})<100 m S_m$ for every
   $2\le m\le 500$ (`2 <= m <= 100` with `--quick`).
2. **Clause (2) constants and phase-by-phase cycle checks.** Verifies
   $\log_2 2184<11.1$ and $1/\log_2\alpha<2$, and tests every starting
   phase and multiple lengths $N\ge\max(n,4)$ on sample primitive
   `(V2)` cycles ($m=1,2,3,4$), confirming both $\rho_N\ge\lfloor N/n\rfloor m$
   and the inequality of clause (2).

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/evidence/main.py
