---
name: theory/g0_cycles/L2535_rank_guarded_reset_displacements/_proof
desc: "Positive centered return equations give a height guard and an exact full-conductor sum for cyclic reset movements."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2535_rank_guarded_reset_displacements/_proof

[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_index|Claim]]

***

For a positive exponent word $z$ of length $k$, total $a$ and prefix
sums $a_j$, write

$$
\rho_z=\sum_{j=0}^{k-1}3^{k-1-j}2^{a_j},\qquad
D_z=2^a-3^k,\qquad F_z(x)=\frac{3^kx+\rho_z}{2^a}.
$$

When $D_z>0$, the cyclic root is $\rho_z/D_z$. All rotated
numerators and $D_z$ are odd. The rotation identity
$3\rho_z+D_z=2^{z_0}\rho_{\mathrm{rot}(z)}$ proves each exact
valuation and every adjacent equation, including the last-to-first
edge. Thus a constructed word gives a full literal positive rational
cycle, not merely a seed or a transient. Its conductor is
$D_z/\gcd(D_z,\rho_z)$.

## The aligned source and its peak

Put $c=9/8$, $P=(1,2)$ and $E=(2)$. In the centered coordinate
$Y=x+5$ their maps are

$$
P:Y\longmapsto cY,\qquad
E:Y\longmapsto\frac34Y+\frac32.                    \tag{1}
$$

The original coordinate $X=x-1$ gives
$P:X\mapsto(9X+6)/8$ and $E:X\mapsto3X/4$.
Every cyclic product with at least one P and positive D has a
strictly positive closed X value at every macro boundary: its
multiplier is $3^K/2^A<1$ and its total forcing is positive.
Every intervening odd phase is also above one. In particular all
the centered boundary values in (1) exceed six.

For $V_r=(1,1)(2,1)^{r-1}(3)$ and $W_r=P^rE$,
direct composition gives

$$
F_{V_r}h=hF_{W_r},\qquad h(x)=\frac{7x+2}{9}.       \tag{2}
$$

Their common totals are $(2r+1,3r+2)$. The identity can also be
checked from $\rho_{V_r}=11\cdot9^r-10\cdot8^r$ and
$\rho_{W_r}=15\cdot9^r-14\cdot8^r$. Equivalently,
$F_{W_r}(x)=(3/4)c^r(x+5)-7/2$ and
$F_{V_r}(x)=(3/4)c^r(x+11/3)-5/2$ prove (2).

If the W block enters at x, its largest odd phase is
$S=(3/2)c^{r-1}(x+5)-7$. The V block entered at $h(x)$ has
peak $(7/6)(S+1)$. All its earlier phases are smaller: the
two initial ones increase, each following pair (2,1) increases its
pair peak, and the final three is the reset. Taking maxima gives

$$
M_w=\frac67M_u-1.                                 \tag{3}
$$

Let $Y_i$ be the centered W phase immediately before reset $E_i$.
Since all $r_i\ge1$, the last P in that block has peak
$(4/3)Y_i-7$. Consequently

$$
M_w+7=\frac43Y_{\max},\qquad
M_u+7=\frac76\,\frac43Y_{\max}.                   \tag{4}
$$

## Displacements and the cyclic comparison

Set $t_i=r_i+d_i-d_{i-1}\ge0$, with indices modulo N.
The sum of the t's is R, so the target word has exactly the same
K,A,D. Let $Y_i'$ be its centered phase before $E_i$, and put
$Z_i=c^{-d_i}Y_i'$. Equation (1) gives

$$
\begin{aligned}
Y_i&=\lambda_iY_{i-1}+\frac32c^{r_i},\\
Z_i&=\lambda_iZ_{i-1}+\frac32c^{r_i-d_{i-1}},
\qquad \lambda_i=\frac34c^{r_i}.                  \tag{5}
\end{aligned}
$$

Every multiplier is positive and their cyclic product is
$3^K/2^A<1$. Solving either cyclic recurrence expresses each
entry as a positive sum of its forcing terms, divided by
$1-3^K/2^A$. Since $d_i\ge0$, (5) proves

$$
Y_i'\le c^{d_i}Y_i.                               \tag{6}
$$

Zero target runs cause no missing peak. When $t_i=0$, its reset
is adjacent to the preceding reset and (1), with Y>6, strictly
decreases Y. Thus a largest pre-reset Y occurs after a nonempty P
run. The peak formula in (4) remains valid for the target.
The assumed height guards and (6) now give

$$
M_v+7=\frac43\max_iY_i'
 <\frac43\frac76Y_{\max}=M_u+7.                  \tag{7}
$$

For $d_i\in\{0,1\}$, nonnegative target runs follow from
$r_i\ge1$, and $c<7/6$ gives every height guard. Equations
(3), (4) and (6) give the uniform bound

$$
M_v+7\le\frac98(M_w+7)
=\frac{27}{28}(M_u+7).                            \tag{8}
$$

## One congruence retains every prime power

In the Y coordinate a P has zero forcing numerator and an E has
forcing numerator six. For $T_i=\sum_{j\le i}r_j$ define

$$
B_i=2^{3T_i+2(i-1)}3^{2(R-T_i)+N-i},\qquad S=\sum_iB_i.
$$

Composing (1) gives $\rho_w+5D=6S$.
After displacement, $T_i'=T_i+d_i-d_N$, so the corresponding
centered numerator is exactly

$$
\rho_v+5D=6c^{d_N}\sum_i B_i(8/9)^{d_i}.           \tag{9}
$$

This is a rational identity with denominators supported on two and
three. It includes the cyclic seam; no independent closing condition
has been omitted. Since $G\mid D$ is coprime to six, all these
denominators are units modulo G. Therefore

$$
G\mid\rho_v
\quad\Longleftrightarrow\quad
\sum_iB_i(8/9)^{d_i}=0\pmod G.                    \tag{10}
$$

The aligned identity $9\rho_u=7\rho_w+2D$, together with
$\rho_w+5D=6S$, gives $42S=9\rho_u+33D$.
Thus $7S=0\pmod G$. For binary d, (10) is
$9S-\sum_{d_i=1}B_i=0\pmod G$, equivalently

$$
\sum_{d_i=1}B_i=2S\pmod G.                        \tag{11}
$$

The modulus in (10) and (11) is the entire G, including all prime
powers. Independent congruence witnesses at its factors cannot be
substituted for a single displacement vector.

## Ordinary integrality and the original rank

Same-cell conductors satisfy $q_v\mid q_u$ exactly when
$G\mid\rho_v$. If u is ordinary, $G=D$, and (10) makes every
target phase an ordinary integer, with unit forcing retained.
The target has R>0 copies of P, so all phases exceed one by the
X-coordinate argument. It is nontrivial. Its primitive odd period
is at most K. The source is primitive of period K, and (7) strictly
lowers its maximum. Hence the stated original lexicographic rank
decreases without repeating the source.

The argument is conditional on solving (10). Rational controls
test this selector but do not replace its unknown ordinary-source
case. Negative 3x+1 and positive 3x-1 cycles have D<0, so the
positive cyclic comparison used here does not apply. The native
5x+1 maps do not satisfy (2). Offset-positive sources can admit
this same restricted descent without being excluded: the target
can leave the V grammar. No even-even hypothesis is used.
