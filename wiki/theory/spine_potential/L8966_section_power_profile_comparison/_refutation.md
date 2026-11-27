---
name: theory/spine_potential/L8966_section_power_profile_comparison/_refutation
desc: "Every power tilt of the transported birth measure fails the section comparison even after arbitrary correction on the specified finite core. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8966_section_power_profile_comparison/_refutation

***

Use positive shortcut T, lambda_t(m)=3^o_t(m)/2^t, s=1/4,
alpha=5/4, a(m)=2^v_3(m+1), v(m)=a(m)/(m+1)^alpha,
h(m)=floor(log_2 m), and B_K=[2^K,2^(K+1)) intersect positive integers.
Write phi_p=(2^(-p)+(3/2)^p)/2 and A=(3/2)^s. All extended identities
are nonnegative sums. The source-transfer notation is defined below.

Use the actual section, U and nu of
[[theory/spine_potential/L8965_section_source_intertwining/_index|L8965]].
The statement is refuted for every real theta by two exterior witnesses.
Their complete incoming prices are certified as follows.

## Complete price enclosures

For a fixed unit y in S let o=ell(y). A source m with h(m)=K and
T^K(m)=y has exactly o odd steps, by the birth bracket. Enumerate the
actual guarded predecessors for K<64, retaining only h(m)=K and exactly
o odds. If a partial inverse state n at depth d has h(n)<d, it can be
discarded: an inverse even step preserves h(n)-d and an inverse odd
step decreases it. This removes no possible birth.

Each retained term has fourth power

    2^(4 v_3(m+1)) 3^o / ((m+1)^5 2^K).

Its fourth root is enclosed using integer fourth roots on a 2^60 grid.
Transfer coefficients have independent rational fourth-root enclosures
on a 2^80 grid. All reported comparison signs are decided with rational
interval arithmetic, not floating diagnostics.

The infinite omitted source tail has an explicit upper bound. Since
2^3<3^2, 2^v_3(m+1)<=(m+1)^(2/3). Thus every birth term at depth K is
at most 3^(o/4) 2^(-5K/6). There are at most binom(K,o) binary words,
each giving at most one inverse source. Set r=9/16; r^6>1/32 gives
r>2^(-5/6), and 3^(o/4)<=2^o. For L=64 and
q=r(L+1)/(L+1-o)<1, the ratio of consecutive binomial tail summands
decreases with K. Therefore

    sum_(K>=L) omitted birth prices
      <= 2^o binom(L,o) r^L/(1-q).                       (NU-TAIL)

For endpoints outside S or divisible by 3, nu is exactly zero. This
certifies complete incoming prices for the selected rows, including
arbitrarily large original sources; it is not a bounded-source census.

## First comparison and the two-return repair

The global comparison U nu<=rho nu with rho<1 is FALSE. The
following certified lower ratios exceed one (decimal displays are only
readable summaries of the retained rational intervals):

    y          (U nu)(y)/nu(y), lower bound
    1          1.13924625
    4          1.37212077
    10         1.18601527
    13         1.41293213
    16         1.25336595

Grouping TWO returns also fails to contract this same profile:

    y          (U^2 nu)(y)/nu(y), lower bound
    1          1.34646929
    10         1.60306655
    13         1.12419517

These are fixed-profile comparison counterexamples. They do not refute
every block length, an integrated norm estimate, or the full Green sum.

## A finite correction that works locally, and exterior failures

The set D={1,4,5,10,11,13,14,16,17} is forward closed under R. Its edges,
written (input,output,ordinary length,odd count), are

    (1,1,2,1), (4,1,2,0), (5,4,2,1), (10,5,1,0),
    (11,17,1,1), (13,10,2,1), (14,11,2,1),
    (16,4,2,0), (17,13,2,1).

The only cycle is 1's self-return, with coefficient (3/4)^s<1.
For any fixed finite nonnegative exterior profile f, set w=f on D^c
and solve

    w_D=(I-U_D)^(-1) [nu_D+(U_(D^c) f)_D].

The finite resolvent exists and is nonnegative, and w-Uw=nu on D.
Because D is forward closed, this correction changes no incoming row
outside D. This repair is PROVED at its finite scope.

For f=nu the exterior comparison is still FALSE:

    (U nu)(28)/nu(28) > 1.34304309,
    (U nu)(40)/nu(40) > 1.16371521.

The incoming row at 28 consists exactly of (112,2,0) and (37,2,1).
The row at 40 consists exactly of (160,2,0) and (53,2,1). These are
actual paths and complete original-source prices. The failure outside
this D does not refute a repair on some larger finite core.

## Every power tilt fails, including after this core correction

Try the more flexible exterior profile f_theta(y)=nu(y)y^(-theta).
First, no real theta works globally without correction: for theta<=1,
the single edge 5->4 already gives

    (3/4)^s nu(5)(4/5) > nu(4);

for theta>=1, the single edge 11->17 gives

    (3/2)^s nu(11)(17/11) > nu(17).

Both strict inequalities are certified by (NU-TAIL).

There is a stronger two-witness exclusion OUTSIDE D. At y=28 both
parents 112 and 37 exceed 28, so the incoming ratio for theta<=3/4
is at least its value at theta=3/4. Certified fourth-root arithmetic
gives this latter ratio >1.07447566. At y=44 the incoming one-step
odd parent is 29<44; for theta>=3/4 its single contribution is at least

    (3/2)^s nu(29)(44/29)^(3/4)/nu(44) > 1.14036329.

The compared parents are all outside D. Thus for EVERY real theta,
arbitrary alterations confined to D cannot make U f_theta<=f_theta
outside D. At theta=1 the two exterior rows distinguish a failed repair:
the certified full ratio at 28 is <0.99950442, but that at 44 is
>1.27039627. This distinguishes an actual failed repair from simply
repeating the first witness.

Standing: the proposed power-profile family, with this finite core,
is FALSE. No claim is made about every larger finite core, every
non-power profile, every return block, or the fixed-v Green norm.
