---
name: theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors
desc: |
  Exact-depth predecessor counts recover the odd rule under the
  lift identity, even with sublogarithmically many errors.
  A displacement bound and bounded parity loss give a sharp finite
  test. Arbitrarily slow extra loss permits a modified escape.
tags: []
sources: []
id: L13873
statement: |
  On positive integers let T halve evens and send odd x to (3x+1)/2.
  Let F halve evens, map odds bijectively onto 2 mod 3 and obey
  F(4x+1)=4F(x) on odds. Write F=TP on odds. Let E_d(X) count targets
  y<=X with different numbers of starts reaching y at exactly step d.
  For h>=0, liminf E_d(X)/log X=0 at each d<=h+1 iff all these counts
  agree iff Px=x mod 3^h on odds. If |F(x)-T(x)|<=eta x, 0<eta<=1/2,
  and the first max(0,m-C) parities from each x agree, m=floor(log_2 x),
  C integral, put H=max(0,ceil(log_3(2^(C+1)/(1+3/(2eta))))).
  Through H+1 these liminf tests force identity, and O_d(log X) errors
  force finitely many changed maximal lift families. H=0 forces identity
  without counts. For H>0 exact counts through H allow infinitely many
  changes. For every nondecreasing g tending to infinity, losing g(m)
  more bits (round down the retained length) permits O_d(log X) errors
  at every fixed d, agreement through any prescribed finite depth and
  initial interval, and an F-escape from a start reaching one under T.
  Here C may be chosen and times to the next odd site are preserved.
  [map: shortcut and modified shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T02:22:21Z
updated: 2026-12-15T02:22:21Z
---

# theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors/_proof|_proof]]: An all-odd inverse word detects the first distinct trit.
Lift indices count its witnesses. A sequence of transpositions
proves sharpness when the parity loss is unbounded.

***

**Counting starts at each fixed time determines the odd rule.**
At the first depth that detects a change, even one changed family
gives logarithmically many wrong counts. With a bounded loss of parity
information only a specified finite number of depths is needed.

## Statement

On the positive integers let $T(2x)=x$ and $T(x)=(3x+1)/2$ for odd $x$.
Write $A(x)=4x+1$. Suppose $F(2x)=x$, the odd branch of $F$ is a
bijection onto the positive integers congruent to $2$ modulo $3$, and
$$
F(Ax)=4F(x)\qquad(x\text{ odd}).
$$
Write $F(x)=T(Px)$ on odds. The odd permutation $P$ commutes with $A$
by odd injectivity of $T$ and the same lift identity for $T$.
Thus $P$ permutes the odd roots, those outside the image of $A$ on odds.
Reversing $A$ until reaching a root partitions the odds into families
$\{A^jx:j\ge0\}$ indexed by roots $x$.

For $d\ge0$ put
$$
D_d^F(y)=\#\{n\ge1:F^d(n)=y\},\qquad D_d(y)=D_d^T(y),\qquad
E_d(X)=\#\{1\le y\le X:D_d^F(y)\ne D_d(y)\}.
$$
Depth counts exactly $d$ steps, including every halving. Earlier visits
to $y$ are allowed. A root is changed if $Px\ne x$.

**Theorem.** For each integer $h\ge0$, the counts agree everywhere
through depth $h+1$ if and only if $Px\equiv x\pmod{3^h}$ for every
odd $x$. The same equivalence holds if agreement is replaced by
$\liminf_{X\to\infty}E_d(X)/\log_4 X=0$ separately at each depth
through $h+1$. In particular, this condition at every fixed depth forces
$F=T$.

Suppose further that $|F(x)-T(x)|\le\eta x$ with $0<\eta\le1/2$.
Fix an integer $C$ and require agreement of the first
$\max(0,m-C)$ parities of both trajectories from every $x$, where
$m=\lfloor\log_2 x\rfloor$ and the first bit is the parity of $x$.
Set
$$
q=\frac{3}{2\eta},\qquad
H=\max\left(0,\left\lceil\log_3\frac{2^{C+1}}{q+1}\right\rceil\right).
$$
Then the zero liminf condition through depth $H+1$ forces $F=T$.
The weaker bounds $E_d(X)=O_d(\log X)$ through that depth force only
finitely many changed roots. Every escaping $F$-orbit then follows $T$
after its last change, with the time depending on the orbit.

When $H=0$ the two extra hypotheses alone force $F=T$. When $H>0$
even exact agreement through depth $H$ allows infinitely many changed
roots. For $\eta=1/4$ the denominator $q+1$ is $7$, so $H=0$ for
$C\le1$ and $H=1$ for $C=2,3$. Rounding a real prefix length down
amounts to replacing $C$ by $\lceil C\rceil$.

### When the loss can grow

Write $m(x)=\lfloor\log_2 x\rfloor$.

Fix a nondecreasing real function $g$ on the nonnegative integers with
$g(m)\to\infty$. Fix integers $h,B\ge0$ and a real $\eta>0$. There is a
map $F$ on the positive integers and a nonnegative integer $C$ with the
following properties.

- $F$ agrees with $T$ on evens and through $B$. On odds $F=T\circ P$
  for a permutation $P$ commuting with $A$. Thus $F$ maps the odds
  bijectively onto the positive integers congruent to $2$ modulo $3$,
  and $F(Ax)=4F(x)$ for odd $x$.
- $|F(x)-T(x)|\le\min(\eta,1/4)x$ everywhere. At every odd input the two
  maps take the same number of steps to reach the next odd value.
- For every start $x$, with $m=m(x)$, the first
  $\max(0,\lfloor m-g(m)-C\rfloor)$ parities agree.
- $D_d^F=D_d$ everywhere through depth $h+1$. For every fixed $d$,
  $E_d(X)=O_d(1+\log X)$.
- Only $O((1+\log X)^2)$ inputs through $X$ change. Some odd $z>B$
  reaches $1$ under $T$ but tends to infinity under $F$, using infinitely
  many distinct changed roots.

The map depends on $g,h,B,\eta$. For nonnegative $g$ the constant $C$
can be chosen using just $h,B,\eta$. The constants in the counts are for
the chosen map. In particular the error bound is separate at each depth.
No fixed loss of parities works for this map.

## What it says

For each target only the number of starts is observed. The test does
not require knowing which starts occur. A change in the first differing
ternary digit shows up on two disjoint classes of lift indices. Counting
the resulting errors gives the threshold, even if the lower limits at
different depths are taken on different sequences of cutoffs.

## What it does not give

An escaping path in the construction belongs to the modified map.
No assertion about escape or nontrivial cycles for $T$ follows.
The lift identity, range and even rule are hypotheses. The example
makes no positive-density assertion.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_index|L13850]]
studies a square root of the lift and the precision of meetings.
[[theory/models_computation/moving_scale_hubs/L5284_predecessor_size_flux/_index|L5284]]
orders predecessors by size.
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]]
requires a barrier on the path to a target. Here the depth is fixed,
the cutoff bounds the targets and earlier visits are allowed.
The search covered the ledger and nearby theory and research pages
on lifts, inverse counts and strict arrivals.

Exchanging two entire lift families already preserves the odd range
and can preserve any fixed number of ternary digits. The result here
identifies the first depth that detects such an exchange, gives the
sharp finite cutoff and constructs a path that uses infinitely many
exchanges while retaining the logarithmic bound at every fixed depth.

## Standing

Proved, tier 0, recorded by Plasma AI. The argument is elementary.
The author derived the first-discrepancy identity, cutoff and construction
from the working arguments. Two independent Astra readers checked both
draft proofs, including the finite examples. The convention at input one
is $Q(0)=0$. These readings give no higher verification tier.

**Dependency roles.** No other claim or external estimate is used.
The comparisons above specify different observables.

## How to verify

Follow the all-odd inverse word for one more ternary digit. Check the
two progressions and the three possible witnesses for each changed root.
Compare both images of the displacement of size $D$ with the octave
boundary, including equality in the formula for $H$. In the construction
check the nine departures, the parity agreement at every start and the
two possible targets at the first change of a path.

## Roadmap

- [x] Locate the first erroneous depth and prove the sharp cutoff.
- [x] Construct an escaping modification with arbitrarily slow extra loss.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine which weaker relations in place of the lift identity still force recovery.
