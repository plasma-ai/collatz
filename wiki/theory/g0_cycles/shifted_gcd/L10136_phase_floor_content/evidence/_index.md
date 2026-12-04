---
name: theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/evidence
desc: "Checks the identity, equality cases, coast constancy, coverage and relaxation on the q5, q13, q47, six-coast and five-coast controls, the nonclosed (3,5) prefix, exhaustive small binary domains at H=2,3,4 and listed general-alphabet high words."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:41:39Z
---

# theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/evidence

[[theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/evidence/main.py|main.py]]: ...

***

Checks, on every closed word below, integral adjacent ordinary rows and the
complete closing equality, the literal 3x+1 rows of the reduced rational cycle,
G/(2q)=M/d computed from the literal shifted gcd, v2(U_j)=a_j, the phase floors,
Y_j=(M/d)*w_j, G/(2q)<=min_j Y_j with equality exactly when some w_j=1, and gcd(w_j)=1 and the rational-gcd identity for every alphabet. In the
alphabet {1,H+1} it also checks coast constancy. The domains are the q5, q13 and q47 equality controls; the six-coast
(3,3,3,7,7,7) and five-coast (4,4,4,4,5) H=3 controls, both covered; the
cofactors (169,1,1,1,1,1,1) of the nonclosed (3,5) prefix; every primitive
binary word with minimum above one, exact H and at most five coasts of length
at most seven at H=2, four of length at most nine at H=3, and four of length at
most twelve at H=4; and four listed high words, two with letters 1+2H. Every
high word found is checked against the real relaxation and, when binary,
against the near-critical inequality. No word in these domains is a failure.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/evidence/main.py
```

Expected runtime: a few seconds. All required inputs are in the script. The
default and `--quick` run the same finite domain. Exact integers and rational
numbers carry the algebraic and counterexample checks. A supplementary
numerical check of the proved near-critical inequality uses floating logarithms
with margins exceeding a factor three; it is not a rigorous logarithm certificate. Checks use
`tools.Checker` and remain active under `python -O`; any failed obligation exits
nonzero. No saved output is an input or certificate. The general statement
depends on the adjacent proof, not on extrapolation from the finite domain.
