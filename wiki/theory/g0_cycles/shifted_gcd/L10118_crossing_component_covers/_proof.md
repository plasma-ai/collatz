---
name: theory/g0_cycles/shifted_gcd/L10118_crossing_component_covers/_proof
title: "Complete covers and weighted component descent"
desc: "Physical cylinder replay, guarded ordinary loops and finite integer rank."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# Complete covers and weighted component descent

***

Work with ordinary positive coordinates U and physical numerator
n=14U-5. A row is permitted when the exact valuation of 3n+5 is
e=1 modulo three. Every certificate starts from one common cylinder
u=r+2^b*z. Its two physical affine expressions are

    n_L=14*2^b*z+14r-5,
    n_H=14*8^l*2^b*z+14(8^l*r-a)-5.

## Complete cylinder certificates

The two adjacent assets `initial_consumers.json` and `covers.json`
retain every residue, exponent word and endpoint. A row n=A*z+C
has exact valuation e throughout the cylinder when
v2(3C+5)=e<v2(3A). The checker verifies this equality for every
row. Rejection leaves include the exact forbidden final exponent.
On a nonrejecting leaf both words have the same physical length and
the endpoint satisfies the specified affine identity S(j,b), including
any exchange of slope order. Pairwise residue disjointness and total
dyadic mass one prove coverage of all ordinary inputs. Positivity is
imposed by the initial pair; allowed U maps have positive slopes and
nonnegative intercepts and therefore preserve positivity.

A rejection may look farther ahead on one path than the shared clock.
This is valid for excluding two infinite paths, but these partitions
are not censuses of all finite first returns.

The first nine covers have only rejection or held-consumer leaves:

| State | Leaves | Reject | Held |
| --- | ---: | ---: | ---: |
| (1,15) | 8 | 7 | 1 |
| (0,-10) | 27 | 23 | 4 |
| (0,-150) | 101 | 91 | 10 |
| (2,-1305) | 4 | 4 | 0 |
| (0,-55) | 35 | 33 | 2 |
| (0,-75) | 26 | 23 | 3 |
| (0,-25) | 12 | 10 | 2 |
| (0,-460) | 56 | 54 | 2 |
| (3,700) | 82 | 72 | 10 |

The three further covers at (2,-25),(0,-70),(0,-15) have respectively
5,114,25 leaves, with 4,105,21 rejects and 1,9,4 held-consumer exits.
These use only the stated premises and the preceding nine consumers.
Thus each has the claimed eventual equal-clock coalescence property.

## Guarded self-returns and rational controls

At S(3,3130) the complete cover has 29 rejection leaves, two held
exits and one self-return. The last has domain u=144 modulo 256 and
words (1,1,1,1,4), (1,4,1,1,1). Its scalar map is

    u'=(243u+80)/256.

Every positive ordinary input in this cylinder has u>=144, so u'<u.
An infinite pair cannot remain on this branch indefinitely because
its positive integer values strictly decrease. Its other exits have
already been consumed. This proves the thirteenth consumer.

The alternative S(0,-25) cover unfolds the held S(1,40) consumer. It
has 32 rejection leaves, two held exits and the same guarded self-map,
with words (1,1,1,1,4), (4,1,1,1,1). The rational fixed value 80/13
is preserved in both constructions. Their rational pairs are
(80/13,270/13) and (80/13,405/13), respectively. Ordinary descent uses
the actual cylinder, not an unguarded assertion for every real input.

Indeed the one-row crossing from (144,169) to (216,32), exponents
(1,4), increases the absolute value of the proposed weighted potential:
|J_after|-|J_before|=352/595>0. The full guarded return gives 144->137.
An absolute-value extension of J is therefore false.

## The finite component

For D and E as in the statement, the exact full-input covers are:

| State in D | Leaves | Reject | Held | Edges |
| --- | ---: | ---: | ---: | ---: |
| (3,2160) | 21 | 20 | 0 | 1 |
| (4,14760) | 70 | 66 | 1 | 3 |
| (5,18880) | 47 | 45 | 0 | 2 |
| (5,29020) | 363 | 344 | 9 | 10 |
| (5,32380) | 80 | 77 | 1 | 2 |
| (6,115130) | 2 | 1 | 0 | 1 |
| (6,172695) | 40 | 37 | 1 | 2 |
| (10,383499900) | 29 | 28 | 0 | 1 |
| (6,501975) | 19 | 18 | 0 | 1 |
| (5,94120) | 440 | 409 | 21 | 10 |

Every edge has target in D union H union E. Put

    p(l,a)=(a+5/21)/8^l-5/168,  J(l,a,u)=u/p(l,a).

All weights in this finite set are positive. For each retained edge
u'=A*u+c, the checker verifies

    A/p_target-1/p_source < 0,
    (A/p_target-1/p_source)*u_min+c/p_target < 0,

where u_min is the least integer in that actual cylinder making both
source coordinates positive. This proves strict decrease on the whole
positive cylinder. The 33 exact comparisons are the complete edge set.
Multiplying J by a common multiple of the denominators of the finitely
many rational weights 1/p makes it a positive integer rank. It cannot
decrease along an infinite sequence of edges staying inside D. An
infinite permitted pair cannot take a rejecting leaf, so it coalesces
at a held consumer or reaches H union E after finitely many edges.

The simpler rank 2^l*u fails on the actual (1,1) row from
S(6,115130) to S(6,172695). The finite weighted repair does not control
all excursions leaving D. In particular, no complete cover of E is
claimed, and no cycle exclusion follows without its full return data.

## Integrality and scope

The infinite-path conclusions use one common ordinary input and strict
descent of an integer rank. They are not conclusions about a family of
unrelated residue classes or a rational fixed point. The denominator-13
controls survive exactly. Sign or multiplier changes alter the physical
valuation rows and the weight comparisons; no unchanged-map argument
is transferred to those controls. All verification is author-recorded.
