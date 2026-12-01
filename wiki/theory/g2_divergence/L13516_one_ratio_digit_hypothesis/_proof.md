---
name: theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_proof
desc: |
  Proofs of one unconditional inequality between the transform of
  L13506 at the shifted endpoint of an orbit and the number of even
  steps, of the floor it gives under stretched decay, and of the
  results on the hypothesis (T) for the ratio 2/3: its three equivalent
  forms, its Fourier form for biased digits, the square-root floor on
  even steps that it implies, and its derivation from power decay of
  the transform. The setting, the six proofs, where the hypotheses are
  needed, and what is not proved.
tags: []
sources: []
created: 2026-11-30T22:48:00Z
updated: 2026-11-30T22:48:00Z
---

# theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_proof

[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|..]]

This page holds the arguments for
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516]].
It is author-recorded. Section 1 fixes the setting. Section 2 proves
the unconditional inequality of clause (a) and section 3 the transfer
of clause (b). Sections 4 to 7 concern the hypothesis (T): its
equivalent forms (clause (c)), its Fourier form (clause (d)), the floor
it implies (clause (e)), and its derivation from the power bound (F)
(clause (f)). Section 8 says where the hypotheses are needed and what
is not proved.

Neither (F) nor (T) is proved. Clause (a) is unconditional; every other
clause is an implication or an equivalence.

## 1. Setting

**The map.** $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$,
on the positive integers. For a seed $n\ge1$ put $x_s=T^s(n)$ and
$y_s=x_s+1$, and let $E_t(n)$ be the number of even terms among
$x_0,\dots,x_{t-1}$. A step from $x_s$ is odd or even as $x_s$ is, and

$$
\text{odd step: }2y_{s+1}=3y_s,\qquad\text{even step: }2y_{s+1}=y_s+1 .
$$

Put $\lambda=\ln(3/2)$ and $q=2/3$, and let $\lVert u\rVert$ be the
distance from $u$ to the nearest integer.
[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982 (i)]]
gives, with $e=E_t(n)$,

$$
\ln y_t\ge\ln y_0+t\lambda-e\ln3 . \tag{1.1}
$$

**The transform**, as in
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (d)]].
Let $A_0,A_1,\dots$ be independent with values $-1,0,1$ and
probabilities $1/4,1/2,1/4$, put $g(u)=(3+\cos2\pi u)/4$, and for real
$u$ let $z_0=u$, $z_{i+1}=(8/27)3^{A_i}z_i$ and

$$
\phi(u)=\mathbb E\prod_{i\ge0}g(z_i).
$$

In L13506 the letter is $b_i=3-A_i$. For every $N\ge0$, by independence,

$$
\phi(u)=\mathbb E\Bigl[\phi(z_N)\prod_{i<N}g(z_i)\Bigr], \tag{1.2}
$$

and every term is positive. Since $1-g(u)=\tfrac12\sin^2\pi u$ and
$-\ln v\le2(1-v)$ on $[1/2,1]$,

$$
0\le-\ln g(u)\le\min(\ln2,\ \pi^2\lVert u\rVert^2)\le\pi^2\lVert u\rVert. \tag{1.3}
$$

**The power bound (F)** is assertion (i) of L13506 (d): there are
$C,\gamma>0$ with $\phi(m)\le Cm^{-\gamma}$ for every integer $m\ge1$.
By L13506 (d) it holds if and only if there is $A>1$ with
$M_k\le A^{k+1}$ for every $k\ge0$, where $M_k$ is the maximum of the
game of L13506. It is open.

**The hypothesis (T).** For real $x\ge1$ and $\varepsilon>0$ put

$$
D_\varepsilon(x)=\#\{j\ge0:\ xq^j\ge1,\ \lVert xq^j\rVert\ge\varepsilon\}.
$$

(T) is: there are $0<\varepsilon\le1/10$, $c>0$ and $C\ge0$ with
$D_\varepsilon(m)\ge c\ln m-C$ for every integer $m\ge1$. It is open.
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511 (c)]]
proves the weaker $D_\varepsilon(x)\ge A\ln\ln x-C_A$ for every $A$.

## 2. The transform at the endpoint of an orbit

**Lemma 2.1.** *For every real $u$,
$0<\phi(u)\le1$ and $-\ln\phi(u)\le C_0+C_1\ln(1+\lvert u\rvert)$, with
$C_0=\ln2+81\pi^2/17$ and $C_1=\ln2/\ln(9/8)$.*

*Proof.* Each step multiplies the frequency by at most $8/9$. After
$L=\lceil\ln\max(1,\lvert u\rvert)/\ln(9/8)\rceil$ steps it has absolute
value at most 1 on every path, and the cost $-\ln g$ of those steps is
at most $L\ln2\le\ln2+C_1\ln(1+\lvert u\rvert)$. The later steps cost at
most $\pi^2\sum_{k\ge0}(8/9)^{2k}=81\pi^2/17$ by (1.3). This holds on
every path, hence for the mean. $\square$

**Theorem 2.2.** *For every $n\ge1$ and $N\ge0$, with $T=3N$ and
$e=E_T(n)$,*

$$
-\ln\phi(y_T)\le\tfrac32(e+1)\ln\Bigl(2+\frac N{e+1}\Bigr)+B'e+C_0+C_1\ln(1+y_0), \tag{2.1}
$$

*where $B'=\ln8+\pi^2(6\ln2+1)+C_1\ln3$.*

*Proof.* *The reversed orbit.* Put $v_0=y_T$ and read the steps
backwards: $v_{j+1}=\tfrac23v_j$ if the step from $x_{T-j-1}$ is odd
and $v_{j+1}=2v_j$ if it is even. Put $R_j=v_j-y_{T-j}$. Then $R_0=0$,
a reversed odd step sends $R$ to $\tfrac23R$, and a reversed even step
sends $R$ to $2R+1$; so $R_j\ge0$. The potential $\ln(1+R)$ rises by
exactly $\ln2$ at a reversed even step, and at a reversed odd step it
falls by

$$
-\ln\Bigl(1-\frac R{3(1+R)}\Bigr)\ge\frac R{3(1+R)}\ge\frac{\min(1,R)}6 .
$$

It starts at 0 and stays non-negative. So the sum of $\min(1,R_j)$ over
the reversed odd steps is at most $6e\ln2$, and

$$
\sum_{j<T}\min(1,R_j)\le(6\ln2+1)e . \tag{2.2}
$$

Also $v_T=y_0+R_T$, and the even step that is $i$-th in forward order,
at position $j_i\ge i$, contributes $(2/3)^{j_i}3^i\le2^i$ to $R_T$. So

$$
v_T\le y_0+(3^e-1)/2 . \tag{2.3}
$$

*Triples and a queue.* For $0\le i<N$ let $f_i$ be the number of even
steps among the reversed steps $3i,3i+1,3i+2$, so that
$v_{3(i+1)}=(8/27)3^{f_i}v_{3i}$. Put $Q_0=0$ and

$$
s_i=\min(1,Q_i+f_i),\qquad Q_{i+1}=Q_i+f_i-s_i .
$$

Every $Q_i$ is a non-negative integer, $s_i$ is 0 or 1, and
$l=\sum_is_i=e-Q_N\le e$. If $s_i=0$ then $Q_i=f_i=0$. Call $i$ a
**service** time if $s_i=1$ and a **free** time otherwise. The free
times form at most $l+1$ maximal blocks of consecutive indices.

*The frequencies.* Start the recursion of $\phi$ at $z_0=y_T$. With
$d_i=\sum_{j<i}(A_j-s_j)$,

$$
z_i=3^{d_i-Q_i}\,v_{3i}\qquad(0\le i\le N). \tag{2.4}
$$

*The event.* Require $A_i=1$ at every service time. On each block
$[a,b)$ of free times require that the partial sums of the $A_i$ over
the block stay at most 0 and return to 0 at the end of the block. Then
$d$ is 0 at the start and at the end of every block and is unchanged
by a service, so $d_N=0$; and inside a block, $-(b-i)\le d_i\le0$.

*Integrality.* Let $i$ be a free time in the block $[a,b)$. The reversed
triples $i,\dots,b-1$ have no even step, so every step from $x_{T-3b}$
to $x_{T-3i-1}$ is odd and $y_{T-3i}=(3/2)^{3(b-i)}y_{T-3b}$ is
divisible by $3^{3(b-i)}$. Since $Q_i=0$ and $0\le-d_i\le b-i$, the
number $3^{d_i}y_{T-3i}$ is an integer, and by (2.4)

$$
\lVert z_i\rVert\le\min(1,3^{d_i}R_{3i})\le\min(1,R_{3i}).
$$

*The cost on the event.* By (1.3) and (2.2) the free times cost at most
$\pi^2(6\ln2+1)e$ in all, and the service times at most $l\ln2\le e\ln2$.
At the end $z_N=3^{-Q_N}v_T\le y_0+(3^e-1)/2$ by (2.3), so by Lemma 2.1

$$
-\ln\phi(z_N)\le C_0+C_1\bigl(\ln(1+y_0)+e\ln3\bigr).
$$

*The probability of the event.* The services have probability $4^{-l}$.
A step $A$ is the sum of two independent steps $\pm\tfrac12$, so the
sum of $G$ steps equals $h$ with probability $4^{-G}\binom{2G}{G+h}$.
Reflecting a path after its first visit to $+1$ matches the paths from
0 to 0 that visit $+1$ with the paths from 0 to $+2$, with the same
weights. So a block of length $G$ has probability

$$
p_G=4^{-G}\Bigl[\binom{2G}G-\binom{2G}{G+2}\Bigr]
=4^{-G}\binom{2G}G\,\frac{4G+2}{(G+1)(G+2)}\ \ge\ (G+2)^{-3/2},
$$

using $\binom{2G}G\ge4^G/(2\sqrt G)$ for $G\ge1$, and $p_0=1$. Pad the
list of blocks with empty ones to $e+1$ blocks. Their lengths sum to
$N-l\le N$, so by the inequality of the arithmetic and geometric means
the event has probability at least

$$
4^{-e}\Bigl(2+\frac N{e+1}\Bigr)^{-3(e+1)/2}.
$$

*Conclusion.* Restrict (1.2), with $u=y_T$, to the event. Adding the
logarithm of the probability, the costs and the cost at the end gives
(2.1); the coefficient of $e$ is
$\ln4+\pi^2(6\ln2+1)+\ln2+C_1\ln3=B'$. The case $N=0$ is Lemma 2.1.
$\square$

The numbers $C_0$, $C_1$ and $B'$ are less than 47.72, 5.89 and 59.47.

## 3. Stretched decay gives a floor

**Theorem 3.1.** *Suppose $C\ge1$, $a>0$ and $0<\beta\le1$ are such
that $\phi(m)\le C\exp(-a(\ln m)^\beta)$ for every integer $m\ge2$. Then
there are $c,C'>0$, depending only on $C$, $a$ and $\beta$, such that
for every $n\ge1$ and $t\ge0$*

$$
E_t(n)\ge\frac{c\,t^\beta}{\ln(t+2)}-C'\bigl(1+\ln(n+2)\bigr).
$$

*One may take $c=2^{-\beta}c_0$ and
$C'=3+(\ln C+C_0+C_1)/(D_0\ln2)+2c_0/\ln2$, where
$D_0=3/2+B'/\ln2$ and
$c_0=\min\bigl(\lambda\ln2/(2\ln3),\ a(\lambda/2)^\beta/D_0\bigr)$.*

*Proof.* Let $T=3N\ge3$ and $e=E_T(n)$. If $e\ge\lambda T/(2\ln3)$
there is nothing to prove at $T$. Otherwise (1.1) gives
$\ln y_T\ge\lambda T-e\ln3\ge\lambda T/2$, and $y_T\ge2$. The hypothesis
and (2.1) give

$$
a(\lambda T/2)^\beta\le D_0(e+1)\ln(T+2)+C_0+C_1\ln(n+2)+\ln C ,
$$

because $\ln(2+N/(e+1))\le\ln(T+2)$ and $B'e\le(B'/\ln2)(e+1)\ln(T+2)$.
For $t\ge3$ take $T=3\lfloor t/3\rfloor\ge t/2$ and use $E_t(n)\ge e$.
In the first case $e\ge\lambda t/(4\ln3)$, which is at least
$c\,t^\beta/\ln(t+2)$. In the second, dividing by $D_0\ln(T+2)$ gives
the bound, with the subtracted terms absorbed in $C'$. For $t\le2$ the
right side is negative. $\square$

For $\beta=1$ the hypothesis is (F), and L13506 gives the stronger
linear floor; the theorem gives $t/\ln(t+2)$. For $\beta>1$ the
hypothesis contradicts Lemma 2.1, so no such transform exists.

## 4. Three forms of (T)

A **path** is a finite sequence of positive integers
$x_0=1,x_1,\dots,x_J$ with

$$
2x_{i+1}=3x_i+a_{i+1},\qquad\lvert a_{i+1}\rvert\le2 .
$$

Its length is $J$ and its **cost** is the number $k$ of non-zero
$a_i$. An even $x_i$ allows $a_{i+1}\in\{0,\pm2\}$ and an odd one
$a_{i+1}=\pm1$.

**Theorem 4.1.** *The following are equivalent.*

1. *(T).*
2. *For every $0<\varepsilon\le1/10$ there are $c>0$ and $C\ge0$ with
   $D_\varepsilon(m)\ge c\ln m-C$ for every integer $m\ge1$.*
3. *There is $H>0$ such that every path has $J\le H(k+1)$.*
4. *There is $H'>0$ such that for all $r\ge0$, all integers
   $0<e_1<\cdots<e_r$ and all $a_1,\dots,a_r\in\{-2,-1,1,2\}$,*

$$
v_2\Bigl(2+\sum_{i=1}^ra_iq^{e_i}\Bigr)\le H'(r+1).
$$

*Proof.* *(1) gives (3).* Take a path ending at $m=x_J$ and put
$u_j=x_{J-j}-mq^j$. Then $u_0=0$ and $u_{j+1}=qu_j-a_{J-j}/3$. So
$\lvert u_j\rvert<2$, and $\sum_{j\le J}\lvert u_j\rvert\le2k$, because
a defect of modulus $\lvert a\rvert/3$ contributes at most
$\lvert a\rvert\le2$ to the sum. Since $x_{J-j}$ is an integer,
$\lVert mq^j\rVert\le\lvert u_j\rvert$, so at most $2k/\varepsilon$
indices $j\le J$ are counted by $D_\varepsilon(m)$. Beyond $J$, since
$mq^J=1-u_J<3$, at most 3 indices have $mq^j\ge1$. So
$D_\varepsilon(m)\le2k/\varepsilon+3$. Also
$3x_i\le(2+\lvert a_{i+1}\rvert)x_{i+1}$ gives
$m\ge(3/2)^J2^{-k}$, that is $J\lambda\le\ln m+k\ln2$. With (T),

$$
J\lambda\le\frac{2k/\varepsilon+3+C}c+k\ln2,
$$

and $H=((2/\varepsilon+3+C)/c+\ln2)/\lambda$ serves.

*(3) gives (2).* Let $m\ge2$ and $0<\varepsilon\le1/10$. Let $N_j$ be
the integer nearest to $mq^j$, and $J$ the first index with $N_J=1$.
For $j<J$ the phase $mq^j$ is at least $3/2$, and $mq^J\le3/2$, so
$\ln m\le(J+1)\lambda$. The integers $a=2N_j-3N_{j+1}$ have
$\lvert a\rvert\le5/2$, so $\lvert a\rvert\le2$, and $a=0$ when the
distances at $j$ and $j+1$ are both below $\varepsilon$, since
$5\varepsilon<1$. Read upward, $N_J,\dots,N_0$ is a path from 1 to $m$
of length $J$. A non-zero $a$ has an end counted by $D_\varepsilon(m)$,
or is the last edge; an index is an end of two edges. So
$k\le2D_\varepsilon(m)+1$, and (3) gives

$$
D_\varepsilon(m)\ge\frac J{2H}-1\ge\frac{\ln m}{2H\lambda}-\frac1{2H}-1 .
$$

The constants do not depend on $\varepsilon$. (2) gives (1) trivially.

*(3) gives (4).* Write $P=2+\sum_ia_iq^{e_i}$ and pad it with zero
coefficients, so that $a_i$ is indexed by the exponent $i\ge1$. $P$ and
each of its prefixes is non-zero: a polynomial with constant term 2 and
leading coefficient among $\pm1,\pm2$ has no root with denominator 3.
Let $v=v_2(P)$. For $0\le i\le v-1$ the terms beyond the exponent $i$
have valuation at least $i+1$, so the prefix through $i$ has valuation
at least $i+1$, and $3^i$ clears its denominator: it equals $2q^ix_i$
with $x_i$ an integer. Then $x_0=1$ and $2x_i=3x_{i-1}+a_i$, and
$3x_{i-1}-2>0$ keeps the $x_i$ positive. So $x_0,\dots,x_{v-1}$ is a
path with at most $r$ non-zero digits, and $v\le1+H(r+1)$.

*(4) gives (3).* A path of length $J$ and cost $k$ gives the polynomial
$2+\sum_{i\le J}a_iq^i$ over its non-zero digits, whose value is
$2q^Jx_J$ by the same identity. Its valuation is $1+J+v_2(x_J)$, and
$r=k$. So $J\le H'(k+1)$. $\square$

**Remark 4.2 (the canonical division).** Replace the path by the
division in which each $x_i$ is the integer nearest to $2x_{i+1}/3$;
its digits have modulus at most 1 and are non-zero exactly at the odd
$x_i$. The bound $J\le H(k+1)$ for these divisions, and the valuation
bound of form (4) with $a_i=\pm1$, are equivalent to each other and
follow from (T). It is not known whether they imply (T). The nearest
integers to the phases $mq^j$ and the canonical division of $m$ are
different sequences: for $m=3^L+1$, $L\ge2$, the first $L$ canonical
digits are all $-1$, while the digits of the nearest integers are
$-1,2,0,\dots,0$.

## 5. The Fourier form for biased digits

For $0<p<1$ let $\nu_p$ be the law of $\sum_{j\ge0}X_jq^j$ with
independent $X_j$ equal to 1 with probability $p$ and 0 otherwise, and
$\widehat\nu_p(\xi)=\int e^{2\pi i\xi z}\,d\nu_p(z)$.

**Theorem 5.1.** *Let $p\ne1/2$. Then (T) holds if and only if there
are $C_p,\gamma_p>0$ with
$\lvert\widehat\nu_p(\xi)\rvert\le C_p\lvert\xi\rvert^{-\gamma_p}$ for
every real $\lvert\xi\rvert\ge1$. For $p=1/2$, (T) implies such a
bound.*

*Proof.* Put $h=4p(1-p)$ and $S(x)=\sum_{j\ge0}\lVert xq^j\rVert^2$. The
factor of $\widehat\nu_p$ at $u$ has squared modulus
$1-h\sin^2\pi u$, so

$$
-\ln\lvert\widehat\nu_p(x)\rvert
=-\tfrac12\sum_{j\ge0}\ln\bigl(1-h\sin^2(\pi xq^j)\bigr).
$$

From $\sin^2\pi u\ge4\lVert u\rVert^2$ and $-\ln(1-w)\ge w$,
$-\ln\lvert\widehat\nu_p(x)\rvert\ge2hS(x)$. If $h<1$, from
$\sin^2\pi u\le\pi^2\lVert u\rVert^2$ and $-\ln(1-w)\le w/(1-h)$ for
$0\le w\le h$,

$$
2hS(x)\le-\ln\lvert\widehat\nu_p(x)\rvert\le\frac{\pi^2h}{2(1-h)}S(x). \tag{5.1}
$$

Next, for $x\ge1$ and $0<\varepsilon\le1/10$,

$$
\varepsilon^2D_\varepsilon(x)\le S(x)\le
\frac{D_\varepsilon(x)}4+\frac{\varepsilon^2(D_\varepsilon(x)+1)+1}{1-q^2}. \tag{5.2}
$$

The lower bound is clear. For the upper one, a counted index
contributes at most $1/4$. If $j$ and $j+1$ are both uncounted with
$xq^{j+1}\ge1$, the nearest integers satisfy $2N_j=3N_{j+1}$, as in
section 4, so the distance at $j+1$ is $q$ times the distance at $j$.
A maximal run of uncounted indices above the cutoff therefore
contributes at most $\varepsilon^2/(1-q^2)$, and there are at most
$D_\varepsilon(x)+1$ runs. The indices with $xq^j<1$ contribute at most
$1/(1-q^2)$.

Finally, if $m$ is the integer nearest to $x\ge1$, then
$\lvert S(x)-S(m)\rvert\le\lvert x-m\rvert/(1-q)\le3/2$, because
$\bigl\lvert\lVert u\rVert^2-\lVert w\rVert^2\bigr\rvert\le\lvert u-w\rvert$.

If (T) holds, then for real $x\ge1$, by (5.2) at the integer $m$,
$S(x)\ge\varepsilon^2(c\ln m-C)-3/2$, and the lower bound of (5.1),
which holds for every $p$, gives the power bound; $\widehat\nu_p$ has
the same modulus at $\xi$ and $-\xi$. Conversely, if the power bound
holds and $h<1$, then at integers $m$ the upper bounds of (5.1) and
(5.2) give $D_\varepsilon(m)\ge c\ln m-C$. $\square$

At $p=1/2$ the factor vanishes at half-integers and (5.1) has no upper
bound; integer phases $mq^j$ can come within $1/(2\cdot3^j)$ of a
half-integer.

## 6. (T) gives a square-root floor

**Theorem 6.1.** *Let $0<\varepsilon\le1/10$ and let
$\psi:[0,\infty)\to\mathbb R$ be non-decreasing with
$D_\varepsilon(m)\ge\psi(\ln m)$ for every integer $m\ge1$. Then for
every $n\ge1$ and $t\ge0$, with $e=E_t(n)$,*

$$
3.3\,e^2+0.87\,e\ \ge\ \varepsilon\bigl[\psi(t\lambda)-1-\log_{3/2}(n+1+3^e)\bigr]. \tag{6.1}
$$

*In particular (T) gives $c',C'>0$ with*

$$
E_t(n)\ge c'\sqrt t-C'\sqrt{1+\ln(n+2)}\qquad(n\ge1,\ t\ge0).
$$

*Proof.* Put $m=3^ey_t$. For $0\le j\le t$ let $e_j$ be the number of
even steps among the last $j$ steps before time $t$, and

$$
w_j=3^{e-e_j}y_{t-j}\in\mathbb Z,\qquad U_j=mq^j-w_j .
$$

Then $U_0=0$. If the step from $x_{t-j-1}$ is odd, $w_{j+1}=qw_j$ and
$U_{j+1}=qU_j$. If it is even, and is the $i$-th even step counted
backwards, then $y_{t-j-1}=2y_{t-j}-1$ gives
$w_{j+1}=qw_j-3^{e-i}$ and $U_{j+1}=qU_j+3^{e-i}$. So $U_j\ge0$. The
potential $\ln(1+U)$ falls by at least $\min(1,U)/6$ in each
contraction, as in section 2, and an addition of $A$ raises it by at
most $\ln(1+A)$. Hence

$$
\sum_{j<t}\min(1,U_j)\le6\sum_{i=1}^e\ln(1+3^{e-i})
\le3\ln3\,e^2+(6\ln2-3\ln3)\,e\le3.3\,e^2+0.87\,e .
$$

Since the $w_j$ are integers, at most
$(3.3e^2+0.87e)/\varepsilon$ indices $j<t$ have
$\lVert mq^j\rVert\ge\varepsilon$. At $j=t$,
$mq^t=y_0+U_t\le y_0+(3^e-1)/2$, so at most
$1+\log_{3/2}(y_0+3^e)$ indices $j\ge t$ have $mq^j\ge1$. By (1.1),
$\ln m=e\ln3+\ln y_t\ge t\lambda$. So

$$
\psi(t\lambda)\le D_\varepsilon(m)\le\frac{3.3e^2+0.87e}\varepsilon+1+\log_{3/2}(n+1+3^e),
$$

which is (6.1). Under (T) take $\psi(u)=cu-C$. With $e\le e^2$ and
$n+1+3^e\le(n+2)3^e$, (6.1) gives
$K_0e^2\ge\varepsilon c\lambda t-\varepsilon(C+1+\ln(n+2)/\lambda)$ with
$K_0=3.3+0.87+\varepsilon\ln3/\lambda$, and the floor follows with
$c'=\sqrt{\varepsilon c\lambda/K_0}$ and
$C'=\sqrt{\varepsilon(C+1+1/\lambda)/K_0}$. $\square$

A term in the seed is needed: the seed $2^t-1$ makes $t$ odd steps
first. The exponent $1/2$ is what this proof gives; it is not shown to
be best possible.

## 7. The power bound (F) gives (T)

**Theorem 7.1.** *If (F) holds, then (T) holds. More precisely, if
$A>1$ and $M_k\le A^{k+1}$ for every $k\ge0$, then for every integer
$m\ge1$*

$$
D_{1/100}(m)\ge\frac{\ln m}{2\ln A}-\frac32 .
$$

*Proof.* By L13506 (d), (F) gives such an $A$. Let $m\ge2$,
$\rho=8/27=q^3$, and let $N_i$ be the integer nearest to $m\rho^i$, for
$0\le i\le J$, where $J$ is the first index with $m\rho^J<2$. Then
$m\rho^J\ge16/27$, so $N_J$ is 1 or 2, which is reached from 1 with at
most one paid move. The integers $8N_i-27N_{i+1}$ have absolute value
at most $35/2$, so at most 17: each step from $N_{i+1}$ to $N_i$ is a
free move of the game when this integer is 0, and a paid move with
exponent 3 otherwise. It is 0 when the distances at $i$ and $i+1$ are
both below $1/100$, because $35/100<1$. The phases $m\rho^i$ are the
phases $mq^{3i}$, and those with $i<J$ are at least 2. So the non-zero
steps number at most $2D_{1/100}(m)+1$, the last term for the edge at
$J$. Reading upward from $N_J$ to $N_0=m$ shows
$m\in R_{2D_{1/100}(m)+2}$, and so
$m\le A^{2D_{1/100}(m)+3}$. For $m=1$ the right side of the statement
is negative. $\square$

## 8. Where the hypotheses are needed, and what is not proved

- **A positive integer seed.** At the seed $-1$ every step is odd,
  $y_t=0$ and $\phi(0)=1$. For the positive rational
  $x_0=1/(2^k-1)$, the first $k$ steps are odd in lowest terms and
  $y_k=3^k/(2^k-1)$; at $k=3$, $e=0$ and $m=y_3=27/7$, with
  $\lVert m\rVert=1/7>1/10$, while the count of Theorem 6.1 would be
  bounded by 0. The integers $w_j$ of section 6 and the divisibility
  of section 2 are what fail.
- **The map.** For $3x-1$ the coordinate $y=x-1$ makes an even step
  $(y-1)/2$, and the growth inequality (1.1) fails: on the cycle
  $5\to7\to10\to5$ it would require $4\ge(9/8)\cdot4$.
- **The bias in Theorem 5.1.** At $p=1/2$ only one direction is proved.
- **Not proved: (T) gives (F).** Theorem 7.1 is one-way.
- **Not proved: the canonical division gives (T).** See Remark 4.2.
- **Not proved: power decay of the unbiased $\nu_{1/2}$ gives (T).**
- **No unconditional floor.** Clause (a) is the only unconditional
  statement, and with what is known about $\phi$ it gives nothing
  beyond the floors already proved.
