---
name: theory/models_computation/L5212_balanced_seam_supplier
title: "L5212: unit cycles supply a descending balanced seam"
desc: "The open compatible-loop supplier for exact integer balanced seams; conditional descent makes this universal statement equivalent to cycle exclusion."
tags: []
sources: []
id: L5212
statement: "For every nonterminal positive integer shortcut 3x+1 cycle, the strict-state graph of L5208 with ell=2 and kappa=1 has an SCC containing a source-advancing edge."
status: open
depends_on: [L5208]
created: 2026-10-27T11:10:00Z
updated: 2026-12-09T06:46:49Z
---

# L5212: unit cycles supply a descending balanced seam

[[theory/models_computation/_index|..]]

***

**Standing.** Open. The graph enforces original integer labels, literal
unit injection, finite zero binary tails, strict seam order and every
internal height. Constructing it exactly does not show that a desired
component exists.

**Dependency role.**
[[theory/models_computation/L5208_balanced_integer_seam_graph/_index|L5208 converts an internal source-advancing edge into a smaller nonterminal integer cycle]].
Applying the supplier to a hypothetical least-maximum cycle would
contradict minimality. Conversely cycle exclusion makes the domain empty.
Thus the universal statement is equivalent to the target, not an
independently confirmed weaker keystone. Restricting it to least-maximum
countercycles has the same logical status.

## Verification and hard instances

The [[research/models_computation/finite_binary_carry_surgery/integer_seams|long-block construction]] repairs a
complete pair-graph failure at offset 13. Its output is integral at that
same offset, with every internal height checked. It does not prove the
unit assertion. At offset 5 the cycle through 23 has no positive-winding
component even in the full balanced graph. Native controls also retain
least nonterminal cycles without descending components.

From the repository root run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

Passing the finite evidence does not verify this open statement.

## Roadmap

A source-dependent forcing argument must couple the
[[theory/models_computation/L5210_seam_lattice_height_region/_index|exact lattice regions and all phase caps]]
around the full source. A nonempty region at one seam is insufficient;
the same source can have another empty region with the same long word.
The [[theory/models_computation/L5209_minimal_cycle_seam_rank/_index|explicit minimality rank]]
leaves a second exact formulation: bound its signed cyclic boundary sum.
Local totality and rank monotonicity are false, so these shortcuts cannot
supply that bound. The whole-source arithmetic remains unpaid. The
[[research/models_computation/finite_binary_carry_surgery/global_height_seams|global-height variant]]
has its own equivalent universal supplier. Its broader move class repairs
strict-order offset failures, without proving either unit supplier.
