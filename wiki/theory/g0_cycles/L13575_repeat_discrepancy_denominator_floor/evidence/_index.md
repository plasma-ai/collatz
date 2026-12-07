---
name: theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/evidence
desc: |
  Exact integer and 100-digit checks of L13575: height ceiling, L328
  bound, master denominator floor across ten test words (coprime,
  composite gcd, both signs of Delta), and perturbation constants.
tags: []
sources: []
created: 2026-12-07T08:02:00Z
updated: 2026-12-07T08:02:00Z
---

# theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/evidence

[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|..]]

[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/evidence/main.py

Runtime: under a second, with or without `--quick`. Uses Python standard
library exact integers, `Fraction`, and 100-digit `Decimal` arithmetic.

**What is checked.**

1. Rotation recurrence, exact height ceiling
   `H(w) <= 2^(D_+(w) - 1) t / |t - 1|`, `L328` ceiling
   `H(w) < 261 * 2^(D_+(w)) (K/g)^(143/10)`, and master floor
   `q(w) H(w) > 2^(l_sep(w)) >= 2^(l_rep(w))` across ten primitive words
   covering coprime and composite `g = gcd(n, K)`, both signs of
   `2^n - 3^K`, and the `K = 1` equality case.
2. Numerical constants of clauses (1) and (3): `360 / ln 2 < 520`,
   `log2(261) < 8.03`, `log2(2088) < 11.028`, and the Hamming-2r
   arbitrary-magnitude threshold on `(485, 306)` at `r = 1`.

**What is not checked.** Universal quantifiers over all primitive words;
those rest on [_proof.md](../_proof.md).
