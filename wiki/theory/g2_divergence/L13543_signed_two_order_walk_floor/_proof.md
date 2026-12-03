---
name: theory/g2_divergence/L13543_signed_two_order_walk_floor/_proof
desc: |
  The proof of L13543. The two-order argument of L13534 with signed
  coefficients, where one real inequality replaces positivity; a walk
  window with few paid edges as a signed polynomial at a power of 2/3,
  by a pigeonhole on the paid times; the sum over windows that
  quadruple; and the rounded path that turns the cost of a walk into a
  count of phases far from the integers. Complete on the page.
tags: []
sources: []
created: 2026-12-02T22:10:00Z
updated: 2026-12-03T06:08:14Z
---

# theory/g2_divergence/L13543_signed_two_order_walk_floor/_proof

[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|..]]

This page proves
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543]].
It is author-recorded and complete on the page: it uses no other
claim and no printed theorem. Section 1 follows
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_proof|section 2 of the proof of L13534, which treats nonnegative coefficients]],
with one changed line, marked there; it is written out in full so
that the signs can be followed.

Throughout $q=2/3$, $\alpha=\log_23$, $p=1-1/\alpha$ and $w=10^{-4}$.
$\mathbb Z_{(2)}$ is the ring of rationals with odd denominator. The
bounds $3/2<\alpha<317/200$ hold because $2^3<3^2$ and
$3^{200}<2^{317}$.

## 1. The signed clause

Let $m,d,Z,\beta$ be integers with $100\mid m$, $m\ge100$, $d\ge8$,
$Z\ge1$, $\beta\ge0$, and let $S\in\mathbb Z[X]$ have degree at most
$m$ and coefficients of absolute value at most $2^\beta$. Put
$x=q^d$, $H=(\log_2Z)/d$ and
$K=\lceil m(\beta+\log_2(2m+2))+1\rceil$. Suppose

- **(i)** $Z+S(x)\in2^{dm}\mathbb Z_{(2)}$;
- **(ii)** $Z+S(x)\ge Z/3$;
- **(iii)** $H\le0.2001\,m$;
- **(iv)** $K+\beta+\log_2(4(m+1))+2\le wmd$.

We derive a contradiction. Fix an order $M\in\{M_1,M_2\}$ with
$M_1=0.99m$ and $M_2=m$. A pair $(P,A)$ of rational polynomials has
**order $M$** when $X^M$ divides $P-SA$; its degree is the larger of
the two degrees.

**1.1 Bounded pairs.** For $j\le M$, the pairs of degree at most $j$
and order $M$ are the solutions of $M$ linear equations in $2(j+1)$
unknowns, with integer coefficients of absolute value at most
$2^\beta$. If the rank is $r$, Cramer's rule on a nonzero minor of
size $r$ gives a basis of integer solutions with entries at most
$r!\,2^{r\beta}\le2^{M(\beta+\log_2M)}\le2^K$ in absolute value. Call
these the bounded pairs.

**1.2 The least pair.** Let $\kappa$ be the least degree of a nonzero
pair of order $M$. At $j=\lfloor M/2\rfloor$ there are more unknowns
than equations, so $\kappa\le M/2$. Take a bounded pair $(P,A)$ of
degree $\kappa$. Then $A\ne0$, since $X^M$ does not divide a nonzero
$P$ of degree below $M$. Write the greatest common divisor of $P$ and
$A$ as $X^uG$ with $G(0)\ne0$. Dividing the pair by $G$ keeps the
order, because $G$ is prime to $X$; so $G=1$ by the choice of
$\kappa$. The reduced pair $(P_0,A_0)=X^{-u}(P,A)$ is integral and
coprime, has degree $D=\kappa-u$, and $X^{M-u}$ divides $P_0-SA_0$. If
$u>0$, no higher power does, or $(P,A)/X$ would have order $M$.

**1.3 A second pair.** A pair of polynomials proportional to
$(P_0,A_0)$ over $\mathbb Q(X)$ is a polynomial multiple of it, and
it has order $M$ exactly when the multiplier is divisible by $X^u$.
So the pairs of order $M$ and degree at most $M-\kappa$ that are
proportional to it form a space of dimension $M-2\kappa+1$, while all
pairs of that order and degree form a space of dimension at least
$2(M-\kappa+1)-M=M-2\kappa+2$. Hence some bounded pair $(P',A')$ of
degree at most $M-\kappa$ is not proportional to $(P,A)$. Then

$$
PA'-P'A=(P-SA)A'-(P'-SA')A=cX^M,\qquad c\ne0,                       \tag{1.1}
$$

since the left side is divisible by $X^M$, has degree at most $M$ and
is not zero.

**1.4 Values at $x$.** Let $(V_1,V_2)$ be a bounded pair of order $M$
and degree at most $j$, and $v=(V_1+ZV_2)(x)$. Write

$$
v=(V_1-SV_2)(x)+\bigl(S(x)+Z\bigr)V_2(x).
$$

The first term lies in $2^{dM}\mathbb Z_{(2)}$ because $X^M$ divides
$V_1-SV_2$ and $x=2^d/3^d$; the second by (i). And $3^{dj}v$ is an
integer. So if $v\ne0$,

$$
2^{dM}3^{-dj}\le|v|\le\frac{2^K(1+Z)}{1-x}\le2^{K+2}Z ,
$$

and by (iv)

$$
v\ne0\ \Longrightarrow\ M\le\alpha j+H+wm.                          \tag{1.2}
$$

For the least pair, $j=\kappa\le M/2$, and $v\ne0$ would give
$(1-\alpha/2)M\le H+wm\le0.2002\,m$, which is false because
$0.99(1-\alpha/2)>0.2002$. So

$$
(P+ZA)(x)=0 .
$$

The second pair cannot satisfy $(P'+ZA')(x)=0$ as well, or the left
side of (1.1) would vanish at $x$. So (1.2) holds with $j=M-\kappa$:

$$
\kappa\le pM+(H+wm)/\alpha .                                        \tag{1.3}
$$

**1.5 The real lower bound.** From $(P+ZA)(x)=0$,
$P_0(x)=-ZA_0(x)$, and $A_0(x)\ne0$, since coprime polynomials have
no common root. As $3^{dD}A_0(x)$ is a nonzero integer,
$|A_0(x)|\ge3^{-dD}$. The polynomial $SA_0-P_0$ is divisible by
$X^{M-u}$ and its coefficients are at most $2(m+1)2^{\beta+K}$ in
absolute value. So, with $1/(1-x)<2$ and (iv),

$$
\frac Z3\,3^{-d(\kappa-u)}\le\bigl|(Z+S(x))A_0(x)\bigr|
=\bigl|(SA_0-P_0)(x)\bigr|\le4(m+1)2^{\beta+K}x^{M-u}\le2^{wmd}x^{M-u}.   \tag{1.4}
$$

**The first inequality is where (ii) is used.** With nonnegative
coefficients one has $Z+S(x)\ge Z$; here the factor $1/3$ costs
$\alpha$ in the logarithm. Taking logarithms to base 2 and dividing by
$\alpha d$,

$$
\kappa\ge pM+(1-p)u+(H-wm)/\alpha-1/d .                             \tag{1.5}
$$

**1.6 The degree of the reduced pair.** Comparing (1.3) and (1.5),
and using $1-p=1/\alpha$, gives $u\le2wm+\alpha/d$. Then, since
$2p+1/\alpha=1+p\le2$ and $p\alpha+1=\alpha$,

$$
pM+H/\alpha-2wm-\alpha/d\ \le\ D\ \le\ pM+H/\alpha+wm .             \tag{1.6}
$$

**1.7 The two orders.** Let $(P_i,A_i)$ be the reduced pair at $M_i$,
with $u_i$ and $D_i$, and $\mu=\min_i(M_i-u_i)$. Then $X^\mu$ divides

$$
P_1A_2-P_2A_1=(P_1-SA_1)A_2-(P_2-SA_2)A_1 .
$$

By 1.6 and (iii), with $md\ge800$:

$$
\frac\mu m\ge0.99-2w-\frac\alpha{md}>0.9872,\qquad
\frac{D_1+D_2}m\le1.99p+\frac{0.4002}\alpha+2w<0.9872,\qquad
\frac{D_2-D_1}m\ge\frac p{100}-3w-\frac\alpha{md}>0 .
$$

The three numerical inequalities follow from
$3/2<\alpha<317/200$: the first is above
$0.9898-317/160000$, the second is
$1.9902-1.5898/\alpha<1.9902-1.5898\cdot200/317$, and the third is
above $1/300-3/10000-317/160000$. So the cross product has degree
below $\mu$ and is divisible by $X^\mu$: it is zero. The two reduced
pairs are proportional, both are coprime with nonzero second entry,
so they differ by a constant factor and $D_1=D_2$. This contradicts
$D_2-D_1>0$ and proves clause (a).

## 2. Walks

A **walk** is a sequence of positive integers with
$2x_{i+1}=3x_i+a_{i+1}$ and $|a_{i+1}|\le2$; the edge is **paid** when
$a_{i+1}\ne0$. For every edge

$$
x_{i+1}+2\le\tfrac32(x_i+2),\qquad x_{i+1}-2\ge\tfrac32(x_i-2).     \tag{2.1}
$$

From 1 the next state is 1 or 2, and both edges are paid. From 2 it
is 2, 3 or 4, and only the edge to 3 is free. From a state at least 3
the next is at least 4, by (2.1). So every edge inside $\{1,2\}$ is
paid, and a walk that reaches 3 stays above it.

Multiplying $2y_i=3y_{i-1}+a_i$ by $q^i$ and using $3q=2$, the terms
telescope: for a walk $y_0,\dots,y_T$,

$$
2q^Ty_T=2y_0+\sum_{i=1}^Ta_iq^i .                                    \tag{2.2}
$$

## 3. The local count

**Clause (b).** Let $x_s,\dots,x_{s+N}$ be a walk with
$N\ge2^{1000}$ and $N\ge5(1+b(x_s))$, where $b$ is the bit length.
Then more than $(\log_2N)/100$ of its $N$ edges are paid.

*Proof.* Put $L=\log_2N$ and suppose at most $L/100$ edges are paid.

**3.1 A start at 3 or above.** If $x_s\ge3$ keep the whole walk. If
not, the walk leaves $\{1,2\}$ after at most $L/100+1$ edges, at 3 or
4; keep the walk from there. In both cases we have a walk
$y=y_0,\dots,y_T$ with

$$
y\ge3,\qquad N/2\le T\le N,\qquad5(1+b(y))\le T,
$$

and at most $L/100$ paid edges, at the times $t_1<\dots<t_f$ in
$\{1,\dots,T\}$.

**3.2 A stride.** Put $Q=2^{20}$. Among the $Q^f+1$ vectors
$(100\,i\,t_j/T)_j$, $0\le i\le Q^f$, taken modulo 1, two lie in one
cube of side $1/Q$. Their difference gives $1\le g\le Q^f$ and
integers $\ell_j$ with $|100g\,t_j/T-\ell_j|\le1/Q$. Put

$$
m=100g\le100\cdot2^{L/5},\qquad d=\lfloor T/m\rfloor,\qquad r_j=t_j-d\ell_j .
$$

Then $0\le\ell_j\le m$. Since $T/m\ge2^{4L/5}/200$, we have
$d\ge2^{4L/5}/400\ge8$, and for $L\ge1000$

$$
\frac md\le40000\cdot2^{-3L/5}<2^{-40},\qquad\frac{L+10}d<2^{-40}.   \tag{3.1}
$$

Also $|r_j|\le(T/m)/Q+\ell_j(T/m-d)\le(d+1)/Q+m\le2d/Q$. Let $R$ be
the largest $|r_j|$, or 0 if $f=0$.

**3.3 The polynomial.** Put

$$
B=6^R,\qquad Z=2By,\qquad S(X)=\sum_{j=1}^fB\,a_{t_j}q^{r_j}X^{\ell_j},
\qquad\beta=\lceil4R+1+\log_2(f+1)\rceil .
$$

Each $Bq^{r_j}=2^{R+r_j}3^{R-r_j}$ is an integer at most $9^R$, so $S$
has integer coefficients of absolute value at most
$2f\,9^R\le2^\beta$, of either sign, and degree at most $m$. At
$x=q^d$, $q^{r_j}x^{\ell_j}=q^{t_j}$, and (2.2) gives

$$
Z+S(x)=2B\,q^Ty_T .
$$

This has valuation at least $T+1\ge dm$ at 2, which is (i). By (2.1),
$q^Ty_T\ge y-2\ge y/3$ because $y\ge3$, which is (ii).

**3.4 The sizes.** By (3.1) and $|r_j|\le2d/Q$,
$\beta/d\le8/Q+2^{-40}$, and the left side of (iv) divided by $md$ is
at most $8.08/Q+4\cdot2^{-40}<10^{-4}$: this is (iv). And
$\log_2(2y)<1+b(y)\le T/5<m(d+1)/5$ with $\log_2B=(1+\alpha)R$ give

$$
\frac Hm<\frac15+\frac1{5d}+\frac{2(1+\alpha)}{mQ}<0.2001 ,
$$

which is (iii). The four hypotheses of clause (a) hold, a
contradiction. $\square$

## 4. The count along a walk from 1

**Clause (c).** Let $x_0=1,\dots,x_J$ be a walk with $k$ paid edges
and $L_J=\log_2\max(1,J)$. Then
$k\ge([L_J-2]_+^2-10^6)/400$.

*Proof.* If $J<2^{1000}$ the right side is not positive. Otherwise let
$n=\lfloor(L_J-1000)/2\rfloor$ and take the edges with starting times
in $[4^j2^{1000},4^{j+1}2^{1000})$ for $0\le j<n$. These windows are
disjoint and lie inside the walk. A window starts at
$s=4^j2^{1000}$ and has $N=3s$ edges. By (2.1),
$x_s+2\le3(3/2)^s$, so

$$
5(1+b(x_s))\le5(2+\log_2x_s)<5(2+\alpha)+5(\alpha-1)s<3s
$$

for $s\ge240$. So clause (b) applies to each window, which has more
than $(1000+2j+\alpha)/100$ paid edges. Summing,

$$
k\ge\frac{(1000+2n)^2-1000^2}{400}+\frac{(\alpha-1)n}{100}
\ge\frac{(L_J-2)^2-10^6}{400},
$$

because $1000+2n>L_J-2\ge0$. $\square$

## 5. Least costs and phases

Let $d(m)$ be the least number of paid edges of a walk from 1 to $m$,
and for $0<\varepsilon\le1/10$ let $D_\varepsilon(m)$ be the number of
integers $j\ge0$ with $mq^j\ge1$ and $\|mq^j\|\ge\varepsilon$.

**Clause (d).** By (2.1) a walk from 1 to $m$ with $J$ edges has
$m+2\le3(3/2)^J$, that is $J\ge t_m=\log_{3/2}((m+2)/3)$. If
$t_m\ge4$, clause (c) gives
$d(m)\ge((\log_2t_m-2)^2-10^6)/400$. If $t_m<4$ and $m\ge2$, then
$t_m>1/2$, the square is below 9 and the bound is negative.

*The rounded path.* For $m\ge2$ let $n_j$ be the nearest integer to
$mq^j$; no $mq^j$ is half an odd integer, since its denominator is a
power of 3. If $n_j\ge2$ then $mq^j\ge3/2$ and $mq^{j+1}\ge1$, so the
$n_j$ reach 1; stop at the first $n_j=1$. Since
$2mq^j=3mq^{j+1}$,

$$
|2n_j-3n_{j+1}|\le2\cdot\tfrac12+3\cdot\tfrac12=\tfrac52,
$$

so read from the end the $n_j$ are a walk from 1 to $m$. If the
distances of $mq^j$ and $mq^{j+1}$ from the integers are both below
$\varepsilon$, the correction is below $5\varepsilon<1$ in absolute
value, so it is 0. Hence every paid edge touches a phase at distance
at least $\varepsilon$. Every phase before the last is at least
$3/2$, so it is counted by $D_\varepsilon(m)$; the last may be below
1. Each phase touches at most two edges. So

$$
d(m)\le2D_\varepsilon(m)+1 .
$$

For $m=1$ both sides of the claim are 0.

*The explicit form.* Let $m\ge4$. Then $(m+2)/3\ge\sqrt m$ and
$2\ln(3/2)<1$, so $t_m\ge\ln m\ge1$. With $v=\log_2t_m\ge0$ and
$[v-2]_+^2\ge v^2/2-4$, which holds for $v\ge2$ because
$(v-2)^2-v^2/2+4=(v-4)^2/2$ and for $v<2$ because the right side is
negative,

$$
d(m)\ge\frac{(\ln\ln m)^2}{800(\ln2)^2}-\frac{10^6+4}{400},\qquad
D_\varepsilon(m)\ge\frac{d(m)-1}2\ge\frac{(\ln\ln m)^2}{1600(\ln2)^2}-\frac{1000404}{800}.
$$

$\square$

**Remark 5.1 (real $x$).** This is not part of the claim. For a real
$x\ge1$ let $D_\varepsilon(x)$ be the number of integers $j\ge0$ with
$xq^j\ge1$ and $\|xq^j\|\ge\varepsilon$, and put
$S(x)=\sum_{j\ge0}\|xq^j\|^2$. Then for every real $x\ge4$ and
$0<\varepsilon\le1/10$,

$$
D_\varepsilon(x)\ge\frac{\bigl(\ln\ln(x-\tfrac12)\bigr)^2}{20602}-60 .
$$

The proof uses two inequalities of
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_proof|section 5 of the proof of L13516]],
which are proved there for real $x\ge1$: display (5.2),

$$
\varepsilon^2D_\varepsilon(x)\le S(x)\le
\frac{D_\varepsilon(x)}4+\frac{\varepsilon^2(D_\varepsilon(x)+1)+1}{1-q^2},
$$

and $|S(x)-S(m)|\le\tfrac32$ for the integer $m$ nearest to $x$. Let
$m$ be that integer, so $m\ge4$ and $m\ge x-\tfrac12$. By clause (d)
at $\varepsilon=\tfrac1{10}$ and the lower side of (5.2),

$$
S(m)\ge\frac{D_{1/10}(m)}{100}\ge
\frac{(\ln\ln m)^2}{160000(\ln2)^2}-\frac{1000404}{80000},
\qquad
S(x)\ge\frac{(\ln\ln m)^2}{76873}-14.006,
$$

because $160000(\ln2)^2<76873$. For every $\varepsilon\le\tfrac1{10}$
the upper side of (5.2), with $1-q^2=\tfrac59$, gives
$S(x)\le\bigl(\tfrac14+\tfrac9{500}\bigr)D_\varepsilon(x)
+\tfrac95\cdot\tfrac{101}{100}=0.268\,D_\varepsilon(x)+1.818$. So
$0.268\,D_\varepsilon(x)\ge(\ln\ln m)^2/76873-15.824$, and the bound
follows from $76873\cdot0.268<20602$, $15.824<60\cdot0.268$ and
$\ln\ln m\ge\ln\ln(x-\tfrac12)>0$.

By display (5.1) of the same section,
$-\ln|\widehat\nu_p(x)|\ge2hS(x)$ with $h=4p(1-p)$, for every
$0<p<1$. So for every real $|\xi|\ge4$,

$$
|\widehat\nu_p(\xi)|\le e^{28.02\,h}
\exp\Bigl(-\frac{h\,\bigl(\ln\ln(|\xi|-\tfrac12)\bigr)^2}{38437}\Bigr).
$$

## 6. Where the hypotheses enter, and three controls

- **Positivity of the walk** gives $y\ge3$ after a bounded number of
  paid edges, and with it hypothesis (ii). The walk $0,0,0,\dots$ is
  free for ever.
- **Hypothesis (ii)** is needed in clause (a): $m=100$, $Z=1$,
  $\beta=0$, $S=X^{100}-1$ and $d=100000$ satisfy (i), (iii) and
  (iv), with $Z+S(x)=x^{100}$ below $Z/3$.
- **The ratio $3/2$.** For $x_{i+1}=3x_i+a_{i+1}$ the walk from 1
  with no correction is free and its normalized end $3^{-T}x_T=1$ has
  valuation 0 at 2. The factor $q^T$ in (2.2) is what supplies the
  $T$ factors of 2.
