---
name: theory/models_computation/burst_compression/L4493_source_quotient_interface/_proof
title: "Integral source-pair interface for binary ramps: proof"
desc: "Exact arguments with the original prefix costs and all integrality conditions retained."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# Integral source-pair interface for binary ramps: proof

***

Put $q=8/9$, $z=128/243$, $C_j=\sum_{a<j}\epsilon_a$ for one binary word,
and

$$F(X)=\sum_{j\ge0}q^{\binom j2+C_j}X^j,\quad M=18n,\quad N=2n+1,
\quad u_h=\binom h2+C_{M+h}-C_M.$$

The full support is $0\le k\le2n$, not a terminal subwindow. Set

$$m_i(r)=\sum_{k=0}^{2n}r_kq^{u_{i-k}},\quad
\Lambda=\{r\in\mathbb Z^N:m_1(r)=\cdots=m_n(r)=0\},$$

$$Q_r(X)=\sum_kr_kq^{kM}X^k,\quad P_r=[Q_rF]_{\le M},\quad
(A_r,B_r)=3^E(P_r(z),Q_r(z)),$$

$$E=328n^2+106n,\quad V=540n^2+160n+7,\quad
R_n=9^{n^2+1}2^{16n^2}.$$

A vector is **paid** when its sup norm is at most $R_n$.
The entire prefix is included in $P_r$, and the factor $3^E$ is never dropped.

## Rank and the original integer consumer

The coefficient valuations of $F$ have consecutive slopes
$3(j+\epsilon_j)$, each repeated at most twice. The zero-block argument in
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_proof|the proof of L4471]]
therefore applies at $M=18n$: a nonzero polynomial of degree $h$ cannot
give $h+2$ consecutive zero coefficients of its product with $F$, beyond
its first nonzero coefficient. A dependence of the $n$ gap rows would
give $2n+1$ zeros from a polynomial of degree at most $n-1$.
A dependence of the two evaluation functionals on their kernel gives,
after adjacent-column subtraction, $2n$ zeros at indices
$M-n+1,\ldots,M+n$ from a nonzero polynomial of degree at most $n$.
These blocks are beyond degree $n$ and $2n\ge n+2$. Thus $\Lambda$ has
rank $n+1$, and its pair image has rank two. This checks the changed
anchor rather than importing the $M=8n$ statement verbatim.

For completeness the denominator exponents of $q^{\binom j2+C_j}z^j$
are $D_j=j^2+4j+2C_j$. Every term of $3^EP_r(z)$ is integral since
$k(2M+5)+D_{M-k}\le E$; the largest upper bound occurs at an endpoint,
and its endpoint values are $M^2+6M=324n^2+108n\le E$ and $2n(2M+5)+(16n)^2+6(16n)=E$.
Also $B_r$ is integral. Since $0<q,z<1$ and $q^Mz<z$,

$$|P_r(z)|\le\frac{\|r\|_\infty}{(1-z)(1-q^Mz)}<5\|r\|_\infty,
\qquad |Q_r(z)|<5\|r\|_\infty.$$

The gap equations kill coefficients $M+1,\ldots,M+n$ of $Q_rF$.
Writing $c=C_M$, every later contribution has two-adic valuation at least

$$3\left(\binom M2+c+M(n+1)\right)+7(M+n+1)
\ge V.$$

Indeed the remaining local exponent $u_{i-k}$ is nonnegative, even when
$i-k<0$, and the common exponent increases with $i$.
Thus $v_2(B_rF(z)-A_r)\ge V$. This is the full original-source consumer
used by [[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476's short relation]].
For fixed $w\in\mathbb Z$ with $F(z)=w$ in $\mathbb Q_2$, every paid pair
has $A_r=wB_r$ at all sufficiently large $n$, because

$$|A_r-wB_r|\le5(|w|+1)R_n3^E<2^V.$$

The last inequality holds cofinally: $V-\log_2(5R_n3^E)>n^2/2$
for $n\ge25$. For an exact elementary bound use
$3^{200}<2^{317}$ and $5<8$, obtaining the lower bound
$(95n^2-801n+83)/100>n^2/2$ for $n\ge25$. The final difference has positive coefficients when expanded at $n=25$.
This is not a single finite threshold valid for unbounded $w$.
Complete pair-gcd division improves the margin by
$\log_2g-v_2(g)\ge0$, rather than being silently assumed free.

## Exact integral removal of the zero pair

Let $a=2^{3M+7}$, $b=3^{2M+5}$, and $p(X)=bX-a$ in the column-index
variable. If $A_r=B_r=0$, then $r(a/b)=0$. The polynomial $p$ is
primitive, so Gauss's lemma gives $r=p s$ with integral $s$ supported
on $0,\ldots,2n-1$. Exactly,

$$P_r(z)=-a\operatorname{coeff}_{X^M}(Q_sF)z^M,\qquad
m_i(r)=b m_{i-1}(s)-a m_i(s).$$

The first identity makes $m_0(s)=0$, and the second inductively gives
$m_1(s)=\cdots=m_n(s)=0$. Conversely these conditions imply $ps$ has
zero pair and all gap rows. Thus, writing
$\Lambda_{\rm flat}=\Lambda\cap\{r_{2n}=0\}$ and
$S_0=\Lambda_{\rm flat}\cap\{m_0=0\}$,

$$\Lambda_0:=\{r\in\Lambda:A_r=B_r=0\}=pS_0.$$

If $|s_j|=\|s\|_\infty$, then
$r_{j+1}=bs_j-as_{j+1}$ gives
$(b-a)\|s\|_\infty\le\|r\|_\infty$; here $b>a$ and absent
coefficients are zero. Division therefore preserves a paid bound and
lowers degree. Repeated division terminates at a nonzero paid vector
with nonzero pair. L4476 provides the starting nonzero relation with
norm at most $9^{n^2+1}(2n+1)^7\le R_n$ for $n\ge2$.
Six directions or a complete short basis are unnecessary for this conclusion.

## A sufficient three-adic head test

Suppose the first live head row is $-J$: $m_0,\ldots,m_{1-J}$ vanish
and $m_{-J}\ne0$, with $J+2n\le M-2$. Define

$$\tau=\min_k\{v_3(r_k)-2u_{-J-k}\},\quad
\delta=v_3(m_{-J}(r))-\tau,\quad \mu=2M+3-2J-4n.$$

If $\delta<\mu$ and $Q_r(z)\ne0$, then $P_r(z)\ne0$ and
$v_3(P_r(z)/Q_r(z))<0$. More precisely, if $k'$ minimizes
$v_3(r_k)-k(2M+5)$ and $s=M-J-k'$, then

$$v_3(P_r(z)/Q_r(z))\le\delta-s^2-4s-2C_s<0.$$

To include all earlier and truncated rows, put
$\kappa_i=q^{\binom M2+C_M+Mi}z^{M+i}$. The term in row $i$, column
$k$ has valuation $v_3(r_k)-2u_{i-k}+v_3(\kappa_i)$ whenever $M+i-k\ge0$.
Moving one row earlier raises it by
$2(M+i-k)+3+2\epsilon_{M+i-k-1}\ge3$.
The **first** move below $-J$ raises every term by at least $\mu$;
subsequent moves need only raise it positively. Every term still present
in a lower truncated row was present at $-J$. Consequently the first
live row dominates the entire sum, giving the stated formula after
substitution. Finally $s\ge2$ and $\mu\le2s+3$ imply negativity.

For a polynomial relation $R$ of degree at most $L$, evaluated as
$r=9^LR(8/9)$, put $g(Y)=\sum_kR_k(Y)Y^{u_{-J-k}}$ and
$d=\max_k(\deg R_k+u_{-J-k})-\deg g$. If
$v_3(\operatorname{lc}g)\le1$, its highest term uniquely minimizes
the evaluated valuation and $\delta\le2d+v_3(\operatorname{lc}g)$.
This is sufficient; it is not automatic for cofactor polynomials.

## Controls and scope

Rank and root division are formal algebra, valid also for analogous
multiplier-five series. At $q=8/25$ the complete denominator and coefficient
prices give leading margin $524-330\log_2 5<0$. Signed reflection changes
the source to $1-b_0$; a positive-source test does not classify those negative
lines. The cycles $5\to7\to10\to5$ for $3x-1$ and
$1\to3\to8\to4\to2\to1$ for $5x+1$ are explicitly retained as controls.
Ordinary integrality is used only when $Bw-A$ is an ordinary integer.
A formal word, a rational value or moving finite sources cannot supply it.
The head inequality can fail on paid coprime pairs; its failures and
companion repairs are retained in the research evidence.
