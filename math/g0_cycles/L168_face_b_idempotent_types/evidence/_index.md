---
name: g0_cycles/L168_face_b_idempotent_types/evidence
desc: |
  Machine evidence for L168: honest order computation, window
  affine action and squaring cross-validated on live orbits (both
  maps, direct dynamics + symbolic composition), the idempotency
  characterization against the definition, the level-3 boundary
  witness, anchor data with LTE sharpness, exact multiplicity
  equalities at kappa in {6, 8}, twin mirror counts, the
  descent-entry zero control, level-4 coarseness, and random-orbit
  null consistency. Big-int/Fraction arithmetic only; ~2 s.
tags: []
sources: []
created: 2026-07-23T17:48:28Z
updated: 2026-07-28T10:09:56Z
---

# g0_cycles/L168_face_b_idempotent_types/evidence

[[g0_cycles/L168_face_b_idempotent_types/_index|..]]

[[g0_cycles/L168_face_b_idempotent_types/evidence/main.py|main.py]]: Re-derives
the window algebra, the idempotency characterization, the anchor lemma data with
its multiplicity equalities, the twin mirror, and the E2 null-consistency slice,
all in exact arithmetic. Exit 0 = green; --quick trims the random-window sweep.

***

One driver, no committed output: every number in the claim page's
tables (multiplicities, boundary witnesses, null counts) is
recomputed at run time from the definitions, so a green exit is the
whole evidentiary content. Claim-local helpers live in `util/`
(excluded from wiki indexing by design).
