---
name: research/g0_cycles/trace_integrality/cofactor_descent/far_limits
desc: "The general band identity survives, but canonical width, monotonicity and the coprime quotient do not extend automatically."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/cofactor_descent/far_limits

***

Every word can be represented relative to a balanced schedule by
h_i=S_i(e)-floor(iA/K), followed by a common translation making min(h)=0.
This gives a finite band, but does not by itself bound that band's height
by the canonical height floor(log_2(M/m)). In the far case, sorted lifts
need not have the mechanical permutation.

The evidence reconstructs 529 exact cycle inputs from `evidence/assets/far_sources.json`; it does not assert they exhaust any source class. Among the 262 far controls with q>=5, where q counts states x with 2x<M:

- 185 have noncoprime counts;
- all 262 fail the canonical mechanical-rank test;
- 50 have minimum balanced-prefix width, over every rotation, strictly
  larger than their canonical dyadic height;
- their set run counts range from 3 to 16. For noncoprime cells these
  are not counts of a transversal, and E can have repeated values.

All generalized band row and full determinant identities are verified.
For example b=1081, K=15,A=32 has canonical height three, but balanced
prefix width at least four in every rotation. It refutes the unqualified
geometric identification, not an ordinary-only K<A<2K theorem: this
example has A>2K and min(x)<b. The existing b=2369 far source has K=14,
A=24, gcd=2 and min(x)>b; its E has only ten distinct elements. It still
does not satisfy the ordinary premise or normalized minimum at least
three. The tests' limitations are explicit.

There are two independent exact difficulties in the proposed far repair:

1. For H>=3, the ordinary map itself is no longer monotone on its partial
   domain. F_1(8)=16 but F_1(9)=14, with both inputs permitted. Thus the
   L2653 monotone-bound argument cannot be copied with a larger H.
2. For d=gcd(K,A)>1, O/(alpha^A-3) with alpha^K=2 is generally not Z/D.
   For K=2,A=4, alpha^A-3=1, so this quotient is zero, whereas D=7.
   The resultant is, up to sign, (2^(A/d)-3^(K/d))^d, not 2^A-3^K.
   The single coprime quotient would discard modes. The original full
   algebra/Smith conditions, or a direct full-D scalar construction,
   must be restored before attacking noncoprime far sources.

Thus the far cell is not automatically the same transversal hierarchy
with a larger canonical height. No conclusion excluding an actual
ordinary far source is warranted.
