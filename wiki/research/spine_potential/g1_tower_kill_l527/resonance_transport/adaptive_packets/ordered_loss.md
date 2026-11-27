---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/ordered_loss
desc: "Complete same-orbit support graphs, exact accumulated-loss optima, a width-five repair, and the limits of grouping transported atoms."
tags: []
sources: []
created: 2026-10-26T20:40:00Z
updated: 2026-10-26T20:40:00Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/ordered_loss

***

Use the finite integer fixtures and packet classes in the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/normalization|normalization
calculation]]. Every suffix bank M_j belongs to the same original
integer. Adjacent suffix corrections satisfy

```
C_j=3^a_(j+1)*(2^g-1)+2^k*C_(j+1), k=g+d_next.       (1)
```

The graph permits every exact replacement of a correction support
representing this same query. Thus each pair of adjacent valid supports
has an identity edge; different odd bank multipliers can be reconciled
by cross-multiplying the identities. The chosen paths below all have
bank multiplier one. Every output pays its full coefficient product.
This is a deliberately permissive graph. A failure in it also defeats
a more restricted local rule within the same packet class.

## Complete lists and exact optimization

For strict envelope a_j, zero bank shift, unchanged total, at most
three corrections, and positive gain relative to the common terminal
pole, the complete suffix list sizes are

```
depths 2,3,4,5,6:   1,4,18,110,1;
depths 2,3,3,5,6:   1,13,22,110,1;
depths 2,3,4,5,6,7: 0,0,3,9,76,1.
```

The terminal list contains the terminal pole itself. For a state with
product P at a suffix having remaining prefix clocks K_rem,D_rem, put

```
R=P^3/2^(2K_rem-D_rem), Q-Q_terminal=-(1/2)log2(R).    (2)
```

All comparisons are rational. Traversing backwards from the terminal
R=1, a quality loss contributes half the logarithm of
max(1,R_new/R_old). Dynamic programming over every state minimizes
the product of these factors, not just the net quality change. At each
state its least cost is the minimum incoming cost times that edge's
factor; induction proves the finite optimum. Equal-price states can
share the cost only because complete exact-identity edges have already
been established. Their supports are still retained. This does not
justify replacing supports by scalar scores for a future constrained
cancellation rule.

## A monotone repair and a necessary loss

Selecting the strongest packet separately at each suffix gives
negative backward drift on the four-reset examples. The ramp still
has a zero-loss joint path with products, from terminal to origin,

```
1 -> 7 -> 43 -> 203 -> 595,
R: 1, 343/512, 79507/131072, 8365427/16777216,
   210644875/1073741824.
```

The ratios decrease. In contrast the perturbed chain has no monotone
path in the complete graph. A monotone existence test may choose the
largest R_new<=R_old at each layer: it leaves the widest permitted
interval for the next layer. That test fails at the original bank.

Its exact minimum accumulated negative quality is

```
(1/2)log2(42875/42592)>0.                             (3)
```

An optimal path has products 1,7,55,175,697. Its only loss is at
55->175, where the two ratios are 166375/262144 and
5359375/8388608. The corresponding correction supports are

```
-5*3^8+2^13+11*2^5*3^6,
-175+2^3*3^11+2^18*3^3.
```

The last support is the P=697 identity in the normalization page.
All other selected supports are regenerated with the exact graph.

For this particular chain, carriers below terminal quality cannot
improve (3) within the same strict, unshifted, unchanged-total
width-four class. The four nonterminal values of m=2K_rem-D_rem
are 29,23,18,9. Since P is a positive integer prime to 6, the first
possible products with P^3>2^m are 815,205,65,11. Each ratio
P^3/2^m exceeds 42875/42592. A first dip below terminal quality
already costs at least half the logarithm of that ratio. Equality
with terminal quality is impossible because P is odd and m>0.
This argument is specific to these clocks and prices; weak carriers
cannot generally be discarded.

## A width-five repair

The five-reset ramp has no positive-gain width-four state at its first
two strict-envelope suffixes. Augment the lists by all positive-gain
partitions of their literal correction terms into at most four groups,
and add the P=595 four-correction identity at the original bank.
This construction gives the zero-loss path

```
1 -> 7 -> 53 -> 269 -> 307 -> 595.
```

One penultimate correction support is
3^22+2^18*3^7+2^26+307*2^5*3^13. The terminal replacement is
17*3^23-35*2^3*3^13+2^22*3^7+2^30. All identities obey (1).
This is a successful construction, not an exhaustive width-five
search and not a claim that width five always suffices.

## Other full graphs and the actual seed-seven bank

The debt factors, whose half-logarithms are the losses, for the eight
original fixtures are:

| Fixture | Minimum factor in the positive-gain graph |
| --- | ---: |
| Constant depth two | 1 |
| Constant depth three | 125/32 |
| 3,3,2,2 with unit gaps | 1 |
| Alternating 2,3,2,3,2,3 | 117649/32768 |
| Rising 2,3,4,5,6 | 1 |
| Perturbed 2,3,3,5,6 | 42875/42592 |
| 4,1,2,1,4 with gaps 1,2,1,1 | 1 |
| 3,3,2,2 with gaps 2,3,1 | 1 |

The 3,3,2,2 suffix lists have sizes 73,127,63,1. The positive
constant-three and alternating optima do not exclude improvement by
carriers below terminal quality. The extra exclusion above applies
only to the perturbed example. A factor of one is already minimal
because accumulated negative quality cannot be negative.

On the actual seed-seven trajectory the original bank is M_0=1.
At its first eight reset prefixes, complete strict-envelope, unshifted
searches with at most three corrections and absolute quality Q>1 give

```
0,62,159,174,117,167,66,46
```

states. The three-correction search rejects respectively
0,8,38,68,102,164,236,387 supports with a zero subsum containing
the bank. These finite counts do not imply an infinite supply.
Fixed-bank finiteness continues to apply.

## The merging post-mortem

Transporting the P=595 ramp atoms and merely grouping them cannot
control width and price indefinitely.
[[theory/g1_tower/L3533_ramp_packet_merging_barrier/_index|L3533]] proves
for every partition into at most fixed k groups, r>=8,

```
log2(P)>=log2(3)*(D_r+(2-k)r-2k)-1,
D_r=r(r+3)/2, K_r=D_r+2r.
```

Its relative gain eventually becomes negative for every fixed
lambda>1,kappa>0. The obstruction includes noncontiguous groups and
arbitrary re-partitioning. It excludes no newly introduced identity.

The complete three-group tests at r=4,5,6 have minimum products
595,1003553,735784441. Only r=4 gains at lambda=3/2,kappa=1/2.
At lambda=6/5,kappa=1/5 two groupings gain for r=5, but none gains
for r=6. Keeping the first two atoms and merging the tail gives
products 1453585 and 9614959025, with
1453585^6<2^130 and 9614959025^6>2^168. The all-r theorem, rather
than these finite comparisons, defeats fixed-price retuning.

The broken step is therefore precisely the proposed use of repeated
merging to amortize later resets. Its repair must create fresh signed
supports or use another operation outside the theorem. The successful
whole-support identities above justify testing such renewal against
actual pd and toll constraints. Its needed H1-specific frequency and
accumulated cost remain open, as does the source of suitable queries
on a hypothetical H1 orbit.
