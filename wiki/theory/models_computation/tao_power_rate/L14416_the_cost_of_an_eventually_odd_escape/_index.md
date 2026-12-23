---
name: theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape
desc: |
  For permutations of outputs at odd inputs with a displacement bound and
  logarithmic forward and inverse agreement, the least leading
  coefficient of the number of changes on the log log scale
  is explicit for an eventually odd escape. Disjoint swaps
  attain it and divert a positive density of convergent starts.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
id: L14416
statement: |
  On positive integers let T halve evens and send odd x to
  (3x+1)/2. Fix alpha,beta>0 with alpha+beta<delta<1.
  Let G halve evens and map odds bijectively onto the positive
  integers congruent to 2 mod 3, with |G(x)-T(x)|=O(x^delta).
  For some fixed integer C>=0 require at every y agreement of
  the first max(0,floor(alpha log_2 y)-C) departure parities
  from y and of the sets of admissible inverse words from y
  through length max(0,floor(beta log_3 y)-C). A letter selects
  the even or odd preimage. Put h=log_2(3/2),
  Lambda=(1+h(delta-beta))/(1+h alpha) and
  M(X)=#{x<=X:G(x) differs from T(x)}.
  Under the finite-place rational Subspace Theorem, if some
  G orbit tends to infinity and is eventually all odd then
  liminf_(X->infinity) M(X)/ln ln X >= 2/ln Lambda.
  For every positive integer modulus Q, cutoff V and fixed
  nonnegative integer lengths F,D, disjoint swaps of odd
  outputs above V give such a G with M(X)=(2/ln Lambda)
  ln ln X+O(1), G=T mod Q everywhere and an all-odd orbit
  growing by a factor at least 3/2 per step. Agreement holds
  also for at least F forward bits and D inverse steps at
  every root, with corresponding inverse labels congruent
  mod 3 throughout the required inverse depths. The odd
  starts reaching 1 under T and tending to infinity under G
  have positive natural density among all positive integers.
  [map: shortcut T and permutations of its outputs at odd inputs]
status: proved
tier: 0
depends_on: [L13814, L13817]
created: 2026-12-23T03:04:51Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape/_proof|_proof]]: A product at two, three and infinity bounds the spacing
of changes on an odd tail. Disjoint swaps attain the
bound. Strict arrivals at a convergent site give the
density after removing earlier visits to its partners.

***

**The two local tests force a sharp minimum frequency of
changes if an escaping path eventually uses only odd inputs.**

## Statement

On positive integers put $T(2n)=n$, $T(2n+1)=3n+2$.
Fix $\alpha,\beta>0$ and $\alpha+\beta<\delta<1$.
Let $G$ halve even inputs. Its restriction to positive odds
is any bijection onto the positive integers congruent to two
modulo three. Equivalently $G=T\circ P$ on odds for a
permutation $P$ of the odds. Assume $|G(x)-T(x)|\ll x^\delta$.
At every $y\ge1$ impose both conditions below with one
constant $C\ge0$ integral.

* The departure parities from $y$, starting at date zero,
  coincide for the first $f(y)=\max(0,\lfloor\alpha\log_2 y\rfloor-C)$
  bits.
* Starting at $y$ and reading a word of even and odd
  preimage choices, the successive preimages exist under $G$
  if and only if they exist under $T$, for every word of
  length at most $d(y)=\max(0,\lfloor\beta\log_3 y\rfloor-C)$.
  Each requested preimage is unique when it exists.

Write
$$
 h=\log_2(3/2),\qquad
 \Lambda=\frac{1+h(\delta-\beta)}{1+h\alpha}>1,\qquad
 M(X)=\#\{1\le x\le X:G(x)\ne T(x)\}.
$$
Assume the finite-place rational Subspace Theorem. If one
$G$ orbit tends to infinity and all its sufficiently late
sites are odd, then
$$
             \liminf_{X\to\infty}\frac{M(X)}{\ln\ln X}
                         \ge\frac{2}{\ln\Lambda}.
$$

**Attainment.** Fix positive integers $Q,V$ and nonnegative
integers $F,D$. There is a map in this class made solely by
exchanging the outputs at disjoint pairs of odd inputs above
$V$, with $G(x)\equiv T(x)\bmod Q$ everywhere and
$$
                  M(X)=\frac{2}{\ln\Lambda}\ln\ln X+O(1).
$$
One orbit is entirely odd and increases by a factor at least
$3/2$ per step. The tests hold with lengths $\max(F,f(y))$
and $\max(D,d(y))$. The labels at the ends of all admissible
words through this inverse depth agree modulo three. The set
$$
 \{x\ge1:x\text{ odd},\ T^j x=1\text{ for some }j\ge0,\quad
                              G^n x\to\infty\}
$$
has positive natural density among all positive integers.
The constants may depend on the fixed parameters.

## What it says

The forward and backward tests restrict the powers of two
and three in the same shifted orbit labels. Their combined
effect bounds how fast the logarithms of consecutive changed
sites can grow over a long block. Bijectivity doubles the
count because each late change also moves an input off the
path. The example reaches this coefficient with actual swaps.

## What it does not give

The lower bound says nothing about paths with infinitely
many even departures. It gives no bounded remainder for a
general permutation. The construction changes the odd rule
and supplies no escaping orbit for $T$.

## What was on file and what is new

L13873 imposes the identity $G(4x+1)=4G(x)$ on odd $x$.
Here a single changed pair need not propagate up a lift
family. L14086 preserves equal-date meetings on a specified
window. The present inverse test compares available branch
words at each root, without any equal-date meeting test.
[[theory/g2_divergence/L14349_rotation_offsets_from_crossings/_index|L14349]]
uses sparse swaps of outputs at odd inputs to prescribe rotation
laws while preserving each gap. Here both the forward and the
inverse tests have logarithmic length.
The count here is optimal for the stated displacement and
two window lengths in the eventually odd case.

**The search behind "new".** A search on 2026-12-23 of the
ledger, theory, research and library pages covered eventually
all-odd paths, bijections onto two modulo three, permutations
and swaps of outputs at odd inputs, admissible inverse words and
changed inputs through a cutoff. The comparison is internal.
There was no literature search.

## Standing

Proved at tier 0 under the stated inputs. The argument
combines the spacing estimate for an odd tail with the
construction diverting strict arrivals. Two separate Astra
readers examined these arguments independently of the card
author. The
[[theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape/_proof|proof]]
derives the product estimate and its elimination, the sharp
spacing, the two window checks and the density comparison.
The imported statements below are used without rederiving
their proofs. No independent verification record is filed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
gives a fixed relation in each dimension at $\infty,2,3$
for the lower bound. The library records claims checked and
imports the theorem. For the density assertion,
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
counts strict arrivals, also in binary progressions, and
bounds their reciprocal sum.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
gives convergence in total variation of the first label
in the union of the changed sites and the tilted minima.
Both claims are used at tier 0.

## How to verify

Track the inherited bound at three when a relation skips
an index. Keep the block length fixed until after bounding
the growth rate. In the construction check the first pair
separately and allow a fresh change at every inverse depth.
Sum the loss from earlier partner visits uniformly in the
sample cutoff. No finite computation is required.

## Roadmap

The leading coefficient is settled in the stated class.
Extending the lower bound to any specified pattern of
recurring even steps would require a replacement for the
two divisibilities on the odd tail.
