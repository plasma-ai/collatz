---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/rerun
desc: "Portable independent, source-replay and failure-control commands for the integral-cycle filing."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/rerun

From the repository root with the existing interpreter and environment:

```sh
python3 -I -S wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/independent_checks.py
python3 -I -S wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/census_checks.py
python3 -I -S wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/run_controls.py
```

The independent route uses only the standard library and sibling keeper.
The control runner is sequential and executes both baselines normally and
under `-O`, then all fifteen mutations in both modes. Its final result must
be `ALL 30 FAILURE CONTROLS REJECTED; ALL FOUR BASELINES PASS`; each negative
must exit 1 at its exact intended predicate.
The first two programs end with `INDEPENDENT CHECKS PASS` and
`ALL FULL-CENSUS FIGURES REPRODUCED`.

The full retained README and reports specify every finite range. This is
not a completed search over the fixed-`r` height bound. Source replay uses
the exact retained runtime and the repository's existing locked packages:

```sh
uv run --no-sync python -I wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/replay_author.py --preflight
uv run --no-sync python -I wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/replay_author.py
uv run --no-sync python -I -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/replay_author.py
uv run --no-sync python -I wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/checker_failure.py
uv run --no-sync python -I wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/checker_failure.py --fail
uv run --no-sync python -I -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/checker_failure.py
uv run --no-sync python -I -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/checker_failure.py --fail
```

The `--fail` commands must exit 1 with
`grader deliberately false obligation`; all other listed commands must
exit zero. No installation, cached output, private packet or held source
page is required. The retained source replay commands are portable aids;
historical mathematical executions used the mandated isolated launcher,
as the complete reports state.
