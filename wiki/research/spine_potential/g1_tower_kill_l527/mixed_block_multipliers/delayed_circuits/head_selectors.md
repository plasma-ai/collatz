---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/head_selectors
title: Head selectors and their missing arithmetic bridges
desc: Tie-inclusive H1 has a shallow-time selector; fixed-center ternary proximity is erased in one step and finite prime escape does not force coloops.
tags: []
sources: []
created: 2026-10-29T08:02:58Z
updated: 2026-10-29T08:02:58Z
---

# Head selectors and their missing arithmetic bridges

All orbit claims here concern the native positive shortcut map. Write
d_t=v2(x_t+1) and sigma_t=3d_t-2t. Present domination includes ties:
sigma_t>=sigma_u for every u>t. H1 means the depths at these times tend
to infinity. The following three mechanisms test possible arithmetic
inputs to the [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/_index|complete H1 price]]. None supplies its missing upper estimate.

## The exact shallow-time selector

H1 is equivalent, directly by negating shallow present domination, to

    for every D there is t0 such that for every t>=t0,
    d_t<D implies that some u>t has sigma_u>sigma_t.         (1)

The strict inequality is essential. A shallow time tied with a future
maximum is itself present-dominated. A demand for a later score at least
as high at EVERY time is not a reformulation of H1. Indeed
x_(t+1)+1<=(3/2)(x_t+1) implies

    sigma_t<=3log2(n+1)-kappa t,
    kappa=5-3log2(3)>0.

Every suffix therefore has a last maximizer, and cofinally many times are
strict future records. The demand would fail at all such times.

The formal parity word 1^1 0 1^2 0 ... separates the two conditions
without claiming any positive integer realizer. Block m starts at
c_m=(m^2+m-2)/2, with head score -m^2+2m+2. Its head scores decrease
strictly. At offset 0<=r<m, present domination is exactly 5r<=2m-1;
then the depth m-r is at least (3m+1)/5. Even inputs are not
present-dominated. Thus this word satisfies tending present-dominated
depth while every head is a strict future record.

For any witness u in (1), apply the growth bound starting at x_t. It gives

    0<u-t<(3/kappa)(log2(x_t+1)-d_t).                      (2)

Here 3/kappa is approximately 12.23927799. The selector locates a later
larger score but gives no character relation or sign in the full old
weight. Excluding all-level integer realizability, or deriving a weighted
inequality from (1), remains an additional input.

## Fixed and transported 3-adic centers

A run starting at x=2^d m-1, d>=1 and m odd, reaches 3^d m-1 after its
d odd steps. The next even step reaches y=(3^d m-1)/2, so

    v3(2y+1)=d+v3(m).

This proximity to the fixed center -1/2 disappears after one further
step. Since y=1 modulo 3, the value 2T(y)+1 is 3y+2 for odd y and
y+1 for even y; both are 2 modulo 3. Thus v3(2T(y)+1)=0.
The original source 7 gives 7,11,17,26,13,20: the head 13 has
v3(27)=3 and the next state 20 has v3(41)=0.

Transporting the center through the actual branch word repairs the false
persistence premise. Over length L with o odd inputs, the difference
from that transported center is multiplied by 3^o/2^L. This retains the
whole word and affine toll. It supplies no inequality for the full
residual weight. Local large 2-adic depth and a 3-adic congruence are
compatible by the Chinese remainder theorem; an obstruction requires
their coupled occurrence along one infinite positive integer orbit.

## Fixed prime sets and missing rank implications

Let S be the primes below 100. The first test uses each original source
2^k-1 through its first 1, with head times strictly before that visit.
A complete decreasing periodic score suffix decides every earlier
present-dominated time. No finite-lookahead criterion is substituted.

| k | heads | head pairs | both marks S-smooth | positive-depth returns checked | first descent time |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 56 | 55 | 15 | 28 | 54 |
| 40 | 152 | 151 | 16 | 75 | 119 |
| 60 | 241 | 240 | 27 | 129 | 205 |
| 100 | 409 | 408 | 11 | 216 | 363 |
| 150 | 572 | 571 | 12 | 287 | 563 |
| 200 | 773 | 772 | 15 | 394 | 744 |

Each positive-depth return satisfies the fixed-center erasure identity.
In each interval from time k to the first descent below 2^k-1, the
largest D satisfying (1) throughout the interval is zero: it contains an
actual present-dominated depth-zero time. These six sources converge and
decide neither hypothetical H1 behavior nor an asymptotic in one source.

At k=200 there are 47 transitions from a present-dominated head of depth
at least four to the next such head. Four are immediate next heads. At
the remaining 43 the counts for v3(2x+1)=0,1,2,3,4 are 17,18,6,1,1.
The initial depth-200 run next meets such a head at time 223, depth five,
with v3(2x+1)=0. These observations are finite, not a rigidity theorem.

Even a theorem forcing consecutive marks to leave every fixed S would
not force private primes or coloops at a positive rate. The non-orbit
sequence arranged in chunks

    p_1,p_2,p_1^2,p_2^2, p_3,p_4,p_3^2,p_4^2, ...

has consecutive coprimality and escapes every finite prime set, yet has
neither private heads nor projected coloops at completed chunks. No
S-unit theorem is imported here. The missing input would use the whole
native recurrence, not only prime-set membership.

In the [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/source_tolls|ordered toll account]], private-head count U satisfies U<=K, the full-cut projected coloop count. The held mass floor implies only

    bounded cofinal M(R) implies bounded cofinal K
                        implies bounded cofinal U.

Both reverse bridges are unpaid. Source 27 at cut 40 has U=7,K=8;
the mark 5 shares with 335=5*67 but no other column cancels its 67
coordinate. Source 65535 at cut 140 has U=26,K=33. Bounded K alone is
not a general analytic upper criterion; the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/mahler_costs|product countermodel]] has K=U=0 and divergent full mass even with Mahler measure one. An H1-specific sufficiency theorem remains open.

## Face floors and control periods

For a finite Laurent polynomial F and integer weight Lambda, let F_min
be its terms of minimal weight m. Define
H(zeta,z)=sum_k F_k zeta^(Lambda.k-m)z^k. The integral of
log(1+|H|^2) over z is subharmonic and radial in zeta: angular rotation
is absorbed by a Haar rotation of z, up to a unit factor. Submean at
zero therefore gives M(F_min)<=M(F). Negating Lambda gives the maximal
face too. A private prime can isolate a residual dipole as such a face,
whose mass is log((3+sqrt5)/2). This is a lower bound; deleting arbitrary
heads from an upper estimate is unjustified.

For a periodic shortcut source with state period p, h=1-s^p has complete
energy 2+2p at cuts p,2p,3p. Exact convolution gives:

| map and source | state period | complete energy |
| --- | ---: | ---: |
| 3x+1, source 1 | 2 | 6 |
| 3x-1, source 5 | 3 | 8 |
| 3x-1, source 17 | 11 | 24 |
| 5x+1, source 13 | 7 | 16 |

State period differs from head period. At a head period the ordered toll
identity Dm_k=Cm_j+Q gives Q=(D-C)m_j, so every mark prime divides the
cycle toll. Reversing the toll at a fixed depth word negates Q, leaving
prime support unchanged. Prime containment alone supplies no ternary
sign distinction. The native positive drift and the selectors above
still do not pay a complementary multiplier norm.

Standing: the identities, countermodels and face argument are
author-recorded proofs. The table and stated finite witnesses are exact
replays in the [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/evidence/_index|evidence entry point]]. No finite family is substituted for one infinite H1 integer source, and no H1 upper bound or target refutation is established.
