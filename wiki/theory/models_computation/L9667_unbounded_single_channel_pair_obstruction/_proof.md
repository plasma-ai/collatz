---
name: theory/models_computation/L9667_unbounded_single_channel_pair_obstruction/_proof
desc: "A complete 1296-element group has no normalized single or pair in the forbidden band."
tags: []
sources: []
created: 2026-10-29T01:25:00Z
updated: 2026-10-29T01:25:00Z
---

# theory/models_computation/L9667_unbounded_single_channel_pair_obstruction/_proof

***

## An unbounded single-channel pair obstruction

This is an exact obstruction to a pointwise repair, not a complete word.
Let D=5, H=4670029=7*13*19*37*73 and a=(5+2H)/5=9340063/5.
The a-1 family has S=2 and this H. Both 2^36 and 3^36 are one modulo H;
the complete group has 1296 elements, all produced by 0<=r,s<36.

Lift the orbit 5G modulo H to its unique odd representatives modulo 2H.
The least absolute representative has magnitude five. Its smallest circular
gap is ten. The finite group enumeration is retained in
`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/util/point_pair_obstruction.py`; it is small and complete, not a depth screen.

Why this checks all normalized affine images: every such image has odd
primitive numerator z in 5G modulo H. Its odd residue modulo 2H is in
the listed set. Therefore any nonzero even difference has magnitude at
least the minimum circular gap. Conversely a circular gap is attained by
two odd lifts; adding a common multiple of 2H makes both prime to three,
since at most two of the three choices are forbidden. The full mixed
family realizes each resulting primitive numerator by the mixed-group attainment theorem. Thus the exact least nonzero literal pair gap is 10/5=2.

The other shift has H=778339, group size 31944, single minimum five and
pair minimum two. It repairs this point. Consequently the example refutes
neither the both-shift pair supplier nor complete-source selection.

## Dependency and verification

[[theory/models_computation/L9665_mixed_affine_two_fibre_constructor/_index|Mixed-orbit attainment]] identifies every primitive odd lift with
a member of the full affine family. The retained enumeration starts at the
class of five and closes under multiplication by two and three until no new
class is obtained. It checks all 1296 classes and their cyclic odd-lift gaps.
The exact powers 2^36 and 3^36 modulo H also give the finite 36 by 36
enumeration. Both describe the same group, rather than a depth prefix.
The other shift has pair numerator gap two, so this claim excludes neither
both-shift selection nor complete-source selection.
