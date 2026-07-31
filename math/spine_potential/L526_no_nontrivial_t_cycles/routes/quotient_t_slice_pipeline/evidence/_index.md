---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence
desc: |
  Evidence for the quotient/t-slice route: the independent exact
  re-derivation of the quotient-zero table.
tags: []
sources: []
created: 2026-07-29T23:09:21Z
updated: 2026-07-30T17:46:02Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j5_witness_kill/_index|j5_witness_kill/]]: Exhaustive witness-kill of the j=5 area-3 candidate slices: all
85,280 signed three-seam configurations re-enumerated route-faithfully
(D1 collapse only -- the D2 system applies only at a_j = 1 levels and
a_5 = 3), exactly 3,534 candidate rows reproduced, zero divisibility
hits, every candidate killed by residues mod 2^e or 3^e with e <= 4
-- zero survivors, no factoring of D_5 consumed.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j6_witness_kill/_index|j6_witness_kill/]]: Exhaustive witness-kill of the j=6 area-3 candidate slices: all
187,408 signed three-unit configurations re-enumerated, exactly 204
candidate rows (|t| <= 3, band histogram 169/20/15), zero
divisibility hits, every candidate killed by residues mod 2, 3, or 4
-- zero survivors, no factoring of D_6 consumed.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill/_index|j8_area3_kill/]]: Definition-first exact kill of the j=8 area-3 branch: all
8*C(665,3) = 390,339,040 formal signed three-seam configurations at
convergent level j = 8 scanned against D_8 = 2^1054 − 3^665 --
388,578,112 non-wrap via an exact 2+1 lookup in 877,812 queries (all
1,328 signed increments distinct mod |D_8|), 1,760,928 wrap directly
-- ZERO divisibility survivors, coverage counters summing to the
full census, 2,003 word-rebuild comparisons mismatch-free. Includes
the falsified-and-retracted fixed-unit wrap identity's audit driver
(exits 1 as documented; the retraction is part of the record). Three
planted controls (planted_hit, drop_wrap, bad_wrap_scale) exit 1.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/quotient_zero_rederivation/_index|quotient_zero_rederivation/]]: Independent exact enumeration reproducing the quotient-zero table:
area-2 residuals 0 at j=5..8, area-3 residual/t-bound 3534/17 (j=5),
204/3 (j=6), 0/37,829,760 (j=7); zero divisibility hits -- slices are
candidate slices. Built from the entry and corpus alone.

***

One folder: the independent re-derivation of the measured
trichotomy table (quotient-zero forcing, candidate t-slices).
