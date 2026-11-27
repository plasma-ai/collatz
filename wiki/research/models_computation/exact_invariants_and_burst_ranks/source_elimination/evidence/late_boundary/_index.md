---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary
title: "Exact late-boundary evidence"
desc: "Complete exceptional templates, bounded endpoint decisions and literal paying controls for the two late-boundary claims."
tags: []
sources: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T04:02:12Z
---

# Exact late-boundary evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/main.py|main.py]]: ...

***

This owner supplies the exact finite evidence for
[[theory/models_computation/source_elimination/L11641_signed_shadow_backtracking/_index|the all-sign backtracking theorem]] and
[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_index|the finite departure and endpoint decoder]].
The [main entry point](main.py) runs every required group by default.

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/main.py
```

The arithmetic uses integers and exact rational numbers, with explicit
failures active under Python optimization. The default covers the complete
stated domains; no cached success is accepted. Runtime is normally about
one minute and memory below 1 GiB. Generated reports live in ignored
`output/`. The shared Checker and evidence_parser are the only repository
API dependencies; no solver, Lean build or outside source is required.

Required input `assets/fixed_source.json` defines the exact original and
retains a separate paying calibration word. The original exponent and
congruence, native 34-letter entrance and price bounds are recomputed.
The long-guard positive calibration also reads the full words in
`../late_donors/assets/long_words.json`; its own complete identities are
replayed rather than inferred from another success record.

The full run checks:

- 48012 negative-shadow prefixes and every native entry at cuts 1,4,11,18,32;
- all 28 smaller anchor-29 trajectories and 3109 inverse prefixes;
- 54771 positive-shadow prefixes, 103680 literal full-rank steps, 32767
  formal last-E words, 80 homogeneous donors and the four control cycles;
- every exceptional center 1,5,7,10 and every exponent shift -1024..1024
  at every clock through 1024: 8196 templates, only the original hit;
- the small ordinary ancestry minima, seven literal first-departure
  identities, static corrections, 8573 dynamic split checks and 1555
  endpoint-inequality tests;
- 162 independent forward/inverse endpoint panels, 138 actual small
  compiler panels, 96 unpruned versus 78 compiler carry states at excess
  12, and fresh signed-price guards at all 119/285/395 roots;
- all 22539 eleven-center phase templates, all 320 one-even-block lift
  classes and the complete 14099049-state boundary search with O<=64;
- the full excess-12/24/32 endpoint and carry decisions, with exact
  expected coverage and no payer; and
- the separate j=25 partial-O payer, its signed original price and both
  clocks, plus ten full long-guard positive specializations.

The exceptional panel and complete endpoint decisions support finite
exclusion clauses. The other finite checks test the written general
proofs without replacing them. Entry sampling at cuts 512 and 1024 is
only diagnostic. The retained `util/carry_candidates.py` is a heuristic
candidate generator: its no-hit output is not evidence for an exclusion
and it is not used by `main.py`.

The internal comparison code in `util/review_checks.py` is author evidence,
not an independent verification record. No infinite source coverage or
unbounded carry claim is checked by this entry point.
