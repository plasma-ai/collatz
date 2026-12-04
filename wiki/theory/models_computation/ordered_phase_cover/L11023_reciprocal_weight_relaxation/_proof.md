---
name: theory/models_computation/ordered_phase_cover/L11023_reciprocal_weight_relaxation/_proof
desc: "Scalable CRT perturbations isolate the exact pure-prime coefficients omitted by a relaxed intersection argument."
tags: []
sources: []
created: 2026-10-29T10:52:00Z
updated: 2026-10-29T10:52:00Z
---

# theory/models_computation/ordered_phase_cover/L11023_reciprocal_weight_relaxation/_proof

***

Consider the reciprocal endpoint weights of [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]]. The following is a scalable countermodel to their valuation/reciprocity/real-size relaxation.
It deliberately leaves the native pure-prime coefficients; it is not
a counterexample to the full cover or an ordinary Collatz source.

Let 3/2<A/r<7/4, gcd(r,A)=1, t=A-r, and j_l=ceil(lr/t). Set p_l=j_l+l-1. Fix binary and ternary depths P,Q with both powers greater than W. For an early reflected pair write j=j_l, p=p_l and q=j-2. Its weights are u=2^p/3^(j+1), v=-3^q/2^(p+1). Put d=2^p*3^q. Choose positive
integers a,b, both coprime to 6, so that

    a/b == 3^(2j-1) (mod 2^(P-p)),
    a/b == -2^(-2p-1) (mod 3^(Q-q)).

CRT supplies a residue a_0 modulo L=2^(P-p)*3^(Q-q). Taking
a=K*L+a_0, b=K*L+1, with arbitrarily large K, makes a/b arbitrarily
close to 1 while preserving both congruences. Replace the pair by

    u'=u*(a/b),       v'=v*(b/a).

Their valuations are unchanged, u'*v'=-1/54 exactly, and their real
values are arbitrarily close to the native values. Yet

    u' == d (mod 2^P),       v' == d (mod 3^Q).

For k such pairs with sum d_l<W, selecting the same subset at the two
ends creates 2^k distinct joined integers in ONE W-window. The d_l
are superincreasing (successive ratios at least 12), so no subset
collisions occur. Adding a common odd anchor makes every point positive
and odd, without making that anchor the native unit numerator.

This is not only a fixed-size example. For 3/2<A/r<7/4, j_l<=2l,
p_l<=3l-1 and q_l<=2l-2, hence d_l<2^(7l). With W=2^(8k), or with
k=floor(log_2(W)/8), k>=2, the first k terms fit in a W-window when
the word is long enough to contain those disjoint end pairs. The
resulting occupancy is at least W^(1/8)/2. It eventually exceeds
C*W^(1/16) for every fixed C. Choosing retained endpoint moduli just
above W includes these first k bits on both sides. Thus a uniform
1/16 bound based on this relaxed data is false even when reciprocal
weights have the native real-size bounds.

The retained finite examples take K=1000. At the native W=275,23857,68716969
for r=41,306,15601 it creates clusters of 2,8,32 points, of spans
4,21028,18185764, versus native maxima 1,2,2. In the middle row the
8 points are 0,4,288,292,20736,20740,21024,21028.
`util/end_models.py` regenerates the exact rational weights from the displayed CRT construction; no cached output is a premise.

**Missing structure identified.** The new factors a/b introduce primes
other than 2 and 3. They cannot be lifted back to the original complete
integer coefficient pairs with c_l*c_(t-l)=2^(A-1)*3^(r-3).
The original forcing and pure-prime integer coefficients remain the
essential additional structure. The native reciprocal-end count is
unrefuted; the valuation/reciprocity/real-size relaxation is refuted.
An argument based on small real perturbations cannot transfer its
conclusion to these prime-adic residue sets.
