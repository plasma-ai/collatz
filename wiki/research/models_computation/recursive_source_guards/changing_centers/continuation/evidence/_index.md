---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/evidence
desc: "Exact finite witnesses for L10008-L10011 and the continuation repairs; no universal bank-height or integer-exclusion claim is tested."
tags: []
sources: []
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/evidence

[[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/main.py|main.py]]: ...

***

## Checked scope

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/main.py
```

The entry point uses only Python integers and fractions and the repository
Checker. The same checks run under `python -O`; no theorem check
is a bare assertion. Expected runtime is under a minute, with memory below
one GiB. There is no reduced mode, external paper dependency, or generated
input needed to replay it.

The exact assets were obtained by native integer trajectory searches and
then checked from their specified starting integers. They are witnesses,
not cached success receipts. The entry point recomputes:

- Both branches and original guards of the unmerged clock-18 trap, the
  complete D_18 exclusion, the complete G_16 exclusion for the post-exit
  hole 33095, and three positive finite hole lifts through their actual exit.
- The j=68 absolute-height counterexample, its exact native word and first
  cap violation, and absence of formal merger at every clock through 1369
  over the complete range of 2739 possible offsets.
- All twelve fixed-original relative sub-banks -128<=d<=128 through their
  recorded payments, including each peak minimum, minimizing state and
  number of switches. It checks the stronger finite bound min H<=A^32.
- The long payment at (3489,15), the earlier paired loop and actual exit,
  every first-exit relation, and positivity of the original carry.
- All 75 exact lattice basis and primitive rational certificates, their
  first crossing clocks, and the stated coarse height intervals.
- The two native seven-letter cylinders, the fixed finite positive block
  witnesses through their exits, and every branch word at depths 4,8,12,
  including the exact least positive lift at each depth.
- The relative recurrence against 18600 full-integer transitions, positive
  control cycles of 3x-1 and 5x+1, and scalar and slope-order counterexamples.

The proofs, not finite replay, give the all-clock rational grammar cutoff,
universal guard propagation, conditional consumers, and the exact binary
block reduction. The evidence does not prove general entry, universal
relative-height control, pointwise floor crossing, or GE_bin. The long
payment is not claimed to be the first over all offsets. The bank peaks
refer to the stated sub-bank, not a minimum over every affordable donor.

The owning [continuation argument](../_index.md) links the claim cards and
their standing. These are author checks, not an independent verification.
