---
name: theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_proof
desc: Two ordered limits force contradictory values at a common finite-horizon profile.
tags: []
sources: []
created: 2026-10-27T19:45:00Z
updated: 2026-10-27T19:45:00Z
---

# theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_proof

***

**Verification record.** Author-recorded proof; no independent review.
All logarithms are base two. Use the generalized edges, finite functions
R_r and I_r, and integer families M_s and U_s of
[[theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_index|L3792, which supplies all four fixed-horizon profiles]].
Its fixed-dimensional external input is inherited at that claim's standing.

## The blended finite-horizon repair is false

Let r_1,...,r_a and q_1,...,q_b be any finite lists of fixed horizons.
Write, for m>1,

```text
Z(m)=(R_(r_1)(m)/log m,...,R_(r_a)(m)/log m,
      I_(q_1)(m)/log m,...,I_(q_b)(m)/log m).
```

Suppose a finite-valued proposed potential obeys

```text
V(m)/log m=F(Z(m))+o(1)                           (4)
```

as admissible integer m tends to infinity, where F is continuous on
the closure of these profiles, in particular at their limiting common
point Z_*=(0,...,0,1+epsilon,...,1+epsilon). Then V CANNOT satisfy

```text
w(m,n)<=A+V(m)-V(n)                              (5)
```

for any finite A. Nonnegativity of V is not needed for this obstruction.

Indeed the s canonical return edges M_s->...->1 have total weight

```text
(1-epsilon)s*k+epsilon log M_s=log M_s+O_(h,s)(1).
```

Summing (5) gives liminf_k V(M_s)/log M_s>=1. By (4) and the
profile table, for every fixed s,

```text
F((min(r_i,s)/s)_i, (1+epsilon)_j)>=1.            (6)
```

The s canonical access edges 1->...->U_s have total weight

```text
-epsilon log U_s+s[(1-epsilon)h-log c].
```

Summing (5) in this orientation gives limsup_d V(U_s)/log U_s<=epsilon,
and hence

```text
F((0)_i, (epsilon+max(s-q_j,0)/s)_j)<=epsilon.     (7)
```

Only AFTER these fixed-s limits, send s to infinity. Both feature
vectors tend to Z_*. Continuity would force F(Z_*)>=1 and
F(Z_*)<=epsilon, impossible. No dimension-dependent constant has
been carried into this second limit; it disappeared in each preceding
fixed-s clock limit. QED.

This includes all finite affine blends with log m, continuous
positively homogeneous functions of finitely many R and I values and
log m, and finite min/max compositions of such blends, with a global
o(log m) perturbation. In particular selecting min or max of one
forward and one backward optimizer cannot repair their separate failures.

For a direct linear check, put V=alpha*R_r+beta*I_q+gamma*log m.
Choose s>max(r,q)+1. The inverse edge M_s->M_(s-1) forces
beta*(1+epsilon)+gamma>=1, whereas U_s->U_(s+1) forces
beta*(1+epsilon)+gamma<=epsilon. Alpha drops out because its profiles
are flat along these edges. The contradiction holds for all real
alpha,beta,gamma, not only convex combinations.

Concrete first tests of the three simplest blends use r=q=1, s=3 and
epsilon=1/100. On M_3 the normalized feature pair tends to
(1/3,101/100); on U_3 it tends to (0,203/300). Thus min(R_1,I_1)
has return-family ratio 1/3<1, max(R_1,I_1) has access-family ratio
203/300>1/100, and their arithmetic mean has return-family ratio
403/600<1. Each fails the necessary path bound by a positive linear
amount. These are exact asymptotic countertests, independent of a search.

## Scope, controls and the exact surviving repair

All banks and coefficients in both constructions are ordinary positive
integers, every canonical prefix is integral, and every competing path
starts at or ends at the prescribed bank. This is a generalized-edge
obstruction, not a Collatz H1 orbit or an unbounded cycle-mean family.

The positive rearrangements in
[[theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/cross_profiles|the cross-profile proof]]
are decisive. They do not
transfer unchanged to negative tolls. The L527 consumer still separately
needs its positive-three pd margin, which fails for multiplier five.
Bank one and seed seven's admissible root are never deleted.

An unbounded-horizon potential, or a function with essential
discontinuities at these increasingly fine arithmetic profiles, remains
outside this theorem. The full coherent packet tree attempt is also
outside it: that construction retains all original leaves instead of a
fixed finite list of optimized horizon values. Its weighted price is
still unproved on cofinal H1 prefixes. This result excludes the stated
continuous finite-feature repair. It gives neither a target refutation
nor a strictly weaker keystone classification.
