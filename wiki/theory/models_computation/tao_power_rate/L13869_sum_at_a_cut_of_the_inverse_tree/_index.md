---
name: theory/models_computation/tao_power_rate/L13869_sum_at_a_cut_of_the_inverse_tree
desc: |
  Grow the inverse tree from one until the sum of
  costs on each branch reaches a threshold. The sum
  of reciprocal labels at the cut tends to half
  the natural logarithm of 4/3 times the density
  reaching one. Each class modulo a fixed odd
  number gets an equal share. The sharp lower
  bound remains open.
tags: []
sources: []
id: L13869
statement: |
  On positive integers let T halve even x and send
  odd x to (3x+1)/2. Let tau(x) be the first i>=0
  with T^i x=1, infinite if absent. The set
  V={x: tau(x)<infinity} has natural density rho>0.
  Fix a real a>0 and a positive real function w on
  positive integers of period 2^d, d>=0 an integer.
  Put c(x)=w(x)x^a and M(x)=sum_(0<=i<tau(x)) c(T^i x)
  on V, with M(1)=0 and M infinite off V.
  For real n>0 put B_n={x>1: M(Tx)<n<=M(x)} and
  A_n={x in B_n: 3 does not divide x}. These are
  finite. As real n tends to infinity the sum of
  1/x on A_n tends to rho ln(4/3)/3. For each
  fixed positive odd integer q and residue b mod q
  the sum on B_n restricted to x=b mod q tends to
  rho ln(4/3)/(2q). For any such fixed choice,
  every positive integer reaches one iff the limsup
  of the respective sum is at least the stated
  constant with rho replaced by one.
  For independent fair bits e_i, i>=0, put
  J_i=sum_(0<=j<i) e_j and let w_i be w evaluated
  on the unique residue of y mod 2^d with
  T^j y mod 2=e_(i+j) for 0<=j<d.
  Put Z=sum_(i>=0) w_i (3^J_i/2^i)^a. This series
  is finite almost surely. As X tends to infinity
  the measure giving mass 1/X per x in V through X
  at (x/X,x mod q,M(x)/x^a,w(x)) converges weakly
  to rho times the law of (U,R,Z,w_0), where U
  is uniform on (0,1) and R uniform mod q, independent
  of each other and of the bits. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13778, L13782, L13790, L13807]
created: 2026-12-14T13:53:53Z
updated: 2026-12-14T13:53:53Z
---

# theory/models_computation/tao_power_rate/L13869_sum_at_a_cut_of_the_inverse_tree

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13869_sum_at_a_cut_of_the_inverse_tree/_proof|_proof]]: Control the normalized cost until a stopped walk
reaches bounded height. Count disjoint sets of
predecessors to bound the contribution of small
labels. Integrating over the starting height gives
a difference of logarithms that cancels by a shift
of the bits.

***

**The sum of reciprocals at the cut has the same
limit for every positive power of the labels, even
with a positive weight depending on fixed low bits.**

## Statement

On the positive integers use the shortcut
$$
 T(2x)=x,\qquad T(2x+1)=3x+2 .
$$
Let $\tau(x)$ be the first $i\ge0$ with $T^i x=1$,
or infinity if there is none. The set
$V=\{x:\tau(x)<\infty\}$ has natural density
$\rho>0$ among all positive integers.

Fix $a>0$ and a function $w$ on the positive integers
with positive real values and period $2^d$ for an
integer $d\ge0$. Set
$$
 c(x)=w(x)x^a,\qquad M(x)=\sum_{0\le i<\tau(x)}c(T^i x).
$$
Thus $M(1)=0$ and $M(x)=\infty$ off $V$. For real
$n>0$ the following two cuts are finite.
$$
 B_n=\{x>1:M(Tx)<n\le M(x)\},\qquad
 A_n=\{x\in B_n:3\nmid x\}.
$$
Through all real $n\to\infty$,
$$
              \sum_{x\in A_n}\frac1x
                  \longrightarrow \frac{\rho}3\ln(4/3).       \tag{1}
$$

**The total cost before arrival.** Fix a positive
odd integer $q$. Take independent fair bits
$(e_i)_{i\ge0}$. The first $d$ parities of an integer
$y$ are $T^j y\bmod2$ for $0\le j<d$. Let $w_i$
be the value of $w$ on the unique class modulo $2^d$
with parities $e_i,\ldots,e_{i+d-1}$. For $d=0$
use the constant value. Put
$$
 J_i=\sum_{0\le j<i}e_j,\qquad
 W_i=3^{J_i}2^{-i},\qquad Z=\sum_{i\ge0} w_i W_i^a .
$$
Then $Z$ is finite almost surely. Take $U$ uniform
on $(0,1)$ and $R$ uniform modulo $q$, independent
of each other and of the bits. With $\delta$ denoting
unit point mass, the following convergence is weak.
$$
 \frac1X\sum_{\substack{x\le X\\x\in V}}
    \delta_{(x/X,\,x\bmod q,\,M(x)/x^a,\,w(x))}
       \ \longrightarrow\ \rho\,\operatorname{Law}(U,R,Z,w_0)
                     \qquad (X\to\infty).                     \tag{2}
$$

**All branches.** For every $b\bmod q$,
$$
 \lim_{n\to\infty}
 \sum_{\substack{x\in B_n\\x\equiv b\bmod q}}\frac1x
                     =\frac{\rho}{2q}\ln(4/3).                \tag{3}
$$
There is no restriction on parity or divisibility
by three beyond the specified class.
For any fixed $a,w$, every positive integer reaches
one if and only if the upper limit in (1) is at
least $\ln(4/3)/3$. Equivalently, for any one fixed
$q,b$ as above, the upper limit in (3) is at least
$\ln(4/3)/(2q)$.

## What it says

Take $c(x)=x$ and $q=1$. Grow the inverse tree
from one without returning to one. Start the sum
at zero at the root. Stop each branch as soon as
its sum of labels reaches or exceeds $n$. For
integer $n$ this uses only integer comparisons.
The sum of the reciprocals of the final labels
is rational. It suffices to prove that its upper
limit is at least $\ln(4/3)/2$.

## What it does not give

The proof leaves this lower bound open. It gives
no rate for the cut sums and no explicit bound
on the remaining cost from a small visitor.

## Comparison

[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
obtains the same constant as (3) at $q=1$ by
prescribing $2m$ steps and $m$ odd departures to
the first visit and scaling the sum by $\sqrt{\pi m}$.
Its density among odd starts equals $\rho$ by
(5) in §2 of the present proof with $h=2$.
Here each branch stops at its own time and the
reciprocal sum needs no scaling.

## Standing

Proved, tier 0, recorded by Plasma AI. A working
text on the inverse tree gave (1)–(3). A separate
reader (Astra), distinct from its writer and the
author of this card, checked the three formulas
and bounded the multiplicity in the comparison
of branches by two. The proof here derives the
formulas and both equivalences, using adjacent
starts for the fixed classes. The inputs below
are taken from their proofs. A separate reader
(Sol) checked the draft, including the endpoints,
the tail estimate and the fixed classes.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
bounds the fraction of adjacent starts that fail
to meet on a full binary period.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
gives the density of $V$.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
supplies a uniform count of visits to an odd
target prime to three, both for small cut labels
and for a possible exception to convergence.
The proof of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
couples the odd counts to a stopped walk.
The proof of
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
bounds the sum of reciprocals on a path of
distinct states. Together these estimates control
the tail of the cost in (2).

## How to verify

Check the count error at the stopping time of the
walk and the normalization of (2) on visitors.
Check that small labels have disjoint sets of
predecessors and that the replacement branch for
a multiple of three has bounded multiplicity.
In the integral for (3) keep $w_0$ and $Z$ on
the same bit sequence.

## Roadmap

- [x] Find the limiting law of the total cost on visitors.
- [x] Evaluate the reciprocal sum in every fixed odd modulus.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the sharp lower bound for the sum at $q=1$.
