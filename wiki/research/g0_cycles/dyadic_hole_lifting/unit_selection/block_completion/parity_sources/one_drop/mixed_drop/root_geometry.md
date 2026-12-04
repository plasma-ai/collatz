---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/root_geometry
desc: "Fixed-point and weight pinning, exact phase bounds, separate entropy and its limits."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/root_geometry

***

For a three-label wrap arc, write x_t=s_t(Q)X+kappa_t(Q), retain the
whole expression Q*T_raw=R(Q)X+C(Q), and remove the polynomial coefficient
content of the raw canonical vector c(Q)=1 cross l(Q).

The same-side arc has map x->p*x+c1 and nonempty length n, so
p=3^n/2^S!=1. Its fixed point is phi=c1/(1-p). Split the crossing arc
into F(x)=f*x+cF, the closing row (3x+1)/Q, and G(x)=g*x+cG.

## Fixed point and weight equations

At a common root Q0!=0 where the raw vector is nonzero, 1,l,s,kappa lie
in its orthogonal plane. The vectors 1 and s are independent because the
same-side slope differs from one. Since the reference map is X itself,
kappa=phi*(1-s). Therefore every map has the same fixed point phi, and
l belongs to span(1,s). Conversely these two conditions imply R=C=0.
The crossing fixed-point identity is

    Q0=g*(3*f*phi+3*cF+1)/(phi-cG).                     (FP1)

Its Moebius determinant in phi is -g*(3*f*cG+3*cF+1), strictly negative.
It is separately injective in cF and cG whenever it defines a nonzero root.
Zero denominators do not create a simultaneous-zero exception. If the raw
vector vanishes at Q0, all three weights agree there. That is a coefficient
content case with Q0 a positive power of two. Pair reduction removes that
content and is kept separate.

Normalize the weights in the two layouts to (mu,1,Q*nu) or (1,Q*u,Q*v).
Let sigma=3*f*g, excluding the same-side slope p. Weight collinearity gives

    WR1: (p-1)nu Q^2+(1-p*mu)Q+(mu-1)p*sigma=0,
    WR2: (v-u)Q^2+sigma*(p*u-v)Q+sigma*(1-p)=0.

Neither polynomial is identically zero, since p!=1. Thus each proposed
weight recipe pins at most two possible nonzero root values independently
of the complete-block affine constants. Exact rational discriminants are
used in the finite slope-data probe.

## Exact phase window and separate injectivity

On every growing literal arc with homogeneous multiplier P,
1<=x_end/(P*x_start)<=1/rho. The transported arc offset is at most the
full-cycle offset; this gives the upper inequality. The products
pi_t=l_t*s_t consequently have max(pi)/min(pi)<2/rho<4. Relative dyadic
weight recipes number at most 25. The limiting factor-two window used by
fixed-length exploratory tests is not a uniform replacement for this bound.

Condition on all mixed block types, the label-containing blocks and all
other sub-arcs. Each free block has fixed slope 81/64 and four constants
beta/64, beta in {65,89,125,179}, with distinct residues modulo 81.
Successive reduction modulo 81 decodes each free choice, even with fixed
1111 blocks between them. The fixed-type slope does not depend on those
choices. Hence the same-side fixed point and each crossing sub-arc's affine
constant are individually injective in their free block words. The
fixed-point formula above transfers that injection to Q0.

For a chosen sub-arc with U free blocks, the common-root event therefore
has mass at most 50*4^(-U), after the union over weight recipes. Recipes are
proposed before exposure; realization is an event, not a conditioning that
could bias the free choices. Averaging its m independent type bits gives
50*(5/8)^m. The longest of the three sub-arcs has at least L/12-6 complete
blocks. This is the long-arc input to the mixed wrap theorem.

## Exact limitations of deterministic root counting

Separate injectivity is not joint injectivity. Let w be j arbitrary
1113-permutation blocks followed by 1113, use w as the same-side word and
w without its final exponent as F, and take G empty. The 4^j diagonal
choices of the two independent sub-arcs all give Q0=8. Their mass is
4^(-j), not 4^(-2j). These aliases are not claimed to satisfy realized PIN
weights. Restricting joint injectivity to a non-dyadic realized event remains
an open possibility.

For a dyadic fixed-point coincidence Q0=2^e with e>=1, both words are
periods of the same literal odd rational orbit: the cyclic numerator is odd
and the denominator is odd, and valuations determine the next state
uniquely. Thus they are powers of a common primitive word. A UOD same-side
word forces e in {1,3}. This observation is not a proof that all realized
dyadic aliases are impossible; no length-independent numerical equation
for the all-ones alias is assumed.

An elementary auxiliary uniqueness statement is also available. If
2*exp(2h)<3^n, at most one reduced rational a/b of height
max(|a|,|b|)<=exp(h) can satisfy v3(b*2^k-a)>=n. Subtract two such
congruences: the determinant ab'-a'b is divisible by 3^n and has smaller
absolute value, so it vanishes. This does not count how many position and
weight recipes can produce that one root; it alone gives no summable UOD
bound.

The slope-data census through total nonclosing length 24 has 24 rational
noncontent PIN records, 19 different roots, all non-ternary-units, and
maximum collapsed-recipe multiplicity three. It is not a census of literal
cycle membership or all placements, and cannot establish a uniform count.
The optional fixed-point enumerators expose the local factor-two searches
and native-sign comparisons without contributing an unproved infinite
coprimality premise.

[[theory/g0_cycles/L8584_mixed_wrap_content/_index|The mixed wrap theorem]] uses the separate injection and random closing exponent, rather than this missing deterministic root count. [[theory/g0_cycles/L8588_bounded_wrap_root_classification/_index|The bounded-family counterexample]] prevents silently using the same per-gap injection for four-label bounded forms.
