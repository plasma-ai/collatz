---
name: theory/spine_potential/paid_excursion/L9015_calibrated_cofactor_constant_lower_bound
desc: "An unchanged positive original forces the calibrated cofactor-price constant above 28.977338."
tags: []
sources: []
id: L9015
statement: |
  For the native shortcut map, m=2^3988*407-1 at u=4084 has
  o_u=4065, every nonzero prefix coefficient greater than one, and u=0 mod 4.
  Its ratio R to the C=1 right side of L8995 satisfies
  R^40=3^3080/[2^3840*(408*4085)^41] and
  28.977338<R<28.977339. Thus any universal C in L8995 must satisfy
  C>=R. This refutes C=1, not the existential constant in L8995.
status: proved
tier: 0
depends_on: [L8995]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:08:13Z
---

# theory/spine_potential/paid_excursion/L9015_calibrated_cofactor_constant_lower_bound

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9015_calibrated_cofactor_constant_lower_bound/_proof|_proof]]: Proof and exact witness of L9015.

***

The source decomposition is a=3988, b=0, d=407. The complete
forced odd run and the post-run word are evaluated at this unchanged
original. No new-source admission is used.

**Dependency role.** [[theory/spine_potential/paid_excursion/L8995_calibrated_source_core_price/_index|L8995 defines the candidate cofactor charge and its existential constant]].
The proposition gives a necessary lower bound on that constant; it does
not use or assert the truth of the open universal inequality.

## Verification

Author-recorded proof; no independent verification tier is asserted.
Read [the argument](_proof.md). From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/arithmetic/evidence/main.py`.
The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|exact evidence]]
states the finite coverage and retains every required witness. Computation
does not replace the general mathematical argument.

## Roadmap

The finite lower bound leaves L8995 open. Three further exact
cofactor witnesses and all prior finite controls are retained with the
proof. A uniform constant, or an unbounded family of required constants,
remains to be established.
The [[research/spine_potential/paid_excursion/arithmetic/_index|arithmetic supplier analysis]]
places this result in the whole-target sketch.
