---
name: theory/g0_cycles/L13552_low_head_return_count/_proof
desc: |
  Proof of the bound on the odd elements of a cycle whose next run
  starts low: the identity of one run, Theorem 3 of Bugeaud and Laurent
  at the prime 3 with the check of its hypotheses, the sum over the low
  heads with the count of L13496 (a), and the threshold from which the
  count is below K^(24/25).
tags: []
sources: []
created: 2026-12-03T05:50:30Z
updated: 2026-12-03T05:50:30Z
---

# theory/g0_cycles/L13552_low_head_return_count/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses
Theorem 3 of Bugeaud and Laurent (1996) as published and clause (a) of
L13496 as its card states it. Every other step is proved here.

## 1. Conventions and two elementary facts

$T$ is the shortcut map on the positive integers, $T(x)=x/2$ at even
$x$ and $(3x+1)/2$ at odd $x$, and $\ln$ is the natural logarithm. Fix
a nontrivial positive cycle of $T$, with $n$ elements in one least
period, $K$ of them odd. A *run* is a maximal block of consecutive odd
elements in cyclic order, its *head* is its first element and its
*depth* is its number of elements. A run is followed by its *gap*,
the $g\ge1$ even elements before the next head.

**(E1) The cycle does not contain 1.** The orbit of 1 is the trivial
cycle $\{1,2\}$.

**(E2) $n<2K$.** The product of $T(x)/x$ over the elements of the cycle
is 1. The factor is $\tfrac12$ at an even element and
$\tfrac12(3+1/x)$ at an odd one, so

$$
2^n=\prod_{x\ \mathrm{odd}}\Bigl(3+\frac1x\Bigr)<4^K .
$$

So the cycle has $n-K\le K-1$ even elements, and every gap has
$g+1\le K$.

## 2. One run

Let a run have head $x$, depth $d$ and gap $g$, and let $y$ be the next
head. Write $x+1=2^da$ with $a$ a positive integer. An odd step sends
$u$ to $\tfrac32(u+1)-1$, so after the $d$ odd steps the value is
$3^da-1$. It is the first even element after the run, so $a$ is odd.
The $g$ even steps halve it to $y$:

$$
3^d a=2^g y+1 .\tag{1}
$$

So $3^d$ divides $2^gy+1$, and

$$
d\le v_3(2^gy+1).\tag{2}
$$

Since $d\ge1$, (1) shows that 3 does not divide $y$. By (E1), $y\ne1$;
and $y$ is odd. So $y\ge5$.

## 3. The imported theorem at the prime 3

[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Theorem 3 of Bugeaud and Laurent]],
in the notation of the library's page: $p$ is a prime, $v$ the $p$-adic
valuation with $v(p)=1$, $\alpha_1,\alpha_2$ are multiplicatively
independent algebraic numbers that are $p$-adic units, $b_1,b_2$ are
positive integers, $f$ is the residue degree of
$\mathbb Q_p(\alpha_1,\alpha_2)$,
$D=[\mathbb Q(\alpha_1,\alpha_2):\mathbb Q]/f$, $g_0$ is the least
positive integer for which $\alpha_1^{g_0}$ and $\alpha_2^{g_0}$ are
principal units, $\log A_i\ge\max\{h(\alpha_i),(\log p)/D\}$ with $h$
the absolute logarithmic height, and
$b'=b_1/(D\log A_2)+b_2/(D\log A_1)$. Then

$$
v\bigl(\alpha_1^{b_1}-\alpha_2^{b_2}\bigr)\le
\frac{24\,p\,g_0}{(p-1)(\log p)^4}\,D^4
\Bigl(\max\Bigl\{\log b'+\log\log p+0.4,\ \frac{10\log p}{D},\ 10\Bigr\}\Bigr)^2
\log A_1\log A_2 .
$$

(The page writes $g$ for $g_0$; here $g$ is the gap.)

**The application.** Take $p=3$, $\alpha_1=2$, $b_1=g$,
$\alpha_2=-1/y$, $b_2=1$, with $g$ and $y$ as in Section 2. Then

$$
\alpha_1^{b_1}-\alpha_2^{b_2}=2^g+\frac1y=\frac{2^gy+1}{y},\qquad
v\bigl(\alpha_1^{b_1}-\alpha_2^{b_2}\bigr)=v_3(2^gy+1),
$$

because 3 does not divide $y$.

**The hypotheses.**

- *Units.* 2 and $-1/y$ are 3-adic units, since $3\nmid y$.
- *Independence.* If $2^u(-1/y)^w=1$ with integers $u,w$, then
  $y^w=\pm2^u$; as $y$ is odd and $y\ge5$, $w=0$ and then $u=0$.
- *Exponents.* $b_1=g\ge1$ and $b_2=1$.
- *The field.* Both numbers are rational, so the field is $\mathbb Q$,
  its completion is $\mathbb Q_3$, $f=1$ and $D=1$.
- *Principal units.* $2\not\equiv1\pmod3$ and $2^2\equiv1$; and
  $(-1/y)^2\equiv1\pmod3$. So $g_0=2$.
- *Heights.* $h(2)=\ln2<\ln3$, so $\log A_1=\ln3$ is allowed.
  $h(-1/y)=\ln y\ge\ln5>\ln3$, so $\log A_2=\ln y$ is allowed.

**The bound.** With these values
$b'=g/\ln y+1/\ln3<(g+1)/\ln3$, so
$\log b'+\log\log3+0.4<\ln(g+1)+\tfrac25\le\ln K+\tfrac25$ by (E2);
the other two terms of the maximum are $10\ln3$ and 10. The factor in
front is $\tfrac{24\cdot3\cdot2}{2(\ln3)^4}\cdot\ln3\cdot\ln y$. With

$$
c=\frac{72}{(\ln3)^3},\qquad L(K)=\max\bigl\{\ln K+\tfrac25,\ 10\ln3\bigr\},
$$

the theorem and (2) give

$$
d\le v_3(2^gy+1)\le c\,L(K)^2\ln y .\tag{3}
$$

This is claim (a).

## 4. The sum over the low heads

For a real $Y\ge1$, $N(Y)$ is the number of odd elements $u$ of the
cycle such that the head of the run after the run of $u$ is at most
$Y$. The $d$ elements of a run all have the same next head. Every head
is the next head of exactly one run, the run before it. So

$$
N(Y)=\sum_{\text{heads }y\le Y}d(y),
$$

where $d(y)$ is the depth of the run that comes into $y$.

[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (a)]]:
the number of points of all nontrivial cycles in $[1,V]$ is at most
$10\,V^{19/20}$, for every real $V\ge1$. The heads $y\le Y$ of this
cycle are distinct points of one nontrivial cycle, so there are at
most $10\,Y^{19/20}$ of them. By (3) each has
$d(y)\le c\,L(K)^2\ln y\le c\,L(K)^2\ln Y$. Hence

$$
N(Y)\le10\,c\,Y^{19/20}L(K)^2\ln Y\qquad(Y\ge1).\tag{4}
$$

For $Y<5$ there is no head and both sides are consistent, since
$\ln Y\ge0$. This is claim (b).

## 5. The threshold

Let $K\ge2^{4400}$ and $t=\ln K$, so $t\ge t_0=4400\ln2>3049$. Then
$t+\tfrac25>10\ln3$, so $L(K)=t+\tfrac25$, and (4) at $Y=K$ reads

$$
N(K)\le10\,c\,\bigl(t+\tfrac25\bigr)^2\,t\;K^{19/20}.
$$

Put $\phi(t)=\tfrac t{100}-\ln(10c)-2\ln(t+\tfrac25)-\ln t$. Then
$\phi'(t)=\tfrac1{100}-\tfrac2{t+2/5}-\tfrac1t$ increases with $t$ and
is positive at $t=300$, so $\phi$ increases on $t\ge300$; and
$\phi(t_0)>0$ (the evidence computes $\phi(t_0)>0.13$ in ball
arithmetic). So $10\,c\,(t+\tfrac25)^2t<K^{1/100}$ and

$$
N(K)<K^{19/20+1/100}=K^{24/25}.
$$

This is claim (c). At $K=2^{4300}$ the inequality
$10\,c\,(t+\tfrac25)^2t<K^{1/100}$ fails, so the threshold is close to
what this argument gives.

## 6. What the proof uses

- Theorem 3 of Bugeaud and Laurent, once, in Section 3, at the prime 3
  for the pair $2,\,-1/y$ with exponents $g,1$. The library holds its
  statement at read status claims checked; its proof is not verified
  here.
- L13496 (a), once, in Section 4, as a bound on the number of distinct
  points of one nontrivial cycle up to $Y$. Its two sentences that use
  the verified range are not used.
- Nothing about the number of runs of the cycle.
