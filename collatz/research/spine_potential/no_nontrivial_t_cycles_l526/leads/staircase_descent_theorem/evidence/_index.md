---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence
desc: |
  The toy-cell decomposition census and the definition pair's checks.
  probe.py: signed 2-3-monomial expansion of every exact toy closure,
  zero-subsum enumeration and binary-witness calibration.
  definition.md: the D1 defect-ledger rewrite and D2 bounded family;
  checker.py verifies the non-post-hoc contract on the filed census;
  orbit_obstruction.md and orbit_audit.py carry the D1-coset no-shrink
  lemma and its finite check. All exit 0 from this location; logs end
  PROBE_OK / ORBIT_AUDIT_OK.
tags: []
sources: []
created: 2026-07-31T16:20:00Z
updated: 2026-09-05T01:00:21Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/checker.py|checker.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/checker_report|checker_report]]: Checker summary: the filed census reproduced (7 cells, 205,174
words, 18 closures), C1–C5 all pass, all eleven twin lifts routed,
binary witnesses k <= 20 excluded by the graded-staircase
predicate; no consumer shrinkage obtained. Regenerated into
checker_output/ by checker.py on each run.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/checker_results.json|checker_results.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/definition|definition]]: The definition pair: D1 defect-ledger cell rewrite (exact invariant
ev(M) + d*Delta = 0) and D2 cell-normal bounded family F_(K,A) with
the explicit formula bound B(K,A). States the binary-witness price
and the load-bearing limitation: membership still contains the
original equation — no descent from D1 alone.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/formulation|formulation]]: The probed formulation, verbatim: signed 2-3-monomial expansion of
every exact toy closure, exhaustive zero-subsum enumeration, optimal
maximum block length, and the binary-expansion-of-3^k length
calibration; the bound-6 proxy is falsifier-sized.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/orbit_audit.py|orbit_audit.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/orbit_obstruction|orbit_obstruction]]: The D1-only no-shrink lemma: D1 moves preserve signed mass in every
coset of Z*(A,-K); the K carry coordinates occupy K distinct
unit-mass cosets, terminal states are D1-irreducible with l1 norm
at least K, and only the zero-mass high-pair cosets cancel. A
second coset-crossing relation is required for any shrinkage.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/orbit_results.json|orbit_results.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/probe.py|probe.py]]: ...

***

Run from this directory:

```sh
python3 probe.py --max-A 21 --binary-witness-max-k 20 --bounded-length 6
python3 checker.py --max-A 21 --binary-witness-max-k 20 --bounded-length 6 \
  --max-words-per-cell 300000 --filed-census assets/census.json --output-dir checker_output
python3 orbit_audit.py --checker-results checker_output/results.json \
  --output orbit_results.json
```

Exact integer arithmetic throughout; subset-sum searches run only on
the finitely many closing lifts. Retained finite census data is in
`assets/census.json`, `assets/checker_census.json`, and
`assets/orbit_census.json`. `checker.py` imports the filed
`probe.py` in place as its base harness, reproduces its census against
`assets/census.json`, and regenerates `checker_output/` on each run — the
directory is not committed; the durable copies are
`checker_results.json` and `checker_report.md` (pass `orbit_audit.py`
either the regenerated `checker_output/results.json` or the durable
`checker_results.json`).
