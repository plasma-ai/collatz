---
name: theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment
desc: |
  Linear factor counts at every length force a large start on
  a segment of distinct states. A count at just one large length
  bounds the segment length when the initial height is controlled.
tags: []
sources: []
id: L14151
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers and the
  finite-place rational Subspace Theorem. Let w_n(x) list the
  parities of T^i x for 0<=i<n, and w_infty(x) for all i>=0.
  For integers m>=1 let fc_w(m) count distinct contiguous
  length-m words wholly in w, zero when m exceeds its length.
  In the two finite assertions take every integer N>=0 and
  positive integer x such that T^i x for 0<=i<=N are distinct,
  and put n=N+1, w=w_n(x).
  (1) For all real c>=1 and epsilon>0 there is an integer n_0>=1
  such that every such segment with n>=n_0 and fc_w(m)<=cm at
  all 1<=m<=n has log_2 x>=(1-epsilon)n.
  (2) For all real c>=1 and c'>=0 there are c''>0 and an integer
  m_0>=1 such that for every such segment and every m>=m_0,
  log_2 x<=c'm and fc_w(m)<=cm imply N<c''m.
  (3) For every positive integer x, either its orbit is eventually
  periodic and fc_(w_infty(x)) is bounded or fc_(w_infty(x))(m)/m
  tends to infinity as m tends to infinity. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_proof|_proof]]: Use the height bound on subwords that stay high. At all
lengths this gives geometric descent. At one length count
the distinct low inputs between descents.

***

**Linear factor complexity through all lengths requires at least
$(1-o(1))n$ bits of initial height for $n$ distinct inputs.**

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. For $x\ge1$
write $x_i=T^ix$, $w_n(x)$ for the parities at $0\le i<n$ and
$w_\infty(x)$ for the whole parity sequence. For integers $m\ge1$,
$\operatorname{fc}_w(m)$ counts distinct length-$m$ contiguous
factors wholly inside $w$. It is zero for $m>|w|$.

Use the finite-place rational Subspace Theorem. The first two
assertions apply to every integer $N\ge0$ and positive integer $x$
with $x_0,\ldots,x_N$ pairwise distinct. Set $n=N+1$ and
$w=w_n(x)$, including the parity of $x_N$.

1. For every real $c\ge1$ and $\epsilon>0$ there is an integer
   $n_0\ge1$ such that for every such segment with $n\ge n_0$,
   if $\operatorname{fc}_w(m)\le cm$ for all $1\le m\le n$, then
   $\log_2 x\ge(1-\epsilon)n$.
2. For every real $c\ge1$ and $c'\ge0$ there are $c''>0$ and an
   integer $m_0\ge1$ such that for every such segment and every
   integer $m\ge m_0$, if $\log_2 x\le c'm$ and
   $\operatorname{fc}_w(m)\le cm$, then $N<c''m$.
3. For every positive integer $x$, either its orbit is eventually
   periodic and $\operatorname{fc}_{w_\infty(x)}$ is bounded, or
   $\operatorname{fc}_{w_\infty(x)}(m)/m\to\infty$ as $m\to\infty$.

## What it says

The constants in each finite test are fixed before choosing the
segment. The first estimate has the best possible leading coefficient.
Taking $x=2^n$ gives $n$ distinct inputs and the word $0^n$.

## What it does not give

The proof gives no effective thresholds and no positive lower
bound for the entropy of an escaping orbit.

## What was on file and what is new

L13796(1) gives the infinite conclusion on escape. Its finite
count allows factors to continue past the observed inputs and
requires $\limsup(\log_2 x)/m<1$. Here the factors end within
the observed word and part 2 allows every fixed $c'\ge0$.

## Standing

Proved, tier 0. This is Theorem G(2) at
`theorem_g_orbits_that_do_not_repeat` in
`paper/parts/front_matter/introduction.tex`. The
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_proof|proof]]
deduces both finite tests from a height estimate and applies
part 2 to increasing prefixes.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem of Schmidt and Schlickewei]]
over $\mathbb Q$ at $\infty,2,3$ gives the height estimate for
repeated summands. The library has checked its statement. The
paper proves the parity correspondence and the factor count
argument directly. L13796 is a comparison only.

## How to verify

In `paper/parts/p05_non_reaching_orbits/factor_complexity.tex`
check the fixed number of summands in `factor_complexity_parity_sum`
and the last height in `prop_complexity_high_segments`. In part 2
count only $n-m+1$ starts and include the last incomplete interval.

## Roadmap

Both finite implications and the infinite dichotomy are proved.
