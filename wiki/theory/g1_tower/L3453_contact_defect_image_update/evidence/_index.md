---
name: theory/g1_tower/L3453_contact_defect_image_update/evidence
desc: Complete contact quotients, actual coefficient lifts and an odd-saturation source-phase control.
tags: []
sources: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3453_contact_defect_image_update/evidence

[[theory/g1_tower/L3453_contact_defect_image_update/_index|..]]

[[theory/g1_tower/L3453_contact_defect_image_update/evidence/main.py|main.py]]: ...

***

The default driver checks four binary or irregular contact transitions,
three periodic transitions, and the zero-defect and rank-drop cases. It
constructs full integral kernels by unimodular restrictions, then checks
rational dimension and integral primitivity independently of the construction.
Every retained image correction has an actual integral coefficient lift.

The finite phase witness in `assets/phase.json` gives the complete source
kernel and image. The driver checks its actual positive shortcut prefix.
The shared exact routines in `util/exact.py` are also used by L3454-L3458.
The binary source definition is imported from the retained L3450 evidence.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3453_contact_defect_image_update/evidence/main.py
```

These are author checks, not an independent verification. The default run
takes a few seconds for this finite collection on the development machine.
The `--quick` option runs the same finite checks. The driver writes no
success cache and returns a nonzero exit status on a failed check, including
under Python optimization.
