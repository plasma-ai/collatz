---
name: theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_proof
desc: |
  The proof of L13555. The two-order argument of L13534 with signed
  coefficients, a real loss of kappa bits and an odd denominator, with
  both heights kept; the grid of L13534 with its endpoints; the
  identity of a two-sided walk as a sum and as a product; the identity
  of a word that is a product of powers of blocks; and the restart of
  a rational orbit at its own numerator. Complete on the page.
tags: []
sources: []
created: 2026-12-03T07:32:31Z
updated: 2026-12-03T07:32:31Z
---

# theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_proof

[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|..]]

This page proves
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]].
It is author-recorded and complete on the page: it uses no other
claim and no printed theorem. Section 1 follows
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_proof|section 1 of the proof of L13543, the signed form of the argument of L13534]],
with two changed lines, marked there, and is written out in full so
that the loss and the denominator can be followed. Section 2 is the
grid of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_proof|section 3 of the proof of L13534]]
with its two endpoints added.

Throughout $q=2/3$, $\alpha=\log_23$, $c_0=1-1/\alpha$, $w=10^{-4}$,
$Q=2^{20}$ and $\eta=2^{-32}$. $\mathbb Z_{(2)}$ is the ring of
rationals with odd denominator, and $b(n)$ is the bit length of an
integer $n\ge1$, with $b(0)=0$; so $n+1\le2^{b(n)}$. Since
$2^{19}<3^{12}$ and $3^{200}<2^{317}$,

$$
\frac{19}{12}<\alpha<\frac{317}{200},\qquad
\frac7{19}<c_0<\frac{117}{317},\qquad\frac1\alpha<\frac{12}{19}.     \tag{0.1}
$$

Every terminating decimal on this page is an exact rational.

## 1. The clause with a loss and a denominator

Let $m,d,\beta,s$ be integers with $100\mid m$, $m\ge100$, $d\ge2$,
$\beta\ge0$, $s\ge1$ odd; let $Z\ge1$ be a rational with $sZ$ an
integer, $\kappa\ge0$ a real, and $S\in\mathbb Z[X]$ of degree at
most $m$ with coefficients of absolute value at most $2^\beta$. Put
$x=q^d$, $K=\lceil m(\beta+\log_2(2m+2))+1\rceil$ and

$$
H=\frac{\log_2(sZ)}d,\qquad\ell=\frac{\log_2s+\kappa}d .
$$

Suppose

- **(i)** $Z+S(x)\in2^{dm}\mathbb Z_{(2)}$;
- **(ii)** $Z+S(x)\ge2^{-\kappa}Z$;
- **(iii)** $K+\beta+\log_2(4(m+1))+2\le wmd$;
- **(iv)** either $H\le0.2001\,m$ and $\ell\le0.001\,m$, or
  $H\le0.1984\,m$ and $\ell\le0.00334\,m$.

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

**1.2 The least pair.** Let $k$ be the least degree of a nonzero pair
of order $M$. At $j=\lfloor M/2\rfloor$ there are more unknowns than
equations, so $k\le M/2$. Take a bounded pair $(P,A)$ of degree $k$.
Then $A\ne0$, since $X^M$ does not divide a nonzero $P$ of degree
below $M$. Write the greatest common divisor of $P$ and $A$ as $X^uG$
with $G(0)\ne0$. Dividing the pair by $G$ keeps the order, because
$G$ is prime to $X$; so $G$ is constant by the choice of $k$. The
reduced pair $(P_0,A_0)=X^{-u}(P,A)$ is integral and coprime, has
degree $D=k-u$, and $X^{M-u}$ divides $P_0-SA_0$. If $u>0$, no higher
power does, or $(P,A)/X$ would have order $M$.

**1.3 A second pair.** A pair of polynomials proportional to
$(P_0,A_0)$ over $\mathbb Q(X)$ is a polynomial multiple of it, and
it has order $M$ exactly when the multiplier is divisible by $X^u$.
So the pairs of order $M$ and degree at most $M-k$ that are
proportional to it form a space of dimension $M-2k+1$, while all
pairs of that order and degree form a space of dimension at least
$2(M-k+1)-M=M-2k+2$. Hence some bounded pair $(P',A')$ of degree at
most $M-k$ is not proportional to $(P,A)$. Then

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
$V_1-SV_2$ and $x=2^d/3^d$; the second by (i). **Here the denominator
is charged:** $s\,3^{dj}v=3^{dj}\bigl(sV_1(x)+(sZ)V_2(x)\bigr)$ is an
integer, and $s\,3^{dj}$ is odd. So if $v\ne0$, that integer is a
nonzero multiple of $2^{dM}$ and

$$
2^{dM}\le s\,3^{dj}|v|\le s\,3^{dj}\,\frac{2^K(1+Z)}{1-x}
\le3^{dj}\,2^{K+2}\,sZ ,
$$

because $x\le4/9$ and $Z\ge1$. With (iii), which gives $K+2\le wmd$,

$$
v\ne0\ \Longrightarrow\ M\le\alpha j+H+wm.                          \tag{1.2}
$$

For the least pair, $j=k\le M/2$, and $v\ne0$ would give
$(1-\alpha/2)M\le H+wm\le0.2002\,m$, which is false because
$0.99(1-\alpha/2)>0.99\cdot83/400>0.2002$. So

$$
(P+ZA)(x)=0 .
$$

The second pair cannot satisfy $(P'+ZA')(x)=0$ as well, or the left
side of (1.1) would vanish at $x$. So (1.2) holds with $j=M-k$:

$$
k\le c_0M+\frac{H+wm}\alpha .                                       \tag{1.3}
$$

**1.5 The real lower bound.** From $(P+ZA)(x)=0$,
$P_0(x)=-ZA_0(x)$, and $A_0(x)\ne0$, since coprime polynomials have
no common root. As $3^{dD}A_0(x)$ is a nonzero integer,
$|A_0(x)|\ge3^{-dD}$; the polynomial $A_0$ does not involve $Z$, so
no denominator enters here. The polynomial $SA_0-P_0$ is divisible by
$X^{M-u}$ and its coefficients are at most $2(m+1)2^{\beta+K}$ in
absolute value. So, with $1/(1-x)<2$ and (iii),

$$
2^{d(H-\ell)}\,3^{-dD}\le2^{-\kappa}Z\,|A_0(x)|
\le\bigl|(Z+S(x))A_0(x)\bigr|
=\bigl|(SA_0-P_0)(x)\bigr|\le4(m+1)2^{\beta+K}x^{M-u}\le2^{wmd}x^{M-u}.   \tag{1.4}
$$

**The second inequality is where (ii) is used**, and
$2^{-\kappa}Z=2^{d(H-\ell)}$ because $Z=(sZ)/s$: the loss and the
denominator enter together, as $\ell$. Taking logarithms to base 2,
dividing by $\alpha d$ and adding $u$,

$$
k\ge c_0M+\frac{u+H-wm-\ell}\alpha .                                \tag{1.5}
$$

**1.6 The degree of the reduced pair.** Comparing (1.3) and (1.5)
gives $u\le2wm+\ell$. Then, since $D=k-u$ and $c_0+1/\alpha=1$,

$$
c_0M+\frac H\alpha-\ell-(1+c_0)wm\ \le\ D\ \le\ c_0M+\frac{H+wm}\alpha .   \tag{1.6}
$$

**1.7 The two orders.** Let $(P_i,A_i)$ be the reduced pair at $M_i$,
with $u_i$ and $D_i$, and $\mu=\min_i(M_i-u_i)$. Then $X^\mu$ divides

$$
P_1A_2-P_2A_1=(P_1-SA_1)A_2-(P_2-SA_2)A_1 .
$$

By 1.6,

$$
\frac\mu m\ge0.99-2w-\frac\ell m,\qquad
\frac{D_1+D_2}m\le1.99\,c_0+\frac{2(H/m+w)}\alpha,\qquad
\frac{D_2-D_1}m\ge\frac{c_0}{100}-\frac\ell m-2w .
$$

With (0.1), in the two cases of (iv):

| Case of (iv) | $(\mu-D_1-D_2)/m$ is at least | $(D_2-D_1)/m$ is at least |
|---|---:|---:|
| $H\le0.2001\,m$, $\ell\le0.001\,m$ | $21627/15057500$ | $59/23750$ |
| $H\le0.1984\,m$, $\ell\le0.00334\,m$ | $374529/301150000$ | $137/950000$ |

Each entry is the rational number
$0.99-2w-\ell'-1.99\cdot\tfrac{117}{317}-2(H'+w)\cdot\tfrac{12}{19}$
or $\tfrac7{1900}-\ell'-2w$, where $H'$ and $\ell'$ are the bounds of
its row for $H/m$ and $\ell/m$, and all four are positive. So the
cross product has degree below $\mu$ and is divisible by $X^\mu$: it
is zero. The two reduced pairs are proportional, both are coprime
with nonzero second entry, so they differ by a constant factor and
$D_1=D_2$. This contradicts $D_2-D_1>0$ and proves clause (a).

## 2. The grid

**Lemma 2.1 (a stride).** Let $N\ge2^{1000}$ be an integer,
$L=\log_2N$, $h$ an integer with $0\le h\le L/100$, and
$\sigma_1,\dots,\sigma_h$ integers in $[0,N]$. There are integers
$g$, $m=100g$, $d=\lfloor N/m\rfloor$ and $l_1,\dots,l_h$ with
$1\le g\le Q^h$, $0\le l_i\le m$ and, for $u_i=\sigma_i-dl_i$,

$$
|u_i|\le\frac{2d}Q,\qquad m\le\frac{2d}Q,\qquad\frac md<\eta,\qquad
\frac{L+10}d<\eta,\qquad dm\le N<m(d+1),\qquad d\ge\frac N{2m}.      \tag{2.1}
$$

*Proof.* Among the $Q^h+1$ vectors $(100\,i\,\sigma_j/N)_j$,
$0\le i\le Q^h$, taken modulo 1, two lie in one cube of side $1/Q$.
Their difference gives $1\le g\le Q^h$ and integers $l_j$ with
$|m\sigma_j/N-l_j|\le1/Q$; as $0\le m\sigma_j/N\le m$, $0\le l_j\le m$.
For $h=0$ take $g=1$. Now $m\le100\,Q^h\le100\,N^{1/5}$, so
$N/m\ge2$, $d\ge N/(2m)\ge N^{4/5}/200$ and

$$
\frac md\le20000\cdot2^{-3L/5}<\eta,\qquad
\frac{L+10}d\le200\,(L+10)\,2^{-4L/5}\le200\cdot2^{-7L/10}<\eta ,
$$

because $L+10\le2^{L/10}$ for $L\ge1000$. Finally
$u_j=(\sigma_j-l_jN/m)+l_j(N/m-d)$, where the first term is at most
$N/(mQ)<(d+1)/Q$ in absolute value and the second lies in $[0,m)$;
and $(d+1)/Q+m\le2d/Q$ because $Qm+1\le d$. $\square$

The two ends of the window need no coordinate of the grid: the
position 0 has $l=0$ and $u=0$, and the position $N$ has $l=m$ and
$u=N-dm\in[0,m)$, at most $2d/Q$.

**Lemma 2.2 (weights).** For integers $R\ge0$, $j\ge0$ and $u$ with
$|u|\le R$,

$$
6^R\,3^j\,q^u=2^{R+u}\,3^{R+j-u}
$$

is a positive integer, at most $9^R3^j$. The positions and the
remainders $u$ have to be integers for this.

**Lemma 2.3 (the budget).** Let $m$ and $d$ be as in Lemma 2.1 and
$\beta\ge0$ an integer with $\beta/d\le8/Q+0.000066+\eta$. Then (iii)
holds.

*Proof.* $K\le m(\beta+\log_2(2m+2))+2$, and $\log_2(2m+2)$ and
$\log_2(4(m+1))+4$ are at most $L+10$ because $m\le N$. So the left
side of (iii) divided by $md$ is at most

$$
\Bigl(1+\frac1m\Bigr)\frac\beta d+\frac{L+10}d+\frac{L+10}{md}
\le1.01\Bigl(\frac8Q+0.000066+\eta\Bigr)+2\eta<0.000075<w. \qquad\square
$$

**Lemma 2.4 (windows that quadruple).** Let $V\ge2^{1000}$ and
$t\ge V$ be integers and let some of the integers in $[0,t)$ be
marked. Suppose that for every integer $v\ge V$ with $4v\le t$ more
than $(\log_2(3v))/100$ of the integers in $[v,4v)$ are marked. Then
at least

$$
\frac{(\log_2t-2)^2-(\log_2V)^2}{400}
$$

of the integers in $[0,t)$ are marked.

*Proof.* Put $a_0=\log_2V$ and $J=\lfloor(\log_2t-a_0)/2\rfloor$. The
intervals $[4^jV,4^{j+1}V)$, $0\le j<J$, are disjoint and end by $t$.
The number of marked integers below $t$ is therefore at least

$$
\frac1{100}\sum_{j=0}^{J-1}(a_0+2j+\alpha)
=\frac{(a_0+2J)^2-a_0^2}{400}+\frac{(\alpha-1)J}{100}
\ge\frac{(\log_2t-2)^2-a_0^2}{400},
$$

because $a_0+2J>\log_2t-2>0$. $\square$

## 3. Two-sided walks

A **two-sided walk** is a sequence of positive integers
$y_0,y_1,\dots$ with $y_{i+1}=3y_i/2$ at an even $y_i$ and
$y_{i+1}=(y_i+\epsilon_i)/2$, $\epsilon_i\in\{-1,1\}$, at an odd
$y_i$. A step from an odd state is **paid**; the others are free.
The sign $-1$ is not possible at $y_i=1$, since 0 is not positive.
For $n\ge1$ the sequence $y_i=T^i(n)+1$ is the two-sided walk from
$n+1$ with every sign $+1$, and its paid steps are the even steps of
$n$.

**3.1 The identity.** Let $y_0,\dots,y_N$ be $N$ steps of a walk,
with paid steps at the positions $p_0<\dots<p_{e-1}$ and signs
$\epsilon_0,\dots,\epsilon_{e-1}$. Then

$$
2^N3^{-(N-e)}\,y_N=y_0+\sum_{j=0}^{e-1}\epsilon_j\,3^jq^{p_j}
=y_0\prod_{j=0}^{e-1}\Bigl(1+\frac{\epsilon_j}{y_{p_j}}\Bigr).       \tag{3.1}
$$

*Proof.* Let $f_i$ be the number of free steps before the position
$i$ and $\Phi_i=2^i3^{-f_i}y_i$. A free step keeps $\Phi$. The paid
step at $p_j$ has $f_{p_j}=p_j-j$ and gives
$\Phi_{p_j+1}=\Phi_{p_j}+\epsilon_j2^{p_j}3^{-(p_j-j)}
=\Phi_{p_j}+\epsilon_j3^jq^{p_j}$. This is the sum. For the product,
a free step multiplies $y$ by $3/2$ and the paid step at $p_j$
multiplies it by $(1+\epsilon_j/y_{p_j})/2$. $\square$

The same proof gives (3.1) for $y_i=T^i(\xi)+1$ at a rational $\xi$
with odd denominator, with every $\epsilon_j=1$.

**3.2 Positivity.** In a walk of positive integers the sign $-1$
occurs only at an odd state at least 3, so each factor of the
product is at least $2/3$:

$$
2^N3^{-(N-e)}\,y_N\ge q^e\,y_0 .                                    \tag{3.2}
$$

**This is the one place where the walk has to consist of positive
integers.** With every sign $+1$ the sum gives the bound $y_0$.

**3.3 Clause (b), in a window.** Let $y_0,\dots,y_N$ be $N$ steps of
a two-sided walk with $N\ge2^{1000}$ and $N\ge5(1+b_0)$,
$b_0=b(y_0-1)$. Then more than $(\log_2N)/100$ of the steps are paid.

*Proof.* Put $L=\log_2N$ and suppose $e\le L/100$. Apply Lemma 2.1
to the positions $p_0,\dots,p_{e-1}$; write $p_j=dl_j+u_j$, let $R$
be the largest $|u_j|$, or 0 if $e=0$, and put

$$
B=6^R,\qquad Z=By_0,\qquad
S(X)=\sum_{j<e}\epsilon_j\,B\,3^jq^{u_j}X^{l_j},\qquad
\beta=\lceil4R+2e+\log_2(e+1)\rceil,\qquad s=1,\qquad\kappa=(\alpha-1)e .
$$

By Lemma 2.2 the coefficients of $S$ are integers, and those at one
exponent add to at most $e\,9^R3^e\le2^\beta$ in absolute value; the
degree is at most $m$. At $x=q^d$, by (3.1),

$$
Z+S(x)=B\,2^N3^{-(N-e)}\,y_N ,
$$

which lies in $2^N\mathbb Z_{(2)}$, inside $2^{dm}\mathbb Z_{(2)}$:
this is (i). By (3.2) it is at least $q^eZ=2^{-\kappa}Z$: this is
(ii). Since $R\le2d/Q$ and $2e+\log_2(e+1)+1\le L+10$,
$\beta/d\le8/Q+\eta$, and Lemma 2.3 gives (iii). For (iv),
$y_0\le2^{b_0}$, $b_0<N/5<m(d+1)/5$ and $\log_2B=(1+\alpha)R$ give

$$
\frac Hm\le\frac{1+\eta}5+\frac{2(1+\alpha)}{100\,Q}<0.2001,\qquad
\frac\ell m=\frac{(\alpha-1)e}{md}\le\frac{L}{100\,md}<0.001 .
$$

The four hypotheses of clause (a) hold, a contradiction. $\square$

**3.4 Clause (b), along the walk.** Put
$U=\max(2^{1000},100(2+b_0))$. For every $t\ge0$ the first $t$ steps
of a two-sided walk from $y_0$ hold at least
$(\max(\log_2\max(1,t)-2,0)^2-(\log_2U)^2)/400$ paid steps.

*Proof.* If $t<U$ the bound is not positive. Every step has
$y_{i+1}\le\tfrac32y_i$, so $y_v-1<2^{(\alpha-1)v+b_0}$ and
$b(y_v-1)\le1+b_0+(\alpha-1)v$. For an integer $v\ge U$,
$2+b_0\le v/100$, and

$$
5(1+b(y_v-1))\le5\Bigl(\frac1{100}+\alpha-1\Bigr)v<3v .
$$

So when $4v\le t$, 3.3 applies to the $3v$ steps from $y_v$: more
than $(\log_2(3v))/100$ of the steps at the positions in $[v,4v)$ are
paid. Lemma 2.4 with $V=U$ ends the proof. $\square$

## 4. Powers of blocks

In the coordinate $z=x+1$ an odd step of $T$ is $z\mapsto3z/2$ and an
even step is $z\mapsto(z+1)/2$. A nonempty word $A$ in the letters 1
(odd) and 0 (even), of length $\lambda$ with $o$ letters 1, acts by

$$
z\longmapsto\frac{3^oz+J_A}{2^\lambda},\qquad
0\le J_A\le\sum_{i<\lambda}2^i3^{\lambda-1-i}=3^\lambda-2^\lambda ,
$$

where, reading the word from the left, $J$ starts at 0, is multiplied
by 3 at a letter 1, and increases by $2^i$ at a letter 0 in the
position $i$. Put $\Delta_A=3^o-2^\lambda$, a nonzero odd integer
with $|\Delta_A|<3^\lambda$, and $g_A=J_A/\Delta_A$. Then
$z'+g_A=(3^o/2^\lambda)(z+g_A)$: on a power $A^K$ the quantity
$z+g_A$ is multiplied by $(3^o/2^\lambda)^K$.

**4.1 The identity.** Let the first $N$ letters of $n\ge1$ be
$A_1^{K_1}\cdots A_r^{K_r}$ with $K_i\ge1$ and nonempty words $A_i$.
Let $\sigma_i$, $O_i$ and $j_i$ be the numbers of letters, of letters
1 and of letters 0 in the first $i$ powers, with
$\sigma_0=O_0=j_0=0$, and

$$
t_i=\frac{2^{\sigma_i}}{3^{O_i}}=3^{j_i}q^{\sigma_i},\qquad
z_i=T^{\sigma_i}(n)+1 .
$$

On the $i$th power, $t_i(z_i+g_{A_i})=t_{i-1}(z_{i-1}+g_{A_i})$.
Adding these for $i=1,\dots,r$, with $\gamma_0=g_{A_1}$,
$\gamma_i=g_{A_{i+1}}-g_{A_i}$ for $0<i<r$ and $\gamma_r=-g_{A_r}$,

$$
n+1+\sum_{i=0}^r\gamma_i\,t_i=t_rz_r .                              \tag{4.1}
$$

The right side is $2^N3^{-O_r}(T^N(n)+1)$, and it is at least $n+1$
by the sum in (3.1) with every sign $+1$. So the real inequality
holds with no loss, whatever the signs of the $\gamma_i$.

**4.2 Clause (c).** Let $n\ge1$, $N\ge2^{1000}$ and
$N\ge5(1+b(n))$, and let the first $N$ letters of $n$ be
$A_1^{K_1}\cdots A_r^{K_r}$ as in 4.1. Let $a$ be the largest length
of the $A_i$, $C$ the number of distinct words among them,
$\Gamma=(C+3)a$ and $e=E_N(n)$. Then at least one of

$$
r-1>\frac{\log_2N}{100},\qquad
e>1.1\cdot10^{-7}\,N\,2^{-20(r-1)},\qquad
\Gamma>6.9\cdot10^{-8}\,N\,2^{-20(r-1)}
$$

holds.

*Proof.* Suppose all three fail. Let $D_*$ be the product of
$|\Delta_A|$ over the distinct words among the $A_i$. Then
$1\le D_*\le3^{Ca}$, each $D_*g_A$ is an integer of absolute value
below $3^{Ca}$, and each $D_*\gamma_i$ is an integer of absolute
value at most $2\cdot3^{Ca}\le3^\Gamma$.

Apply Lemma 2.1 with $h=r-1$ to the inner boundaries
$\sigma_1,\dots,\sigma_{r-1}$, and give the two ends $\sigma_0=0$
and $\sigma_r=N$ the labels of section 2. Write
$\sigma_i=dl_i+u_i$ for $0\le i\le r$, let $R$ be the largest
$|u_i|$, and put

$$
B=6^R,\qquad Z=D_*B\,(n+1),\qquad
S(X)=\sum_{i=0}^r(D_*\gamma_i)\,B\,3^{j_i}q^{u_i}X^{l_i},\qquad
\beta=\lceil4R+2e+\alpha\Gamma+\log_2(r+1)\rceil ,
$$

with $s=1$ and $\kappa=0$. By Lemma 2.2 and $j_i\le j_r=e$ the
coefficients of $S$ are integers, and those at one exponent add to at
most $(r+1)\,3^\Gamma9^R3^e\le2^\beta$; the degree is at most $m$. By
(4.1), $Z+S(x)=D_*B\,2^N3^{-O_r}z_r$, which lies in
$2^{dm}\mathbb Z_{(2)}$ and is at least $Z$: (i) and (ii).

By (2.1), $d\ge N\,2^{-20(r-1)}/200$, so the two failed alternatives
give

$$
\frac ed\le200\cdot1.1\cdot10^{-7}=0.000022,\qquad
\frac{\alpha\Gamma}d\le317\cdot6.9\cdot10^{-8}<0.000022 ,
$$

and with $\log_2(r+1)+1\le L+10$,
$\beta/d\le8/Q+0.000066+\eta$: Lemma 2.3 gives (iii). Finally
$\log_2D_*\le\alpha\Gamma$, $\log_2(n+1)\le b(n)<N/5$ and $m\ge100$
give

$$
\frac Hm\le\frac{1+\eta}5+\frac{2(1+\alpha)}{100\,Q}+\frac{0.000022}{100}<0.2001 ,
$$

and $\ell=0$. This is the first case of (iv), a contradiction.
$\square$

## 5. Positive rationals with odd denominator

Let $p,s\ge1$ be integers with $s$ odd, and write $T^i(p/s)=p_i/s$
with the same denominator at every time: $p_{i+1}=p_i/2$ at an even
$p_i$ and $(3p_i+s)/2$ at an odd one. Every $p_i$ is a positive
integer, and since $s$ is odd the parity of $p_i$ is the parity of
the rational, whether or not the fraction is in lowest terms. With
$y_i=T^i(p/s)+1=(p_i+s)/s$, every step has $y_{i+1}\le\tfrac32y_i$, so

$$
p_v+s\le(3/2)^v\,(p+s).                                             \tag{5.1}
$$

**Clause (d).** Put $U=\max(2^{1000},100(2+\log_2(p+s)))$. For every
integer $t\ge1$,
$E_t(p/s)\ge((\log_2t-2)^2-(\log_2U)^2)/400$.

*Proof.* Let $V=\lfloor U\rfloor$; then $V\ge2^{1000}$ and
$\log_2(p+s)<V/100$. Fix an integer $v\ge V$, put $N=3v$ and
$L=\log_2N$, and suppose that at most $L/100$ of the terms at the
positions in $[v,4v)$ are even. Apply Lemma 2.1 to their positions
counted from $v$, and define $B$, $S$ and $\beta$ as in 3.3 with
every sign $+1$, and

$$
Z=B\,\frac{p_v+s}s,\qquad\kappa=0 .
$$

Then $Z\ge1$, $sZ$ is an integer, and by (3.1) at the rational start
$p_v/s$,

$$
Z+S(x)=B\,2^N3^{-(N-e)}\,\frac{p_{v+N}+s}s ,
$$

which lies in $2^{dm}\mathbb Z_{(2)}$ because $s$ is odd, and is at
least $Z$: (i) and (ii). (iii) is as in 3.3. For (iv), by (5.1) and
$\log_2(p+s)<v/100=N/300$,

$$
\frac Hm=\frac{\log_2B+\log_2(p_v+s)}{md}
\le\frac{2(1+\alpha)}{100\,Q}+\frac{(\alpha-1+\tfrac1{100})(1+\eta)}3<0.1984,
\qquad
\frac\ell m=\frac{\log_2s}{md}\le\frac{1+\eta}{300}<0.00334 .
$$

This is the second case of (iv), a contradiction. So more than
$(\log_2(3v))/100$ of the terms at the positions in $[v,4v)$ are
even, for every integer $v\ge V$, and Lemma 2.4 gives the bound for
$t\ge V$, since $V\le U$. For $1\le t<V$,
$-2\le\log_2t-2<\log_2U$, so the bound is not positive. $\square$

## 6. Where the hypotheses enter, and controls

- **The loss** enters once, at the second inequality of (1.4), and
  the denominator twice: at the integer of 1.4 and, with the loss, in
  (1.4). Neither enters the construction of the pairs.
- **The allowance for the loss cannot be all of $md$.** $m=100$,
  $Z=1$, $s=1$, $\beta=0$, $S=X^{100}-1$ and $d=100000$ satisfy (i)
  and (iii), with $H=0$; there $Z+S(x)=x^{100}$, so (ii) holds only
  with $\kappa=(\alpha-1)\,md$.
- **Positive integers** enter the two-sided walk at (3.2). The pole
  $y=0$ is the start $x=-1$: there $Z=0$, and clause (a) needs
  $Z\ge1$. The walk $4,6,9,4,\dots$ takes the sign $-1$ at 9; a third
  of its steps are paid, which agrees with clause (b).
- **A positive rational** enters through its numerator and its
  denominator, as $H$ and $\ell$. A 2-adic integer that is not
  rational has neither, and nothing here applies to it.
- **The start $2^k-1$** has $k$ odd steps first; there
  $N\ge5(1+b(n))$ fails for $N\le5k$.
- **Density.** A window of $N$ steps with about $c_0N$ even steps
  has the second alternative of clause (c), and fails the hypothesis
  $e\le(\log_2N)/100$ of 3.3 and of section 5. Nothing here bears on
  it.
