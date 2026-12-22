---
name: theory/g2_divergence/L14042_ternary_displacements_at_short_clocks
desc: |
  A binomial count bounds the ternary input displacements allowing
  an extra d odd steps at a short lag, uniformly over target dates.
  A first crossing gives a necessary logarithmic delay for coverage.
  The threshold for displacement zero detects escape.
tags: []
sources: []
id: L14042
statement: |
  On the positive shortcut T let J_s count odd departures.
  For d>=1 integral, real F>=1, D real, form E_d(F,D) modulo 3^d.
  Include 2^t m whenever t,J,s>=0 are integers, y,b are positive
  integers, m is any integer including zero, 2^t y<=F 3^J,
  T^s b=y+3^J m, J_s(b)=J+d and s-t<=D.
  Write M=floor(D)+floor(log_2 F). For d<=M<2d its size is
  at most 2 binom(M,d)/(2d/M-1). For M<d it is empty.
  Let g(v)=v log_2 v-(v-1)log_2(v-1), theta=log_2 3,
  g(v_*)=theta with 1<v_*<2, and lambda=g'(v_*).
  For x>=0, M<=v_* d+3 log_2(d+1)/(2 lambda)-x implies
  |E_d(F,D)|/3^d=O((1+x)2^(-lambda x)) with absolute constant.
  With D=floor(theta d), the least F admitting
  zero, multiplied by 2^D/3^d, increases weakly to
  F_* = min_b lim_s 2^s T^s b/3^(J_s(b)), finite iff escape exists.
  For any fixed F the natural density of d admitting zero is
  log_2(F/F_*) clipped to [0,1], or zero when F_* is infinite.
  Restricting y,J to T^t a,J_t(a) for one fixed escaping a
  instead gives only finitely many such d.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13889]
created: 2026-12-17T08:05:20Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14042_ternary_displacements_at_short_clocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14042_ternary_displacements_at_short_clocks/_proof|_proof]]: Reverse the common suffix at the original target and retain the input displacement. The zero class has an exact minimum over starting values.

***

Let $T$ be the shortcut on positive integers and $J_s(b)$ the number
of odd departures in its first $s$ steps from $b$. Write
$\theta=\log_2 3$ and $C_s(b)=2^sT^s b/3^{J_s(b)}$.

## Short clocks

For $d\ge1$ integral, $F\ge1$ real and $D$ real, define
$E_d(F,D)\subset\mathbb Z/3^d\mathbb Z$ by taking the union of
$2^t m\bmod 3^d$ over all solutions of
$$
 2^t y\le F3^J,\qquad T^s b=y+3^Jm,\qquad
 J_s(b)=J+d,\qquad s-t\le D.
$$
Here $y,b$ are positive integers, $s,t,J$ are nonnegative integers
and $m$ is an arbitrary integer, including zero.

For $M=\lfloor D\rfloor+\lfloor\log_2 F\rfloor<d$ the union is empty.
For $d\le M<2d$,
$$
 \#E_d(F,D)\le \frac{2}{2d/M-1}\binom Md .
$$
In particular for fixed $F$ and $D=\theta d+O(\log d)$ the proportion
of possible displacements is at most
$$
 2^{-(\theta-g(\theta))d+O(\log d)},\qquad
 g(v)=v\log_2 v-(v-1)\log_2(v-1).
$$
Let $v_*\in(1,2)$ solve $g(v_*)=\theta$ and put $\lambda=g'(v_*)$.
For every $x\ge0$,
$$
 M\le v_*d+\frac{3\log_2(d+1)}{2\lambda}-x
 \quad\Longrightarrow\quad
 \frac{\#E_d(F,D)}{3^d}\ll (1+x)2^{-\lambda x}.
$$
The constant is absolute. The parameters $F,D$ may vary with $d$
and are fixed within each union. Thus reaching any fraction
$\eta>0$ requires
$$
 M\ge v_*d+\frac{3\log_2(d+1)}{2\lambda}-O_\eta(1).
$$
At $M=v_*d+O(1)$ the proportion is $O(\log(d+1)/d^{3/2})$.
This necessary bound gives no matching upper bound on the time
required for coverage.

The scaling represents the input displacement. For $y=T^t a$ and
$J=J_t(a)$, any positive $a+2^t m$ has the same first $t$ parities
and reaches $y+3^J m$. A fixed escaping $a$ admits a common $F$ for
all $t$ by [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]].

## The zero class

Now set $D=\lfloor\theta d\rfloor$. Put $\tau_d(b)=\min\{s:J_s(b)=d\}$.
If $M_d$ is the least $F$ admitting the zero residue in the full union,
then
$$
 2^D M_d/3^d=\min_{b\ge1}C_{\max(D,\tau_d(b))}(b)
 \ \uparrow\ F_*:=\min_{b\ge1} C_\infty(b),
 \qquad C_\infty(b)=\lim_s C_s(b).
$$
These limits allow infinity. The limit $F_*$ is finite exactly when
some positive integer escapes. For each fixed real $F\ge1$ the
natural density of $d$ with
$0\in E_d(F,\lfloor\theta d\rfloor)$ is zero for $F_*=\infty$ and
otherwise equals $\min(1,\max(0,\log_2(F/F_*)))$.

Fixing an escaping $a$ and using only
$y=T^t a$, $J=J_t(a)$ allows zero at just finitely many depths.
A minimizer of $C_\infty$ within its meeting component allows none.

## Roadmap

The count leaves open whether $F_*=\infty$. It does not exclude
an additional cycle.

[Proof](_proof.md)
