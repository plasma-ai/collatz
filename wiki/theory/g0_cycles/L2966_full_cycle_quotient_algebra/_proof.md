---
name: theory/g0_cycles/L2966_full_cycle_quotient_algebra/_proof
desc: >-
  The full cycle quotient algebra retains all components, exposes actual shortcut-label coefficients and pays the power-basis index; a single component can lose the denominator.
tags: []
sources: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:10:49Z
---

# theory/g0_cycles/L2966_full_cycle_quotient_algebra/_proof

***

Let $B_0=0$, $B_i=\sum_{j<i}e_j$, $A=B_K$ and
$P(Y)=\sum_{i=0}^{K-1}3^{K-1-i}Y^{B_i}$. Work in the full
$A$-dimensional algebra $R=\mathbb Q[Y]/(Y^A-3^K)$, whether or not
the defining polynomial is irreducible. Set $D=2^A-3^K\ne0$ and
$m=cP(2)/D$.

## Division, trace and the ordinary root

The inverse of $2-Y$ in $R$ is
$D^{-1}\sum_{r=0}^{A-1}2^{A-1-r}Y^r$. Polynomial division also gives

$$
\nu=\frac{cP(Y)}{2-Y}
=m\sum_{r=0}^{A-1}2^{A-1-r}Y^r-cR_0(Y),
$$

$$
R_0(Y)=\sum_{i=0}^{K-1}3^{K-1-i}
       \sum_{r<B_i}2^{B_i-1-r}Y^r.
$$

Indeed multiplying the right side by $2-Y$ gives
$mD-c(P(2)-P(Y))=cP(Y)$. The coefficient of $Y^{A-1}$ is $m$
and all coefficients of $R_0$ are integers. Therefore $\nu$ lies in
the integral power-basis lattice exactly when $m$ is an integer. This
is not an assertion about the maximal order of a field.

Multiplication by $Y^r$ has trace zero for $1\le r<A$.
For $0\le r<e_0$ the constant and other initial coefficients also
follow from $(2-Y)\nu=cP(Y)$, whose constant row is
$2C_0-3^KC_{A-1}=c3^{K-1}$. Consequently

$$
\operatorname{Tr}_R(\nu)=A C_0
=\frac A2\,3^{K-1}(3m+c).
$$

For unit forcing write $m=n/q$ in lowest terms. Both $n,q$ are odd,
and $\gcd(q,6)=1$, since $D$ and $P(2)$ are odd and $D$ is prime
to three. Also $\gcd(3n+q,q)=1$ and $3n+q$ is even. The trace is
therefore integral exactly when $q\mid A$. This is weaker than root
integrality: the word $(1,1,3)$ has root $19/5$ and trace $279$.

## Every coefficient is an actual label

Let the actual rational closed rows be $3x_i+c=2^{e_i}x_{i+1}$.
For $B_i\le r<B_{i+1}$, put
$y_{r+1}=(3x_i+c)/2^{r-B_i+1}$. These are the actual shortcut labels,
including the last shortcut label at closure. The coefficient identity is

$$
C_r=3^{K-1-i}y_{r+1}.
$$

At $r=0$ this is the constant-row equation above. Within a single odd
row both sides halve on increasing $r$; at $r=B_i$ the equation
$2C_r-C_{r-1}=c3^{K-1-i}$ gives the next actual odd-row transition.
This proves the identity at every coefficient, with closure already
accounted for at the constant row.

If $\gcd(A,K)=1$, let $\alpha^A=3$ and $\beta=\alpha^K$.
The polynomial $X^A-3$ is Eisenstein, so the alpha powers form a field
basis. Coprimality makes the beta powers a basis as well. Set
$d_i=KB_i-Ai$, $d_{\min}=\min_i d_i$ and
$v=A(K-1)+d_{\min}$. In $\alpha^{-v}\nu$, the coefficient at
$j=Kr-v\pmod A$ is

$$
3^{\lfloor(Kr-Ai-d_{\min})/A\rfloor}y_{r+1}
\quad(B_i\le r<B_{i+1}).
$$

The exponent is nonnegative because $Kr-Ai\ge d_i\ge d_{\min}$.
The map $r\mapsto j$ is a permutation. Thus all $A$ coefficients of
a positive source are at least its minimum. This specific normalization
cannot produce a positive coefficient smaller than one for a source
whose minimum exceeds one.

The beta-to-alpha change is a permutation times the diagonal factors
$3^{\lfloor Kr/A\rfloor}$. Pairing $r$ and $A-r$ proves

$$
\sum_{r=0}^{A-1}\lfloor Kr/A\rfloor
=\frac{(K-1)(A-1)}2.
$$

Hence its absolute determinant is
$3^{(K-1)(A-1)/2}$; for $(K,A)=(306,485)$ the exponent is $73810$.
Multiplication by $\alpha^{-v}$ has absolute determinant $3^{-v}$.
Neither is assumed unimodular. These paid three-powers do not alter the
two-prime norm, whereas analogous five-powers in a native multiplier-five
construction do.

## Component loss and the full norm test

For $(1,3)$ one has $A=4,K=2,D=7$ and root $5/7$, but on the component
$\beta=\sqrt3$,

$$
\frac{3+\beta}{2-\beta}=9+5\sqrt3.
$$

This is integral, with trace $18$, norm $6$, and denominator norm
$\operatorname{Norm}(2-\beta)=1$. Restriction has lost the other
component of $Y^4-9$. The full-algebra trace is $132/7$, and its
two-prime algebra norm is $1/7$.

For unit forcing in the coprime case, write
$H(\alpha)=\sum_i\alpha^{d_i-d_{\min}}$, reduced using $\alpha^A=3$.
The above normalization is $H(\alpha)/(2-\alpha^K)$, whence

$$
N\big(\operatorname{Norm}(\alpha^{-v}\nu)\big)
=\frac{\operatorname{core}_6\big(|\operatorname{Res}(X^A-3,H)|\big)}{|D|}.
$$

Here $\operatorname{core}_6$ removes prime factors two and three.
For the first two $306$-state inputs of the shared evidence, this
numerator has $15028$ and $15022$ bits, respectively, versus $476$
bits of $D$. Thus the full norm fails its strict bound there. This
failure and the large positive coefficients concern these full-algebra
constructions; they do not rule out selected small minors.
