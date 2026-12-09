---
name: research/spine_potential/g1_tower_kill_l527/branching_specialization/quadratic_contact
title: "Quadratic contact, growing branches, and prescribed images"
desc: "A complete quadratic count pays explicit growing Thue-Morse branch costs; specialization counterexamples and a variable-prime repair isolate the missing cofinal image estimate."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-12-09T06:46:49Z
---

# Quadratic contact, growing branches, and prescribed images

***

Keep the original complete source and bank from the
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/transport|full-word transport]].
For integer polynomials $A_j$ of degree at most $L$, put

$$
 P(X,Z)=\sum_{j=0}^D A_j(X)Z^j,\qquad
 P(X,f(X))\equiv0\pmod{X^{N+1}},\qquad
 V(Z)=3^L P(2/3,Z),
$$

$$
 W(P)=\sum_{j=0}^D\sum_{i=0}^L|A_{j,i}|2^i3^{L-i}.
$$

The image $V$ is an integer polynomial and
$v_2(V(f(2/3)))\ge N+1$. If the same bank is $-x_0$, then a
nonzero $V(-x_0)$ has absolute value at most
$\max(1,|x_0|)^D W$. This integer ceiling needs specialized
nonvanishing, not merely $P\ne0$ or $P(X,f)\ne0$.

## Complete count and genuine quadratic degree

[[theory/g1_tower/L8892_paid_polynomial_contact_box/_index|L8892 supplies an integer-box construction]]
after eliminating $A_0$. It uses all coefficients of all $f^j$ in
the high rows. For $n=D(L+1)$ unknowns, $m=N-L$ rows and
$r=n-m>0$, a coefficient bound $K$ for $f^j$ through degree $N$
permits $rh>m\log_2(nK+1)$ and gives

$$
 W\le3^{L+1}2^h\left(D+\sum_{j=1}^D F_L^j\right),
 \quad F_L=\sum_{i\le L}f_i(2/3)^i.
$$

For strict Thue-Morse, $\max_{i\le N}f_i=2^{O(\sqrt N)}$ and
$F_L$ is bounded in the real embedding. For fixed $D$,
$[X^i]f^j\le(N+1)^{D-1}(\max_{i\le N}f_i)^D$.
Thus at $N=\lfloor\rho L\rfloor$, $1<\rho<D+1$,
$h=O(\sqrt L+\log L)$ and

$$
 \log_2 W\le(\log_2 3)L+O(\sqrt L+\log L).
$$

For $D=2$, $\rho=27/10$, the formal paid margin has positive
linear coefficient $27/10-\log_2 3$. The ordinary coefficient
norms, including that of the eliminated $A_0$, are also
subexponential by L8892. This is a first-vector count.

[[theory/g1_tower/L8893_unbounded_support_gaps_transcendence/_index|Formal transcendence from unbounded support gaps]]
ensures $P(X,f)\ne0$ for complete H1 sources. At the balanced
linear contact levels $N_0=2m-1$ supplied by
[[theory/g1_tower/L8890_cofinal_contact_normality/_index|L8890's module construction]],
choose $L=\lceil N_0/(27/10)\rceil$ and
$N=\lfloor27L/10\rfloor\ge N_0$. For large $m$, $L<m$,
so no nonzero degree-$L$ linear contact exists at this level.
The quadratic count does still apply to TM, since $27/10<3$.
It therefore has $Z$-degree exactly two cofinally. This does not
exclude a product of two linear forms or prove specialized
nonvanishing.

## Complete growing branch costs

Let $\Theta(X,Y)=\sum_{n\ge0}X^{n^2}Y^n$ and
$\Psi(X,Y)=\sum_{n\ge0}(-1)^{\tau(n)}X^{n^2}Y^n$.
The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/transport|six-component TM decomposition]]
uses $Q_e=\Theta(x^{12},16x^e)$ and
$R_e=\Psi(x^{12},16x^e)$, with

$$
 C=2f=1+Q_5+2x^2Q_{11}
 +2x^5\bigl((1+x)Q_{17}+(1-x)R_{17}\bigr)
 +4x^{10}\bigl((1+x)Q_{23}+(1-x)R_{23}\bigr).
$$

At level $M=4^h$, split each summation index as $Mn+r$.
Because $M$ is a power of four, the signed component splits as
$(-1)^{\tau(Mn+r)}=(-1)^{\tau(n)+\tau(r)}$. Each of the six
components has $M$ descendants at the points

$$
 (X,Y)=(x^{12M^2},16^M x^{24Mr+eM}),\qquad 0\le r<M,
$$

with extra weight $16^r x^{12r^2+er}$ and the corresponding sign.
This is exactly repeated use of the two-level transforms
$(X^{16},X^{8j}Y^4)$, $j=0,1,2,3$.

Writing $C=1+\sum_{b=1}^{6M}w_b F_b$, the exact outer bounds are

$$
 E_M=\max_b\deg w_b=12M^2-M,\qquad
 T_M=1+\sum_b\|w_b\|_1=1+27(16^M-1)/15.
$$

The coupled expression

$$
 4P(X,f)=4A_0+2A_1 C+A_2 C^2
$$

has branch degree two, at most $18M^2+9M+1$ branch monomials,
$X$-degree at most $L+2E_M$, and full coefficient norm at most

$$
 4\|A_0\|_1+2T_M\|A_1\|_1+T_M^2\|A_2\|_1.
$$

The factor four clears the chart denominator. Clearing polynomial
evaluation by $3^{L+2E_M}$ produces exactly
$4\,3^{2E_M}V(f(2/3))$. Every branch retains the original bank.

At $x=2/3$, the total denominator exponents of the $X$ and $Y$
coordinates are respectively $72M^3$ and $72M^3+24M^2$.
The $16^M$ factors contribute total extra numerator exponent
$24M^2$. Since $2^k<3^k$, the sum of logarithmic coordinate
heights is bounded by

$$
 (144M^3+24M^2)\log_2 3+24M^2.
$$

Taking $M$ to be the largest power of four at most $L^{1/4}$
makes the branch count, coefficient-expansion overhead, chart
denominator, polynomial-evaluation denominator overhead and this
entire sum of point heights $o(L)$. The formal count retains a
positive paid margin after all these charges.

This accounts for the displayed finite polynomial construction.
It supplies no joint algebraic field degree, no control of all
conjugate values, and no value theorem for the growing family.
Point heights do not clear denominators of infinite series.
Those absent inputs cannot be silently priced by the finite ledger.

At $M=4$ the count is 24 branches, at most 325 quadratic monomials,
$E_M=188$ and $T_M=117964$. The finite examples below are priced
in the original chart; they are not claimed to pay this expanded
overhead at their small degrees.

## Specialization failures and the tested repair

[[theory/g1_tower/L8894_irreducible_contact_integer_bank_zero/_index|L8894 retains an exact specialization counterexample]]:
a degree-seven quadratic is irreducible over $\mathbb Q(X)$,
has contact through degree twenty, and has $49W<2^{21}$, yet its
image is $(Z+7)(542-373Z)$ at the original bank $-7$.
Formal irreducibility cannot supply the missing nonzero value.

[[theory/g1_tower/L8895_finite_prime_alphabet_h1_obstruction/_index|L8895 defeats every fixed finite prime alphabet]]
even on complete formal H1 words with small coefficients. Choose
constant $g$ with $2^g=1$ modulo the chosen odd primes. Every
contact image then has root one modulo those primes. In particular
$g=2$ blocks prime three and $g=4$ blocks primes three and five.
This is not an obstruction to choosing a prime from the actual images.

[[theory/g1_tower/L8896_adaptive_prime_quadratic_image/_index|L8896 supplies the variable-prime repair]]:
three independent integer image vectors with determinant $\Delta$
permit an odd prime $p\le4(B+2)^2$, where $B$ is the binary
length of $2|\Delta|$. An integer combination with $|c_i|<p/2$
has image $Z^2-a$ modulo $p$, $a$ a nonresidue, and hence no
integer root. Its cost is at most $\sum|c_i|W_i$.
Since $|\Delta|\le6W_1W_2W_3$, inputs of cost $2^{O(L)}$
pay only $O(\log L)$ extra. This supplies a single certificate;
the three sufficiently cheap independent inputs already exclude
a common original integer bank.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]]
retains every coefficient of 173 quadratic relations, including 17
exact digit-bank roots and 48 cycle-bank roots. It replays ten
variable-prime combinations with the following integer lower bounds
on $N+1-\log_2 W$ in the original chart:

| Source | $L$ | $N$ | Prime | Margin greater than |
| --- | ---: | ---: | ---: | ---: |
| Strict TM | 24 | 64 | 5 | 20 |
| Strict TM | 40 | 108 | 5 | 35 |
| Strict TM | 60 | 162 | 5 | 56 |
| Complete shallow word | 32 | 86 | 5 | 5 |
| Logarithmic $\beta=2$ | 32 | 86 | 7 | 3 |
| Constant $g=2$ | 32 | 86 | 5 | 25 |
| Constant $g=4$ | 40 | 108 | 7 | 18 |
| Cubic bank control | 32 | 86 | 3 | 25 |
| Digit bank $-7$ | 8 | 21 | 3 | 3 |
| Digit bank $-7$ | 40 | 108 | 7 | 3 |

The last two do not have positive margin after paying the actual
$7$-weighted integer-value norm. The $3x+1$ cycle has image rank
two, with all 48 retained relations vanishing at $-1$. The cubic
bank is the odd root of $z^3+2z-1$; every nonzero quadratic image
obeys the full conjugate-norm ceiling. The actual $3x-1$ and
$5x+1$ cycles and $\Delta(7)=0$ remain controls at their stated
scopes. No finite table proves a cofinal height theorem.

## Exact remaining input

For strict TM, at $N=\lfloor27L/10\rfloor$, construct cofinally
one cheap image with no negative integer root, or a cheap family
with no common such root. A sufficient tested form is three
independent images with $W_i\le2^{(27/10-\epsilon)L}$ for a
fixed $\epsilon>0$. Neither cofinal image rank at this contact
density nor its simultaneous cost is proved by the first-vector
count. The variable prime removes one arithmetic obstruction and
does not supply that estimate.

For arbitrary H1 words, the complete cocycle and formal
transcendence remain available, including all shallow letters.
The actual-integer bound $F_L=2^{o(L)}$ does not make the
unweighted coefficient bound $K$ subexponential, so that particular
univariate count does not transfer directly. The
[[theory/g1_tower/L8897_critical_quadratic_image/_index|clipped bivariate count]]
nonetheless supplies a degree-at-most-two image with positive paid margin
for every complete critical profile. Original-bank escape remains open;
the [[research/spine_potential/g1_tower_kill_l527/branching_specialization/specialized_arithmetic|mixed-contact and conjugate repairs]]
state the precise arithmetic class and denominator costs. The hardest sufficient estimate is not claimed to be an
independently confirmed weaker keystone than L527.
