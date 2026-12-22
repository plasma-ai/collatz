---
name: theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences
desc: |
  The squared l^2 norms have the same frequency means in the
  limit and as depth and averaging length grow together.
  Bounded frequencies detect the absence of extra cycles.
  One coefficient tests whether a given unit reaches one.
  The test gives no deadline.
tags: []
sources: []
id: L14171
statement: |
  Use positive shortcut T(2x)=x, T(2x+1)=3x+2 and the odd
  return Sx=(3x+1)/2^(v_2(3x+1)). For integers n>=0 set
  Q_n(x)=product_(0<=j<n) (1+1/(3 S^j x)). For real t and
  odd y>1 put m_n(t)(y)=sum_(x positive odd, S^n x=y)
  exp(-it ln Q_n(x))/x and d_n(t)=m_(n+1)(t)-m_n(t).
  Include all visits and multiples of three. The bases 1/Q_n(x)
  are positive and the series converge absolutely. The l^2 norms
  of d_n(t) over odd y>1 are finite and tend to D_2(t) locally
  uniformly in real t. For every real xi the two integrands below
  are integrable on [0,R] for every R>0 and every n. The limits
  exist with a common real value
  B(xi)=lim_(R->infinity) (1/R) integral_0^R exp(-it xi) D_2(t)^2 dt
  =lim_(n,R->infinity) (1/R) integral_0^R exp(-it xi) norm_2(d_n(t))^2 dt,
  with no restriction on relative growth. The set of xi with
  B(xi) nonzero is bounded iff the only positive T-cycle is 1,2.
  For each integer v>1 prime to six there is an integer b>=1
  such that u=4^b v+(4^b-1)/3 is coprime to 3v. For every such
  b put lambda_v=ln(u/v)-2b ln 2. Then uv B(lambda_v)<1/2 if
  v reaches one under T and uv B(lambda_v)>7/6 if v misses one.
  [map: odd returns of positive shortcut T]
status: proved
tier: 0
depends_on: [L14170]
created: 2026-12-22T05:57:18Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_proof|_proof]]: Pair starts at common endpoints. Truncate before the final
returns and bound the discarded mean square uniformly in
depth. Separate a coprime pair from its multiples and use
repeated laps to force unbounded frequencies on another cycle.

***

**One frequency of the limiting squared norm distinguishes a
visit to one from a miss for any prescribed unit above one.**

## Statement

On the positive integers take $T(2x)=x$, $T(2x+1)=3x+2$. For
positive odd $x$ let $Sx$ be the odd part of $3x+1$. Use the
sums over all visits from
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]].
For integers $n\ge0$, odd $y>1$ and real $t$ these are
$$
 \begin{aligned}
 Q_n(x)&=\prod_{j=0}^{n-1}\left(1+\frac1{3S^jx}\right),\\
 m_n(t)(y)&=\sum_{\substack{x\ge1\ \mathrm{odd}\\S^nx=y}}
                 \frac{e^{-\mathrm i t\ln Q_n(x)}}x,\qquad
 d_n(t)=m_{n+1}(t)-m_n(t).
 \end{aligned}
$$
Include multiples of three and repeated visits. The bases
$1/Q_n(x)$ are positive and the series converge absolutely.
The norms $\|d_n(t)\|_2$ with counting measure on odd $y>1$
are finite and tend to $\mathcal D_2(t)$ locally uniformly
in real $t$.

For each real $\xi$ the following integrals exist for every
$R>0$ and every $n$. Both limits exist with the same real value
$$
 \begin{aligned}
 B(\xi)&=\lim_{R\to\infty}\frac1R\int_0^R
                  e^{-\mathrm i t\xi}\mathcal D_2(t)^2\,dt\\
       &=\lim_{n,R\to\infty}\frac1R\int_0^R
                  e^{-\mathrm i t\xi}\|d_n(t)\|_2^2\,dt .
 \end{aligned}
$$
The integer depth $n$ and real length $R$ may grow independently.
The set $\{\xi:B(\xi)\ne0\}$ is bounded if and only if the only
positive shortcut cycle is $1,2$.

For each integer $v>1$ prime to six there exists an integer
$b\ge1$ such that
$$
 u=4^bv+\frac{4^b-1}{3},\qquad \gcd(u,3v)=1.
$$
For every such choice put $\lambda_v=\ln(u/v)-2b\ln 2$. Then
$$
 \begin{cases}
 uvB(\lambda_v)<1/2 &\text{if }v\text{ reaches one},\\
 uvB(\lambda_v)>7/6 &\text{if }v\text{ misses one}.
 \end{cases}
$$

## What it says

One may also average at each fixed depth and then send the
depth to infinity. The resulting coefficient is again $B(\xi)$.
The chosen pair $u,v$ has the same first odd image. Their
shortcut durations differ by $2b$. Other pairs can give the
same frequency, but their total contribution leaves a strict
gap between the two cases.

## What it does not give

Bounded frequencies alone do not exclude escape. The individual
test gives no depth at which a finite mean decides the answer.
The Collatz conjecture remains open.

## What was on file and what is new

The ledger's L14089 studies a spectrum along a single escaping
orbit. L13902 uses powers of reciprocal weights at a prescribed
shortcut time. Here the squared difference at successive odd
depths pairs all starts with a common endpoint above one.

## Standing

Proved, tier 0. This is `theorem_o_inverse_mass` (3) in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the two means, the separation and the cycle criterion
from the argument in
`paper/parts/p04_backward_tree/inverse_frequencies.tex`.
`Collatz.Paper.Mass.FrequencyTest` states the proposition without
a proof.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]]
gives absolute convergence and the locally uniform limit for
$p=2$. Its source estimates control truncation before taking
the long averages. The distinct-site bound for the cycle test
is derived in the proof.

## How to verify

Check the sign of the duration difference in the ordered pair.
For arbitrary $\xi$ bound the mean square of the discarded terms
before multiplying by the character. Check both mixed dates at
the selected frequency and the extra halvings in the cycle
construction.

## Roadmap

The two means, the boundedness criterion and the individual
test are proved.
