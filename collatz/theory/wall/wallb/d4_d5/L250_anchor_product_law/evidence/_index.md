---
name: theory/wall/wallb/d4_d5/L250_anchor_product_law/evidence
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
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d4_d5/L250_anchor_product_law/evidence

[[theory/wall/wallb/d4_d5/L250_anchor_product_law/_index|..]]

[[theory/wall/wallb/d4_d5/L250_anchor_product_law/evidence/main.py|main.py]]: ...

***

**Layout.** One entry point, `main.py` (`--quick` trims the
conjugation grids; both modes run in ~0.1 s, exit 0 = green). Exact
integer arithmetic throughout; the ~19-gigabit s = +1 witness is
checked by its congruence certificate with three-argument modular
exponentiation and never materialized. The mu-bijection census runs
under both enumeration conventions with the convention stated in
each check label, covering every count quoted in the statement.
