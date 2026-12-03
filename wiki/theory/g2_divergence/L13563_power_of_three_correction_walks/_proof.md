---
name: theory/g2_divergence/L13563_power_of_three_correction_walks/_proof
desc: |
  The proof of L13563. Scaled by 3 to the number of even steps, an
  orbit of the shortcut map is a walk 2 W' = 3 W + a whose j-th
  nonzero correction is 3^j. If the correction is only asked to be of
  that size, or to be a signed power of 3 with exponent at most j, it
  can be chosen so that the next state is divisible by a high power of
  2, and the free edges that follow make the walk long. Complete on
  the page.
tags: []
sources: []
created: 2026-12-03T10:32:41Z
updated: 2026-12-03T10:32:41Z
---

# theory/g2_divergence/L13563_power_of_three_correction_walks/_proof

[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|..]]

This page proves
[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|L13563]].
It is author-recorded and complete on the page: it uses no other
claim and no printed theorem.

A **walk** is a finite sequence of positive integers
$W_0,\dots,W_t$ with $2W_{s+1}=3W_s+a_{s+1}$ for integers $a_{s+1}$.
The edge from $W_s$ is **free** when $a_{s+1}=0$ and **paid**
otherwise; $t$ is the length, and the **corrections** are the nonzero
$a_s$ in order of time. A free edge leaves an even state, and from an
even state $W$ there are exactly $v_2(W)$ free edges in a row, which
end at the odd state $(3/2)^{v_2(W)}W\ge W$.

## 1. The orbit as a walk: clause (a)

Let $n\ge1$, $y_s=T^s(n)+1$, $E_s$ the number of even terms among
$n,\dots,T^{s-1}(n)$, and $W_s=3^{E_s}y_s$. At an odd step of $n$,
$y_{s+1}=3y_s/2$ and $E_{s+1}=E_s$, so $2W_{s+1}=3W_s$. At the $j$-th
even step, $y_{s+1}=(y_s+1)/2$, $E_s=j-1$ and $E_{s+1}=j$, so

$$
2W_{s+1}=3^j\,(y_s+1)=3W_s+3^j .
$$

So $W_0=n+1,W_1,\dots$ is a walk, its paid edges are the even steps
of $n$, and its $j$-th correction is $3^j$. ∎

## 2. Corrections of the same sizes: clause (b)

Let $k\ge1$. The walk starts at $W_0=3^k$ and has $k$ rounds. The
round $j$ starts at an odd state $W\ge3^k$, takes one paid edge and
then every free edge.

Let $g=\lfloor\log_23^j\rfloor$. The interval $[-3^j,3^j]$ holds
$2\cdot3^j+1>2^{g+1}$ integers, so it holds an $a$ with
$3W+a\equiv0\pmod{2^{g+1}}$; $a$ is odd because $3W$ is. Put
$W'=(3W+a)/2$. Then $W'\ge(3W-3^j)/2\ge W$, because
$W\ge3^k\ge3^j$; and $2^g$ divides $W'$. The $v_2(W')\ge g$ free
edges that follow end at an odd state at least $W'\ge3^k$, where the
next round starts.

The walk has $k$ paid edges, the $j$-th correction is odd with
absolute value at most $3^j$, and as $g>j\log_23-1$ its length is

$$
t\ \ge\ \sum_{j=1}^k(1+g)\ >\ \log_23\cdot\frac{k\,(k+1)}2\ >\ 0.79\,k^2 .
$$

∎

## 3. Signed powers of 3: clause (c)

Let $k\ge1$, and let the walk start at $W_0=3^k$ with $k$ rounds as
before. In the round $j$ let $g=\lfloor\log_2j\rfloor+2$.

If $g\ge3$: the order of 3 modulo $2^g$ is $2^{g-2}$, so the powers
$3^c$ with $0\le c<2^{g-2}$ are distinct modulo $2^g$; they are 1 or 3
modulo 8, and their negatives are 7 or 5 modulo 8. So the $2^{g-1}$
numbers $\pm3^c$, $0\le c<2^{g-2}$, are the $2^{g-1}$ odd classes
modulo $2^g$. If $g=2$, which is the case $j=1$, the numbers $\pm1$
are the two odd classes modulo 4. In both cases there is
$a=\pm3^c$ with $0\le c<2^{g-2}\le j$, or $c=0$, and
$3W+a\equiv0\pmod{2^g}$.

Put $W'=(3W+a)/2$. As $W\ge3^k\ge3^c$, $W'\ge W$; and $2^{g-1}$
divides $W'$. The free edges that follow number at least
$g-1>\log_2j$ and end at an odd state at least $3^k$.

The walk has $k$ paid edges, the $j$-th correction is $\pm3^c$ with
$0\le c\le j$, and its length is

$$
t\ \ge\ k+\sum_{j=1}^k\log_2j=k+\log_2k!\ \ge\ k\log_2k-0.45\,k ,
$$

because $\log_2k!\ge k\log_2k-k\log_2e$ and $\log_2e<1.45$. ∎

## 4. One correction with a free exponent: clause (d)

Let $g\ge1$. The powers of 3 are, modulo $2^{g+2}$, all the classes
that are 1 or 3 modulo 8, when $g\ge1$; and $-5\equiv3\pmod8$. So
there is $c\ge1$ with $3^{c-1}\equiv-5\pmod{2^{g+2}}$, and then
$15+3^c=3\,(5+3^{c-1})$ is divisible by $2^{g+2}$. The walk from
$W_0=5$ with the one correction $3^c$ goes to $W_1=(15+3^c)/2$,
which is divisible by $2^{g+1}$, and then takes at least $g+1$ free
edges. Its length is at least $g+2$, with one paid edge. For
$c=12$: $15+3^{12}=531456=2^{10}\cdot519$. ∎
