---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/minimum_information
title: "Global minimum information and literal-prefix ancestry"
desc: "Local price reductions leave genuine constraints from ancestors of later states; a fixed long-ancestor example and the complete 270271/8445 histories locate the missing original-prefix restart."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Global minimum information and literal-prefix ancestry

***

This is an author-recorded part of the [paid common-future sketch](_index.md).
Let $E$ be the positive originals eventually following the GE blocks
$1101110,1110110$, and order sources by
$\pi(n)=(\operatorname{oddpart}(n+1),v_2(n+1))$.
A minimum over $E$, if one exists, compares with every positive source
sharing any later state. Finite forward price retention and a few
original-cut predecessors do not establish that global property.

## Necessary reductions do not exhaust the inverse tree

If $z+1=2^a3^b v$ with $\gcd(v,6)=1$, repeated application of the
positive odd predecessor $(2z-1)/3$ gives

$$
p+1=2^{a+b}v,\qquad T^b(p)=z,\qquad \pi(p)=(v,a+b).
$$

Every step is integral and positive because its current state plus one
is divisible by three. Consequently a common-future minimum cannot
have an odd price part divisible by three.
[[theory/g2_divergence/L9348_common_future_minimum_conditions/_index|L9348 adds the depth-one exclusion and the source-pair residue]].
For a class not containing 1, its minimum must satisfy

$$
n=u2^e-1,\qquad e\ge2,\qquad 3\nmid u,
\qquad 3^{e-1}u\equiv1\pmod4.
$$

These are necessary only. In a GE block, writing $X=x+1$ gives
$128X'=243X+c_b-115$, with $c_b-115\in\{172,136\}$.
Thus the next boundary state is 1 modulo 3 and has no immediate odd
predecessor. This says nothing about longer prehistories. Even removal
within a block need not return to its boundary: in the block beginning
at 91, removing the three factor of $155+1$ returns 103.

## An exact longer ancestor

Given a positive state $y$ and $r\ge1$, suppose
$b=v_3(2^r y+1)\ge1$, and put

$$
v=\frac{2^r y+1}{3^b},\qquad z=2^b v-1.
$$

The odd number $v$ makes $z$ a positive ordinary integer with literal
word $1^b0^r$ to $y$. A global minimum $n$ must therefore satisfy
$\pi(z)\ge\pi(n)$ for every such ancestor of every $y=T^t(n)$.
These are actual additional inequalities, not free parity choices.

One fixed example has $b=64$, $r=85$ and

$$
\begin{aligned}
v&=1180774547410163522487041,\\
n&=55205373138683756998368705703,\\
z&=21781445884825511946645175928262925280608255,\\
y&=104803950567969944926590589735.
\end{aligned}
$$

It satisfies $T^7(n)=T^{149}(z)=y$, with input words $1110110$ and
$1^{64}0^{85}$ respectively; $y$ also begins $1110110$. The prices are

$$
\pi(n)=(6900671642335469624796088213,3),\qquad
\pi(z)=(1180774547410163522487041,64)<\pi(n).
$$

The source $n$ satisfies all the displayed local restrictions, and
$y\equiv1\pmod3$ has no immediate odd predecessor. Yet it has this
longer cheaper ancestor. Thus local restrictions cannot be substituted
for comparisons against the full common-future class. The example is
not in infinite $E$: the unchanged $n,z$ reach 1 at clocks 530,672.
Also $z>n$, so it is not an original prefix and cannot be substituted
for the paid output in the fixed-prefix argument.

The exact construction is
$v=(1+39\cdot2^{85})3^{-64}\pmod{2^{92}}$,
$y=(3^{64}v-1)/2^{85}$ and $n=(128y-251)/243$.
The [evidence](evidence/_index.md) replays both complete histories,
the fixed half-prefix of $n$, and the native controls. This short GE
entry is before the input's bit boundary; it is not a post-bit return.

## Enforcing the same prefix removes the free inverse parameter

If the output is fixed as $m=u_m2^{e_m}-1$, its initial maximal odd run
has length $e_m$, and the following maximal even run has length
$v_2(3^{e_m}u_m-1)$. An inverse formula cannot freely change these
parameters while retaining that original.

For the fixed required pair $270271/8445$, this output word is $100$,
with states $8445,12668,6334,3167$. None occurs anywhere on the input's
complete future. Nevertheless the two originals meet at 20 at clocks
250/104, with the actual output edge $13\to20$. An initial single-run
search therefore misses even this existing merger.

For the conditional price-one case $n=2^e-1$, every cheaper positive
source is already a literal prefix $2^b-1$, $1\le b<e$. Every endpoint
of its initial odd run and following halvings is at most $3^{e-1}-1$.
For example $n=31$ reaches the GE entry 91 while every such cheaper
single-run endpoint is at most 80. This is a bound on that mechanism,
not on complete prefix futures or on arbitrary ancestors.

Restarting the inverse calculation at a later actual state of the
same prefix is legal, but requires the very output clock still missing
from the supplier. Two explicitly pruned inverse-tree tests on the
18-block fixtures in [the minimum tests](minimum.md) use depth at most
24 and values at most eight times the joining state. Each visits 962
states from the same tail; failure there is neither an exhaustive
inverse-tree theorem nor independent evidence from two different tails.

## Remaining implication and controls

The open link is a reason that an unchanged minimum has an actual paid
common future at unrestricted clocks, or exits GE. Long ancestry
exposes real minimum information but its construction selects a new
original. Enforcing one fixed prefix leaves the source-dependent
restart unproved. Neither conclusion is a no-supplier theorem.

The positive-three identity $T(2m+1)=3m+2$ used by the local reduction
becomes $3m+1$ on signed three and $5m+3$ on native five. The displayed
long-ancestor endpoint equality fails on both controls at the same
clocks. All originals here are positive integers followed unchanged;
no two-adic limiting source or class-density assertion is used.
