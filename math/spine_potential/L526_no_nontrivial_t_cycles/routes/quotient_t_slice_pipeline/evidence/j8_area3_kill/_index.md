---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill
desc: |
  Definition-first exact kill of the j=8 area-3 branch: all
  8*C(665,3) = 390,339,040 formal signed three-seam configurations at
  convergent level j = 8 scanned against D_8 = 2^1054 − 3^665 --
  388,578,112 non-wrap via an exact 2+1 lookup in 877,812 queries (all
  1,328 signed increments distinct mod |D_8|), 1,760,928 wrap directly
  -- ZERO divisibility survivors, coverage counters summing to the
  full census, 2,003 word-rebuild comparisons mismatch-free. Includes
  the falsified-and-retracted fixed-unit wrap identity's audit driver
  (exits 1 as documented; the retraction is part of the record). Three
  planted controls (planted_hit, drop_wrap, bad_wrap_scale) exit 1.
tags: []
sources: []
created: 2026-07-30T17:33:52Z
updated: 2026-07-30T17:46:02Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill/j8_direct_rho_output.json|j8_direct_rho_output.json]]: Machine-readable counts: 390,339,040 represented configurations equal to the expected all-cyclic census, 1,328 distinct non-wrap increment residues with multiplicity 1, zero survivors, zero semantic-audit mismatches.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill/j8_direct_rho_run.log|j8_direct_rho_run.log]]: Captured run transcript of j8_direct_rho_scan.py.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill/j8_direct_rho_scan.py|j8_direct_rho_scan.py]]: The definition-first exhaustive scan: exact 2+1 lookup on the non-wrap triples, exact wrap-rescaling formula on the wrap triples, direct word-rebuild semantic audit; exact integers only.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill/j8_formula_audit.py|j8_formula_audit.py]]: The falsified fixed-unit wrap identity's audit driver -- expected to exit 1; retained so the retraction is reproducible, not a verification dependency.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill/j8_formula_audit_output.json|j8_formula_audit_output.json]]: The recorded falsification: status fail, one D1/direct-rho mismatch at a wrap-seam sample (seams 239, 414, 665).

[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill/j8_subtorus_classification|j8_subtorus_classification]]: The definition-first reduction note for the j = 8 area-3 kill: every
one of 8*C(665,3) = 390,339,040 formal signed three-seam
configurations at convergent level j = 8 has nonzero rho residue
modulo D_8 = 2^1054 − 3^665 — zero survivors. The classification
evaluates the literal Bohm-Sontacchi numerator under seam moves (no
candidate D1 collapse consumed): 388,578,112 non-wrap triples by an
exact 2+1 lookup in 877,812 queries (the 1,328 signed increments are
pairwise distinct mod |D_8|), 1,760,928 wrap triples by the exact
wrap-rescaling formula; disjoint censuses summing to the full count;
2,003 direct word-rebuild comparisons mismatch-free. Carries the
retraction of the falsified fixed-unit wrap identity. Exact finite
computation at j = 8 only.

***

Exhaustive definition-first kill of the route's `j = 8` area-3 branch.
`j8_direct_rho_scan.py` evaluates the literal Böhm--Sontacchi numerator
under seam moves (the candidate D1 collapse is consumed at no point):
the exceptional-subtorus classification is definition-first (each
non-wrap move touches one prefix height -- contributions add exactly;
the wrap move is one global rescaling), and the exact census scans all
8·C(665,3) = 390,339,040 signed configurations -- 388,578,112 non-wrap
via an exact 2+1 lookup in 877,812 queries (legitimate because all
1,328 signed increments are distinct mod |D_8|), 1,760,928 wrap
directly -- with ZERO divisibility survivors, coverage counters summing
to the full census, and 2,003 word-rebuild comparisons mismatch-free.
The scan includes letter-invalid configurations, so it is strictly
stronger than the letter-valid branch the route needs. Read from
`j8_direct_rho_output.json`: `survivor_count 0`,
`represented_configurations 390339040` equal to
`expected_all_cyclic_configurations`,
`distinct_nonwrap_increment_residues 1328` with
`max_single_increment_multiplicity 1`,
`semantic_audit_mismatch_count 0`. The three planted controls must
exit 1: `planted_hit` (plants a survivor), `drop_wrap` (coverage
assertions fail), `bad_wrap_scale` (the direct-definition semantic
audit fails).

**Retraction preserved here.** An earlier, stronger assertion -- that
the absolute-coordinate D1 representative equals one FIXED unit times
direct rho across the wrap -- is **false**; its falsification is
preserved in `j8_formula_audit_output.json`, and the audit driver
`j8_formula_audit.py` exits 1 as documented (it is expected to fail and
is not a main check). Lemma AC asserts divisibility equivalence only
after a wrap-dependent unit/shift. The definition-first route does not
consume the retracted step at any point; the retraction is part of the
record.
