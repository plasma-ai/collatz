---
name: theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark/_proof
desc: |
  For positive variance use independence of affine sections.
  At variance zero the deviations from the mean lie on finitely
  many geometric progressions of ratio two. Distinct translates
  of their union intersect only finitely often.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T10:04:08Z
---

# theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark/_proof

***

For [[theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark/_index|L14565]]
we first pass from a differential equation to a relation
between shifts. The proof then treats the two variance cases
using L14562 and the first visits in L14134.

## From a constant tail to an equation

An eventually constant sequence has rational generating
series $P(z)/Q(z)$ with $Q\ne0$. Multiply by $Q$ and
differentiate more than $\deg P$ times to annihilate the
polynomial. For the zero series multiplication by one
suffices. The operator is nonzero since its leading coefficient
is $Q$.

Given a nonzero equation take a nonzero real or imaginary part
of its operator, using that the coefficients of the series are
real. Collect the terms $c_{rj}z^r(d/dz)^j$. For sufficiently
large $n$ each contributes to the coefficient of $z^n$ the term

$$
     c_{rj}\left(\prod_{\ell=1}^j(n-r+\ell)\right) f(n+j-r).
$$

For any given $j-r$, distinct pairs $(r,j)$ give distinct
degrees $j$. At least one resulting polynomial coefficient is
nonzero. This proves the relation with only finitely many
exceptions.

## What happens at zero variance

Suppose a relation exists. Positive variance contradicts
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]] applied to translations, since
$\log X=o(X/\sqrt{\log X})$. For variance zero let $d$ be the
natural mean, and choose an integer $B\ge1$ beyond the defects.
For every $y>B$ prime to three, the zero-variance argument of
L14562 gives $f(y)=d$. Indeed the modulus one case of
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]] gives positive lower density of starts
reaching $y$ while staying above it before the visit. The
parameters are $\alpha=\epsilon=1/2$, $u_1=-1$, $u_2=1$,
$K=j=0$, $q=1$, no primes. On these starts the mark is
$f(y)$, which must equal $d$ since the mean squared deviation
tends to zero.

Write $x=2^k u$ with $u$ odd. If $u>B$, first halve down
to $u$ and then take one odd step. The new integer is larger
than $B$ and prime to three. Thus $f(x)=d$. For each odd
$u\le B$ the mark on $2^k u$ is constant for all sufficiently
large $k$ by the even step. Up to a finite set the support
of $f-d$ on positive integers therefore consists of finitely
many progressions $2^k u$, $k\ge0$, with distinct odd parts.

Suppose for a contradiction that $b>0$ progressions occur.
Every translate of their union has $b\log_2 X+O(1)$ positive members up to $X$. Two distinct
translates have finite intersection. In $2^k u-2^l v=I$ with
$I$ fixed and nonzero, $\min(k,l)\le\nu_2(I)$. For each choice
of a smaller exponent and of the odd parts the other exponent
is determined if it exists.

Clear denominators and write the relation as a polynomial
plus a linear combination of $f(n+I_i)-d$ with polynomial
coefficients. The polynomial outside the sum vanishes at
infinitely many arguments off all the supports, hence is zero.
For each shift there remain infinitely many arguments in its
support outside every other one and outside the exceptions.
Each coefficient polynomial thus vanishes identically, a
contradiction. This forces $b=0$ and proves eventual constancy.

## Sharpness

No odd step lands on a multiple of three, so the starts that
visit three are precisely $3\cdot2^k$, $k\ge0$. Their indicator
is a mark with only the defect at three. It vanishes outside
$\log_2 X+O(1)$ exceptions through $X$, and the sequence has
infinitely many terms of each value.
