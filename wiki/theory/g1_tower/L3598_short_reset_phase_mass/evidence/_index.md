---
name: theory/g1_tower/L3598_short_reset_phase_mass/evidence
desc: Exact complete-word checks and finite controls for the short-reset phase selector; the infinite conclusion rests on the written proof.
tags: []
sources: []
created: 2026-10-27T11:05:00Z
updated: 2026-10-27T11:05:00Z
---

# theory/g1_tower/L3598_short_reset_phase_mass/evidence

[[theory/g1_tower/L3598_short_reset_phase_mass/_index|..]]

[[theory/g1_tower/L3598_short_reset_phase_mass/evidence/main.py|main.py]]: Exact finite complete resets, geometric depth growth, phase normalization and adjacent affine elimination.

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g1_tower/L3598_short_reset_phase_mass/evidence/main.py
```

The same command with `python -O` retains every check. The driver uses the
shared evidence harness and exact integers and fractions; it writes
disposable `output/checks.json`, or uses the supplied `--outdir`.

The declared domain follows seeds 2 through 256 to the first visit to one,
with a checked ceiling of 4096 shortcut steps. For each pair of maximal
odd-run anchors at most eight anchor intervals apart, it reconstructs the
complete stretch, retaining intervening shallow runs. It verifies the
ordinary-integer reset, strict even-count bound and, when the local exit
clearance holds, the exact rational growth comparison for a bad reset.
These local-clearance tests do not assert global pd status.

For each consecutive reset prefix it keeps the same original bank, checks
the adjacent affine determinant, and verifies that the good final toll is
a singleton after exact inverted-phase merging. The determinant test also
records the limit of an elementary auxiliary: eliminating two adjacent
affine rows leaves a nonzero constant; full primitive normalization gives
one, rather than a new gain.

Two large-gap controls construct the least positive integer realizing
`1^D 0 1^D 0^g 1^d 0`, with D=6, s=0 or 1,
g=2*3^(D+s-1) and d=(2g+D)/3. They check bad resets with
v3(2^g-1)=D+s and the required depth increase. Each control has its own
finite seed; it is not an infinite H1 orbit. Finite geometric blocks check
the discarded-tail bound separately. Exact power comparisons check the
logarithm constants and the multiplier-five sign reversal, and bounded
control cycles are preserved.

The all-order depth-mass conclusion is proved in the
[written argument](../_proof.md), using L1452's fixed-integer concentration
premise. No finite check supplies that premise or changes the claim's tier.
