---
name: theory/g2_divergence/L13580_v2_subexponential_gap_floor/evidence
desc: |
  100-digit Decimal verification of the analytic constants in L13580 and
  exact rational-orbit checks of clauses (1) and (2) across sample (V2)
  positive rationals.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g2_divergence/L13580_v2_subexponential_gap_floor/evidence

[[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|..]]

[[theory/g2_divergence/L13580_v2_subexponential_gap_floor/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs pure-Python 100-digit `Decimal` and exact
integer-orbit checks for
[[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|L13580]]:

1. **Analytic supremum and additive constant.** Certifies in 100-digit
   `Decimal` arithmetic that $4>2/(\alpha-1)$,
   $5-c'_0<\alpha(4-c'_0)$, $(S_{m+1}+m)/\alpha^m$ is strictly
   decreasing for $4\le m\le200$ with global maximum at $m=4$ strictly
   below $3.073$, and $\log_2(9/30.73)/\log_2\alpha>-2.67>-3$.
2. **Exact `(V2)` rational-orbit checks.** Tests `(V2)` orbits across
   reduced rationals $y_0=P_0/q$ ($q$ odd, $q\ge1$) at
   $N=\lceil 10(1+\log_2 P_0)\rceil$ (and at $N=400$), confirming
   $y_0\ge2$, $m\ge1$, and the inequality of clause (2) on every `(V2)`
   instance found.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13580_v2_subexponential_gap_floor/evidence/main.py
