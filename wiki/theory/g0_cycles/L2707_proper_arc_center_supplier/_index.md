---
name: theory/g0_cycles/L2707_proper_arc_center_supplier
desc: "Full integer U and normalized size do not force any nonfixed ordinary proper-arc center, even on an occupied half strip."
tags: []
sources: []
id: L2707
statement: |
  Every primitive positive rational unit source of totals (2t,2a),
  3^t<2^a<4^t, nonconstant H, entire integer un-oriented U and min(x)>1,
  with reduced denominator f and coordinates below, has a nonconstant
  contiguous cyclic exponent arc A of length l<2t and total c such that
  K_A=2^c-3^l>0 and f*rho(A)/K_A is an integer.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:26:11Z
---

# theory/g0_cycles/L2707_proper_arc_center_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2707_proper_arc_center_supplier/_refutation|_refutation]]: Full integer U and normalized size do not force any nonfixed ordinary proper-arc center, even on an occupied half strip.

***

The [counterexample](_refutation.md) has twelve ordinary targets at its
actual forcing but no ordinary nonfixed center among any proper physical
arc. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/sum_cuts|arc-center analysis]] preserves the valid leastness
consumer and identifies the unsupplied divisibility.

**Coordinates.** Indices of the source are modulo 2t. Put
h_i=sum_(j=i)^(i+t-1)e_j-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
H_i=abs(h_i), alpha_i=e_i-ell_(i+1)+ell_i,
P_i=2^ell_i*x_i, Q_i=2^r_i*x_(i+t), S_i=P_i+Q_i and U_i=P_i-Q_i.
Then S and alpha are t-periodic and U is antiperiodic. Write
D=2^a-3^t, M=2^a+3^t and
N(q)=sum_(j<t)3^(t-1-j)*2^(alpha_0+...+alpha_(j-1)+q_j).
A legal half word satisfies q_t=q_0, 0<=q_i<=H_i and
alpha_i+q_(i+1)-q_i>=1. For an exponent word A of length l,
rho(A)=sum_(j<l)3^(l-1-j)*2^(A_0+...+A_(j-1)).

**Standing:** author-recorded refutation, tier 0.
No independent verification or solution of the ordinary-unit half-target
implication is asserted.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/evidence/_index|shared finite evidence]] reconstructs the
exact inputs and checks the finite clauses, including under Python
optimization. Its page gives the complete command and scope.

## Roadmap

The proper-arc supplier is false. A leastness argument still needs an
ordinary nonfixed shorter cycle, potentially with a changed exponent word.
