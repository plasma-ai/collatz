---
name: theory/g2_divergence/L13553_linear_floor_above_critical_density/_proof
desc: |
  Proof that a linear floor for the even steps with a constant above
  1 - log_3 2 leaves no divergent orbit, finitely many cycles and a
  linear time to enter a cycle, and that the same floor for positive
  rationals fails above that constant: the logarithmic step identity,
  the descent below a fixed size, the cycles, and the periodic
  rationals of the words 1^K 0^(N-K).
tags: []
sources: []
created: 2026-12-03T06:29:02Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13553_linear_floor_above_critical_density/_proof

***

This is the author-recorded proof of [the claim](_index.md). It is
complete on this page and uses no other claim.

## 1. Conventions and the step identity

$T$ is the shortcut map, $T(x)=x/2$ at even $x$ and $(3x+1)/2$ at odd
$x$; $E_t(n)$ is the number of even terms among
$n,T(n),\dots,T^{t-1}(n)$; $b(n)$ is the bit length of $n$;
$\alpha=\log_23$ and $c_0=1-1/\alpha$. For a start $n\ge1$ put
$y_j=T^j(n)+1\ge2$. An odd step takes $y$ to $\tfrac32y$ and an even
step takes $y$ to $\tfrac12(y+1)$. So for every $t\ge0$

$$
\log_2y_t=\log_2y_0+(\alpha-1)\,(t-E_t)-E_t
+\sum_{\substack{j<t\\T^j(n)\text{ even}}}\log_2\Bigl(1+\frac1{y_j}\Bigr).\tag{1}
$$

**(LF$_c$)**, for a real $c>0$: there is $B\ge0$ with
$E_t(n)\ge ct-B\,(1+b(n))$ for every $n\ge1$ and $t\ge0$.

Throughout Sections 2 to 4, (LF$_c$) holds with one $c>c_0$ and one
$B$. Then $\alpha c>\alpha-1$. Fix $Y_0\ge2$ so large that
$\varepsilon=\log_2(1+1/Y_0)$ has

$$
\kappa:=(\alpha-\varepsilon)\,c-(\alpha-1)>0 .
$$

## 2. Descent below $Y_0$

**Lemma 2.1.** *Let $n\ge1$ and $t\ge0$ be such that $y_j\ge Y_0$ for
every $j<t$. Then $t\le C_1\,(1+b(n))$ with $C_1=(1+\alpha B)/\kappa$.*

*Proof.* In (1) each term of the sum is at most $\varepsilon$, so

$$
\log_2y_t\le\log_2y_0+(\alpha-1)\,t-(\alpha-\varepsilon)\,E_t
\le\log_2y_0-\kappa\,t+(\alpha-\varepsilon)\,B\,(1+b(n)),
$$

by (LF$_c$). Since $y_t\ge2$ and $\log_2y_0\le b(n)$, this gives
$\kappa t\le b(n)+\alpha B(1+b(n))\le(1+\alpha B)(1+b(n))$.
$\qquad\blacksquare$

## 3. No divergent orbit, and the time to enter a cycle

**(a1).** Suppose $T^k(n)\to\infty$. Then there is $s$ with
$T^j(n)+1\ge Y_0$ for every $j\ge s$. Lemma 2.1 at the start
$n'=T^s(n)$ bounds every $t$ by $C_1(1+b(n'))$, which is absurd. So no
positive orbit diverges.

An orbit that does not tend to infinity returns below some bound
infinitely often, so it repeats a value and is eventually periodic.
Hence every positive orbit enters a cycle.

**(a3).** Let $P$ be the largest number of steps that a start
$m<Y_0$ takes to enter its cycle; it is finite, since there are
finitely many such starts. For $n\ge1$ let $t^*$ be the least $j$
with $y_j<Y_0$. It exists by (a1) or directly by Lemma 2.1, which
gives $t^*\le C_1(1+b(n))$. The start $T^{t^*}(n)<Y_0$ is in its
cycle after at most $P$ more steps. So the orbit of $n$ is in a cycle
from the time $t^*+P\le(C_1+P)(1+b(n))$ on.

## 4. Finitely many cycles

**(a2).** Let a positive cycle have $N$ elements, $K$ of them odd, and
let $x$ be one of them. At the times $t=jN$, $E_t(x)=j\,(N-K)$, so
(LF$_c$) gives $j(N-K)\ge cjN-B(1+b(x))$ for every $j\ge1$, hence
$N-K\ge cN$. This step does not use $c>c_0$. Applying $N-K\ge cN$ to
the cycle $\{1,2\}$ ($N=2$, $K=1$) gives $1\ge2c$, so (LF$_c$) forces
$c\le\tfrac12<1$. Dividing $N-K\ge cN$ by $1-c>0$ now yields

$$
N\ge\frac K{1-c}.\tag{2}
$$

The product of $T(z)/z$ over the cycle is 1, with factor $\tfrac12$ at
an even element and $\tfrac12(3+1/z)$ at an odd one. So
$2^N=3^K\prod_{z\ \mathrm{odd}}\bigl(1+\tfrac1{3z}\bigr)$ and, with
$x_1$ the least odd element,

$$
N=\alpha K+\sum_{z\ \mathrm{odd}}\log_2\Bigl(1+\frac1{3z}\Bigr)
\le\alpha K+K\log_2\Bigl(1+\frac1{3x_1}\Bigr).\tag{3}
$$

Put $\gamma=\tfrac1{1-c}-\alpha$, which is positive because
$c>c_0=1-1/\alpha$. By (2) and (3),
$\gamma\le\log_2\bigl(1+\tfrac1{3x_1}\bigr)$, that is

$$
x_1\le\frac1{3\,(2^{\gamma}-1)} .
$$

A cycle is determined by any of its elements, so there are at most
$\tfrac1{3(2^\gamma-1)}$ positive cycles.

## 5. The rationals

Let $\mathbb Z_{(2)}$ be the rationals with odd denominator. $T$
extends to $\mathbb Z_{(2)}$: $x$ is even when its numerator is, and
the two formulas are the same. For $x>0$ in $\mathbb Z_{(2)}$ let
$H(x)$ be the larger of its numerator and its denominator in lowest
terms.

**(b).** Let $K\ge1$ and $N>K$ be integers with $2^N>3^K$, and put

$$
D=2^N-3^K,\qquad x=\frac{3^K-2^K}{D}.
$$

Then $x>0$ and $D$ is odd. Next,
$x+1=\dfrac{2^K(2^{N-K}-1)}{D}$ has 2-adic valuation exactly $K$, so
the first $K$ steps from $x$ are odd and lead to
$\bigl(\tfrac32\bigr)^K(x+1)-1=\dfrac{2^{N-K}(3^K-2^K)}{D}$, whose
valuation is exactly $N-K$; so the next $N-K$ steps are even and lead
back to $x$. Hence $T^N(x)=x$ and $E_{jN}(x)=j\,(N-K)$ for every
$j\ge0$.

Now let $c>c_0$ and $B\ge0$. For integers $K\ge1$, put
$N=\lceil K\alpha\rceil$; since $\alpha=\log_23>1$ is irrational,
$N>K$ and $2^N>3^K$, while $(N-K)/N=1-K/N\to1-1/\alpha=c_0<c$ as
$K\to\infty$. Choose $K\ge1$ large enough that $(N-K)/N<c$. For the $x$ of this pair,
$E_{jN}(x)-c\,jN=-j\,(cN-(N-K))$ tends to $-\infty$ with $j$, while
$B(1+\log_2H(x))$ is fixed. So
$E_t(x)<ct-B\,(1+\log_2H(x))$ at $t=jN$ for every large $j$.
$\qquad\blacksquare$

## 6. What the proof uses

- Identity (1) and the hypothesis. Nothing else for (a1) and (a3).
- For (a2), the product of $T(z)/z$ over a cycle.
- For (b), only the two valuations.
- No bound for $P$ or $Y_0$ in terms of $c$ and $B$ is claimed beyond
  what is written: $Y_0$ is explicit in $c$, and $P$ is finite by (a1).
