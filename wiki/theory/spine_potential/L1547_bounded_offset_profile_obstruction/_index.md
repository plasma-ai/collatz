---
name: theory/spine_potential/L1547_bounded_offset_profile_obstruction
desc: A positive finite profile with noncontracting prefix coefficients defeats every bounded fixed-slope matching-count correction.
tags: []
sources: []
id: L1547
statement: |
  For every real 0<alpha<1 and M>0 there is a finite literal parity
  word w, realized by a positive integer, all of whose homogeneous
  prefix coefficients 3^P/2^N are at least one, with this property:
  partition w into copies of 110 and one block 11 0^e. No assignment
  of offsets B with |B|<=M at all macro anchors and output words
  with the same length and odd count as their input macros satisfies
  y=alpha*x+B and all output affine transitions. The output choices
  may depend on the entire finite input. For alpha=17/36 and M=10,
  w=(110)^23 11 0^5 (110)^16 is one such word. The assertion does
  not force this word into one prescribed infinite divergent orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:27:29Z
---

# theory/spine_potential/L1547_bounded_offset_profile_obstruction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1547_bounded_offset_profile_obstruction/_proof|_proof]]: Complete author argument with exact integer guards and stated scope.

***

This closes the bounded-correction extension on the full stated finite
profile language. It leaves actual-source domain restriction, changing
output counts and unbounded or nonlinear corrections open.

**Standing.** Author-recorded, tier 0. The exact statement has a complete
author argument in [_proof.md](_proof.md); no independent review or Lean
verification is asserted. Its qualifications apply to every use.

**How to verify.** Read the stated proof and run the finite checks described
in the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/_index|profile-descent research page]]. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/main.py
```

The finite program is evidence for the specified finite classifications and
witnesses. General parameter assertions rest on the written arguments.

## Roadmap

The stated result is established at author standing. The research page names
the actual-source selection and original-prefix obligations it leaves open.
