---
name: theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments
desc: |
  Count visits below a given height on any segment of distinct
  shortcut states. The entropy bound has constant ten at every
  height. A smaller exponent comes with an ineffective constant.
tags: []
sources: []
id: L14150
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on the positive integers. Put
  lambda=log_3 2, eta=1+lambda log_2 lambda
  +(1-lambda)log_2(1-lambda) and
  s_0=(12/13)log_2(2307770049/625000000)-(24/13)log_3(41/25).
  For every integer N>=0 and every positive integer x with
  x_i=T^i x pairwise distinct for 0<=i<=N, put
  A(X)=#{0<=i<=N : x_i<=X}. For all real X>=1,
  A(X)<=10 X^(1-eta), and max_(0<=i<=N) x_i is at least
  ((N+1)/10)^(1/(1-eta)). For every positive integer x with
  unbounded orbit, sum_(t>=0) 1/(T^t x)<=10/eta<200.
  Using the finite-place rational Subspace Theorem, for every
  real s>s_0 there is C_s>0 such that A(X)<=C_s X^s for
  every such segment and every real X>=1. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:58:39Z
updated: 2026-12-20T04:58:39Z
---

# theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_proof|_proof]]: Starts with enough steps left have distinct images. Short
words give explicit constants and longer iterates give the
smaller exponents.

***

**A segment of distinct states visits $[1,X]$ at most
$10X^{1-\eta}$ times, regardless of its length.**

## Statement

On positive integers use $T(2u)=u$, $T(2u+1)=3u+2$. Put
$$
 \begin{gathered}
 \lambda=\log_3 2,\qquad
 \eta=1+\lambda\log_2\lambda+(1-\lambda)\log_2(1-\lambda),\\
 s_0=\frac{12}{13}\log_2\frac{2307770049}{625000000}
     -\frac{24}{13}\log_3\frac{41}{25}.
 \end{gathered}
$$
For every integer $N\ge0$ and positive integer $x$ such that the
states $x_i=T^ix$ for $0\le i\le N$ are distinct, we have
$$
 A(X)=\#\{0\le i\le N:x_i\le X\}\le10X^{1-\eta}
 \quad(X\ge1),\qquad
 \max_{0\le i\le N}x_i\ge
       \left(\frac{N+1}{10}\right)^{1/(1-\eta)} .
$$
For every positive integer $x$ with unbounded orbit,
$$
                   \sum_{t\ge0}\frac1{T^tx}\le\frac{10}{\eta}<200 .
$$
Using the finite-place rational Subspace Theorem, for every real
$s>s_0$ there is a constant $C_s>0$ such that $A(X)\le C_s X^s$
for all these segments and all real $X\ge1$.

## What it says

The bound with constant ten applies even to a segment that later
enters a cycle. The maximum grows at least as a fixed superlinear
power of the number of distinct states.

## What it does not give

The proof gives no effective constant for $s_0<s<1-\eta$.
It leaves open the bound at $s_0$ and the existence of escape.

## What was on file and what is new

The occupation bounds in the ledger include L980 for divergent
orbits and L13799 for the range $s>s_0$ on finite segments.
Here the explicit entropy bound also covers every finite segment
of distinct states, with no condition on the next step.

## Standing

Proved, tier 0. The accompanying paper states Theorem G(1) in
`paper/parts/front_matter/introduction.tex` at
`theorem_g_orbits_that_do_not_repeat`. The
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_proof|proof]]
derives the explicit bounds by counting parity words and the
smaller exponents by counting images.

**Dependency roles.** The paper proves the parity bijection and
the moment estimate directly. For the image estimate it uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem of Schmidt and Schlickewei]]
over $\mathbb Q$ at $\infty,2,3$ in fixed dimensions. The library
has checked the statement. The earlier occupation claims supply
context only.

## How to verify

Check the last $k$ starts separately in the dyadic recursion.
For the moment bound run `nice -n 19 python3 -I -B paper/checks/moment.py`
from the repository root. It checks all $2^{21}$ integer inequalities
in `sparse_values_integer_test`. Check the passage from the moment
to distinct images and the uniform choice of the iteration time in
`paper/parts/p05_non_reaching_orbits/sparse_values.tex`.

## Roadmap

The explicit and asymptotic occupation bounds are proved.
