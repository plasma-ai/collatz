---
name: theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/evidence
desc: |
  Exact checks of gap words, their binary classes and costs,
  and shifted differences for finite laws of odd starts.
tags: []
sources: []
created: 2026-12-22T23:08:26Z
updated: 2026-12-22T23:10:10Z
---

# theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/evidence

[[theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/_index|..]]

[[theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. The checks
use integer and rational arithmetic and need no data files.

For [[theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/_proof|the class calculation and (3)]]
enumerate every gap word of total $1\le s\le12$ in full mode,
through $s=8$ in quick mode. These are the compositions of $s$,
giving 4095 and 255 words respectively. For the $s$ shortcut
bits with affine numerator $3^q b+\rho$, solve
$$
 3^q b+\rho\equiv 2^s\pmod{2^{s+1}} .
$$
At the least source and its next two lifts, replay the odd
returns and check all gaps. At half the spacing check that
the first $s$ bits agree but the terminal site is even.
Compute $B_q(b)/c$ from the whole word and compare it with
the product stopped at one, retaining the endpoint factor
when the path has yet to arrive. Check the bounds on the
product underlying (4) up to $\min(q,\tau)$. At depth three
check $B_3(1)/c=1$ and $B_3(3)/c=4/9$.

For a separate check of (2) give the odd starts below $H$
weights $c_H/b^2$ summing to one. Use $H=128$ and $1\le q\le8$
in full mode, $H=32$ and $1\le q\le4$ in quick mode. Compute
likelihood moments by grouping starts with the same word.
At $v=1$ compare with the sum using each start's own mass
inside the power, checking that the difference lies in
$[0,c_H3^{-q}]$. For $u=1,2$ and $k=1,2,3$ compare the
shifted difference with the direct average over starts of
$t((1-t)/u)^k$, where $t=(Q_q(w)4^{s_q-2q})^u$ uses the
finite word law.

The integer powers test the algebra exactly. These checks
do not evaluate the infinite law, test the small-$u$ limit
or decide which starts eventually reach one.
