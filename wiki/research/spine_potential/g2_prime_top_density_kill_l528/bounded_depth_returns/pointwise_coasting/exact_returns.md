---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/exact_returns
title: "Branching exact returns and the ordinary-source restriction"
desc: "An explicit finite paired palette supports formal polynomial coasting and every finite positive minimum lift, while forced original bits prevent ordinary infinite realization."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Branching exact returns and the ordinary-source restriction

***

**Standing.** Author-recorded arguments and exact finite controls. No
ordinary divergent orbit or ordinary coasting exclusion is constructed.
This tests the proposed rigidity of the prescribed half-source row in
[canonical carries](canonical_carries.md). The missing input is ordinary
infinite realization, even when the formal coefficients stay in one finite
palette. The [evidence entry point](evidence/_index.md) checks all literal
word identities and the finite instances below.

## Two return words in one finite palette

For $y=Ax+B$, with $A$ an odd 2-adic unit, the normalized ternary
successor on input bit $e$ is

$$
\delta=(e+B)\bmod2,\qquad A'=3^{\delta-e}A,\qquad
B'=\frac{3^\delta B+\delta-eA'}2. \tag{1}
$$

After the first input odd step the original half-source row is
$(A,B)=(1/3,-2/3)$. The entrance input $01000000011$, with output
$00011101000$, reaches $(1,-1)$. At this row there are two returns:

| block | input word | output word | input branch map |
| --- | --- | --- | --- |
| $A$ | $01$ | $10$ | $(3z+2)/4$ |
| $B$ | $1111111111101000000011$ | $0111111111100011101000$ | $(4782969z+10007417)/4194304$ |

For each block the output map satisfies $G(z-1)=F(z)-1$ identically.
Their multipliers are $3/4$ and $4782969/4194304>1$. Every state in
the entrance and these two loops belongs to the twelve-pair set

$$
\begin{gathered}
(1/9,-2/9),(1/9,-1/9),\quad
(1/3,-2/3),(1/3,-1/3),(1/3,1/3),\\
(1,-1),(1,1),\quad (3,-1),(3,1),(3,2),\quad(9,1),(9,2).
\end{gathered}
$$

The initial map $(1/2,-1/2)$ makes thirteen pairs in total. The row
$(1/3,-2/3)$ has an input-one self-loop, so an initial odd run does
not enlarge the set. The first input letters of $A,B$ differ; arbitrary
nonperiodic concatenations therefore give branching paths. Finite exact
coefficient recurrence alone does not force an eventually periodic word.
It does not assert that the compatible 2-adic source is an ordinary integer.

The periodic $B$ path gives disjoint rational cycles from

$$
x=-\frac{1429631}{84095},\qquad
y=-\frac{1513726}{84095}=x-1.
$$

All 22 prescribed parities are legal in $\mathbb Z_2$ and the two
cycle sets are disjoint. Prepending one input odd step and the entrance
gives the original pair

$$
n=-\frac{77674481}{84095},\qquad
m=-\frac{38879288}{84095}=\frac{n-1}2.
$$

Both completions are zero: the values are bounded and the period
multiplier exceeds one. This refutes a merger assertion that drops
positive-completion and positive-integer hypotheses, not the ordinary
positive-completion assertion.

## A formal positive polynomial controller

Start with input $1^{16}$ followed by the entrance, and output $1^{15}$
followed by its paired entrance. These are prescribed real branches from
any fixed $n>1$, $m=(n-1)/2$; they need not be integer orbits.
Append 512 copies of $B$. At later block boundaries $t$, with
$P(t)=3^{O(t)}/2^t$, append $B$ if $P(t)<(t+1)^4$ and $A$ otherwise.
At the first boundary at or after each $2^i$, $i\ge14$, override this
choice by the original-bit rule below.

Here are explicit estimates for the infinite rule. The startup ends at
$t=11291$ with $1<P(t)/(t+1)^4<2^{128}$. At most 512 $A$ blocks
enter the usual band before the first forced cut: each decreases the
ratio by a factor below $3/4$, and $(3/4)^{512}2^{128}<1$.
For $t\ge1024$, exact rational comparisons give

$$
\frac{3/4}{(1+2/(t+1))^4}>\frac{37}{50},\qquad
\frac{4782969/4194304}{(1+22/(t+1))^4}>\frac{26}{25},\qquad
\frac{4782969}{4194304}<\frac{23}{20}.
$$

Thus the free controller preserves the ratio band $[0.74,1.15]$ once
entered. One forced block puts the ratio in $[0.55,1.32]$; the lower
bound uses the exact stronger inequality
$(37/50)(3/4)/(1+2/1025)^4>11/20$.
Sixteen free expanding blocks recover from the lower edge, since
$(11/20)(26/25)^{16}>1$; contraction from the upper edge takes at
most one block to reenter the band. Including the forced block, recovery
takes at most 374 letters, much less than the separation of forced cuts.
Hence $1/2\le P(t)/(t+1)^4\le2$ at all sufficiently late boundaries.
Within a block there are at most 22 letters, each with multiplier between
$1/2$ and $3/2$. Loose bounds valid at all sufficiently late times are

$$
2^{-30}(t+1)^4\le P(t)\le2^{14}(t+1)^4. \tag{2}
$$

Every prescribed real state remains positive. In the shifted coordinate
$X=x+1$, odd steps multiply by $3/2$, while even steps add a positive
deposit to $H=X/P$: specifically $H$ increases by $1/P(t)$ at an even
step and stays fixed at an odd step. Equation (2) makes these deposits
summable. Thus the formal completion $K_n$ is positive and finite.
The output satisfies $P_y(t-1)=2A_tP_x(t)$, with $A_t$ in the displayed
finite set, so it too has a positive finite completion. The bounded
intercept identity gives $K_m=K_n/2$. The real branch values therefore
grow polynomially.

After startup the formal input odd runs have length at most 13 and the
output runs at most 10. These are symbolic run bounds, not valuations
of a nonintegral state. They give the formal analogue of bounded depth;
the tape is not word-complete. No word-complete exact-transport rigidity
theorem is contradicted.

Every finite prefix, extended through the next required zeros, has
positive ordinary lifts with original depth 16. During the initial odd
run, $2^{16-d_t}P(t)=3^t$. Later $d_t\le13$ and $P(t)\ge1$.
For this last bound, the entrance's least multiplier after the initial
run is $3^{17}/2^{25}>1$; the least $B$ prefix multiplier is
$3^{12}/2^{20}$, whose product with the entrance endpoint
$3^{19}/2^{27}$ exceeds one. The expanding startup and the controlled
band keep later products above one, including the letters inside blocks.
The nonnegative shifted deposits now give

$$
u(x_t)\ge2^{16-d_t}P(t)u(n)\ge u(n),
$$

with strictness away from time zero where needed. These finite lifts
have no smaller forward $(u,d)$ order over the specified prefix. The
lift may depend on its length; this supplies no ordinary infinite source.

## Exactly where ordinary realization fails

For a parity prefix of length $t$, let $r_t\in[0,2^t)$ be its least
source residue and $z_t$ the branch endpoint from $r_t$. Then
$2^tz_t=3^{O_t}r_t+C_t$. Prescribing its next bit $e_t$ gives

$$
\begin{aligned}
\epsilon_t&=(e_t-z_t)\bmod2,\\
r_{t+1}&=r_t+\epsilon_t2^t,\\
z_{t+1}&=\bigl[3^{e_t}(z_t+\epsilon_t3^{O_t})+e_t\bigr]/2.
\end{aligned} \tag{3}
$$

For one positive integer $n$, $r_t=n$ and $\epsilon_t=0$ after
$t\ge\operatorname{bitlength}(n)$. Conversely, eventual zero increments
make the residues stabilize to one nonnegative ordinary source.

At each forced boundary choose the block whose first input bit is
opposite $z_t\bmod2$. Such a choice always exists because $A,B$ start
with different bits. Equation (3) gives $\epsilon_t=1$, permanently
fixing that source bit. Infinitely many forced boundaries thus make the
compatible 2-adic source nonordinary, without disturbing (2). The finite
check reaches 70007 letters, including forced source ones at
16385, 32771 and 65539. The rule, not that sample, proves infinitely
many nonzero bits.

Removing the overrides does not give an ordinary construction. At an
actual integer boundary, its parity allows at most one of $A,B$ even
at the first letter; the remaining block imposes further congruences.
The growth controller loses its freedom. A theorem forcing or excluding
survival of one fixed integer under all these conditions is still open.
The [repetition and finite-viability tests](repeated_word_bridges.md)
address that exact missing input.

There is a fixed positive ordinary control after both last bits. The least
source for $1^{16}$, the entrance, and one $B$ is

$$
n=24243964936191,\qquad m=12121982468095.
$$

Their bit lengths are 45 and 44, but at $(t,s)=(49,48)$ they reach
$x=239406129505223$, $y=x-1$. No smaller input order occurs through
$t=49$. The full envelopes are $D(x)=9$, $D(y)=4$, certified using
[[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336's finite full-depth cutoff]].
Thus immediate exit from a nonidentity canonical row after the last
source bit is false even with finite forward minimality. Eventual exit
for a hypothetical divergent global minimum is not decided.

## Cousin controls and consequence

Signed reflection changes $(A,B)$ to $(A,-B)$ and turns the two rational
$B$ cycles into disjoint positive rational cycles, still with zero
completion. For positive five the row $y=x-1$ has paired return blocks
$001/100$ and $10/01$, with multipliers $5/8$ and $5/4$.
The source-bit identity (3) also holds with the corresponding odd
multiplier and additive sign.

These controls do not supply a positive-three exclusion. The original
prefix price and the ternary full-depth cutoff remain available, but
neither proves ordinary recurrence or an ordinary coasting contradiction.
The formal construction isolates the last-bit obligation rather than
answering it. A finite palette, polynomial multipliers, positive formal
completion and all finite minimum lifts cannot by themselves fill that gap.
