---
name: theory/g0_cycles/L2917_local_maximum_carry_graph/_proof
desc: "Exact physical conjugacy, clocked normalization, alias witnesses, and reset-anchored complete-context spacing."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:34:35Z
---

# theory/g0_cycles/L2917_local_maximum_carry_graph/_proof

All integers in this proof are ordinary integers. Write v2 for the
two-adic valuation of a nonzero integer and lowbit(u)=2^v2(u) for
positive u.

## Physical next descent states

An odd state x has exponent at least two precisely when x=1 modulo
four. Call such a state a descent state; consecutive descent states
are permitted. For such a state put v=3(x+1)/2. This is a positive odd
multiple of three. Conversely x=2v/3-1 is a positive integer one
modulo four for every positive odd multiple of three v.

Define q,s,t as on the [card](_index.md), and put l=(v-1)/2^q.
Both q and s are positive; l and t are positive odd integers. Since

    3x+1=2(v-1)=2^(q+1)l,     l+1=2^s t,

the next s odd steps have exponents

    (q+1, 1, ..., 1),

with s-1 ones. After step j, for 1<=j<=s, their values satisfy

    x_j+1=3^(j-1)2^(s-j+1)t.

For j<s this is divisible by four, so x_j=3 modulo four. At j=s
it has valuation one, so x_s=1 modulo four. Thus this is exactly
the next descent state, with coordinate v'=3^s t. The statement
includes x=1, whose next descent state is itself.

Every finite positive odd cycle contains a state one modulo four:
otherwise every step has exponent one and strictly increases. Hence
these next-maximum segments cover the entire cycle, with no condition
on return alphabets or on its primitive total exponents.

## The normalized edge and its exact exit test

Every positive odd multiple of three v<6b has a unique dyadic
multiple U=2^a v in I=[3b,6b). This is a bijection to V=I
intersect 3Z, with inverse oddpart. The raw reset is

    R(U)=U-lowbit(U)+lowbit(U-lowbit(U))
        =U+2^a(2^q-1)=2^(a+q+s)t.

One has U<=R(U)<2U<12b. It is even, so division by two if
R(U)>=6b puts it integrally in I. This is the reset Y, with
epsilon in {0,1}. Omitting this extra normalization would fail for
general descent states.

The homogeneous real map F preserves I. If E_j is the sum of its
first j denominator exponents, its jth value is

    u_j=3^j 2^(a+q+s-epsilon-E_j)t.                 (1)

Suppose first that v'=3^s t<6b. The physical coordinates after
step j are

    v_j=3(x_j+1)/2=3^j 2^(s-j)t,    1<=j<=s.

They increase with j and are all below 6b. Their unique normalized
dyadic multiples in I agree, as real numbers, with (1). Therefore
each of the first s homogeneous rows is integral. The last is the
normalized multiple of v'. This argument does not require the
endpoint to be the first odd expanded vertex.

Conversely, if all s rows are integral, (1) at j=s is an integer
dyadic multiple of the odd integer 3^s t. Its power of two cannot
be negative. Since u_s<6b, necessarily 3^s t<6b. This proves the
claimed if-and-only-if exit test. With a'=v2(u_s), the full clock
identity is

    epsilon+E_s=a+q+s-a'.                           (2)

Choosing H to contain all v=3(x+1)/2 from an actual positive
cycle makes every edge defined. Conversely a graph cycle expands
by the physical equations to a positive odd cycle. All primitive
cycles correspond after taking primitive period. The unique trivial
jump cycle is the vertex whose odd part is three.

## Why a row-level deterministic graph would lose information

At H=3, the actual positive odd path

    9 -> 7 -> 11 -> 17 -> 13 -> 5 -> 1

has descent state coordinates 15 -> 27 -> 21 -> 9 -> 3. The
first expanded segment is

    30 -> 32 -> 24 -> 36 -> 27,

where the first arrow is its reset. The subsequent segments are

    27 -> 28 -> 42,
    42 -> 24 -> 36,
    36 -> 32 -> 24.

The first occurrence of 36 represents the physical state 11 and
takes the homogeneous row to 27. The later occurrence represents
the physical descent state 5 and takes the reset to 32. Thus an
expanded value alone does not choose its next row. The path is
ordinary and unclosed; it refutes automatic row determinism and
automatic expanded distinctness for this unrestricted construction.
The jump map on V is deterministic because its entire clock is kept.

## A uniform multiplicity bound

Let one primitive physical cycle have K odd states and n local
maxima. Expanding each jump adds one reset row to its physical
steps, so the cyclic expansion has N=K+n positions. There are
K positions representing physical coordinates and n extra reset
outputs. No claim that their integer values are all distinct is made.

Fix U in I. Any physical coordinate normalized to U has the form
2^k r, where r=oddpart(U)>=3 and 0<=k<=H. A primitive physical
cycle has distinct x values, hence distinct physical coordinates.
There are at most H+1 physical occurrences at U.

For a reset output Y let r=v2(Y). For a source with parameters
(a,q,s,epsilon), its odd t equals oddpart(Y), and

    a+q+s=r+epsilon,     a>=0, q>=1, s>=1.

For each fixed (a,q,epsilon) the source is uniquely forced:

    U=2^epsilon Y-2^(a+q)+2^a.

For epsilon zero the number of possible pairs (a,q) is
r(r-1)/2; for epsilon one it is r(r+1)/2. Thus at most r^2
distinct source vertices reset to Y. Each can occur only once
among the descent states of a primitive physical cycle. Since
Y<6*2^H<2^(H+3), one has r<=H+2. The total multiplicity at
any integer value is therefore at most

    M_H=H+1+(H+2)^2.                                (3)

This overcounts inadmissible choices safely. It does not require a
positive cycle to exist in order to define or test the fiber bound.

## Complete-context spacing

Use the two homogeneous row labels and a separate label
C_(a,q,epsilon) for each reset. Its exact affine equation is

    C_(a,q,epsilon)(u)=(u+2^a(2^q-1))/2^epsilon.

The s-step clock is a property of the whole jump path; every row
in the expanded word is still labelled by its complete affine data.
Two equal length-L contexts containing J homogeneous rows give
endpoint difference 3^J times their starting difference divided by
a power of two. All endpoints are ordinary integers. If their
endpoint values differ, that difference is a nonzero multiple of 3^J.

One immediate consumer is p_H(L)M_H<N together with
3^floor(L/2)>3b: more than M_H occurrences of one complete
context must have two different terminal values. But the actual
clocks remove this multiplicity loss at the lengths of interest.

First, two occurrences of an equal complete context that contains
a reset have different terminal values. Otherwise injectivity of
their common affine map gives equal initial values. Following the
common rows to the first reset then gives equal values at two
descent state boundary positions. Normalization on these positions
is injective, with physical inverse x=2*oddpart(U)/3-1.
This repeats a physical descent state at distinct phases of the
primitive source, which is impossible. The argument uses one
closed primitive cycle; unclosed ordinary paths alone do not
justify that conclusion.

Second, put S=max s over the jumps. Every terminal coordinate is
v'=3^s t<6b with t>=1, so

    3^S<6b.                                         (4)

If 3^floor(L/2)>3b, then

    3^S<6b<2*3^floor(L/2)<3^(floor(L/2)+1).

Consequently S<=floor(L/2)<L. Every length-L cyclic window
contains a reset, since S is the longest consecutive run of
homogeneous rows. Thus two equal complete contexts at different
phases necessarily have different terminal values.

Finally resets are never adjacent, including across the cyclic
seam, so each length-L context has J>=floor(L/2) homogeneous
rows. If p_H(L)<N, a repeated context gives a nonzero integer
terminal difference divisible by 3^J, larger than the width 3b.
This is impossible. It proves the stronger consumer on the card,
with no multiplicity factor. Bound (3) remains valid for short
contexts, but is not a required loss in the decisive comparison.

## Failed ranks, controls, and remaining link

For binary popcount B, the disjoint block decomposition

    v=2^(q+s)(t-1)+2^q(2^s-1)+1

gives B(v)=B(t)+s. Normalization by powers of two preserves
popcount, so each reset loses exactly s bits. On a closed expansion,
the sum of all homogeneous popcount changes must equal K. That
is an identity, not a strict decrease. The actual descent state paths
v=147 -> 111 (x=97 -> 73) increase popcount from four to six;
v=15 -> 27 keeps popcount four while increasing the value. Thus
neither this unsigned bit count nor its lexicographic pairing with
value is a decreasing rank.

The physical conjugacy uses the positive unit forcing in 3x+1.
The 3x-1 map changes the carry, and 5x+1 changes the multiplier
and all the displayed physical formulas. Their known positive
cycles are reconstructed separately in the evidence. No step of
this proof asserts an exclusion of them or of rational cycles.
The context consumer uses nonzero ordinary integer differences;
rational or 2-adic closure cannot supply that argument.

The representation solves coverage and long-context aliasing, at
the price of retaining clock and scale data. No bound p_H(L)<N
with a long enough L is proved. Also, a polynomial bound on a cycle's
minimum does not bound its maximum polynomially without further
structure: multiplying along an arbitrary increasing part can cost
an exponential factor in K. The polynomial maximum estimate for
increasing old suffixes in the W family is therefore unavailable
here. The next required construction must control both full
contexts and their height, or use a closed-source rank that avoids
that comparison. Uniform acyclicity of this exact jump graph is
equivalent to L526; no independent strict-weakness ruling is asserted.
