---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/selection_limits
title: "What a first carry and a certificate bound leave open"
desc: "Growing Boolean collisions, the exact limits of fixed-mass separation, and scope corrections for lattice, cylinder and discrepancy arguments."
tags: []
sources: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-31T22:10:48Z
---

# What a first carry and a certificate bound leave open

***

## The growing Boolean relation

An infinite binary orbit has y_n=c lambda^n+e_n, c>0 and
0<=e_n<=1. Since lambda=243/128<2, sufficiently many subsets
of its first T+1 states must collide in cardinality and sum.
There are 2^(T+1) subsets and at most

    (T+2)[1+(T+1)(y_T-y_0)/D]

possible cardinality/sum pairs, because for each cardinality
the sums lie in one D-spaced interval. The latter bound is
polynomial in T times lambda^T. Thus two distinct equal-cardinality
subsets have equal sum. Their difference gamma lies in {-1,0,1},
has zero coefficient sum, and satisfies gamma.y=0. Its source
gamma(P/Q) is nonzero: a nonzero leading coefficient +/-1
cannot be divisible by Q.

This is a sourceful zero relation, not a contradiction. Its total
mass is unbounded with the needed support, so its first defect
may be a nonzero multiple of Q. The open input is a restriction
on that first carry for a selected family on the same original
integer. Source-preserving correction cannot remain Boolean,
by L9443. Source-changing joint selection is not ruled out.

The smaller-denominator control has P=3,Q=2 and the
everywhere-defined map F(2a+s)=3a+s. Its infinite orbit from
4 begins (4,6,9,13,19,28,42). The Boolean filter
(1,0,0,-1,-1,1) has N_0=0, N_1=1, X_0=-2 and source 5/32.
Therefore binary digits, positive exponential growth and the
rational-root theorem alone cannot forbid a Boolean first carry.
For the quinary macro multiplier, lambda=3125/128>2, so
the subset-count implication itself is unavailable.

Signed positive cycles, transported by x -> -x, do not satisfy
the positive original-source premise used here. No binary
extraction is asserted for those cycles. The full-digit map
z'=ceil(243z/128) likewise lacks the binary defect bound:
from z_0=4 it has states 4,8,16,31, and the sourceful filter
(2,-3,1) is zero then -1. Its digit defect is -128 and its
initial primitive pair is (1,-4), up to sign.

## Why fixed mass does not suffice

For any fixed k<Q, normalized nonzero polynomials

    gamma(lambda)/lambda^deg(gamma),
    ||gamma||_1<=2k,  max |gamma_i|<=k,

are bounded away from zero. Differences of k-multisets satisfy both
coefficient bounds. Otherwise, pass to a subsequence
where each of at most 2k signed terms, measured backwards from
the leading exponent, either stabilizes or tends to infinity.
Terms of the latter type vanish. The limiting nonzero polynomial
still has a leading coefficient of absolute value below Q,
contradicting the rational-root theorem. Consequently, on any
sequence c lambda^n+O(1), c>0, these bounded-mass relations
are automatically nonzero when their largest index is large.
The fixed-mass property is not an asymptotic discriminator.

A tempting growing-multiset count would use T=k and
k=ceil(2 log2(y_0+1)). If all such sums were distinct, the bound
of L9439 would already contradict y_0>=107. Indeed, for k>=14,

    binom(2k,k)-1 >= 4^k/[2(2k+1)],
    D 2^(k/2-1)>k(2k+1),

and lambda<2 imply that its source bound exceeds 2^(k/2).
The second inequality holds at 14 and its left/right ratio
increases. But source-null collisions occur at mass 371;
quotienting them does not preserve the binomial count.
The Boolean count above avoids that particular error but
retains the first-carry gap.

## Unrestricted certificates do not classify constructions

For any fixed positive integer z_0, a primitive nonzero evaluation
az_0+b=+/-2^nu o, with o positive odd and H=max(|a|,|b|), satisfies

    nu-log2 H <= log2(z_0+1)-log2 o.

The inequality need not be strict: z_0=3, (a,b)=(1,1) attains
equality with nu=2. Equality forces |a|=|b|=1 with matching
signs and z_0+1=2^nu o. For the free family
(a,2^nu-a z_0), a odd, choosing a within one of
2^nu/(z_0+1) gives H<=2^nu/(z_0+1)+z_0 and approaches the
critical ceiling. This is asymptotic tuning, not a claim about
the exact finite optimum. The source-preserving completion of
L9435 reproduces this ordinary-prefix family after full content.
L9435 is stale through [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/rational_power_scope|A literal repeated-window witness distinguishes evaluated size from coefficient height]]:
its primitive positive evaluation has certified precision 63 and l1 height
below 2^25 on a fixed finite original source. This does not give an infinite
supplier, but the evaluated-integer inequality cannot retire repetition.

A primitive form divisible by 2^nu at both c and c+2^L has
nu<=L. If nu>L, subtraction makes a even, while primitive
b is odd, a contradiction. A length-L parity window determines
a residue class, not an unrestricted integer: in z=x+1,
z=7 and z=71 share six parities 011000. A prior height bound
0<=z<2^L is needed to select a unique representative.

For z in Z_2, the nested lattice
Lambda_L(z)={(a,b) in Z^2:az+b=0 mod2^L} has determinant 2^L.
Its first minimum is bounded exactly when z is rational with
odd denominator. A rational zero vector proves one direction;
a bounded vector recurring in infinitely many nested lattices
proves the other. For irrational z, a closed-square Minkowski
argument supplies a nonzero vector of norm at most 2^(L/2).
After dividing by its gcd g, it still has nonzero evaluation
and surplus at least L/2+log2(g)-v2(g)>=L/2.
For rational z=p/q, q odd, every nonzero evaluation instead
satisfies 2^nu<=(|p|+q)H. Thus unrestricted nonzero surplus
characterizes irrationality. Allowing zero evaluation changes
this statement; rational zero lines have arbitrarily high
certified precision too.

These facts interpret certificates once constructed; they do
not classify how a contradiction supplier can be constructed.
In particular, positive bounded rational shadows are possible:
x=1+4^m follows (10)^m and reaches 1+3^m, shadowing the
positive 1--2 cycle. These changing finite sources are not
one integer supplier, but rule out a dichotomy limited to
negative or divergent rational comparison paths.

## Local distribution is a separate input

The 4^n two-ended cells of L4398 modulo 115(PQ)^n have
uniform main term (C/115)2^(-12n) in a source interval of
length C(P/Q)^n. A global normalized discrepancy below the
reciprocal number of cells would suffice for an empty-interval
argument when the main term is small. It is not necessary:
all N points may lie in [1/2,1), leaving a specified short
left interval empty while global discrepancy is at least 1/2.
An arithmetic bound for this one interval remains possible.

Similarly the formal binary identity, with r=Q/P,

    sum_(k>=0)(s_(n+k)-s_(n+k+1))r^k
      =s_n-(1-r)sum_(k>=1)s_(n+k)r^(k-1)

always lies in [-1,1], even for nonperiodic tapes. It alone
cannot prove a larger lower bound. This does not rule out
using original congruences or a narrower selected family.
No outside-source theorem is needed for these scope statements.

The actual-H2 weighted near-resonance and selected-height
links remain open. These observations rule out several
specific shortcuts; they give no exhaustive classification
of possible suppliers.
