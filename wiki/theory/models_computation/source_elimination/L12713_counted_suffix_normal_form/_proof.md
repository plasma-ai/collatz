---
name: theory/models_computation/source_elimination/L12713_counted_suffix_normal_form/_proof
title: "Counted suffix normal form and native retiming: proof"
desc: "A sparse exact normal form retains odd counts, gives a finite decoder, and isolates the larger-offset demand in last-odd retiming."
tags: []
sources: []
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:23:09Z
---

# Counted suffix normal form and native retiming: proof

***

Shift a physical value x to H=x+1. A forward O sends H to 3H/2,
and E sends it to (H+1)/2. A length-l word with b odd letters has

    H_out=(3^b Q+m)/2^l,
    S_(0,0)={0},
    S_(l+1,b)=3*S_(l,b-1) union (S_(l,b)+2^l).

## Normal form and complete finite decoding

The constant m is zero exactly for the all-O word. Otherwise h=v2(m)
is the index of its first E. Remove O^h and divide constants by 2^h.
The resulting word has length d=l-h, begins E, and has

    m=2^h(2^d+k).

Its initial k is -1. At reduced index 1 either letter leaves k=-1;
at every later index j, E preserves k and O replaces it by 3k+2^j.
Therefore either k=-1, with an optional O at index 1, or

    k=sum_(s=0)^(q-1) 3^(q-1-s)*2^(j_s)-3^q,
    q>=1,       2<=j_0<...<j_(q-1)<d.                 (1)

The total odd count is b=h+q+epsilon. Here epsilon is 0 or 1, and
represents the optional index-1 O; it is allowed only when d>=2.
For k=-1 use q=0. Every displayed recipe gives a word, proving both
directions. In particular

    (union_b S_(l,b)) intersect [0,2^l)
       ={0} union {2^l-2^h:0<=h<l},

and no constant equals 2^l. The residual 2^l-m is nonzero and 3-free.

For fixed k>0 and q, (1) has at most one representation. Start
r=k+3^q; its lowest binary valuation is j_0 because every other
summand has a larger power of 2. Subtract 3^(q-1)*2^j_0 and repeat.
The complete decoder requires positive residuals before each step,
strictly increasing indices at least 2, and residual zero after q steps.
The candidate counts are finite because the earliest possible indices
j_s=s+2 give

    3^(q+1)-2^(q+2)<=k.

The latest indices give k<=3^q(2^(d-q)-1)-2^d. Each representation
has final deadline at most 1+floor(log2(k+3)): for its first positive
seed k=2^j-3, and after any further O the new 2^j is less than k.
Thus a longer all-E wait eventually offers no new representation of
an unchanged k. Counts must still be retained for pricing.

A largest-power greedy decoder is false: 179 has indices (2,3,4,5),
but removing the largest ternary-compatible power 128 leaves 17 after
division by 3, which has no representation. The valuation decoder does
not make this choice.

## Positivity is not admission

The actual source 6551=3^8-10 has thirteen-letter word
OOOEEEEEOOEEO, six O letters and endpoint 584. Its shifted numerator
is 9351>2^13, and k=1159 is not represented at deadline 13.
Indeed it is not a seed, and a last O can only be at 4,6,8,10, leaving
381,365,301,45. The first and last are divisible by 3; 365 exceeds
the deadline-6 maximum 179. For 301 at deadline 8, the last O is at
4 or 6, leaving 95 or 79. The former exceeds the deadline-4 maximum
11; the latter would leave 21 at its only possible last O before 6.
None is a seed. This is a complete finite nonmembership certificate.

## Creation by retiming the last odd letter

For an actual source put k_i=M_i-2^i. E leaves k_i fixed, whereas
O at index i gives k'=3k+2^i. A genuinely new positive-k membership
cannot have donor last letter O: removing a common last O would give
an earlier membership. If its final O is at j<i, then j=i modulo 2
and the required prefix value is exactly

    k0=k+(2^i-2^j)/3,                                (2)

represented by deadline j. Conversely append O at j and then E through
index i to such a prefix to obtain k'. Allow k0=-1 for a seed.
At a source E, a new hit instead requires donor last O at i, either
the seed 2^i-3 or k=3k0+2^i with k0 represented before i.

For A=14 the actual source word through clock 36 is

    OOOOEOOEEOEOEOEOEOOEOEEOEOEEEEOEEOEO.

It has 18 odd letters, endpoint 26966, k=69220811135 and preceding
k=11620357589. At i=35, choose j=33 and k0=20210292181. The donor
O indices other than the optional index 1 are

    6,9,10,14,15,17,18,19,20,21,22,24,25,29,32,33.

Including index 1 gives the native donor word

    EOEEEEOEEOOEEEOOEOOOOOOEOOEEEOEEOOEE,

with 17 odd letters and power exponent F=A+1. Both physical affine
terms agree. The guard A=14 modulo 2^34 preserves both 36-letter
prefixes, because 3 has period 2^34 modulo 2^36. In the ordinary
family of L12433 this is j=900244454 modulo 2^32. Since F<=N-1,

    Q=2^(A+1)<R,
    T^(N+72)(R-1)=T^(A+37)(Q-1).

The distinguished j_star misses this guard. The representation is a
sufficient paying domain, not a cover. The same mechanism has the
finite A=16 example at clock 18: previous k=-10915, i=17, j=15,
k0=21853 with indices (4,6,7,9,14), followed by j=15; it produces
k=98327. That example has no claimed original-price comparison.

Equation (2) also locates the failed induction: j<i but k0>k. A
smaller deadline does not supply a representation of this different,
larger offset. Neither the decoder nor this native construction forces
one unpaid source to encounter a hit.

## The complete numerical dictionary

For any actual positive endpoint x, the nonzero-m normal form yields

    Q=2^h(2^d*x-k)/3^b,       b=h+q+epsilon,
    2^d*x-3^b*R/2^h < k <= 2^d*x-2*3^b/2^h.          (3)

A canonical donor in this case has h>=1 and
v3(2^d*x-k)=b; indeed the numerator in parentheses is odd, so h=v2(Q).
Together with (1) these conditions are necessary and sufficient for a
positive canonical Q<R with the specified word. The separate all-O
case is Q=2^l(x+1)/3^l, including l=0.

Final integrality forces all prescribed binary branches: a first wrong
parity creates an odd numerator over a power of 2, which later odd
multiplication and integer addition cannot cancel. Positive starting
values remain positive. Thus (3) includes literal unequal-clock and
nonpower donors with nonzero numerical carry. It supplies a complete
interface, not a witness in the priced interval.

The grammar uses the zero additive constant of the shifted 3x+1 odd
rule. That constant is -1 for 3x-1 and 5x+1, so their seed languages
change; the argument asserts no termination of their nontrivial cycles.
Ordinary integrality enters the native examples and (3), not the formal
grammar alone.
