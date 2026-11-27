---
name: theory/models_computation/L7703_guarded_window_rank_obstruction
title: "Guarded window weights cannot complete the rewrite rank"
desc: "Exact positive rational combinations leave a nonempty core for each window width two through five, even on the exact reachable carry domain."
tags: []
sources: []
id: "L7703"
statement: "For each fixed k in {2,3,4,5}, consider finite lexicographic tuples of nonnegative rational length-k window-count potentials on marked canonical mixed binary/ternary words, padded by k-1 distinct left and right boundary symbols. In the 3x+1 rewrite strategy, auxiliary rules act only on one-ternary words representing 2 modulo 3, and dynamic rules f->empty and t->2 act only at the right end of nonempty pure binary words. No such tuple is weakly decreasing on every legal strategy rewrite and strictly decreasing on every instance of either one chosen dynamic kind. In particular it cannot be strictly decreasing on every strategy rewrite."
status: "proved"
tier: 0
depends_on: ["L7702"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:55:13Z
---

# Guarded window weights cannot complete the rewrite rank

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7703_guarded_window_rank_obstruction/_proof|_proof]]: A positive linear dependence makes each remaining row zero for every admissible coordinate, independent of the optimizer used to discover the witness.

[[theory/models_computation/L7703_guarded_window_rank_obstruction/evidence/_index|evidence/]]: Four exact rational witnesses are checked against freshly reconstructed reachable rewrite instances.

***

Use the ternary-positive canonical rewriting and exact phase language of
[[theory/models_computation/L7702_exact_carry_phase_language/_index|L7702]].
The marked word is \(<w>\), with its left marker representing one.
The six internal rules are \(f0\to0f\), \(f1\to0t\), \(f2\to1f\),
\(t0\to1t\), \(t1\to2f\), \(t2\to2t\). The three left-boundary
rules are \(<0\to<t\), \(<1\to<ff\), \(<2\to<ft\).
The dynamic rules at the right boundary are \(f>\to>\) and \(t>\to2>\).
For \(k\in\{2,3,4,5\}\), pad the marked word with \(k-1\) symbols
\(\hat{}\) on the left and \(k-1\) symbols \(\$\) on the right.
A window potential assigns a nonnegative rational weight to each length-
\(k\) substring and sums its weights with multiplicity. A finite tuple
of these potentials is compared lexicographically, with decrease in the
usual direction on nonnegative integers after clearing denominators.

No such tuple is weakly decreasing on every strategy rewrite and strictly
decreasing on every rewrite of either chosen dynamic kind. Here a strategy
rewrite is an auxiliary rewrite in an exact reachable one-ternary state,
or a dynamic rewrite at a nonempty pure binary word; the chosen kind may
be even or odd. In particular, such tuples cannot strictly orient every
rewrite. This is a fixed-width template obstruction, not a theorem about
all finite-state ranks, matrix ranks, or automatic orders.

**Standing and verification.** The [positive-combination proof](_proof.md)
and its rational certificates are author-recorded, tier 0. The entry point
reconstructs every constraint and checks exact fractions:
`uv run --no-sync python wiki/theory/models_computation/L7703_guarded_window_rank_obstruction/evidence/main.py`.
There is no independent review or Lean warrant.

## Roadmap

The four stated widths are closed at author standing. The
[[research/models_computation/automatic_order_compatibility/guarded_cones|suffix-cone construction]]
retains nonlocal coordinate values and lies outside this exclusion.
