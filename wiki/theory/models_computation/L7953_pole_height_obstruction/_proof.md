---
name: theory/models_computation/L7953_pole_height_obstruction/_proof
desc: |
  Uniform native reset families and the complete denominator-penalty
  trichotomy for bounded-real rational poles.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T13:35:37Z
---

# theory/models_computation/L7953_pole_height_obstruction/_proof

***

Write $L=\log_2 3$. For a nonzero rational with odd denominator,
$v_2$ has its usual meaning. All estimates below have constants depending
only on the displayed fixed parameters, not on the odd integer $B$.

## A pole outside any finite list

For odd $n\ge1$ put $D=2^{n+1}+1$ and $q_n=-D/3$. The $q_n$
are distinct and none is an integer. Given a finite set $S$ as in the
statement, choose such an $n$ with $q_n\notin S$. For odd $B$ put

$$
x_B=\frac{2^{B+n+1}-D}{3},\qquad y_B=2^B-1.
$$

The numerator of $x_B$ is divisible by 3, and $x_B$ is odd and
positive for sufficiently large $B$. Its first shortcut step gives
$2^n(2^B-1)$, followed by exactly $n$ even steps to $y_B$. Moreover,

$$
v_2(x_B-q_n)=B+n+1,
\qquad \frac{y_B}{x_B}\longrightarrow\frac3{2^{n+1}}.
$$

For every fixed $p\in S$, the ultrametric valuation rule gives
$v_2(x_B-p)=v_2(q_n-p)$ for all sufficiently large $B$. At the terminal
point, $v_2(y_B+1)=B$, while $v_2(y_B-p)=v_2(-1-p)$ eventually for
each $p\ne-1$. Thus all initial tracked proximities remain bounded,
and precisely the terminal proximity to $-1$ grows. This proves both
finite-list assertions, including arbitrary fixed coefficients at the
other centers. The size term changes by a bounded amount.

## Penalty below and at one

For every positive integer $N$, $2^{v_2(N)}\le N$. Hence each term in
the defining supremum satisfies

$$
v_2(3^k x+b)-\beta kL
\le\log_2(x+M)+(1-\beta)kL.
$$

In particular $H_1(x)\le\log_2(x+M)$, and for $\beta>1$ the
supremum is finite (and is bounded below by its $k=0,b=1$ term).

Irrationality of $L$ implies that the fractional parts of $kL$ are dense
and revisit every open interval infinitely often. One elementary proof of
density is to use the pigeonhole principle to obtain arbitrarily small
nonzero rotation increments, whose multiples form arbitrarily fine nets;
the tail of an irrational rotation is a translate of the same dense orbit.
Consequently there are arbitrarily large $k$ and integers $s$ such that

$$
x<2^s/3^k<x+M.
$$

Take $b=2^s-3^k x$. This is an allowed positive numerator, and for
$k>0$ it is not divisible by 3. Its score equals

$$
(1-\beta)kL+\log_2(2^s/3^k).
$$

For $\beta<1$ these scores are unbounded. For $\beta=1$, choose the
ratios tending to $x+M$ from below by the same density assertion. The
scores approach $\log_2(x+M)$, proving equality. No finite cutoff in
$k$ is used to evaluate this supremum.

## Uniform bound above penalty one

Now fix $\beta>1$ and odd $n$ with $D>3M$. Put $h=B+n+1$. At
the initial point of the same native reset, for every $k\ge1$ and
allowed $b$ write

$$
3^k x_B+b=3^{k-1}2^h-A,\qquad
A=D3^{k-1}-b,\qquad 0<A\le D3^{k-1}.
$$

If $v_2(A)<h$, the valuation of the difference is $v_2(A)$, so its
score is at most

$$
\log_2(D/3)-(\beta-1)kL,
$$

which is bounded uniformly. If $v_2(A)>h$, the valuation of the
difference is $h$, while $2^{v_2(A)}\le A\le D3^{k-1}$ forces
$kL\ge h-O(1)$. The score is again bounded above uniformly.

If $v_2(A)=h$, the same lower bound on $kL$ holds. The general size
estimate instead gives

$$
v_2(3^k x_B+b)-\beta kL
\le \log_2(x_B+M)-(\beta-1)kL
\le (2-\beta)B+O(1).
$$

At $k=0$ there are only finitely many integer poles $-b$ with
$1\le b\le M$. None equals the nonintegral $q_n$, so the finite-pole
argument bounds those scores too. Taking the supremum over every $k,b$
therefore yields

$$
H_\beta(x_B)\le\max(0,2-\beta)B+O(1).
$$

The allowed terminal term $k=0,b=1$ gives $H_\beta(y_B)\ge B$.
Thus its increase is at least $\min(\beta-1,1)B-O(1)$. Multiplication
by any fixed $\alpha>0$ and addition of the bounded size change prove
the asserted unbounded potential increase over $n+1$ native steps.
