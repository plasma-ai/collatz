---
name: theory/g1_tower/L13551_two_band_plateau_floor/_proof
desc: |
  Proof of the floor for the integer entering a plateau whose odd and
  even run lengths stay in two bands: the shifted block identity, the
  heights of its coefficients at the places infinity, 2 and 3, the
  minors of a convergent, the integer whose size and divisibility
  force a row, the comparison that finds a forced row of low degree,
  the orbit at the full contact of that row, and the constants on two
  ranges of M.
tags: []
sources: []
created: 2026-12-03T03:21:00Z
updated: 2026-12-03T03:21:00Z
---

# theory/g1_tower/L13551_two_band_plateau_floor/_proof

[[theory/g1_tower/L13551_two_band_plateau_floor/_index|..]]

This page proves
[[theory/g1_tower/L13551_two_band_plateau_floor/_index|L13551]]. It
is author-recorded. It uses one claim,
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 (tier 1)]],
through the proof of its clause (i): section 3 below says which
property of the coefficients that proof uses. Every other step is
proved here.

Logarithms are to base 2, $\alpha=\log3$, $\delta=\alpha-1$, and
$1.584<\alpha<1.585$ because $2^{1584}<3^{1000}<2^{1585}$. For a
non-zero rational $w$, $v_2(w)$ and $v_3(w)$ are its valuations at 2
and 3.

## 1. The setting and the block identity

$T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Fix integers
$d\ge600$ and $M$ with $64\le M\le2^{d/2}$, and positive integers
$o_i$, $\ell_i$ for $0\le i<M$. Block $i$ is the word
$1^{o_i}0^{\ell_i}$. Put

$$
b_i=\ell_i-1\ge0,\qquad \epsilon_i=o_i-d,\qquad
s_i=\sum_{j<i}b_j,\qquad t_i=\sum_{j<i}\epsilon_j\qquad(0\le i\le M).
$$

The $\epsilon_i$ and the $t_i$ may be negative. Fix $\rho$ and
$\sigma$ in $[0,1]$ and put $e_i=s_i-\rho i$, $f_i=t_i-\sigma i$. Let
$e_+$, $e_-$ be the largest and the least $e_i$ over $0\le i\le M$,
and $f_+$, $f_-$ those of the $f_i$. The hypothesis is

$$
e_+-e_-\le\Delta_b,\qquad f_+-f_-\le\Delta_t,\qquad
W=\Delta_b+\alpha(\Delta_t+2)\le\frac d{100}. \tag{1.1}
$$

Since $e_0=f_0=0$, $e_-\le0\le e_+$ and $f_-\le0\le f_+$, so every
$e_i$ lies in $[-\Delta_b,\Delta_b]$ and every $f_i$ in
$[-\Delta_t,\Delta_t]$.

Put

$$
a=d+1,\quad D=3^d,\quad L=\alpha d,\quad u=\frac{2^d}{D},\quad
q=\frac{2^a}{D}=2u,\quad v=\frac23,\quad k_i=2^{\ell_i}-1 .
$$

Then $\log u=-\delta d<-350$, so $u$ and $q$ are below $2^{-349}$.

Let $y$ be a positive integer whose orbit begins with the $M$ blocks,
$y_i$ its value at the start of block $i$ ($y_0=y$, and $y_M$ the
value after the last block), and $z_i=y_i+1$.

**The block identity.** For odd $x$, $T(x)+1=\tfrac32(x+1)$. So after
the $o_i$ odd letters of block $i$ the value plus one is
$(3/2)^{o_i}z_i$, and the $\ell_i$ halvings give
$z_{i+1}=\bigl((3/2)^{o_i}z_i+k_i\bigr)/2^{\ell_i}$. Solving for $z_i$,

$$
z_i=-u\,v^{\epsilon_i}k_i+q\,2^{b_i}v^{\epsilon_i}z_{i+1}. \tag{1.2}
$$

Put $A_i=2^{s_i}v^{t_i}$ and $h_i=2^{s_i}v^{t_{i+1}}k_i$ for
$0\le i<M$, and $H_{<N}(X)=\sum_{i<N}h_iX^i$. Iterating (1.2), for
$1\le N\le M$,

$$
z_0+u\,H_{<N}(q)=A_N\,q^N z_N . \tag{1.3}
$$

**Slopes.** Put

$$
r=\rho+\sigma,\qquad h=\rho-\delta\sigma,\qquad
L'=\alpha(d+\sigma),\qquad A'=a+r,\qquad g'=L'-A' .
$$

Then

$$
h+\alpha\sigma=r,\qquad -\delta\le h\le1,\qquad g'=L-a-h>0.58\,d,
\qquad d+1\le A'\le d+3 . \tag{1.4}
$$

For the third, $g'=\delta(d+\sigma)-1-\rho\ge0.584d-2$ and $d\ge600$.

**The size of $z_N$.** Let $B$ be the bit length of $y$, so
$2^{B-1}\le y<2^B$ and $z_0\le2^B$. The first run has $o_0$ odd
letters, so $2^{o_0}$ divides $z_0$ and
$B\ge o_0=d+\sigma+f_1\ge d-\Delta_t\ge9$. As
$\log v=-\delta$, $\log A_N=hN+e_N-\delta f_N$ and
$\log q=a-L$. Every $h_i$ is positive, so (1.3) gives
$A_Nq^Nz_N>z_0>2^{B-1}$, and

$$
\log z_N>B-1+g'N-e_N+\delta f_N\ge B-1+g'N-\Delta_b-\delta\Delta_t .
\tag{1.5}
$$

## 2. The coefficients at three places

Put

$$
U=e_-+f_-,\qquad V=f_++\sigma,\qquad
E=e_+-\delta f_-+1+\rho-\delta\sigma .
$$

**Lemma 2.1.** *For $0\le i<M$,*

$$
\log h_i\le hi+E,\qquad v_2(h_i)\ge ri+U,\qquad -v_3(h_i)\le\sigma i+V .
$$

*Proof.* $k_i<2^{\ell_i}=2^{1+b_i}$, so
$\log h_i<1+s_{i+1}-\delta t_{i+1}
=1+(\rho-\delta\sigma)(i+1)+e_{i+1}-\delta f_{i+1}\le hi+E$. As $k_i$
is odd and $v_2(v)=1$,
$v_2(h_i)=s_i+t_{i+1}=ri+e_i+f_{i+1}+\sigma\ge ri+U$. As $k_i$ is an
integer and $v_3(v)=-1$,
$-v_3(h_i)\le t_{i+1}=\sigma i+f_{i+1}+\sigma\le\sigma i+V$.
$\square$

**Lemma 2.2.**

$$
\alpha V+E-U\le W,\qquad \alpha V-U\le W,\qquad
E-e_-+\delta f_+\le W,\qquad E\le W . \tag{2.1}
$$

*Proof.* The first left side is
$(e_+-e_-)+\alpha(f_+-f_-)+1+\rho+\sigma\le\Delta_b+\alpha\Delta_t+3$,
and $3<2\alpha$. The second is
$\alpha f_+-f_-+\alpha\sigma-e_-$; here
$\alpha f_+-f_-\le\alpha(f_-+\Delta_t)-f_-=\delta f_-+\alpha\Delta_t
\le\alpha\Delta_t$, $-e_-\le\Delta_b$ and $\alpha\sigma\le\alpha$. The
third is
$(e_+-e_-)+\delta(f_+-f_-)+1+\rho-\delta\sigma
\le\Delta_b+\delta\Delta_t+2$. The fourth follows from the third,
since $-e_-\ge0$ and $f_+\ge0$. $\square$

## 3. Convergents and their minors

**The formal facts.** A pair $(Q,P)$ of polynomials with rational
coefficients, not both zero, has degree $\max(\deg Q,\deg P)$, and for
$N\le M$ it has *contact at least $N$* when $QH_{<M}-P$ has no term of
degree below $N$. A *convergent of degree $m$*, $2m+1\le M$, is a pair
of degree $m$ with coprime coordinates and contact at least $2m+1$;
it is *usable*. Two usable convergents of degrees $m<m'$ are
consecutive when no usable convergent has a degree between them.

Clause (i) of L13486 is stated for coefficients $c_i=2^{s_i}$. Its
proof, section 3 of the proof page of L13486, uses of
$c_0,\dots,c_n$ only that they are rational and that $c_0=1$. Apply it
with $n=M$ to $c_i=h_i/h_0$ for $i<M$ and $c_M=1$: a pair $(Q,P)$ for
the $c_i$ is the pair $(Q,h_0P)$ for the $h_i$, with the same degree
and contact and coprime coordinates together, and no notion above
reads $c_M$. So:

- **(i-a)** $(1,h_0)$ is a convergent of degree 0.
- **(i-b)** If $(Q,P)$ is a convergent of degree $m\ge1$, then $Q$ is
  a rational multiple of $\hat q$,
  $\hat q_k=(-1)^k\det(T_m\text{ without column }k)$, where
  $T_m=(h_{i-j})$, $m+1\le i\le2m$, $0\le j\le m$, and $\hat q\ne0$;
  and $P$ is $QH_{<M}$ truncated to degree $m$.
- **(i-c)** Consecutive usable convergents $(Q,P)$, $(Q',P')$ of
  degrees $m<m'$: the first has contact exactly $m+m'$, and
  $QP'-Q'P=\kappa X^{m+m'}$ with $\kappa\ne0$.
- **(i-d)** The usable convergent of largest degree $m$ has contact at
  least $\min(m+\lceil M/2\rceil,M)$.

The minors of $T_m$ for the $h_i$ are $h_0^m$ times those for the
$c_i$, so (i-b) is the same statement for both.

**Lemma 3.1 (the minors).** *Let $m\ge1$, $2m+1\le M$, and let
$Q=\sum_k\hat q_kX^k$ and $P=\sum_{\ell\le m}P_\ell X^\ell$ be as in
(i-b). Then for every $k$ with $\hat q_k\ne0$ and every $\ell$ with
$P_\ell\ne0$,*

$$
\begin{aligned}
\log\lvert\hat q_k\rvert&\le\tfrac m2\log m+h(m^2+k)+mE,\\
v_2(\hat q_k)&\ge r(m^2+k)+mU,\\
-v_3(\hat q_k)&\le\sigma(m^2+k)+mV,\\
-v_3(P_\ell)&\le\sigma(m^2+\ell)+(m+1)V .
\end{aligned}
\tag{3.1}
$$

*Proof.* A term of the minor without column $k$ is a product of $m$
entries $h_{i-j}$, one in each row $i$ and each column $j\ne k$, so
its indices add up to

$$
\sum_{i=m+1}^{2m}i-\sum_{j\le m,\,j\ne k}j
=\frac{m(3m+1)}2-\frac{m(m+1)}2+k=m^2+k .
$$

The indices lie between 1 and $2m\le M-1$. At the place 2, each term
has valuation at least $r(m^2+k)+mU$ by Lemma 2.1, and so has their
sum. At 3 the same argument gives the third line. At the real place,
write $h_{i-j}=2^{hi}2^{-hj}w_{ij}$ with $0<w_{ij}\le2^E$, pull
$2^{hi}$ out of row $i$ and $2^{-hj}$ out of column $j$, and apply
Hadamard's inequality to the matrix $(w_{ij})$, whose rows have
Euclidean norm at most $m^{1/2}2^E$. Finally
$P_\ell=\sum_{k\le\ell}\hat q_kh_{\ell-k}$, and each term has
$-v_3\le\sigma(m^2+k)+mV+\sigma(\ell-k)+V$. $\square$

For $m=0$ put $Q=1$, $P=h_0$; then (3.1) holds with $0\log0=0$.

**Lemma 3.2 (sizes at $q$).** *For $(Q,P)$ as in Lemma 3.1 or with
$m=0$, put $\lVert Q\rVert_q=\sum_k\lvert\hat q_k\rvert q^k$. Then*

$$
\lVert Q\rVert_q<2\,m^{m/2}\,2^{hm^2+mE},\qquad
\lvert P(q)\rvert<2^{E+1}\lVert Q\rVert_q,\qquad
u\,2^{E+1}<1 .
$$

*Proof.* By (3.1) and $2^hq\le2q<\tfrac12$,
$\lVert Q\rVert_q\le m^{m/2}2^{hm^2+mE}\sum_k(2^hq)^k$. Next
$P(q)=\sum_k\hat q_kq^k\sum_{n\le m-k}h_nq^n$, and
$\sum_nh_nq^n\le2^E\sum_n(2^hq)^n<2^{E+1}$ by Lemma 2.1. Last,
$\log(u2^{E+1})\le1+W-\delta d<0$ by (2.1) and (1.1). $\square$

## 4. Forcing a row

A usable convergent $(Q,P)$ is **forced** when $z_0Q(q)+uP(q)=0$. This
does not depend on the normalization of the pair.

**Lemma 4.1.** *Let $(Q,P)$ be a usable convergent of degree
$m\ge0$ with contact at least $N$, $2m+1\le N\le M$. If*

$$
\mathcal F(N,m):=A'N-L'm-B-L-1.01-W-\tfrac m2\log m-mW>0, \tag{4.1}
$$

*then $(Q,P)$ is forced. Two consecutive usable convergents are not
both forced.*

*Proof.* Take $Q=\hat q$ as in Lemma 3.1, or $Q=1$ when $m=0$. Put

$$
K=\lfloor\sigma(m^2+m)+(m+1)V\rfloor\ge0,\qquad
I=D^{m+1}3^K\bigl(z_0Q(q)+uP(q)\bigr).
$$

*$I$ lies in $\mathbb Z[1/2]$.* $D^mq^k=2^{ak}D^{m-k}$ and $Du=2^d$,
so $I=3^K\bigl(Dz_0\sum_k\hat q_k2^{ak}D^{m-k}
+2^d\sum_\ell P_\ell2^{a\ell}D^{m-\ell}\bigr)$. The $h_i$ lie in
$\mathbb Z[1/2,1/3]$, hence so do the $\hat q_k$ and the $P_\ell$, and
by (3.1) and $k,\ell\le m$ their valuations at 3 are at least $-K$.

*Its valuation at 2.* By (1.3),
$z_0Q(q)+uP(q)=A_Nq^Nz_NQ(q)-u\,(QH_{<N}-P)(q)$. The contact is at
least $N$, so $QH_{<N}-P$ has terms of degrees $j\ge N$ only, and each
is a sum of products $\hat q_kh_{j-k}$. By Lemmas 2.1 and 3.1,

$$
v_2(\hat q_kh_{j-k}q^j)\ge r(m^2+k)+mU+r(j-k)+U+aj
\ge(a+r)N+rm^2+(m+1)U ,
$$

and $v_2(u)=d\ge0$. For the other term,
$v_2(A_N)=s_N+t_N=rN+e_N+f_N\ge rN+U$, $v_2(q^N)=aN$, $z_N$ is an
integer, and $v_2(Q(q))\ge\min_k\bigl(r(m^2+k)+mU+ak\bigr)\ge rm^2+mU$.
As $D$ and 3 are odd, if $I\ne0$ then

$$
v_2(I)\ge(a+r)N+rm^2+(m+1)U . \tag{4.2}
$$

*Its size.* By Lemma 3.2 and $z_0\le2^B$, $B\ge9$,

$$
\log\lvert I\rvert<(m+1)L+\alpha K+\log(2^B+1)+1+\tfrac m2\log m
+hm^2+mE ,
$$

with $\log(2^B+1)<B+\tfrac1{100}$ and
$\alpha K\le\alpha\sigma(m^2+m)+\alpha(m+1)V$.

*The comparison.* A non-zero element $w$ of $\mathbb Z[1/2]$ is
$2^jn$ with $n$ an odd integer, so $\log\lvert w\rvert\ge v_2(w)$. If
$I\ne0$, (4.2) and the bound on its size give

$$
\begin{aligned}
0&<(m+1)L+\alpha\sigma(m^2+m)+\alpha(m+1)V+B+1.01+\tfrac m2\log m
+hm^2+mE\\
&\qquad-A'N-rm^2-(m+1)U .
\end{aligned}
$$

The terms in $m^2$ cancel by $h+\alpha\sigma=r$. The terms in $m$ are
$m(L+\alpha\sigma)+m(\alpha V+E-U)\le L'm+mW$. The others are
$L+(\alpha V-U)+B+1.01-A'N\le L+W+B+1.01-A'N$. So
$0<-\mathcal F(N,m)$. Hence $\mathcal F(N,m)>0$ forces $I=0$.

*Two rows.* If consecutive usable convergents were both forced, the
vector $(z_0,u)\ne0$ would be killed by the matrix with rows
$(Q(q),P(q))$ and $(Q'(q),P'(q))$, whose determinant is
$\kappa q^{m+m'}\ne0$ by (i-c). $\square$

## 5. A forced row of low degree

Write $\Theta(m)=\tfrac m2\log m+mW$; it does not decrease in $m$.

**Lemma 5.1.** *Let $\beta\ge1$ be an integer with
$\beta\le(M-5)/2$ such that $\mathcal F(2m+1,m)>0$ for every integer
$\beta\le m\le(M-1)/2$. Then the usable convergent of largest degree
has a degree $m$ with $1\le m\le\beta$, is forced, and has contact at
least $m+\lceil M/2\rceil\le M$.*

*Proof.* List the usable convergents by degree,
$\pi_0=(1,h_0),\dots,\pi_r$, of degrees $0=m_0<\dots<m_r$. By (i-c)
$\pi_i$ has contact exactly $m_i+m_{i+1}$ for $i<r$, and by (i-d)
$\pi_r$ has contact at least $\min(m_r+\lceil M/2\rceil,M)$. Note that
$\mathcal F$ increases in $N$ by $A'$ per unit.

*If $m_r\ge\beta+1$.* Then $r\ge1$, and $\pi_r$ is forced at
$N=2m_r+1$ by hypothesis. Put $m'=m_r-1$, so
$\beta\le m'\le(M-1)/2$ and $\mathcal F(2m'+1,m')>0$. The contact
$N=m_{r-1}+m_r$ of $\pi_{r-1}$ has $2m_{r-1}+1\le N\le2m'+1$, and

$$
\mathcal F(N,m_{r-1})-\mathcal F(2m'+1,m')
=g'(m'-m_{r-1})+\Theta(m')-\Theta(m_{r-1})\ge0 ,
$$

because $N-2m'-1=m_{r-1}-m'$ and $L'-A'=g'>0$. So $\pi_{r-1}$ is
forced too, against Lemma 4.1.

*If $m_r=\beta$,* $\pi_r$ is forced at $N=2\beta+1$ by hypothesis.

*If $m_r<\beta$.* Then $C=m_r+\lceil M/2\rceil\le M$, the contact of
$\pi_r$ is at least $C$, and $C\ge2m_r+1$. With
$x=\lceil M/2\rceil-\beta-1>0$,

$$
\mathcal F(C,m_r)-\mathcal F(2\beta+1,\beta)
=A'x+g'(\beta-m_r)+\Theta(\beta)-\Theta(m_r)>0 ,
$$

so $\pi_r$ is forced at $C$.

In every case $m_r\le\beta\le(M-5)/2$, so
$m_r+\lceil M/2\rceil\le M$ and the contact of $\pi_r$ is at least
that. Finally $m_r\ge1$: the pair $(1,h_0)$ forced would give
$z_0=-uh_0<0$. $\square$

## 6. The orbit at the full contact of a forced row

**Lemma 6.1.** *Let $(Q,P)$ be a forced usable convergent of degree
$m\ge1$ with contact at least $N$, $m<N\le M$. Then*

$$
\log z_N<L'm+\tfrac m2\log m+mW+W+\log(2m). \tag{6.1}
$$

*Proof.* Take $Q=\hat q$. If $Q(q)=0$, then $P(q)=0$ as well, because
the row is forced and $u>0$; then $X-q$ divides both coordinates,
against their coprimality. So $Q(q)\ne0$, and (1.3) gives

$$
z_N=\frac{u\,(QH_{<N}-P)(q)}{A_N\,q^N\,Q(q)} .
$$

*The denominator.* Put $K_Q=\lfloor\sigma(m^2+m)+mV\rfloor$. As in
Lemma 4.1, $D^m3^{K_Q}Q(q)$ is a non-zero element of
$\mathbb Z[1/2]$ of valuation at least $rm^2+mU$ at 2, so

$$
\log\lvert Q(q)\rvert\ge rm^2+mU-mL-\alpha\sigma(m^2+m)-\alpha mV .
$$

*The numerator.* The polynomial $QH_{<N}-P$ has terms of degrees
$N\le j\le N+m-1$ only, and its coefficient at $j$ is the sum of the
products $\hat q_kh_{j-k}$ over the at most $m$ indices
$j-N<k\le m$. By Lemmas 2.1 and 3.1 and
$\log A_N=hN+e_N-\delta f_N$,

$$
\frac{\lvert\hat q_k\rvert h_{j-k}}{A_N}
\le m^{m/2}\,2^{hm^2+mE}\,2^{h(j-N)}\,2^{E-e_N+\delta f_N}
\le m^{m/2}\,2^{hm^2+mE+W}\,2^{h(j-N)} ,
$$

by the third bound of (2.1). Summing over $j$ with
$\sum_{i\ge0}(2^hq)^i<2$ and using $u<1$,

$$
\log\frac{u\,\lvert(QH_{<N}-P)(q)\rvert}{A_Nq^N}
<\tfrac m2\log m+hm^2+mE+W+\log(2m).
$$

Dividing, the terms in $m^2$ cancel by $h+\alpha\sigma=r$, and the
terms in $m$ are $m(L+\alpha\sigma)+m(\alpha V+E-U)\le L'm+mW$.
$\square$

**Corollary 6.2.** *Under the hypotheses of Lemma 5.1, with $m$ the
degree it gives,*

$$
B+\tfrac12g'M<\bigl(A'+W+\tfrac12\log m\bigr)m+1+\Delta_b
+\delta\Delta_t+W+\log(2m). \tag{6.2}
$$

*Proof.* Apply Lemma 6.1 and (1.5) at $N=m+\lceil M/2\rceil$, and use
$L'-g'=A'$ and $g'\lceil M/2\rceil\ge g'M/2$. $\square$

## 7. The constants

Suppose that $y<2^{dM/25}$. Then $B-1<dM/25$, so

$$
B<0.04\,dM+1 . \tag{7.1}
$$

**The threshold.** At $N=2m+1$, $\mathcal F(2m+1,m)>0$ reads

$$
\bigl[(2-\alpha)(d+\sigma)+2+2\rho-W-\tfrac12\log m\bigr]\,m
>B+L-A'+1.01+W ,
$$

since $2A'-L'=(2-\alpha)(d+\sigma)+2+2\rho$. The right side is below
$B+0.6d$, because $L-A'<0.585d-1$, $W\le0.01d$ and $d\ge600$. For a
usable degree, $m\le(M-1)/2$ and $M\le2^{d/2}$, so
$\tfrac12\log m<d/4$, and $\tfrac12\log m<6\le0.01d$ when $M<4096$.
With $2-\alpha>0.415$ the bracket is at least $kd$, where

$$
k=0.395\ \ (64\le M<4096),\qquad k=0.155\ \ (M\ge4096).
$$

Put $\beta=\lfloor(B+0.6d)/(kd)\rfloor+1$. Then $\beta\ge1$ and
$kd\,m\ge kd\,\beta>B+0.6d$ for every $m\ge\beta$, so the hypothesis
of Lemma 5.1 on $\mathcal F$ holds. By (7.1),

$$
\beta\le\frac B{kd}+R,\qquad R=\frac{0.6}k+1,\qquad
\beta<\frac{0.04}kM+\frac1{kd}+R .
$$

So $\beta<0.102M+2.53$ in the first range and $\beta<0.259M+4.90$ in
the second, and both are below $(M-5)/2$: at $M=64$ and at $M=4096$
respectively, and then for every larger $M$ because the slopes are
below $\tfrac12$.

**The contradiction.** Lemma 5.1 gives a forced row of degree
$1\le m\le\beta$, and Corollary 6.2 gives (6.2). There
$A'+W+\tfrac12\log m\le K_1d$ with

$$
K_1=1.025\ \ (64\le M<4096),\qquad K_1=1.265\ \ (M\ge4096),
$$

because $A'\le d+3\le1.005d$. The terms after the multiple of $m$ are
at most $1+2W+\log(2m)\le1+0.02d+d/2\le0.524d$, since
$\Delta_b+\delta\Delta_t\le W$ and $2m<M\le2^{d/2}$. By (1.4),
$\tfrac12g'>0.29d$. So (6.2) gives

$$
B+0.29\,dM<K_1d\Bigl(\frac B{kd}+R\Bigr)+0.524\,d ,
$$

that is, $0.29\,dM<(K_1/k-1)B+K_1Rd+0.524d$, and with (7.1), after
division by $d$,

$$
\Bigl(0.33-0.04\,\frac{K_1}k\Bigr)M
<K_1R+0.524+\frac{K_1/k-1}d . \tag{7.2}
$$

| Range of $M$ | $k$ | $K_1$ | $R$ | $0.33-0.04K_1/k$ | right side of (7.2) |
|---|---:|---:|---:|---:|---:|
| $64\le M<4096$ | $0.395$ | $1.025$ | $<2.52$ | $>0.226$ | $<3.12$ |
| $M\ge4096$ | $0.155$ | $1.265$ | $<4.88$ | $>0.0035$ | $<6.72$ |

In the first range the left side of (7.2) is at least
$0.226\cdot64>14$, and in the second at least $0.0035\cdot4096>14$.
So (7.2) fails, and $y\ge2^{dM/25}$. This proves claim (a).
$\blacksquare$

## 8. Claim (b)

**Two tapes of spread at most one.** Let every $o_i$ be $d$ or
$d+1$ and every $\ell_i$ be 1 or 2, with $\Delta_b\le1$ and
$\Delta_t\le1$ for some $\rho$, $\sigma$ in $[0,1]$. Then
$W\le1+3\alpha<6\le d/100$.

**Every pair of tapes, for $64\le M\le d/100$.** Let $b_0,\dots,
b_{M-1}$ be any word in $\{0,1\}$ with $x$ ones, and $p=x/M$. For
$i<j$, $e_j-e_i$ with $\rho=p$ is $(1-p)$ times the number of ones
among $b_i,\dots,b_{j-1}$ less $p$ times the number of zeros there, so
it lies between $-p(1-p)M$ and $p(1-p)M$. So the spread is at most
$M/4$. The same holds for the $\epsilon_i$. With these two slopes,
$W\le(1+\alpha)M/4+2\alpha\le0.0065\,d+3.17\le d/100$, because
$d\ge100M\ge6400$. $\blacksquare$

## 9. What the proof uses

Positivity enters through (1.5): the terms of $H_{<N}(q)$ are
positive, so $A_Nq^Nz_N>z_0$. Integrality enters twice: $z_N$ is an
integer in (4.2), and a non-zero element of $\mathbb Z[1/2]$ is at
least the power of 2 that divides it. The two bands enter through
Lemma 2.2 only, and the identity $h+\alpha\sigma=r$ removes every
term in $m^2$.

The hypothesis $d\ge600$ is used for $W\le d/100$ against the
constants of section 7, and the bound $M\le2^{d/2}$ for
$\tfrac12\log m<d/4$ and $\log(2m)\le d/2$. The constant $1/25$ and
the two ranges are one workable choice; the second range has little
room, since its coefficient in (7.2) is $0.0035$.
