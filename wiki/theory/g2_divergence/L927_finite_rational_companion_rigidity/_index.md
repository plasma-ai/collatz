---
name: theory/g2_divergence/L927_finite_rational_companion_rigidity
desc: |
  On one divergent positive orbit, a finite synchronous rational
  companion has eventually constant states or affine states preserving
  odd counts up to a bounded state potential. Sparse guards do not evade
  this rigidity. A last-run-marker construction remains unprovided.
tags: []
sources: []
id: L927
statement: |
  Put T_e(X)=(3^e X+e)/2 for e in {0,1}. Let x_t be one divergent
  positive integer shortcut Collatz orbit and w_t=x_t mod 2. Let S
  be a nonempty finite set and H_s in Q(X) for s in S. Suppose states
  s_t in S and bits b_t satisfy, for all sufficiently large t,
  H_{s_{t+1}}(T_{w_t}(x_t))=T_{b_t}(H_{s_t}(x_t)), with both
  evaluations defined. No regularity or density of the state domains
  is assumed. Retain the transition labels (s_t,w_t,b_t,s_{t+1})
  that occur infinitely often. After a finite time these labels form
  a strongly connected graph containing the whole actual tail, and
  each retained edge is a rational-function identity. Exactly one of
  the following holds on its vertices: (i) every H_s is constant;
  (ii) every H_s(X)=a_s X+c_s with a_s nonzero, and there are integers
  h_s such that h_{s'}-h_s=b-w on every retained edge (s,w,b,s').
  Thus in (ii) every closed path has equal numbers of input and
  output ones, and sum_{t=u}^{v-1}(b_t-w_t)=h_{s_v}-h_{s_u}
  for all sufficiently late u<v. If b has no adjacent ones and
  3^(sum_{t<N} w_t)/2^N tends to infinity, case (ii) is impossible.
  If the outputs y_t=H_{s_t}(x_t) have odd denominator, b_t is their
  actual two-adic parity, and b_t=w_t(1-w_{t+1}), then the depths
  v_2(x_t+1) are bounded. In case (ii) every sufficiently late odd
  depth is at most the number of recurrent states. In case (i) every
  sufficiently late odd depth is at most 1+max_c v_2(c), where c
  ranges over the nonzero recurrent constants. The finitely many
  earlier depths are included separately in the bound.
  This is a restriction on a proposed finite rational companion,
  not a construction of one or an exclusion of a divergent orbit.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-21T22:35:19Z
updated: 2026-10-21T22:35:19Z
---

# theory/g2_divergence/L927_finite_rational_companion_rigidity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L927_finite_rational_companion_rigidity/_proof|_proof]]: Infinitely used transitions on distinct actual inputs become rational
identities. Cycle multipliers force affine functions and an exact
odd-count state potential; constants are treated separately.

***

The finite rational-companion attempt in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/discovery_comparison|DEEP
discovery comparison]] needs more than formal 2-adic intertwining.
This claim tests the proposed rational branch equations on the one
actual orbit. It allows arbitrary sparse admissibility guards and
even a state sequence chosen with knowledge of the whole orbit.
Consequently deterministic finite-state choices are included.

The functions and the finite state set may depend on the fixed source
integer. The statement does not assume they work on any other orbit.
Two-adic parity of a rational with odd denominator means its residue
modulo two. The actual output-parity condition is needed for the
constant-state marker conclusion, not for the rational identities.
Functions attached only to transient states are unrestricted.

**Standing.** Proved at author tier 0 by Plasma AI. The
[[theory/g2_divergence/L927_finite_rational_companion_rigidity/_proof|elementary
proof]] uses distinct actual inputs, finite-graph recurrence and Laurent
expansion of a rational function. It imports no external theorem and
asserts no independent review. In particular, it does not assert
rational preservation by the last-run-marker map.

**How to verify.** Read the proof. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/discovery_comparison/_index|finite
comparison controls]] test a genuine two-state
affine companion, constant-state exceptions and the required actual
positive and signed events. The infinite graph extraction and rational
rigidity rest on the proof, not on finite enumeration.

## Roadmap

The stated rigidity is complete at author standing. A replacement
construction must change a stated hypothesis, such as a finite rational
family or the common shortcut clock, and still prove its own arithmetic
height and depth transport. No such construction is supplied here.
