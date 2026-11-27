---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/content_bounds_and_exceptions
title: Numerical content bounds and composite formal exceptions
desc: |
  Corrected integer channel identity, the conditional two-block bound, composite exceptions, and the scope of the generic barrier.
tags: []
sources: []
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T14:51:00Z
---

# Numerical content bounds and composite formal exceptions

***

Use $z=x+1$, $F_1(z)=3z/2$, $F_0(z)=(z+1)/2$ and
$F_w(z)=(a_wz+E_w)/b_w$, with $a_w=3^{O_w}$ and $b_w=2^{|w|}$.
At prefix $t$, write $P_t=a_t/b_t$, $R_t=E_t/b_t$ and $Y_t=P_t+R_t$.
For $t<s$, $O_w\ge1$, the raw pair is

\[
(A_0,B_0)=((a_w-b_w)a_t,(a_w-b_w)E_t+b_tE_w),
\qquad A_0z_0+B_0=2^s(z_s-z_t).
\]

Its full gcd is $G=g_w3^c$, where $g_w=\gcd(a_w-b_w,E_w)$
is prime to six. On one actual integer history,
$c=\min(O_t,v_3(z_s-z_t))$. With nonzero difference $\delta$,
$v=v_2(\delta)$ and exact precision $M=s+v$, its height and surplus are

\[
h=\frac{2^sK}{g_w3^c},\qquad
K=|P_s-P_t|+|R_s-R_t|,\qquad
S=v+c\log_2 3+\log_2g_w-\log_2K. \tag{1}
\]

These are the complete original-prefix quantities supplied by
[[theory/g2_divergence/L4000_complete_seed_pullback/_index|L4000's pullback]]
and the [signed-height calculation](height_and_failures.md).

## The exact integer channel

The divisor $2^vg_w3^c$ divides $\delta$. Consequently

\[
m=\frac{|\delta|}{2^vg_w3^c}\in\mathbb Z_{>0},\qquad
S=\log_2\frac{|A_0z_0+B_0|}{|A_0|+|B_0|}-\log_2m
\le\log_2z_0-\log_2m. \tag{2}
\]

The cofactor $m$ is odd, but need not be prime to three:
$z_0=6$, $w=1$, $z_1=9$ gives $g=1,c=v=0,m=3$ and $S=1$.
In general $v_3(m)=\max(v_3(\delta)-O_t,0)$; the cap in $c$ matters.

Another necessary scope distinction is $g_w<3^{|w|}$, valid in
general, versus $g_w<3^{O_w}$, valid when $a_w>b_w$. For the
contracting word $100100$, $(a,b,E,g)=(9,64,66,11)$, so the latter
inequality fails. Neither correction changes the exact pullback.

## Fixed two-block specialization, conditional on a source theorem

Fix words $u,v$ containing ones, with distinct primitive cycle points
and $O_u|v|\ne O_v|u|$. Write
$(k_u,n_u)=((a_u-b_u)/g_u,E_u/g_u)$ and similarly for $v$.
Their nonzero determinant $D=k_un_v-n_uk_v$ is fixed by taking powers.
[[theory/g2_divergence/L4300_exact_concatenation_content/_index|L4300's exact concatenation identity]]
therefore gives

\[
g(u^iv^j)\le |D|\gcd(a_u^i-b_u^i,a_v^j-b_v^j). \tag{3}
\]

The two-variable gcd theorem, as stated in
[[../library/levin_2019_gcd_vojta_blowups/_index|Levin's Definition 1.4 and Theorem 1.5]],
applied to the fixed polynomials $x-1,y-1$ at the rational
$\{2,3\}$-units $(\lambda_u^i,\lambda_v^j)$, would yield

\[
\log g(u^iv^j)
\le\epsilon\max(ih(\lambda_u),jh(\lambda_v))+C_\epsilon
\quad(i,j\ge1). \tag{4}
\]

Here $h$ is absolute logarithmic rational height. Outside primes two
and three, the generalized gcd agrees with the integer gcd in (3);
the omitted local terms are nonnegative. The slopes make the two
multipliers multiplicatively independent. A proper exceptional translate
has a relation $\lambda_u^{pi}\lambda_v^{qj}=c$. If $pq\ne0$,
comparison of the prime-two and prime-three exponents fixes both
$i,j$. If one coefficient is zero, one exponent is fixed and the
ordinary gcd is bounded by that fixed multiplier difference. Thus
finitely many translates contribute only a constant in (4).

This is a **conditional specialization**: the cited source's standing
is claims checked, proof unverified, and its proof is not reconstructed
here. No unconditional result on this page or L4304--L4307 consumes
(4). For more blocks, the analogous theorem only gives a bound off
proper exponent cosets; those exceptions cannot be omitted.

## A composite formal exception and its repair

Let $u=110$, $v=1110$, $W_m=u^mv^m$. Although their slopes differ,
the four-run word $W_m^2$ has

\[
(A_{W_m^2},E_{W_m^2})=(3^{5m}+2^{7m})(A_{W_m},E_{W_m}),
\quad g(W_m^2)=(3^{5m}+2^{7m})g(W_m). \tag{5}
\]

Its formal factor before specialization is $X^{5m}+Y^{7m}$.
The exception lies in the exponent coset $m_1=m_3,m_2=m_4$.
At $m=1$, $(a,b,E)=(243,128,172)$, $g(W)=1$ and $g(W^2)=371$.
Thus bounded alternation of distinct elementary slopes does not imply
subexponential content. This does not refute the two-block statement (4).

At any fixed original prefix, the primitive forms for $W$ and $W^2$
are identical. If the continuation begins $WW0$, the $W$-form has
forward contact $|W|$ and the $W^2$-form has contact zero; both have
exact precision $t+2|W|$. The factor in (5) moves a known repetition
from precision into content, without making another independent form.

The positive fixed shadows of $u,v$ are $4,8/11$. Composition gives
$E_W\le4(a_W-b_W)$. Complete pullback and division by at least
$g(W)$ give

\[
h\le\frac{2^ta_W(Y_t+4)}{g(W)},\qquad
S\ge(14-5\log_2 3)m-\log_2(Y_t+4)+\log_2g(W). \tag{6}
\]

This is useful if sufficiently long squares actually occur. The exact
tests at prefix $1110110$ and $m=1,2,4,8,16,32$ retain identical
primitive pairs, nonzero first mismatch and the complete height bound.
Each finite test has its own positive lift; they are not one integer orbit.

Formal H2 does not force these squares. The aperiodic tape
$\prod_{j=2}^{\infty}vu^j$ has depths at most three, pd block starts,
exponential affine growth and a finite reciprocal sum. It omits every
$W_m^2$: $m\ge2$ would require consecutive $v$ blocks; $m=1$
would require $vuv$. This refutes only that formal occurrence input.
Other forms, more general exceptional cosets, and integer-conditioned
occurrence remain open.

## The all-window probabilistic boundary

[[theory/g2_divergence/L4304_random_word_content_tail/_index|Suffix injectivity]]
proves exponential content tails without an external gcd theorem.
[[theory/g2_divergence/L4305_generic_pair_surplus_barrier/_index|The complete generic theorem]]
then gives $\max_{t<s}S(t,s)/s\to-\gamma$ on positive-drift
Bernoulli tapes, even though they have formal H2 and reciprocal summability.
This rules out a pair supplier based on those formal hypotheses alone.
It neither controls a specified integer tape nor excludes general
linear combinations or other form families.

No universal linear-in-$s$ contact threshold follows from H2. In
[[theory/g2_divergence/L4302_neutral_tail_arithmetic_supplier/_index|the neutral-tail supplier]],
$c=O_t$, $v=0$, and $s-t\ge2\cdot3^{O_t-1}$, while this
three-primary division alone gives $S>t-12$. Its contact is sublinear
in the distant right endpoint and still pays the true height cost.
The appropriate obligation is (1), with its actual $K$, not a
positive-rate surrogate. The tape is irrational two-adic; it is not
an integer counterexample.
