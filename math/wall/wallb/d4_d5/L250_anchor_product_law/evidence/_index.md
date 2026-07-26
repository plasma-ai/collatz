---
name: wall/wallb/d4_d5/L250_anchor_product_law/evidence
desc: |
  Machine evidence for L250: sign confinement and mu conjugation on
  grids; witnesses transported to INTO-(-1); the r = 2 mu-bijection
  census under BOTH conventions (pair 27/11/10/6, unpruned
  34/11/14/6); the anchored identity and floor on all four (c, a)
  cells; the s-law and criterion by full-period scans; the 3511/1093
  order structure; the (3511^2, 2) four-cell table with the
  certificate-only witness check. Runtime ~0.1 s quick and full.
tags: []
sources: []
created: 2026-07-24T03:04:11Z
updated: 2026-07-24T03:04:11Z
---

# wall/wallb/d4_d5/L250_anchor_product_law/evidence

[[wall/wallb/d4_d5/L250_anchor_product_law/_index|..]]

[[wall/wallb/d4_d5/L250_anchor_product_law/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green): sign confinement and the mu
conjugation identity on odd grids at q in {3, 5, 7, 9} both signs, the
committed q = 9 and q = 7 witnesses transported to INTO-(-1), the r = 2
mu-bijection census under both enumeration conventions (counts
27/11/10/6 pruned, 34/11/14/6 unpruned; negation setwise exact), the
anchored identity and floor on all four (c, a) cells, the s-law and its
criterion by group-theory-free full-period scans, the 3511 order
structure with the 1093 control, and the (3511^2, 2) four-cell table --
the ~19-gigabit s = +1 witness checked by its congruence certificate
only, never materialized.

***

**Layout.** One entry point, `main.py` (`--quick` trims the
conjugation grids; both modes run in ~0.1 s, exit 0 = green). Exact
integer arithmetic throughout; the ~19-gigabit s = +1 witness is
checked by its congruence certificate with three-argument modular
exponentiation and never materialized. The mu-bijection census runs
under both enumeration conventions with the convention stated in
each check label, covering every count quoted in the statement.
