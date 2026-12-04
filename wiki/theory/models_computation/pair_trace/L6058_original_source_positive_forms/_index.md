---
name: theory/models_computation/pair_trace/L6058_original_source_positive_forms
desc: "Fixed-width positive forms for an unchanged integer source."
tags: []
sources: []
id: L6058
statement: |
  For an actual positive Collatz source n, let a_j be its odd-step
  positions, c_j=2^(a_j-j), F(X)=sum c_j X^j and z=2/3.
  Conditional on F_R(z)<infinity, for every fixed m>=1 and all sufficiently
  large d there exist P,Q in Z[X], deg(P),deg(Q)<=d, with q_0=1,
  QF-P=O(X^(d+m+1)), and sum_(j>0)|q_j|z^j<1.
  Thus P(z),Q(z)>0. The original carry identity is
  F+3n=(2-3X)G, where g_(-1)=n, g_j=c_(j+1)T^(a_(j+1))(n),
  G=sum g_j X^j, and c_j=2^v2(g_(j-1)).
  Its exact evaluated error is 3^d(P(z)+3nQ(z))=2^(d+1)[X^d]QG.
  The construction gives no uniform price as m grows; its sufficient
  raw quality 2^theta0/(3^d W), with W=sum |q_j|z^j and
  theta0=min_(q_j!=0)(v2(q_j)+a_(H-j)+j), is at most
  3^(m+1)c_H z^H, H=d+m+1, and tends to zero at fixed m.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:15:00Z
updated: 2026-10-28T04:07:35Z
---

# theory/models_computation/pair_trace/L6058_original_source_positive_forms

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6058_original_source_positive_forms/_proof|_proof]]: Proof, exact hypotheses and scope of L6058.

[[theory/models_computation/pair_trace/L6058_original_source_positive_forms/evidence/_index|evidence/]]: Replay exact witnesses and control calculations for L6058.

***

The [proof](_proof.md) gives the complete hypotheses and limitations. This is an author-recorded result at tier 0; no independent examination or Lean warrant is asserted.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|The arithmetic-selection sketch]] explains the still-open all-start construction. [Executable evidence](evidence/main.py) checks the retained exact finite witnesses; it does not establish an asymptotic assertion.

## Roadmap

Fixed-width positive forms are constructed. Their growing-width representation cost, full primitive price, and selection on an actual source remain open, along with the signed annular estimate and positive-cycle exclusion.

[[theory/models_computation/pair_trace/L6061_constrained_carry_image/_index|The constrained carry image]] separates unrestricted multiplier freedom from the full cancellation kernel.
[[theory/models_computation/pair_trace/L6062_integer_cone_price/_index|The exact integer-cone price]] gives finite whole-cone lower bounds on a positive constant coefficient. These qualify the quantitative gap without changing the fixed-width existence theorem.
