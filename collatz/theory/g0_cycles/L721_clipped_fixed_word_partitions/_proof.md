---
name: theory/g0_cycles/L721_clipped_fixed_word_partitions/_proof
desc: |
  Author proof of L721, with explicit definitions and premise scope.
tags: []
sources: []
created: 2026-09-13T08:08:00Z
updated: 2026-09-13T13:21:26Z
---

# theory/g0_cycles/L721_clipped_fixed_word_partitions/_proof

***

## Fixed finite domain and certificate predicates

Use the odd-to-odd map y -> (3y+1)/2^v_2(3y+1), with positive odd starts.
Depth n counts these blocks. Fix

```text
K = 205632218873398596256,
A = 325919355854421968365,
T' = (3^K-2^K)/(2^A-3^K),
F = floor(T') = 11235001691093021257301,
L = 29011581747131165980072808501269610111161669093394525101938491647637658277256620110758902783844548796872479540790769335314617324410151608212791,
T220 = floor(T' 2^220)
     = 18930940399825943773785868528385173381412855408591382486875209016615974114677694156619185.
```

L is the certified lower numerator at scale 2^400. These numerical facts
and the finite PINCH and word-test soundness consume
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|L369 sections 3--5 and 7, at its author-recorded tier 0]].
Here F is an integer; the rational quantity called F in crossing arguments
is T' here. No Haar law is used.

For h in {50,54,55}, let U_h=F+2^h. For each z>=1 define

```text
theta_z=ceil(L(3^z(2^90+1)+2^z 2^90)/(2^400 3^z(2^90+1))),
X_h={x odd : F<x<=U_h and x>=theta_(v_2(x+1))}.
```

The fixed PINCH part consists of the complementary exact-z classes below
theta_z. A support C(a,m;l,u) contains **all** integers l<x<=u with
x=a mod 2^m, with canonical odd 0<a<2^m, F<=l<u<=U_h and nonzero
occupancy. Orbit supports must be subsets of X_h. Occupancy is exactly
floor((u-a)/2^m)-floor((l-a)/2^m); intersections are checked in the finer
congruence class on the intersected interval.

For a positive valuation word w=(a_1,...,a_n), put c_0=R_0=W_0=0 and

```text
c_j=c_(j-1)+a_j,
R_j=3R_(j-1)+2^c_(j-1),
W_j=3W_(j-1)+2^c_j-2^j,
Q=2^100,
Q_w=Q W_n+(2^(c_n-n)-1)(Q-1)2^(n+1).
```

DIP requires (2^c_n-3^n)x_min>R_n and 1<=n<=3000, n<K.
BUDGET requires Q_w T220>3^(n+1)Q(x_max2^220-T220) and
1<=n<=3000, n<=K-172. These are strict tests at the actual extreme
support members. Their pointwise forms use the same x for both extremes.
An exact word additionally requires m>=c_n+1 and canonical-residue word
agreement. The affine identity proves forcing on the entire support.
Finite containment, occupancy and pairwise disjointness, together with
the sum of occupancies, prove complete coverage. Advertised totals alone
do not prove it. All orbit-object counts below exclude the fixed PINCH part.

## Thresholds

For each candidate x, n_*(x) is its first legal pointwise depth and
b(x)=c_(n_*(x))(x)+1. The assumed finite certifiability makes them defined.
In what follows a tie is classified DIP.

## A matching incompatible set and clique partition

Join two different candidates precisely when

    x == y mod 2^max(b(x),b(y)).

Every legal uniform certificate is a clique in this graph. Indeed, if it
contains x, its depth is at least `n_*(x)`. Its cumulative valuation is
therefore at least `b(x)-1`, and forcing requires at least b(x) bits.
This applies to each pair of different support members. The singleton case
places no pairwise demand.

Repeatedly choose a remaining representative x of maximal b(x)=m. Remove
all remaining candidates congruent to x modulo `2^m`. They are exactly
its closed neighborhood, because every remaining threshold is at most m.
They form a clique: the difference of any pair is divisible by `2^m`,
which dominates both thresholds. Repeat until there are no candidates.

The chosen representatives form an independent set I. Each later one was
outside the earlier representative's removed neighborhood. If k groups were
removed, they form a clique partition of size k and `|I|=k`. Thus any
clique cover, and hence any complete certificate family, needs at least k
objects. This proves the exact minimum clique-cover size of the necessary
graph without treating a connected component as a clique.

For example, the abstract data `x=(1,5,13,29)`, `b=(1,2,3,4)` give a
four-vertex path. It has one component but needs two cliques. This example
tests the finite graph lemma; these are not production candidates.

There is also a letter lower bound. Distinct representatives require distinct
certificate objects, and the object containing x has at least `n_*(x)`
letters. Every complete family therefore stores at least

    sum_(x in I) n_*(x)

letters. This conclusion counts explicit letters in the prescribed object
format. It does not forbid a different language from sharing word storage.

## BUDGET persists along an exact word

Write `theta=1-2^-100` and

    A_n = W_n + 2 theta(2^c_n-2^n).

The BUDGET lower bound is `A_n/3^(n+1)`. Append a valuation letter
`a>=1` and use `W_(n+1)=3W_n+2^(c_n+a)-2^(n+1)`. Direct subtraction
gives

```text
A_(n+1)-3A_n
  = ((1+2 theta)2^a-6 theta)2^c_n - 2(1-theta)2^n
  >= 2(1-theta)(2^c_n-2^n)
  >= 0.
```

The first inequality is weakest at a=1; the second uses `c_n>=n`.
Consequently the lower bound is nondecreasing. Once BUDGET fires for a
fixed start, it continues to fire at later legal depths. The proper-tail
guard remains necessary; in this cell all depths through 3000 satisfy it.
DIP itself is not being asserted to persist.

## Shallow DIP is uniform above the floor

A support with two members has `m<=h-1<=54`, hence `c_n<=53`.
If its word passes DIP anywhere above F, then `B=2^c_n-3^n>0` and
`3^n<2^53`, giving `n<=33`. Positive valuation letters give

    R_n = sum_(j=0)^(n-1) 3^(n-1-j)2^c_j
        <= 2^(c_n-n)(3^n-2^n)
        < 2^53 (3/2)^n
        <= 2^20 3^33
         = 5829097492636524085248
         < F.

Here `c_j<=c_n-(n-j)` proves the first bound. Since B is a positive
integer, `Bx>=x>F>R_n` for every x above F. Thus this word passes DIP
on its whole in-slice residue class, with either endpoint or any clipping.
This proves the needed uniformity through h55. At h=56 the same
coarse estimate would allow `2^20 3^34>F`; it would no longer prove
uniformity. No extension beyond the admitted heights is asserted.

## Turn the greedy groups into legal supports

A representative with `b(x)>=h` has no graph neighbor: two distinct
members of the slice differ by less than `2^h`. Use its pointwise
certificate on the singleton interval `(x-1,x]`, with modulus b(x).

For any other representative, set `m=b(x)<h`, take its first certificate
word w, and let u be the largest member of its removed group. If the
representative fires DIP, shallow DIP uniformity already certifies the whole
in-slice class at w.

Otherwise it fires BUDGET. Every member y of its group has the same word w,
since it agrees modulo `2^m`. Its first firing cannot occur after w:
otherwise its cumulative valuation would exceed `m-1`, contradicting
`b(y)<=m`. If y first fired DIP, shallow DIP uniformity would make the
representative fire DIP at that same earlier depth. This either contradicts
its first-firing depth or, in a tie, its BUDGET classification. Therefore
every member first fires BUDGET. Persistence proves that all of them pass
at w, in particular the largest member u. The extremal check certifies
every member of the class at or below u.

This support belongs to one exact-z PINCH class. To see this, write
`z=v_2(x+1)`. The first `z-1` letters are ones. A word consisting only
of ones has `c_n=n`, `W_n=0` and zero BUDGET lower bound, while its
terminal value `(3/2)^n(x+1)-1` exceeds x. Neither certificate can fire
there. The first certificate word includes a non-one letter, hence
`m=c_n+1>=z+2`. The congruence fixes z. If `theta_z` is the safe keep
cutoff, the provisional support is

    C(x mod 2^m, m; max(F,theta_z-1), u).

It is nonempty, wholly inside X, forced, and passes its certificate. It may include
members assigned by an earlier greedy group. Correct that overlap as follows.
Every earlier nonsingleton support has a modulus exponent at least m. If
its residue class meets the new one, it is a subclass, and both have the
same original PINCH lower clip. The new support takes an initial interval
from the old one. Remove that intersection simply by raising the old lower
clip to the new upper endpoint u when necessary. This leaves one clipped
support, with the same word and valid extremal certificate.

No old representative can be removed. If it belonged to the new support,
that valid uniform certificate would contain two members of I, contrary to
their proved incompatibility. Thus every old support stays nonempty. An
earlier singleton cannot overlap the new support for the same reason.

Inductively, the trimmed old supports and the new support are disjoint and
their union is the old union together with the new support. Every removed
greedy group remains covered. At termination they cover X exactly, and
the fixed PINCH classes cover its complement. There is one certificate
per representative, with exactly its `n_*(x)` letters. The object and
letter lower bounds are both attained.

## Retained finite instances

The [[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions/_index|complete retained families and incompatible bases]]
give the stated h50, h54 and h55 cardinalities and first-depth weight sums.
The default evidence recomputes every basis threshold, checks pairwise
incompatibility, complete upper coverage and equality of both costs, and
replays the separate word consumer. A basis alone proves lower bounds;
only the matching checked upper family proves the claimed optima.


## The retained h55 depth and singleton bounds

The h55 incompatible basis has 122317 representatives with first-depth
weight 6045462. The original complete producer family and the frozen
clipped alternative each have those same two costs. Their upper checks
prove exact coverage and their complete input consumers validate the actual
3841302-record h55 input pair. Thus the lower bounds are attained by both families;
the shared basis is stored once.

For a basis point x, every possible graph neighbor belongs to its minimal
forced class modulo 2^b(x), clipped to the same exact-z PINCH complement.
The isolation check exhausts this finite class or finds an actual compatible
neighbor y by recomputing b(y). It finds 86911 isolated vertices. Each
requires a singleton in every complete fixed-word family. This is also the
whole graph's isolated-vertex count: the matched upper proves that the
basis is a maximum independent set, and omitting any isolated vertex would
allow that set to be enlarged. The simpler width test b(x)>=55 supplies
only 81615 forced singletons; exact finite occupancy gives 84294 minimal
classes of size one, and the compatibility test gives the stronger 86911.
None of these bounds proves optimality of either constructed singleton count.

The retained basis contains

    x = 11235028115271563870207.

A literal walk recomputes the first legal firing at odd-block depth 177,
with cumulative valuation 260 and hence b(x)=261. The normalized-budget
increment route and the separate literal W recurrence agree; the latter
records BUDGET as the first certificate. Every legal fixed-word object
covering x therefore has depth at least 177 and modulus exponent at least 261.
Both complete retained upper families have maximum depth 177 and maximum
modulus exponent 261, attaining these two lower bounds. This conclusion
concerns the fixed exact-word grammar and does not transfer to terminal tails.

The alternative has 102337 singleton objects, while the original producer
family has 103896. Binding the alternative changes only its format and
input_binding; reversing those two changes reproduces the exact frozen
unbound bytes. The support arrays, words, clipping endpoints, occupancies,
constants and conclusions are unchanged. Both products remain author-recorded:
the checker construction did not meet strict construction isolation, and
these are author/shared-premise checks, not independent whole-statement review.
