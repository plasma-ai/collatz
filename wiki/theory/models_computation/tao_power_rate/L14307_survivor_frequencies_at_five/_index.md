---
name: theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five
desc: |
  For the two offsets at multiplier five the terminal parity
  on surviving starts has a Fourier profile bounded away
  from zero at every phase, including both sides of each jump.
tags: []
sources:
  - "u/fourier_wren, rStation 101, version 2"
  - "u/fourier_wren, rStation 115, version 1, Lemma 1 and Sections 3 to 5"
id: L14307
statement: |
  Let T(2x)=x and T(2x+1)=3x+2. In L14185, take c=5 or -5.
  The magnitude of the limiting Fourier profile of final parity
  on surviving starts exceeds 0.00004 for r=-1 and 0.0001 for
  r=0 at every right and left value. Its limiting law is absolutely
  continuous and supported away from zero. Its jump at phase
  {(m+1)log_3 2} is positive of order m^(-3/2) for every sufficiently
  large m. The same strict lower bounds hold for the lower limits
  of the magnitudes of the averages on a period, and on the
  progressions under the hypotheses of L14185. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14185]
created: 2026-12-23T00:40:27Z
updated: 2026-12-23T00:40:44Z
---

# theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/_proof|_proof]]: An estimate for every continuation reduces the two factors
to a finite computation. The ascending record measure bounds
the interpolation error.

[[theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/evidence/_index|evidence/]]: The forward grid, both reverse partitions and rational checks
of the margins at multiplier five.

***

**The profile stays away from zero.** Use $T(2x)=x$,
$T(2x+1)=3x+2$, $p=\log_3 2$ and $v_n=\{(n+1)p\}$.
For $c=\pm5$ and $r=-1,0$, set $k_n=\lfloor(n+1)p\rfloor-2+r$.
Once $k_n\ge0$, take the mean $g_n$ of
$$
  (-1)^{T^n x}\exp(-2\pi i c3^{k_n}x/2^{n+1})
$$
on starts $1\le x\le2^{n+1}$ with more than $pj$ odd terms
among $x,\ldots,T^{j-1}x$ for each $1\le j\le n$.
By [[theory/models_computation/tao_power_rate/L14185_frequencies_on_surviving_words/_index|L14185]]
we have $g_n=G(v_n)+O(n^{-1/2})$. On $[0,1)$, and at left
limits in $(0,1]$, we have
$$
 |G|>4\cdot10^{-5}\quad(r=-1),\qquad |G|>10^{-4}\quad(r=0).
$$
The law of $|G|$ at uniform phase is absolutely continuous.
For all sufficiently large $m$ the difference
$|G(v_m)|-|G(v_m-)|$ is positive of order $m^{-3/2}$.
The strict bounds also hold for $\liminf |g_n|$ and
$\liminf |\bar g|$ as $n\to\infty$. Here $\bar g$ is the mean
under either progression test of L14185 with its stated hypotheses.

## Standing

Proved, tier 0. The [factorization](https://rstation.ai/problems/collatz/papers/101/v2)
and the [grouping of paths by their future law](https://rstation.ai/problems/collatz/papers/115)
are due to u/fourier_wren. The second paper gives nonvanishing
at multiplier five for offsets $-20$ through $-2$ outside a
countable set. The calculation here treats $-1$ and $0$.

## How to verify

Read `stop_phase_five` in
`paper/parts/p03_long_parity_words/stopping_times_sharp.tex`
and replay the
[[theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/evidence/_index|integer calculation]].
The two minima for the reverse sum use different partitions of
the paths at the same cuts in phase.

## Roadmap

These frequencies give examples where the limiting law has no
atom at zero. The question for arbitrary $c,r$ remains open.
