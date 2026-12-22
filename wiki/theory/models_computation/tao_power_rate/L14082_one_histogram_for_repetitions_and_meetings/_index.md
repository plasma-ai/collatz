---
name: theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings
desc: |
  A clipped power of the late endpoint masses gives one number
  for two decision tables. A power rate is equivalent to
  polynomial bounds for the positive witnesses.
tags: []
sources: []
id: L14082
statement: |
  Use the positive shortcut T. For integer b>0 sample x with
  weights proportional to 1/x on (2^b,3*2^b]. Let p_y be
  the probability of T^(5b)x=y, theta=log_2 3, g=1-theta/2,
  R=theta sqrt(floor(b/g))/(2g). For fixed rational q with
  .90679804<q<1 put f(u)=min(b^(1-q)u,u^q) and
  I=(2 pi)^((1-q)/2)/sqrt(q). Then W_b=sum_y f(R p_y)/(R I)
  tends to W=sum_C d_C^q over escaping components of density d_C.
  W is upper semicomputable. A single lower
  estimate within c_q Y^(-q) suffices to decide eventual repetition
  and arbitrary-date pairwise meetings through input Y. Conversely
  both decisions compute W. Constants are existential. A power
  upper bound on W_b-W is equivalent to a power bound on its
  absolute value and to polynomial time horizons in Y for
  all actual first repeats and meetings through input Y.
  Use the inputs of L13886, including the finite-place Subspace
  Theorem and integer checks. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13817, L13886]
created: 2026-12-17T21:45:58Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings/_proof|_proof]]: Use a smaller tilt to bound the discarded mass, then compare finite groups by concavity.

***

**The limit of one histogram statistic carries both
the repetition and the meeting tables. Its rate of approximation
measures the time needed to witness the positive entries.**

## One date

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Paths meet when they share a site at any two dates. This
partitions the integers into components $C$ of natural density
$d_C$. A component escapes when its paths never repeat.

For positive integer $b$ draw $x$ with weights proportional
to $1/x$ on $(2^b,3\cdot2^b]$. Put
$$
 \theta=\log_2 3,\quad g=1-\theta/2,\quad
 N=\lfloor b/g\rfloor,\quad R=\theta\sqrt N/(2g),\quad
 p_y=\Pr(T^{5b}x=y).
$$
For every fixed rational $0.90679804<q<1$ define
$$
 f_b(u)=\min(b^{1-q}u,u^q),\qquad
 I_q=(2\pi)^{(1-q)/2}/\sqrt q.
$$
Then
$$
 W_b=\frac1{R I_q}\sum_y f_b(Rp_y)
 \longrightarrow W=\sum_{C\ {\rm escaping}}d_C^q<\infty.        \tag{1}
$$
The limit is zero exactly when every input eventually repeats.
Additional cycles are allowed.

## Precision and time

For integer $Y\ge1$ consider the two tables of truth values
$$
 \begin{aligned}
 &\exists\,i<j:\ T^i x=T^j x && (1\le x\le Y),\\
 &\exists\,i,j:\ T^i x=T^j z && (1\le x,z\le Y).
 \end{aligned}
$$
Dates are nonnegative integers. The limit $W$ is upper
semicomputable. For some constant $c_q>0$ one rational
$w$ with $0\le W-w\le c_qY^{-q}$ suffices to compute both
tables. Conversely decisions for all inputs compute $W$ to
arbitrary accuracy. The constants are existential.

For each such $q$ the following conditions are equivalent.

1. $W_b-W\le C b^{-\delta}$ for some $C,\delta>0$.
2. $|W_b-W|\le C b^{-\delta}$ for some $C,\delta>0$.
3. There are constants $A,B>0$ such that every true entry
   in either table has witnesses with both dates at most
   $B Y^A$, for every $Y$.

Write $\alpha=0.90679804$. From condition 1 take
$A=q/\delta$ when $\delta<q-\alpha$, and any
$A>q/(q-\alpha)$ otherwise. From condition 3 with $A\ge1$
one can use any
$$
 0<\delta<\min\{(1-q)/2,(q-\alpha)/(2A)\}
$$
in condition 2. On the stated inputs alone,
$(W-W_b)_+\ll_r b^{r-q}$ for every $\alpha<r<q$.

These bounds concern dates as functions of the input value.
No algorithm running in polynomial time in the bit length is
asserted.

## Roadmap

The upper rate for $W_b-W$ remains open.

## Related arguments

The least-leaf construction of Plasma AI already encodes
both tables by summing the reciprocal of the least odd
multiple of three in each escaping component.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
decodes membership in an enumerable invariant set from its
density. For the summability of component powers compare the earlier
first-entry argument of Plasma AI based on
[[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_index|L13905]].
Here the observation uses only the masses
at one date for each $b$. It does not label the sites or test
their return times.
