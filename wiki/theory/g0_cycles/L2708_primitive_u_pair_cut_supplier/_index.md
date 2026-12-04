---
name: theory/g0_cycles/L2708_primitive_u_pair_cut_supplier
desc: "A full-U size-qualified source defeats every primitive two-phase U cancellation; a three-phase combination repairs that restriction."
tags: []
sources: []
id: L2708
statement: |
  Every primitive positive rational unit source of totals (2t,2a),
  3^t<2^a<4^t, nonconstant H, entire integer un-oriented U and min(x)>1,
  in the coordinates below, has distinct indices i,j modulo 2t for which
  W_ij=(U_i*S_j-U_j*S_i)/gcd(abs(U_i),abs(U_j)) is nonzero and
  abs(W_ij)/(2^v_2(W_ij)*3^v_3(W_ij))<1. The valuations are rational
  p-adic valuations; all denominators are prime to six.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:26:11Z
---

# theory/g0_cycles/L2708_primitive_u_pair_cut_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2708_primitive_u_pair_cut_supplier/_refutation|_refutation]]: A full-U size-qualified source defeats every primitive two-phase U cancellation; a three-phase combination repairs that restriction.

***

The [counterexample and triple repair](_refutation.md) separate primitive
pair cancellation from the full integer annihilator of U. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/u_carries|kernel analysis]] proves that integrality of every annihilator
evaluation is exactly ordinary S membership in this closed-source setting.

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

Primitive pair supply is false at the stated scope. A bound forcing a
strict multiphase evaluation or an arbitrary physical cut remains open.
