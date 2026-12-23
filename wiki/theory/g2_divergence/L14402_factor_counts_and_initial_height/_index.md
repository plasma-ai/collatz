---
name: theory/g2_divergence/L14402_factor_counts_and_initial_height
desc: |
  On a segment of distinct integers, the initial height and
  the test length as fractions of the segment length bound the
  number of distinct parity factors at that length.
tags: []
sources: []
id: L14402
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers.
  Take any sequence of segments of n pairwise distinct inputs
  x,T x,...,T^(n-1) x with n tending to infinity. The starts
  may vary and the final output T^n x need not be distinct.
  Let w be the n parities in order and p_w(m) the number of
  distinct length-m factors wholly inside w. Let theta=log_2 3
  and a=theta-1. Take positive integers m with m/n tending to
  alpha in (0,1) and suppose limsup (log_2 x)/n <= b for some
  finite real b. Put P=liminf p_w(m)/n. Then either P=1-alpha
  or there is an integer j>=1 such that
  g_j=(max(0,alpha-b)+(j-1)theta alpha)/a satisfies
  P>=g_j and (1+j theta)P>=1-b+g_j. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:37:38Z
updated: 2026-12-23T03:37:38Z
---

# theory/g2_divergence/L14402_factor_counts_and_initial_height

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14402_factor_counts_and_initial_height/_proof|_proof]]: Partition any interval by first occurrences and apply
the height estimate for repeated summands. Count the
components of the limiting height that reach the test
length and the time used between them.

***

**A single test length.** The ratios $\alpha$ and $b$
specify the scales of the test and the start separately.
The integer $j$ counts intervals of positive limiting height
which reach the test height at or before the final possible
start of a factor. For given $\alpha,b$ only finitely many $j$ are
possible, since $g_j\le P\le1-\alpha$.

For $c\ge1$ set $v_+=\max(v,0)$ and
$$
  C(c)=(1+\theta)c+
       \left\lfloor\frac{ca}{\theta}\right\rfloor
                        (\theta c-\theta/a)_+ .
$$
The condition $P\le c\alpha$ implies $1\le b+C(c)\alpha$.
In particular if $\log_2 x\le c'm$ with $c'\ge0$ fixed and
$p_w(m)\le cm$, then $n-1<c''m$ eventually as $m$ grows,
for every $c''>c'+C(c)$. At $c=c'=1$ one may take any
$c''>2+\theta$.

## What it does not give

The test lengths in the profile grow proportionally to the
number of inputs. The result gives no effective threshold and
does not rule out an escaping orbit of high complexity.

## Standing

Proved, tier 0. This is `factor_complexity_profile` in
`paper/parts/p05_non_reaching_orbits/factor_complexity.tex`.
The statement allows moving segments at any bounded ratio
of initial height to length. The argument and its two window
applications were checked by independent readers, separately
from tier grading.

**Dependency roles.** The finite-place rational
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem]]
enters through `prop_repeated_summands` in
`paper/parts/p07_machinery/separation_lemmas.tex`. Its dimension
is fixed before taking limits. The first-occurrence partition
and the count at low heights are elementary.
[[theory/g2_divergence/L14344_factor_counts_without_a_growth_rate/_index|L14344]]
gives the two successive windows on one escaping orbit and
additional prediction bounds. Its factor argument motivates
the present proof. No prediction result is used.

## How to verify

Count only factors wholly contained in the finite word.
For the high interval include the output at its right endpoint.
At the limit separate the low starts in $[0,1-\alpha]$ from
the extra time after the final marked point.

## Roadmap

The lower bounds do not establish optimality of $C(c)$.
