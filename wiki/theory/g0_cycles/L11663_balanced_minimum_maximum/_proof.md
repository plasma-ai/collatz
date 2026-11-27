---
name: theory/g0_cycles/L11663_balanced_minimum_maximum/_proof
desc: "Exact argument and limitations of L11663."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11663_balanced_minimum_maximum/_proof

***

Put alpha=A/K and extend H_j=P_j-j alpha periodically, where P is the
prefix sum of W. Reanchor W at a minimum of H. Each reanchored prefix
satisfies P_j>=ceil(j alpha). Since every coefficient in the carry sum
is positive, its carry is at least C(U), where U is the upper mechanical
word with prefixes ceil(j alpha).

Every rotated prefix of the lower mechanical word B is at most ceil(j alpha).
Coprimality supplies a rotation with starting fractional residue (K-1)/K;
its prefixes all equal ceil(j alpha), including the endpoints. Consequently
max_j C(rotation_j B)=C(U), and every W has maximum at least this large.
If equality holds, every prefix in the first comparison equals ceil(j alpha),
since all the summands are nonnegative and strictly increasing in their
prefix. The final exponent follows from the prescribed total A. Thus W is
a rotation of U, hence of B. Divide by the common positive D.

This argument supplies a rational extremum. It does not make the balanced
word ordinary. The independent balanced conductor calculation is retained in
[[theory/g0_cycles/L375_c1_kernel/_index|the balanced kernel result]].
