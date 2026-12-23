---
name: theory/models_computation/non_well_founded_loop_exclusion/L14493_weights_on_consecutive_digits
desc: |
  For any base, if a sum of real weights on consecutive digit
  windows plus a bounded correction never increases under large
  shortcut steps, the weights telescope.
tags: []
sources: []
id: L14493
statement: |
  Let T be the shortcut map n/2 for n even, (3n+1)/2 for n odd.
  Fix integers b>=2, k,N>=1, real weights phi on k-letter words
  in base b and a bounded real function A on positive integers.
  Read the canonical numeral from most to least significant digit.
  Let V(n) be A(n) plus the sum of phi over all overlapping
  windows of length k, an empty sum for shorter numerals. Suppose
  V(n)>=V(T(n)) whenever n,T(n)>=N.
  (1) There is a function g on (k-1)-letter words with
  phi(u_1...u_k)=g(u_2...u_k)-g(u_1...u_(k-1)).
  In particular V is bounded and nonnegative weights all vanish.
  (2) If A depends only on the first and last r>=k-1 digits and
  length modulo a fixed positive integer, and N has at least r
  digits, then V(y) attains the minimum on [N,infinity) at
  every y>=N prime to three. If 3 does not divide b then V is
  constant there.
  (3) In the forward and reversed one-step simulations of
  Nashida r5 section 8.2, with full tiling of fixed width w>=2,
  no additive orientation of all rules and root pairs can
  strictly orient a step used with both endpoints at least
  max(72,9*2^(w-1)). This persists through repeated additive
  removal before restriction of the constraints. At widths
  two and three the result covers the family of Question 2,
  also for additive rule removal after flat context closure
  with root labeling.
status: proved
tier: 0
depends_on: []
created: 2026-12-23T06:55:09Z
updated: 2026-12-23T06:55:09Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L14493_weights_on_consecutive_digits

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L14493_weights_on_consecutive_digits/_proof|_proof]]: Compare multiplication by two and three on long strings of
digits, then use visits from prescribed end digits.

***

**A bounded correction can change the values at the ends, but
it cannot compensate for an interior digit weight that fails
to telescope.**

## Statement

Let $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$. Fix a
base $b\ge2$ and a width $k\ge1$. For a canonical base-$b$
numeral, with the leading digit first, write
$$
 V(n)=A(n)+\sum_{j=1}^{L-k+1}\phi(d_j\ldots d_{j+k-1}),
 \qquad n=(d_1\ldots d_L)_b .
$$
Allow arbitrary real weights $\phi$ and any bounded real $A$.
Assume $V(n)\ge V(T(n))$ whenever $n,T(n)\ge N$.

1. There is a real function $g$ on words of length $k-1$ with
   $$
    \phi(u_1\ldots u_k)=g(u_2\ldots u_k)-g(u_1\ldots u_{k-1}).
   $$
   Thus $V$ is bounded. If all weights are nonnegative then
   every weight vanishes.
1. Suppose $A$ depends only on the first and last $r\ge k-1$
   digits and on length modulo a fixed positive integer. Take
   $N$ with at least $r$ digits. Every $y\ge N$ prime to three
   minimizes $V$ on $[N,\infty)$. If $3\nmid b$ then $V$ is
   constant there.
1. In either simulation of the shortcut step in Nashida's
   Question 2, take full tiling of width $w\ge2$. At the
   additive weights stage, every rewrite used with both
   endpoints at least $\max(72,9\cdot 2^{w-1})$ must preserve
   total weight. This holds at every successive round before
   restricting the constraints. At widths two and three it
   covers the whole family in the question. The conclusion
   also holds for additive rule removal after flat context
   closure with root labeling.

## Standing

Proved at tier 0. Plasma AI derived the cancellation argument
for signed weights in every base and the application to the
two encodings. An independent GPT mathematical reader checked
the proof, the source conventions and the finite calculations.
This reading is separate from tier grading.

**Dependency roles.** The first two assertions use elementary
Fourier analysis, the arithmetic of powers of two modulo powers of three and
irrational rotation. The proof includes the finite merging
argument used to reach a prescribed target. The application uses
the encodings, one-step simulations and order of operations in
[[../library/nashida_2026_arctic_interpretation_barriers/_index|Nashida, revision 5]],
Sections 8.2 and 8.3. The third assertion concerns this model
of the weights stage. It uses the definitions and simulations
from the unrefereed preprint. It requires none of the results
on higher dimensional interpretations.

[[theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction/_index|L5362]]
rules out a binary decrease strict on every step of one parity
for separate end tables. The proof here uses weak decrease alone.

## How to verify

Check the carries into the middle digits for both shortcut
branches. Check the coefficient equation when the base has a
common prime with the multiplier. In the visit argument check
the order condition modulo a power of three for bases that
are powers of two.

## Roadmap

If $3\mid b$, the last digit detects divisibility by three.
Its indicator is nonincreasing and need not be constant.
For general bounded $A$, the first conclusion alone gives
no restriction on finite variations of $V$ below the cutoff.
There is no obstruction here to weights depending on unbounded
context or to a later stage with fewer constraints.
