---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/gap_surgery
title: "Guarded gap trades and late-cut accounting"
desc: "Literal inverse gap identities, exact original payment, and clock/count restrictions on strict rewrites from late starting cuts."
tags: []
sources: []
created: 2026-10-28T07:40:00Z
updated: 2026-10-31T21:28:12Z
---

# Guarded gap trades and late-cut accounting

***

This is the author proof of
[[theory/g2_divergence/pole_excursions/L8407_gap_surgery_accounting/_index|L8407's gap identities and late-start restriction]].
Use the notation of the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/_index|source-descent sketch]].

## Finite inverse guards

For a word $W$ of length $L$ with $a$ odd letters at positions $i_k$,

$$
C_W=\sum_{k=0}^{a-1}3^{a-1-k}2^{i_k},\qquad
F_W(x)=(3^a x+C_W)/2^L.
$$

An integral inverse of a finite word at a positive endpoint has every
intermediate division integral. Reading the inverse from the end, its first
odd division is forced modulo three by the full numerator, and induction
removes one odd letter at a time. Even inverses multiply by two. Every
integral odd inverse $(2x-1)/3$ of $x>0$ is positive and odd; every even
inverse is positive and even. Thus the final integer criterion gives a
literal positive history, not just a rational affine equality.

Let an actual segment $W[s,u)$ have at least $p=2\cdot3^k$ zeroes in the
gap after its $k$-th odd input, indexed from zero. Deleting $p$ of them
gives a positive inverse word $V$ at the same endpoint, with multiplier
$2^pP_W$. Indeed $2^p\equiv1\pmod{3^{k+1}}$; the values before the gap
agree modulo $3^{k+1}$. Each of the earlier $k+1$ odd inverses consumes
one power of three, and even inverses preserve the remaining congruence.
The last gap is allowed even if the endpoint lies in that gap.

Let $P_{\rm pre}=P_j/P_s$, where $j$ is that odd input, and
$E_{\rm pre}=\sum_{s\le r<j,\ z_r\text{ even}}P_s/P_r$.
Solving the common prefix in the coordinate $x+1$ gives

$$
m+1=2^{-p}(z_s+1)
 -(1-2^{-p})\left(E_{\rm pre}-\frac{2}{3P_{\rm pre}}\right).
$$

To see the constant directly, write the value just before the odd input
as $h$. Shortening the following zero gap scales $3h+1$ by $2^{-p}$,
so the changed odd input is $h'=2^{-p}h-(1-2^{-p})/3$.
Use $h+1=P_{\rm pre}(z_s+1+E_{\rm pre})$ and the same affine prefix for
$h'+1$ to obtain the formula.
If there are $b$ initial zeroes and $k=0$, it reduces to
$m=(z_s-2^b)/4$.
The full completion-price ratio is $P_s/2^p$, so the move is strict
exactly when $P_s<2^p$.

If the original gap has length $g\ge p$, strictness also gives
$P_{j+1+g}<(3/2)^{k+1}$.
This follows from $P_{\rm pre}\le(3/2)^k$ and $2^{-g}\le2^{-p}$.
For increasing $k$ the right-hand side is unbounded; this inequality alone
does not prove a finite horizon.

## Exact multiple-gap equation

Let $V$ have the same odd count as $W$ and length $L-D$, with $D>0$.
If $R=(2^DC_V-C_W)/3^a$ is an integer, every actual positive $W$-source
$x>R$ has the positive companion

$$
m=(x-R)/2^D,\qquad F_V(m)=F_W(x).
$$

Dyadic integrality follows by reducing $3^a x+C_W$ modulo $2^D$.
The ternary condition and the finite inverse argument supply every literal
branch. At original cut $s$, the complete price ratio is $P_s/2^D$.
For zero deletions $\delta_k\ge0$ after the odd inputs, write
$D=\sum_k\delta_k$ and $d_k=\sum_{h<k}\delta_h$. Then

$$
2^DC_V-C_W
=\sum_k3^{a-1-k}2^{i_k}(2^{D-d_k}-1).
$$

Signed changes of gaps also use the exact carry equation; their ternary
guard is not free. At source $703$, cut $70$ has $z_s=15875$ and admits
$W=1100010100000$, $V=110110$, $D=7$, $R=131$, $m=123$.
Both words reach $157$, and
$P_s=26588814358957503287787/1180591620717411303424<128$.
No gap in that original word reaches its individual period $2\cdot3^k$.
Thus individual gap moves do not classify multiple-gap contractions.

## Late-cut accounting

Suppose $n$ diverges. By
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924's finite completion, with $u+1\le\kappa(u)$]],
there are finitely many positive strict merging sources $m$, since
$m+1<\kappa(n)$. For each, every equality $T^L(m)=z_u$ has constants

$$
L=u+d_m,\qquad O_m(L)=A_u-\eta_m.
$$

To prove uniqueness of the offsets, choose one merge. Both ensuing orbits
share their actual future. A second alignment with a different clock offset
would repeat a value of this divergent orbit. Nonrepetition excludes it.
The odd-count offset is then fixed by counting their common intervening
path. The completion comparison used here is
[[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390's exact merging multiplier identity]].

For any rewrite of $W[s,u)$ by a word $V$ from such an $m$ to $z_u$,

$$
|V|-|W[s,u)|=s+d_m,\qquad
O(V)-O(W[s,u))=A_s-\eta_m.
$$

Since both $s$ and $A_s$ tend to infinity, a fixed bound on either added
length or added odd count allows only finitely many starting cuts $s$.
This covers arbitrary shortenings, same-weight gap trades, and
odd-deletion-only moves, even with unbounded savings. Equal-price
smaller-source competitors may also be included: they have the same
finite cap. No effective horizon is supplied without knowing the merges.

For the single-gap family the remaining finite set of $s$ satisfies
$\kappa(m)=\kappa(n)P_s/2^{2\cdot3^k}\ge2$.
Thus $k$ is bounded as well, and there are finitely many distinct gap
locations. Appending a common future gives arbitrarily late endpoint
representations of the same move; it does not give a new location.

The restriction concerns moving starting cuts and a common endpoint.
It neither excludes one early-source repair with an unbounded endpoint nor
applies to transplanting a future word to a different earlier target.
For the convergent example $T^3(27)=31$, the aligned pre-cycle histories
have offsets $d=3$, $\eta=-2$. A replacement there needs $s+3$ extra
letters and $A_s+2$ extra odd inputs; even the initial cut is outside a
shortening-only family. These example offsets are for that alignment,
not all repeated endpoints of the eventual cycle.

## Controls and standing

For $5x+1$ the modular gap identity uses $4\cdot5^k$ zeroes, and the
clock/count argument is conditional on a finite completion cap.
For $3x-1$, positive cycles defeat both nonrepetition and the positive
completion lower bound. The identities transport, but supply no occurrence.
All results are author-recorded; the finite identities and ordinary
examples are checked by the linked evidence packet.
