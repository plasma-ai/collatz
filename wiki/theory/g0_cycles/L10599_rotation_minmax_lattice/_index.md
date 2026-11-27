---
name: theory/g0_cycles/L10599_rotation_minmax_lattice
desc: "The complete translated min-max lattice of source heights is characterized by pair differences and cyclic window bounds, with an exact least majorant."
tags: []
sources: []
id: L10599
statement: |
  Let e be a positive integer cyclic word of length K and sum A. Extend
  S(i)=sum_(l<i)e_l by S(i+K)=S(i)+A and set
  H^j_i=S(i+j)-S(i)-floor(jA/K) for 0<=i,j<K.
  Let C be the smallest set of integer vectors containing all H^j and
  closed under integer constant shifts, coordinatewise minimum and maximum.
  Put d_ij=max_l(H^l_i-H^l_j). Then h belongs to C exactly when
  h_i-h_j<=d_ij for every i,j. For arbitrary integer h,
  P(h)_j=max_i(h_i-d_ij) is the least member of C above h.
  For v_i=e_i+h_(i+1)-h_i, membership is equivalent to each cyclic
  t-window sum of v lying between the smallest and largest source
  t-window sums, for every 1<=t<K. In particular v is positive.
  If rho(h)=max_(i,j)(h_i-h_j-d_ij), then 0<=P(h)-h<=rho(h)
  coordinatewise. For every integer w>=0, rho(h)<=w exactly when
  h=p-t for some p in C and integers 0<=t_i<=w.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:19:19Z
---

# theory/g0_cycles/L10599_rotation_minmax_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10599_rotation_minmax_lattice/_proof|_proof]]: The complete translated min-max lattice of source heights is characterized by pair differences and cyclic window bounds, with an exact least majorant.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent whole-statement review. No ordinary unit-source
existence theorem or solution of L526 is claimed.



The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/_index|discrete-correction sketch]] states how this result
enters a proposed descent and identifies the remaining ordinary-unit gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/_index|evidence contract]] specifies the exact finite
checks and their limits. Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/main.py` from the repository root.
The checks use exact arithmetic and remain active under Python optimization.
Finite checks do not establish the universal clauses of a theorem.

## Roadmap

The stated result has no open clause. The ordinary-source supplier in the
linked sketch remains open.
