---
name: theory/g1_tower/L3658_proportional_gap_centered_estimate/_proof
desc: Tropical packet optimization and an exact Bernstein certificate for the sufficient rate.
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:40:00Z
---

# theory/g1_tower/L3658_proportional_gap_centered_estimate/_proof

***

Use the clocks, affine sequence and notation on the claim card.
All valuation statements allow the value $+\infty$ when a determinant
vanishes. Integer nonvanishing is supplied separately by L3656.

## Least tail packets


Order the source nodes as $\beta_0,\alpha_1,\beta_1,\alpha_2,\ldots$.
For node index $r\ge0$, set $k=\lfloor(r+1)/2\rfloor$,
$\delta=1$ if $r$ is even and zero otherwise, and

$$
\theta_r=13k+10\delta,\quad
h(m,r)=S_{m+k+\delta}-S_m,\quad
e(m,r)=G_{m+k}-G_m+h(m,r).
$$

These are the exponents from
[[theory/g1_tower/L3650_proportional_gap_normalization/_proof|the two source families in the normalized dyadic tail]].
For increasing nodes $r_0<\cdots<r_{n-1}$, a Cauchy--Binet
term has valuation at least

$$
\sum_{j<n}\bigl[e(s+n-1-j,r_j)+(n-1-j)\theta_{r_j}\bigr]
 =\sum_{j<n} e(s+11(n-1-j),r_j).                         \tag{1}
$$

Indeed,
$e(m+1,r)-e(m,r)=g_{m+k}-g_m+k+\delta$ is nondecreasing
in the ordered nodes. Its increase is one from $\alpha_k$ to
$\beta_k$, and $g_{m+k+1}-g_{m+k}\ge0$ at the other step.
Thus the reverse row assignment minimizes the determinant's
term valuation. The source-node Vandermonde has the exact
valuation in (1), since the $\theta_r$ strictly increase.
The equality uses the ten-step bilinear clock identities.
The infinite expansion converges in $\mathbb Q_2$, since
$e(m,r)$ grows quadratically in $r$ for each fixed $m$.
The minimum of (1) therefore bounds $v_2(D_{n,s}(\rho))$ below,
allowing the value $+\infty$.

The finite dynamic program minimizes (1) without presuming the
first $n$ nodes. A valid cutoff is
$2\max(1,-s+20)+n$: beyond the first term of this cutoff every
individual cost is strictly increasing in its node index.
If the last chosen node were past the cutoff, a last gap and its
following block could be shifted left to lower the cost.
An independent assignment calculation checks the reverse matching.

At $s=-3n$:

| n | Tropical minimum | Number of minimizing packets |
| --- | ---: | ---: |
| 8 | 286 | 3 |
| 12 | 611 | 9 |
| 16 | 1028 | 27 |
| 20 | 1521 | 81 |
| 40 | 4393 | 19683 |

The chosen minimizing packet at $n=12,s=-36$ has additional
valuation six, hence value order 617, but the full raw determinant
has order 616. Thus the extra cancellation in one chosen least
packet cannot be transferred to the full determinant. The first
$n$ nodes have tropical cost 923 there, so the uncentered
first-packet formula also cannot be reused.

## All-order tropical rate

Fix $c\ge0$ and take $s=-cn+O(1)$. Put $t=j/n$, $z=k_j/n$.
The leading cost integrand in (1) is

$$
\frac{13}{10}(11-c-11t)z+\frac{13}{20}z^2.
$$

Ordered nodes require $z\ge t/2+O(1/n)$. Its pointwise minimizer
is $z(t)=\max(t/2,c-11+11t)$, whose slope is at least $1/2$.
Rounding to ordered nodes is therefore feasible and changes the
total by only $O(n^2)$. Integration gives the exact leading
tropical minimum $T(c)n^3+O(n^2)$, where

$$
T(c)=
\begin{cases}
299/240-13c/40,&0\le c\le1/2,\\
299/240-13c/40-13(c-1/2)^3/630,&1/2\le c\le11,\\
-(13/20)(c^2-11c+121/3),&c\ge11.
\end{cases}
$$

This is a lower bound on the actual dyadic valuation, not an exact
value theorem. L3656 removes the need for exactness under the
hypothesis of a compatible positive integer bank.

## What the retained estimates imply

Let $\alpha=\log_2 3$, $N(c)=c^2-11c+121/3$ and let $Q(c)$
be L3657's formal-content coefficient. Its odd divisor is

$$
E_n(a)=\prod_{1\le m<n/3}(a^{10m}-2^{13m})^{n-3m},
\qquad \log_2 E_n(a)=(5\log_2 a/27)n^3+O(n^2).
$$

For a sufficiently large dyadic clearing factor the polynomial
$2^K a^{-Q_{n,s}}D_{n,s}/E_n(a)$ is integral.
The clearing factor contributes equally to value valuation and
log-height. Combining the valuation lower bound with the full raw
norm upper bound and these proved divisors gives the cubic
coefficient

$$
F(c)=T(c)-(\alpha/2-13/20)N(c)+\alpha Q(c)+5\alpha/27.   \tag{2}
$$

**This is a coefficient of a lower estimate for the margin.**
It is not an upper bound on the actual primitive margin.
Extra content or extra dyadic cancellation could improve it.

Nevertheless (2) is less than $-3/2$ for every $c\ge0$, so these
estimates do not supply an integer-exclusion proof at any center.
The exact sign certificate writes $F=A+\alpha B$, with
$B=Q+5/27-N/2<0$, uses $\alpha>19/12$ from $3^{12}>2^{19}$,
and checks the Bernstein coefficients of both $B$ and
$A+(19/12)B+3/2$ on the 44 quarter intervals in $[0,11]$.
All are strictly negative. For $c\ge11$,
$F=\alpha(5/27-N/2)$ decreases and is already below $-3/2$.
The largest numerical value of (2) is approximately $-1.56534$
near $c=2.59748$; the sign proof uses rational arithmetic only.

At $n=16,s=-48$, the odd content excluding powers of three has
1307 bits; $E_n(3)$ has 1186 bits and the quotient has 122.
At $n=20,s=-60$ these numbers are 2533, 2326 and 207.
No upper bound on the complete extra content follows from them.
