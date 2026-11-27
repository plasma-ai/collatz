---
name: theory/g1_tower/L3746_reference_cost_and_outer
desc: Nested source references have nonnegative innovations and signed comparison costs; a common outer correction pays normalization and every product row, with exact pointwise limitations.
tags: []
sources: []
id: L3746
statement: |
  Fix one positive shortcut integer orbit with odd multiplier a>=3 and
  toll c=+-1, and let R_K be the literal parity-lag reference of L3745.
  Define tau_R,K, g_R,K and V_R,K from I+R_K*R_K as in L3744.
  If R_(K+r)=[R_K,0;C,D], then its normalized constrained minimum is
  tau_R,K+r=tau_R,K+Y*(I+DD*+CV_R,K C*)^(-1)Y, Y=Cg_R,K.
  Let T_K be the integrated logarithmic causal minimum of the original
  graph, T_R,K=integral log tau_R,K, delta_K=T_K-T_R,K, and
  I_K=T_(K+1)-T_K, I_R,K=T_R,K+1-T_R,K. Then I_R,K>=0 and
  I_K=I_R,K+delta_(K+1)-delta_K. The signed same-cut comparison is not
  an append-only innovation, even after Haar integration.
  Write F_m(s,u)=sum_(t<m)s^t u^x_t, W_m=1+|F_m(s,u)|^2+|F_m(s,u^a)|^2,
  and M_joint,m=integral log W_m. The time outer function b_m with
  positive initial coefficient and |b_m|^2=1/W_m gives
  h=exp(M_joint,m/2)b_m with integral log|h(0,u)|=0 and complete energy
  ||h||_2^2+||h F_N(s,u^2)||_2^2
  =exp(M_joint,m) integral [(1+|F_N(s,u^2)|^2)/W_m].
  Its finite time Taylor polynomials retain this initial normalization
  and converge in the complete graph norm. Also
  T_R,m+1<=M_joint,m+log((3+sqrt(5))/2), and M_m<=M_joint,m<=2M_m.
  There is no uniform pointwise bound tau_R,K<=C tau_K over all finite
  positive ternary integer prefixes: at u=-1 a feedback family has
  tau_R,K>=1+H_K while the actual causal cost at u^2=1 is at most three.
  For F_2 the complete branch products of the common outer correction
  have equal coefficient moduli. This half-energy balance fails for
  F_3 with the actual source selector: source 5 at a primitive cube
  character has complete selected energy exceeding half the combined
  branch energy by a number strictly between 61/1000 and 611/10000.
  The feedback family supplies separate finite integer realizers, not
  one infinite integer source. Neither pointwise failure is a Haar
  obstruction or a refutation of the same-source H1 upper estimate.
status: proved
tier: 0
depends_on: [L3744, L3745]
created: 2026-10-28T13:08:06Z
updated: 2026-10-28T13:08:06Z
---

# theory/g1_tower/L3746_reference_cost_and_outer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3746_reference_cost_and_outer/_proof|_proof]]: The literal source references are nested triangular sections, whose positive innovations and signed original-graph comparisons obey a precise across-cut identity.

[[theory/g1_tower/L3746_reference_cost_and_outer/common_outer|common_outer]]: A common time outer factor yields an explicit normalized complete graph energy; an exact source-5 calculation disproves the longer-graph pointwise half-branch bound with every tail included.

[[theory/g1_tower/L3746_reference_cost_and_outer/evidence/_index|evidence/]]: Exact rational source matrices, finite feedback realizers and an algebraic full-tail selector certificate check the stated pointwise witnesses; optional boundary sampling is exploratory.

[[theory/g1_tower/L3746_reference_cost_and_outer/feedback_scope|feedback_scope]]: Exact sign feedback makes the reference cost unbounded at one character, with positive finite integer realizers and a formal H1 expansion embedding, without an infinite ordinary source.

***

**Standing.** Author-recorded, tier zero. The [reference proof](_proof.md),
[feedback scope](feedback_scope.md) and [common outer construction](common_outer.md)
give the complete arguments. The [evidence](evidence/_index.md) checks fixed
rational witnesses and the full-tail algebraic counterexample. There is no
independent review or all-level H1 conclusion.

**Dependency roles.**
[[theory/g1_tower/L3744_causal_graph_innovations/_index|L3744 supplies the constrained covariance minimization and complete-norm consumer]].
[[theory/g1_tower/L3745_source_lag_transport/_index|L3745 supplies the literal source reference and its normalized same-cut determinant comparison]].
The pointwise limitations concern proposed replacements for these formulas;
they do not refute either premise.

## Roadmap

The finite constructions and scoped failures are proved at author standing.
The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/reference_cost|same-source upper estimate]]
must still pay the complete reference cost or the displayed common-outer
normalization under the entire divergent H1 premise. The retained corrections
are time-Hardy functions with spatially measurable coefficients; bidisk
analyticity is not asserted.
