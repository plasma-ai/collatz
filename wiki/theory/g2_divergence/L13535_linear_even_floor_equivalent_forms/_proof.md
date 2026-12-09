---
name: theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_proof
desc: |
  Proof of the claim: the height of a term against its even steps;
  admissible slopes and cycles; typical starts and the passage from
  the linear floor to the critical moment; counted predecessors and
  the passage back; the count with a budget of even steps and its
  signed form; the staircase valuation as a first mismatch; what the
  squared-logarithm floor gives; the programs; and what the argument
  uses.
tags: []
sources: []
created: 2026-12-02T00:43:51Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_proof

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|..]]

This page holds the argument for
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535]].
It is author-recorded. Sections 1, 2, 5 and 6 are elementary. Section 3
uses the typical descent proved in section 1 of the proof of L13523.
Section 4 uses L13522, through section 2 of that proof. Section 7 uses
L13534.

## Setting

$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, on the integers
$x\ge0$; $T(0)=0$. For $n\ge0$ and $t\ge0$, $a_t(n)$ is the number of
odd terms among $n,T(n),\ldots,T^{t-1}(n)$ and $E_t(n)=t-a_t(n)$.
$b(n)=1+\lfloor\log_2n\rfloor$ is the bit length of $n\ge1$. Put

$$
\alpha=\log_23,\qquad p=\frac1\alpha,\qquad\kappa=\frac1{2-\alpha},\qquad
L_*=\frac\kappa{1-p}=6.52835\ldots,\qquad
D(z)=\log_2\frac{1+z}2 ,
$$

and $q_h=\lfloor L_*h\rfloor$. Then $1+\alpha\kappa=2\kappa$,
$L_*-\kappa=L_*p$ and $L_*>2\kappa$.

**Five statements.** Each is open.

- **(LF), the linear floor.** There are $c>0$ and $B$ with
  $E_t(n)\ge ct-B(1+b(n))$ for every $n\ge1$ and $t\ge0$.
- **(HS), the height saving.** There are $c'>0$ and $B'$ with
  $\log_2(T^t(n)+1)\le(\alpha-1-c')t+B'(1+b(n))$ for every $n\ge1$
  and $t\ge0$.
- **(SV), the staircase bound.** For an integer $y\ge1$, an integer
  $N\ge0$ and integers $0\le p_1<\cdots<p_N$ put

  $$
  \Sigma(y;p)=y+\sum_{j=1}^N3^{j-1}\Bigl(\frac23\Bigr)^{p_j},\qquad
  V(y;p)=v_2\bigl(\Sigma(y;p)\bigr),
  $$

  with $v_2$ the 2-adic valuation of a rational number. The statement:
  there is $C$ with $V(y;p)\le C(N+\log_2y)$ for every such $y$ and
  list.

- **(CM), the critical moment.** There are $z>1$, a real $\epsilon$
  with $0\le\epsilon<L_*(p\log_2z-D(z))$, and $C$ such that for every
  $h\ge1$

  $$
  Z_h=\sum_{0\le n<2^h}z^{a_{q_h}(n)}\ \le\ C\,2^{(1+\epsilon)h}\,2^{q_hD(z)} .
  $$

- **(EC), the empty count.** There is an integer $D\ge2$ such that,
  for every large $h$, no integer $1\le n<2^h$ has
  $E_{Dh}(n)\le\lfloor h/100\rfloor$.

**The signed sum.** Fix integers $D\ge2$ and $h\ge1$, and put
$s=\lfloor h/100\rfloor$,

$$
W=\sum_{l\le s}\binom hl,\qquad r=\lceil3\log_2W\rceil+5,\qquad
\tau=\lceil r/\alpha\rceil .
$$

Let $w$ run over the words of $h$ parities with at most $s$ even
letters; $n_w$ is the integer of $[0,2^h)$ whose first $h$ parities are
$w$, $i$ is the number of even letters of $w$, $a=h-i$, and
$y_w=T^h(n_w)$. There is one such $n_w$: by clause (A) of
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]
the first $h$ parities of an integer depend only on its residue modulo
$2^h$, and each word comes from one residue. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) For $v\ge0$ put $G_w(v)=1$ if
$E_{(D-1)h}(v)\le s-i$ and $G_w(v)=0$ otherwise, and for
$0\le k\le a$ let $F_k(c)$ be the mean of $G_w$ over the integers
$v\in[0,3^a)$ with $v\equiv c\pmod{3^k}$. When $\tau\le a$ for every
such $w$, the *signed sum* is

$$
S_h(D)=\sum_w\ \sum_{k=a-\tau}^{a-1}\bigl(F_{k+1}(y_w)-F_k(y_w)\bigr).
$$

- **(SE), the signed estimate.** There is an integer $D\ge2$ with
  $S_h(D)\le1/2$ for every large $h$.

**The theorem.**

- **(a)** For every $n\ge1$ and $t\ge0$,

  $$
  \log_2(n+1)+(\alpha-1)t-\alpha E_t(n)\ \le\ \log_2(T^t(n)+1)\ \le\
  \log_2(n+1)+(\alpha-1)t-\log_2\tfrac94\,E_t(n).
  $$

  So (LF) and (HS) are equivalent.

- **(b)** If a real $A\ge0$ is admissible in the sense of L13523, then
  (LF) holds with $c=\min(1/(1+A),\,1-p)$.
- **(c)** (LF) implies (CM).
- **(d)** (CM) implies (LF).
- **(e)** There is $h_1$ such that for every integer $D\ge2$ and
  every $h\ge h_1$: $\tau\le a$ for every word of the sum, and
  $S_h(D)=P_h(D)-\theta$ with $0\le\theta\le1/(16W)$, where $P_h(D)$
  is the number of integers $1\le n<2^h$ with
  $E_{Dh}(n)\le\lfloor h/100\rfloor$. So $S_h(D)\le1/2$ exactly when
  $P_h(D)=0$, and (SE), (EC) and (LF) are equivalent.
- **(f)** For $y$ and $p_1<\cdots<p_N$ as in (SV), $V(y;p)$ is the
  least $t\ge0$ at which the parity of $T^t(y-1)$ differs from the
  letter at the position $t$ of the word that is even exactly at the
  positions $p_j$. So (SV) and (LF) are equivalent. (SV) is also
  equivalent to its case in which the $p_j$ are the positions of the
  first $N$ even terms of the orbit of $y-1$; there $V(y;p)$ is the
  position of the next even term.
- **(g)** For every $h\ge2^{1000}$, no integer $1\le n<2^h$ has
  $E_{6h}(n)\le(\log_2(6h))/100$. For every $h\ge2^{20}$, no integer
  $1\le n<2^h$ has $E_t(n)\le h/100$ at
  $t=2^{\lceil3\sqrt h\rceil}$.

Clause (d) uses L13522. The other clauses use no hypothesis.

## 1. Height and even steps

**Proof of (a).** Put $z_s=T^s(n)+1$. An odd term gives
$z_{s+1}=\tfrac32z_s$. An even term $x_s\ge2$ gives $z_s\ge3$ and
$z_{s+1}=\tfrac12(z_s+1)=\tfrac32z_s\cdot\tfrac13(1+1/z_s)$, with
$\tfrac13<\tfrac13(1+1/z_s)\le\tfrac49$. Multiply over the $t$ steps:
$\log_2z_t-\log_2z_0-(\alpha-1)t$ is a sum of $E_t(n)$ terms, each
between $-\alpha$ and $-\log_2\tfrac94$.

If (LF) holds, the upper bound gives (HS) with
$c'=c\log_2\tfrac94$ and $B'=1+B\log_2\tfrac94$, since
$\log_2(n+1)\le b(n)$. If (HS) holds, the lower bound gives
$\alpha E_t(n)\ge c't-B'(1+b(n))$, since $\log_2(n+1)\ge0$.
$\blacksquare$

## 2. Admissible slopes

For $n\ge1$, $N_t(n)$ is the number of maximal runs of odd terms that
start before time $t$, and $\rho(n)$ is the least $t\ge1$ with
$T^t(n)$ among the earlier terms, or $\infty$. In
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]]
a real $A\ge0$ is *admissible* when there are reals $\Lambda,B_0$ with
$a_t(n)\le A\,N_t(n)+\Lambda\log_2(n+1)+B_0$ for every $n\ge1$ and
every finite $t\le\rho(n)$.

**Lemma 2.1.** A cycle of positive integers under $T$ with period $P$
and $U$ odd members has $3^U<2^P$, so more than $(1-p)P$ of its
members are even.

*Proof.* The product of $T(x)/x$ over the cycle is 1. The factor is
$\tfrac12$ at an even member and $\tfrac12(3+1/x)$ at an odd one, and a
cycle has an odd member. So $2^P=\prod(3+1/x)>3^U$, the product over
the odd members. $\blacksquare$

**Proof of (b).** Enlarging $\Lambda$ if necessary, $\Lambda\ge0$. Two
runs of odd terms are separated by an even term, so $N_t\le E_t+1$.
For finite $t\le\rho(n)$, with $t=a_t+E_t$ and
$\log_2(n+1)\le b(n)$:

$$
E_t(n)\ \ge\ \frac{t-A-B_0-\Lambda\,b(n)}{1+A}. \tag{2.1}
$$

Let $\rho=\rho(n)$ be finite, $T^\rho(n)=T^\sigma(n)$ with
$\sigma<\rho$, and $P=\rho-\sigma$. For $t>\rho$ write
$t=t_0+mP$ with $\sigma\le t_0<\rho$ and $m\ge1$. From the time
$\sigma$ on the orbit is a cycle of period $P$, so by Lemma 2.1
$E_t(n)\ge E_{t_0}(n)+m(1-p)P$, and (2.1) holds at $t_0$. So

$$
E_t(n)\ge\min\Bigl(\frac1{1+A},\,1-p\Bigr)t-\frac{A+B_0+\Lambda\,b(n)}{1+A}
$$

for every $t$. $\blacksquare$

## 3. From the linear floor to the critical moment

Section 1 of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_proof|the proof page of L13523]]
proves the following, for every small fixed $\eta>0$, with absolute
implied constants. Outside a set of at most
$C_\eta2^{(1-\delta_\eta)H}$ odd integers $x$ of $H$ bits,
$\delta_\eta>0$, the odd terms $y_0=x,y_1,\ldots$ of the orbit of $x$
have an index $p_0=\kappa H+O(\eta H)$ with $b(y_{p_0})\le2\eta H$, and
$y_i\ge2^{\eta H/2}$ for $i\le p_0$. This holds for $H\ge H_0(\eta)$.

**Lemma 3.1 (typical starts).** There is an absolute $c_1$ such that
for every small $\eta>0$ there are $\delta>0$, $C$ and $h_0$ with the
following property. For $h\ge h_0$, all but at most $C2^{(1-\delta)h}$
integers $1\le n<2^h$ have a time $s_0$ with

$$
|s_0-2\kappa h|\le c_1\eta h,\qquad b(T^{s_0}(n))\le2\eta h,\qquad
a_{s_0}(n)\le(\kappa+c_1\eta)h .
$$

*Proof.* Leave out the $n<2^{(1-\eta)h}$ and the multiples of
$2^{\lceil\eta h\rceil}$: at most $2\cdot2^{(1-\eta)h}$ integers. Write
another $n$ as $2^gx$ with $x$ odd of $H$ bits, where $g<\eta h$ and
$(1-2\eta)h-1\le H\le h$. Leave out the $n$ whose $x$ is in the
exceptional set above; summing over $g$ and $H$ they number at most
$h^2C_\eta2^{(1-\delta_\eta)h}$. For the others, the orbit of $n$ makes
$g$ even steps and reaches $x$. With $e_i=v_2(3y_i+1)$, the term
$y_{p_0}$ comes $\sigma=\sum_{i<p_0}e_i$ steps later, of which $p_0$ are
odd, and

$$
2^\sigma=\frac x{y_{p_0}}\,3^{p_0}\prod_{i<p_0}\Bigl(1+\frac1{3y_i}\Bigr),
\qquad\text{so}\qquad
2^{H-1-2\eta H+\alpha p_0}\le2^\sigma<2^{H+\alpha p_0+1},
$$

because the product is between 1 and 2. So
$\sigma=(1+\alpha\kappa)H+O(\eta H)=2\kappa H+O(\eta H)$. Take
$s_0=g+\sigma$; then $s_0=2\kappa h+O(\eta h)$, and
$a_{s_0}(n)=p_0$. $\blacksquare$

**Proof of (c).** Let (LF) hold with $c\le1/2$ and $B$. Put
$d=c(L_*-2\kappa)/2>0$. Take $\eta$ small, $h$ large, and $n$ as in
Lemma 3.1, with $v=T^{s_0}(n)$. The $q_h-s_0$ steps after the time
$s_0$ are steps of $v$, and by (LF) at least
$c(q_h-s_0)-B(1+2\eta h)$ of them are even. With
$q_h-s_0=(L_*-2\kappa)h+O(\eta h+1)$,

$$
a_{q_h}(n)\le a_{s_0}(n)+(1-c)(q_h-s_0)+B(1+2\eta h)
\le\bigl(L_*-\kappa-2d\bigr)h+O_{B}(\eta h+1)\le(L_*p-d)h
$$

when $\eta$ is small enough in terms of $c$ and $B$, and $h$ is large.
Fix such an $\eta$, with its $\delta$ and $C$. The start 0 contributes
1 to $Z_h$, and an exceptional start at most $z^{q_h}$, so for $z>1$

$$
Z_h\le1+2^h\,z^{(L_*p-d)h}+C\,2^{(1-\delta)h}z^{L_*h} .
$$

Now $D(z)/\log_2z\to\tfrac12<p$ as $z\to1$. Choose $z>1$ with
$L_*\log_2z\le\delta/2$ and $D(z)<p\log_2z$, and put
$\epsilon=\max(0,(L_*p-d)\log_2z-L_*D(z))$. Then
$0\le\epsilon<L_*(p\log_2z-D(z))$. Since $q_h>L_*h-1$, the second term
is at most $2^{D(z)}2^{(1+\epsilon)h}2^{q_hD(z)}$, and the third is at
most $C2^h$. This is (CM) for large $h$, and the finitely many other
$h$ are covered by the constant. $\blacksquare$

## 4. From the critical moment to the linear floor

Section 2 of the proof page of L13523 proves the following from
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]],
for every small fixed $\eta>0$, with absolute implied constants. Let
$u$ be a positive odd integer prime to 3, and let $h$ be large with
$b(u)\le\gamma h$, where $\gamma=\gamma(\eta)>0$. Then there are at
least $2^{h-3b(u)-\log_2D_0-1}$ odd integers $x\in[2^h/32,2^h)$,
with $D_0$ the constant of L13522, whose odd terms reach $u$ after
$k$ odd steps, $k=\kappa h+O(\eta h)$, and such that the descent of
section 3 above occurs on the way: an odd term $v=y_{p_0}$ with
$b(v)\le2\eta h$ and $p_0=\kappa h+O(\eta h)$, all earlier odd terms
so large that the product of Lemma 3.1 is below 2, and at most
$(202/3)\log_2v$ odd steps from $v$ to $u$.

**Lemma 4.1 (the incoming time).** For such an $x$, the number $s$ of
steps of $T$ from $x$ to $u$ is at most $2\kappa h+O(\eta h)$, with an
absolute implied constant.

*Proof.* Up to $v$ the count is that of Lemma 3.1:
at most $2\kappa h+O(\eta h)$ steps. From $v$ to $u$ there are
$O(\eta h)$ odd terms $x_i$, and each has
$2^{e_i}=(3x_i+1)/x_{i+1}\le4x_i/x_{i+1}$, so the steps number at most
twice the odd terms plus $\log_2(v/u)$. $\blacksquare$

**Proof of (d).** Suppose (LF) fails. For every integer $j\ge2$ there
are $n_j\ge1$ and $t_j$ with
$E_{t_j}(n_j)<t_j/j-j(1+b(n_j))$. So $t_j\ge j^2(1+b(n_j))$.

*A start prime to 6.* Remove the leading even terms of $n_j$, at most
$b(n_j)$ steps. If the odd term reached is divisible by 3, go on to the
next odd term, at most $b(n_j)+2$ steps further; it is
$(3x+1)/2^e$, prime to 3. Call the result $u_j$. It is odd and prime
to 3, $b(u_j)\le b(n_j)+2$, and among the first
$t_j'=t_j-O(1+b(n_j))$ terms of its orbit fewer than $t_j/j$ are even.
So $b(u_j)=o(t_j')$ and $E_{t_j'}(u_j)=o(t_j')$ as $j\to\infty$.

*Many starts with many odd terms.* Fix a small $\eta$, let $h=h_j$ be
the nearest integer to $t_j'/(L_*-2\kappa)$, and take the integers $x$
above for $u=u_j$; for large $j$ the conditions on $b(u)$ hold. The
orbit of such an $x$ reaches $u_j$ at a time
$s\le2\kappa h+O(\eta h)$ with $k\ge\kappa h-O(\eta h)$ odd terms, and
continues as the orbit of $u_j$. Among the first $\min(q_h-s,t_j')$
terms of $u_j$ at most $E_{t_j'}(u_j)$ are even, and
$\min(q_h-s,t_j')\ge(L_*-2\kappa)h-O(\eta h)-1$. So

$$
a_{q_h}(x)\ \ge\ (L_*-\kappa)h-O(\eta h)-o(h)=L_*p\,h-O(\eta h)-o(h) .
$$

These $x$ lie in $[0,2^h)$ and number at least $2^{h-o(h)}$. So for
every $z>1$,

$$
\limsup_{h\to\infty}\frac1h\log_2Z_h\ \ge\ 1+\bigl(L_*p-c_2\eta\bigr)\log_2z ,
$$

with $c_2$ absolute; and $\eta$ is arbitrary. But (CM), with its $z$
and $\epsilon$, gives
$\limsup h^{-1}\log_2Z_h\le1+\epsilon+L_*D(z)<1+L_*p\log_2z$.
$\blacksquare$

## 5. The count with a budget, and its signed form

**Lemma 5.1 (the endpoint).** For $0\le n<2^h$ with $a$ odd terms
among its first $h$: $0\le T^h(n)<3^a$.

*Proof.* Extend $T$ to all integers by the same two formulas. For
every integer $x$ and $i\ge0$, $2^iT^i(x)=3^{a_i}x+C_i$, where $a_i$
and $C_i$ depend only on the first $i$ parities of $x$: an even step
leaves both sides unchanged and an odd step gives
$C_{i+1}=3C_i+2^i$. By induction on $i\le h$ the integers $n$ and
$n-2^h$ have the same first $i$ parities and
$T^i(n-2^h)=T^i(n)-3^{a_i}2^{h-i}$: the formula at $i$ follows from
the common parities, and for $i<h$ it makes the two terms differ by an
even number. So $T^h(n-2^h)=T^h(n)-3^a$. The map $T$ sends negative
integers to negative integers, and $n-2^h<0$. $\blacksquare$

**Proof of (e).** *The sizes.* $W\le2^{hH_2(1/100)}$ and
$H_2(1/100)<0.081$, so $r\le0.243h+6$ and $\tau\le0.16h+5$. Every word
of the sum has $a\ge h-s\ge0.99h$. So for large $h$, $\tau\le a$ and
$r\le h\le(D-1)h$. Also $3^\tau\ge2^r\ge32W^3$.

*The fine end.* The word of 0 is all even, so $n_w\ge1$, and by Lemma
5.1, $y_w\in[0,3^a)$. $F_a(y_w)=G_w(y_w)$, which is 1 exactly when
$E_{(D-1)h}(T^h(n_w))\le s-i$, that is, $E_{Dh}(n_w)\le s$. Each
integer $1\le n<2^h$ with $E_{Dh}(n)\le s$ has at most $s$ even terms
among its first $h$, so it is $n_w$ for one word of the sum. Hence
$\sum_wF_a(y_w)=P_h(D)$.

*The coarse end.* The integers $v\in[0,3^a)$ in one class modulo
$3^{a-\tau}$ form a progression of $3^\tau$ terms with an odd
difference. So each residue modulo $2^r$ is taken by at most
$3^\tau/2^r+1\le2\cdot3^\tau/2^r$ of them. If $G_w(v)=1$, then $v$ has
at most $s$ even terms among its first $r$, because
$r\le(D-1)h$; the first $r$ parities depend on $v$ modulo $2^r$, and
at most $\sum_{l\le s}\binom rl\le W$ residues qualify. So
$F_{a-\tau}(c)\le2W/2^r$ for every $c$. There are at most $W$ words, so

$$
0\le\theta:=\sum_wF_{a-\tau}(y_w)\le\frac{2W^2}{2^r}\le\frac1{16W} .
$$

*The sum.* The inner sum of $S_h(D)$ telescopes to
$F_a(y_w)-F_{a-\tau}(y_w)$. So $S_h(D)=P_h(D)-\theta$. $P_h(D)$ is an
integer, so $S_h(D)\le1/2$ exactly when $P_h(D)=0$. Hence (SE) and
(EC) are equivalent.

*(LF) gives (EC).* (LF) at $t=0$ gives $B\ge0$. Take an integer
$D\ge\max(2,(B+1)/c)$. For $1\le n<2^h$, $b(n)\le h$ and
$E_{Dh}(n)\ge cDh-B(1+h)\ge h-B$, above $h/100$ for large $h$.

*(EC) gives (LF).* Let (EC) hold with $D$ for $h\ge h_2$. Given
$n\ge1$ and $t\ge0$, put $h=\lfloor t/D\rfloor$. If
$h\ge\max(h_2,b(n))$, then $n<2^h$ and
$E_t(n)\ge E_{Dh}(n)>\lfloor h/100\rfloor>t/(100D)-2$. Otherwise
$t<D(h_2+b(n)+1)$ and $E_t(n)\ge0\ge t/(100D)-(h_2+b(n)+1)/100$.
$\blacksquare$

## 6. The staircase

Let $y\ge1$ and $0\le p_1<\cdots<p_N$ be as in (SV), and put
$a_j=p_j-j+1$, the number of integers of $[0,p_j)$ that are not listed.
$\Sigma(y;p)$ is a positive rational number whose denominator is a
power of 3, so $V=V(y;p)$ is a finite integer and $V\ge0$. For
$N\ge1$,

$$
3^{a_N}\,\Sigma(y;p)=3^{a_N}y+D_N,\qquad
D_N=\sum_{j=1}^N2^{p_j}3^{a_N-a_j},
$$

so $V=v_2(3^{a_N}y+D_N)$, the valuation of an integer. This is the
form on
[[research/g2_divergence/growth_ceiling_l984/_index|the research page on the growth ceiling]].

**Lemma 6.1 (the first mismatch).** Let $w$ be the infinite word that
is even exactly at the positions $p_1,\ldots,p_N$, and $n=y-1$. For
every $t\ge0$: the first $t$ parities of $n$ are the first $t$ letters
of $w$ if and only if $t\le V$.

*Proof.* Put $A_0=y$ and, for $s\ge0$, $A_{s+1}=3A_s$ if $s$ is not
listed and $A_{s+1}=A_s+2^s$ if it is. By induction on $t$, with $k$
the number of listed positions below $t$,

$$
A_t=3^{t-k}y+\sum_{j\le k}2^{p_j}3^{t-k-a_j}
=3^{t-k}\Bigl(y+\sum_{j\le k}3^{j-1}\Bigl(\frac23\Bigr)^{p_j}\Bigr),
$$

an integer, since $t-k-a_j$ is the number of unlisted positions
between $p_j$ and $t$. The terms of $\Sigma(y;p)$ left out have
$p_j\ge t$, so they are divisible by $2^t$ in the ring of the rational
numbers with odd denominator. Hence $2^t$ divides $A_t$ if and only if
$t\le V$.

In the coordinate $z=x+1$ an odd term gives $z\mapsto\tfrac32z$ and an
even term gives $z\mapsto\tfrac12(z+1)$, the term 0 included. So if the
first $t$ parities of $n$ are those of $w$, then
$A_s=2^s(T^s(n)+1)$ for every $s\le t$, and $2^t$ divides $A_t$.

Conversely, let $2^t$ divide $A_t$. Going down: if $2^{s+1}$ divides
$A_{s+1}$ and $s$ is not listed, then $2^{s+1}$ divides $A_s$; if $s$
is listed, then $A_s\equiv2^s\pmod{2^{s+1}}$. So for every $s<t$ the
number $z_s=A_s/2^s$ is an integer, even when $s$ is not listed and odd
when it is. Going up from $z_0=n+1$: if $z_s=T^s(n)+1$, then $T^s(n)$
is odd exactly when $s$ is not listed, the rule for $A_{s+1}$ is the
step of $T$, and $z_{s+1}=T^{s+1}(n)+1$. So the first $t$ parities of
$n$ are those of $w$. $\blacksquare$

So $V$ is the first position at which the parity of the orbit of
$y-1$ differs from $w$. When the $p_j$ are the positions of the first
$N$ even terms of that orbit, the difference is at the next even term.
In particular the orbit of a positive integer has infinitely many even
terms.

**Proof of (f).** The first statement is Lemma 6.1.

*(LF) gives (SV).* Let $y\ge2$ and $n=y-1$. The first $V$ parities of
$n$ are those of $w$, so $E_V(n)\le N$, and (LF) gives
$cV\le N+B(1+b(n))$. Here $1+b(n)\le2+\log_2y\le3\log_2y$. For $y=1$
the orbit of 0 has only even terms, so $V\le N$. Hence (SV) holds with
$C=\max(1,1/c,3B/c)$.

*(SV) gives (LF).* Let $n\ge1$ and $t\ge0$. Take $y=n+1$ and for the
list the positions below $t$ of the even terms of $n$, so that
$N=E_t(n)$. The first $t$ parities of $n$ are those of $w$, so
$t\le V\le C(E_t(n)+\log_2(n+1))$ and $E_t(n)\ge t/C-b(n)$.

*The case of the orbit.* The second passage uses (SV) only for lists
made of the first $N$ even positions of the orbit of $y-1$. So that
case of (SV) gives (LF), and (LF) gives (SV) for every list.
$\blacksquare$

## 7. What the squared-logarithm floor gives

**Proof of (g).** Let $1\le n<2^h$. For the first statement, $N=6h$
has $N\ge2^{1000}$ and $N\ge5(1+h)\ge5(1+b(n))$, so clause (b) of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
gives $E_{6h}(n)>(\log_2(6h))/100$. For the second, clause (c) of
L13534 at $t=2^{\lceil3\sqrt h\rceil}$ has $\log_2t\ge3\sqrt h$ and,
for its $U=\max(2^{1000},100(2+b(n)))$,
$\log_2U\le\max(1000,\log_2(100(2+h)))\le\sqrt h$ for $h\ge2^{20}$, so
$E_t(n)\ge((3\sqrt h-2)^2-h)/400>h/100$. $\blacksquare$

So the count of (EC) is empty when the budget $\lfloor h/100\rfloor$ is
replaced by a logarithm of $h$, and also when the clock $Dh$ is
replaced by $2^{\lceil3\sqrt h\rceil}$. (EC) asks for the budget
$h/100$ at a clock $Dh$.

## 8. What was checked by program

The [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/evidence/_index|evidence]]
checks clause (a) and Lemma 5.1 on real orbits; Lemma 2.1 on the cycle
of 1 and on rational cycles; the constants of the setting; the
identity $S_h(D)=P_h(D)-\theta$ and the bound on $\theta$ by direct
enumeration at small sizes, where $\tau\le a$ is imposed by hand;
Lemma 6.1 on every list of positions below 10 for $y\le300$, and on
real orbits; the numerical facts of sections 5 and 7; and, on the
mirror interval, that the start $-1$ gives the analogue of $P_h(D)$
the value at least 1. As
data, it lists the least number of even terms among the first $Dh$ of
a positive start below $2^h$, for $h\le16$. Nothing in it tests
clauses (c) and (d).

## 9. What the argument uses, and what it does not give

**Uses.** Clause (A) of L118, for the words of the signed sum and of
section 5. The typical descent of section 1 of the proof of L13523, in
section 3. L13522, through
section 2 of that proof, in section 4 only. L13534, in section 7 only.

**Does not give.**

- **None of the statements.** The claim says that they stand or fall
  together, (CM) with the others on L13522.
- **Nothing from L984 to (LF).** L984 asks, for each start, that the
  upper density of odd steps be below 1. (LF) is uniform in the start
  and holds at every time. (LF) gives L984 in its explicit form; no
  converse is proved.
- **No bound for the moment at another horizon or on another
  interval.** (CM) is at the horizon $L_*$ on $[0,2^h)$. On the mirror
  interval the start $-1$ refutes it.
