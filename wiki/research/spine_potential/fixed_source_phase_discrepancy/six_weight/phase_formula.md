---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/phase_formula
desc: "An exact Bernoulli phase expansion and parity update retain the positive zero lift, ordered first moment and both child cuts."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/phase_formula

The precise identity is
[[theory/models_computation/pair_trace/L7786_six_weight_phase_identity/_index|L7786]].
For each length-$n$ parity word, let $(r,q,o)$ describe its positive
endpoint progression $r+q\mathbb Z_{\ge0}$, where $q=3^o$ and
$1\le r\le q$. In particular a zero residue has the positive lift $r=q$.
The empty word is $(1,1,0)$. Appending an even or odd branch gives

$$
r_E=\frac{r+q\mathbf1_{r\text{ odd}}}{2},\quad q_E=q,
\qquad
r_O=\frac{3(r+q\mathbf1_{r\text{ even}})+1}{2},\quad q_O=3q.
$$

These progressions enumerate the ordinary positive inverse sources
exactly. With $B_2(t)=\{t\}^2-\{t\}+1/6$, define

$$
A_n=\sum_w6^{o_w}\left(\frac12-\frac{r_w}{q_w}\right),\qquad
Q_n(R)=\frac12\sum_w6^{o_w}q_w
 \left[B_2(r_w/q_w)-B_2((R-r_w)/q_w)\right].
$$

Then

$$
K_n(R)=\frac{3^n}{2}R^2+RA_n+Q_n(R). \tag{PH}
$$

Every signed phase remains before any absolute value. If
$s_w=R-r_w-q_w\lfloor(R-r_w)/q_w\rfloor$, an equivalent form is

$$
2Q_n(R)=\sum_w2^{o_w}
 [r_w^2-q_wr_w+q_ws_w-s_w^2].
$$

The desired window inequality is exactly

$$
RA_n+Q_n(R)<\frac R2(6^h-3^nR). \tag{SIGNED}
$$

It is open. The two terms on its left cannot be bounded independently
by their magnitudes in the tested sufficient norms.

## Derivation and transport

For $t=(R-r)/q\ge-1$, direct summation of the finite arithmetic progression gives

$$
\sum_{\ell\ge0}(R-r-q\ell)_+
=\frac{R^2}{2q}+R\left(\frac12-\frac rq\right)
 +\frac q2\left[B_2(r/q)-B_2((R-r)/q)\right].
$$

This includes $0\le R<r$, where the sum is zero. One way to verify every
cut is to write the left side as
$q[t^2+t+\{t\}(1-\{t\})]/2$ for $t\ge-1$.
Summing the identity over words proves PH, since
$\sum_w6^{o_w}/q_w=\sum_w2^{o_w}=3^n$.

Let $Z_n(x)=\sum_{T^n(m)=x}6^{o_n(m)}$. It is periodic modulo $3^n$,
with complete-period mass $9^n$, and

$$
Z_{n+1}(x)=Z_n(2x)+6\mathbf1_{x\equiv2\pmod3}Z_n((2x-1)/3).
$$

For $S_n=\sum_{r=1}^{3^n}(-1)^{r+1}Z_n(r)$,

$$
A_{n+1}=\frac72A_n+\frac54S_n-3^n,\qquad A_0=-\frac12.
$$

To see the sign, the two children of a word contribute
$\tfrac72 6^o(\tfrac12-r/q)+\tfrac54 6^o(-1)^{r+1}-6^o/q$.
Each odd-length progression inside a complete period has alternating
sum $(-1)^{r+1}$, so its word sum is precisely $S_n$.

Let $W_n(t)$ be the same hinge as $K_n(t)$ with even endpoint weight
minus odd endpoint weight; extend both hinges by zero for $t\le0$.
The exact two-child identity is

$$
K_{n+1}(R)=\tfrac14 K_n(2R)+\tfrac92 K_n((2R-1)/3)
 +\tfrac14W_n(2R)-\tfrac92W_n((2R-1)/3). \tag{TR}
$$

The affine $-1/3$ cut has not been discarded. The even identity
$(R-x/2)_+=\tfrac12(2R-x)_+$ and the odd identity
$6(R-(3x+1)/2)_+=9((2R-1)/3-x)_+$ prove TR.
There is no collision subtraction here because $Z_n$ sums sources
linearly; it does not take their maximum.

## Bulk decay and the controls

At a window the normalized bulk is

$$
\frac{3^nR}{2\,6^h}=\frac j2(3/2)^n2^{-h}
\le\frac j2\rho_3^n,
\qquad \rho_3=(3/2)2^{-\log_3 2}<1.
$$

For example $\log_3 2>5/8$ gives $\rho_3^8<6561/8192<1$.
This pays the mean, not SIGNED. The exact sign failure and absolute
norm failure are in the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/summary_failures|failure analysis]].

For the $5x+1$ map with the same weight six, the density factor is
$1+6/5=11/5$. At $U=5^h/2^n>1$ the analogous normalized bulk bound has
factor

$$
\rho_5=(11/10)(5/6)^{\log_5 2}
>(11/10)\sqrt{5/6}>1,
$$

because $\log_5 2<1/2$ and the square of the latter expression is
$121/120$. Thus the fair-reference decay is lost. Its source-tail
exponent $\log_5 6$ also fails the inequality $\alpha>8/5$ used for the
cubic decay. No assertion about a divergent five-map orbit is needed.
