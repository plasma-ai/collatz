---
name: theory/g1_tower/L10769_single_drop_unit_toll_obstruction
desc: |
  For multiplier 3^d and toll +1, no positive integer cycle at depth d >= 2
  has all exponents equal to a floor h except for at most one larger exponent.
tags: []
sources: []
id: L10769
statement: |
  For integers d >= 2, h >= 1, t >= 1 and E >= 0, let K be any cyclic rotation
  of t-1 copies of h followed by h+E. The composition in word order of the
  maps m -> (3^d m + 1)/2^K_i has no positive integer periodic point.
  Equivalently, no positive integers m_0,...,m_t with m_t=m_0 satisfy
  2^K_i m_(i+1) = 3^d m_i + 1 for all 0 <= i < t.
status: proved
tier: 0
depends_on: [L10762, L328]
created: 2026-10-28T21:43:06Z
updated: 2026-12-22T21:08:24Z
---

# theory/g1_tower/L10769_single_drop_unit_toll_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_proof|_proof]]: The return numerator and a divisibility condition bound the depth and
period together. Two integer comparisons exclude every remaining pair.

[[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/evidence/_index|evidence/]]: Exact check of both size inequalities for all 64,770 depth and period
pairs in the finite part of L10769.

***

## Statement

Let $d\ge2$, $h,t\ge1$ and $E\ge0$ be integers. Let $K$ be any rotation
of the word consisting of $t-1$ copies of $h$ followed by $h+E$.
The composition in word order of $m\mapsto(3^d m+1)/2^{K_i}$ has no
positive integer periodic point. Equivalently, there is no solution in
positive integers to

$$2^{K_i}m_{i+1}=3^d m_i+1\quad(0\le i<t),\qquad m_t=m_0.$$

No least-period assumption is needed. Constant words ($E=0$) are included.
At $d=1$ the word $(2)$ fixes $1$, so the depth threshold is sharp.
The proof allows an arbitrarily long run at the floor and an arbitrarily
large final exponent. It imposes no
[[theory/g1_tower/L10768_floor_safe_prefix_strip_obstruction/_index|prefix strip condition]].

## What it does not give

The result does not classify words with one exponent below a repeated
larger value. The
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|bounded-drop theorem]]
bounds depth for any fixed number of above-floor letters at a fixed floor.
It gives no uniform bound for growing drop counts. The unrestricted
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|existence question in L10771]]
remains open.

## Standing

Proved at tier 0. A second reader of the single-drop argument supplied
the simultaneous cutoff and the two size tests. The author derived these
steps from the closure formula and the logarithm bound and checked every
remaining pair with integers. This is an author record with no independent
whole-statement verification or Lean proof.

**Dependency roles.** [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762]]
gives the integer closure criterion and rotation invariance.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives the strict
lower bound for the distance from $(ht+E)/(dt)$ to $\log_2 3$.
The proof uses that measure as stated. It derives the constant case of
[[theory/g1_tower/L10763_balanced_unit_toll_denominator/_index|the balanced-word classification]]
and the needed height bound of
[[theory/g1_tower/L10767_integer_cycle_bank_spread/_index|the spread argument]]
directly for this family.

## How to verify

Read the [proof](_proof.md), then run the finite step from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L10769_single_drop_unit_toll_obstruction/evidence/main.py
~~~

The [pair check](evidence/_index.md) tests two necessary inequalities
on all 64,770 pairs. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared evidence]]
gives the separate command and coverage for the rotation identities,
large-depth comparisons and control cycles.

## Roadmap

The single-drop case is closed. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|periodic construction]]
allows a second block with an unbounded number of above-floor letters.
