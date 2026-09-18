---
name: theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants
desc: |
  The eighteen planted controls of the L497 refutation-charge review at
  c031baa02, filed as unified diffs against the frozen evidence/main.py:
  fifteen one-edit mutants that each trip at least one leg of the author
  evidence in quick mode, and three equivalent edits (right_endpoint_rule,
  ge_rule, probe_ge) that stay green by design; each is reconstructed with
  patch and run with --quick.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/_index|..]]

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/backward_swapped.patch|backward_swapped.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/backward_unreversed.patch|backward_unreversed.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/bad_prefix.patch|bad_prefix.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/both_special_cases.patch|both_special_cases.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/drop_breakpoint.patch|drop_breakpoint.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/drop_y_minus_1.patch|drop_y_minus_1.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/floor_negative.patch|floor_negative.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/ge_rule.patch|ge_rule.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/no_death_backward.patch|no_death_backward.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/no_death_forward.patch|no_death_forward.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/oversubtract.patch|oversubtract.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/planted_dip.patch|planted_dip.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/probe_ge.patch|probe_ge.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/recursion_off_by_one.patch|recursion_off_by_one.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/reversed_letter.patch|reversed_letter.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/right_endpoint_rule.patch|right_endpoint_rule.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/sweep_word_inverted.patch|sweep_word_inverted.patch]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/threshold_up.patch|threshold_up.patch]]: ...

***

**What these are.** Each file is the unified diff of one planted control
against the frozen `evidence/main.py` at `c031baa02` (byte-identical to
the committed file at this filing). The review's attack 4.3 made the
controls as one-edit copies of the author's program and ran each in
`--quick` mode; the report names the edits and the grade reruns them,
recording the number of failing checks each one trips. Twelve of the
copies are regenerated from the frozen program by `planted_controls.sh`
beside this folder, which applies the same substitutions; the other six
(`backward_swapped`, `backward_unreversed`, `both_special_cases`,
`ge_rule`, `oversubtract`, `planted_dip`) were made by hand and exist
only as these diffs.

**Reconstruction.** From the repository root, with a scratch file outside
the tree as the output:

```sh
patch -o <scratch>/<name>.py collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/main.py collatz/theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review_c031baa02/mutants/<name>.patch
uv run --no-sync python <scratch>/<name>.py --quick
```

**Expected outcomes (quick mode).** The fifteen controls exit 1 with the
failing-check counts the grade records: `drop_y_minus_1` (the y = -1 case
of the block rule dropped) 5, `both_special_cases` (y = -1 and y = 0 both
set to 1) 6, `reversed_letter` (the letter comparison reversed) 7,
`drop_breakpoint` (one breakpoint dropped, L blocks instead of L + 1) 6,
`floor_negative` (the negative-d floor off by one) 8, `no_death_forward`
(the forward DP keeps the excess-0 down child) 8, `no_death_backward`
(the backward covector keeps it) 4, `backward_swapped` (the covector's
letter cases swapped) 5, `backward_unreversed` (the covector read forward)
2, `planted_dip` (a dip planted in the covector output) 2,
`threshold_up` (the quick-mode threshold nudged to the control value) 1,
`bad_prefix` (the known N3 prefix corrupted) 1, `recursion_off_by_one`
(the survivor recursion reads the previous letter) 3, `oversubtract` (the
recursion's jump step drops the stay term) 7 and `sweep_word_inverted`
(the sweep regenerates the word inverted) 6. The three equivalent edits
exit 0: `right_endpoint_rule` evaluates every breakpoint from the left,
which lists the same block set rotated by one; `ge_rule` replaces the
rule by `cmp >= 0`, equal to it because `cmp == 0` occurs only at y = -1;
`probe_ge` uses `>=` in the brute-force survival test, which never
changes a count because m^a = 2^i never occurs. `mutant_probe.py` beside
this folder shows the rotation for `right_endpoint_rule` when given the
reconstructed copy's path.
