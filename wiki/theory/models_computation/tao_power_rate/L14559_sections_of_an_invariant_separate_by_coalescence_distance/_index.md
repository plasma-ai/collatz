---
name: theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance
desc: |
  Under the Subspace Theorem, divide the number of disagreements
  through X between two affine sections of an invariant by
  X/sqrt(log_2 X). The limit is the coalescence distance times
  a constant of the invariant. This constant vanishes exactly
  for constant invariants. The existence of any nonconstant
  invariant is open.
tags: []
sources:
  - "u/lean_assurance_lab, The asymptotic frequency of permanent disagreements between affine Collatz starts, version 1, main display and C1358"
id: L14559
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on the positive integers, the
  monoid M of maps alpha(x)=3^a x+I with integers a>=0 and
  I, and the metric d and constants L of L14558. Let f be a
  function on the positive integers with f(Tx)=f(x) for all
  x. Every level set of f has a natural density. Let s(f)
  be the sum of the squares of these densities and put
  kappa(f)=2 sqrt(gamma/pi)(1-s(f)), gamma=1-(log_2 3)/2.
  (a) kappa(f)>0 iff f is not constant.
  Clauses (b) to (e) assume the finite-place rational
  Subspace Theorem, except the agreement of functions with
  equal reduced pairs in (c).
  (b) For alpha different from beta in M let N(X) count the
  integers 1<=n<=X with alpha(n),beta(n)>0 and f(alpha(n))
  different from f(beta(n)). Then
  N(X)=(kappa(f) d(alpha,beta)+o(1)) X/sqrt(log_2 X).
  (c) Let f be not constant. The functions n->f(3^j n+s)
  with j>=0 and 0<=s<3^j are pairwise different, any two
  at infinitely many n. For A=2^i 3^j and 0<=s<A reduce
  (A,s) while A is even by (A,s)->(A/2,s/2) for even s and
  (A,s)->(3A/2,(3s+1)/2) for odd s. Two functions
  n->f(An+s) of this kind agree at every n>=1 iff their
  reduced pairs are equal. If f takes finitely many
  rational values, the rational span of these functions has
  infinite dimension.
  (d) Let G indicate the starts that reach 1. Every positive
  integer reaches 1 iff N(X)=o(X/sqrt(log X)) for f=G and
  some pair alpha different from beta in M, iff this holds
  for every such pair.
  (e) Let rho be the density of the starts that reach 1 and
  let Lo(X) count the n<=X that reach 1 while 2n+1 does not.
  Then Lo(X)=(2 L(1,2) sqrt(gamma/pi) rho(1-rho)+o(1))
  X/sqrt(log_2 X), and the sum of 1/n over these n is
  (4 ln(2) L(1,2) sqrt(gamma/pi) rho(1-rho)+o(1))
  sqrt(log_2 X).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13901, L14311, L14558]
created: 2026-12-24T07:08:48Z
updated: 2026-12-24T10:15:17Z
---

# theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_proof|_proof]]: A pair that coalesces lies in one component, so two sections
differ only at pairs that never coalesce. The product law of
the two components gives the proportion of those with unequal
values, and positive component densities make it positive.

[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/evidence/_index|evidence/]]: The reduction of section words is checked exactly for 3x+1.
On the control map 3x-1, with three known cycles, sections with
distinct labels are checked to be distinct functions. A printed
comparison of disagreement counts with fair failure estimates
is an observation on that map and proves nothing here.

***

**After division by $X/\sqrt{\log_2 X}$ the number of
disagreements of two affine sections through $X$ tends to
the distance of the maps times a constant of the invariant.
That constant vanishes precisely for constant functions.**

## Statement

On the positive integers let $T(2x)=x$, $T(2x+1)=3x+2$. Let $M$
be the monoid of maps $\alpha(x)=3^ax+I$ with integers $a\ge0$
and $I$, with the metric $d$ and the constants $L(a,I)$ of
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]].
Let $f$ be a function on the positive integers with
$f(Tx)=f(x)$ for every $x$. Each level set of $f$ has a natural
density. Let $s(f)$ be the sum of the squares of these densities
and put
$$
 \kappa(f)=2\sqrt{\gamma/\pi}\,\bigl(1-s(f)\bigr),\qquad
 \gamma=1-\tfrac12\log_2 3 .
$$

* **(a)** $\kappa(f)>0$ if and only if $f$ is not constant.

Clauses (b) to (e) assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]],
except the agreement of functions with equal reduced pairs
in (c).

* **(b)** For $\alpha\ne\beta$ in $M$ let $N_f(\alpha,\beta;X)$
  count the integers $1\le n\le X$ with $\alpha(n),\beta(n)>0$
  and $f(\alpha(n))\ne f(\beta(n))$. Then
  $N_f(\alpha,\beta;X)=\bigl(\kappa(f)\,d(\alpha,\beta)+o(1)\bigr)X/\sqrt{\log_2X}$.
* **(c)** Let $f$ be not constant. The functions
  $n\mapsto f(3^jn+s)$ with $j\ge0$ and $0\le s<3^j$ are pairwise
  different, and any two of them differ at infinitely many $n$.
  For $A=2^i3^j$ and $0\le s<A$ reduce $(A,s)$, while $A$ is
  even, by $(A,s)\mapsto(A/2,s/2)$ for even $s$ and
  $(A,s)\mapsto(3A/2,(3s+1)/2)$ for odd $s$. Two functions
  $n\mapsto f(An+s)$ of this kind agree at every $n\ge1$ if and
  only if their reduced pairs are equal. If $f$ takes finitely
  many rational values, the rational span of these functions has
  infinite dimension.
* **(d)** Let $G$ indicate the starts that reach 1. Every
  positive integer reaches 1 if and only if
  $N_G(\alpha,\beta;X)=o(X/\sqrt{\log X})$ for some pair
  $\alpha\ne\beta$ in $M$, and if and only if this holds for
  every such pair.
* **(e)** Let $\rho$ be the density of the starts that reach 1
  and let $\mathrm{Lo}(X)$ count the $n\le X$ that reach 1 while
  $2n+1$ does not. Then
  $\mathrm{Lo}(X)=\bigl(2L(1,2)\sqrt{\gamma/\pi}\,\rho(1-\rho)+o(1)\bigr)X/\sqrt{\log_2X}$,
  and the sum of $1/n$ over these $n$ is
  $\bigl(4\ln2\,L(1,2)\sqrt{\gamma/\pi}\,\rho(1-\rho)+o(1)\bigr)\sqrt{\log_2X}$.

## What it says

Count the arguments at which two sections of $f$ differ and
divide by $X/\sqrt{\log_2X}$. By (b) the limit is a distance
between the two sections. It is the same metric $d$ for every
$f$, scaled by the single number $\kappa(f)$. The metric is
defined from fair binary digits alone and does not depend on
$f$ or on which orbits reach 1. All of the dependence on the
conjecture is in $\kappa$: by (a) and (d) the conjecture holds
exactly when $\kappa(f)=0$ for every $f$.

Under the Subspace Theorem, clause (c) answers a question that
the [[research/basin_section_rigidity/_index|section route]]
left open. The reduction in (c) is that route's exact
normalization of section words. Distinct normal forms had not
been shown to give distinct functions. For a nonconstant
invariant they do, so the normalization finds every identity
between two section words. The infinite dimension of the span is
not new: the
[[research/basin_section_rigidity/section_span|section-span page]]
obtains it from a theorem on Mahler functions in two bases and
L5052, without the Subspace Theorem. Here it gets a second proof
from the count of distinct sections, with that page's argument
that a space of finite dimension holds finitely many functions
with values in a finite set.

Three results on file are cases of one pair each.
[[theory/models_computation/L5050_eventual_unit_section_rigidity/_index|L5050]]
shows without any hypothesis that $f(3n+1)=f(3n+2)$ for all
large $n$ forces $f$ to be constant. This is the pair of maps
$(1,1)$ and $(1,2)$. The
[[research/basin_section_rigidity/harmonic_criterion|harmonic criterion]]
concerns the pair $n$ and $3n+2=T(2n+1)$, and (e) gives the rate
at which its sum grows when the conjecture fails. The
[[research/basin_section_rigidity/quotient_failure|density-zero quotient]]
shows that two sections agree off a set of density zero, and (b)
gives the size of that set.

## What it does not give

It does not say whether a nonconstant invariant function exists,
so it does not decide the conjecture. It gives no rate for the
$o(1)$ and does not determine the component densities needed to
evaluate $\kappa(f)$. For the stronger conclusion on
linear independence of sections see [[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]. Clauses (b) to (e)
assume the Subspace Theorem, and every clause rests on claims at
tier 0.
The statement is for the map $3x+1$ on the positive integers. The
map $3x-1$ has three known cycles, so nonconstant invariants
exist there. The integer density arguments here concern the
plus map alone.

## What was on file and what is new

Much of clause (b) is on file for one pair at a time. L14311
gives the law of the two components of a pair that never
coalesces, and its text notes that such a pair lies in two
components with limiting probability $1-\sum_A\mu(A)^2$. L14401,
and the corollary **Changes of a mark** in
`paper/parts/p02_two_starts/pair_law.tex`, give the mean squared
difference $2\operatorname{Var}(f)P+o(P)$ of a bounded mark at
the two starts of a pair, also on a class modulo a power of
three. For two real values, divide by the squared difference
of the values. Equivalently use the indicator of one of the
levels. This gives (b) for the identity and one map, and the
change of variable in L14558 gives it for every pair of maps.
The same corollary gives probability $2\rho(1-\rho)P+o(P)$
that exactly one start visits 1.

The paper credits u/lean_assurance_lab, *The asymptotic frequency
of permanent disagreements between affine Collatz starts*,
rStation 355 v1, main display and C1358, with both orders of
this last count for fixed parameters on a ternary class in an
octave. Summing over dyadic intervals gives the corresponding
count through $X$. Indeed, the range up to $\sqrt X$ contributes
at most $\sqrt X$, and above it the normalized contributions
are bounded by a geometric sequence in the interval index.
The one-sided asymptotic in (e) is such a count.

Here one metric works for every pair, with a scale determined
by $1-s(f)$ for any number of values. Its positivity gives (a)
and the completeness of the normalization in (c). We apply
this to the indicator of reaching one in (d) and give the
coefficient of the harmonic sum in (e).

**Scope of comparison.** The search on 2026-12-24 covered the
ledger, the theory and research pages and the paper's part on two
starts for section, kernel, normal form, completeness, distinct
functions, different components, disagreement and harmonic
criterion together with the pair constants. No outside literature
search was made.

## Standing

Proved, tier 0, with clauses (b) to (e) conditional on the
Subspace Theorem. The card's author found the statement and
derived the proof. No independent
verification record is filed. The evidence program checks the
reduction of section words and tests the transported statement on
the map $3x-1$; that test is an observation on another map and is
not part of the proof.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
supplies the product law of the two components of a pair that
never coalesces, on a residue class modulo a power of three, used
in (b) and (e).
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
supplies that the components have positive natural densities with
sum one. This gives the densities of the level sets and makes
$\kappa(f)$ positive for nonconstant $f$ in (a).
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
supplies the metric $d$, its positivity for distinct maps, the
reduction of a pair of maps to one pair of L14311 and the count
of pairs that never coalesce.
The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is used only through L14311, for the product law on a residue
class. The library holds it with its statement checked.

## How to verify

In the [proof](_proof.md) check that a pair that coalesces lies
in one component, that the event of unequal values is a set of
pairs of components so that convergence in total variation
applies, and the partial summation in (e). The
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/evidence/_index|evidence program]]
checks the reduction in (c) by complete enumeration and prints
the test on $3x-1$.

## Roadmap

The split law of [[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]] describes disagreements in
finite families. For the extension of the test formula to the
affine group see [[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]. Transport L14311
and L13901 to the map $3x-1$, where the statement can be compared
with exact counts. Find a property of the map $3x+1$ that forces
$\kappa$ to vanish for every invariant. By (d) such a property
proves the conjecture. A property forcing all invariants to be
constant must fail for $3x-1$, which has at least three cycles.
To infer positive $\kappa$ for a cycle indicator there, one
needs a limiting density strictly between zero and one.
