---
name: theory/g1_tower/L3659_proportional_gap_affine_norm/_proof
desc: Dominant signed sources, deletion cofactors, complete normalization and a neighboring-gcd upper divisor.
tags: []
sources: []
created: 2026-10-27T09:13:00Z
updated: 2026-10-27T09:13:00Z
---

# theory/g1_tower/L3659_proportional_gap_affine_norm/_proof

***

Use the clocks and sums in the statement. First take $\eta=1$.
Changing its sign substitutes $-M$, up to an overall determinant
sign, and preserves all absolute norms, contents and valuations.

## The forty signed sources

Put $\delta_j=v_{j+1}-v_j$ and

$$
X=2^{13}/a^{10},\quad R=X^{40},\quad T=2^{15}X^{41},
\quad c=16/a^{10},\quad u_r=2^{E_r}/a^{D_r}.
$$

The period-ten clock of L3650, grouped in periods of twenty, gives

$$
\delta_j=R^{j(j-1)/2}\sum_{r=0}^{19}
u_r\left[2^{g_r}(TX^{2r})^j-(TX^{2r}/64)^j\right]. \tag{1}
$$

The forty nodes $t_s$ are $TX^{2r}$ and $TX^{2r}/64$;
their coefficients $c_s$ are $2^{g_r}u_r$ and $-u_r$.
The largest node $T$ has coefficient $c>0$.
The naive positive-source, ordered-cluster argument is unavailable:
at $a=3$ a ratio between adjacent rows is
$\kappa=64X^2=2^{32}/3^{20}>1$, giving a negative Vandermonde
factor. An absolute estimate handles that overlap.

For every real $a\ge3$, the following rational inequalities hold:

$$
\begin{gathered}
\sum_{r=1}^{19}2^{g_r}u_r/c<1/4,\qquad
\sum_{r=0}^{19}u_r/c<1/12,\qquad X^2<1/50,\quad 1/64<1/50,\\
R<1/100,\quad T<1/100,\quad
\frac{1+\kappa}{1-\kappa R/(1-R)}<9/4,\qquad
1-R/(1-R)>99/100,\qquad \frac{5c/4}{1-T}<1/3.
\end{gathered} \tag{2}
$$

The evidence checks each inequality exactly at $a=3$.
Every positive term requiring an upper bound is nonincreasing in $a$;
the denominators displayed as positive increase. This supplies the
whole domain, rather than a finite numerical extrapolation.

## The dominant source controls the real determinant

Define

$$
J_m=\det(\delta_{i+j})_{0\le i,j<m}
=(-1)^{m(m-1)/2}c^mT^{m(m-1)}R^{m(m-1)(m-2)/2}F_m.
$$

Multilinearity in the rows, followed by the Vandermonde formula,
gives the exact finite sum

$$
F_m=\sum_{s_0,\ldots,s_{m-1}}
\prod_i\left[\frac{c_{s_i}}c
                 \left(\frac{t_{s_i}}T\right)^{m-1}\right]
\prod_{i<j}\left[1-R^{j-i}\frac{t_{s_j}}{t_{s_i}}\right]. \tag{3}
$$

The all-largest-source term is
$V_m=\prod_{k=1}^{m-1}(1-R^k)^{m-k}$, with
$(99/100)^m<V_m\le1$. Each gap-$k$ absolute factor is at most
$1+\kappa R^{k-1}$. Hence every absolute Vandermonde product is
at most $C^m$, where

$$
C\le\prod_{k\ge1}(1+\kappa R^{k-1})
\le\frac{1+\kappa}{1-\kappa R/(1-R)}<9/4.
$$

The total absolute weight of the nonleading sources in one row
is at most $A_m=(1/3)50^{-(m-1)}$, by (2). Consequently

$$
|F_m-V_m|\le(9/4)^m\big((1+A_m)^m-1\big). \tag{4}
$$

For $m\ge2$, use $(1+A_m)^m-1\le mA_m(1+A_m)^{m-1}$
and $(1+A_m)^{m-1}<101/100$. Dividing the bound by
$(99/100)^m$ gives at most $(101/6)m/22^m<1/10$.
The last expression decreases from $m=2$ onwards. Thus

$$
(9/10)(99/100)^m<F_m<11/10. \tag{5}
$$

In particular $J_m$ is nonzero and has the displayed sign.

## Both coefficients, including the constant coefficient

Let $n=m+1$ and $H_n(M)=a_nM+b_n$.
After subtracting each row from the next, let $M_{m,l}$ denote
the $m$-square delta minor keeping columns $\{0,\ldots,m\}\setminus\{l\}$.
Expansion along the first row yields

$$
a_n=\sum_l(-1)^lM_{m,l},\qquad
b_n=\sum_l(-1)^lv_lM_{m,l},\qquad M_{m,m}=J_m. \tag{6}
$$

For $l=m-k$, the same source expansion introduces the elementary
symmetric function $e_k(R^it_{s_i})$ and the column factor
$R^{\binom m2-\binom{m-k}2}$. Since $t_{s_i}\le T$,

$$
e_k(R^it_{s_i})\le
\frac{T^kR^{k(k-1)/2}}{\prod_{j=1}^k(1-R^j)}.
$$

The absolute source sum divided by $F_m$ is less than $3^m$,
using (2), (5) and $1+A_m\le151/150$. The reciprocal product
of the geometric factors is less than two. Therefore

$$
\left|\frac{M_{m,m-k}}{J_m}\right|
\le2\,3^m(TR^{m-1})^k,\qquad
\epsilon_m:=\sum_{l<m}\left|\frac{M_{m,l}}{J_m}\right|
\le\frac{2\,3^mTR^{m-1}}{1-TR^{m-1}}<1/2. \tag{7}
$$

The final bound follows at $m=2$ from (2) and decreases thereafter.
Also (1) and (2) give $0<v_l<(5c/4)/(1-T)<1/3$ for $l>0$.
Equation (6) now proves

$$
1/2<\theta_n:=\frac{|a_n|+|b_n|}{|J_{n-1}|}<3
\qquad(n\ge3). \tag{8}
$$

Thus the constant coefficient has been bounded as well as the slope.

## Complete denominator and dyadic content

The sample clocks are

$$
W_j=E_{20j}=260j^2+282j,\qquad
I_j=D_{20j-1}=200j^2+190j.
$$

For $a=3$, the last summand of $v_j$ has $g_{20j-1}=6j+3$,
so $2^{g_{20j-1}}-1$ is a 3-adic unit. It has strictly greater
pole order than every earlier summand. Hence $v_a(v_j)=-I_j$.
The same holds for $a=5$, since $6j+3$ is odd and $2$ has order
four modulo five.

Strict convexity of $I_j$ makes the diagonal assignment, with $M$
at $(0,0)$, the unique largest pole in $a_n$. Thus the minimal
common denominator exponent is

$$
\mathcal D_n=\sum_{i<n}I_{2i}=n(n-1)(800n+170)/3.
$$

The integer $a^{\mathcal D_n}a_n$ is a unit at the prime $a$.
For $b_n$, the diagonal term is zero since $v_0=0$, and every
other permutation has smaller pole, so $a^{\mathcal D_n}b_n$
is divisible by $a$. The full coefficient gcd is coprime to $a$.

For completeness the dyadic argument of L3162 only uses that the
denominators are odd. In $\mathbb Q_2$, $\rho=-\lim v_j$ and
$v_2(v_j+\rho)=W_j$. Strict convexity of $W_j$ makes the
reverse assignment uniquely least in the tail determinant, giving
$v_2(H_n(\rho))=nW_{n-1}$. In the slope cofactor the reverse
assignment gives $(n-1)W_{n-2}$, with no cancellation; since
$\rho$ is odd and the value of the full pencil is higher,
the constant coefficient has this same valuation. Consequently
the complete even content is $2^{e_n}$, where

$$
e_n=(n-1)W_{n-2},\qquad
v_2(P_n(\rho))=nW_{n-1}-(n-1)W_{n-2}
=780n^2-1256n+476. \tag{9}
$$

Write the actual full content as $2^{e_n}G_n$.
Then $\gcd(G_n,2a)=1$; no generic divisor replaces $G_n$.
Substitute $J_{n-1}$ from (3) into (8), multiply by
$a^{\mathcal D_n}$ and divide by this full content. Collecting
the powers of two and $a$ gives exactly

$$
\|P_n\|_1=
\frac{2^{6n^2-14n+8}
a^{(200n^3+1740n^2-3110n+1170)/3}}{G_n}
F_{n-1}\theta_n. \tag{10}
$$

## A neighboring upper divisor

The determinant identity for consecutive Hankel pencils gives
$a_{n+1}b_n-a_nb_{n+1}=J_n^2$; it also follows by applying
the bordered-minor identity after the row differences in (6).
Let $N_m$ be the odd part of the numerator of $J_m$ in lowest
terms. All denominators are powers of $a$, while $G_n$ is
coprime to $2a$. Taking valuations prime by prime gives

$$
G_nG_{n+1}\mid N_n^2,\qquad
G_n\mid\gcd(N_{n-1},N_n)^2. \tag{11}
$$

This is an upper divisor for the actual projected content, not
an asymptotic estimate for it.

## Scope and the open supplier

For $\alpha=\log_2 3$, equations (9) and (10) give

$$
v_2(P_n(\rho))-\log_2\|P_n\|_1
=\log_2G_n-\frac{200n^3+1740n^2-3110n+1170}{3}\alpha
+774n^2-1242n+468-\log_2(F_{n-1}\theta_n).
$$

The last term is $O(n)$ by (5) and (8). A useful cofinal
subsequence necessarily has
$\limsup\log_2G_n/n^3=(200/3)\alpha$.
At that cubic boundary, the sufficient sharper condition is

$$
\limsup_n
\frac{\log_2G_n-(200/3)\alpha n^3}{n^2}
>580\alpha-774.
$$

Both content assertions remain open. The value-height inequality
uses a positive integer only when the same original $M=\rho$
is substituted: $2^{v_2(P_n(\rho))}\le |P_n(M)|\le M\|P_n\|_1$.
The real series has played no role in that identification.
The sign control preserves these statements for this growing tape.
The multiplier-five chart still requires $2^dM\equiv\eta\pmod3$.
The constant-depth cyclic controls do not have strictly convex
sample clocks, so this argument does not exclude them.
