---
name: theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample
desc: |
  Compare a polynomial at a uniform integer with its
  floor at a uniform real in the same interval. The
  odd count and endpoint lose the distinction at a
  sharp time up to fixed proportional margins. Each
  component has its ordinary density on the polynomial
  values. The density of visits to one remains unknown.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
id: L13861
statement: |
  Assume the finite-place rational Subspace Theorem.
  On positive integers take T(2x)=x, T(2x+1)=3x+2
  and let J_t count odd departures in the first t
  steps. Fix P in Z[x] of degree d>=2 with positive
  leading coefficient and fix 0<a<b.
  Let n and u be uniform on the integers and on the
  reals respectively in (aW,bW]. Put X=P(n),
  Y=floor(P(u)), K=log_2 W, gamma=1-(log_2 3)/2.
  As W tends to infinity, for every fixed eta>0 the
  total variation distance between the laws of
  (J_t(X),T^t X) and (J_t(Y),T^t Y) tends to one
  uniformly in integers 0<=t<=((d-1)/gamma-eta)K
  and to zero uniformly in integers t>=((d-1)/gamma+eta)K.
  The same holds for the endpoint alone. For fixed
  0<tau<1 the means of f(X) and f(Y) differ by o(1)
  uniformly over functions of modulus at most one
  satisfying f(Tx)=f(x) for x>W^tau. Every fixed
  bounded function with ordinary mean and finitely
  many exceptions to invariance has the same mean
  on P(n), averaged over 1<=n<=N as N tends to
  infinity, assigning arbitrary bounded values at
  nonpositive arguments. Each nonempty invariant
  set E (x in E iff Tx in E), in particular each
  weak component of T, has positive natural density
  and the same density along P. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13778, L13782, L13794]
created: 2026-12-14T08:49:05Z
updated: 2026-12-14T08:49:05Z
---

# theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof|_proof]]: Remove an arbitrary weight on short intervals by one
short difference. The remaining differences on the full
interval give a product law for sparse observations.
Compare the initial segment separately, then round the
count on a finite grid to recover the exact late data.

***

**Each component of the shortcut map has the same
density among the squares as among all positive
integers. The same holds for every fixed polynomial
of degree at least two with integer coefficients and
positive leading coefficient.**

## Statement

Assume the finite-place rational Subspace Theorem.
Take $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Let $J_t(x)$ count the odd terms among
$x,\ldots,T^{t-1}x$, and put $L_t(x)=(J_t(x),T^t x)$.
Fix $P\in\mathbb Z[x]$ of degree $d\ge2$ with positive
leading coefficient and fix $0<a<b$. Take a uniform
integer $n$ and a uniform real $u$ in $(aW,bW]$. Set
$$
 X=P(n),\qquad Y=\lfloor P(u)\rfloor,\qquad
 K=\log_2 W,\qquad \gamma=1-\tfrac12\log_2 3 .
$$
Both starts are positive for large $W$. Write $D_t$
for the total variation distance between the laws of
$L_t(X)$ and $L_t(Y)$, the supremum of the absolute
probability difference over events. For every fixed
$\eta>0$, as $W\to\infty$, uniformly in the indicated
nonnegative integers $t$,
$$
 D_t=\begin{cases}
   1-o(1)& t\le ((d-1)/\gamma-\eta)K,\\
   o(1)& t\ge ((d-1)/\gamma+\eta)K .
 \end{cases}                                                  \tag{1}
$$
Both limits hold for the endpoint $T^t$ alone.

For each fixed $0<\tau<1$ we also have
$$
                  \mathbb E f(X)-\mathbb E f(Y)=o(1)
$$
uniformly over $|f|\le1$ with $f(Tx)=f(x)$ for every
integer $x>W^\tau$. If a fixed bounded $f$ has ordinary
mean $\mu$ and only finitely many exceptions to
$f(Tx)=f(x)$, then
$$
       \lim_{N\to\infty}\frac1N\sum_{n=1}^N f(P(n))=\mu .
$$
Assign arbitrary bounded values at nonpositive arguments.

## What it says

For a nonempty invariant set $E$, meaning
$x\in E\Longleftrightarrow Tx\in E$, both limits
below exist and satisfy
$$
 \lim_{N\to\infty}\frac{\#\{1\le n\le N:P(n)\in E\}}N
     =\lim_{N\to\infty}\frac{\#(E\cap[1,N])}N>0 .
$$
This applies to each weak component of the graph
with edges $x\to Tx$. If one positive integer misses
one, a positive fraction of the polynomial values miss
one. The fraction is the same for every such $P$.

## What it does not give

The comparison leaves open whether the density of
visits to one equals one. It gives neither a profile
inside the margins of (1) nor a joint law for two
polynomials of the same integer.

## Comparison

[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
locates the loss of an initial congruence class on
an interval. Here the gaps between successive sampled
values are of order $W^{d-1}$. To control the odd
count while keeping the position of the sample, the
proof takes one short difference in the polynomial
sum and the remaining differences on the full interval.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement
and argument come from a working text on polynomial
sampling. Two readers (Astra), distinct from its writer
and the author of this card, checked the frequency
bounds, the initial comparison and the order of
limits in the grid argument. The proof here derives
both directions of (1) and the mean and density
conclusions. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
bounds the time for two paths to agree in state and
adjusted count. The proof of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
supplies the composition estimates on fair words
and the unrestricted sample construction for the
lower range. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
separates frequencies at infinity, two and three
with fixed forms and dimension. The library checked
the statement against the page image and imports the
classical theorem. Both limits in (1) are ineffective.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
gives existence of the density of an invariant set.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at ternary precision zero gives positivity at each
odd target prime to three.

## How to verify

Check the last nonzero coefficient in each putative
rational relation and the first difference length in
the exponential sum. Sum absolute errors over bins.
Check which low bits determine the first comparison.
Choose the last grid before the final time gap and
keep each subdivision fixed in the limit in $W$.
For the lower range take the union over the final
grid without conditioning on its selection.

## Roadmap

- [x] Locate the transition at fixed proportional margins.
- [x] Transfer ordinary component densities to polynomial values.
- [ ] Independent adversarial verification for tier 1.
