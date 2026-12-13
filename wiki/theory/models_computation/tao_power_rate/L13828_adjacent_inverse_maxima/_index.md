---
name: theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima
desc: |
  The greatest ratio of inverse maxima at consecutive
  odd depths decreases to one or stabilizes strictly
  above one. The persistent ratios multiply to the
  meeting product divided by the factor at one.
tags: []
sources: []
id: L13828
statement: |
  Use the odd return S, shortcut count H_n to S^n, and
  units coprime to six. At unit v>1 let F_n(v) maximize
  2^H_n(x) v/(3^n x) over units with S^n x=v. Then
  max_{v>1} F_{n+1}(v)/F_n(v) is rational, computable
  by a finite comparison, nonincreasing and greater than
  one. It tends to one under full convergence and is
  eventually constant above one under any failure.
  Above every fixed threshold greater than one the
  multiset of ratios eventually stabilizes. The product
  of the limiting entries is the limit in L13827
  divided by 4/3.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13827]
created: 2026-12-13T09:24:51Z
updated: 2026-12-13T09:28:07Z
---

# theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|_proof]]: Group the sources by odd level. Every level has
a unique permanent maximizer. Consecutive level
minima give the stabilized ratios.

***

**The greatest gain from allowing one more odd return
decreases to one under convergence and becomes exactly
constant above one under any failure.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on positive integers.
Write $g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$ on
positive odds, $H_n(x)=\sum_{i=0}^{n-1}g(S^ix)$.
Let $X$ be the integers greater than one coprime to six.
For $n\ge0$ and $v\in X$ put
$$
 F_n(v)=\max_{x\in X,\ S^nx=v}
            \frac{2^{H_n(x)}v}{3^nx},\qquad
 R_n(v)=\frac{F_{n+1}(v)}{F_n(v)},\qquad
 m_n=\max_{v\in X}R_n(v).                                      \tag{1}
$$
The maxima exist and are computable by finite rational
comparisons. Every $F_n(v)$ has a unique maximizing source.
The sequence $m_n>1$ is nonincreasing.

For every real $t>1$ the multiset of $R_n(v)\ge t$
is finite and eventually constant. Denote the multiset
given by all these stable restrictions by $A$. Then
$$
                 \prod_{r\in A}r=\frac34 P<\infty,             \tag{2}
$$
where $P$ is the iterated product in
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827 (2)]].

The following are equivalent.

- Every positive integer reaches one.
- $m_n\to1$.
- $m_{n+1}<m_n$ for infinitely many $n$.
- The least $x\in X$ with $S^nx\in X$ and $x$ maximizing
  $F_n(S^nx)$ tends to infinity.

Under any failure $m_n$ is eventually constant above one.

## What it says

A source that loses at a given depth loses after any
common continuation. Each component missing one supplies
sources that never lose. The proof identifies these sources
by their two integer labels, the odd depth and the
shortcut count.

## What it does not give

The theorem does not prove infinitely many strict drops.
A product over all targets at one finite depth is not
used in (2). The threshold is held above one during
stabilization and only then lowered.

## Comparison

[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008]]
maximizes the homogeneous multiplier over all lengths.
Here the source appears in the denominator, the odd
length is fixed and the gain is compared at adjacent
lengths. The search covered inverse maxima, permanent
maximizers, adjacent budgets, shortcut records and
meeting ratios in the ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827]]
identifies the finite component product in (2).

## How to verify

Check the extra trit in the unit predecessor test.
For a fixed threshold, bound the longer source before
passing to a late common target. Check multiplicities
on a periodic component by using just one period.

## Roadmap

- [x] Prove stabilization above each fixed threshold.
- [ ] Independent adversarial verification for tier 1.
- [ ] Force strict drops at unbounded depths.
