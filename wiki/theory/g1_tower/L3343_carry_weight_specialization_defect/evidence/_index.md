---
name: theory/g1_tower/L3343_carry_weight_specialization_defect/evidence
desc: |
  Fresh exact polynomial, block, kernel-image, primitive-gcd, and positive integer-prefix checks for the carry-weight specialization defect.
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:47:47Z
---

# theory/g1_tower/L3343_carry_weight_specialization_defect/evidence

[[theory/g1_tower/L3343_carry_weight_specialization_defect/_index|..]]

[[theory/g1_tower/L3343_carry_weight_specialization_defect/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` on [main.py](main.py). No input assets
are needed. It verifies the symbolic first-jet calculation, the
generic and specialized pairs, and the block decomposition at scales
2 through 8. It computes complete coefficient gcds and actual
integer-prefix controls for (a,eta)=(3,1),(3,-1),(5,1), and replays
the seed-71 witness. It also tests the earlier-order and increased-degree
repairs. Three finite bivariate kernels of the formal Thue source are
rebuilt with unimodular Hermite transforms and complete primitive
images; their positive pair certificates are finite observations.
A minor of determinant -2 rejects total unimodularity of that
constraint matrix. All checks use exact arithmetic.

The all-order multiplicity and degree assertions are proved by the
block decomposition and the explicit module basis in the proof.
Finite checks certify neither a cofinal height rate nor realizability
of an infinite H1 tape by one positive integer.
