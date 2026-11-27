---
name: research/g0_cycles/trace_integrality/segment_filters/virtual_filters
desc: "A virtual zero word isolates one fifth, and every positive nonrotation literal filter strictly lowers original maximum."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/segment_filters/virtual_filters

***

## A virtual source with only one possible fifth

Let e be any primitive positive odd integer 3x+b source with b>0 odd and
cyclic blocks `11 2^t`, t>=2. Keep its original K,A,D,M. Let Z be the set of
second-one positions, let B=|Z|, and put

```text
h_i=1 if i is in Z, otherwise 0,
U_i=2^(S_i+h_i),
f_i=e_i+h_(i+1)-h_i.
```

The virtual word f consists of blocks `20 2^t`: its zero positions are
exactly Z and all other letters are two. It is a formal forcing word, not
an ordinary itinerary. Its role is to prepare the actual source algebra
for a subsequent literal construction.

Directly at each position,

```text
(Y+2)U=6W,
U=6(Y+2)^(-1)W.
```

Indeed `2^(e_i)2^(h_(i+1))+2*2^(h_i)=6`: the three cases are first one,
second one, and two. The operator Y+2 is a unit over Q because A>K.

Let `J=6(Y+2)^(-1)C`. Then `(Y-3)J=bU`. Its virtual states `j_i=J_i/U_i`
have the explicit source laws

```text
j_i=(3x_i-b)/5       at a second one,
j_i=(6x_i-b)/5       elsewhere.
```

These formulas can also be checked through the virtual rows, including the
zero row. In particular

```text
5J has integer coordinates,
(Y+2)J=6C has integer coordinates.
```

This uses every state of the one actual integer source and its wrap. No
assumption about target integrality is used. All other source valuations
have already been retained, and only one fifth can remain in a coordinate
of J.

Let R be the rational localization with denominators prime to the full D.
For any polynomial F with coefficients in R and `F(-2)/5 in R`,

```text
F=(Y+2)Q+5c  implies  FJ=Q(6C)+c(5J) in R^K.
```

If FU is a positive-power forcing vector with positive adjacent exponents,
normalize its initial power to one. The resulting literal states have
denominators dividing D and also prime to D, and hence are integers. They
are positive and odd. This retains full prime powers, including primes
dividing K, without a Fourier projection or a separate-mode assumption.

The criterion is sufficient. An individual supplied filter can still be
integral through additional actual-cofactor cancellation when it fails this
criterion; finite tests distinguish these two facts.

## Proved rank theorem for every positive filter

Suppose F is a polynomial in the cyclic algebra whose nonzero coefficients
are positive. Distinct shifts are combined modulo K, with the wrap factors
`2^A` absorbed into their positive coefficients. Suppose its forcing image
`V=FU` is a positive literal word. The rank argument needs rational positivity,
not integer admission of the target.

### The target is binary and its ones are a union of zero sets

At each row, the ratio `V_(i+1)/V_i` is a positive weighted average of the
virtual ratios 1 and 4. If it is a positive integral power of two, it is
either 2 or 4.

If no contributing virtual shift has a zero at that row, the ratio is 4.
If any contributing shift has a zero, the ratio is less than 4; positive
literalness then forces ratio 2. (All contributing shifts zero would force
ratio 1 and is rejected.) Thus, for the support S of F,

```text
{target ones} = union over s in S of (Z-s).
```

The target has the same A and K, and `A=2K-2B`. Therefore this union has
cardinality exactly 2B. This is an exact necessary condition on a positive
filter, not a heuristic about random words.

### Literalness fixes the mass on source peaks

Call a source position a peak when it follows the second one of a pair.
Let M be the source maximum. The virtual state bounds are

```text
peak:       j_i <= H=(6M-b)/5,
nonpeak:    j_i <= N=(9M+b)/10 < M.
```

For the nonpeak bound, a position other than a second one follows a two,
so `x_i <= (3M+b)/4`. At a second one,
`x_i <= (2M-b)/3`, giving the still smaller bound `(2M-2b)/5` for j_i.
The source lies above b because it is a positive nonconstant binary cycle.

The target state is the positive weighted average of the contributing
virtual states, with weights proportional to their contributions to V.
Look one row earlier. If any shift contributes a virtual zero there,
literalness requires a target ratio 2. If its preceding zero mass fraction
is w, then

```text
2 = w*1+(1-w)*4,  so w=2/3.
```

At the current row those zero shifts have become source peaks, and their
weight fraction is `(2/3)/2=1/3`. If there was no zero, the peak fraction
is zero. Consequently every target state is bounded either by N or by

```text
(H+2N)/3 = M.
```

Thus every positive literal filter has maximum at most M.

### Strictness and original rank

The maximum of a primitive actual source occurs at a unique phase. Equality
in the preceding estimate requires every peak term to come from that phase
and every nonpeak term to come from the unique first down-step after that
same maximum. Hence equality can occur only when the positive support
consists of two adjacent shifts. A support of at least three distinct
shifts has strict maximum decrease. Two nonadjacent shifts also have strict
maximum decrease.

The adjacent two-shift case is precisely the source-rotation exception:
its union of zero sets gives the source's original pair of ones at each
block, and `(Y+2)U=6W` realizes that rotation. No monomial has a positive
literal output because the virtual zero rows survive.

The target primitive period is at most K. The positive binary word has
both ones and twos and is nonfixed. After the admission condition in the preceding localization lemma is
met, every nonrotation positive filter therefore gives lower original rank.
This proof uses the original primitive source and does not count an
artificial repetition as a rank decrease.
