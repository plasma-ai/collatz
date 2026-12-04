---
name: theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_proof
desc: |
  The proof of L13557. A block of consecutive even terms is one term
  of the identity of a segment, with a coefficient 2^g - 1, so the
  grid of L13534 needs one coordinate for each block and not one for
  each even term; this gives the gap form of clause (b) of L13534.
  For a cycle the bound of the least element by L328 lets the floor
  start at a fixed element, and reading the cycle from the element
  after its longest gap gives the two statements on what lies outside
  that gap.
tags: []
sources: []
created: 2026-12-03T08:23:17Z
updated: 2026-12-04T02:15:00Z
---

# theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_proof

[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|..]]

This page proves
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557]].
It is author-recorded. It uses three claims:

- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0)]],
  clauses (a) and (c), as stated;
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]],
  the measure $|\log_23-p/q|>1/(360\,q^{143/10})$, as stated;
- [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_proof|the proof of L13555 (tier 0)]],
  for three things proved there that do not depend on its clause (a):
  Lemma 2.1 (a stride), Lemma 2.2 (weights) and identity (3.1) with
  every sign $+1$.

$T$ is the shortcut map, $E_t(n)$ counts the even terms among
$n,T(n),\dots,T^{t-1}(n)$, $b(n)$ is the bit length of $n\ge1$,
$q=2/3$, $\alpha=\log_23<317/200$, $Q=2^{20}$, $\eta=2^{-32}$ and
$w=10^{-4}$. A **gap** is a maximal block of consecutive even terms,
a **run** a maximal block of consecutive odd terms, and a **circuit**
a run with the gap after it.

## 1. The gap form

**Clause (a).** Let $n\ge1$ and let $N\ge2^{1000}$ be an integer with
$N\ge5(1+b(n))$. Let $e=E_N(n)$ and let $\rho$ be the number of
maximal blocks of even terms among $n,T(n),\dots,T^{N-1}(n)$. Then

$$
\rho>\frac{\log_2N}{100}\qquad\text{or}\qquad
e>2.25\cdot10^{-7}\,N\,2^{-20\rho}.
$$

*Proof.* Put $L=\log_2N$ and suppose that both fail. Let the blocks
be numbered $\gamma=1,\dots,\rho$, the block $\gamma$ starting at the
position $\sigma_\gamma$, of length $g_\gamma$, with $j_\gamma$ even
terms before it. With $y_i=T^i(n)+1$, identity (3.1) of the proof of
L13555 is

$$
2^N3^{-(N-e)}\,y_N=y_0+\sum_{j<e}3^jq^{p_j},
$$

over the positions $p_0<\dots<p_{e-1}$ of the even terms. The terms
of one block add up, because $3q=2$:

$$
\sum_{i<g_\gamma}3^{j_\gamma+i}q^{\sigma_\gamma+i}
=3^{j_\gamma}q^{\sigma_\gamma}\,(2^{g_\gamma}-1).                       \tag{1.1}
$$

Apply Lemma 2.1 of that proof with $h=\rho$ to the positions
$\sigma_\gamma$: it gives $m=100g$ with $g\le Q^\rho$,
$d=\lfloor N/m\rfloor\ge N/(2m)$, and
$\sigma_\gamma=dl_\gamma+u_\gamma$ with $0\le l_\gamma\le m$ and
$|u_\gamma|\le2d/Q$. Let $R$ be the largest $|u_\gamma|$ and put

$$
B=6^R,\qquad Z=B\,(n+1),\qquad
S(X)=\sum_\gamma B\,3^{j_\gamma}\,(2^{g_\gamma}-1)\,q^{u_\gamma}X^{l_\gamma},
\qquad\beta=\lceil4R+2e+\log_2(\rho+1)\rceil .
$$

By Lemma 2.2 each coefficient is a nonnegative integer below
$9^R3^{j_\gamma}2^{g_\gamma}\le9^R3^e$, since
$j_\gamma+g_\gamma\le e$; those at one exponent add to at most
$\rho\,9^R3^e\le2^\beta$. The degree is at most $m$, and at
$x=q^d$, by (1.1),

$$
Z+S(x)=B\,2^N3^{-(N-e)}\,y_N\in2^{dm}\mathbb Z_{(2)} .
$$

**The height.** $n+1\le2^{b(n)}$, $b(n)<N/5<m(d+1)/5$ and
$\log_2B=(1+\alpha)R$ give

$$
\frac{\log_2Z}{md}\le\frac{1+\eta}5+\frac{2(1+\alpha)}{100\,Q}<0.2001 .
$$

**The budget.** $d\ge N\,2^{-20\rho}/200$, so the failed second
alternative gives $e/d\le200\cdot2.25\cdot10^{-7}=0.000045$. With
$\log_2(\rho+1)+1\le L+10$ and $(L+10)/d<\eta$,
$\beta/d\le8/Q+0.00009+\eta$. As in Lemma 2.3 of the proof of L13555,
with $K_0=\lceil m(\beta+\log_2(2m+2))+1\rceil$, the integer that
L13534 calls $K$,

$$
\frac{K_0+\beta+\log_2(4(m+1))+2}{md}
\le1.01\,\frac\beta d+2\eta
\le1.01\Bigl(\frac8Q+0.00009+\eta\Bigr)+2\eta<0.0000987<w .
$$

These are data that clause (a) of L13534 excludes: the coefficients
are in $[0,2^\beta]$, $Z\ge1$ is an integer, $m\ge100$ is divisible
by 100 and $d\ge2$. $\square$

**Two readings.** If $e\le N^{4/5}/10^7$ then $\rho>L/100$. For
suppose $\rho\le L/100$; then $2^{-20\rho}\ge N^{-1/5}$, so
$2.25\cdot10^{-7}N\,2^{-20\rho}\ge2.25\cdot10^{-7}N^{4/5}>e$, and
both alternatives fail. And clause (b) of L13534 follows from clause
(a) here: if $e\le L/100$ then $\rho\le e\le L/100$ and
$e\le N^{4/5}/10^7$, against the first reading.

## 2. The least element of a cycle

Let a positive cycle have $n$ elements, $K$ of them odd, and least
element $x_{\min}$.

**Lemma 2.1.** $x_{\min}<(120/\ln2)\,K^{143/10}$, and
$b(x_{\min})\le\tfrac{143}{10}\log_2K+9$.

*Proof.* $T$ permutes the elements, so the product of $T(x)/x$ over
them is 1. The ratio is $\tfrac12$ at an even $x$ and
$\tfrac32(1+\tfrac1{3x})$ at an odd one. Hence

$$
n-K\log_23=\sum_{x\ \mathrm{odd}}\log_2\Bigl(1+\frac1{3x}\Bigr)
\le\frac K{3\,x_{\min}\ln2}.
$$

The left side is positive, and by L328 for the fraction $n/K$ it is
more than $1/(360\,K^{133/10})$. This gives the first bound. Then
$x_{\min}+1<175\,K^{143/10}$, because $120/\ln2+1<175$, and
$b(x_{\min})=\lceil\log_2(x_{\min}+1)\rceil<\log_2175+1+\tfrac{143}{10}\log_2K$
with $\log_2175<7.46$. $\square$

[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_proof|The proof of L13501 has the same bound, by the same lines]].

**Lemma 2.2 (the growth of the bit length).** For $n\ge1$ and
$v\ge0$, $b(T^v(n))\le1+b(n)+(\alpha-1)v$. So if
$v\ge100\,(2+b(n))$ then $5\,(1+b(T^v(n)))<3v$.

*Proof.* In $y=x+1$ an odd step is $y\mapsto3y/2$ and an even step is
$y\mapsto(y+1)/2\le3y/2$. So $T^v(n)+1\le(3/2)^v(n+1)\le2^{(\alpha-1)v+b(n)}$.
Then $5(1+b(T^v(n)))\le5(2+b(n))+5(\alpha-1)v
\le5(\tfrac1{100}+\tfrac{117}{200})v<3v$. $\square$

## 3. Windows of a cycle

**Clause (b).** Let a positive cycle have $K\ge2$ odd elements, $n$
elements and $m$ circuits. Put
$U=\max(2^{1000},\lceil100\,(11+\tfrac{143}{10}\log_2K)\rceil)$ and
$s_j=4^jU$ for the integers $j\ge0$ with $4s_j\le n$. Let $e_j$ and
$\rho_j$ be the numbers of even terms and of maximal blocks of even
terms of the orbit of $x_{\min}$ at the positions of $[s_j,4s_j)$.
Then for each such $j$

$$
\rho_j>\frac{\log_2(3s_j)}{100}\qquad\text{or}\qquad
e_j>2.25\cdot10^{-7}\cdot3s_j\cdot2^{-20\rho_j},
$$

and $m\ge\sum_j(\rho_j-1)$.

*Proof.* By Lemma 2.1, $U\ge100\,(2+b(x_{\min}))$. For $s=s_j$ and
$y=T^s(x_{\min})$, Lemma 2.2 gives $5(1+b(y))<3s$, and
$3s\ge2^{1000}$. Clause (a) for $y$ and $N=3s$ is the first
assertion.

The least element is odd, since otherwise $T(x_{\min})<x_{\min}$, and
the element before it is even, since an odd $x$ has
$T(x)>x$. So in one period read from $x_{\min}$ the position 0 is odd
and the position $n-1$ is even: the maximal blocks of even terms of
$[0,n)$ are the $m$ gaps of the cycle. The windows $[s_j,4s_j)$ are
disjoint and lie in $[0,n)$. The blocks of one window lie in distinct
gaps. A gap that meets more than one window is cut by the start of
each window after the first that it meets, so it is the first block
of each of those. Leaving out the first block of every window, the
remaining $\sum_j(\rho_j-1)$ blocks lie in distinct gaps. $\square$

## 4. Outside the longest gap

Let $G$ be the length of a longest gap of the cycle and $E'=n-K-G$
the number of even elements outside it. Let $z$ be the element after
that gap; it is odd. Read the cycle from $z$: the first $t=K+E'$
terms are all the elements except that gap. They hold exactly $E'$
even terms, in the $m-1$ other gaps, and the position $t-1$ is odd.

**Lemma 4.1.** $b(z)\le E'+b(x_{\min})\le E'+\tfrac{143}{10}\log_2K+9$.

*Proof.* The orbit of $z$ reaches $x_{\min}$ within its first $t$
terms, after at most $E'$ even steps. In $y=x+1$ an odd step
increases $y$ and an even step at most halves it. So
$x_{\min}+1\ge(z+1)/2^{E'}$. $\square$

**Clause (c).** $E'\ge(\log_2K)^2/402-2500$.

*Proof.* Put $\Lambda=\log_2K$. If $\Lambda<1002$ the right side is
negative, because $1002^2<402\cdot2500$. Let $\Lambda\ge1002$ and
suppose $E'<\Lambda^2/402$. Clause (c) of L13534 for $z$ at the time
$t\ge K$ gives

$$
E'=E_t(z)\ge\frac{(\Lambda-2)^2-(\log_2U_z)^2}{400},\qquad
U_z=\max\bigl(2^{1000},100\,(2+b(z))\bigr).
$$

By Lemma 4.1, $100\,(2+b(z))<100\,(11+\tfrac{143}{10}\Lambda+\Lambda^2/402)$,
which is below $\Lambda^2$ when $\Lambda\ge1905$ and below $2^{1000}$
when $\Lambda<1905$. So $\log_2U_z\le\max(1000,2\log_2\Lambda)$.

If the maximum is 1000,
$E'\ge\Lambda^2/400-\Lambda/100+\tfrac1{100}-2500\ge\Lambda^2/402-2500$,
because $\Lambda^2/80400\ge\Lambda/100$ for $\Lambda\ge804$. If it is
$2\log_2\Lambda>1000$, then $\Lambda>2^{500}$ and
$(\Lambda-2)^2-4\log_2^2\Lambda\ge\tfrac{400}{402}\Lambda^2$. In both
cases $E'\ge\Lambda^2/402-2500$. $\square$

**Clause (d).** Let $A$ be the integer

$$
A=\max\Bigl(2^{1000},\ \bigl\lceil100\,\bigl(E'+\tfrac{143}{10}\log_2K+11\bigr)\bigr\rceil,\
\bigl\lceil\tfrac13\,(10^7E')^{5/4}\bigr\rceil\Bigr),\qquad a=\log_2A .
$$

Then $m-1\ge\tfrac{9}{10}\cdot\bigl((\log_2K-2)^2-a^2\bigr)/400$.

*Proof.* If $\log_2K-2\le a$ the right side is not positive; this
covers $K<4$. Otherwise take the windows $[v,4v)$ with $v=4^jA$,
$j\ge0$ and $4v\le t$. By Lemma 4.1, $A\ge100\,(2+b(z))$, so by
Lemma 2.2 clause (a) applies to $T^v(z)$ and $N=3v\ge2^{1000}$. The
window holds at most $E'$ even terms, and
$E'\le(3A)^{4/5}/10^7\le N^{4/5}/10^7$ by the third entry of the
maximum. So by the first reading of section 1 its number $\rho_j$ of
blocks is more than $(\log_2(3v))/100>10$, and
$\rho_j-1>\tfrac9{10}\rho_j$.

As in section 3 the blocks of the windows, without the first block of
each, lie in distinct gaps among the $m-1$ gaps of the first $t$
terms. With $J=\lfloor(\log_2t-a)/2\rfloor$ windows,

$$
m-1\ge\sum_{j<J}(\rho_j-1)\ge\frac9{10}\sum_{j<J}\frac{a+2j+\alpha}{100}
\ge\frac9{10}\cdot\frac{(\log_2t-2)^2-a^2}{400},
$$

by the sum of Lemma 2.4 of the proof of L13555, and
$\log_2t-2\ge\log_2K-2>a>0$. $\square$
