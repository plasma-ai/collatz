---
name: theory/g0_cycles/L2929_rational_binary_rotation_supplier/evidence
desc: "A complete binary choice check, an independent residue recurrence, exact integer intervals and a repaired literal target."
tags: []
sources: []
created: 2026-10-27T12:03:02Z
updated: 2026-10-27T12:03:02Z
---

# theory/g0_cycles/L2929_rational_binary_rotation_supplier/evidence

[[theory/g0_cycles/L2929_rational_binary_rotation_supplier/_index|..]]

[[theory/g0_cycles/L2929_rational_binary_rotation_supplier/evidence/main.py|main.py]]: ...

***

`assets/guard.json` records the source's seventeen macro lengths, the
repaired rotation positions and a nearest binary lift. The source was
selected by an exact finite word search. That discovery search is not
required evidence: `main.py` rebuilds this one witness, its primitive
period, every literal row, and its height and denominator.

The replay covers every one of its 131072 binary choices by an integer
Gray traversal, checks the empty target residue by a separate cyclic
bitset recurrence, and reconstructs the additional-rotation target.
The prefix interval filter keeps actual integer candidates and all
intermediate bounds at the cleared forcing. Native sign and multiplier
controls are checked separately. These are complete finite calculations
for the retained source, not a uniform theorem about ordinary sources.
Runtime is normally seconds; all calculations use exact integers and
fractions, with explicit checks active under Python optimization.

Run from the repository root:
`uv run --no-sync python -O wiki/theory/g0_cycles/L2929_rational_binary_rotation_supplier/evidence/main.py`.
