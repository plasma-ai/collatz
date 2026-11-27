---
name: theory/g1_tower/L3965_nonconvex_full_content_image/evidence
desc: "Exact nonconvex endpoint images, full odd saturation, and fully paid primitive witnesses."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:16:13Z
---

# theory/g1_tower/L3965_nonconvex_full_content_image/evidence

[[theory/g1_tower/L3965_nonconvex_full_content_image/_index|..]]

[[theory/g1_tower/L3965_nonconvex_full_content_image/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3965_nonconvex_full_content_image/evidence/main.py`.
The driver regenerates every contact, kernel, source residue, image, minimum
and complete primitive coefficient witness from the exact inputs in its
source. Output under `output/` is disposable and is never a premise.
All checks remain active under `python -O`.

The default run includes:

- Three integer Smith constructions compared exactly with independently
  reconstructed rational-lift minima. Their full powers of three and
  complete image gcds are retained.
- Sixty rectangles on the affine, P2, TM and bounded-defect words, with
  58 nonsingular systems and two explicit singular systems; 16 interval
  systems; and 20 exact real-axis comparisons.
- Deterministic arbitrary-depth, arbitrary-gap cases; complete shallow
  bursts; even corridors; irregular gaps; and an original prefix `11`.
- A tied-endpoint counterexample with determinant cutoff 37 but actual
  source-value cutoff 34.
- The complete seed-seven preperiod, the nonconstant $3x-1$ cycle through
  17, and the three constant signed/multiplier controls. Exact zeros are
  recorded as zeros, never as infinite useful gain.

`--quick` retains both repaired late-span systems, the tied counterexample,
the real-axis checks, a shallow burst, seed seven and the signed controls.
The implementation uses the existing exact minimum enumeration and Smith
utilities in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence/_index|primitive-content evidence]],
and reconstructs the complete original lift separately.

These are author checks of the stated finite examples and algebraic
identities. The written proof carries the universal theorem. They give
neither independent verification nor a cofinal height estimate.
