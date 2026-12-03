---
name: theory/g2_divergence/L13545_path_cost_negative_base_weight/_proof
desc: |
  The proof of L13545. The division by -3/2 with digits 0, 1, 2 and
  its roundoff; the carries that turn an integer polynomial at -3/2
  into the digits of its value, and a count of the digits they leave;
  the two comparisons between the cost of a path and the number of
  non-zero digits; products; the columns of consecutive squares, from
  above by the cost of the root and from below by a second difference;
  and the two reductions of a polynomial floor for the cost to a count
  of occupied columns. Complete on the page.
tags: []
sources: []
created: 2026-12-02T23:16:00Z
updated: 2026-12-02T23:16:00Z
---

# theory/g2_divergence/L13545_path_cost_negative_base_weight/_proof

[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|..]]

This page proves
[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545]].
It is author-recorded. Sections 1 to 5 use no other claim. Section 6
uses two claims by their statements:
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 (c) (tier 0), for the form of (T) on paths]],
and
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543 (d) (tier 0), for the unconditional floor on the cost]].

Throughout $q=2/3$, $\rho=3/2$, $\alpha=-3/2$ and $\lambda=\ln(3/2)$.
We use $2/5<\lambda$, which holds because $e^{2/5}<3/2$.

## 1. The division

For an integer $v$ put

$$
\delta(v)=2v-3\lfloor 2v/3\rfloor\in\{0,1,2\},\qquad
G(v)=-\lfloor 2v/3\rfloor .
$$

So $2v=\delta(v)-3G(v)=\delta(v)+\alpha\cdot2G(v)$, and

$$
G(v)=-qv+\tfrac13\delta(v). \tag{1.1}
$$

**Lemma 1.1 (the expansion).** *For every integer $v$ some $G^T(v)$
is $0$, and $2v=\sum_{j<T}\delta(G^jv)\alpha^j$. If
$2v=\sum_{j=0}^Nd_j\alpha^j$ with all $d_j\in\{0,1,2\}$, then
$d_j=\delta(G^jv)$ for $j\le N$ and $G^{N+1}(v)=0$.*

*Proof.* By (1.1), $\lvert G(v)\rvert\le\tfrac23\lvert v\rvert+\tfrac23
<\lvert v\rvert$ for $\lvert v\rvert\ge3$, and

$$
-2\to2\to-1\to1\to0 .
$$

So the orbit of $v$ under $G$ reaches $0$, and iterating
$2v=\delta(v)+\alpha\cdot2G(v)$ gives the sum. For uniqueness put
$X=\sum_{j=1}^Nd_j\alpha^{j-1}$, a rational whose denominator is a
power of 2. Then $2v-d_0=\alpha X$, so $X=-2(2v-d_0)/3$, and 3 must
divide $2v-d_0$. Hence $d_0=\delta(v)$ and $X=2G(v)$, which is an
expansion of $G(v)$ with one digit fewer. Induct on $N$; when no digit
is left, $2G^{N+1}(v)=0$. $\square$

The **weight** $w(m)$ of an integer $m\ge1$ is the number of $j$ with
$\delta(G^jm)\ne0$. This numeration system, base $-3/2$ with digits
$0,1,2$ for twice the integer, is that of Rossi and Thuswaldner; no
statement of their paper is used.

**Lemma 1.2 (roundoff).** *For every integer $e$ and every $j\ge0$,*

$$
-\tfrac45<G^j(e)-(-q)^je<\tfrac65 .
$$

*Proof.* By (1.1),
$G^j(e)-(-q)^je=\sum_{i=0}^{j-1}(-q)^i\,\tfrac13\delta(G^{j-1-i}e)$,
with each $\tfrac13\delta$ in $[0,\tfrac23]$. The terms with even $i$
are at least 0 and sum to less than
$\tfrac23/(1-q^2)=\tfrac65$; those with odd $i$ are at most 0 and sum
to more than $-\tfrac23q/(1-q^2)=-\tfrac45$. $\square$

Let $\tau(e)$ be the least $T\ge0$ with $G^T(e)=0$. So
$\tau(0)=0$, $\tau(1)=1$, $\tau(-1)=2$, $\tau(2)=3$ and $\tau(-2)=4$.

**Lemma 1.3 (the time to die).** *For every integer $e$,*

$$
\log_\rho(1+\lvert e\rvert)-\log_\rho\tfrac{11}5<\tau(e)\le
\lceil\log_\rho(1+\lvert e\rvert)\rceil+3 .
$$

*Proof.* At $j=\tau(e)$ Lemma 1.2 gives
$\lvert e\rvert<\tfrac65\rho^{\tau(e)}$, so
$1+\lvert e\rvert<\tfrac{11}5\rho^{\tau(e)}$. At
$j=\lceil\log_\rho(1+\lvert e\rvert)\rceil$ we have
$q^j\lvert e\rvert<1$, so the integer $G^j(e)$ lies strictly between
$-\tfrac95$ and $\tfrac{11}5$: it is one of $-1,0,1,2$, and dies in at
most 3 more steps. $\square$

## 2. Carries

Let $Q(Z)=\sum_{n\ge0}c_nZ^n$ have integer coefficients. Its
**carries** and **digits** are defined by $e_0=0$ and

$$
2e_n+c_n=3s_n+d_n,\qquad d_n\in\{0,1,2\},\qquad e_{n+1}=-s_n .
$$

**Lemma 2.1.** *For every $N\ge-1$,
$\sum_{n\le N}c_n\alpha^n=\sum_{n\le N}d_n\alpha^n
+2e_{N+1}\alpha^{N+1}$. Beyond the degree of $Q$ the carry moves by
$G$, so it is eventually $0$ and $Q(\alpha)=\sum_nd_n\alpha^n$, a
finite sum. If $Q(\alpha)=2u$ with $u$ an integer, then
$d_n=\delta(G^nu)$ for every $n$.*

*Proof.* Induction on $N$; the case $N=-1$ is $0=2e_0$. Adding the
term of index $N+1$,

$$
(2e_{N+1}+c_{N+1})\alpha^{N+1}=d_{N+1}\alpha^{N+1}+3s_{N+1}\alpha^{N+1}
=d_{N+1}\alpha^{N+1}+2e_{N+2}\alpha^{N+2},
$$

because $3=-2\alpha$. Where $c_n=0$, $s_n=\lfloor2e_n/3\rfloor$ and
$e_{n+1}=G(e_n)$, $d_n=\delta(e_n)$. The last sentence is the
uniqueness of Lemma 1.1. $\square$

A place $n$ is **occupied** in a finite family of polynomials when
some member has $d_n\ne0$, and is an **input place** when some member
has $c_n\ne0$.

**Lemma 2.2 (the count for a family).** *Let $Q_h$, $h\in S$, be
finitely many integer polynomials and $B_n=\max_h\lvert c_{h,n}\rvert$.
The number of occupied places is at most*

$$
\sum_{n\ \mathrm{input}}\bigl(7+\log_\rho(1+B_n)\bigr).
$$

*Proof.* Put $T_n=\max_h\tau(e_{h,n})$. Then $T_0=0$, and $T_n=0$
for all large $n$.

At a place that is not an input place every member moves by $G$. So
$T_{n+1}=T_n-1$ if $T_n\ge1$ and $T_{n+1}=0$ if $T_n=0$; and a digit
$d_{h,n}=\delta(e_{h,n})$ is non-zero only if $e_{h,n}\ne0$, hence
only if $T_n\ge1$.

At an input place, $\lvert s\rvert\le(2\lvert e\rvert+B_n+2)/3$, so

$$
1+\lvert e_{h,n+1}\rvert\le\frac{2\lvert e_{h,n}\rvert+B_n+5}3
\le(1+\lvert e_{h,n}\rvert)(1+B_n),
$$

the last step because $B_n\ge1$. By Lemma 1.3, and
$\log_\rho\tfrac{11}5<2$,

$$
\tau(e_{h,n+1})\le\log_\rho(1+\lvert e_{h,n+1}\rvert)+4
<\tau(e_{h,n})+6+\log_\rho(1+B_n).
$$

So $T_{n+1}<T_n+6+\log_\rho(1+B_n)$ there.

The increments $T_{n+1}-T_n$ sum to 0 over all $n$. Each place that
is not an input place and has $T_n\ge1$ contributes $-1$. So there
are fewer than $\sum_{n\ \mathrm{input}}(6+\log_\rho(1+B_n))$ such
places. An occupied place is one of these or an input place. $\square$

**Lemma 2.3 (height 2).** *If $\lvert c_n\rvert\le2$ for every $n$
and $s$ of the $c_n$ are non-zero, then every carry lies in $[-2,2]$
and at most $5s$ of the digits $d_n$ are non-zero.*

*Proof.* If $\lvert e_n\rvert\le2$ then
$\lvert2e_n+c_n\rvert\le6$, so $\lvert s_n\rvert\le2$. A place with
$d_n\ne0$ has $c_n\ne0$ or $e_n\ne0$. If $c_n=0\ne e_n$, let $n_0<n$ be
the last input place before $n$, which exists because the carry is 0
until the first input; then
$e_n=G^{n-n_0-1}(e_{n_0+1})\ne0$ with
$\lvert e_{n_0+1}\rvert\le2$, so $n-n_0-1<\tau(e_{n_0+1})\le4$. So
each input place is followed by at most 4 such places. $\square$

## 3. Cost and weight

A **path** is a finite sequence of positive integers
$x_0=1,\dots,x_J$ with $2x_i=3x_{i-1}+a_i$ and $\lvert a_i\rvert\le2$;
its **cost** is the number $k$ of non-zero $a_i$. For $m\ge1$,
$d(m)$ is the least cost of a path that ends at $m$. Unrolling the
recursion,

$$
2x_J=2\rho^J+\sum_{i=1}^Ja_i\rho^{J-i}=K(\alpha),\qquad
K(Z)=2(-Z)^J+\sum_{i=1}^Ja_i(-Z)^{J-i}. \tag{3.1}
$$

$K$ has coefficients of absolute value at most 2, exactly $k+1$ of
them non-zero, and their absolute values sum to at most $2(k+1)$.

On a path, $2x_i+4\le3(x_{i-1}+2)$ and
$3x_{i-1}=2x_i-a_i\le(2+\lvert a_i\rvert)x_i$. So

$$
\rho^J2^{-k}\le x_J,\qquad x_J+2\le3\rho^J. \tag{3.2}
$$

**Theorem 3.1.** *For every integer $m\ge1$,*

$$
d(m)+1\le w(m)\le5\,(d(m)+1).
$$

*Proof.* *The right side.* Take a path to $m$ of cost $d(m)$. By
(3.1) and Lemma 2.1 the digits of $K$ are the digits
$\delta(G^nm)$, and by Lemma 2.3 at most $5(d(m)+1)$ of them are
non-zero.

*The left side.* Put $v_j=G^j(m)$ and $T=\tau(m)\ge1$. Since
$G(v)=0$ only for $v\in\{0,1\}$, $v_{T-1}=1$, whose digit is 2. For
$j\le T-2$ the integers $v_j$ and $v_{j+1}$ are non-zero of opposite
signs, because $G(v)\le-1$ for $v\ge2$ and $G(v)\ge1$ for $v\le-1$.
With $\sigma$ the sign of $v_j$, the identity
$2v_j=\delta(v_j)-3v_{j+1}$ reads

$$
2\lvert v_j\rvert=3\lvert v_{j+1}\rvert+\sigma\,\delta(v_j).
$$

So $\lvert v_{T-1}\rvert=1,\lvert v_{T-2}\rvert,\dots,\lvert v_0\rvert=m$
is a path. Its cost is the number of non-zero digits among
$\delta(v_0),\dots,\delta(v_{T-2})$, which is $w(m)-1$. $\square$

## 4. Products

**Theorem 4.1.** *If $m$ and $m'$ are the ends of paths of costs $k$
and $k'$, then $w(mm')\le34(k+1)(k'+1)$. So*

$$
d(mm')+1\le w(mm')\le34\,(d(m)+1)(d(m')+1).
$$

*Proof.* With $K,K'$ from (3.1) put $Q=-(1+Z)KK'$. Since
$-(1+\alpha)=\tfrac12$, $Q(\alpha)=\tfrac12\cdot2m\cdot2m'=2mm'$. The
product $KK'$ has at most $(k+1)(k'+1)$ non-zero coefficients, of
absolute sum at most $4(k+1)(k'+1)$; so $Q$ has at most
$2(k+1)(k'+1)$ non-zero coefficients, of absolute sum at most
$8(k+1)(k'+1)$. Lemma 2.2 for the one polynomial $Q$, with
$\log_\rho(1+x)\le x/\lambda$, bounds $w(mm')$ by
$(14+8/\lambda)(k+1)(k'+1)$, and $8/\lambda<20$. The left inequality
is Theorem 3.1. $\square$

## 5. The columns of consecutive squares

For integers $m,H\ge1$ let $U(m,H)$ be the number of places $j$ at
which some square $(m+h)^2$, $0\le h<H$, has a non-zero digit. So
$U(m,1)=w(m^2)$ and $U$ is non-decreasing in $H$.

**Theorem 5.1 (from above).** *If $m$ is the end of a path of cost
$k$, then for every $H\ge1$*

$$
U(m,H)\le34(k+1)^2+(k+1)\bigl(14+2\log_\rho(16H)\bigr)
+14+2\log_\rho(4H^2).
$$

*Proof.* With $K$ from (3.1) put

$$
Q_h=-(1+Z)(K+2h)^2=-(1+Z)K^2-4h(1+Z)K-4h^2(1+Z),
$$

so that $Q_h(\alpha)=\tfrac12(2m+2h)^2=2(m+h)^2$. By Lemma 2.1 the
occupied places of the family $Q_0,\dots,Q_{H-1}$ are the places
counted by $U(m,H)$. Write the three parts as $A$, $hE$ and $h^2D$,
with coefficients $A_n$, $E_n$ and $D_n$. Then $A$ has at most
$2(k+1)^2$ non-zero coefficients, of absolute sum at most $8(k+1)^2$;
$E$ has at most $2(k+1)$, each of absolute value at most 16; and $D$
has two, equal to $-4$. With $B_n$ as in Lemma 2.2, at every place

$$
1+B_n\le\bigl(1+\lvert A_n\rvert\bigr)\bigl(1+(H-1)\lvert E_n\rvert\bigr)
\bigl(1+(H-1)^2\lvert D_n\rvert\bigr).
$$

There are at most $2(k+1)^2+2(k+1)+2$ input places. Lemma 2.2 gives

$$
U(m,H)\le7\bigl(2(k+1)^2+2(k+1)+2\bigr)+\frac{8(k+1)^2}\lambda
+2(k+1)\log_\rho(16H)+2\log_\rho(4H^2),
$$

using $1+16(H-1)\le16H$ and $1+4(H-1)^2\le4H^2$. Finally
$14+8/\lambda<34$. $\square$

**Theorem 5.2 (from below).** *Let $H\ge3$, $l=\lfloor(H-1)/2\rfloor$
and $Y_j(h)=G^j((m+h)^2)$. If the places $j$ and $j+1$ are both
unoccupied, then $Y_j(h)=Y_j(0)+Vh$ for $0\le h<H$ with integers
$Y_j(0)$ and $V$ divisible by 9, and $q^jl^2<2$. Consequently, when
$l^2\ge2$,*

$$
U(m,H)\ge\Bigl\lfloor\tfrac12\bigl\lfloor\log_\rho(l^2/2)\bigr\rfloor
\Bigr\rfloor+1>\log_\rho\frac l{\sqrt2}.
$$

*Proof.* A zero digit at $j$ means $3\mid Y_j(h)$ and
$Y_{j+1}(h)=-\tfrac23Y_j(h)$; a zero digit at $j+1$ then gives
$9\mid Y_j(h)$. By Lemma 1.2, $Y_j(h)=(-q)^j(m+h)^2+E_h$ with every
$E_h$ in an open interval of length 2. For a stride $t\ge1$ with
$h+2t<H$,

$$
Y_j(h)-2Y_j(h+t)+Y_j(h+2t)=2t^2(-q)^j+\theta,\qquad
\lvert\theta\rvert<4 .
$$

At $t=1$ the left side is divisible by 9 and of absolute value below
6, so it is 0: the row is affine, and its values and its slope are
divisible by 9. At $t=l$ and $h=0$ the left side is then 0, so
$2l^2q^j<4$.

For the count put $N=\lfloor\log_\rho(l^2/2)\rfloor\ge0$. Every
$j\le N$ has $q^jl^2\ge2$, so of the two places $2i,2i+1$ one is
occupied whenever $2i\le N$. These are $\lfloor N/2\rfloor+1$
disjoint pairs, and $\lfloor N/2\rfloor+1>\tfrac12\log_\rho(l^2/2)$.
$\square$

## 6. What the comparisons give

**Corollary 6.1 ((T) as a statement on digits).** *The hypothesis (T)
of L13516 holds if and only if there are $c>0$ and $C\ge0$ with
$w(m)\ge c\ln m-C$ for every integer $m\ge1$.*

*Proof.* By L13516 (c), (T) holds if and only if some $H>0$ has
$J\le H(k+1)$ on every path. If so, a path to $m$ of cost $d(m)$ has
$J\ge\log_\rho((m+2)/3)$ by (3.2), and Theorem 3.1 gives
$w(m)\ge d(m)+1\ge(\ln m-\ln3)/(\lambda H)$. Conversely, let
$w(m)\ge c\ln m-C$ and take a path of length $J$ and cost $k$ to $m$.
By Theorem 3.1 and (3.2),

$$
5(k+1)\ge w(m)\ge c\,(J\lambda-k\ln2)-C ,
$$

so $J\le H(k+1)$ with $H=(5+c\ln2+C)/(c\lambda)$. $\square$

**Corollary 6.2 (the unconditional floor).** *For every integer
$m\ge2$, with $t_m=\log_\rho((m+2)/3)$,*

$$
w(m)\ge1+\frac{(\log_2t_m-2)^2-10^6}{400}.
$$

*Proof.* Theorem 3.1 and the bound on $d(m)$ of L13543 (d).
$\square$

For $0<\beta\le1$ let **P($\beta$)** be: there are $c>0$ and $C\ge0$
with $d(m)+1\ge c(\ln m)^\beta-C$ for every integer $m\ge1$. Let
$b(m)$ be the bit length of $m$, and for $0<\eta\le1$ let
**S($\eta$)** be: there are $c>0$ and $b_0$ with
$U(m,b(m))\ge c\,b(m)^\eta$ for every integer $m\ge1$ with
$b(m)\ge b_0$ and $6^{\lceil\sqrt{b(m)}\rceil}\mid m$.

**Theorem 6.3.** *P($\beta$) implies S($\beta$), without the
divisibility condition and already for the one square $m^2$.
S($\eta$) implies P($\eta/2$).*

*Proof.* *First part.* By Theorem 3.1,
$U(m,H)\ge w(m^2)\ge d(m^2)+1\ge c(2\ln m)^\beta-C$, and
$\ln m\ge(b(m)-1)\ln2$.

*Second part.* Let $c,\eta,b_0$ be as in S($\eta$). It is enough to
find $c_1>0$ and $C_1$ with

$$
k+1\ge c_1J^{\eta/2}-C_1 \tag{6.1}
$$

for every path, of length $J$ and cost $k$: applied to a path to $m$
of cost $d(m)$, with $J\ge(\ln m-\ln3)/\lambda$ from (3.2), it gives
P($\eta/2$).

If $k+1\ge\sqrt J/100$, (6.1) holds with $c_1=1/100$. Let
$k+1<\sqrt J/100$ and $J\ge4b_0$. The last $\lfloor J/2\rfloor$ edges
hold at most $k$ paid edges, which cut the others into at most $k+1$
runs of consecutive free edges. The longest run has length

$$
g\ge\frac{\lfloor J/2\rfloor-k}{k+1}\ge\frac J{3(k+1)},
$$

because $k+1<J/6$. Let it start at the state $x_s$, $s\ge J/2$. Its
states are $\rho^ix_s$, $0\le i\le g$, so $x_s=2^gu$ with $u$ an
integer. Put $r=\lfloor g/2\rfloor$ and $m=x_{s+r}=3^r2^{g-r}u$; then
$6^r\mid m$. By (3.2) for the path $x_0,\dots,x_{s+r}$, whose cost is
at most $k$,

$$
\tfrac J2\log_2\rho-k\le\log_2m,\qquad m+2\le3\rho^J ,
$$

so $J/4\le b(m)\le J+3$. Also

$$
r\ge\frac J{6(k+1)}-\frac12>\frac{100}6\sqrt J-\frac12
\ge\sqrt{J+3}+1>\bigl\lceil\sqrt{b(m)}\,\bigr\rceil .
$$

So S($\eta$) applies to $m$: $U(m,b(m))\ge c(J/4)^\eta$. Theorem 5.1
for the same $m$, with $X=k+1$ and $\Lambda=\log_\rho(16\,b(m))>6$,
gives

$$
U(m,b(m))\le34X^2+14X+2X\Lambda+14+4\Lambda\le34(X+\Lambda)^2 .
$$

Hence $k+1\ge\sqrt{c/34}\,(J/4)^{\eta/2}-\log_\rho(16(J+3))$. The
logarithm is $o(J^{\eta/2})$, and the finitely many $J<4b_0$ go into
$C_1$. $\square$

**Remark 6.4 (other forms of P).** By L13543 (d),
$D_\varepsilon(m)\ge(d(m)-1)/2$ for $0<\varepsilon\le1/10$, so
P($\beta$) gives $D_\varepsilon(m)\ge\tfrac c2(\ln m)^\beta-\tfrac C2-1$.
By Theorem 3.1, P($\beta$) holds if and only if
$w(m)\ge c'(\ln m)^\beta-C'$ for every $m$, for some $c'>0$ and $C'$.
By (3.2), as in Corollary 6.1, P($\beta$) holds if and only if some
$H$ has $J\le H(k+1)^{1/\beta}$ on every path. Such a bound gives
$v_2(x_i)\le H(k_i+1)^{1/\beta}$ at every state of every path, where
$k_i$ is the cost of the path up to $x_i$: append $v_2(x_i)$ free
edges to that prefix. Conversely, if $v_2(x_i)\le C(k_i+1)^A$ at every
state of every path, then a free run that follows $i$ paid edges has
length at most $C(i+1)^A$, so $J\le k+C(k+1)^{A+1}$, which is
P($1/(A+1)$).

## 7. What is not proved

Neither (T) nor P($\beta$) nor S($\eta$) is proved for any exponent.
The unconditional results are Theorems 3.1, 4.1, 5.1 and 5.2 and
Corollary 6.2. Between the floor of Corollary 6.2, of the order of
$(\ln\ln m)^2$, and the ceiling $w(m)\le\tau(m)\le\log_\rho(1+m)+4$
nothing here decides the least weight at a given size.

The constant 5 of Theorem 3.1 is what the carries allow; the largest
ratio $w(m)/(d(m)+1)$ over $m\le2\cdot10^5$ is 2, at $m=3$
([[theory/g2_divergence/L13545_path_cost_negative_base_weight/evidence/_index|evidence]]).

Lemma 2.3 has no analogue for the division that takes the nearest
integer to $2x/3$, with digits $-1,0,1$ in base $3/2$. There a carry
of 1 reproduces itself, since $2\cdot1=3\cdot1+(-1)$: the carries of
the two-term polynomial $-1+2Z$ are $0,0,1,1,1,\dots$ and its digits
are $-1,-1,-1,\dots$ without end. The integers $3^L+1$ show the
effect on $L$ places: their first $L$ digits in that division are all
$-1$, while the path through the nearest integers to $(3^L+1)q^j$ has
the digits $-1,2,0,\dots,0$ there, as
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_proof|Remark 4.2 on the proof page of L13516 records]].
In base $-3/2$ the only fixed point of $G$ is 0, and that is what
Lemmas 2.2 and 2.3 use.
