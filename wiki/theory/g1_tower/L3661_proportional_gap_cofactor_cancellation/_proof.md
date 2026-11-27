---
name: theory/g1_tower/L3661_proportional_gap_cofactor_cancellation/_proof
desc: A geometric Vandermonde cofactor isolates cancellation and its full even-content loss.
tags: []
sources: []
created: 2026-10-27T09:13:00Z
updated: 2026-10-27T09:13:00Z
---

# theory/g1_tower/L3661_proportional_gap_cofactor_cancellation/_proof

***

Use the original bank, clocks and $T_l$ of L3660. Write
$X=2^{13}/a^{10}$ and
$V_n(s)=T_n(s,\ldots,s+n-1)+n/2$ for $20\mid n$.
The monic polynomial $f_{n,s}$ is $P_{n,s}/\operatorname{lc}(P_{n,s})$;
the leading coefficient in the denominator is odd by L3660.
Thus every $f_{n,s}$ has dyadically integral coefficients.

## Exact prefix cofactor

The homogeneous pencil factors as

$$
A_{i+10j}=A_iA_{10j}2^{-10}X^{-ij}.
$$

In a contiguous window, divide the homogeneous determinants of
the prefix $n$-square block and the bottom $r$-square block by
the full $(n+r)$-square determinant. The row and column factors
cancel, and the cross factors in the geometric Vandermonde give

$$
C_{n,r}:=
\frac{\det A_n\det A_{\mathrm{bottom},r}}{\det A_{n+r}}
=\prod_{i=1}^n\prod_{j=1}^r(1-X^{i+j-1})^{-1}. \tag{1}
$$

For $r=1$, the mixed-minor expansion of L3660 now gives

$$
f'_{n+1,s}(\rho)=C_{n,1}f_{n,s}(\rho)+E,\qquad
v_2(E)\ge V_n(s)+\delta_n,\qquad
\delta_n=d_{n-1}+g_{n-1}-n/2. \tag{2}
$$

This uses $20\mid n$. Each nonprefix block is at least
$d_{n-1}+g_{n-1}$ above the prefix tropical cost, and the
prefix's internal cancellation costs $n/2$. For $n\ge20$,
$\delta_n>13$. Since $v_2(X)=13$, the first factor of
$C_{n,1}$ is $1+X$ modulo $2^{26}$ and every later factor
is one modulo $2^{26}$. Hence

$$
v_2(C_{n,1}-1)=13,\qquad
v_2(C_{n,1}-(n+1))=v_2(n)\quad\text{if }v_2(n)<13.
$$

Subtracting $(n+1)f_{n,s}$ in (2) proves

$$v_2(Q_{n,s}(\rho))=V_n(s)+v_2(n). \tag{3}$$

This is noncancellation for the combination itself, not an
inference from the roots of its summands.

## Complete dyadic content

Write
$f_{n,s}(\rho+x)=x^n+b_{n,1}x^{n-1}+\cdots+b_{n,n}$.
For every $l\ge1$, the universal mixed-minor bound gives

$$
v_2(b_{n,l})\ge T_l(s,\ldots,s+l-1)\ge T_1(s)=t(s),
\qquad t(s)=R_{10s}+10s=65s^2+141s. \tag{4}
$$

The second inequality follows by increasing $l$: the costs
$e(i,r)$ and $\theta_r$ are nondecreasing, and each added
diagonal term $R_{i+10(s+i)}-10$ is positive for $i\ge1$.
No nonvanishing assertion for other tail-size residues is needed.

For $l=1$, the tail entry $Y_{0,s}$ has exact valuation
$10+10s$ from its first source term. The prefix homogeneous
ratio is $C_{1,n-1}$, a dyadic unit congruent to one modulo two.
Every nonprefix mixed block has at least fourteen extra bits.
Therefore

$$
2^{-t(s)}b_{n,1}\equiv
2^{-t(s)}Y_{0,s}/A_{0,s}\equiv1\pmod2,
$$

independently of $n$. In the coefficient of $x^{n-1}$ of
$Q_{n,s}$, this gives

$$
2^{-t(s)}\big(nb_{n+1,1}-(n+1)b_{n,1}\big)
\equiv n-(n+1)\equiv1\pmod2.
$$

All remaining coefficients are divisible by $2^{t(s)}$ by
(4). The leading degree $n$ has cancelled identically.
Thus $Q_{n,s}$ has degree $n-1$ and exactly the stated
dyadic coefficient ideal. Translation by $\rho\in\mathbb Z_2$
is an invertible integral triangular change of coefficients, so
the ideal is the same in the original $M$ coordinate.

Clear the odd denominators and remove the complete integer gcd.
Its even part is exactly $2^{t(s)}$; all other divisors are
odd and preserve the valuation. Combining this with (3) proves

$$
v_2(Q^*_{n,s}(\rho))=V_n(s)+v_2(n)-t(s).
$$

Equivalently form the integer polynomial
$\operatorname{lc}(P_n)P'_{n+1}-(n+1)\operatorname{lc}(P_{n+1})P_n$
and divide by the gcd of all its coefficients. No divisor
specific to evaluation at $\rho$ is used.

## What remains open

The degree loss and its complete even-content cost are explicit.
They do not make the ordinary norm small. Only a useful complete
norm estimate, followed by substitution of the same positive
integer $M=\rho$, would yield

$$
2^{v_2(Q^*(\rho))}\le |Q^*(M)|\le M^{n-1}\|Q^*\|_1.
$$

All identities retain odd $a$ and both offsets. The $a=5$ chart
still imposes its congruence modulo three. In the constant-depth
cyclic controls the homogeneous grid has rank one, so the monic
determinants of order at least two are undefined. The growing
clock and Vandermonde hypotheses are essential.
