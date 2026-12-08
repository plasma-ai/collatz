---
name: theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact integer/Fraction verification
  suite for L13734 checking K_* - 1, C_*, delta_(1/16), exact fair gradient
  maxima for ell = 1..12, large-d coupling identity, TV = 1 local wall for
  j = 1..4, and exact marginal arrival-time kernel identity.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|..]]

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact integer/rational checks to verify:

1. Clauses (a) & (c): 60-digit certified enclosures for
   $K_* - 1 = 3.818841679306...$, $C_* = 8.383067881709...$,
   $P_{1/16} = 0.591496... > 1/2$, and $\delta_{1/16} = 0.024292...$.
2. Clause (c2): exact fair branch-gradient check at $(1, +1)$ for
   $\ell = 1..12$ (matching exact numerators `2, 4, 8, 16, 32, 63, 124, 245, 484, 958, 1899, 3767`),
   exact large-$d$ coupling identity on $I = c(3^d - 1)/2$ (`J = 0` for
   even $d$, `J = -2 c` for odd $d$), and exact TV $= 1$ disjoint-support
   recovery of $q_0$ from $(2 j, 0)$ for $j = 1..4$ across $c \in \{+1, -1, +5\}$.
3. Clause (d): live exact verification of the marginal arrival-time kernel
   identity `(4.1)` on `(k, h) = (3, 8)` and `(5, 20)` across all three
   carries $c \in \{+1, -1, +5\}$, plus the reverse-gap residue max-atom
   bound $\le (2/3)^r$ for $r = 1..3$.

## What the run cannot show

The script certifies all analytic constants, exact fair gradient maxima
through $\ell = 12$, the TV $= 1$ local wall, and finite-scale kernel
identities live; the asymptotic dual-partition entropy bounds, shift-RMS
coupling, and Evertse–Schlickewei Theorem 9.2 linear-lag deduction are
proved on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence/main.py
```
