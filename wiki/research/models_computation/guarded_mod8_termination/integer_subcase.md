---
name: research/models_computation/guarded_mod8_termination/integer_subcase
desc: "Periodic codings are excluded; the aperiodic powers-of-three integrality bridge is open."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T17:47:26Z
---

# research/models_computation/guarded_mod8_termination/integer_subcase

## The exact remaining integrality problem

Suppose a parity word eventually concatenates (110)^k 10 for k in {5,6}.
Choose a block boundary. Repeated 110 maps

    n -> 9^k(n+5)/8^k-5,

and the final 10 maps x to (3x+1)/4. In the variable y=2(n+5)>0,
one whole block is

    y_next = a_k y/b_k+3,
    (a_5,b_5)=(3^11,2^17),
    (a_6,b_6)=(3^13,2^20).

Both multipliers exceed 1. Valid integers require the specified parity
congruences, not merely a positive real orbit of these affine maps.
If all block boundaries are integral, iteration backwards in Q_2 gives

    y0=-3 sum_{j>=0} product_{i=0}^j (b_(k_i)/a_(k_i)).

The series converges 2-adically because each factor contributes at least
17 powers of 2. Conversely its fixed infinite coding gives the relevant
2-adic residue conditions; the remaining issue is whether its value can
be the positive even integer 2(n+5) for n>0.

An eventually periodic block coding cannot give such a positive integer.
For a periodic tail, compose its inverse maps y -> (b_k/a_k)(y-3).
This is y -> qy-c with 0<q<1 and c>0 in the real ordering, so its unique
rational fixed point is -c/(1-q)<0. Integrality of all forward iterates
forces the same fixed point 2-adically: every other initial rational has
finite 2-adic distance from it, and the forward period map eventually
makes that distance nonintegral. A finite inverse prefix keeps it negative.

For an aperiodic coding the displayed rational-term series also converges
in R to a negative real number. It is INVALID to identify that real limit
with its Q_2 limit merely because the latter is rational. The two
completions give different limits in general; no common rational-limit
theorem has been supplied. An explicit counterexample to that general
inference is

    sum_{j=1}^N -2^j/((1+2^j)(1+2^(j-1)))
      = -1+2/(1+2^N).

Every summand is negative in R, but the infinite sum is -1 in R and
the positive integer 1 in Q_2. These denominators are not the powers
of 3 of the K(F*) construction, so this refutes the general bridge,
not the subcase. A theorem using that extra arithmetic structure is
the exact missing input. A density estimate for the 2-adic set would
not exclude all positive integers either.

Thus periodic codings are ruled out, but K(F*) remains open for aperiodic
codings. No claim of full termination or of a
successful local-termination certificate follows from this calculation.

## Forced boundary valuations

For a block (110)^a 10 the source has n+5=2*8^a*r with r odd. After one
complete block its image is 1 modulo 3. On an infinite block orbit discard
at most the first block, then write every boundary as

    n=6*8^a*nu-5,       nu positive odd.

The 110 part gives 6*9^a*nu-5; the final 10 gives
(3^(2a+2)*nu-7)/2. Equating the next boundary yields

    nu'=(3^(2a+1)*nu+1)/2^(3a'+2).

Oddness of nu' makes the exact valuation v=3a'+2, hence v in {17,20}.
Conversely any positive odd nu and a in {5,6} realize the indicated
parity block. A valuation 17 or 20 uniquely gives the next a and positive
odd nu'. This proves the infinite-tail equivalence by induction.

Nu itself need not grow at each step: a=5,a'=6 gives multiplier about
0.169. The expanding coordinate is

    y=2(n+5)=12*8^a*nu,
    y'=(3^(2a+1)/2^(3a+2))*y+3,

whose two multipliers exceed 1. Periodic/eventually periodic codings are
excluded by the retained negative rational fixed-point argument. The
aperiodic positive-integrality question remains open.

## Dimension and its limitation

The inverse branches on Z_2 are

    f_a(y)=2^(3a+2)/3^(2a+1)*(y-3),       a in {5,6}.

Their attractor lies in 2Z_2; the two images have exact valuations 17 and
20 and are disjoint. Its Hausdorff dimension is the unique s>0 satisfying

    2^(-17s)+2^(-20s)=1,

approximately 0.0541777108584. Cylinder covers give the upper bound.
Give cylinders masses equal to their contraction ratios to power s;
separation and the ultrametric ball structure give the matching mass bound
and lower dimension. The finite state-dependent scaling to nu preserves it.

This dimension computation excludes
no specified positive integer: a countable set can lie in this attractor.
Positive real forward growth also filters no coding, since every coding
gives positive real iterates y'=lambda_a*y+3 with the prescribed bounds.

The real inverse series is negative, but its real boundary term does not
vanish on a positive forward orbit. Its 2-adic boundary term does vanish
if all iterates are integral. Identifying the two limits would repeat the
already refuted completion argument. Here 3^A>2^B for the block products,
so the available 2-adic precision does not defeat denominator height.

**Exact gap:** exclude the positive even integers of the boundary form
from this specific attractor, using its actual translations and powers-of-3
denominators. Neither dimension nor real expansion proves that separation.
