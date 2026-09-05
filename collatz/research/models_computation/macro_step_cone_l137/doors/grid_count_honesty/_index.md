---
name: research/models_computation/macro_step_cone_l137/doors/grid_count_honesty
desc: |
  Walled process door: the claim's history contains a
  grid-completeness incident — a 32-of-32 certificate count was
  once asserted while the true on-disk state was 30 certificates
  (one heavy mode pair decided but untracked, one pair not yet
  run). The wall is procedural: the standing count is enforced by
  the evidence's inventory check, which recounts the committed
  certificates against the LP-decided cell set on every run.
tags: []
sources: []
status: walled
created: 2026-07-23T17:57:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/macro_step_cone_l137/doors/grid_count_honesty

[[research/models_computation/macro_step_cone_l137/doors/_index|..]]

***

**The incident.** During the original development of this claim, a version of
the write-up asserted all 32 grid cells decided with certificates while the true
state was 30: one heavy mode pair had completed UNSAT but its two certificates
were not tracked on disk, and the j%16 pair had not run at all — a forced
checkpoint had cut the search short. The gap was discovered exactly the way it
should be: the standalone certificate checker counted 30 certificates where the
prose said 32. The count was corrected, the recovered pair was re-verified and
committed, and the j%16 pair is closed by theorem rather than by LP (see the
[[research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals/_index|jmod16_direct_duals]]
door). Per-cell claims for decided modes were never affected — each cell carries
its own dual and checker pass.

**The wall.** Procedural, not mathematical: the statement of record
now asserts exactly 30 LP-decided cells plus 2 by-theorem cells,
and `evidence/main.py` enforces the inventory — exactly one
certificate per LP-decided cell, the j%16 pair absent by design —
on every run, in quick and full modes alike. A count-versus-disk
drift of the same kind cannot recur silently. The lesson this door
preserves: never let a grid-completeness claim outrun the
certificate directory; the count lives with the certificates, not
with the prose.
