---
name: theory/models_computation/tao_power_rate/L15027_delay_moments_at_four
desc: |
  The deficit and the weighted changes at four test the same
  time moments on the heads, order by order.
tags: []
sources: []
id: L15027
statement: |
  Let H_n=sum_(T^n x=4) 1/x on positive shortcut starts and
  k=ln(4/3)/2. Take either P all starts or P the basin V of 1.
  Put L=k d(P). Let t be time to 1 with infinity on misses.
  For every p>0 finiteness of the reciprocal p-th time moment
  on heads in P is equivalent to finiteness of
  sum_(n>=1) n^(p-1)(L-H_n)_+, and to L=k d(V) together with
  sum_(n>=1) n^p |H_(n+1)-H_n| finite. The heads are the fixed
  points prime to three of the label in L14130. A one-sided
  bound (L-H_n)_+=O(n^(-p)) bounds the tail variation at that
  rate and gives t(x)=O(x^(1/p)) on P. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14183]
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15027_delay_moments_at_four

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15027_delay_moments_at_four/_proof|_proof]]: Split at the first tilted minimum. The error stays near the
date of the remaining visit. Average on a short final window.

***

**The tail of the remaining time after landing controls the
reciprocal deficit at four.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ and first time $t$ to $1$.
Write $V=\{t<\infty\}$ and $P=V$ or all positive integers.
Put $\kappa=\frac12\ln(4/3)$, $L=\kappa d(P)$,
$H_n=\sum_{T^nx=4}1/x$, $\Delta_n=H_{n+1}-H_n$.
Use the label of L14130, the site minimizing $2^{j/16}T^jx$
with earliest ties. For each head $z$ let $a_z$ be $\kappa$
times its limiting probability as a label. Write
$$
 B_P(n)=\sum_{z\in P,\ z\text{ a head},\ t(z)>n}a_z .
$$
For each $p>0$ the three finiteness criteria in the statement
are equivalent. More precisely the same inverse power bound
holds for $B_P(n)$, $(L-H_n)_+$ and
$L-\kappa d(V)+\sum_{j\ge n}|\Delta_j|$ if it holds for one.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/four|Freund, FOUR and LATE]] gives the target and a
weighted deficit for one delay. L14183 supplies the limit and
unweighted variation. The estimates here also compare truncated
moments with no exponent loss. They do not give a positive
power rate.

## How to verify

See `arrival_head_rows`, `arrival_delay_tail` and
`arrival_deficit_rate` in `paper/parts/p01_one_random_start/arrival_time.tex`.
Check both the shift by two and the contribution at infinity.
