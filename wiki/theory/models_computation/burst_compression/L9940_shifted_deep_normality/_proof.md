---
name: theory/models_computation/burst_compression/L9940_shifted_deep_normality/_proof
title: "Deep denominators and the terminal Toeplitz determinant"
desc: "A convex exponent polynomial and one adjacent-center choice remove the terminal degeneracy while charging every prefix bit."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T13:46:37Z
---

# Deep denominators and the terminal Toeplitz determinant

***

Use the [statement's notation](_index.md). Write
$S_j=\sum_{a=0}^j q^{\binom a2+C_a}z^a$ and $t=q^Mz$.

## Prices and precision

The imposed zeros below $M+1$ give $P_i=[QF]_{\le M}$ as well as
$P_i=[QF]_{\le M-i}$. Hence

$$P_i(z)=\sum_{k=0}^{D_i}r_kt^kS_{M-i-k}.$$

Every summand has denominator dividing
$p^{k(2M+5)+E_{M-i-k}}$. The exponent's increment from $k$ to $k+1$ is
$2i+2k+2-2\epsilon_{M-i-k-1}\ge0$. Its maximum is

$$e_i=D_i(2M+5)+E_{M-2n}.$$

This exponent also clears $Q(z)$. No early prefix is discarded.
For both primes, $0<q<1$ and $z\le128/243$, so
$S_j\le243/115$ and $(1-t)^{-1}\le243/115$. Consequently
$|P_i(z)|,|Q(z)|\le5\|r\|_\infty$.

Each remainder term of degree $\ell\ge M+n+1$ has two-adic valuation at least

$$3\left(kM+\frac{(\ell-k)(\ell-k-1)}2\right)+7\ell.$$

The omitted coefficient valuation and $3C_{\ell-k}$ are nonnegative. This
expression increases with $\ell$ in the indicated range. At its first
degree its minimum over $0\le k\le2n$ occurs at $k=n,n+1$ and equals
$V=3M(M+2n+1)/2+7(M+n+1)$. Restricting the allowed $k$ cannot lower it.
The terms converge two-adically, and $p^{e_i}$ is a two-adic unit. This
proves all integrality, height and precision assertions.

## Deep row rank and exact zero fibre

Put $s=n+i$ and $D=2n-i$. A nonzero dependence between the $s$ rows,
after the invertible coordinate scaling $r_k\mapsto r_kq^{kM}$, yields a
nonzero polynomial $U$ of degree at most $s-1$ with

$$[X^{M+n-k}]UF=0\qquad(0\le k\le D).$$

These are $D+1\ge s+1$ consecutive zeros beyond the first nonzero
coefficient. L4471's zero-block lemma excludes them. Its proof uses only
$v_2(q)=3$, so it applies to $p=5$ too. Thus the row rank is $s$ and
$\dim K_i=n+1-2i$.

For the evaluation rank, put $M_0=M-i$. If $P_i(z)-wQ(z)$ vanishes
on $K_i$, its coefficient row lies in the row space of the equations.
In coordinates $c_k=r_kq^{kM}$, this means

$$z^k(S_{M_0-k}-w)=\sum_{h=1}^{s}\gamma_h a_{M_0+h-k},
\qquad 0\le k\le D.$$

Subtract $z$ times the equation at $k-1$ from that at $k$. The left side
is $-z^{M_0+1}a_{M_0+1-k}$. Move it to the right to obtain coefficients
$\beta_1=\gamma_1+z^{M_0+1}$,
$\beta_h=\gamma_h-z\gamma_{h-1}$ for $2\le h\le s$, and
$\beta_{s+1}=-z\gamma_s$. Back substitution shows $\beta\ne0$.
Reversing these coefficients gives a polynomial of degree at most $s$
whose product with $F$ has $D$ consecutive zeros, all beyond index $s$.
If $n-2i\ge2$, then $D\ge s+2$, contrary to the zero-block lemma.
If $Q(z)$ alone vanishes on the kernel, the same subtraction has zero
left side; use $\beta_1=\gamma_1$ instead. The representing $\gamma$
is nonzero, and back substitution again gives the same contradiction.
These exhaust the nontrivial rational relations between the evaluations,
proving rank two in the stated range.

For odd $n=2b+1$, $K_b$ has dimension two. Define $K_{b+1}$ by the same
equations and degree convention, although it lies outside the preceding
row-rank range. Write

$$a_*=2^{3M+7},\qquad b_*=p^{2M+5},\qquad t=a_*/b_*.$$

The exact rational zero-fibre identity is

$$\ker\bigl(R\mapsto(P_b(z),Q(z))\bigr)=(b_*T-a_*)K_{b+1}.$$

Indeed, if both evaluations vanish, $R$ is divisible by $b_*T-a_*$,
and both $P_b,Q$ are divisible by $b_*q^MX-a_*$. Divide both by this
linear factor. Its nonzero constant term preserves the remainder order;
the numerator degree drops to at most $M-b-1$ and the denominator degree
drops by one. The resulting vector lies in $K_{b+1}$. Conversely,
multiplication of a member of $K_{b+1}$ by the same factor gives a member
of $K_b$ with both evaluations zero. This identity is over $\mathbb Q$;
it asserts no free integral image index.

## The terminal polynomial

After invertible row and column scalings, the square system for $K_{b+1}$ is

$$H_{u,v}=q^{f(c+u-v)},\qquad
0\le u,v<m=3b+2,\quad c=M-b,\quad f(j)=\binom j2+C_j.$$

The increments $f(j+1)-f(j)=j+\epsilon_j$ are nondecreasing. If
$(\epsilon_{c-1},\epsilon_c)\ne(1,0)$, the central second difference is
positive. With $L=f(c)-f(c-1)$ put
$d_h=f(c+h)-f(c)-Lh$. Convexity gives $d_h\ge0$ for all indices involved,
and $d_h>0$ for $h>0$. Removing diagonal powers of $q$ normalizes $H$
to $(q^{d_{u-v}})$. At $q=0$ this is upper triangular with diagonal one.
Its determinant is an integer polynomial with constant coefficient one.
Every other term has positive two-adic valuation when $q=8/p^2$; hence
the determinant is nonzero.

For the exceptional transition $(1,0)$ take $L=c$. Now

$$d_0=d_1=d_{-1}=0,\quad d_2=1+\epsilon_{c+1},\quad
d_{-2}=2-\epsilon_{c-2},\quad
d_h\ge |h|(|h|-1)/2.$$

The constant matrix $T_m$ has ones on the diagonal and adjacent diagonals.
Its determinants satisfy $D_m=D_{m-1}-D_{m-2}$, with $D_0=D_1=1$.
Thus $D_{3b+2}=0$, and $T_m$ has rank $m-1$ with null vector
$v=(1,-1,0,1,-1,0,\ldots,1,-1)$. Its adjugate is
$(-1)^bvv^t$: the $(1,1)$ cofactor is $D_{3b+1}=(-1)^b$, and the
one-dimensional kernel determines all other cofactors. Also
$\sum_jv_jv_{j+2}=-b$.

For $b\ge1$, set $a=\min(d_2,d_{-2})$ and let $\nu\in\{1,2\}$ count
which exponents attain it. Determinant differentiation gives

$$\det(q^{d_{u-v}})=(-1)^{b+1}b\nu q^a+\text{terms of higher degree}.$$

All farther diagonals have exponent at least three, whereas $a\le2$;
products of two perturbation entries have degree at least $2a>a$.
Thus no omitted term contributes to this leading coefficient. If
$4\nmid b$, its two-adic valuation is at most two, and every higher term
has strictly larger valuation at $q=8/p^2$. This proves terminal
nonvanishing at the unshifted orders $n\ge3$, $n\not\equiv1\pmod8$.
It makes no claim for the other unshifted exceptional orders. At $n=1$
the local words $010$ and $110$ are actual singular examples.

## The adjacent-center repair and its complete cost

Two consecutive centers cannot both have transition $(1,0)$. The choice
of $\delta$ in the statement therefore makes the selected center strict.
The constant-coefficient argument gives $K_{b+1}=0$ for every odd $n$.
The zero-fibre identity proves injectivity on $K_b$.

It also repairs the rational ladder when needed:
$K_i=K_{i+1}+TK_{i+1}$ for $0\le i<b$. The inclusion is immediate
from the zero ranges, the intersection is $TK_{i+2}$, and the dimensions
just proved give equality, with $K_{b+1}=0$ at the endpoint. Integral
indices of these sums still require separate payment.

Direct subtraction gives

$$\Delta V=27n+10,\qquad
\Delta e_b=15n+6+2\epsilon_{6n}.$$

Since $2^{37}>3^{23}$ and $2^{27}>3^{15}$,
$2^{27n+10}>3^{15n+8}$ for all $n\ge1$. The displayed ternary
precision-minus-denominator ceiling strictly improves when the shift is
used. This says nothing about the new lattice's covolume or integral minima.

For the quinary control, at $M=8n$,
$e_b\ge60n^2+79n/2+5/2$ and $2e_b-V\ge4n-2>0$.
Thus already $5^{e_b}>2^V$. The shift worsens this comparison, since
$2\Delta e_b\ge30n+12>27n+10=\Delta V$. The determinant theorem alone
does not distinguish the two multipliers or a reflected sign. Neither a
real limit nor a formal word is identified with an ordinary orbit here.
