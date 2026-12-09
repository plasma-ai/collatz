---
name: research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/evidence
desc: |
  Exact-integer probes for the reset/pd dictionary: the biconditional
  (probe.py), the L305/L241 index-conversion join (join_probe.py), the
  spacing law and exchange bracket (spacing_probe.py), the written
  two-line proof and join derivation (proof_and_join_audit.md), and
  the bounded runner for the biconditional and join (RERUN.sh; a fresh
  run ends PASS); spacing_probe.py is not in the runner, and its
  command line (--seed-max, --step-cap, --V-max) is not recorded.
tags: []
sources: []
created: 2026-07-29T20:10:00Z
updated: 2026-12-09T06:58:27Z
---

# research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/evidence

[[research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/evidence/RERUN.sh|RERUN.sh]]: ...

[[research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/evidence/join_probe.py|join_probe.py]]: ...

[[research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/evidence/probe.py|probe.py]]: ...

[[research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/evidence/proof_and_join_audit|proof_and_join_audit]]: The two-line positional proof of the reset/pd biconditional and
the exact L305/L241 index-conversion join with its scope
qualification and checkpoint slack.

[[research/g1_tower/shared_break_ledger_l428/routes/rosetta_reset_is_pd/evidence/spacing_probe.py|spacing_probe.py]]: ...

***

The runner is `RERUN.sh`, for `probe.py` and `join_probe.py` only;
`spacing_probe.py` requires `--seed-max`, `--step-cap`, `--V-max` and
`--output`, whose values are not recorded. Every decision is exact
integer arithmetic, and all named mutation controls fire.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
