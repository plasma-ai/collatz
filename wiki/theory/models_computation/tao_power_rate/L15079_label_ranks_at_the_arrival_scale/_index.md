---
name: theory/models_computation/tao_power_rate/L15079_label_ranks_at_the_arrival_scale
desc: |
  The observed label has a truncated Gaussian information
  law. Below its atom the required rank can be bounded
  or grow as the square root of the input length.
tags: []
sources: []
id: L15079
statement: |
  In L15078 let F=Y or F=(Y,Q) with mass function p.
  Then -log2 p(F)/sqrt(m) converges in law and all
  positive moments to max(Z,0), uniformly in A. The
  log2 of the minimum number of labels carrying fixed
  mass xi in (0,1), divided by sqrt(m), tends to the
  xi quantile of max(Z,0). For bounded u and xi<w=Pr(Z<0)
  the number is of order sqrt(m) with Q. Without Q it
  is bounded for xi<(1-e)w and of order sqrt(m) for
  (1-e)w<xi<w, with e the density of escaping starts.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L15078]
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15079_label_ranks_at_the_arrival_scale

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15079_label_ranks_at_the_arrival_scale/_proof|_proof]]: Compare the log mass to the least log width.
On paths crossing a fixed cutoff use the dates of
passage and the possible restarts.

***

**Keeping the count can change the rank even at
zero exponential rate.** The distinction depends on
which part of the atomic mass is requested.

## Statement

Use the parameters in
[[theory/models_computation/tao_power_rate/L15078_leading_bits_at_a_prescribed_date/_index|L15078]].
Take $F=Y$ or $(Y,Q)$ with mass function $p_F$ and let
$r(\xi)$ be the smallest number of labels carrying mass
at least $\xi\in(0,1)$. It is also the least rank within
squared Frobenius error $(1-\xi)2^m$ of the matrix with
one entry one in each row marking its label, since the
columns are orthogonal. Uniformly in the translation,
$$
 \frac{-\log_2 p_F(F)}{\sqrt m}\Rightarrow Z_+,\qquad
 \frac{\log_2 r(\xi)}{\sqrt m}\to
       \max\{0,t+\theta\Phi^{-1}(\xi)/(2\sqrt\gamma)\}.
$$
The first convergence includes all positive moments.

For bounded $u$ write $\omega=\Pr(Z<0)$ and let $e$
be the natural density of escaping starts.
For $\xi<\omega$ the pair needs order $\sqrt m$ labels.
The site needs a bounded number for $\xi<(1-e)\omega$
and order $\sqrt m$ for $(1-e)\omega<\xi<\omega$.

## Standing

The information and rank exponents are
[[../library/freund_2026_delayed_parity/input|Freund's]].
The orders within the atom use the landing law in L13778.

## How to verify

See `ph_input_matrix` in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
A fixed escaping restart cannot have repeated sites.
For a cyclic restart the extra count distinguishes visits
up to bounded multiplicity.

## Roadmap

For bounded $u$, when $b=m$ and the pair is known, lists of size
$\lceil C2^m/\sqrt m\rceil$ can attain arbitrarily high
success for large enough $C$. This explains the margin
required in L15078. The orders within the atom omit equality
at the transitions.
