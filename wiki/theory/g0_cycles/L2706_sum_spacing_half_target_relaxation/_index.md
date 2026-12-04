---
name: theory/g0_cycles/L2706_sum_spacing_half_target_relaxation
desc: "S-context spacing and full integer U do not replace ordinary S in the unit half-target supplier."
tags: []
sources: []
id: L2706
statement: |
  Every primitive positive rational unit source of totals (2t,2a),
  3^t<2^a<4^t, nonconstant H, entire integer un-oriented U and min(x)>1,
  in the coordinates below, has a legal half word q with D dividing N(q)
  provided the following spacing holds: for each distinct pair of S phases
  i,j with S_i!=S_j and every common forward (alpha,H) context of length l
  and total c, abs(S_j-S_i)/2^c is at least one. The empty context is allowed.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:26:11Z
---

# theory/g0_cycles/L2706_sum_spacing_half_target_relaxation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2706_sum_spacing_half_target_relaxation/_refutation|_refutation]]: S-context spacing and full integer U do not replace ordinary S in the unit half-target supplier.

***

The [counterexample](_refutation.md) satisfies every maximal-context
spacing inequality but has an empty entire unit half cell. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/sum_cuts|sum-cut analysis]] proves the spacing consumer and records
its stronger mixed-core repair and remaining size gap.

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

The spacing relaxation is false. Retaining literal ordinary S restores
the missing hypothesis but supplies no target-selection theorem.
