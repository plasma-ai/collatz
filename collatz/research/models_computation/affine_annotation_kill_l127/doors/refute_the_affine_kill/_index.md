---
name: research/models_computation/affine_annotation_kill_l127/doors/refute_the_affine_kill
desc: |
  Walled refutation program against L127: rebuild the six-word
  certificates independently from the proof text, verify every
  side condition per witness, and re-run the exact infeasibility
  systems, extended to more rigs and moduli — plus the 2x2-subgrid
  honesty probe. All attacks agree with the theorem; the wall is
  the second-difference argument itself.
tags: []
sources: []
status: walled
created: 2026-07-23T17:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/affine_annotation_kill_l127/doors/refute_the_affine_kill

[[research/models_computation/affine_annotation_kill_l127/doors/_index|..]]

***

**Walled** (by
[[theory/models_computation/L127_affine_annotation_kill/_index|L127]]
itself; the brick is the theorem, and the attack program below
failed to breach it).

The refutation program: rebuild the certificates FROM THE PROOF
TEXT, not from the author's code — independent implementations of
the closed form, the strata, and the feasibility test — then attack
on three fronts. (1) Widen the family: certificates for m in
{3, 5, 7, 9}, both signs of b, across a broad modulus battery —
every six-point system remains exactly infeasible with every side
condition (dip, co-cell, constant k, the two-exponential identity,
N = s, k != 0 at b = -1) verified per witness. (2) The 2x2-subgrid
probe: drop one j-column from any certificate and the remaining
four points ARE affinely feasible — every subgrid, every
certificate. This is the honesty datum that localizes the kill: the
second difference needs three collinear exponential points, so any
refutation must attack Step 2's geometric progression, not the
witness data. (3) The census probe: over the FULL dip-word
population (not just crafted witnesses) to level 16 at rig (3, +1),
all 64 signature cells mod 4 are already infeasible for N — the
phenomenon is generic, not an artifact of witness selection. The
re-authored evidence carries all three fronts as standing legs
(independent bijection cross-check, subgrid feasibility, census).
