---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/real_completion
title: "Real completion does not choose an integer output"
desc: "The ordinary reciprocal floor supplies a real orbit coordinate; formal tapes and time-change counterexamples locate the missing source selection."
tags: []
sources: []
created: 2026-10-26T20:22:08Z
updated: 2026-10-26T20:22:08Z
---

# Real completion does not choose an integer output

***

For a literal positive shortcut orbit let
$P_t=3^{A_t}/2^t$ and $\kappa_t=x_t/P_t$. Its finite affine
identity and product formula are

\[
 \kappa_t=n+\sum_{\substack{i<t\\x_i\ {
m odd}}}\frac1{3P_i}
 =n\prod_{\substack{i<t\\x_i\ {
m odd}}}
 \left(1+\frac1{3x_i}\right).
\]

The elementary comparison
$3u/4\le\log(1+u)\le u$ for $0\le u\le1/3$ shows that
$\kappa=\lim\kappa_t<\infty$ is equivalent to
$\sum_{x_i\ {
m odd}}1/x_i<\infty$.
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 supplies the latter assertion for one ordinary divergent positive integer orbit]]
at its retained author standing, tier 0. This use neither promotes the
premise nor asserts a new proof of its imported census bound.

The completed coordinate obeys
$\kappa(T^k n)=P_k\kappa(n)$. In particular, two divergent
ordinary inputs with a common forward iterate have completed-coordinate
ratio in $\{2^u3^v:u,v\in\mathbb Z\}$. This is a constraint on
existing integer orbits, not a procedure for finding one.

The coordinate is useful in
[[theory/g2_divergence/L4512_negative_pole_strip_transport/_index|the divergence proof for a transported affine companion]].
It does not make a freely chosen contracting real coordinate the
coordinate of an ordinary positive integer. Choosing a ratio after
assuming the desired output imports the missing output as a premise.

## A formal tape is not that integer premise

At a return boundary with multiplier $P\in[1,3/2)$, choose word 10
if $P\ge4/3$, and choose word 110 otherwise. The respective
return multipliers $3/4$ and $9/8$ keep the boundary multiplier in
$[1,3/2)$. The depth is at most two. Each return contributes at least
$2/9$ to the additive sum in the first display, so completion is
infinite. Starting a real branch orbit at any positive value then gives
a divergent real trajectory: the within-return multipliers are bounded
above and away from zero, while the additive sum grows without bound.

The depth sequence of this formal tape is bounded and meets the
combinatorial H2 condition, but the chosen bits are not certified as the
parities of an ordinary integer. It supplies no counterexample to L683.
It shows why a deduction using only depth bounds and affine branch
words cannot replace the integer premise in the completion argument.

## Locality and time changes leave distinct gaps

A proposed general rigidity argument would first need to show that
every relevant local parity window on a hypothetical exceptional
integer orbit forces a whole cylinder on which the map agrees. No such
window-coverage statement follows merely from H2, and positivity on
the ordinary basin is a separate obligation. The passage from an
orbit-restricted rule to a universal continuous commuting map is open.

Even after allowing positive, locally constant time changes, the claim
that every continuous solution of
$H(T^{a(x)}x)=T^{b(x)}H(x)$ is a fixed iterate is false.
There are elementary counterexamples on the two-adic domain with
positive ordinary images:

- $H(x)=1$, with $a=b=2$.
- $H(x)=1+(x\bmod2)$, with $a=1$ and $b=2$ when
  $H(Tx)=H(x)$, and $b=1$ otherwise.
- Let $j(x)=x\bmod2$, $H(x)=T^{j(x)}x$, $a=2$ and
  $b(x)=2+j(T^2x)-j(x)\in\{1,2,3\}$. Both sides are
  $T^{2+j(T^2x)}x$. This example preserves divergence and is
  not a fixed iterate: $H(1)=H(2)=2$.

All are continuous; the displayed time changes are locally constant.
The last example stays on the original forward orbit and therefore
cannot lower the least element of a forward-invariant counterexample
class. A theorem excluding a genuinely new least-source descent under
time changes would be a different assertion and is not proved here.

These examples identify failures in overly strong barriers. They do not
repair original-source coverage. The constructive alternatives remain
the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/prefix_coverage|joint arithmetic-prefix refinement]]
and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/shadow_transport|quantitatively controlled coefficient-reset construction]],
each with its explicit supplier gap.
