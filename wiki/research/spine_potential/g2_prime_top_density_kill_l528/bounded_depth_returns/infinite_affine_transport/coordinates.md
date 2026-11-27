---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/coordinates
title: "Shifted debt, valuation ties and real completion"
desc: "Exact normalized affine identities and their scope; divisibility, real reserves and empirical debt frequencies do not select a paid ordinary output."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T04:07:32Z
---

# Shifted debt, valuation ties and real completion

***

These identities organize the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/_index|ordinary transport construction]].
They are author-recorded algebra, not a source-selection theorem.

For one actual pair use shifted values $X=x+1,Y=y+1$ and
$Y=AX+\beta$, where $\beta=B+1-A$ if $y=Ax+B$.
Assume the fixed initial gauge $A_0$ is a rational 2-adic unit. Then
$A=A_0 3^{q_y-q_x}$ is a 2-adic unit at every clock.
Put $\kappa=v_2(A-1)$, with $v_2(0)=\infty$.
When $A=3^k\ne1$, the elementary lifting formulas give
$\kappa=1$ for odd $k$, and $\kappa=2+v_2(k)$ for nonzero even $k$,
including negative $k$ after multiplying by its odd denominator.
For completeness, odd positive powers of 3 are $3\pmod4$; for even
$k=2h$, factor $9^h-1$. An odd multiplier of the exponent preserves
its valuation, and each doubling adds one because $9^h+1=2\pmod8$.
Starting with $v_2(9-1)=3$ gives the stated formula.

## Agreement, caps and ties

Since $A-1$ is even and $X$ integral, parities agree exactly when
$v_2(\beta)\ge1$. On a common odd step,
$\beta'=3\beta/2$; on a common even step,
$\beta'=(\beta+1-A)/2$. If $A\ne1$, the latter gives

$$
v_2(\beta)>\kappa\ \Longrightarrow\quad
v_2(\beta')=\kappa-1,
\qquad
v_2(\beta)=\kappa\ \Longrightarrow\quad
v_2(\beta')\ge\kappa.
$$

Below $\kappa$ the valuation decreases by one. The equal-valuation
case is a carry, not permission to apply the unequal-valuation minimum
formula. At mismatching bits the exact updates are

$$
(e,\delta)=(0,1):\quad A'=3A,\quad
\beta'=3(\beta-A)/2,
$$

$$
(e,\delta)=(1,0):\quad A'=A/3,\quad
\beta'=(\beta+1)/2.
$$

For unequal ordinary values, the number of consecutive agreements is
$r=v_2(y-x)$. A common branch multiplies their nonzero difference by
$3^e/2$, so exactly one binary factor is spent at each step until a
parity mismatch occurs. Since
$y-x=(A-1)X+\beta$, with $d_x=v_2(X)$, it follows that

$$
r=\min\{\kappa+d_x,v_2(\beta)\}
\quad\text{if these two valuations are unequal}.
$$

At equality, cancellation can increase $r$ and must be kept explicitly.
At $A=1$ the formula reduces to $r=v_2(B)$.
Ordinary integrality also gives $r\le\log_2|y-x|$; initially a
proper paid pair has $r<\log_2 n$.

For depths, since $A$ is a unit,

$$
d_y=\min\{d_x,v_2(\beta)\}
\quad\text{unless }v_2(\beta)=d_x.
$$

At equality $d_y>d_x$. This tie gives a $(0,1)$ disagreement after
the next $d_x$ common odd steps, not necessarily at the current clock.
Different clocks in that run can refer to the same later disagreement.
If all eventual tie excesses $d_y-d_x$ are at most a fixed $C$, then
$d_y\le d_x+C$, and
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 transfers H2]].
No bound on those excesses is supplied by the valuation identities.

## One rational sequence and two completions

In gauge $A_0=1$, define

$$
S_x(t)=\sum_{s<t,\ e_s=1}\frac1{3P_x(s)},\qquad
H_x(t)=n+1+\sum_{s<t,\ e_s=0}\frac1{P_x(s)}.
$$

The exact branch products give
$x_t=P_x(t)(n+S_x(t))$ and $X_t=P_x(t)H_x(t)$.
For the output define the analogous quantities. Then

$$
\Delta(t)=(m-n)+S_y(t)-S_x(t)\in\mathbb Z[1/3],
\quad B_t=P_y(t)\Delta(t),
\quad v_2(B_t)=v_2(\Delta(t))-t,
$$

and $\beta_t=P_y(t)(H_y(t)-H_x(t))$. The formulas hold with infinite
valuation when the relevant difference is zero. For ordinary starting
integers, $S_x(t)\to-n$ and $S_y(t)\to-m$ in the 2-adic topology:
$n+S_x(t)=2^t x_t/3^{q_x(t)}$ has valuation at least $t$.
Hence $\Delta(t)\to0$ 2-adically. A real limit of the same sequence
is a different obligation. If both shifted real sums converge and
$P_x,P_y\to\infty$, its real limit equals
$H_y(\infty)-H_x(\infty)$, since
$H_x(t)-(n+S_x(t))=1/P_x(t)$.

Conditionally on $H_x(\infty)<\infty$, positivity of the output
deposits gives

$$
y_t+1\ge\frac{m+1}{H_x(\infty)}
       3^{q_y(t)-q_x(t)}(x_t+1).
$$

This is a real comparison conditional on completion, not a modular
selection rule. The divergence consumer
[[theory/g2_divergence/L9383_sublinear_odd_count_loss/_index|L9383 uses a different argument needing no reciprocal-completion premise]].

## Finite banks and empirical scope

For a fixed finite paid set $S$, if every horizon has some member
satisfying a common prefix-monotone condition, one member satisfies
that condition at all horizons. Otherwise each member would have a
finite first failure and their maximum would empty the bank. The set
must be fixed before increasing the horizon; independently chosen
positive cylinder lifts do not meet this premise.

Geometric-looking debt frequencies on selected finite samples do not
prove a universal negative drift law or control the best member of a
paid bank. For any length-$L$ prescribed input prefix lifted to
$n\ge2^L$, the output $m=2^L-1$ has $L$ initial odd steps and
$q_y(t)\ge q_x(t)$ through that horizon. When $n>m$, it is paid in
numerical order. The input or output changes with $L$, so this observation
also gives no fixed-output infinite supplier. Exact counters and the
retained finite bank tests replace probabilistic extrapolation here.
