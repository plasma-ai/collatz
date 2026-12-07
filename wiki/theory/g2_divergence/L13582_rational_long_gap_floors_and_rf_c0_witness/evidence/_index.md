---
name: theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/evidence
desc: |
  100-digit Decimal verification of every constant in L13582 against the
  second branch of L13555 (a), exact rational segment-identity checks, and
  exact integer and Fraction certification of y_0 = 32768/5921 at t = 98.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/evidence

[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|..]]

[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs pure-Python 100-digit `Decimal`, exact integer,
and `Fraction` checks for
[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582]]:

1. **Clauses (1)–(2) constants against `L13555 (a)` second branch.**
   Certifies in 100-digit `Decimal` arithmetic the height bound
   $(1+\eta)/5.05+2(1+\alpha)/(100 Q)<0.1984$, the denominator-plus-loss
   bounds for clauses (1), (2i), and (2ii) ($<0.00334$), the unconditional
   threshold implications $1/305<0.0033$ and $1/630<0.0016$, and the
   budget bound $<10^{-4}$.
2. **Exact rational orbit identity checks.** Verifies identity (1) and
   the terminal-gap subtraction identity ($C\in 2^N\mathbb Z_{(2)}$ and
   $C\ge 2^{-\kappa}y_0$ in both general and `(V2)` forms) in exact
   `Fraction` arithmetic across sample positive rationals with odd
   denominators.
3. **Clause (3) exact certification of $y_0=32768/5921$.** Steps
   $x_0=26847/5921$ ($y_0=32768/5921$) to $t=200$ by both exact integer
   $P_t$-iteration and exact `Fraction` $T$-iteration, confirming
   $E_{98}(x_0)=20$, $3^{62}>2^{98}$, and
   $(98 c_0-20)/16>1.0105>1$.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/evidence/main.py
