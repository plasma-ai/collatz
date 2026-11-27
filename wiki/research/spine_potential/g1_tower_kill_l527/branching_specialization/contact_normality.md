---
name: research/spine_potential/g1_tower_kill_l527/branching_specialization/contact_normality
title: "Normal contact modules and the price of bank escape"
desc: "Cofinal evaluation rank, a finite residual character, and the exact integer-bank consumer; neither rank nor first-vector counting prices the required direction."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:51:58Z
---

# Normal contact modules and the price of bank escape

***

The complete source from the
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/transport|full-word affine transport]] is

$$
 f(X)=1+\sum_{j\ge1}2^{G_{j-1}}(2^{g_{j-1}}-1)X^{S_j},
 \quad S_j=\sum_{i<j}d_i,\quad G_j=\sum_{i<j}g_i,
 \quad q=2/3.
$$

One original positive integer supplies $f(q)=-x_0$ dyadically.
Keep integer polynomials $A,B$ of degree at most $L$ with
$Af-B\equiv0\pmod{X^{N+1}}$, $N>L$, and put

$$
 a=3^L A(q),\quad b=3^L B(q),\quad
 W(A,B)=\sum_{i=0}^L(|A_i|+|B_i|)2^i3^{L-i}.
$$

All coefficients and the entire clearing denominator are paid. If
$j_*$ is the first index with $S_{j_*}>N-L$, each coefficient of
the tail $Af-B$ beyond $N$ is divisible by $2^{G_{j_*-1}}$.
Consequently

$$
 v_2(a f(q)-b)\ge\nu_0:=N+1+G_{j_*-1}.
$$

For the original bank, any nonzero $a x_0+b$ is an ordinary integer
with $2^{\nu_0}\le|a x_0+b|\le(x_0+1)W$. Thus every relation
with $(x_0+1)W<2^{\nu_0}$ must retain the original root. Two such
relations with nonzero evaluated determinant cannot both retain it.
This is the sign-free consumer; it does not require $A_0\ne0$,
positive images, or a real value of the infinite series.

## Cofinal rank without a height estimate

[[theory/g1_tower/L8890_cofinal_contact_normality/_index|L8890 supplies cofinal normality]]:
for every nonrational formal series $f$ over $K$ and $1<\rho<2$, unbounded
$L$ have two degree-$L$ generators of the contact module at
$N=\lfloor\rho L\rfloor$. Their determinant is a nonzero
constant times $X^{N+1}$, so their images at any $q\ne0$ are
independent.

Its discrepancy construction has reduced degrees summing to $N+1$.
A smaller generator stays fixed until its nonzero residual appears;
it is then pivoted repeatedly until the degrees meet. The argument
gives unbounded balanced levels, but no waiting-time or coefficient
height estimate. Complete H1 words have unbounded maximal odd runs,
and [[theory/g1_tower/L8893_unbounded_support_gaps_transcendence/_index|L8893 supplies formal transcendence from their unbounded support gaps]],
even when shallow letters also occur. This supplies the required
formal nonrationality without supplying any value nonrationality.

Two cofinal sets need not intersect. If a cheap-count argument only
works on selected scales, a consumer must put its cheap vectors and
normality at the same scales, or verify an image determinant directly.

The expected dimension alone is weaker than normality. For
$f=1+X^{11}$, $L=10$, $N=17$, reduced generators are

$$
 (X^7,X^7),\qquad (1,1+X^{11}).
$$

The degree-ten contact space has dimension four, equal to
$2L+1-N$, yet all its images satisfy $B(q)=A(q)$. In general
the expected dimension permits the larger reduced degree to equal
$L+1$; evaluation rank two requires it to be at most $L$.

## Finite residual character

Let $(A_i,B_i)$ generate the integer contact lattice, let
$\eta=f(q)$, and let $(a_i,b_i)$ be their integer images. Assuming
image rank two, set

$$
 \alpha=\min_i v_2(a_i),\quad
 \beta=\min_{a_i b_j-a_j b_i\ne0}v_2(a_i b_j-a_j b_i),\quad
 c=\min_i v_2(a_i\eta-b_i).
$$

[[theory/g1_tower/L8891_finite_contact_character/_index|L8891 proves $c\le\beta-\alpha<\infty$]]
and shows that $\beta-\alpha+1$ bank bits determine $c$ and the
nonzero character

$$
 \chi(A,B)=2^{-c}(a\eta-b)\pmod2.
$$

A vector in its odd coset has exact finite contact $c$. An estimate
$(x_0+1)W<2^c$ for one such vector would exclude the bank. The
character kernel has integer index two and full rational rank;
the exact bank-root kernel has rational corank one. Confusing these
kernels would incorrectly turn first-vector counting into escape.

A separate exact contact certificate can sometimes avoid computing
the character. For a column $i$, let $s_i$ be the first support
exponent greater than $N-i$, and put
$\lambda_i=i+s_i+v_2(f_{s_i})$. Complete-word valuations increase
with support exponent. If the minimum of
$v_2(A_i)+\lambda_i$ over nonzero columns is attained uniquely,
it is the valuation of the whole evaluated tail. A repeated minimum
requires further arithmetic; it is not a nonvanishing certificate.

## Original-bank cofactor

The bank identity is equivalent to integrality of the formal cofactor
$h=(f+x_0)/(3X-2)$. Indeed its coefficient at $X^n$ is

$$
 h_n=-\frac{\sum_{k\le n}(f+x_0)_k2^k3^{n-k}}{2^{n+1}}.
$$

The numerator is divisible by $2^{n+1}$ exactly when the source
prefix has the required bank congruence. These congruences for all
$n$ are equivalent to the dyadic bank identity. Writing
$F_n=\sum_{k\le n}f_kq^k$, this is also
$h_n=-(3/2)^n(x_0+F_n)/2$. At a run start, the complete affine
pullback gives, for $0\le t<d_J$,

$$
 h_{S_J+t}=-2^{G_J-1}(3/2)^t(y_J+1).
$$

Truncating $A(f+x_0)=(3X-2)Ah$ through degree $L$ and evaluating
gives the exact identity

$$
 3^L(B(q)+x_0A(q))=-2^{L+1}[Ah]_L.
$$

This identifies the bank-root sublattice using the same integer at
every prefix. It does not bound a relation outside that sublattice.

## Failure scope and remaining input

Direct triangular lifting computes the character direction but its
odd pivots can consume the available budget. Integer reduction finds
better finite vectors; this is evidence for a construction, not a
cofinal height theorem. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/contact_boxes|weighted box count]]
supplies formal relations under specified profile hypotheses and does
not distinguish their character cosets.

The bounded-digit bank $-7$ remains a control: the retained linear
family has image rank two and twenty-four exact root vectors. Every
nonzero original-bank value obeys the integer ceiling. Generic
nonrationality, normality, positivity of source coefficients, and a
finite nonzero character therefore do not imply cheap bank escape.

The digit control really is formally nonrational. Otherwise its
rational generating series would supply an eventual fixed recurrence,
making the next digit a function of a fixed-length preceding block.
There are finitely many such blocks over $\{0,1\}$, so the digits
would be eventually periodic. That series at $q=2/3$ is then the
same rational number in the real and dyadic embeddings, obtained by
a finite prefix and geometric tails. Its real value is positive,
whereas its dyadic value is $-7$, a contradiction. Thus L8890's
cofinal normality does apply to this control. Its absent hypothesis
for bank exclusion is a sufficiently cheap escaping direction.

The next estimate must price the required character class or a family
of independent images using the complete word and its H1 structure.
The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/quadratic_contact|quadratic repair]]
changes the auxiliary and tests a different sufficient image condition;
it preserves the same original integer and the same missing cost issue.
