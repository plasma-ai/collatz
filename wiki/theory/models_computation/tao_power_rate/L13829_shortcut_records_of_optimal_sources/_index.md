---
name: theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources
desc: |
  The shortcut records among permanent maximizing
  sources must have direct transitions with positive
  upper frequency. A skipped record increases the
  ordinary source by more than a factor of nine fourths.
tags: []
sources: []
id: L13829
statement: |
  In a component missing one let x_j minimize Q=2^h x/3^j
  over units on odd level j as in the proof of L13828,
  where each edge increments j by one and h by its gap.
  Keep all periodic lifts. Between consecutive strict
  upper records for h(x_j) write (k,l) for the increments.
  Either k=1 and x_{j+1}=Sx_j with l<=4, or k>=2 and
  1<=l<=min(k,4), with x_{j+k}>9x_j/4.
  Per odd level the direct transitions have frequency
  above (7 log_2(3)-6)/24 on cycles. On escape the
  lower limit towards negative levels is at least
  that constant and the upper limit towards positive
  levels is at least 1/24.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13828]
created: 2026-12-13T09:26:22Z
updated: 2026-12-13T09:28:07Z
---

# theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_proof|_proof]]: A comparison with the last phase minimum below a
site controls both labels. Count the strict losses
over runs of skips and compare the sum with the
accumulated corrections on a fixed escaping path.

***

**A skipped shortcut record between permanent maximizing
sources costs a factor greater than $9/4$ in ordinary
value. Direct transitions must recur in both directions.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on positive integers,
$g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$ on positive
odds. In a weak component missing one use the labels from
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|the proof of L13828]].
Units are positive integers coprime to six. Give each
unit labels $(j,h)$ increasing by $(1,g(x))$ on the
edge out of $x$. Fix the origin at a reference site,
on the cycle if present. On a cycle keep all lifts by
multiples of the odd period and its shortcut duration.

Write $x_j$ for the unique unit minimizing $Q(x)=2^h x/3^j$
at level $j$, and $h_j$ for its second label. Call $j$
a record if $h_j>h_i$ for all $i<j$. There are records
unbounded in each direction. Between consecutive records
$j$ and $j+k$ put $\ell=h_{j+k}-h_j$. Then
$$
 \begin{array}{ll}
 k=1:& x_{j+1}=Sx_j,\quad 1\le\ell=g(x_j)\le4,\\
 k\ge2:& 1\le\ell\le\min(k,4),\quad x_{j+k}>9x_j/4.
 \end{array}                                                   \tag{1}
$$
In the second line $\ell=k$ requires $k=2$ and
$x_j\equiv11\bmod16$.

Call a transition direct when $k=1$. For a fixed record
$b$ count direct transitions with starting level in
$[b-N,b)$ and $[b,b+N)$ by $J_-(N)$ and $J_+(N)$.
Put $\gamma=(7\log_2 3-6)/24$. On a cycle both ratios
$J_\pm(N)/N$ tend to the same value strictly above
$\gamma$. On escape,
$$
 \liminf_{N\to\infty} J_-(N)/N\ge\gamma,\qquad
 \limsup_{N\to\infty} J_+(N)/N\ge1/24 .                        \tag{2}
$$

## What it says

The comparison involves both the odd count and the
shortcut count. A string of skips advances the second
label too slowly to account for the full growth required
at either end.

## What it does not give

The labels of two consecutive records need not measure
a path from the first source to the second when $k>1$.
The positive-end estimate on escape is an upper limit.
The restrictions leave both cycles and escape open.

## Comparison

The search covered optimal inverse paths, shortcut records,
permanent maximizers and adjacent depths in the ledger,
theory, research and library. The level comparison in
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
uses one level per inverse depth. The present count keeps
only the strict records of the second label.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828]]
supplies the attained phase minima and their limits.

## How to verify

Check the cover by the last minimum below a given phase.
Use the positive offset one to force an integer discrepancy
in a short skip. Check separately the sum over skip runs
and the comparison with the future of one fixed unit.

## Roadmap

- [x] Bound the shortcut increments and direct frequency.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine whether the record sequence can occur.
