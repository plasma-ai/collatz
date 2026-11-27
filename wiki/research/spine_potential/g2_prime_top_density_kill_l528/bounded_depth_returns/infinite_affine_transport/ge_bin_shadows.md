---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin_shadows
title: "The binary macro shadow and the missing ordinary stopping theorem"
desc: "The exact 243/128 shadow misses the small-interval threshold; local complexity and fixed integer filters do not supply ordinary exclusion."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# The binary macro shadow and the missing ordinary stopping theorem

***

[[theory/g2_divergence/L9405_binary_macro_ceiling_dictionary/_index|The ceiling dictionary]]
puts the ordinary GE_bin problem, after one initial macro, into

$$
qY_{i+1}=pY_i+115\epsilon_i,\qquad
p=243,\ q=128,\quad
Y_i>0,\quad Y_i\equiv106\pmod{115},
$$

with $Y_i\bmod128\in\{0,127\}$ and $\epsilon_i=1$ exactly at residue
127. These are one fixed source's integer iterates. Arbitrary finite
words are realizable, but an infinite positive source remains unknown.

Let $h(L)$ be the least positive $Y\equiv106\pmod{115}$ surviving
$L$ legal steps. Every finite binary word has a positive realization:
solve

$$
p^L Y_0+
115\sum_{j=0}^{L-1}\epsilon_jp^{L-1-j}q^j\equiv0\pmod{q^L}
$$

and impose the coset by CRT. The legal sets are therefore nonempty
and nested. Their least elements tend to infinity exactly when there
is no positive source surviving forever: if the minima were bounded,
their nondecreasing integer sequence would stabilize at a common
survivor. Thus $h(L)\to\infty$ is an exact unpaid reformulation of
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|GE_bin exclusion]].
It is not inferred from finite survival counts.

## The width mismatch

For one hypothetical infinite source, let $r=p/q$,
$C=\lim r^{-i}Y_i$, $M_i=(Y_i+\epsilon_i)/q$, and $\eta=C/q$.
The dictionary gives

$$
h_i=\eta r^i-M_i\in(-1/p,1/p),\quad
\operatorname{sign}h_i=1-2\epsilon_i,\quad
qM_{i+1}-pM_i=\epsilon_{i+1}-\epsilon_i.          \tag{1}
$$

It also retains both ordinary residue conditions:
$Y_{i+1}\equiv-\epsilon_i\pmod p$ and
$Y_i\equiv-\epsilon_i\pmod q$, together with
$M_i\equiv17+62\epsilon_i\pmod{115}$.

[[../library/dubickas_2009_powers_small_interval/_index|Dubickas's Theorem 1]]
excludes eventual rational-power confinement in a closed torus
interval of width $1/p$ for $1<q<p<q^2$ and a nonzero real coefficient.
The actual shadow (1) has width $2/p$, so that theorem does not apply.
This comparison uses the theorem's statement, not an unexamined
extension of its proof.

## Why the local low-complexity repair fails

At the required width, the integer shadow-carry word
$\sigma_i=qM_{i+1}-pM_i$ can use all three letters $-1,0,1$.
The digit word $001101$ has the positive ordinary realization

$$
Y_0=26164011319296,\qquad x_0=8190473108647.
$$

Its difference word starts $0,1,0,-1,1$. The sign and two-sided residue
rules hold, and every source value through the six literal macros is
above the original. Thus these local inputs do not force a two-letter
alphabet.

The 69-block word in [the amplitude control](amplitude.md) contains
all binary length-six words. Its difference word has
$3,7,15,31,63$ factors of lengths one through five. Exact finite
real shadows can be checked by setting the terminal $\phi$ to $1/2$
and solving backward. These are finite witnesses of local compatibility,
not infinite ordinary completions.

There is a precise sufficient complexity condition still open on a
fixed ordinary path. If two length-$L$ difference words start at
$i<j$, iteration of (1) gives
$q^L\mid(M_j-M_i)$.
Moreover $M_i$ is a strictly increasing positive integer sequence, and

$$
0<M_j-M_i\le (M_0+1/115)r^j.
$$

An eventual factor-complexity bound
$p_\sigma(L)\le cL+O(1)$ with
$c<\log128/\log(243/128)$, approximately $7.5691$,
would force a repeated window with $j\le cL+O(1)$ and contradict these
inequalities. No such nonlocal upper bound is supplied.
Computability alone gives none; computable sequences may contain
every finite binary factor.

## Fixed linear filters do not close the width gap

[[theory/g2_divergence/L9403_binary_macro_filter_width/_index|L9403 proves the sharp $2/p$ floor]]
for every fixed integer linear filter of the full binary-tail shadow
that does not annihilate $r^i$. It proves the same floor for the
coset-normalized error $(h_i+17+62\epsilon_i)/115$.
The all-binary-tail hypothesis is explicit: a new restriction on an
infinite ordinary-source language could lie outside this result.

The exact filter $(243,-128)$ has zero arc width but annihilates the
power. The filter $(244,-128)$ restores width $2/243$.
The coset filter $(13)$ has width $1/115$; $(115)$ has width $2/243$.
[The evidence](evidence/_index.md) computes the finite interval unions
and replays these cases, including wraparound. The proof supplies the
general obstruction.

The structural ceiling and shadow identities alone cannot establish
map-uniform stopping. At $p=3,q=2$ every positive integer has a legal
residue $0$ or $-1$ modulo two and continues under $\lceil3Y/2\rceil$.
The open input here is additional arithmetic of one positive
$243/128$ source. Neither the failed width import, local complexity
repair nor fixed-filter obstruction settles it.
