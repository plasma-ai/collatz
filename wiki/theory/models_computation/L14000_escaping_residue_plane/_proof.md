---
name: theory/models_computation/L14000_escaping_residue_plane/_proof
desc: |
  Solve a quadratic equation for a series in t and show it is a
  series in t^3/A. Its coefficients and those of its square give the
  two coordinates of every digit.
tags: []
sources: []
created: 2026-12-15T20:33:39Z
updated: 2026-12-15T20:33:39Z
---

# theory/models_computation/L14000_escaping_residue_plane/_proof

***

Use $k,q,d,A,V,T$ from the
[[theory/models_computation/L14000_escaping_residue_plane/_index|statement]].
The proof takes place in $k[t]$ and its completion $k[\![t]\!]$ at zero.

## The mean increment

Since $A(0)=1$, both $A$ and $1$ are coprime to $d$. Fix a nonzero
quotient $y$. For every remainder $r$, the input $t^3y+r$ has degree
$\deg y+3$. The increment is $3$ on the $q^2$ residues of $V$ and $-3$
on the other $q^3-q^2$ residues. Its mean is $6/q-3$, negative for $q\ge3$.

## A series with two digit coordinates

Set $Z=t^3/A$, of order three at zero. The expanding branch sends $x$
to $(x-r)/Z$. To keep using it, seek an expansion of $t^3$ in powers
of $Z$ whose coefficients are combinations of $1+t^2$ and $t$.

First solve for $s\in tk[\![t]\!]$ in
$$
 (1+t^2)s=t^3+ts^2 .
$$
Each coefficient on writing $s=t^3+ts^2-t^2s$ depends only on earlier
ones, so the solution exists uniquely and begins with $t^3$.
To see that $s$ itself is a series in $Z$, multiply out
$$
 \begin{aligned}
 t^3(1-s^2)^2-As
 &=\big(t^3-(1+t^2)s+ts^2\big)\\
 &\quad{}\cdot\big(1+t(1+t^2)s+t^2s^2\big).
 \end{aligned}
$$
The first factor vanishes. Hence $s=Z(1-s^2)^2$.

Let $S\in zk[\![z]\!]$ be the unique solution of $S=z(1-S^2)^2$,
again by coefficient recursion. Substitution gives a solution $S(Z)$
to the equation for $s$. Since $Z$ has positive order, the equation
$u=Z(1-u^2)^2$ determines each coefficient of $u$ from earlier ones.
Thus $s=S(Z)$. Returning to the quadratic equation gives
$$
 t^3=\sum_{j\ge0} r_j Z^j,\qquad
 r_j=(1+t^2)[z^j]S-t[z^j]S^2\in V .
$$

## Reading the orbit

For $n\ge0$ write $f_n=\sum_{j\ge n}r_jZ^{j-n}$. We have $f_0=t^3$.
If $x_n=f_n$ is a polynomial, its remainder modulo $t^3$ is exactly
$r_n$ because all later terms have order at least three. Since
$r_n\in V$,
$$
 x_{n+1}=A\frac{x_n-r_n}{t^3}=f_{n+1}.
$$
This is a polynomial by division with remainder. Starting at degree
three, subtraction of $r_n$ preserves the leading term and the step
adds three degrees. Induction proves $\deg x_n=3(n+1)$ for all $n$.
Since $S=z+O(z^3)$, the first three residues are $0,1+t^2,-t$.
Their affine hull is $V$.

## Two different field conditions

If $d=D(h)$ with $\deg h>1$, then $\deg h$ divides three and $D$
is linear. Thus $k[h]=k[t^3]$. But $A=1+t^2-t^4-t^6$ has nonzero
$t^2$ coefficient, so $A\notin k[h]$.

Every visited slope equals $1/Z$. Each product therefore lies in
$k(Z)$. A nonzero rational function of $Z$ has the form
$Z^m P(Z)/Q(Z)$ with $m\in\mathbb Z$ and $P(0)Q(0)\ne0$. Its order
at zero is $3m$, so $t\notin k(Z)$.
