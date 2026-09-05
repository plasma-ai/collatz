---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/evidence/j5_witness_kill
desc: |
  Exhaustive witness-kill of the j=5 area-3 candidate slices: all
  85,280 signed three-seam configurations re-enumerated route-faithfully
  (D1 collapse only -- the D2 system applies only at a_j = 1 levels and
  a_5 = 3), exactly 3,534 candidate rows reproduced, zero divisibility
  hits, every candidate killed by residues mod 2^e or 3^e with e <= 4
  -- zero survivors, no factoring of D_5 consumed.
tags: []
sources: []
created: 2026-07-30T03:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/evidence/j5_witness_kill

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/evidence/j5_witness_kill/per_config.tsv|per_config.tsv]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/evidence/j5_witness_kill/result.json|result.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/evidence/j5_witness_kill/witness_j5.py|witness_j5.py]]: ...

***

Exact-integer witness ladder on the route's j = 5 candidate branch.
`witness_j5.py` re-enumerates all 85,280 signed three-seam
configurations at convergent level j = 5 with the D1 collapse alone --
route-faithful: the route's recorded implementation enables its D2
system only at `a_j = 1` levels, and `a_5 = 3` (a first cross-level run
that enabled D1+D2 at j = 5 did not reproduce the candidate count; that
discrepancy is an implementation fact about the crude generalization,
recorded here so nobody re-walks it, and says nothing about the
route's mechanism). The run reproduces exactly the 3,534 candidate rows
of `evidence/quotient_zero_rederivation/` (band bound |t'| <= 17),
finds zero direct divisibility hits, and kills every candidate by the
first separating modulus in the bounded ladder {2^e, 3^e}: 1,067 by
mod 2, 142 by mod 4, 118 by mod 8, 1,471 by mod 3, 410 by mod 9, 290 by
mod 27, 36 by mod 81 -- ZERO survivors, no factoring of D_5 consumed.
With `evidence/j6_witness_kill/` this closes both bounded exceptional
t-slices the trichotomy names; the remaining scan branch is j = 8
(exceptional-subtorus classification first, then the raw enumeration
only if the classification leaves residue).
