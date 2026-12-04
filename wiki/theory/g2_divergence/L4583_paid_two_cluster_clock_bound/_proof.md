---
name: theory/g2_divergence/L4583_paid_two_cluster_clock_bound/_proof
title: "Proof: Paid actual-clock bounds for two near-return clusters"
desc: "A uniform all-offset comparison pays the slow beat and yields a six-digit bound for two short clusters of arbitrary size."
tags: []
sources: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:40:00Z
---

# Proof: Paid actual-clock bounds for two near-return clusters

***

## The fast-phase and slow-beat comparison

The following elementary comparison supplies an actual-window bridge rather
than an uncharged Haar replacement.

Let F,G be measurable period-one functions with values in a finite alphabet. Suppose G
is piecewise constant with at most J discontinuities per period. Define

    C(psi)=integral_0^1 1_{F(t)=G(t+psi)} dt.

For delta nonzero and every positive integer V and real x,

    |(1/V) integral_x^(x+V) 1_{F(v)=G((1+delta)v)} dv
       -(1/(|delta|V)) integral_I C(psi) dpsi|
        <=(3/2) J |delta|,                         (BC)

where I is the interval between delta*x and delta*(x+V).

**Proof.** Split the actual interval into V unit intervals, writing
v=x+j+t. Periodicity makes the fast arguments F(x+t) and
G(x+t+delta(x+j)+delta t). Freezing only the term delta*t costs at most
J|delta| in the integral: a change can occur only in the one-sided
|delta|-neighborhood of one of G's jumps, in the direction of the shift.
The frozen integral is exactly C(delta(x+j)), without
an assumption on x. Also C is J-Lipschitz, by translating G and charging its
jumps. Replacing this sample by its average over the next beat segment costs
at most J|delta|/2. Sum the unit intervals. This proves (BC) uniformly in x.

The distinction from the failed exact reset is concrete. No higher phase is
reset, and no separate equidistribution theorem is invoked. The two errors
and the beat averaging time are explicitly paid. When delta is too large
relative to J, the comparison becomes useless; it is not a theorem for
arbitrary carriers without that price.

### Complete finite correlations

If F,G are constant on N equal cells, then C is piecewise linear with knots
k/N and values

    C(k/N)=# {j: F_j=G_(j+k mod N)}/N.

The entire correlation is computed, not a selected set of Fourier aliases.
The integral over a sliding interval is piecewise quadratic. Its extrema
occur at a knot of either endpoint or where C(x+w)=C(x). The checkers visit
all such candidates with exact rational arithmetic and independently
integrate at the maximizing endpoint. The vector implementation computes
all cyclic correlations by exact bitsets and checks selected shifts by direct
cell comparison; there is no floating FFT.

## The two-cluster theorem

Let A,B be nonempty subsets of {0,...,ell}, with 0 in A (the normalized
support convention), let d>ell, and put

    S=A union (d+B),       r=|A|+|B|,
    delta=3^k/2^d-1>0,
    L=3*2^ell,             J*=2184 L |B|.

Assume the explicit near-return price

    delta J* <=1/10.                              (NP)

Define

    V=ceil(20/delta),       U=L V,
    beta=1049/3645=64/729+1/5 <1/3.

**Claim.** On every actual clock sector, and for every real interval of
length U, the six-digit common-zero average of S is at most beta. Consequently
the actual phase occupancy is below 2/5 whenever

    H >=20 r U.                                   (PC)

This is uniform in all offset states, all sets A,B and all ell,d satisfying
the displayed hypotheses. In particular support size is not fixed.

**Proof of the exact carrier.** Set epsilon=log_3(1+delta). NP implies
epsilon<1. On a sector, with u=L v, the rows in A have integer frequencies

    m_i=L 3^ceil(i rho-theta)/2^i.

The other rows have frequencies (1+delta)n_j, where

    n_j=L 3^ceil(j rho-theta-epsilon)/2^j, j in B.

These n_j are integers, including theta+epsilon>1: the possible exponent -1
is paid by the factor 3 in L. Both families are native clocks up to a common
factor of three. Define their period-one code vectors

    F(v)=XOR_(i in A)c_6(m_i v),
    G(v)=XOR_(j in B)c_6(n_j v).

The actual common-zero event is exactly F(v)=G((1+delta)v). No independent
affine offsets were inserted. Each n_j<=3L, so G has at most
728 sum_j n_j<=J* discontinuities per period.

**Proof of the correlation mass.** The conditional digit law of L9433 bounds
either sign at each layer by 2/3, not just the positive sign. Iterating it
through six layers therefore gives every specified code atom of either
nonempty native clock mass at most (2/3)^6=64/729. Common multiplication by
three preserves its period law. By Fubini,

    integral_0^1 C(psi)dpsi
      =sum_a Pr(F=a) Pr(G=a) <=64/729.

This consumes the complete code laws of the two clusters. It makes no
independence assertion about the actual short orbit segment.

**Proof of the actual-window price.** A length delta*V>=20 interval of a
nonnegative period-one C bounded by one has mean at most
64/729+1/(delta*V)<=64/729+1/20. By (BC) and NP the actual mean is at most

    64/729+1/20+(3/2)J*delta
       <=64/729+1/20+3/20=1049/3645.

This proves the all-offset bound. There are at most r actual sectors. Apply
the logarithmic integration in L4582, using this number of sectors rather
than the ambient span: the phase mass is at most

    beta+rU/(H log3) < beta+1/20 <2/5

under PC. Seven successive refinements are needed for these six digit layers.
With H=3^h R and R>=1, the price is met by

    h=ceil(log_3(20rU)).

The source, row-support and coefficient costs of completing an actual bank
are not removed by this estimate.

If 0 is not selected, the same window theorem holds; charging r+1 sectors
and H>=20(r+1)U avoids using the normalized sector count. The retained
fixtures and the application to normalized characters have 0 in A.

**Exact twelve-row instance.** Take ell=5, A=B={0,...,5},

    d=16785921, k=10590737, L=96, J*=1257984.

The checker forms the full integers p=3^k, q=2^d and verifies
0<10 J*(p-q)<=q. Decimal logarithms were used only to discover this fixture;
they certify none of these inequalities. The exact prices are

    V=382405366,
    U=36710915136,
    r=12, span=16785926,
    h=28, H=22876792454961,
    phase upper=3902376270889/12709329141645 <2/5.

It also recomputes all 64 code atoms in every native six-row sector and after
the common factor three, checking the required law and scaling. It does not
enumerate the enormous U-window; the proved comparison pays it. The proof
is the universal result, and the twelve-row fixture checks the explicit prices.

**Standing and limit.** The two-cluster theorem is proved at author standing
with explicit hypotheses and prices. It fills a genuine actual-window/Haar
comparison for this family. It does not prove that every actual support has
this geometry. A dense support of long span cannot be covered by two short
clusters without making ell large; the price J* then grows exponentially
in ell. NP, the cluster-width cost and the complete code laws are required hypotheses. No polynomial price in arbitrary span is asserted.
