---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/symbolic_constraints
title: "Real shadows, repetition and ordinary finite complexity"
desc: "Two-arc confinement is equivalent to GE integrality, while arbitrary labels have formal real shadows; the correct repetition slope and one fixed post-bit complexity witness delimit the missing asymptotic input."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Real shadows, repetition and ordinary finite complexity

***

The symbolic reformulation does not supply the ordinary-source exclusion
needed by the [paid-merger sketch](_index.md). All results here are
author-recorded. No external confinement or nonvanishing theorem is
used as a premise.

## Two arcs and the remaining integer lift

[[theory/g2_divergence/L9351_ge_two_arc_equivalence/_index|L9351 proves the exact equivalence]]
between an infinite positive ordinary GE path and confinement of some
$\theta(243/128)^j$, $\theta>0$, modulo one in

$$
F_0=[2264/3105,84/115],\qquad
F_1=[37/115,1003/3105].
$$

Each arc has width $4/3105$, and $F_0=F_1+11/27$. Their total width
is less than $1/243$, but total length is not a bound on the length
of a single containing interval.

For every binary label word, put

$$
\tau_j=\sum_{k\ge0}\frac{c_{b_{j+k}}}{243}
\left(\frac{128}{243}\right)^k,
\qquad f_j=(r_{b_j}+\tau_j)/128,
$$

where $(c_0,c_1)=(287,251)$ and $(r_0,r_1)=(91,39)$.
These formal real shadows lie in their respective $F_b$ and satisfy
$243f_j-128f_{j+1}\in\{84,136,-15,37\}$, with the digit determined
by $(b_j,b_{j+1})$. Thus the arcs and these local identities alone
force neither balance nor low complexity: every binary word has them.
This does not rule out a theorem using the missing global integer lift.
For that lift the integer parts must also satisfy
$128g_{j+1}-243g_j=243f_j-128f_{j+1}$ at every time.

The distinction matters: an ordinary positive infinite path is
characterized by the full geometric confinement, not merely by a
sequence of locally consistent real shadows. No theorem excluding all
two-arc confinement has been proved here.

## The repeated-factor bound has no extra center gain

For an ordinary GE boundary path put $R=243/128$ and
$C=x_0+287/115$. If two factors of length $a+b$ starting at $i<j$
agree, equal past and future parts give

$$
243^a128^b\mid x_{j+a}-x_{i+a},\qquad
0<x_{j+a}-x_{i+a}<CR^{j+a}.
$$

[[theory/g2_divergence/L9349_ge_repetition_index_bound/_index|L9349 retains the displaced growth index]]
and consequently gives $128^{a+b}<CR^j$. Its complexity implication is

$$
P(L)>\frac{L\log128-\log C}{\log(243/128)}.
$$

Splitting a factor between its past and future gives the same slope
$\log128/\log(243/128)$ as the one-sided argument. An extra slope
obtained by counting the past divisibility but omitting the center
shift is unsupported. This lower bound is compatible with binary
words; there is no ordinary-source upper bound in this argument.

## One fixed finite post-bit counterexample to a uniform upper bound

Take the 69-label word

```text
100001100010100011100100101100110100111101010111011011111100000010000
```

It is a linearized binary de Bruijn word of order six. All 64 possible
length-six words occur once. Deleting the first two labels leaves 62
distinct length-six factors.

Fix the single even exponent

$$
h=316468932623514546042730595366207912112699092264575835222996726711168239931899883699705502897849053445375135921876777571042922979760761817209582.
$$

Now fix the ordinary originals $n=61\,2^{h+3}-1$ and
$m=61\,2^{h+2}-1=n\mathbin{\gg}1$, with prices $(61,h+3)$ and
$(61,h+2)$. At clock $h$, the input is $8\cdot61\cdot3^h-1$.
The exact word-domain congruence modulo $2^{483}$ gives precisely
the displayed 69 blocks. This uses
[[theory/g2_divergence/L9344_finite_postbit_ge_words/_index|L9344's finite ordinary construction]],
with the particular exponent retained in the
[exact input asset](evidence/assets/minimum_polynomial_fixtures.json).

The source bit length is $h+9$, whereas the third block starts at
$h+14$. Therefore one unchanged positive ordinary source has a
post-bit finite word with $P(6)=62>(757/100)\,6$. A uniform bound
$P(L)\le(757/100)L$ on every finite post-bit window is false.
This certificate uses modular exponentiation; it does not expand this
enormous original or claim its complete output future. A theorem with
a source-dependent eventual onset is not refuted by this finite word.
Longer separately constructed words would likewise be separate
originals, not one infinite ordinary source.

## Controls and the unresolved source-sensitive step

The literal native GE data are:

| map | multiplier | deposits | residues modulo 128 |
| --- | ---: | --- | --- |
| positive three | 243 | 287, 251 | 91, 39 |
| signed three | 243 | -287, -251 | 37, 89 |
| native five | 3125 | 1187, 1087 | 9, 93 |

The formal real-tail calculation works for each map with its own data;
it is not an exclusion. The repetition divisibility argument also
requires its actual integer endpoints and growth bound. The fixed
ordinary completion above uses the positive-three initial odd run;
its literal source formula is not silently transplanted to a control.

An eventual complexity upper bound for one ordinary infinite GE source
remains unknown here. Such a bound below the displayed slope would
contradict L9349, but neither the arcs nor finite ordinary integrality
has supplied it. This is a possible question for a separate
source-sensitive tool argument, not a proved replacement for the
paid-source recurrence.
