---
name: theory/g1_tower/L3506_linear_shallow_burst_exclusion/_proof
title: Original-bank exclusion of linear shallow bursts — proof
desc: Two simultaneous phase cancellations have quadratic precision surplus after every source coefficient and fixed-prefix cost is charged.
tags: []
sources: []
created: 2026-10-27T09:17:05Z
updated: 2026-10-27T09:17:05Z
---

# Original-bank exclusion of linear shallow bursts — proof

## The original bank and exact compression

For run-gap blocks $(d_j,g_j)$, put $S_j=\sum_{i<j}d_i$,
$G_j=\sum_{i<j}g_i$ and

$$
f(x)=1+\sum_{j\ge1}2^{G_{j-1}}(2^{g_{j-1}}-1)x^{S_j}.
$$

This convention is fixed throughout the proof. For the shortcut map
with odd multiplier $p$ and offset $e\in\{1,-1\}$, set
$y=(p-2)x+e$. An odd step sends $y$ to $py/2$ and an even step
sends it to $(y+e)/2$. After $t$ steps with $s_t$ odd steps,

$$
\frac{2^t}{p^{s_t}}y_t
=y_0+e\sum_{\substack{0\le u<t\\u\text{ an even step}}}
\frac{2^u}{p^{s_u}}.
$$

For a single integer orbit the left side tends to zero in $\mathbb Q_2$.
Grouping the even steps by gaps gives $y_0=-e(f(2/p)-1)$, hence
$f(2/p)=-e(p-2)x_0$. In particular $f(2/3)=-x_0$. No changing
finite residue can replace this one integer.

Index complete cells by $n\ge0$. A cell has one run $(D_n,1)$
followed by $h_n$ copies of $(1,1)$. Let $U_n,G_n$ be the odd and
even counts before the cell and put $C_n=2^{G_n}x^{U_n}$. Its
contribution to $f-1$ is
$C_nx^{D_n}\sum_{j=0}^{h_n}(2x)^j$. Since
$C_{n+1}=2^{h_n+1}x^{D_n+h_n}C_n$, multiplication by $1-2x$
and telescoping give the identity

$$
(1-2x)f(x)=1-x+\sum_{n\ge0}C_n(x)(x^{D_n}-x).                 \tag{1}
$$

It holds for arbitrary cell lengths. For this theorem,
$D_n=4n+4$, $h_n=2n+2$, so with $Q=4x^6$, $Y=8x^6$,

$$
C_n=Q^{n(n-1)/2}Y^n,\qquad
F_1=\sum_{n\ge0}C_n,\quad F_2=\sum_{n\ge0}C_nx^{4n},
$$

and $(1-2x)f=1-x+x^4F_2-xF_1$. Only this actual combination
is used; neither phase value is assumed rational.

## A simultaneous auxiliary

Choose $r\ge2m\ge2$. Define

$$
P(t)=\prod_{i=1}^m(1-Q^{r+i}t)(1-x^4Q^{r+i}t)
     =\sum_{j=0}^{2m}p_jt^j,\qquad
a_j=p_jY^jQ^{-j(j+1)/2}.
$$

Every $a_j$ is in $\mathbb Z[x]$: the exponent of $Q$ in each
selected product is at least
$j(r+1)-j(j+1)/2\ge0$. Put

$$
\begin{aligned}
A&=\sum_{j=0}^{2m}a_j,\qquad
B_1&=\sum_{j=0}^{2m}a_j\sum_{n=0}^{r-j}C_n,\\
B_2&=\sum_{j=0}^{2m}a_j\sum_{n=0}^{r-j}C_nx^{4n},\\
A_*&=(1-2x)A,\qquad
B_*&=(1-x)A+x^4B_2-xB_1.
\end{aligned}                                                   \tag{2}
$$

An auxiliary variable $z$ verifies the cancellation without any
value assumption. The coefficient of $z^n$ in
$(\sum a_jz^j)(\sum C_nz^n)$ is $C_nP(Q^{-n})$; for the
second phase it is $C_nx^{4n}P(Q^{-n}x^{-4})$. Both vanish
for $r<n\le r+m$. Consequently the residual $A_*f-B_*$ is
the difference of the two remaining tails beginning at $r+m+1$.

## Exact order and degree

For odd $p$, $v_2(Q(2/p))=8$ and $v_2(Y(2/p))=9$.
At $n\ge r+m+1$, every nonconstant term inside the factors of
$P(Q^{-n})$ has strictly negative valuation, including those with
the extra $x^4$. Thus the $-xF_1$ contribution has exact order

$$
t_1(n)=8\left[\frac{n(n-1)}2+2m(r-n)+m(m+1)\right]+9n+4m+1.
$$

The $x^4F_2$ contribution has order $t_1(n)+4(n-2m)+3$,
which is larger. Also $t_1(n+1)-t_1(n)=8(n-2m)+9>0$.
The first remaining contribution uniquely has least order, namely

$$
T=8\left[\frac{r(r+1)}2+rm-\frac{m(m+1)}2\right]
  +9(r+m+1)+4m+1.                                             \tag{3}
$$

To check degree without suppressing coefficient costs, the largest sum
of the $i$ indices among $j$ chosen roots of $P$ is
$jm-\lfloor(j-1)^2/4\rfloor$, with $\lceil j/2\rceil$
extra factors $x^4$. This holds because successive root degrees
interlace: $6(r+i)<6(r+i)+4<6(r+i+1)$. Therefore

$$
\deg\left(a_jC_{r-j}x^{4(r-j)}\right)
=6\left[\frac{r(r-1)}2+jm-\left\lfloor\frac{(j-1)^2}4\right\rfloor\right]
 +6r+4\left(r-\left\lfloor\frac j2\right\rfloor\right).
$$

This increases strictly up to $j=2m$, where the last increment is
$6-4=2$. Hence the top degree of $B_2$ is unique. The term $x^4B_2$
exceeds $xB_1$ by $4(r-2m)+3$, and exceeds $\deg A_*$ as well.
The exact degree of the pair in (2) is

$$
L=6\left[\frac{r(r-1)}2+m^2+m\right]+6r+4(r-m)+4.             \tag{4}
$$

Set $r=4k$, $m=k$. Equations (3) and (4) become
$T_k=92k^2+61k+10$ and $L_k=54k^2+30k+4$.

## Literal coefficient norm and nonvanishing

Write $q=2/3$, $Q_0=256/729<1$, $Y_0=512/729$ and
$|P|_q=\sum_i|P_i|q^i$. Each selected root in $p_j$ has real
value at most $Q_0^{r+1}$. Since
$j(r+1)-j(j+1)/2\ge j(r-m)$ for $j\le2m$,

$$
\sum_{j=0}^{2m}|a_j|_q
\le(1+Y_0Q_0^{r-m})^{2m}=1+\delta_{r,m}.                       \tag{5}
$$

Along $r=4k,m=k$, $\delta_{r,m}\to0$. Both positive real series
$F_i(q)$ converge. At degree $L$, set
$D_L(P)=3^L|P|_q$. Triangle inequalities on (2) give, for fixed $b$,

$$
bD_L(A_*)+D_L(B_*)
\le3^L(1+\delta_{r,m})
 \left[b(1+2q)+1+q+q^4F_2(q)+qF_1(q)\right].                 \tag{6}
$$

This is a bound on the entire coefficient norm, before evaluation
cancellations. The right bracket is independent of $k$, and the factor
$1+\delta_{r,m}$ is bounded. Further, $A(q)\to1$. The $j=0$
truncation in $B_i$ tends to $F_i(q)$, and the other summands have
total absolute value at most $\delta_{r,m}F_i(q)$. Thus

$$
A_*(q)\longrightarrow-1/3,\qquad
B_*(q)\longrightarrow(1-2q)f(q)<0.                           \tag{7}
$$

Here the real $f(q)$ is positive and finite by (1) and convergence
of its positive cell sums. It is used only for these signs.

If the same positive integer $x_0$ realized the tape, then
$C_k=-3^{L_k}(x_0A_*(q)+B_*(q))$ would be a nonzero ordinary
integer for all sufficiently large $k$, of exact dyadic order $T_k$.
Equation (6) bounds $|C_k|$ by $C_{x_0}3^{L_k}$. But $3^5<2^8$
and

$$
T_k-\frac85L_k=\frac{28k^2+65k+18}{5}\longrightarrow\infty,   \tag{8}
$$

contradict $|C_k|\ge2^{T_k}$. The real and dyadic series values
are never equated.

The evaluated coefficient $3^LA_*(q)$ is odd: $A$ has constant
term one and every other evaluated term is even. Thus the complete
evaluated content is odd and its division cannot consume the order.
There is also an exact optional source simplification. At $x=1/2$,
$C_nx^{D_n}=C_{n+1}/2$, so
$B_*(1/2)=\tfrac12\sum_j a_jC_{r+1-j}=0$ by the first
vanished phase equation. Gauss's lemma gives $1-2x\mid B_*$
in $\mathbb Z[x]$. Dividing both sources by this factor preserves
dyadic order and lowers the degree by one. The proof already succeeds
with the full costs before division; any quotient uses its own full norm.

## Finite prefixes and H1

After $n=r+m+1$ complete cells, $U_n+G_n=4n^2+5n$. This is a
lower bound on the valuation of any continuation's unknown contribution
to $f$. At $r=4m$ its excess over $T$ is $8m^2+4m-1>0$.
Since $A_*(2/p)$ is a dyadic integer, the first $5k+1$ cells determine
the exact residual order for every continuation. The infinite model
was only used to construct a source that this finite prefix certifies.

For a fixed earlier prefix with odd count $S$, even count $G$ and
bank polynomial $P_0$, put $H=P_0-2^Gx^S$. The exact transport is

$$
f_{\rm full}=H+2^Gx^Sf_{\rm tail},\qquad
A_{\rm full}=A_*,\qquad
B_{\rm full}=A_*H+2^Gx^SB_*.
$$

The order increases by $S+G$, the degree by at most $S$, and

$$
U_b({\rm full})\le
D_L(A_*)[b3^S+D_S(H)]+2^{S+G}D_L(B_*).                        \tag{9}
$$

The new cost is still at most a fixed constant times $3^{L+S}$.
Also $B_{\rm full}(q)\to- f_{\rm full}(q)/3<0$, so the same
argument excludes every fixed-prefix extension while retaining its
original integer. The formula allows a prefix ending inside an odd or
even run: the finite even-step sum defines $P_0$ directly.

Finally, pd means that $3d_t-2t$ is at least every later such score,
where $d_t$ is the number of consecutive odd letters from $t$.
In cell $s\ge1$, a point in its long run with remaining depth $u$
is $u+1+4s$ steps before the next long anchor of depth $4(s+1)$.
A necessary condition to be pd is therefore $5u\ge4s+10$.
Depth-one and zero points in its filler are beaten by that next anchor.
Depths are $O(\sqrt t)$, so the future discounted score tends to
minus infinity. Its maximum is attained after every time, yielding
cofinal pd times, whose depths tend to infinity by the preceding bound.
A finite prefix does not affect this conclusion.

## Scope and arithmetic controls

For multiplier five the valuation formulas remain valid but the literal
height uses $5^L$, and $5^{54}>2^{92}$ reverses the leading surplus.
For offset $-1$, the bank identity has the opposite sign; the same-sign
argument in (7) no longer excludes positive banks. These are the exact
places where the plus-three specialization enters. The admissible root
$7$ of $\Delta(s)=9(s-7)/4096$ is retained in the controls.

The complete-cell sources do more here than one strict local window of
[[theory/g1_tower/L3505_local_gaussian_window/_index|L3505]]. There is no such window with $m\ge2$ on this word.
A window with $m=1$ starts at the last shallow run of cell $s$ and has
$A=1-2x$, $L=3s^2+s$, $T=4s^2+5s+1$. Its highest numerator
coefficient is a power of two, so its evaluated content with
$3^LA(q)=-3^{L-1}$ is one. Its norm is at least $3^{L-1}$ and
its gain is at most $2^T/3^{L-1}\to0$, since $2^4<3^3$.
This comparison does not rule out combinations of local sources.
