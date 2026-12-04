---
name: theory/g0_cycles/L2710_local_u_multiple_target_supplier
desc: "Even an occupied full-U strip with normalized minimum above one can require a nonzero remainder in every target carry."
tags: []
sources: []
id: L2710
statement: |
  Every primitive positive rational unit source of totals (2t,2a),
  3^t<2^a<4^t, nonconstant H, entire integer un-oriented U and min(x)>1,
  with reduced denominator f and coordinates below, whose strip has an
  ordinary target at actual forcing f, has such a target R for which
  R_i-f*P_i belongs to U_i*Z at every phase. Targets have legal q,
  2^alpha_i R_(i+1)=3R_i+f*2^q_i and the unedited literal t seam.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:26:11Z
---

# theory/g0_cycles/L2710_local_u_multiple_target_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2710_local_u_multiple_target_supplier/_refutation|_refutation]]: Even an occupied full-U strip with normalized minimum above one can require a nonzero remainder in every target carry.

***

The [size-qualified forcing-2617 counterexample](_refutation.md) has
sixteen targets and none in the proposed local-multiple class.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/u_carries|complete remainder repair]] retains actual target
transport and the twisted coefficient seam.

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

Local U multiples are insufficient at the stated scope. The exact
remainder normal form leaves a simultaneous legal-word and conductor
selection problem, rather than a scalar lattice-membership problem.
