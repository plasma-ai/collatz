---
name: theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_proof
desc: "Complete author proof with exact native guards and scope."
tags: []
sources: []
created: 2026-10-29T12:23:46Z
updated: 2026-10-29T12:23:46Z
---

# theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_proof

***

Use shortcut T(x)=x/2 for even x and (3x+1)/2 for odd x. For a bit word W
write N(W), O(W), C(W) for its length, odd count and affine carry. Put

    D(W) = C(W) - 3^O(W) + 2^N(W).

Thus in y=x+1 coordinates the word acts by
(3^O(W)y+D(W))/2^N(W). A word-determined head into the end of an input
word is a literal positive integer inverse path, integral on that whole
input cylinder, whose odd count is at most the input odd count. Its
relative weight is its clock divided by the input clock. Weight above 1
gives a strict L descent at a hypothetical global minimum.

## Statement

Let R start with 0, let l=|R|, o=O(R), E=l-o, and take an initial odd run
d>=3E. Define

    jmax(R) = max { O(U) : |U|=l and D(U)=D(R) }.

The greatest relative weight of a word-determined head into the end of
1^d R is exactly 2^(jmax(R)-o). It is attained by

    b = (n+1)/2^(jmax(R)-o) - 1,
    H = 1^(d+o-jmax(R)) U,

where U realizes jmax. In particular a profitable head exists exactly
when jmax(R)>o. If jmax(R)=o, the only equal-price head is the original
word itself, with source n, so the integer tie-break gives no descent.
This also decides heads into any earlier target in the prefix: append
the actual remaining input suffix, preserving their original price and
the odd-count precision bound.

This statement concerns the given finite prefix. It does not classify
heads using more odd steps than its available precision, heads after
arbitrarily many later stretches, or shadows which do not join the input.

## Native minus-map potential

For a positive integer k define

    V(7)=50;
    V(3*2^v)=8*4^v for v>=0;
    V(k)=k^2 otherwise.

For k>=2, 4<=V(k)<=2k^2. Under S(k)=k/2 or (3k-1)/2:

- an even step satisfies V(S(k))>=V(k)/4;
- an odd step with k>=3 satisfies V(S(k))>=2V(k).

For the odd exceptional inputs 3,5,7 these inequalities are equalities:
8->16, 25->50, 50->100. For every odd k>=9, S(k) is not divisible by 3
and is not 7, so V(S(k))=S(k)^2; also V(k)<=k^2 and
S(k)/k >= 13/9 > sqrt(2). For an even k, the exceptional 3*2^v chain
scales exactly, k=14 maps to the slightly larger V(7), and all remaining
cases have their usual square values. The odd step at 1 fails the
inequality; it is deliberately excluded.

A positive S-path ending at k>=2 cannot pass through 1. If it has h odd
steps and length a, multiplication gives

    3^h/2^a <= (k/sqrt(2)) * (3/sqrt(8))^h.             (P)

Indeed its initial V is at least 4 and its terminal V at most 2k^2.
This is a bound on native integer paths, with the fixed reservoir 1
explicitly separated. Negation transfers it to T-paths ending at -k.

## Decompose an arbitrary admitted head

Let N=d+l and O=d+o, and let a head H have length s and odd count h<=O.
Its input affine map b(n) has dyadic slope 3^(O-h)2^(s-N). Choose one
admitted integer source n0. Then
b(-1)=b(n0)+3^(O-h)2^(s-N)(-1-n0) is dyadic. This uses actual integer
admission; the formal carry expression alone would not remove an odd
denominator from its constant term.

The formal endpoint at n=-1 is

    P = T_R(-1) = D(R)/2^l - 1.

Because R starts with a wrong even branch at -1, P has denominator
exactly 2^l and P>-1. Once a formal T-path leaves the integers, every
subsequent step increases its denominator exponent by exactly one.
Consequently a head of length s>=l consists, at n=-1, of an actual
integer T-path into some integer z followed by a tail U of exactly l
steps, with j=O(U), from z to P. A non-integer starting b(-1) would force
s<l instead.

Write A=3^(d+o)/2^(d+l) for the input clock. Since d>=3E,

    A/(3/2)^l = (3/2)^d/3^E >= (9/8)^E > 1.           (1)

Every short head s<l therefore has clock less than A.

If b(-1)>0, all formal head values remain positive. Its affine carry is
nonnegative, so its clock is at most P/b(-1)<=P<(3/2)^l<A. If the integer
prefix ends at z=0, that prefix is the constant zero path, of weight at
most 1; its tail has weight at most (3/2)^l, again below A. These cases
cannot give even an equal-price head.

For z=-k with k>=2, let the integer prefix have h0 odd steps. Then
h0<=d+o-j, and (P) bounds its clock. The tail has clock 3^j/2^l and

    (3^j/2^l) k = C(U)/2^l - P < (3/2)^j,

using P>-1 and the exact carry maximum
C(U)<=2^(l-j)(3^j-2^j). Hence the whole head's relative weight is less than

    2^((2l+j-d-3o-1)/2)
      <= 2^((3E-d-1)/2)
      <= 1/sqrt(2).                                    (2)

Only the integer reservoir z=-1 remains.

## The reservoir is exactly the equal-deposit decoder

A tail U of length l maps -1 to P precisely when D(U)=D(R).
Its integer prehistory has at most d+o-j odd steps, and no head with
that count has clock above the all-odd head of that length. Therefore
the whole relative weight is at most 2^(j-o). This upper bound is
attained by taking the all-odd prehistory at -1. Since
j-o<=E<=d/3, its length d+o-j is nonnegative, and

    b+1 = 2^(o-j)(n+1)

is an integer on the native cylinder. Its indicated word ends at the
positive integer input target; the full endpoint equation forces every
intermediate parity. Since n+1>=2^d and j-o<=E, its donor satisfies
b+1>=2^(d-E)>=4. This proves positivity and the maximum.

If jmax=o, equality of clocks forces the head's total count and length
to be O,N. Equality in the reservoir bound forces an all-odd prehistory
of length d and a tail with count o. A word is determined by its deposit
and odd count: the parity of D determines its first bit, and the
recursions D(0W)=3^O(W)+2D(W), D(1W)=2D(W) decode the rest. Therefore
U=R and b=n. There is no hidden equal-L, smaller-integer case.


## Later anchors

At a later anchor r these are local heads with odd count bounded by the
local prefix count. Their best original price is at least
A_r/2^E >= A_r/2^(d/3). For a fixed divergent source with finite L,
2^d<=x_r+1<=A_r L+1, so this lower bound tends to infinity as A_r tends
to infinity. Earlier heads transported to this target are not subject to
the local count bound; their unchanged original price is not contradicted.

## Verification and scope

This is an author-recorded proof. The
[[research/minimum_source_descent/evidence/_index|finite evidence]] supplies
literal positive witnesses and cross-checks against a complete inverse
algorithm. It does not replace the all-length deductions above.

No all-source coverage conclusion follows. A native source is the same one
positive integer throughout; its odd congruence cannot be chosen after a
family is found. The negative ordinary paths used in the proof are specific
to the 3x+1 and native 3x-1 maps. Native control cycles and their prices are
retained in the [[research/minimum_source_descent/_index|descent sketch]].
