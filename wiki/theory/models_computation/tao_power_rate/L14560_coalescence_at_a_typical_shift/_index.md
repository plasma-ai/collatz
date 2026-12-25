---
name: theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift
desc: |
  For k uniform through K, L(0,k) divided by sqrt(log_2 K)
  has a constant limit in mean square. For K tending to infinity
  and log K=o(log X), the fraction of pairs that never coalesce
  typically has leading constant 2/pi on the scale sqrt(log K/log X).
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
id: L14560
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  T(2x)=x, T(2x+1)=3x+2 on positive integers. A mark f is
  bounded real with f(Tx)=f(x) except at finitely many x.
  Let V be its limiting variance, gamma=1-(log_2 3)/2,
  L(0,k) the constant of L14401 for x and x+k. Let k be
  uniform on the integers 1 through K. All limits below
  are in mean square over k.
  (a) For N=2^n, n tending to infinity and 1<=K=o(N),
  the average over x=1,...,N of (f(x+k)-f(x))^2 minus
  (4V/pi) arcsin sqrt((log_2 K)/n) tends to zero.
  (b) As K tends to infinity, L(0,k)/sqrt(log_2 K)
  tends to 1/sqrt(pi gamma).
  (c) As K tends to infinity with log K=o(log X), the
  proportion of positive x<=X for which x and x+k never
  agree in site and odd count at the same time, divided
  by (2/pi) sqrt(log K/log X), tends to one. The count
  at time t is the number of odd sites at times 0,...,t-1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14132, L14136, L14401]
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T09:56:29Z
---

# theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_proof|_proof]]: Compare the energies of dyadic averages and Fourier bands.
The limiting arcsine law has no atoms, so the high frequencies
cancel for most shifts. Use a slowly increasing ratio of the
two logarithms to identify the pair constants.

***

For the shortcut map $T(2x)=x$, $T(2x+1)=3x+2$, write
$J_t(x)$ for the number of odd sites before time $t$. Say two
starts coalesce if at some common time their sites and their
counts agree. Allow any bounded real $f$ with $f(Tx)=f(x)$
outside a finite set. Its limiting variance $V$ exists by
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]. Put $\gamma=1-\tfrac12\log_2 3$.

## A shift drawn from an interval

Assume the finite-place rational Subspace Theorem. Draw $k$
uniformly from $1,\ldots,K$. For $N=2^n$ and $K=o(N)$ we have,
in mean square over $k$,

$$
 \frac1N\sum_{x=1}^N (f(x+k)-f(x))^2
      -\frac{4V}{\pi}\arcsin\sqrt{\frac{\log_2 K}n}\longrightarrow0.
$$

Now let $K\to\infty$ and write $L(0,k)$ for the constant of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]. Then in the same sense,

$$
 \frac{L(0,k)}{\sqrt{\log_2 K}}\longrightarrow\frac1{\sqrt{\pi\gamma}}.
$$

Let $D_X(k)$ be the fraction of $1\le x\le X$ such that $x$ and
$x+k$ never coalesce. For $\log K=o(\log X)$ and $K\to\infty$,

$$
 \frac{D_X(k)}{(2/\pi)\sqrt{\log K/\log X}}\longrightarrow1
$$

in mean square. This does not require that surviving pairs
belong to distinct components. Even two starts that reach one
can have different odd counts at every time when their sites agree.

## Scope

The elementary average in the
[[research/basin_section_rigidity/kernel_geometry|discussion of affine sections]]
already proves that the largest $L(0,k)$ is unbounded. Here we
identify the coefficient for almost all shifts. The result gives
no asymptotic along every sequence of individual shifts. The proof
uses the pair law only after extracting a typical change of a
mark from the variance of its leading digits. The visits to five
give a mark of positive variance whether or not the conjecture holds.

## Standing

Proved at tier 0. The [proof](_proof.md) gives the derivation.
No verification record for a higher tier is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]] gives the variance explained by the leading digits.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]] supplies positive lower densities for visits to five
and to 32, so that the first indicator has positive variance.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]] gives the gap bound and the integer law for a pair
at offset zero, with intercept $k$ and defect set $\{5\}$.
The integer pair law and the cited binary erasure law
use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through the cited inputs. The library records a check of the
printed statement. In Schlickewei's formulation take rational
forms and the full number of forms at each finite prime.

## How to verify

Compare the frequency projection with the cell averages at
two nearby resolutions. Check cancellation separately for
pairs of frequencies on widely separated and on close scales.
In the diagonal argument take the height ratio fixed first.

## Roadmap

An individual value such as $L(0,1)$ requires a separate
calculation. See the [[research/basin_section_rigidity/kernel_geometry|comparison of distances]].
