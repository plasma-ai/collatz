---
name: theory/g0_cycles/L14470_ramified_cyclic_norms/_proof
desc: |
  A coefficient of the resultant vanishes when a specified
  initial segment of the shifted polynomial vanishes. This
  gives the prime power at every phase. A few determinants
  then suffice to compute the gcd in each example.
tags: []
sources: []
created: 2026-12-23T04:43:39Z
updated: 2026-12-23T04:43:39Z
---

# theory/g0_cycles/L14470_ramified_cyclic_norms/_proof

***

Use the [statement's notation](_index.md).
By [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]]
the resultants are nonzero, $g\mid C$, and
$2^{e_j}P_{j+1}(3)=3P_j(3)+D$. As $\gcd(D,6)=1$,
every phase has $\gcd(D,P_j(3))=g$.

## 1. A coefficient of a resultant

Let $n=K+1$ and $f(Y)=Y^n+\sum_{i<n}c_iY^i$ with independent
coefficients. For fixed $Q\in\mathbb Z[Y]$, write
$$
 \operatorname{Res}_Y(f,Z+YQ(Y))=\sum_{m=0}^n B_m Z^m.
$$
Each $B_m$ is in $\mathbb Z[c_0,\ldots,c_{n-1}]$ by the determinant
formula. For $m<n$ it belongs to the ideal $(c_0,\ldots,c_m)$.
Indeed, setting these variables to zero makes $f$ divisible by
$Y^{m+1}$. Multiplicativity then supplies a factor $Z^{m+1}$.
Thus every monomial of $B_m$ contains one of the indicated variables.
Also $B_n=1$ by monicity of $f$ and the product over its roots.

## 2. Apply the coefficient bound at three

Take $f(Y)=F(3+Y)$ and $Z+YQ(Y)=P_j(3+Y)$ at
$Z=P_j(3)$. Translation preserves the resultant and $p^b\mid Z$.
Here $c_0=-3D$, and for $1\le i\le n$ with $c_n=1$,
$$
 c_i=3^{n-i}\binom ni,\qquad
 v_p(c_i)\ge s-v_p(i)
$$
by $i\binom ni=n\binom{n-1}{i-1}$.
The constant term $B_0$ is divisible by $p^a$. For $1\le m\le n$,
the valuation of $B_m Z^m$ is at least
$$
 bm+\min\{a,s-\lfloor\log_p m\rfloor\}.
$$
For $m=n$ the same bound holds since $p^s\le n$. Now
$\lfloor\log_p m\rfloor\le m-1\le b(m-1)$, proving the
claimed lower bound term by term. Taking the gcd preserves
it since $p$ is odd. If $D/g\mid K+1$ and every prime of
$D/g$ divides $g$, then $a-b\le s$ at each such prime.
Multiplication over the primes gives $D/g\mid C/g$.

## 3. Primitive examples

The words in row order are written with one digit per label.

~~~text
222122122122122212212212212212221221221221221212
1221221222122122122122122212212212212221221221222
121221221221221221212222211212212212122122122122122
22121221212212122121221212212122121221212112121221212211122121221212212222
~~~

Test distinctness of the rotations. For each rotation, start at
$u=S=0$ and replace $(u,S)$ by $(3u+2^S,S+e)$ at each label $e$.
The final $u$ is $P_j(3)$. The [finite check](evidence/_index.md)
computes the displayed floors and gcds. Each $P_j(3)$ is odd,
so $3y_j+1=2^{e_j}y_{j+1}$ realizes the exact halving counts.
The common reduced denominator $D/g>1$ excludes integral minima.

In all four rows $p=g$ is prime and $b=1$. In order, the pairs
$(a,s)$ are $(2,2),(2,2),(2,1),(3,2)$. Thus $p^a\mid C$.
For an upper bound take the odd parts of the first five norms,
stopping as soon as the running gcd is $p^a$. The check reaches
that value in every row.

To compute these odd parts, substitute $X=2Y$ and divide $F(2Y)$
and $P_j(2Y)$ by $2^n$ and $2^{K-1}$ respectively. Both scaled
polynomials are integral as $E\ge n$ and $S_{j,i}\ge i$.
The first becomes $Y^n-3\cdot2^{E-n}$. The product formula
over its roots shows that the new resultant is $R_j/2^{n(K-1)}$.
It is the determinant of multiplication by the second polynomial
modulo the first, since over the complex numbers evaluation at
the distinct roots diagonalizes the multiplication map.
