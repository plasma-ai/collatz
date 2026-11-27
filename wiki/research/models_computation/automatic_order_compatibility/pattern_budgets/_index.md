---
name: research/models_computation/automatic_order_compatibility/pattern_budgets
title: "Paid basins and nonperiodic divisibility budgets"
desc: "Literal periodic closures and two nonperiodic certificates extend a partial comparison while arbitrary description changes and native coverage remain open."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T09:43:14Z
---

# Paid basins and nonperiodic divisibility budgets

[[research/models_computation/automatic_order_compatibility/_index|..]]

[[research/models_computation/automatic_order_compatibility/pattern_budgets/controls_and_returns|controls_and_returns]]: Rebuilt signed and quinary blocks, merger calibrations, gcd-reduced return periods and exact bounded countermodels retain the interfaces of the partial construction.

[[research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/_index|evidence/]]: Portable integer and rational checks replay guarded closures, polynomial approximants, literal controls, return catalogues and finite countermodels.

[[research/models_computation/automatic_order_compatibility/pattern_budgets/failures|failures]]: Suffix losses, finite catalogues, additive height drift and changing code cursors identify distinct missing inputs without excluding general comparisons.

***

The target is that every positive integer reaches one under the shortcut
$3x+1$ map, halted at one. The construction below remains a partial
well-founded comparison. It gives actual payments between distinct
literal blocks, including incoming halving edges. It does not give a
total comparison or a solution of the target.

## Whole argument and the links held

1. A strict transitive synchronous relation containing all halted native
   edges, with the acyclic comb certificate of
   [[theory/models_computation/L5451_deterministic_comb_criterion/_index|L5451]],
   implies termination. A faithful guarded rewrite with a well-founded
   rank paying every native edge would give the same implication.
   Both are conditional sufficiency statements; neither total object exists
   in this construction.
2. In context $n=4A$, the literal block $001111$ gives
   $g(A)=(81A+65)/64$ exactly when $A\equiv15\pmod{64}$, and the
   even block gives $h(A)=A/2$. All other odd tops are raw exits.
   [[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|The checkpoint rank]]
   pays every $h$ edge and every $g$ phase that decreases its top or
   ends at a raw exit, with a finite-control native lift.
3. [[theory/models_computation/L7735_suffix_closed_compressed_basins/_index|Suffix-closed compression]]
   replaces a bounded number of phases by a bounded number of constant
   phase chunks, using exact finite valuations. It pays arbitrary
   $H^jg^rh^s$ tails and preserves every old paid edge. Each fixed
   chunk bound fails on alternating $H/J$ families.
4. [[theory/models_computation/L7736_periodic_predecessor_closure/_index|Periodic predecessor closure]]
   pulls a paid raw-exit basin back through any chosen expanding word,
   keeping every cyclic rotation and incoming halving. This repairs the
   alternating family. Fixed finite period catalogues and closure depths
   still miss other periodic families.
5. [[theory/models_computation/L7737_adaptive_period_selector/_index|A source selector using six compressed chunks]]
   computes the entire union over periods $HJ^m$, $m\ge1$, with exact
   clocks. It is a finite arithmetic program, not a synchronous automaton.
6. [[theory/models_computation/L7740_arithmetic_ladder_divisibility_bound/_index|Arithmetic-progression run lengths]]
   have a finite source-dependent divisibility budget, by
   [[theory/models_computation/L7739_partial_theta_irrationality/_index|an explicit two-adic irrationality argument]].
   [[theory/models_computation/L7741_progression_parser_basin/_index|The progression parser]]
   makes that result into another decidable forward-closed basin and
   preserves all old payments. Its factor closure retains the actual
   input through every partial phase.
7. Two different nonperiodic mechanisms survive outside this basin:
   [[theory/models_computation/L7738_rapid_run_height_budget/_index|rapid changes of run length]]
   have an explicit natural rank on guarded parameter states, while
   [[theory/models_computation/L7742_thue_morse_divisibility_bound/_index|a fixed Thue-Morse block code]]
   has an effective finite matching clock. These ranks do not pay
   arbitrary resets of their parameter or cursor.
8. **[GAP 7] Arbitrary changes of description.** Construct a source-finite
   description or a well-founded payment when a source leaves one of
   these certified languages and enters another. No theorem forces all
   subsystem itineraries into this collection, and no bound on the
   number of changes has been proved. A total payment would establish
   the restricted statement below.
9. **[GAP 8] Native coverage and gluing.** Cover the native edges outside
   the selected context and pay their transitions into and out of its
   certificates. A raw exit is not absorption at one. Full coverage
   and a globally compatible well-founded rank would prove the target;
   the current partial construction does not establish either.

All links claimed proved above are author-recorded. The whole sketch
remains open. In particular the restricted statement has not been
certified strictly weaker in difficulty than the target by a referee.

## Exact restricted target

For an odd enabled $A$, one $g$ move followed by all possible halvings
reaches

\[
F(A)=\operatorname{oddpart}(81A+65).
\]

Writing $A=64k+15$ gives $F(A)=\operatorname{oddpart}(81k+20)$.
Thus the following are equivalent:

- Every positive top reaches a raw exit under $g,h$.
- Every positive top has a finite exact remaining subsystem clock.
- Some strict transitive well-founded relation contains every $g,h$ edge.
- There is no infinite sequence of nonnegative integers $k_t$ satisfying
  $\operatorname{oddpart}(81k_t+20)=64k_{t+1}+15$.
- No positive integer has a native tail, beginning at a multiple of four,
  that is an infinite concatenation of $0$ and $001111$.

The first two equivalences use determinism: a finite exit clock drops
by one, and an infinite path contradicts well-foundedness. The recurrence
is the displayed identity. In an infinite block concatenation, the next
block begins with two zero bits (either within $001111$ or across
consecutive blocks), so all boundaries remain multiples of four and
decode to literal $g,h$ moves. Conversely an infinite subsystem path
gives those native words. The usual Collatz conclusion implies this
restricted target, since top $1$ is already a raw exit.

This statement is not true for all two-adic tops: $-65/17$ is a fixed
point of $g$. The certificates therefore use more than formal word
admissibility. Each CRT witness fixes one ordinary positive integer,
and each approximant contradiction compares a nonzero integer's
two-adic divisibility with its ordinary absolute value.

## Remaining input and a concrete next test

The bounded-run Thue-Morse examples are covered by
[[theory/models_computation/L7743_thue_morse_hull_parser/_index|a uniform source-finite parser for the full factor language]],
which uses a separate square-approximant argument. It retains arbitrary
shift indices and internal phase boundaries. The
[[theory/models_computation/L7744_iterated_hull_basins/_index|resulting finite predecessor layers]]
preserve all old payments, while every fixed number of them fails on an
explicit positive source. Their union is the raw-exit termination basin.

This construction adds a paid basin. The larger missing
input is a well-founded payment for changes between such descriptions,
followed by native coverage. The exact failed extensions and successful
repairs are preserved in
[[research/models_computation/automatic_order_compatibility/pattern_budgets/failures|the failure analysis]],
and the independent synchronous alternative is recorded with
[[research/models_computation/automatic_order_compatibility/pattern_budgets/controls_and_returns|its literal control and return tests]].
