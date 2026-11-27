---
name: theory/g0_cycles/L2440_two_state_return_fold
desc: "A two-state literal fold reduces exits on alternating defects with arbitrary complementary background returns; changing target phase repairs a fixed-map obstruction."
tags: []
sources: []
id: L2440
statement: |
  Put U=(1,2,1,2,2), V=(1,2,1,2,1,2,2),
  J=(1,1,2,2,2,1,2,1,2,2), and Z=(1,2,1,2,2,2,1,1,2,2).
  Consider the two-state source grammar with U,V loops at either state,
  J from state 0 to state 1, and Z from state 1 to state 0.
  Every nonempty closed walk with positive conductor has a literal
  target word with the same odd length K and total exponent A.
  If the source is an ordinary integer cycle, the target is a
  nontrivial positive ordinary integer cycle. If the walk contains
  n_U copies of U, n_V copies of V, and r copies each of J and Z,
  its target has exactly n_U+n_V+4r fewer exits.
  Thus a primitive countercycle of least block count cannot have a
  one-turn coding by this grammar. No single positive affine map
  taking each of U,V,J,Z to a positive-exponent word with its own
  unchanged length and total strictly decreases any of their exits.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:07:03Z
updated: 2026-10-27T12:31:02Z
---

# theory/g0_cycles/L2440_two_state_return_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2440_two_state_return_fold/_proof|_proof]]: Six exact affine intertwiners, phase cancellation, integer transfer, exit descent and the complete fixed-map comparison.

[[theory/g0_cycles/L2440_two_state_return_fold/evidence/_index|evidence/]]: Six exact affine identities, complete fixed-map classification, short closed grammar walks and signed or multiplier controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives all
six incident affine identities and the complete source grammar. Closure
and denominator cancellation use one ordinary source. The final
fixed-map assertion has a complete 7350-case reduction. No independent
review, Lean warrant or solution of L526 is asserted.

The target phase changes at J and Z: their respective target lengths are
12 and 8, while both source lengths are 10. The phase changes cancel
around every closed grammar walk. Background U and V returns are
unrestricted in number and order at either state. This supplies an
explicit compatible operation for the
[[research/g0_cycles/integer_return_cells/_index|complete return-folding
argument]], beyond a common map that closes separately on every atom.

The conclusion is descent to another cycle. It is not an unconditional
exclusion of every cycle admitting the coding. The least-block
corollary requires that one primitive turn has the stated coding;
coding a repeated presentation alone does not give that corollary.
Arbitrary omitted words and old suffixes have no coverage assertion.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2440_two_state_return_fold/evidence/main.py
```

## Roadmap

The six-row operation and its stated grammar are complete. Extending
compatible state selection to every ordinary closed source remains
open. In particular the grammar contains no three consecutive ones,
and is not a complete language for arbitrary return depth.

The [[research/g0_cycles/integral_return_folding/selection|complete
finite compatibility comparisons]] retain the unresolved I,Z instance,
including every target pair of the induced basis and exact ordinary-residue
box tests. Their failures concern those pools and alignments; they do
not close the full-source selection problem.
