---
name: theory/models_computation/tao_power_rate/L15085_where_the_mean_shift_occurs/_proof
desc: |
  Differentiate the comparison for a marked position
  at twice its depth. Then use the central expansion
  near the root and the projected law farther away.
tags: []
sources: []
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15085_where_the_mean_shift_occurs/_proof

***

For [[theory/models_computation/tao_power_rate/L15085_where_the_mean_shift_occurs/_index|L15085]]
## Far from the root

For a single bit at position $t$ use L15083 projected
at cut $t-1$, enlarging constants for bounded $t$.
The reference mass for a one is $x$, so the signed
ratio expansion in that proof gives
$$
 R_t-x=-\frac{x(1-x)P'_y(x)}{(H-1)P_y(x)}
              +O(E(t)+H^{-2}).
$$
This gives (1).

## Limits for a fixed position

Put $L_z(u)=F_0(z)+(u-p)F_1(z)$. For a full legal prefix
$w$ of length $t$ with $a$ ones, let $z_w$ be the endpoint
and $W_w(u)=(3u)^a(1-u)^{t-a}$. Write
$$
 A_t(u)=\frac{\sum_{w:B_t=1}W_w(u)L_{z_w}(u)}{L_y(u)}-u.
$$
By the uniform convergence of full and pruned level
masses in L15076 the limit defining $b_t$ is $A_t(p)$.
On nonunits $F_0,F_1$ vanish. A multiple of three cannot
lead to a unit endpoint.

Both $A_t(p)$ and $A_t'(p)$ are $O(E(t))$. To prove this,
replace $L_{z_w}$ and $L_y$ by finite full normalized
mass polynomials of depths $t$ and $2t$, respectively.
By L15076 the error in value and derivative at $p$ is
$O(E(t))$. The weights sum to a bounded amount and their
derivatives cost a factor $O(t)$. In this experiment of
depth $2t$ compare the prefix through $t-1$ followed by
fresh trials, retaining $B_t,M_{2t}$. The unconditioned
comparison of L15083 has summed absolute error $O(E(t))$,
including overflow. Indeed the reference overflow has
this bound by the independent trials argument, and
the total masses differ by $O(E(t))$ by L15076, so
subtracting retained masses suffices. At fixed count $j$
both contributions have the same $u$ factor
$u^j(1-u)^{2t-j}$. Thus the derivative at $p$ multiplies
their difference by $(j-2tp)/(pq)$ and the error remains
$O(E(t))$. The denominators are uniformly positive.
In the comparison quotient the bit has probability $u$
identically, proving the assertion by the quotient rule.

## Near the root

For $t\le H^{1/10}$ the conditional mass of a prefix is
$$
 W_w(p)\frac{b_{H-t,j-a}(p)}{b_{H,j}(p)}
           \frac{D_{H-t,j-a}(z_w)}{D_{H,j}(y)}
$$
with the binomial masses and layer notation of L15077.
The first two factors together are $W_w(x)(1+O(t^2/H))$
by the factorial ratios. The numerator of the last ratio
is $L_{z_w}(x)+O((t+\ln^2 H)/H)$ by L15077, taking the
outer window smaller. Indeed $(j-a)/(H-t)=x+O(t/H)$,
and a nonunit has zero mass on this central count.
Apply the same expansion to the denominator.
For $u$ between $x$ and $p$,
$W_w(u)\ll W_w(p)$ by $t|x-p|=o(1)$. Differentiating
twice thus gives $A_t''(u)=O(t^2)$ uniformly. Hence
$$
 R_t-x=b_t(y)+O(E(t)|x-p|+t^2 H^{-1}\ln^2 H).
$$
Sum for $t\le H^{1/10}$. On the remaining range use
(1) and $b_t=O(E(t))$. This proves (2). Since the
differences $R_t-x$ sum to zero, letting $H$ increase
proves $\sum b_t=h$. Partial sums give the mean assertion.

## A one-trit test

Mix roots by $F_0\,d\lambda$. The inverse bits in the
infinite law are then independent trials of bias $p$
and the root is their infinite offset. On a prefix
the change of variables from $y$ to $z_w$ contributes
$3^{-a}$, canceling $3^a$ in the weights. The remaining
density is $F_0$ of mass one. The first one at position
$S$ fixes the root modulo three as $(-1)^S$.
For $S<t$ the bit at $t$ is independent of this trit.
Given $S\ge t$ the trit specified in (3) has probability
$1/(1+q)$, and is certain when $B_t=1$. The conditional
centered expectation is $p(1-1/(1+q))=3/28$ on these
paths of mass $q^{t-1}$, as required.
