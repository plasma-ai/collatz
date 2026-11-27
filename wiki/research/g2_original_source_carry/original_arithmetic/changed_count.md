---
name: research/g2_original_source_carry/original_arithmetic/changed_count
title: Changed-count continuation of the paid 2187 graph
desc: Exact original-bank transport after halving the paid graph, finite guarded trees, an
  invariant cone and the independent full-depth gap.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# Changed-count continuation of the paid 2187 graph

***

For

$$
U=(11110111000,11110110100),\quad
V=(11101110001,11011101010),
$$

[[theory/g2_divergence/L4932_binary_2187_original_minimum_exclusion/_index|L4932]]
gives the original paid graph $H(Z)=(Z-752)/32$. A whole positive
$U$ path maps to a divergent whole $V$ path with complete $D\le12$.
This excludes a global $J_9$ minimum in $U$, not every ordinary
$U$ realizer, since $V$ leaves the alphabet.

At a $U_0$ entrance $H$ has depth three, and at a $U_1$ entrance
depth two. Freeze the positive originals
$M_j=H(Z)/2^j$, $0\le j\le d(H(Z)-1)$. Each actual halving
divides $J_9$ by two, so all are originally paid. No later endpoint
is substituted for an original.

## Complete affine transport

At synchronous block cuts retain $Y=aX+b$. If the actual source
block has odd count $o$ and deposit $c_{\rm out}$, and the input
deposit is $c_{\rm in}\in\{2224,2352\}$, then

$$
a'=a\,3^{o-7},\qquad
b'=\frac{3^o b+c_{\rm out}-a'c_{\rm in}}{2048}.
$$

The starting pair is $(2^{-(5+j)},-752\,2^{-(5+j)})$.
The binary denominators stay at most $2^{5+j}$ and the complete
odd denominator is retained. Two input labels specify a binary
cylinder modulo $2048^2$. Throughout that cylinder the source
precision exceeds the eleven bits needed for its next block.
Evaluating the affine state at its residue, with odd-denominator
rational arithmetic, reads the forced word only. It does not replace
the positive source. Ternary integrality comes from the exact input
history and the initially integral $M_j$; actual replays check both
coordinates, gain and integer values independently.

## A scoped invariant cone

Put $X_*=-2352/139$. Both input maps satisfy $F_{U_i}(X_*)\le X_*$.
The region $a>0$, $b\ge(2352/139)a$ is invariant. To see this,
set $R=b+aX_*\ge0$ and transport one actual output word:

$$
R'=F_{\rm out}(R)+a'[X_*-F_{U_i}(X_*)]\ge0.
$$

The branch maps in shifted positive-ternary coordinates have
nonnegative constants. For an exact affine-state cycle of $k>0$
blocks, slope return would force total output gain
$(2187/2048)^k>1$. Its odd count is $7k$, so it has $4k$ even
steps and strictly positive total affine deposit. The preceding
formula then gives $R_{\rm final}>R_{\rm initial}$, a contradiction.
This excludes exact affine-state cycles in the cone.

All native phases of $X_*$ under $U$ and of $H(X_*)$ under $V$
are strictly negative, whereas the source reference remains
nonnegative after cone entry. Thus an absorbed state cannot give
a uniform affine join to either target, even at unequal clocks.
This excludes equality of affine functions; a literal equality at
an individual positive integer is a different question.

## Exact finite tree and same-source replay

The guarded tree through fourteen input blocks is exhaustive with
cone pruning. The returned state is compared to its own initial graph.
For a uniform join, slope equality forces target-minus-source clock
offset $5+j$ to the input, or $j$ to paid $H$. All intermediate
source phases and those forced offsets are checked.

| Initial label | $j$ | outside cone after 14 blocks | absorbed prefixes | exact returns | uniform joins |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 136 | 40 | 0 | 0 |
| 0 | 2 | 136 | 40 | 0 | 0 |
| 0 | 3 | 4084 | 13 | 0 | 0 |
| 1 | 1 | 2046 | 8 | 0 | 0 |
| 1 | 2 | 2046 | 8 | 0 | 0 |

The remaining branches are live. No fixed state box, individual
integer join, later entry or nonrecurrent completion theorem is
classified by this finite search.

Four unchanged positive native-three-divisible inputs realize
$0^{24}$, $1^{24}$, $(01)^{12}$ and $(001011010111)^2$.
They are the positive canonical residues with the additional
$Z\equiv1\pmod3$ guard, using the least nonnegative CRT lift.
The resulting fifteen original sources are followed for twenty-three
block cuts each. All 345 records retain actual gain, both coordinates,
signed carry, odd-count defect, relative deposits and complete $D$.
The $D$ values range from zero to 738. The terminal defects are:

| Input code | defects in increasing $j$, including $j=0$ |
| --- | --- |
| $0^{24}$ | $0,7,8,90$ |
| $1^{24}$ | $0,-25,-24$ |
| $(01)^{12}$ | $0,-32,-31,-38$ |
| $(001011010111)^2$ | $0,-38,-37,-32$ |

[[theory/g2_divergence/L11551_paid_mersenne_depth_family/_index|L11551]]
gives an exact all-length explanation of large initial depth: an
eighth original of paid $H$ takes two even steps to a Mersenne value,
has relative deposit $3/M$, and complete original depth $3L-4$.
Seven inputs are actual pd completions with long finite price floors
and later convergence. They transfer no divergence.

[[theory/g2_divergence/L11552_binary_language_tail_separation/_index|L11552]]
separately excludes a literal common future between positive whole
$U$ and whole $V$ orbits. This removes return of paid $H$ itself
to the input language; it does not remove other bank members or
the global-minimum contradiction already supplied by L4932.

The missing input remains a same-original all-time credit or actual
joining theorem, with full primitive cancellation and original guards.
Same-member cofinal complete depth remains independent.
