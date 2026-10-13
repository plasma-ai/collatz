---
name: research/models_computation/macro_step_cone_l137/doors/grid_count_honesty
desc: |
  Walled process door: the claim's grid count lives with its
  certificates, not with its prose. The wall is procedural: the
  standing count is enforced by the evidence's inventory check,
  which recounts the committed certificates against the LP-decided
  cell set on every run.
tags: []
sources: []
status: walled
created: 2026-07-23T17:57:00Z
updated: 2026-10-07T21:10:42Z
---

# research/models_computation/macro_step_cone_l137/doors/grid_count_honesty

[[research/models_computation/macro_step_cone_l137/doors/_index|..]]

***

**The count.** Each LP-decided cell carries its own dual and checker pass, so
per-cell claims for decided modes do not rest on the grid count. The j%16 pair
is closed by theorem rather than by LP (see the
[[research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals/_index|jmod16_direct_duals]]
door).

**The wall.** Procedural, not mathematical: the statement of record
asserts exactly 30 LP-decided cells plus 2 by-theorem cells,
and `evidence/main.py` enforces the inventory — exactly one
certificate per LP-decided cell, the j%16 pair absent by design —
on every run, in quick and full modes alike. A count-versus-disk
drift cannot pass silently. The rule this door keeps: never let a
grid-completeness claim outrun the certificate directory; the count
lives with the certificates, not with the prose.
