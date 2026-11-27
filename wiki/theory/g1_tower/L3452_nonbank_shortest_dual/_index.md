---
name: theory/g1_tower/L3452_nonbank_shortest_dual
desc: Exact homogeneous-kernel certificates refute the classification of every shortest dual vector as a bank evaluation functional.
tags: []
sources: []
id: L3452
statement: |
  Use the determinant-defined binary series and the nonword rational
  control specified in the proof. Let Lambda_0 be the weighted integral
  Q kernel at (D,L,J), with q_0=...=q_J=0, contact [X^n]Q Phi=0
  for D<n<L, and coefficient weights (2/3)^j. Take its Euclidean dual in
  its real span. A dual vector is called
  bank-type when its integer pairings with an integral basis of Lambda_0
  lie in the rational span of the two cleared evaluation columns of
  P=[Q Phi]_(<=D) and Q at 2/3. At the binary windows
  (160,289,16) and (320,577,32), and at the nonword control window
  (80,145,8), every shortest nonzero Euclidean dual vector is not
  bank-type. In the last two cases the retained nonbank witness attains
  an exact Gram-Schmidt lower bound for the whole dual lattice.
  In the control window a retained dual phase also proves that every
  representative of the retained constant-three coset has weighted
  nonconstant l1 mass greater than 2^192. This is a finite statement,
  not a classification of all duals or an asymptotic bound for H1 tapes.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3452_nonbank_shortest_dual

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3452_nonbank_shortest_dual/_proof|_proof]]: Saturation, exact dual Gram matrices, a two-dimensional bank minimum and a nonzero phase certify the three counterexamples.

[[theory/g1_tower/L3452_nonbank_shortest_dual/evidence/_index|evidence/]]: Exact saturated dual lattices, nonbank rank witnesses, shortestness and a control phase bound.

***

**Standing.** Author-recorded exact finite certificates, tier 0. No independent
verification is claimed. The matrix reduction to the checked inequalities is
given in [_proof.md](_proof.md).

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3452_nonbank_shortest_dual/evidence/main.py`.
Required inputs are the integral kernel rows, unimodular dual transforms and
bank-subspace basis. The checker reconstructs rational dual vectors and their
Gram matrices; it does not trust cached norms or a reduction algorithm's claim
of optimality.

## Roadmap

The specified counterexamples close the universal shortest-bank-type shortcut.
The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/positive_cosets|positive-coset argument]] instead keeps the dual phase or uses paid l1 covering.
A useful actual-source bound on those quantities remains open.
