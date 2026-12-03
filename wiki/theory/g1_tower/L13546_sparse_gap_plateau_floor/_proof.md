---
name: theory/g1_tower/L13546_sparse_gap_plateau_floor/_proof
desc: |
  The proof of L13546. Where the block length enters the proofs of
  L13486 and of Lemma D of L13487, and why each step holds for every
  gap from one even step up; a bound for the orbit at the full
  contact of a forced convergent; and the two inequalities, checked
  on five ranges, that turn the forced shadow of the first window
  into a contradiction for every entering value below 2^(dM/25).
tags: []
sources: []
created: 2026-12-02T23:48:00Z
updated: 2026-12-02T23:48:00Z
---

# theory/g1_tower/L13546_sparse_gap_plateau_floor/_proof

[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_index|..]]

This page proves
[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_index|L13546]].
It is author-recorded. It uses two claims.
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 (tier 1)]]
is used by the statements of its clauses (i) and (ii), which do not
involve the block length, and through the proofs of its clauses (iii)
and (iv), which section 1 reads again with another block length.
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1)]]
is used through two steps of its proof, Lemma D and the lower bound
for $\lvert Q(q)\rvert$ in Lemma G; both are proved again here, in
sections 2 and 3, for the setting of this page.

Logarithms are to base 2, $\alpha=\log3$, and $1.584<\alpha<1.585$
because $2^{1584}<3^{1000}<2^{1585}$.

## 1. The setting, and where the block length enters

$T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Fix integers
$d\ge7$ and $a$ with

$$
d+1\le a\le\lfloor d\alpha\rfloor-2, \tag{1.1}
$$

and put $L=d\alpha$, $G=a-d\ge1$, $D=3^d$, $q=2^a/D$, $u=2^d/D$ and
$c=D-2^d$. L13486 and L13487 take $a=\lfloor d\alpha\rfloor-2$. Since
$L$ is irrational,

$$
L-a>2,\qquad 0<q<\tfrac14,\qquad 0<u\le(2/3)^7<\tfrac1{17},\qquad
c>0\ \text{odd}. \tag{1.2}
$$

A window is a word $b_0,\dots,b_{n-1}$ in $\{0,1\}$, with
$s_i=b_0+\dots+b_{i-1}$, $c_i=2^{s_i}$ and $H(z)=\sum_{i\le n}c_iz^i$.
An integer $y$ follows it when its orbit begins with
$1^d0^{G+b_0}\cdots1^d0^{G+b_{n-1}}$, and $y_i$ is its value after $i$
blocks. Fix $\rho\in[0,1]$, $e_i=s_i-\rho i$, $\Delta$ at least the
spread of $e_0,\dots,e_n$, $g=L-a-\rho$ and
$\operatorname{ht}(m)=1+\tfrac m2\log m+(m+1)\Delta$. By (1.2),
$g>1$ and $L-g=a+\rho>0$.

Convergents, their degrees and contacts are those of L13486. They
are defined from $c_0,\dots,c_n$ alone, so clauses (i) and (ii) of
L13486 hold here as stated.

**Lemma 1.1 (clauses (iii) and (iv) for the gap $G$).** *Let $y\ge2^8$
follow the window, let $(Q,P)$ be a convergent of degree $m\ge0$, and
let $2m+1\le N\le n$ be such that $(Q,P)$ has contact at least $N$.
If*

$$
L(N-m-1)>\log y_N+\operatorname{ht}(m)+\tfrac1{100}, \tag{A}
$$

*then $yQ(q)+(1-u)P(q)=0$; the convergent is then called forced. Two
consecutive convergents of degrees $m<m'$ with $2m'+1\le n$ do not
both satisfy (A).*

*Proof.* This is the proof of L13486, sections 1, 2, 4, 5 and 6 of
its proof page, read with the present $a$. Its section 3 does not
involve $a$. The steps that do are the following, each with the fact
of (1.1) and (1.2) that it uses.

- *One block.* After $d$ odd steps and $G+b$ halvings,
  $T^{d+G+b}(y)=(Dy+c)/2^{a+b}$; this needs only $G+b\ge1$. So
  $2^{a+b_i}y_{i+1}=Dy_i+c$, every $y_i$ is positive, and
  $y_{i+1}>2^{L-a-1}y_i>2y_i$.
- *The window identity.* $y_0+\eta_N=c_Nq^Ny_N$ with
  $\eta_N=(1-u)\sum_{i<N}c_iq^i$, and $1-u\le\eta_N<2$ for $N\ge1$
  because $c_iq^i\le(2q)^i$ and $2q<\tfrac12$. Hence
  $\log y_N=\log(y_0+\eta_N)+gN-e_N$.
- *Heights.* The bound $h_N(\hat q)<\operatorname{ht}(m)$ for the
  minor vector uses clause (ii) and $2^\rho q\le2q<\tfrac12$.
- *The integer.* $I=D^{m+1}(y_0Q(q)+(1-u)P(q))$ is an integer because
  $D^mq^k=2^{ak}3^{d(m-k)}$ and $a\ge0$. Its valuation at 2 is at
  least $aN+\mu_N(Q)$ because $v_2(q)=a$, the $s_i$ do not decrease,
  $y_N$ is an integer and $c$, $D$ are odd. Its size is below
  $D^{m+1}(y_0+2)\lvert Q\rvert_q$ because $0<1-u<1$, $y_0>0$ and
  $2q<\tfrac12$.
- *The comparison.* A non-zero integer is at least the power of 2
  that divides it; with the window identity the terms $aN$ cancel and
  $L(N-m-1)<\log y_N+h_N(Q)+\varepsilon$, where
  $\varepsilon<\tfrac1{100}$ uses $y_0\ge256$ and $u<\tfrac1{17}$.
- *Two convergents.* Two forcing equations give
  $(QP'-Q'P)(q)=0$, against $\kappa q^{m+m'}\ne0$.

The proof of L13486 states $\tfrac18<q$ and $G\ge2$ and uses neither.
$\square$

For an integer $y$ with $2^{B-1}\le y<2^B$ that follows the window and
has $B\ge9$, the window identity gives, for $1\le N\le n$,

$$
B-1+gN-\Delta<\log y_N<B+gN+\Delta+\tfrac1{100}. \tag{1.3}
$$

Indeed $y_0<y_0+\eta_N<2^B+1$, and $e_N$ and $-e_N$ are at most
$\Delta$ because $e_0=0$.

## 2. The forced shadow of a window

Let $y$ be as in (1.3). For integers $m\ge1$ let $A(m)$ be the
inequality

$$
Lm>B+g(2m+1)+\Delta+\operatorname{ht}(m)+\tfrac1{50}. \tag{2.1}
$$

By (1.3) it implies (A) at $N=2m+1$, since $y\ge2^{B-1}\ge2^8$. A
convergent of degree $m$ is **usable** when $2m+1\le n$.

**Lemma 2.1 (Lemma D of L13487, for the gap $G$).** *Let
$\beta\ge1$ be an integer with $\beta\le(n-5)/2$ such that $A(m)$
holds for every integer $\beta\le m\le(n-1)/2$. Then the usable
convergent of largest degree has a degree $m$ with $1\le m\le\beta$,
is forced, and has contact at least $m+\lceil n/2\rceil\le n$.*

*Proof.* Write $F(N,m)=L(N-m-1)-(B+gN+\Delta+\tfrac1{100})
-\operatorname{ht}(m)-\tfrac1{100}$. If $F(N,m)>0$ for a convergent of
degree $m$ with contact at least $N$, $2m+1\le N\le n$, then (A)
holds by (1.3) and the convergent is forced. $A(m)$ is $F(2m+1,m)>0$.
$F$ does not increase in $m$, because $L>0$ and $\operatorname{ht}$
does not decrease; it increases in $N$ by $L-g>0$ per unit.

List the usable convergents by degree,
$\pi_0=(1,1),\dots,\pi_r$, of degrees $0=m_0<\dots<m_r$. They are
consecutive, so by L13486 (i) $\pi_i$ has contact exactly
$m_i+m_{i+1}$ for $i<r$, and $\pi_r$ has contact at least
$\min(m_r+\lceil n/2\rceil,n)$.

*If $m_r\ge\beta+1$.* Then $r\ge1$. Put $m'=m_r-1$, so
$\beta\le m'\le(n-1)/2$ and $A(m')$ holds. The contact
$N=m_{r-1}+m_r$ of $\pi_{r-1}$ has $2m_{r-1}+1\le N\le2m'+1<n$, and

$$
F(N,m_{r-1})=Lm'-(B+gN+\Delta+\tfrac1{100})
-\operatorname{ht}(m_{r-1})-\tfrac1{100}\ge F(2m'+1,m')>0 .
$$

So $\pi_{r-1}$ satisfies (A) at $N$ and $\pi_r$ at $2m_r+1$, against
Lemma 1.1.

*If $m_r=\beta$,* $\pi_r$ is forced at $2m_r+1$ by $A(\beta)$.

*If $m_r<\beta$.* As $m_r<(n-5)/2$, the contact of $\pi_r$ is at
least $C=m_r+\lceil n/2\rceil\le n-2$, and $C\ge2m_r+1$. With
$x=C-m_r-1-\beta\ge0$,

$$
F(C,m_r)-F(2\beta+1,\beta)=(L-g)x+g(\beta-m_r)
+\operatorname{ht}(\beta)-\operatorname{ht}(m_r)>0 ,
$$

so $\pi_r$ is forced at $C$.

In every case $m_r\le\beta\le(n-5)/2$, so
$m_r+\lceil n/2\rceil\le n$. Finally $m_r\ge1$: the convergent
$(1,1)$ forced would give $y=-(1-u)<0$. $\square$

## 3. The orbit at the full contact of a forced convergent

**Lemma 3.1.** *Let $y>0$ follow the window, and let $(Q,P)$ be a
forced convergent of degree $m\ge1$ with contact at least $N$,
$m<N\le n$. Then*

$$
\log y_N<Lm+\tfrac m2\log m+(m+1)\Delta+\log(2m). \tag{3.1}
$$

*Proof.* Both sides of the forcing equation scale with the pair, so
take $Q=\hat q$, the minor vector of L13486 (i), which has integer
coefficients. Then $Q(q)\ne0$: otherwise $P(q)=0$ too, and $z-q$
would divide $Q$ and $P$.

By the window identity and the forcing equation,

$$
Q(q)\,c_Nq^Ny_N=(1-u)\,(QH_N-P)(q),\qquad H_N=\sum_{i<N}c_iz^i .
$$

As $N>m$ and the contact is at least $N$,
$QH_N-P=\sum_{t=N}^{N+m-1}r_tz^t$ with
$r_t=\sum_{t-N<k\le m}Q_kc_{t-k}$. Let $E_+$ and $E_-$ be the
extremes of $e_i$ over $1\le i\le2m$. By L13486 (ii), for
$i=t-k<N$,

$$
\lvert Q_k\rvert\,\frac{c_i}{c_N}\le m^{m/2}\,2^{\rho(m^2+k)+mE_+}\,
2^{\rho(t-k-N)+e_i-e_N}\le m^{m/2}\,2^{\rho m^2+mE_++\Delta}\,
2^{\rho(t-N)} .
$$

For each $t$ there are at most $m$ values of $k$, and
$\sum_{t\ge N}(2^\rho q)^{t-N}<2$. So

$$
\frac{\lvert(QH_N-P)(q)\rvert}{c_Nq^N}<2m\cdot m^{m/2}\,
2^{\rho m^2+mE_++\Delta} .
$$

The integer $D^mQ(q)=\sum_kQ_k2^{ak}3^{d(m-k)}$ is not 0, so it is at
least the power of 2 that divides it, and by L13486 (ii) that power
is at least $2^{\rho m^2+mE_-}$. Hence
$\lvert Q(q)\rvert\ge D^{-m}2^{\rho m^2+mE_-}$. Dividing, with
$1-u<1$ and $E_+-E_-\le\Delta$, gives (3.1). $\square$

Lemma G of L13487 bounds $y_{N-m}$ in the same way. Here the weight
$\rho k$ of the column cancels against the weight $-\rho k$ of the
prefix, which lets the bound hold at $N$ itself.

## 4. The plateau at the gap of one even step

Now $a=d+1$, $n=M$, $\Delta=1$ and $64\le M\le2^{d/2}$, so $d\ge12$
and (1.1) holds. Suppose a positive integer $y<2^{dM/25}$ follows the
$M$ blocks, and let $B$ be its bit length. The orbit begins with $d$
odd steps, so $y\ge2^d-1$ and $B\ge d\ge12$; and

$$
B\le B_*:=\tfrac{dM}{25}+1 .
$$

Write $r=\rho$. Choose $H\ge\tfrac12\log\tfrac{M-1}2$ and put

$$
g_-=0.584d-1-r,\quad g_+=0.585d-1-r,\quad
k=0.415d+1+2r-H,\quad K=d+2+r+H,
$$

and $N_B=B+g_++3.02$. Then $g_-<g<g_+$.

**The threshold.** With $\Delta=1$, (2.1) reads
$[L-2g-1-\tfrac12\log m]\,m>B+g+3.02$, and
$L-2g=(2-\alpha)d+2+2r>0.415d+2+2r$. For $m\le(M-1)/2$ the bracket
exceeds $k$. If $k>0$, every integer $m$ with
$N_B/k<m\le(M-1)/2$ satisfies $A(m)$. So Lemma 2.1 applies with some
$\beta\le1+N_B/k$ as soon as

$$
\Omega:=k\,\frac{M-7}2-N_B\ge0 . \tag{4.1}
$$

**The contradiction.** Lemma 2.1 then gives a forced convergent of
degree $1\le m\le\beta$ with contact at least
$C=m+\lceil M/2\rceil\le M$. By (1.3) and Lemma 3.1 at $N=C$,

$$
B-2+g\bigl(m+\tfrac M2\bigr)<\log y_C<Lm+\tfrac m2\log m+m+2+\log m .
$$

With $L-g=d+1+r$, $\tfrac12\log m\le H$ and $m\le1+N_B/k$ this gives
$B+g_-\tfrac M2-4-2H<K\,(1+N_B/k)$, which is false as soon as

$$
\Psi:=k\,\bigl(B+g_-\tfrac M2-4-2H\bigr)-K\,(k+N_B)\ge0 . \tag{4.2}
$$

**The two inequalities.** $\Omega$ and $\Psi$ decrease in $B$, since
$k<K$; so it is enough to have them at $B=B_*$. There $\Omega$
increases in $r$, with slope $M-6$, and $\Psi$ is a quadratic in $r$
with leading coefficient $-(M+1)$, so its least value on $[0,1]$ is
at an end. It remains to show $\Omega\ge0$ at $r=0$ and $\Psi\ge0$ at
$r=0$ and $r=1$, with $B=B_*$. Take $H$ by the range:

| range | $H$ | $D_0$ | $M_0$ |
|---|---|---:|---:|
| $d=12$ (so $M=64$) | $5/2$ | 12 | 64 |
| $d=13$ (so $M\le90$) | $11/4$ | 13 | 64 |
| $d\ge14$, $M<128$ | $3$ | 14 | 64 |
| $128\le M<256$ (so $d\ge14$) | $7/2$ | 14 | 128 |
| $M\ge256$ (so $d\ge16$) | $d/4-1/2$ | 16 | 256 |

In each range $H\ge\tfrac12\log\tfrac{M-1}2$, because
$\tfrac{M-1}2<4^H$ there, and $k>0$: in the first four ranges
$k\ge0.415d+1-H\ge3.3$, and in the last $k\ge0.165d+\tfrac32$. Write
$d=D_0+t$ and $M=M_0+z$ with
$t,z\ge0$. Each of $\Omega(r=0)$, $\Psi(r=0)$, $\Psi(r=1)$ is then a
polynomial in $t$ and $z$, of degree at most 2 in $t$ and 1 in $z$,
with rational coefficients. In all five ranges every coefficient is
at least 0, and the constant terms are

| range | $\Omega(0)$ | $\Psi(0)$ | $\Psi(1)$ |
|---|---:|---:|---:|
| $d=12$ | 58.42 | 18.15648 | 211.00848 |
| $d=13$ | 59.9775 | 15.20148 | 239.70948 |
| $d\ge14$, $M<128$ | 61.535 | 10.81832 | 266.98232 |
| $128\le M<256$ | 117.365 | 43.42464 | 638.77264 |
| $M\ge256$ | 339.21 | 1180.81008 | 2635.77408 |

The
[[theory/g1_tower/L13546_sparse_gap_plateau_floor/evidence/_index|evidence]]
expands the fifteen polynomials in exact rationals and checks the
signs. So (4.1) and (4.2) hold, no such $y$ exists, and every
positive integer that follows the $M$ blocks is at least
$2^{dM/25}$. $\square$
