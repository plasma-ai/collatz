---
name: theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf
desc: |
  The residue at the leaf is independent of a long parity
  window to every power of the depth. Fixing the count
  gives a derivative correction to sampling without replacement.
tags: []
sources: []
id: L15054
statement: |
  In either tree and clock of L15052 sample a path at fixed
  0<p<p_*, with weight (3p/(1-p)^(1+a))^j. For fixed delta
  in (0,1) take l+b<=K^(1-delta). At almost every unit root
  the first l forward shortcut parities at the leaf and the
  leaf modulo 3^b have, up to every inverse power in total
  variation, independent laws Bernoulli(p)^l and uniform
  on admissible residues. Given exactly j ones with j/H=x
  tending to p, replace the bits by sampling without
  replacement. For l+b<=H^(1-delta) the distance is
  abs(f'_x/f_x) E abs(r-lx)/(2(H-l))+O((l+1)/H^2), where
  r counts sampled ones. [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L14506, L15052]
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_proof|_proof]]: Prescribe the terminal data and replace successive extra
trits by uniform ones. Average the errors before passing
to almost every root.

***

**Leaf statistics use the first forward parities.**

## Statement

Use the clock convention, weights and density of
[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]].
Let $\nu_b$ be uniform on residues modulo $3^b$, restricted
in the pruned case to unit residues for $b>0$.
At $b=0$ use the single residue. Record the first $\ell$
forward shortcut parities at the leaf together with its
residue. Fix $p\in(0,p_*)$ and $0<\delta<1$. At almost
every unit root the following estimates hold.

1. At weight $t=3p/(1-p)^{1+a}$ per odd move and
   $\ell+b\le K^{1-\delta}$, the distance in total variation
   to $\operatorname{Bern}(p)^{\otimes\ell}\otimes\nu_b$ is
   $O_{y,p,\delta,A}(K^{-A})$ for every $A>0$. For
   $\ell+b=O(\log K)$ this holds for relative error at
   every admissible record.
2. Given exactly $j$ ones with $x=j/H\to p$, use
   $\ell+b\le H^{1-\delta}$. Let $Q$ sample $\ell$ letters
   without replacement from $j$ ones and $H-j$ zeros,
   together with an independent residue of law $\nu_b$.
   If $r$ counts the sampled ones then the distance of the
   conditional law from $Q$ is

$$
 \frac{|f'_x(y)|}{2f_x(y)}
    \frac{\mathbb E_Q|r-\ell x|}{H-\ell}
                    +O_{y,p,\delta}((1+\ell)H^{-2}).
$$

## Standing

**Dependency roles.** L14506 bounds the successive trit errors.
L15052 gives uniform expansions at specified counts and the
error after summing over the counts. The statement extends
Garcia-Labiad's
[[../library/garcia_labiad_2026_quantitative_limit_laws/theorem_1_2|joint law on logarithmic windows]]
in the equal-weight case. The relative estimate here uses
the lower bound on every reference mass in that smaller range.

## How to verify

Read `ph_leaf_record` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
The $O((1+\ell)H^{-2})$ estimate is additive. The constant
for a given limit $p$ is taken where $f_p(y)>0$.

## Roadmap

At a positive fraction of the depth the support can obstruct
a total variation approximation. Compare L15051.
