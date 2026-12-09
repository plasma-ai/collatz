---
name: theory/spine_potential/L8971_integer_source_target_horizon/_proof
desc: "Exact binary/ternary quotient matching and localization of size-window collisions. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L8971_integer_source_target_horizon/_proof

***

**Verification.** Author-recorded argument only. Finite executable checks do not replace its universal reasoning.

Write m=q2^t+a with 0<=a<2^t. Integer inputs congruent modulo 2^t
have the same first t parities, by induction on the shortcut branches.
If o is their odd count, affine composition gives
T^t(m)=q3^o+T^t(a). Nonnegative integers remain nonnegative.
Strictly negative integers also remain strictly negative under the
integer extension of T. Since a-2^t has the same parities,
T^t(a-2^t)=T^t(a)-3^o<0. Hence 0<=T^t(a)<3^o, proving the quotient
identity and its stated equivalence, including a=0 and t=0. (This parity-vector residue bijection and affine iterate law along residue classes are [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For x in B_K it follows that 3^o<=y<2*3^o. These intervals are disjoint
as o varies, so all predecessors of y in the same B_K have the same o.
If i_0<...<i_(o-1) are the odd-step positions, then

```text
2^K y=3^o x+B,
B=sum_(j=0)^(o-1)3^(o-1-j)2^i_j,
3^o-2^o <= B <= 2^(K-o)(3^o-2^o).
```

The bounds use j<=i_j<=K-o+j and a finite geometric sum; for o=0
both bounds are zero. Subtract the two affine identities and divide
by 3^o to obtain the diameter. The number of integer predecessors
is at most one plus its floor. For o=K the diameter is zero, and
for o=K-1 it is less than one. This proves injectivity in both cases.

A fixed word's target congruence modulo 3^o cannot be averaged over
a complete target period while remaining in the late strip y<3^o.
This obstructs that fixed-word averaging step only; it is not a
prohibition on joint arithmetic across words or original sources.
