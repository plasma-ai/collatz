---
name: g2_divergence/L393_exact_factorization/evidence
desc: |
  Machine evidence for L393: the ledger transfer and tame-value
  bound behind the fake-DIV emptiness (exact, on reference
  orbits), the dip-cost chain P_p >= 2^{d-W}/x_0 at every scanned
  tame index, and the Terras-lifting realizability fence -- the
  all-odd never-tame word realized by genuine integer orbits
  through nested residue classes to 2-adic depth 200. Exit 0 =
  green.
tags: []
sources: []
created: 2026-07-24T11:54:19Z
updated: 2026-07-24T11:54:19Z
---

# g2_divergence/L393_exact_factorization/evidence

[[g2_divergence/L393_exact_factorization/_index|..]]

[[g2_divergence/L393_exact_factorization/evidence/main.py|main.py]]:
Exact int/Fraction verifier (exit 0 = green, ~1 s): the ledger
transfer x_p = x_0 P_p R_p and the tame-value bound x_p <= x_0 P_p 2^W
pointwise on four reference orbits (W = 0..8), the dip-cost core
P_p >= 2^{d-W}/x_0 at every scanned tame index, the all-odd word's
never-tame certificate (3^k vs 2^{k+W}, exact), and the Terras
fence: nested residue classes realizing the all-odd prefix by genuine
integer orbits to 2-adic depth 200, plus a pairwise-distinctness
guard on the scanned orbits.

***

Run `python3 main.py --quick` (or full) from this folder; both
modes cover every check (~1 s).
