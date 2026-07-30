---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j6_witness_kill
desc: |
  Exhaustive witness-kill of the j=6 area-3 candidate slices: all
  187,408 signed three-unit configurations re-enumerated, exactly 204
  candidate rows (|t| <= 3, band histogram 169/20/15), zero
  divisibility hits, every candidate killed by residues mod 2, 3, or 4
  -- zero survivors, no factoring of D_6 consumed.
tags: []
sources: []
created: 2026-07-30T00:26:53Z
updated: 2026-07-30T00:27:33Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j6_witness_kill

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j6_witness_kill/per_config.tsv|per_config.tsv]]: One row per candidate configuration: seams, signs, collapse, shift, t, remainder, killing modulus and both residues.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j6_witness_kill/result.json|result.json]]: Machine-readable counts: 187,408 enumerated, 204 candidates, kill histogram (mod 3: 68, mod 2: 20, mod 4: 116), zero survivors.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j6_witness_kill/run.stdout|run.stdout]]: Captured exact-run output of witness.py.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j6_witness_kill/witness.py|witness.py]]: The exhaustive re-enumeration and 2/3-residue witness ladder; exact integers only.

***

Exact-integer witness ladder on the route's j = 6 candidate branch.
`witness.py` re-enumerates all signed three-unit seam configurations at
level 6 under both collapse systems and all decreasing staircase shifts,
selects the least-|C| normalization, reproduces the 204-row candidate
set, and finds for each row the first exact 2^e/3^e residue witness
separating C from its only admissible quotient multiple t*D_6
(e <= 32 searched; all kills land at e <= 2). `per_config.tsv` holds
one row per configuration -- seams, signs, collapse, shift, t, remainder,
killing modulus and both residues. Zero survivors.
