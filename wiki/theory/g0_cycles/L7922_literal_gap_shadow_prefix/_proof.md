---
name: theory/g0_cycles/L7922_literal_gap_shadow_prefix/_proof
desc: "A source sign crossing gives an ordinary literal gap step; its finite shadow ends at an exact dyadic boundary, without a closure theorem."
tags: []
sources: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:50:00Z
---

# theory/g0_cycles/L7922_literal_gap_shadow_prefix/_proof

***

U never vanishes. If h is nonzero, its two normalized source values
have different powers of two. If h=0, equality would repeat a source
value a half period apart, contrary to primitivity. Antiperiodicity
therefore supplies a phase with U_i>0>U_(i+1).

The coupled recurrence is

    2^alpha_i U_(i+1)=3U_i+2^ell_i-2^r_i,
    ell=max(-h,0), r=max(h,0).

Its forcing is nonnegative when h<=0, so a positive-to-negative
crossing has h_i=H>0. Put b=U_i. It is odd and positive, and the
crossing gives 0<3b+1<2^H. Thus e=nu_2(3b+1)<H. The source
identity x_i=b+2^H*x_(i+t) gives e_i=e directly. If h_(i+1)<=0,
the height relation h_(i+1)=H+e_(i+t)-e_i would force
e_i>=H+e_(i+t)>H, a contradiction. Hence h_(i+1)>0 and alpha_i=e_i.
The next signed difference is odd. Dividing the crossing equation gives

    T(b)=(3b+1)/2^e=2^(H-e)-c,    c=-U_(i+1)>0.

Both terms are positive odd integers. Since b>=1 and 3b+1<2^H,
H>=3. The comparison is an ordinary integer comparison, not a
formal 2-adic sign operation. At changed forcing d the inequality is
only 3b+d<d*2^H and need not imply nu_2(3b+d)<H.

For the general prefix statement, suppose the shared j exponents have
sum E<H. Ordinary affine subtraction gives

    x_j-b_j=3^j*2^(H-E)y.

Its exact valuation is k=H-E since y is odd. The next two numerators
differ by an odd multiple of 2^k. If either valuation is below k,
both are equal and below k, preserving the displayed invariant after
that common step. Otherwise their valuations cannot both exceed k:
one is exactly k and the other is larger. These are the first
differing exponents. The two cumulative totals are therefore H and
a larger value. Each common exponent is at least one, so there are
at most H-1 common steps before this final step. All values remain
ordinary positive odd integers under literal iteration.

For the cycle, the other half has t positive exponents and total a-H,
so H<=a-t. Since a<2t, the substitution uses fewer than t steps.
This is a length bound on a path, not the rank of a closed target.

Neither direction at the boundary can be discarded. In
x=103=7+2^5*3, the source and shadow words are (1,1,2,1) and
(1,1,2,3), with totals 5 and 7. For x=203=11+2^6*3 the words
are (1,2,4) and (1,2,3), with totals 7 and 6. All values of both
paths exceed one. Also T(7)=11 and 11+5=16, but 7 to 5 is not a
literal edge since 3*7+1=22 is not 2^e*5. Resetting to the complement
would erase a real adjacency condition. No cyclic closure follows.
