---
name: theory/g0_cycles/unit_support/L10153_local_pell_screening/evidence
desc: |
  Exact local junction witnesses, rational quartic identities, mirror classifications and linked seed-defect controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:21:12Z
---

# theory/g0_cycles/unit_support/L10153_local_pell_screening/evidence

[[theory/g0_cycles/unit_support/L10153_local_pell_screening/_index|..]]

[[theory/g0_cycles/unit_support/L10153_local_pell_screening/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L10153_local_pell_screening/evidence/main.py

The default run checks every declared witness and finite domain for L10153-L10156.
It uses Python integer and rational arithmetic and SymPy for exact polynomial
identities and factorizations. All dependencies are in the repository environment.
Allow about a minute. Outputs are disposable and written only under `output/`.

[[theory/g0_cycles/unit_support/L10153_local_pell_screening/_index|L10153 states the local-screening counterexamples]];
[[theory/g0_cycles/unit_support/L10154_pell_quartic_denominators/_index|L10154 states the field and denominator results]];
[[theory/g0_cycles/unit_support/L10155_seeded_mirror_obstructions/_index|L10155 states the finite-minimum mirror classifications]];
[[theory/g0_cycles/unit_support/L10156_linked_padding_defects/_index|L10156 states the exact padding identities]].

The near-height witness uses fixed integer indices and exact logarithm enclosures;
no floating-point proposal is a premise. The primitive-prime witness verifies first
odd zero indices, valuations, fundamentality and both actual lifted equations.
The two-Pell controls verify polynomial identities and rational additions, not an
integral-point classification. The mirror checks resolve every required starting
integer below its proved minimum bound, and fail on an unresolved trajectory.
The padding checks include 27,300 event identities, one two-cut witness and three
whole-old-conductor controls. No conditional S-unit completeness is consumed.

All checks remain active under Python optimization. Passing them is an author
check, not independent verification of the infinite statements or of L526.
