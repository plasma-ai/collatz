---
name: theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises
desc: |
  Among K distinct consecutive odd departures with at most 8K/5
  halvings, rises yield at least a constant times sqrt(K) distinct
  positive-rank twists of one elliptic curve. Even away from
  two and three the binary dimension of their parameters grows
  faster than log K. The count needs no height bound and leaves
  additional cycles possible.
tags: []
sources: []
id: L14214
statement: |
  Take positive odd integers y_0,...,y_K with
  2^g_i y_(i+1)=3y_i+1 and g_i=v_2(3y_i+1) for 0<=i<K.
  Require y_0,...,y_(K-1) distinct and sum_(i<K) g_i<=8K/5.
  Put f(u)=u(u+3)(u+5), E: v^2=f(u). For each i with
  g_i=1 and i+2<K let d_i be the positive squarefree part
  of f(9y_i). All logs are binary. Uniformly for sufficiently
  large integer K, with absolute implied constants,
  (1) there are >>sqrt(K) distinct d_i. Each twist
  d_i v^2=f(u) has positive rational rank. Choosing any one
  such i per distinct d_i gives independent points
  (9y_i,sqrt(f(9y_i))) on E over Q(sqrt(d_i): all such i).
  (2) The vectors (v_p(d_i) mod 2) over primes p>3 span
  dimension r >> (log K)^(3/2) sqrt(log log K) over F_2.
  At least r primes p>3 divide the product of the K departures.
  The hypotheses hold on every sufficiently large least lap
  with K odd sites and every sufficiently long prefix of each
  fixed nonrepeating positive odd orbit.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T23:08:55Z
updated: 2026-12-23T02:08:49Z
---

# theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/_proof|_proof]]: Read two quadratic products from overlapping triples.
An integral spacing estimate and a Wronskian bound give
bounded multiplicity. Count possible supports using
the shortcut parities before each of the three sites.

[[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/evidence/_index|evidence/]]: Exact checks of the two cubic labels and the two recovered
quadratic product classes at 6,128 pairs of nearby rises.

***

**In a segment of $K$ distinct odd departures with at most
$8K/5$ halvings, rises give $\gg\sqrt K$ distinct twists with
rational points of infinite order.**

## Statement

Use the positive shortcut map $T(2x)=x$, $T(2x+1)=3x+2$.
Take $K$ consecutive odd returns
$$
 2^{g_i}y_{i+1}=3y_i+1,\qquad
 g_i=v_2(3y_i+1),\qquad 0\le i<K .
$$
Require the positive odd departures $y_0,\ldots,y_{K-1}$ to be
distinct and $\sum_{i<K}g_i\le8K/5$. The terminal site $y_K$
may repeat a departure. Write $\log=\log_2$ and set
$$
 I=\{0\le i<K:g_i=1,\ i+2<K\},\qquad
 f(u)=u(u+3)(u+5),\qquad d_i=\operatorname{sf}(f(9y_i))
 \quad(i\in I).
$$
Here $I$ lists the rises with two further departures available,
and $\operatorname{sf}$ denotes the positive squarefree part.
Uniformly for all sufficiently large integers $K$, the following
bounds hold with absolute implied constants.

**(1) Twists and points.** There are $\gg\sqrt K$ distinct
parameters $d_i$. Each curve $d_i v^2=f(u)$ has a rational point
of infinite order. Choose any one $i$ for each distinct $d_i$.
Then the points
$$
 P_i=(9y_i,\sqrt{f(9y_i)})\quad\text{on}\quad E:\ v^2=f(u)
$$
are independent in $E(F)\otimes_{\mathbb Z}\mathbb Q$, where
$F=\mathbb Q(\sqrt{d_i}:i\in I)$.

**(2) Square classes.** After dropping the coordinates at two
and three, the dimension satisfies
$$
 r=\dim_{\mathbb F_2}
     \operatorname{span}\{(v_p(d_i)\bmod2)_{p>3}:i\in I\}
       \gg(\log K)^{3/2}\sqrt{\log\log K}.
$$
At least $r$ different primes greater than three divide
$\prod_{i<K}y_i$.

On a positive cycle let $K$ count the odd sites in one least
period. For sufficiently large $K$ the hypotheses hold over this
period starting at any odd site. They also hold on every
sufficiently long prefix of each fixed nonrepeating positive
odd orbit. The prefix threshold may depend on the start.

## What it says

Take consecutive rises in $I$ at distance one, or at distance
two with intervening gap at most eight. Their triples have one
or two sites in common. For each such pattern the two labels
determine the square classes of two quadratic products outside
a fixed finite set of primes. A spacing argument bounds the
number of starts with the same two product classes, independently
of the sizes of the sites. The dimension estimate uses a second
restriction. If a prime divides two sites close in shortcut time
then it divides a short affine correction determined by the
parity bits between them.

## What it does not give

Independent points can belong to distinct sign characters even
when the corresponding square classes have relations. There is
no growing lower bound here for the rank of any one rational
twist. The gap condition matters. For each $K$, the start
$1+2^{2K+1}$ gives $y_i=1+3^i2^{2K+1-2i}$ through $i=K$.
The departures are distinct and all $K$ gaps equal two, so
there are no rises. The estimates exclude neither an additional
cycle nor a nonrepeating orbit.

## What was on file and what is new

[[theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/_proof|L13698 (a2)]]
constructs the cubic from three affine iterates. Here at a rise
the three roots, in the coordinate $9y_i$, are $0,-3,-5$.
[[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_index|L14036]]
bounds the period of a nontrivial cycle by its odd prime support
and gives separate numerical floors under its stated inputs.
[[theory/g2_divergence/L13895_odd_return_square_classes/_index|L13895]]
and [[theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections/_index|L14110]]
bound ranks using shifted affine corrections. The estimates here
count twists at the actual sites and bound the span of the
three-site products on the same segment, without a height or
spread hypothesis.

**The search behind "new".** On 2026-12-22 the comparison covered
the ledger, theory and research pages and library cards, using
“positive-rank twists”, “nearby rises”, “three-site products”,
“odd prime support”, “3-square Collatz”, $f(9x)$, $f(9y)$ and
$(u+3)(u+5)$. It concerns the estimates above. There was no
literature search or priority assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. The count comes from
an argument using overlapping rises. The dimension bound adapts
a count using parity histories at individual sites to products
of three sites. Two separate readers checked both arguments,
including the upper spacing and the dimension after removing
two and three. Both were distinct from the authors of the
arguments and of this card. Their models are unspecified. An
independent mathematical reader (GPT), distinct from the original
writers and the card author, checked the statement, proof and
evidence on this card. The card author derived the point,
spacing and support arguments in the
[[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/_proof|proof]].
No formal proof or independent verification record is filed.

**Dependency roles.** The proof uses the elementary elliptic
curve group law, sign characters, polynomial arithmetic and
Cauchy's coefficient estimate. The other claims above supply
context only. Neither a result on ranks from analytic data nor
an estimate for consecutive quadratic fields is needed.

## How to verify

Check the two scales in each row, the nonzero difference of
the spacing identities (2), the degree bound (4) and integrality
in (6). In (7) count first occurrences once per prime. In (8)
use all three histories before counting the supports.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/evidence/main.py
~~~

The [[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/evidence/_index|finite replay]]
checks all eight patterns on a bounded range. The asymptotic
bounds rely on the proof.

## Roadmap

The two lower bounds hold under the gap budget. An incompatible
upper bound on the labels or their span on a closed lap would
exclude such laps for large $K$. No such upper bound follows here.
