---
name: theory/models_computation/L9685_balanced_offset_rational_family/_proof
title: "Proof of L9685"
desc: "Uniform bounds on balanced contiguous products give growing rational minima and exponent totals immediately above the critical line."
tags: []
sources: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# Proof of L9685

***

The two source block maps are

$$
f_B(x)=\frac{27x+31}{32},\qquad
f_G(x)=\frac{2187x+7303}{2048}.
$$

Set $b=\log(32/27)>0$, $g=\log(2187/2048)>0$, and
$K=b+g=\log(81/64)$. The ratio $g/b$ is irrational: a rational
equality would imply $3^{7q+3p}=2^{11q+5p}$ for positive integers
$p,q$. Hence $b/K$ is irrational as well.

For $N\geq1$, take $k=\lfloor Nb/K\rfloor$ copies of $G$ and
$N-k$ copies of $B$. Arrange them so that the first $j$ positions contain
$\lfloor jk/N\rfloor$ copies of $G$. The total logarithmic multiplier is

$$
\ell=kK-Nb\in(-K,0).
$$

The logarithmic multiplier of a prefix of $j$ blocks is

$$
\frac jN\ell+
K\left(\left\lfloor\frac{jk}{N}\right\rfloor-\frac{jk}{N}\right)
\in(-2K,0].
$$

Subtracting two prefix sums, and adding $\ell$ for a wrapped interval,
shows that every cyclic contiguous product of at most $N$ block
multipliers is greater than $e^{-3K}$. This bound is independent of $N$.

At any cut the additive term of the $N$-block composite is a sum of $N$
positive block constants times such contiguous products. The constants are
at least $31/32$. The full multiplier $P=e^\ell$ lies in $(0,1)$,
so its positive rational fixed point is at least

$$
\frac{N(31/32)e^{-3K}}{1-P}>N(31/32)e^{-3K}.
$$

Every intermediate source phase is a positive affine function of its preceding
cut label from one of two fixed finite blocks. Thus the minimum of all source
phases tends to infinity. The denominator $2^E-3^n$ is odd, and every
cyclic numerator is positive and odd; the phases therefore have their stated
exact 2-adic valuations.

At a $B/G$ cut, the outgoing exponent is one and $v_2(x+3)=1$ even for
these rationals with odd denominator. The identities in
[[theory/models_computation/L9684_integer_offset_block_descent/_proof|L9684's block table]]
therefore join the target words through $(x+3)/2$. Target cut labels and
all intermediate target phases tend to infinity too. Eventually every cut
exceeds the table's lower bounds, so its exact affine inequalities give
strict whole-height descent. This invokes the inequalities themselves, not
an integer lower bound applied to rational inputs.

The totals are $n=3N+4k$ and $E=5N+6k$. Thus $n+E$ is even, and

$$
0<E-n\log_2(3)=-\ell/\log 2
<\log_2(81/64)<1.
$$

It follows that $E/n\to\log_2(3)$ from above and that $E$ is the least
integer with $2^E>3^n$. There is no lower positive conductor.
Here $n\geq3$, $E<2n$, and $D\equiv5$ or $7\pmod8$, so $D>1$.
The parity criterion in
[[theory/models_computation/L9683_exceptional_native_order_criteria/_proof|L9683]]
excludes $D\mid2^E-1$. Both canonical exceptional domains are avoided.

A finite exact calibration uses 43 positions, placing $B$ at position $j$
when $\lfloor12(j+1)/43\rfloor>\lfloor12j/43\rfloor$ and $G$
otherwise, for $0\leq j<43$. This has 12 copies of $B$, 31 of $G$,
and $(n,E)=(253,401)$. The exact word, not rounded coordinates, defines
the evidence input. Its source and target minima exceed $14000$ and
$17000$, respectively; its whole maxima lie in $(194397,194398)$ and
$(136533,136534)$. Neither is an ordinary integer cycle.
