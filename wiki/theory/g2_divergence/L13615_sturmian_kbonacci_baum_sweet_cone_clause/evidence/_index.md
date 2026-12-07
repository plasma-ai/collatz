---
name: theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/evidence
desc: |
  Exact Python int and Fraction verification for L13615: Sturmian
  almost-commutation across 7 CF families, certified numerical floors and
  unequal-weight branch stress tests, exhaustive all-Sturmian overlap lemma
  verification, synthetic unequal-stride Fibonacci cone candidate, k-bonacci
  and Baum-Sweet checks, and Rudin-Shapiro bounded-overlap control.
tags: []
sources: []
created: 2026-12-07T10:40:00Z
updated: 2026-12-07T10:40:00Z
---

# theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/evidence

[[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_index|..]]

[[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs exact Python `int` and `Fraction` checks for
[[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_index|L13615]]:

1. **Sturmian almost-commutation and prefix match.** Verifies
   $s_n s_{n-1}$ vs $s_{n-1} s_n$ and exact match with $c_\theta$ across 7
   continued-fraction families.
2. **Certified characteristic Sturmian and finite-shift floors.** Verifies
   Branch 2 dominance over Branch 1 and exact rational floors `0.0234`,
   `0.0390`, `0.0675`, `0.1238`, and `0.0113` (finite shift $W_{\mathrm{pre}} \le P/32$),
   plus an unequal-weight stress test across 7 slopes $\times$ 5 weight
   ratios.
3. **All-Sturmian overlap lemma and $\kappa = 1$ floor.** Verifies overlap
   coverage $\ge 7/29$ across 7 slopes $\times$ 19 intercepts $\times$
   $L \in [30, 220]$ and exact rational floor `0.0347`.
4. **Synthetic unequal-stride Fibonacci cone candidate.** Constructs a
   two-block unequal-stride candidate realizing $s_7$ and verifies exact
   divisibility $2^{W_{\mathrm{ov}}} \mid 3^{k_V} L_0$.
5. **$k$-bonacci ($k = 3, 4, 5, 6$), Baum–Sweet, and Rudin–Shapiro barrier.**
   Verifies $T_{k+2} T_{k+1} \succ T_{k+1}^2 \cdot 0$ and $w_{n+1} < 2 w_n$
   for unequal weights, Baum–Sweet vanishing on $[5 \cdot 2^m, 6 \cdot 2^m)$
   ($0 \le m \le 11$) and `0.0158` floor, and exact maximum overlap `11` on
   the first `1500` Rudin–Shapiro symbols.

In `--quick` mode, the exhaustive all-Sturmian grid uses a coarser step and
Rudin–Shapiro scans the first `400` symbols; full mode runs the complete
verification in under two seconds.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/evidence/main.py
