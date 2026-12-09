---
name: research/models_computation/native_source_modules/full_conductor
title: "Full-conductor native contact quotients"
desc: "A unit parity order gives a paid balanced lift of every original image; exact quotient norms and degree-preserving projection leave source-conditioned height open."
created: 2026-10-29T09:15:54Z
updated: 2026-12-09T06:46:49Z
---

# Full-conductor native contact quotients

The arguments here are author-derived. They extend the exact native
identities in [[research/models_computation/native_source_modules/argument|native modules]] and repair the degree-existence issue in
[[research/models_computation/native_source_modules/schur|native schur]]. There is no independent tier, uniform height estimate,
pillar proof or strictly weaker keystone. The rank-two quotient idea also
appears in the fixed-ratio rigidity construction; the native calculation
below re-derives it with the time-varying odd denominators, evaluation at2
and unchanged ordinary original retained.

**Verification.** Author-recorded mathematical argument. The
[local executable evidence](evidence/_index.md) retains the full finite
input domains, exact witnesses and checker. Finite replay is not an
independent examination or a source-conditioned asymptotic theorem.

## Whole argument and the remaining hard link

Fix one positive ordinary original N and its literal shortcut orbit for
a=3 or5, b=1 or-1, keeping positive states where the signed control is used.
Write e_j=x_j mod2 and o_j for the cumulative odd count. Either choose

```text
z_j=x_j,       f_j=e_j*((a-1)*x_j+b),
```

or choose the complete normalized sequence

```text
z_j=x_j/a^o_j, f_j=b*e_j/a^o_(j+1).
```

Both satisfy 2z_(j+1)=z_j+f_j and z_0=N. All z_j,f_j belong to
Z_(2), and both reduce modulo2 to the same e_j. Put m=2d and
E=sum_(j<m)f_j X^j. At a unit parity order

```text
det(e_(i+j+1))_(0<=i,j<d) = 1 mod2,                 (Q1)
```

the balanced contact space has an exact original-image coordinate system,
with odd clearing only. Its two images are the slope u=A(2) and complete
endpoint quotient v=(N A(2)+P(2))/2^m. In particular every coprime odd
u,v gives a primitive original pair (u,2^m v-Nu), nonzero value2^m v,
and exact primitive conductor m. The entire polynomial coefficient bill,
including odd clearing and original content, is the explicit norm F_d(u,v).

For a hypothetical divergent positive ternary source, the held
nonperiodicity argument supplies cofinal orders (Q1). Thus the complete
consumer is:

1. Construct the quotient basis of L12342 at each such order.
2. **[GAP Q1]** Prove a source-conditioned bound
   mu_(N,d)<=C(N)*2^(2d)*exp(-epsilon(N)*d) at cofinally many of them,
   where mu is the exact odd-coset minimum of L12342.
3. Its arithmetic floor mu_(N,d)>=2^(2d) is then contradicted.

The universal divergence-conditioned bound in step2 is L529-equivalent:
it excludes each hypothetical divergent positive ternary original by step3,
and follows vacuously if there is none. It is not an independently confirmed K.
Its acting tool is the actual-source rational interpolation norm, not an
image-index estimate. L11176's particular primitive-integer coefficient
bound is not identified with this different, fully affine-content-refunded
norm formulation. Both have the stated divergence consumer. Cycles,
native acquisition and the other six application interfaces still require
their own suppliers in the [complete argument](argument.md).

## Exact interpolation, primitive conductor and projection

[[theory/models_computation/L12342_native_full_conductor/_index|L12342]]
proves the unit-order interpolation, saturated contact determinant,
least odd clearing, exact original content and quotient norm. Its
[complete proof](../../../theory/models_computation/L12342_native_full_conductor/_proof.md)
contains identities(Q2)-(Q8), including the floor for the exact odd coset.

[[theory/models_computation/L12343_native_original_pair_projection/_index|L12343]]
proves balanced ordinary projection of a useful integral coupled contact,
retaining the complete primitive original pair and valuation. Its
[proof](../../../theory/models_computation/L12343_native_original_pair_projection/_proof.md)
contains the full cost(Q10) and the saturated index-three fixture at
N=27,m4,d2: primitive pair(-89,2243), value-160, valuation5,
least odd clearing21, and price36188 becoming455108/21.

The paid projection repairs degree existence, but a source-conditioned
bound for tau or the required particular direction remains **[GAP Q2]**.
Cofinal unit orders do not prove overlap with separately chosen affordable
orders. Neither theorem supplies the height premise in the opening sketch.

## Exact optimization and discriminating finite tests

The quotient norm is a sum of absolute rational linear forms in u,v.
Multiplying by one common denominator makes its two weighted coefficient
rows integer. An LLL change of basis U in GL_2(Z) is used only to reduce
the enumeration. In the new coordinates (s,t), the requirement that u,v
are odd becomes one fixed nonzero parity class. Write the two integer
coefficient rows as R,S and let

```text
G=||R||_2^2 ||S||_2^2-(R.S)^2 > 0.
```

For any candidate of integer L1 price at most H, orthogonal projection
gives

```text
|t| <= H*sqrt(||R||_2^2/G),
|s| <= H*sqrt(||S||_2^2/G).                          (Q11)
```

For each allowed integer t in the first interval, the price is a coercive
piecewise-linear convex function of s. Its minimum in the prescribed
parity class occurs at a parity neighbor of a breakpoint
s=-t S_i/R_i, R_i!=0. Flat intervals are covered by their endpoint
neighbors. These finite exact tests prove a minimum. LLL itself makes no
optimality assertion. A separate full rectangle using both bounds in
(Q11) validates the implementation when that rectangle is small.

The finite tests retain originals27 and871 through d=40 and the exact
3x-1 cycles through5,17 and5x+1 cycles through13,17 through d=16.
There are54 eligible unit orders across these sources, hence108 ordinary
or normalized norms. All108 optimizer calls certify their bounded
enumeration;61 also agree with a separate exhaustive rectangle. Fifty-four
small-order cases independently check the full saturated integer contact
kernel, odd image determinant and polynomial identity(Q4).

Twenty-one useful coupled representatives, including the complete fixture
above, project with their full original pair and primitive valuation
unchanged. The long m54 fixtures at27 and871 have d27 nonunit and are
not relabeled unit examples. This calculation provides no normal-order
spacing or overlap theorem for them.

Exact comparisons of the ordinary and normalized norms also rule out a
free dominance claim. In each sector between their finitely many
breakpoints, the ratio of the two norms is a ratio of affine functions,
so its extrema occur at an endpoint or the direction v=0. At N=27,d=2,

```text
sup F_ordinary/F_normalized=5470033/648396,
sup F_normalized/F_ordinary=40775/186.
```

Both exceed one. Ordinary and normalized directions therefore require
different bills even at this one source and one balanced degree.

The fully paid ordinary minima at N=27 and871,d=40 exceed2^80 by
about0.5864 and0.1984 bits; their normalized counterparts exceed it by
about2.5010 and2.8240 bits. At871,d=24 the ordinary excess is only
about0.00006384 bits, while log2(tau) is about11.8847. A small minimum
does not control the price of all directions. Exact rational data, rather
than the rounded logarithms, establishes every comparison. None of these
finite values supplies a cofinal estimate under divergence.

## Controls and post-mortem

The square interpolation, odd clearing, primitive content and norm floor
hold for all four control cycles. Their rational parity series lacks
cofinal unit orders. A hypothetical divergent5x+1 source would have the
same unit-order construction: the new algebra provides no ternary-specific
height input. Signed b=-1 uses the exact signed coefficients throughout;
the interpolation argument does not require a positive-tail assertion.

The degree-removal attempt succeeds algebraically, with the exact cost
(Q10). Its former degree-existence gap is replaced by a quantitative
source-conditioned projection gap and an explicit order-overlap duty.
The full-conductor construction also removes the need to guess an odd
head on one chosen differential. The direct norm route has a complete
consumer and an exact finite optimizer, but its hardest source-height
inequality in the opening sketch's step2 is open. Neither saturation nor finite near
equality is that inequality. The next mathematical test is an estimate
for the actual quotient/cofactor directions on one infinite native source,
or a source-specific mechanism forcing a better useful direction.

No GE root credit, all-three-ratio extinction, arbitrary H1/reset bound,
fixed-u0 carry theorem, paid native re-entry, common-endpoint population
or full-C cycle occurrence follows from this native construction. The
seven residual interfaces are unchanged.
