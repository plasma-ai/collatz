---
name: research/g0_cycles/native_boundary_occupation
title: "Native boundary occupation"
desc: "Terminal run rigidity, exact native repairs, and the unresolved smaller-output supplier for positive cycle exclusion."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# Native boundary occupation

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/native_boundary_occupation/definitions|definitions]]: Literal unit charts, numerator content, native transport, and lifted source runs.

[[research/g0_cycles/native_boundary_occupation/evidence/_index|evidence/]]: Exact finite reductions and controls for L11491–L11498, with no cached-success premise.

[[research/g0_cycles/native_boundary_occupation/repairs|repairs]]: Complete clock graphs, offset controls, coupled word trades, and the precise surviving supplier.

***

The target is L526: every ordinary positive integer shortcut Collatz cycle
is `(1,2)`. This approach uses the original unit source, mixed charts from
finite negative cycles, and strict payment of every output height. Its
standing is an incomplete whole-pillar sketch. All results filed here are
author-recorded; no target proof or strictly weaker keystone is claimed.

## Complete consumer

Assume a nonterminal unit cycle `X` with least whole maximum `M`, type
`(N,K)`, determinant `D_X=2^N-3^K`, and excess `E_X=2K-N`.
The native product gives `D_X>0` and `E_X>0`. The direct basin computation
through 304641 gives `min X>304641`.

1. **[GAP S: supply]** Construct from this actual `X` a finite closed native
   chart schedule in the numerator-content class, with positive source and
   output clocks and all output rows positive integers strictly below `M`.
2. Leastness of `M` forces that smaller output to be terminal.
3. [[theory/g0_cycles/L11493_native_terminal_output_exclusion/_index|L11493 excludes such a terminal schedule]].
4. These statements would contradict existence of `X`, proving L526.

The residual supplier includes occurrence of guards on this source, compatible
word carries and clocks, full cyclic closure, and **every strict whole-height
cap**. A boundary bound, a smaller entrance, or an independently supplied
periodic seed does not pay those obligations. The equal-ratio attachment
alternative still needs a smaller allowed periodic seed. It remains open.

Given L11493, the universal supplier is equivalent to L526: it implies L526
by this consumer, and L526 implies it vacuously. Terminal exclusion under a
hypothetical countercycle does not show that proving the supplier is impossible.
There is no counterexample here to original-unit supply, nor a theorem
forbidding every construction in this frame.

## Alternative direct word consumer

For the actual cyclic word `U`, let `C(W)` be the affine carry defined in
[[theory/g0_cycles/L11496_unit_single_letter_slide_obstruction/_index|L11496 which analyzes local carry changes]]. Construct a word `V` of
the same `(N,K)` such that

    D_X divides C(V),
    max over cyclic rotations V_i of C(V_i) < D_X*M.       [GAP W]

Then `y=C(V)/D_X` is a positive integer formal fixed point. All its formal
branches are native: a first wrong parity would produce 2-adic valuation
`-1`, and each further branch lowers a negative valuation by one, preventing
return to an integer. Both positive-unit formal branches preserve positivity.
The rotation formula gives every output row and pays its whole maximum.
Its type has positive excess, so it is not a repetition of the terminal
cycle. This contradicts leastness directly. No chart attachment or separate
terminal theorem is needed for this alternative consumer.

The condition must hold for a word selected from the **actual source word**,
not for an independently chosen residue representative. A rotation pays the
lattice but preserves the maximum. This alternative supplier is also open;
no general selection operation is supplied.

## Held links and exact failures

[[theory/g0_cycles/L11491_terminal_anchor_uniqueness/_index|L11491 gives all-scale input-anchor uniqueness]] and
[[theory/g0_cycles/L11492_native_run_end_separation/_index|L11492 separates nearby run-end levels]] prove the terminal exclusion.
The productive offset control [[theory/g0_cycles/L11494_mixed_anchor_offset_descent/_index|L11494 supplies a mixed-anchor descent]]
shows why an equal-anchor failure alone cannot reject the mechanism; its fixed
jump has no large unit guard. [[theory/g0_cycles/L11495_fixed_jump_integral_guards/_index|L11495 compiles fixed-jump integer guards]]
finds no large pair for six tested jumps, without a height cutoff.
This does not cover all jumps.

[[theory/g0_cycles/L11496_unit_single_letter_slide_obstruction/_index|L11496 excludes both single-letter-through-a-run moves at all lengths]].
Coupled block and two-swap repairs are outside that obstruction, but the
[[research/g0_cycles/native_boundary_occupation/repairs|exact repair tests]]
produce no all-source operation. In particular, an offset output with a smaller
entrance can have a larger whole maximum.

[[theory/g0_cycles/L11497_unit_prefix_boundary_avoidance/_index|L11497 refutes finite-prefix boundary forcing]] and
[[theory/g0_cycles/L11498_relaxed_terminal_attachment/_index|L11498 constructs terminal attachment in relaxed classes]] delimit
which additional structure a successful source theorem would need. Enlarging
contents or means requires new terminal recovery; L11493 does not transfer.

No credible first-tested all-source construction of either supplier is known
here after these repairs. A useful next input would force compatible determinant
payment and strict height decrease from the same complete ordinary cyclic word,
or supply a genuinely new invariant for a precisely restricted enlarged class.
The exact unresolved wall is the conjunction in [GAP S] or [GAP W], not the
finite catalogue and not the finite basin floor.

## Integrality, controls, and recognized implications

One ordinary positive unit orbit is used in exact point guards, parity residue
uniqueness, run valuations, cyclic integer closure, and strict whole-height
payment. CRT prefixes and offset cycles test their stated implications only.
No external `2^71` verification premise is assumed.

The positive `3x-1` cycles through 5 and 17, and the `5x+1` cycles through 13
and 17, are reconstructed in the evidence. The former invalidate the positive
unit basin and determinant sign used here; the latter violate the specific
multiplier-three determinant gap. These are actual failed inputs of attempted
transfers, detailed on the repair page.

The recognized open-problem implication is precisely supply plus terminal
exclusion implies no nontrivial positive cycles, and the direct word supplier
implies the same result. Given the proved consumer, each universal supplier is
equivalent to that target by converse vacuity. For published problem context,
[[../library/lagarias_1985_generalizations/_index|Lagarias (1985), section 2.6,
discusses cycles in the 3x+1 problem]]. Its finite-cycles question over all
integers is a different statement. No other recognized open-problem implication
of the local claims is known here.

Definitions and all consumed local arguments are retained here.
The two published logarithm estimates remain
explicit imported premises, with their existing library read status unchanged.
