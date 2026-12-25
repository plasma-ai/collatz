---
name: theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines
desc: |
  A walk with geometric increments gives the exact order of
  the largest reciprocal first-visit sum at five over translations
  of any set of count pairs. With bounded walk occupation, separate
  deadlines admit a power bound even when one start can contribute
  at several targets.
tags: []
sources: []
id: L14519
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. From each
  positive odd x record the odd and even departure counts (q,e)
  before its first visit to a positive odd y, allowing time zero.
  Omit misses. Write w for the minimum through this visit inclusive.
  For A a subset of the nonnegative integer quadrant let M(A) be the
  supremum over starting pairs in that quadrant of expected visits
  to A by the walk adding independent (1,g-1) with Pr(g=k)=2^(-k)
  for k>=1, including time zero. For a nonnegative integer pair u
  let F_y(A,u) sum 1/x over the records with u+(q,e) in A.
  Then sup_u F_5(A,u) is comparable to M(A) with absolute constants,
  allowing infinity. For M(A) finite tending to infinity the ratio
  tends to ln(4/3)/2 times the natural density of all positive
  integers visiting 5.
  Give each y of a set Y its own deadline h_y in odd departures,
  a nonnegative integer or infinity. Write P_(y,w) for the supremum
  over A with M(A)<=1 of the sum of 1/x with this minimum,
  q<=h_y and (q,e) in A. Suppose each odd start visits at most R
  targets by their deadlines, and for every j>=0,v>=1 at most
  B(j) targets satisfy T^j y=v, where log B(j)=o(j).
  Then for s=0.906311, s<p<=1 and D>=1 the sum over y in Y,w>=D
  of P_(y,w)^p is O_(B,p)(R D^(s-p)). Even for s<=p<=1 the
  sum over all y,w of w^(p-s) P_(y,w)^p is O_(B,p)(R).
  Both bounds use the finite-place rational Subspace Theorem
  and the three vector checks of L14098.
  For a singleton let m be the least odd start visiting y by h_y.
  The supremum over q<=h_y of the sum of 3^q/(2^(q+e) y)
  at count q lies between 20/(29m) and O(m^(s-1)).
  For any fixed H_2(1/log_2 3)<s<1 this singleton estimate
  needs neither extra input, with constant depending on s
  and H_2 binary entropy in bits. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13889, L14003, L14006, L14098, L14158, L14169, L14423]
created: 2026-12-24T02:10:00Z
updated: 2026-12-24T03:02:15Z
---

# theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines/_proof|_proof]]: Resolve the strict arrivals into translates of one random
walk. Its expected occupation changes little under fixed
translations when the supremum is large. Count each minimum
once per target still reachable by its deadline.

***

**A single target detects which sets of odd and even counts
give bounded first-visit mass under all translations.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. For each
positive odd start $x$ and positive odd target $y$ record the
first $t\ge0$ with $T^t x=y$. Omit misses. Put
$$
 q=\#\{0\le i<t:T^i x\text{ is odd}\},\qquad
 e=t-q,\qquad w=\min_{0\le i\le t}T^i x .
$$
Here $q$ counts odd returns. Include odd multiples of three.

Write $Q=\mathbb Z_{\ge0}^2$. From $u\in Q$ run the walk
$W_0=u$ with independent increments $(1,g-1)$, where
$\Pr(g=k)=2^{-k}$ for $k=1,2,\ldots$. For any $A\subseteq Q$ put
$$
 U_A(u)=\mathbb E_u\sum_{j\ge0}\mathbf1_A(W_j),\qquad
 M(A)=\sup_{u\in Q} U_A(u),\qquad
 F_y(A,u)=\sum_{x:\ u+(q,e)\in A}\frac1x .
$$
The last sum uses the records at $y$.

**Translations.** With absolute constants, even for infinite sums,
$$
                     \sup_{u\in Q}F_5(A,u)\asymp M(A).             \tag{1}
$$
As finite $M(A)$ tends to infinity,
$$
 \frac{\sup_{u\in Q}F_5(A,u)}{M(A)}
             \longrightarrow \tfrac12\ln(4/3)\,d(5),              \tag{2}
$$
where $d(5)>0$ is the natural density among all positive integers
of those visiting five.

**Separate deadlines.** Take a set $Y$ of positive odd targets.
Give each $y$ its own deadline $h_y\in\mathbb Z_{\ge0}\cup\{\infty\}$.
The first visit to each target counts separately, even after a
visit to another one. Suppose every odd start reaches at most
$R$ targets by their respective deadlines. Assume also
$$
 \#\{y\in Y:T^j y=v\}\le B(j)
 \qquad(j\ge0,\ v\ge1),\qquad B(j)\ge1,\quad \log B(j)=o(j).
$$
For each $y,w$ take the supremum separately,
$$
 P_{y,w}=\sup_{M(A)\le1}
      \sum_{\substack{x:\ \min_{0\le i\le t}T^i x=w\\
                        q\le h_y,\ (q,e)\in A}}\frac1x .
$$
Set $s=0.906311$. For $s\le p\le1$ and $D\ge1$,
$$
 D^{p-s}\sum_{y\in Y}\sum_{w\ge D}P_{y,w}^p
    \le \sum_{y\in Y}\sum_{w\ge1}w^{p-s}P_{y,w}^p
    \ll_{B,p} R.                                                  \tag{3}
$$
This exponent uses the finite-place rational Subspace Theorem
and the three vector checks of L14098.

**One deadline.** Let $m=m(y,h_y)$ be the least odd start reaching
$y$ by its deadline. It exists since $y$ itself qualifies. Then
$$
 \frac{20}{29m}\le
       \sup_{0\le j\le h_y}\sum_{x:\ q=j}
                     \frac{3^j}{2^{j+e}y}
       \ll m^{s-1}.                                               \tag{4}
$$
Each sum uses first visits to $y$. Without the two extra inputs
for (3), (4) holds with any fixed $H_2(1/\log_2 3)<s<1$ and
a constant depending on $s$, where
$H_2(b)=-b\log_2 b-(1-b)\log_2(1-b)$.

## What it says

Every set on which no pair is strictly larger than another
in both coordinates has $M(A)\le2$. After a first hit, another
hit requires every intervening increment to have second
coordinate zero. Sum the probabilities $2^{-j}$ over $j\ge0$.
A single odd count has $M(A)=1$ when the whole column is used.
The [proof](_proof.md) gives (3) also for $M(A)\le L$ with
an extra factor $L^p$ for $L\ge1$.

By (4), over any nonempty family of targets with deadlines,
the middle quantities have positive infimum exactly when
finitely many odd starts together reach all the targets by
their deadlines. This uses (4) individually, with no restriction
on the family. On (3)'s hypotheses the same reasoning bounds the
sum of their $p$th powers over $m(y,h_y)\ge D$ by the right
side of (3) times $D^{s-p}$.

## What it does not give

The lower comparison in (1) needs the supremum over translations.
For example, an odd start with zero odd departures can only
give $(0,0)$ at an odd target. The singleton $\{(0,1)\}$ has
$M=1$ but gives zero mass without translation. The deadline
bounds allow one fixed escaping start and additional cycles.

## What was on file and what is new

The joint law of duration and mark in
`paper/parts/p04_backward_tree/odd_first_visits.tex`
already expresses the reciprocal weights as a signed sum
of translates of the walk kernel. Here we compare expected
occupation after each shift across all depths.

[[theory/models_computation/tao_power_rate/L14430_first_entries_at_separate_odd_depths/_index|L14430]]
chooses separate odd depths for a common first entry into a set.
L14423 bounds variation for a common first entry, with positive
cost per even departure. Its proof already supplies the estimates
behind (4). L14003 §2 counts the possible cuts at tilt $1/128$
for nonperiodic odd targets. Here (3) allows overlapping first
visits and arbitrary sets of count pairs with bounded expected
occupation. Equations
(1) and (2) give a converse and the leading constant.

## Standing

Proved at tier 0. The deadline comparison comes from working
notes on first arrivals. A separate GPT-family reader checked
the comparison against the earlier proofs. Independence
from the writers of the notes is unverified.
The card author derived the walk
comparison, the sum with separate deadlines and the singleton
argument in the [proof](_proof.md). The inputs below are taken
at tier 0 without repeating their proofs or computations.

**Dependency roles.**
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_index|L14003, proof §1]]
gives the summable errors for the odd and even counts.
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_index|L14423, proof §§1 and 2]]
uses [[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006, proof §1]]
to cover periodic targets as well, and counts possible cuts
using [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
with zero corrections. The numerical exponent uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through L14098 and its three integer vector checks. The resulting
constants in (3) and the upper bound of (4) at $s=0.906311$
are ineffective. The library
records the theorem's statement as checked.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives positive density at five and
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
identifies the limiting mass at one odd count.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction product in (4).

## How to verify

Check the walk increment after subtracting one odd departure
from each gap. In (2) compare walks at the same first coordinate.
Check that a cut sees only the visits through the chosen target,
and count the possible later targets from that cut using $R$.
In (4) include the empty path and exclude the endpoint from
the correction product.

## Roadmap

The bounds leave open the best power of $m$ in (4).
