---
name: theory/models_computation/pair_trace/L6059_integral_carry_countermodel
desc: "Positive integral carries do not supply the actual-source price."
tags: []
sources: []
id: L6059
statement: |
  Set g_(-1)=27, c_j=1 if g_(j-1) is odd and c_j=2 otherwise,
  and g_j=(3g_(j-1)+c_j)/2. Then all g_j are positive integers,
  F(X)=sum c_j X^j satisfies F+81=(2-3X)sum g_j X^j,
  F_2(2/3)=-81, and 3<=F_R(2/3)<=5. The series is formally
  nonrational and has full consecutive-column rank at every fixed width.
  Nevertheless every primitive integer pair (U,V) with UV>0 obeys
  E=81V+U!=0 and 2^v2(E)<=82 max(|U|,|V|). This sequence is not the
  Collatz sequence: at j=7 it chooses c_7=2 although g_6=484 has
  maximal dyadic divisor 4. Thus these weaker carry assumptions cannot
  force unbounded paid forms, and the actual Collatz supplier is not refuted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:15:00Z
updated: 2026-10-28T02:22:27Z
---

# theory/models_computation/pair_trace/L6059_integral_carry_countermodel

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6059_integral_carry_countermodel/_proof|_proof]]: Proof, exact hypotheses and scope of L6059.

[[theory/models_computation/pair_trace/L6059_integral_carry_countermodel/evidence/_index|evidence/]]: Replay exact witnesses and control calculations for L6059.

***

The [proof](_proof.md) gives the complete hypotheses and limitations. This is an author-recorded result at tier 0; no independent examination or Lean warrant is asserted.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|The arithmetic-selection sketch]] explains the still-open all-start construction. [Executable evidence](evidence/main.py) checks the retained exact finite witnesses; it does not establish an asymptotic assertion.

## Roadmap

The weakened positive-integral-carry supplier is false. A repair must retain the maximal dyadic divisor or another absent actual-source constraint. The Collatz supplier, signed annular estimate and positive-cycle exclusion remain open.
