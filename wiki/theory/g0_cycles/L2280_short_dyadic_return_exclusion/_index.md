---
name: theory/g0_cycles/L2280_short_dyadic_return_exclusion
desc: "The exact dyadic hole-return graph has no cycle made solely of the return words (1,2) and (1,1,3), uniformly in scale and period."
tags: []
sources: []
id: L2280
statement: >-
  Let S(x)=(3x+1)/2^v_2(3x+1) on positive odd integers. For H>=0,
  put b=2^H and let J_H be the odd integers h in [b,2b) with
  h=3 modulo 4 and 3h+1>=4b. A return edge h->h' follows S from
  h to its first subsequent visit h' to J_H, with every intermediate
  value below 4b. Retain only edges whose exact exponent word is
  (1,2) or (1,1,3). The resulting finite directed graph has no cycle,
  for every H, with no bound on the number of return edges in a
  hypothetical cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T14:00:45Z
---

# theory/g0_cycles/L2280_short_dyadic_return_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2280_short_dyadic_return_exclusion/_proof|_proof]]: Integer separation forces a mechanical return word; its adjacent-swap carry forces a conductor incompatible with reduction modulo eight.

[[theory/g0_cycles/L2280_short_dyadic_return_exclusion/evidence/_index|evidence/]]: Exact finite checks of short return maps, mechanical carry gcds, omitted returns, rational overlap, and integer controls.

***

The [proof](_proof.md) retains the literal integer holes and the exact
intermediate states. A hypothetical cycle forces a rank rotation of its
hole values. Two adjacent readings then differ by a carry of
44 times a power of three, forcing the positive conductor to divide
11, which its residue modulo eight forbids.

**Standing.** Complete author-recorded proof, tier 0. No external theorem,
independent review, or Lean warrant is consumed. The
[[theory/g0_cycles/L368_locked_block_exclusion/_index|single-block exclusion]]
provides related rank-rotation context; the needed finite argument is
re-derived here.

This excludes an unbounded family in the
[[research/g0_cycles/dyadic_hole_lifting/_index|dyadic lifting sketch]].
It does not exclude cycles containing other return words, and does not
settle [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The increasing return 27 to 31 and the decreasing return 55 to 47 both
belong to the retained graph, so numerical order is not the proof.

## Evidence

From the repository root, run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2280_short_dyadic_return_exclusion/evidence/main.py`.
The checker reconstructs the affine rows, finite mechanical-word tests,
literal return witnesses, the rational overlap control, and the specified
3x-1 and 5x+1 cycle controls. The uniform conclusion is proved in prose;
the finite tests do not replace its proof.

## Roadmap

The stated exclusion has no remaining mathematical obligation.
The full hole-return graph still needs an argument for its other edges.
