---
name: theory/g2_divergence/L11823_formal_completion_countermodels/_proof
title: "Formal limits of two-completion tracking arguments \u2014 proof"
desc: "Expanding bounded-run formal tapes can satisfy both half-affine completion identities with persistent mismatches; another bounded-run tape has a growing multiplier but divergent normalized carry and reciprocal sum."
tags: []
sources: []
created: "2026-10-29T17:08:00Z"
updated: 2026-10-29T17:19:01Z
---

# Formal limits of two-completion tracking arguments — proof

***

Let $h_c(x)=(x-c)/2$. For an identity parse at a boundary $t$,
the two prefix words have the same odd count $O_t$. Write their carries
as $C_t,C'_t$ and $\Lambda_t=3^{O_t}/2^t$. Direct composition gives
$$
2C'_t=C_t+3^{O_t}c_0-2^t c_t,\qquad
\frac{2C'_t}{3^{O_t}}=\frac{C_t}{3^{O_t}}+c_0-\frac{c_t}{\Lambda_t}.
\tag{1}
$$
In the two-adic topology $-C_t/3^{O_t}$ and $-C'_t/3^{O_t}$ tend
to the coded values $n,m$: extending a word only changes this value
by a multiple of $2^t$. Equation (1) yields $2m=n-c_0$.
If the real normalized carries converge and bounded $c_t$ is divided
by $\Lambda_t\to\infty$, the same equation gives
$2\kappa'=\kappa+c_0$. These are two limits of one rational identity,
not two independently supplied restrictions on a positive integer.

For a simple exact example, the offset-thirteen block `101` to `011`
has $(L,A,C,C')=(3,2,7,10)$ and multiplier $9/8$.
Its repeated tapes have real normalized carry limits $7,10$ and
mismatch density $2/3$. Their two-adic values are the literal negative
cycle points $-7,-10$. This example alone says nothing about positive
ordinary divergent sources.

Nonperiodicity does not repair the symbolic implication. At offset
five use the blocks
$$
A:\ 110\longmapsto110,\qquad
B:\ 11001110110\longmapsto11101110010.
$$
Their data are $(L,A_u,C,C')=(3,2,5,5)$ and
$(11,7,5231,2963)$. Both satisfy
$2C'=C+5(3^{A_u}-2^L)$. Their multipliers are $9/8$ and $2187/2048$,
both greater than one. Each input and output odd run is at most three,
including across boundaries, since both blocks end in zero.
Block $B$ differs at exactly two positions.

Concatenate superblocks $AB$ or $BB$ arbitrarily, using the paired
outputs. Each superblock has length at most 22 and contains a $B$,
so mismatch lower density is at least $1/11$. Odd lower density is
at least $7/11>\log_3 2$; the strict inequality follows from
$3^7=2187>2048=2^{11}$. The uniform block expansion makes normalized
carry increments a bounded geometric sum, so both real limits exist
and satisfy (1). These input tapes are uncountably many and distinct:
at the first differing superblock the two alternatives start `1101`
and `1100`. Since eventually periodic tapes are countable, some of
these examples are not eventually periodic.

Instead concatenate $BA^{2^k}$ for $k=0,1,2,\ldots$. There are
infinitely many $B$ blocks, but only $O(\log t)$ before clock $t$.
Thus disagreements occur infinitely often with density zero. The same
bounded-run and completion conclusions hold. Density-one agreement
does not supply eventual equality of tapes.

For the separate critical example, define $A_t$ as in the statement.
The thresholds grow by $2(t+4)/(t+3)$, strictly between one and three,
so $A_{t+1}-A_t\in\{0,1\}$ and $A_0=0$. Minimality gives
$$\frac{t+3}{3}\le\Lambda_t<t+3. \tag{2}$$
Two consecutive zero bits would give multiplier ratio $1/4$,
whereas (2) makes it greater than $1/3$. Six consecutive ones
would give ratio $(3/2)^6>9$, whereas (2) makes it less than or
equal to nine. The stated run bounds follow, and
$A_t/t\to\log_3 2$.

Writing $b_i=A_{i+1}-A_i$, the normalized carry is
$$
\kappa_t=\frac{C_t}{3^{A_t}}
       =\sum_{i<t,\ b_i=1}\frac1{3\Lambda_i}. \tag{3}
$$
Each summand lies between $1/[3(i+3)]$ and $1/(i+3)$.
At least one bit in each pair is one, so (3) is $\Theta(\log t)$.
For any fixed positive real start $x$, its formal trajectory is
$x_t=\Lambda_t(x+\kappa_t)=\Theta(t\log t)$. Its reciprocal sum
diverges by comparison with $\sum 1/(t\log t)$.

All the tapes just used have uniformly bounded odd runs. They have
formal H2 in the following exact sense. If the maximum run length
that recurs infinitely often is $d_*$, pass beyond every larger run.
At each later occurrence of length $d_*$ the full envelope
$\sup_{h\ge0}(3r_{t+h}-2h)$ equals $3d_*$. Such checkpoints are
cofinal. This is a statement about complete formal tapes, not about
the parity sequence of a fixed positive integer. In particular the
formal real growth and reciprocal divergence do not construct an
ordinary counterexample to any positive-three orbit theorem.
