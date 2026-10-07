---
name: research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals
desc: |
  Door, mostly closed: verifying Farkas duals for both j%16 grid
  cells live in this tree — a fresh-context verifier's independent
  encoder and exact simplex, committed verbatim under
  evidence/verify/ as a frozen verify leg, re-run whenever this
  claim's verification is reassessed.
  The pair's decision of record stays by-theorem. Remaining delta:
  the statement-level recount of the grid as 32 certificate-backed
  cells, which amends the statement of record and so waits on a
  fresh verdict.
tags: []
sources: []
status: open
created: 2026-07-23T17:58:00Z
updated: 2026-10-07T20:49:53Z
---

# research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals

[[research/models_computation/macro_step_cone_l137/doors/_index|..]]

***

**The gap.** The j%16 pair (D and D') is the one part of the grid
whose emptiness rests on prose theorems —
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
Corollary S through
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]'s
localization on D, L138's D' corollary on D' — rather than on a
committed Farkas dual. The
author-side exact simplex on that pair was abandoned after repeated
attempts did not finish in the time allowed: the j%16 systems are the
largest in the grid (the sub-cone split multiplies rows by the
modulus, and Bland's rule on the resulting system is slow in exact
arithmetic).

**Why the by-theorem route is sound but weaker in kind.** The
theorem decision is unconditional and needs no LP; but it makes the
pair's emptiness depend on two prose theorems where the other
thirty cells each carry a finite, independently checkable
certificate. A uniform certificate-backed grid is strictly better
for a verifier: one checker, no prose in the loop.

**What is on disk.** During the fresh-context refutation review
that the claim card describes (no report, grade or verification
record of it is retained, so the claim stands at tier 0) an
independent implementation (own encoder, own exact simplex, own
Farkas checker — all frozen before author contact) produced
verifying duals for both j%16 systems in seconds. Those artifacts
are committed verbatim in this tree under `evidence/verify/`: the
wrapper regenerates both 212-row systems from the preserved encoder, diffs
labels and shapes against the pinned records, re-checks the three
dual conditions in exact arithmetic, and rejects a corrupted dual
— a frozen verify leg, re-run whenever this claim's verification is
reassessed. The pair is therefore certificate-backed by an independent
committed route.

**What separates this from fully closed.** The statement of
record deliberately says "no direct LP dual for that pair is among
the committed certificates" (its wording since a 2026-10-07
correction) ABOUT THE COMMITTED AUTHOR PIPELINE, whose cert inventory is
30 by design and whose evidence asserts exactly that. Upgrading
the statement to a uniformly certificate-backed 32-cell grid —
either by finishing an author-pipeline solve (better pivot rule,
warm start from the j%12 support pattern) or by incorporating the
independent duals into `assets/certs/` with the inventory and
prose recounted — amends the statement of record, so it waits on a
fresh verdict for the amended wording. Until then the by-theorem
route remains the decision of record.
