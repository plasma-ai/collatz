---
name: theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences
desc: |
  Differences of reciprocal masses at successive odd returns
  have limiting norms for every p above one, including infinity.
  The supremum norm at zero frequency tends to zero exactly
  when every positive integer reaches one. This remains open.
tags: []
sources: []
id: L14170
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2. On positive
  odd x put g(x)=v_2(3x+1), Sx=(3x+1)/2^(g(x)) and
  H_n(x)=sum_(0<=j<n) g(S^j x) for integers n>=0. For real t
  and odd y>1 put m_n(t)(y)=sum_(x positive odd, S^n x=y)
  (3^n x/(2^(H_n(x)) y))^(it)/x and d_n(t)=m_(n+1)(t)-m_n(t).
  Include all visits and multiples of three. The bases are
  positive, powers use the real natural logarithm and each
  series converges absolutely. For each 1<p<=infinity the
  counting-measure l^p norms of d_n(t) over odd y>1 are finite.
  As n tends to infinity they converge to D_p(t) locally
  uniformly in real t. At infinity use the supremum of absolute
  values.
  Every positive integer reaches one under T if and only if
  D_infinity(0)=0. [map: odd returns of positive shortcut T]
status: proved
tier: 0
depends_on: [L13756, L14133]
created: 2026-12-22T05:54:38Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|_proof]]: Cut off each difference of ternary densities at its own scale.
The remaining sources are summable. Compute their sum on
each component by counting crossings, then combine sources
whose paths eventually occupy the same site at equal dates.

***

**The largest absolute change in reciprocal mass above one
tends to zero exactly when every positive integer visits one.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. For each
positive odd $x$ put $g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$.
For integers $n\ge0$ write
$$
 H_n(x)=\sum_{j=0}^{n-1}g(S^jx),\qquad
 Q_n(x)=\prod_{j=0}^{n-1}\left(1+\frac1{3S^jx}\right)
       =\frac{2^{H_n(x)}S^nx}{3^nx}.
$$
Thus $H_0=0$ and $Q_0=1$. At real $t$ and odd $y>1$ set
$$
 m_n(t)(y)=\sum_{\substack{x\ge1\ \mathrm{odd}\\S^nx=y}}
            \frac{e^{-\mathrm i t\ln Q_n(x)}}x,\qquad
 d_n(t)=m_{n+1}(t)-m_n(t).
$$
Use all visits, including repeats and starts divisible by three.
The base $1/Q_n(x)$ of the complex power is positive and the
series converges absolutely.

For each $1<p\le\infty$ use counting measure on odd $y>1$,
with $\|d_n(t)\|_\infty=\sup_{y>1\ \mathrm{odd}}|d_n(t)(y)|$.
The norms are finite and the limit
$$
 \mathcal D_p(t)=\lim_{n\to\infty}\|d_n(t)\|_{\ell^p}
$$
exists uniformly on every compact real interval of $t$. In
particular
$$
 \lim_{n\to\infty}\sup_{y>1\ \mathrm{odd}}|d_n(0)(y)|=0
 \quad\Longleftrightarrow\quad
 \text{every positive integer reaches one under }T .
$$

## What it says

The supremum is taken at each depth. The site can move with
the depth. A component missing one would contribute a positive
total change spread over paths observed at different dates.
Some part of that change must persist at a moving site.

## What it does not give

The criterion leaves the Collatz conjecture open. The convergence
on compact intervals gives no uniform estimate over all real $t$.
The claim excludes $p=1$.

## What was on file and what is new

Among the reciprocal weights in the ledger, L13901 decomposes
endpoint masses at a fixed shortcut time and L13902 takes their
powers with a return factor. L13903 uses a different odd map
with three branches. Here the dates count ordinary odd returns.
The difference of two consecutive vectors retains the phase
of each path and omits the site one.

## Standing

Proved, tier 0. This is `theorem_o_inverse_mass` (2) in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the source bounds, the mass of a component and the norm
limit from the argument in
`paper/parts/p04_backward_tree/inverse_mass.tex`.
`Collatz.Paper.Mass.NormLimit` states the proposition without a proof.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E3)]]
controls adjacent ternary densities at $q=i$, $m=i-1$ for $i\ge2$.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives existence and positivity of each component density.
The paper's `odd_residue_classes` gives the same relative density
in each fixed odd residue class used to count crossings.

## How to verify

Check the truncation at $3^{i-1}$ and the first source at one.
Keep both signs when evaluating the flux through a cutoff.
For the supremum norm, truncate the sources before letting
the date grow and check that the omitted mass is small
independently of the date.

## Roadmap

The norm limits and the equivalence are proved.
