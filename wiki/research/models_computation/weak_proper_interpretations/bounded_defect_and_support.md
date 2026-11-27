---
name: research/models_computation/weak_proper_interpretations/bounded_defect_and_support
desc: "Finite lattice and sparse min-plus exclusions, their exact failed shortcuts, and the construction boundary."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-11-17T00:21:39Z
---

# research/models_computation/weak_proper_interpretations/bounded_defect_and_support

***

## Finite bounded-defect values

[[theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word/_index|The vector bounded-word lemma]]
proves that a zero fair-rate finite vector of bounded concatenation defect
has an infinite word with all prefix values bounded. Consequently uniform
properness of a finite min/max lattice expression forces strictly positive
fair lattice rate, even when no individual coordinate is proper.

[[theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction/_index|The finite lattice exclusion]]
combines this with actual unit inverse periods and an odd expanding segment.
It covers complete real min-plus and max-plus matrices with their topical
readouts and bounded normalized spread, as well as finite lattice combinations
of their scalar values. An arbitrary readout on a compact state is not covered.
Nor does a finite min/max presentation imply bounded spread: the map
(x,y)->(min(x,y),max(x,y)+1) sends (0,0) to (0,n) after n steps.

## Why sparse support requires both endpoints

[[theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary/_index|Two exact selector automata]]
show that the globally cheapest accessible nonkilling component need not
govern an inverse-source word. A first-bit selector costs L or 2L. A
terminal selector costs L on even integers and 2L on odd integers, so
every positive-depth odd inverse source misses its cheap component.
Both are proper and neither is weak. They refute a support-only inference.

The replacement in [[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|the arbitrary-support real min-plus exclusion]]
keeps the occupied principal rows of a minimal support idempotent, their
nonkilling components, and their ability to reach the actual terminal
suffix. Every such component has one common fair-word rate for all finite
entries. A support-aligning word and a fixed low suffix then match an
actual source's minimal eligible rate to a target's lower rate.

The arithmetic uses parity blocks U=10110110 and W=10110110110 after
an arbitrary fixed parity prefix. Their residues always have low byte
249 if that prefix is omitted: occurrence of a binary word somewhere
does not prescribe a least-significant word. The canonical consumer
permits the needed arbitrary prefix. No assertion is made that the same
repair respects a guarded or modulo-three rewrite subsystem.

The proof derives the common-entry-rate estimate, terminal configuration
bound, and window smoothing explicitly. The finite tests exercise support
monoids, aligning words, fixed-suffix positive-integer orbits, and exact
swap identities. They do not verify the asymptotic arguments. These
three proof interfaces are appropriate subjects for focused scrutiny.

## What follows for the whole sketch

These are format exclusions at author standing, not a boundedness proof.
The complete algebraic min-plus example still disproves automatic finite
control, but changing its matrices cannot evade the stated real min-plus
exclusion. The [[research/models_computation/weak_proper_interpretations/counter_construction|counter construction]]
uses a different dynamics class, which [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]] excludes.

[[theory/models_computation/weak_proper_interpretations/L5343_infinite_family_rate_boundary/_index|The infinite-family counterexample]]
also prevents extending the finite lattice proof merely by citing a common
defect bound. The functions j+L/j have defect zero and a proper infimum,
but their rates have infimum zero. That infimum fails 3->5, so the
counterexample leaves the weak infinite-family question open.
