---
name: research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence
desc: |
  Executed witnesses for the door's repaired clause 1 and its walls:
  the exit and block-level censuses with independent
  re-implementations and the dip analysis, the saturated flat family
  driver with its orbit-replaying control, the cheap-window run-cap
  disproof, the menu-resolution and polynomial-classification
  machine faces, the radical-currency slack checks, the Psi-form bar
  calibrations, and the pd-stream census recount — exact integers,
  mutation-controlled.
tags: []
sources: []
created: 2026-07-29T20:45:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/bar_currency_witness.py|bar_currency_witness.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/block_census.py|block_census.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/dip_aggregate.py|dip_aggregate.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/dip_dedupe.py|dip_dedupe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/dip_mechanism.py|dip_mechanism.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/dip_realized.py|dip_realized.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/escape_ii_pricing.py|escape_ii_pricing.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/exit_price_probe.py|exit_price_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/indep_census.py|indep_census.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/indep_census_blockexits.py|indep_census_blockexits.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/indep_controls.py|indep_controls.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/indep_pilot_and_pd.py|indep_pilot_and_pd.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/independent_census_control.py|independent_census_control.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/independent_flat_family_control.py|independent_flat_family_control.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/iterated_staircase_witness.py|iterated_staircase_witness.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/menu_resolution_check.py|menu_resolution_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/multiblock_toll_probe.py|multiblock_toll_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/newprime_rate_probe.py|newprime_rate_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/pd_stream_census_recount.py|pd_stream_census_recount.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/polynomial_classification_check.py|polynomial_classification_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/psi_lock_on_real_orbits.json|psi_lock_on_real_orbits.json]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/psi_lock_on_real_orbits.py|psi_lock_on_real_orbits.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/radical_rate_slack.py|radical_rate_slack.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/saturated_flat_family.py|saturated_flat_family.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/saturation_lemma_probe.py|saturation_lemma_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/seed_digits_of_cell_words.json|seed_digits_of_cell_words.json]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/seed_digits_of_cell_words.py|seed_digits_of_cell_words.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/size_wall_probe.py|size_wall_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/staircase_counterexample.py|staircase_counterexample.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/staircase_counterexamples.json|staircase_counterexamples.json]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/stretch_ledger_check.py|stretch_ledger_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence/tight_face_pinch.py|tight_face_pinch.py]]: ...

***

Every driver here runs in exact integer or rational arithmetic and
carries mutation controls; each prints its own run line and a green
verdict. Census figures the door quotes are paired with shared-nothing
independent re-implementations, and the JSON and TSV artifacts a run
writes under `output/` carry zero evidentiary weight — re-run to
verify.

`block_census.py` and `indep_controls.py` import `sympy` (`factorint`
and `n_order`), from the repository's `evidence` dependency group. From this
evidence directory:

```sh
uv run --no-sync python block_census.py \
  --output output/block_census_results.json
uv run --no-sync python indep_controls.py
```

The census writes its JSON and the three TSV tables beside the named
output; both runs take seconds. `dip_aggregate.py` reads
`output/block_census_results_exit_tree.tsv`, so run `block_census.py`
with that output path first.

`staircase_counterexamples.json` records each strict step's positive
difference 3^{qd} − 2^{q(k+1)−p} as a certificate of the computed
integer — its bit length, leading and trailing hex bytes, and SHA-256 —
in place of the integer itself.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
