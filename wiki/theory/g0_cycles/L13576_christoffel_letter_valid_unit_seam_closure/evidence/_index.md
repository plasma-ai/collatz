---
name: theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/evidence
desc: |
  Exact checks for L13576: R(s_j) in {c_lo, c_hi} for j = 2..11, analytic
  margins for j = 5..7 and j >= 8, and exhaustive integer verification of
  all 515 letter-valid configurations at j = 3 and j = 4.
tags: []
sources: []
created: 2026-12-07T08:02:00Z
updated: 2026-12-07T08:02:00Z
---

# theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/evidence

[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|..]]

[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/evidence/main.py

Runtime: under a second, with or without `--quick`. Uses Python standard
library exact integers and 100-digit `Decimal` arithmetic.

**What is checked.**

1. Exact 1-step Christoffel rotation identity `R(s_j) = c_lo(p_j, q_j)`
   (even `j`) and `R(s_j) = c_hi(p_j, q_j)` (odd `j`) for all `j = 2..11`.
2. Exact-value analytic margins `ceil(p_j/(r + 1)) - 2 > log2(4 t_j/|t_j - 1|)`
   at `j = 5, 6, 7` for `r = 1, 2, 3`, and the convergent bound
   `1.584 * 665 / (14.3 log2(665) + 13.028) > 4` covering all `j >= 8`.
3. Exhaustive exact integer verification of all 515 letter-valid
   `r`-distinct unit-seam configurations (`r = 1, 2, 3`) at `j = 3`
   (`6, 15, 18`; `min q = 13`) and `j = 4` (`14, 92, 370`; `min q = 23`),
   confirming zero hits.

**What is not checked.** The induction for `j >= 12` in clause (1) and
monotonicity for `q > 665` in clause (2); those rest on
[_proof.md](../_proof.md).
