---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/growing_return
title: "Growing GE returns and the original-source entry problem"
desc: "Short bridges give actual growing common futures of fixed paid prefixes, including price-one sources; an all-depth constant-block obstruction leaves source-dependent entry or exit forcing open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Growing GE returns and the original-source entry problem

***

The [whole-target sketch](_index.md) requires an actual common future
of one unchanged positive original $n$ and one fixed positive prefix
$m=n\mathbin{\gg}j$. A merger transfers the eventual GE class to that
same cheaper original. This page constructs a conditional merger with
growing output, and identifies the missing supplier without replacing
$n$ by a convenient congruence representative.

## The return once the actual pair reaches its gate

Write $M_0=1101110$, $M_1=1110110$. At actual clocks $t,s$ put
$x=T^t(n)$ and $y=T^s(m)$. If $y=3x+2$ at a GE block boundary,
[[theory/g2_divergence/L9345_growing_paid_ge_return/_index|L9345 merges the pair after four or five steps and makes both values grow after two blocks]].
The local input/output words are $1101/1100$ or $11101/11100$.
After fourteen steps their common value satisfies

$$
16384\bigl(T^{14}(x)-y\bigr)
=9897x+243c_1+128c_2-32768>0,\qquad c_i\in\{251,287\}.
$$

If the input GE tail continues forever, the same fixed output follows
it after this merger, with subsequent GE boundary values increasing.
Its future valuations satisfy $d=v_2(z+1)\le3$, hence its full envelope
$D(z)=\sup_r(3d(T^r(z))-2r)\le9$ at every cut of that infinite tail.
Neither a new payment nor a paused output is used. Reaching the gate
for an arbitrary original remains unproved.

## Two literal bridges from the paid original

For fixed positive odd $u$ and $h\ge1$, set
$n=u2^{h+3}-1$, $m=u2^{h+2}-1$ and $Z=u3^h$.
At their common clock $h$ their states are $8Z-1$ and $4Z-1$.
Two bridge pairs give $Y=3X+2$:

| input bridge | output bridge | domain | $X$ | $Y$ |
| --- | --- | --- | --- | --- |
| $V=111010000$ | 11000111 | $Z\equiv49\pmod{64}$ | $(81Z-1)/64$ | $(243Z+125)/64$ |
| $W=1110110000$ | 110011011 | $Z\equiv69\pmod{128}$ | $(243Z+1)/128$ | $(729Z+259)/128$ |

The bridges may leave an earlier GE episode. The eventual class
permits such finite prehistory; they are not GE extensions of that
earlier episode. The subsequent merger and growing return are inside
a new two-block GE episode.

For $W M_0M_1$, the input residue is 4923943 modulo $2^{24}$,
equivalently $Z\equiv615493\pmod{2^{21}}$.
The input/output return words are
111011000011011101110110 and 11001101111001101110110.
Their merger prefixes of lengths 14/13 have eight odd steps each
and deposits 30329/18445, with $30329+3^8=2(18445)$.
The common return and increase over the gate output are

$$
R=\frac{14348907Z+13098281}{2097152},\qquad
R-Y=\frac{2404971Z+8854825}{2097152}>0.
$$

For $V M_0M_0$, the domain is $Z\equiv754545\pmod{2^{20}}$.
The input/output return words are 11101000011011101101110 and
1100011111001101101110. Their merger prefixes of lengths 13/12
have seven odd steps each and deposits 13747/7967, with
$13747+3^7=2(7967)$. Here

$$
R=\frac{4782969Z+6755479}{1048576},\qquad
R-Y=\frac{801657Z+4707479}{1048576}>0.
$$

## Complete ordinary witnesses

The following two pairs are fixed before any orbit is followed.
Both are replayed through their first 1 and therefore have complete
known futures. The second replay is streamed.

| quantity | $W M_0M_1$ witness | $V M_0M_0$ witness |
| --- | --- | --- |
| input $n$ | $5\,2^{3091}-1$ | $2^{28015}-1$ |
| paid $m$ | $5\,2^{3090}-1$ | $2^{28014}-1$ |
| input/output prices | $(5,3091)/(5,3090)$ | $(1,28015)/(1,28014)$ |
| input/output bit lengths | 3094 / 3093 | 28015 / 28014 |
| gate clocks | 3098 / 3097 | 28021 / 28020 |
| merger clocks | 3102 / 3101 | 28025 / 28024 |
| growing-return clocks | 3112 / 3111 | 28035 / 28034 |
| first original-price loss | 26940 / 26939 | 242213 / 242212 |
| value at that loss | 5 | 31 |
| first state 1 | 26944 / 26943 | 242280 / 242279 |
| odd steps before 1 | 15048 / 15048 | 135186 / 135186 |
| maximum value bit length | 4902 / 4901 | 44404 / 44404 |
| full $D$ at the merger | 6 | 6 |
| maximum future valuation $d$ from merger | 14 | 17 |

The two depth rows are different quantities. The full envelope is
maximized at merger offset zero in both cases; later large valuations
are offset by the term $-2r$.

For the first pair, indexing its complete output shows 3102/3101 is
the first common point at any output clock; its value has 4899 bits.
For the second pair only the first aligned merger is asserted.
The literal original-digit recurrence is replayed through the first
pair's return, and its carries equal the integer states once the
original digits are zero.

The first witness exits the new GE episode at input clock 3112.
Neither witness is an infinite GE source. Their actual future
valuations do not replace the conditional bound on an infinite GE
tail. The exact inputs, words, prices, clocks and depths are
recomputed by the [evidence](evidence/_index.md).

## Every odd part admits some exponents, not every fixed exponent

At $Y=3X+2$, simultaneous actual odd steps preserve the gate and
increase both values. For any fixed positive odd $u$, use $V$ if
$u\equiv1,3\pmod8$, otherwise $W$, and insert
$\ell=\max(0,\operatorname{bitlength}(u)+4-k)$ odd steps, where
$k$ is the bridge length. Append the two GE blocks from the table.
L9345 lifts the resulting finite word by powers of nine and gives:

| $u$ | selected $h$ | inserted odd steps | gate past both bit boundaries |
| ---: | ---: | ---: | ---: |
| 1 | 28012 | 0 | 6 |
| 3 | 28011 | 0 | 4 |
| 5 | 3088 | 0 | 4 |
| 7 | 279661 | 0 | 4 |
| 129 | 539660 | 3 | 1 |
| 173 | 1433198 | 2 | 1 |

Every row fixes $n=u2^{h+3}-1$ and $m=u2^{h+2}-1$, of prices
$(u,h+3)/(u,h+2)$. The large delayed examples are checked by
modular exponentiation and affine word certificates; their full
ordinary orbits are not expanded. Finite equality suffices to prove
their common future by determinism.

For $u=5$, the progression $h=3088+2^{19}k$ preserves the
displayed finite word; for $u=1$ it is $h=28012+2^{18}k$.
The proof gives a progression for every odd part.
These are families of separate fixed originals. They do not permit
changing the exponent of a proposed least-price source, nor prove
that a different constructed original belongs to its eventual class.
Each covered original is excluded from being that class's minimum,
but coverage of an arbitrary minimum is open.

## Fixed histories and native controls

The complete $270271/8445$ histories have no $y=3x+2$ incidence
at any literal input GE cut and any output clock. The complete pair
$61\,2^{6897}-1$ and $61\,2^{6896}-1$ does have the gate at
7603/7602 and merges at 7607/7606. Its next fourteen input
letters are 11011101111000: the second block is outside GE, and
the output is below its gate value after those fourteen steps.
This is a one-block instance of the local gate, not a growing
two-block return. The near cuts 146/65 and 6904/6903 are not gates.

On signed three and native five the new originals begin with
1010101010101010, so their required long odd prehistory fails.
The delay rule changes from $Y'=3X'+2$ to $Y'=3X'+4$.
All four native two-block domains were tested with
$Y=pX+(p+c)/2$; no equality appeared in their first fourteen
steps on those representatives. The signed-three frozen affine
identities fail directly. Cycle controls through 5 and 17 for signed
three and through 3 and 13 for native five are replayed. No
quinary exclusion or transfer of the ternary full-$D$ cutoff is
inferred.

## The strongest tested entry repairs and their limits

**Waiting through constant input blocks fails at aligned clocks.**
[[theory/g2_divergence/L9346_aligned_constant_block_gap/_index|L9346 bounds the actual aligned gap below by 16/3 throughout every constant-M1 episode]].
It uses a rational anchor only to prove inequalities on actual
finite cylinders. L9344 supplies separate ordinary examples with
arbitrarily long such episodes after their last bit. For
$K=4,8,16$, the exponents for $61\,2^{h+3}-1$ are respectively
2558718, 858144744344318 and 46507913958833046917524616579838;
only their finite words are certified.

**Allowing all output clocks has been tested, not ruled out.**
Two smaller constant-block pairs have complete futures:

| original and paid half-prefix | constant-M1 input interval | first common clocks | first-1 clocks |
| --- | --- | --- | --- |
| $61\,2^{257}-1$, $61\,2^{256}-1$ | [254,268] | 427 / 426 | 2265 / 2264 |
| $61\,2^{2817}-1$, $61\,2^{2816}-1$ | [2814,2835] | 24677 / 23362 | 24683 / 23368 |

Their price pairs are $(61,257)/(61,256)$ and
$(61,2817)/(61,2816)$, with bit lengths 263/262 and 2823/2822.
Indexing each complete output gives no merger during the stated
GE interval. The second eventual merger has unequal clock offset.
This is a finite failure of an immediate supplier, not a prohibition
on source-dependent returns.

**Several paid prefixes do not yet supply an invariant.** Starting
at $(\delta,\kappa)=(j,3^j-1)$ for $1\le j\le8$, with $M_1$
first and both GE choices thereafter, twelve-block exact state
tests visit 618,618,824,824,713,713,1160,1160 distinct states
without an origin hit. These tests do not cover every actual point
merger or prove all-depth avoidance.

**A switched-anchor repair lacks its needed trap.** For periodic
input codes 0 and 01, where $0=M_1$, the output rational anchors
have periods 27 and 1144, with 13 and 572 ones; the latter
starts at step 20 at $110098/42665$. Codes 001, 011, 0001
and 0111 have no detected cycle in 10000 steps, with final
numerator bit lengths 26,26,33,35. These caps prove no
nonperiodic control. A useful repair would have to contract the
forced output error while excluding integral outputs for arbitrary
switching. That input is unproved here.

## Exact remaining implication

The source-dependent statement still needed is:
for the unchanged least-price original in the eventual GE class,
force this gate, another actual common future with one paid
prefix at unrestricted clocks, or an exit. The new conditional
return solves the local merger and growth problem. Its finite-word
lift does not solve the entry problem.

The [shadow restrictions](shadow_limits.md) cannot supply entry
from real symbolic behavior alone, and the [minimum tests](minimum.md)
show why forward price retention is weaker than global common-future
minimality. A continuation must use information about that one
original and its complete paid bank; adding finite cylinders or
enlarging a state census does not close the universal quantifier.
The [auxiliary forms](auxiliary_forms.md) record equality and growth
certificates with explicit domains, without importing a nonvanishing
premise.
