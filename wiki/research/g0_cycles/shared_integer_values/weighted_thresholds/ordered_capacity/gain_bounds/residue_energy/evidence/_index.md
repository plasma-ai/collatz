---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence
desc: "Default-full exact checks for the counterexample cone, residue energies, tail valuations, failed repairs and native-cycle witnesses."
tags: []
sources: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/main.py|main.py]]: ...

***

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/main.py
```

The default runs every declared finite domain. It uses integer and
rational arithmetic, no solver, network or cached result. Checks use
explicit exceptions rather than Python assertions and remain active
under `-O`. The shared `Checker` reports failure and a nonzero exit
status if a required check fails. Diagnostic details are written to
ignored `output/results.json`; that file is never read as evidence.
Allow several minutes on one CPU for the full run. Dependencies are
Python's standard library and the repository's `Checker` and
`evidence_parser`; no additional packages or parallel workers are needed.

## Scope and inputs

- `util/cone.py` enumerates all 8,005,940 tuples left by
  [[theory/g0_cycles/L10329_three_ascent_counterexample_cone/_index|the proved cone]]
  for first-run length at most 32, proving
  [[theory/g0_cycles/L10330_three_ascent_first_run_slice/_index|the complete first-run slice]]
  at author computational standing. It checks literal cofactor equations
  and 2,547,564 normalization instances.
- `util/initial.py` tests 3,686,400 initial states
  ($a\le64$, $b\le256$, $2\le e,f\le16$) and 2,592 deterministic
  final-run extensions. It does not prove the universal
  [[theory/g0_cycles/L10335_initial_three_ascent_energy/_index|initial estimate]].
- `util/core.py` tests 991,232 canonical base residues
  ($a\le64$, $b\le128$, $2\le e,f\le12$), including 252,121
  relevant terminal valuations, 84,123 normalizations, 5,131 sampled
  residue lifts and 6,649 large-residue bounds. Literal paths and both
  descent equations are checked. The universal valuation bound remains
  open. Its [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|equivalence to R3 and energy inequalities]]
  are proved symbolically.
- `util/branches.py` tests 203,840 first-run transitions
  ($a\le64$, $b\le2a$, $2\le e,f\le8$) and 320,000 actual starts
  ($a\le10000$, odd $v\le63$), deriving the following exponents from
  the source. `util/energy_controls.py` checks the small exact
  [[theory/g0_cycles/L10331_initial_energy_monomial_obstruction/_index|monotonicity and boundary counterexamples]]
  and the offset-five initial-energy failure.
- `util/bit_family.py` constructs exact witnesses for third-run lengths
  4 through 16 in the [[theory/g0_cycles/L10332_one_bit_ascent_charge/_index|unbounded one-bit counterexample family]].
  The infinite conclusion follows from the proof, not the sample.
- `util/records.py` tests the [[theory/g0_cycles/L10333_single_record_criterion/_index|record criterion]]
  through length 1000, all compositions in its two small nontrivial
  qualifying cells, and eight native controls. The exact input
  `assets/native_cycles.json` supplies another 4,464 triples
  `(multiplier, offset, least source)`. Every cycle is replayed and all
  native record inequalities are checked. The asset is a witness list,
  not an exhaustiveness certificate for a search. No floating logarithm
  enters a pass/fail decision.

The native-cycle triples were constructed by finite exploration of odd
affine iterations and rotated to their least source. Their role as exact
inputs depends only on the independent literal replay in `main.py`, not
on completeness of the exploratory search or on its cached summaries.

All parameter ranges, special witnesses and required counts are encoded
in the retained programs. The auxiliary source notation is defined in
the [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/_index|owning research page]].

## Limitations

Passing the finite initial and valuation tests proves no untested case.
None of these computations proves the ordinary cycle target, changes
an independent verification tier, or bounds every orbit. The formal-height
equivalence L10334 is a limiting argument proved on its claim page;
it does not depend on a numerical test.

## Roadmap

Resolve the canonical small-residue valuation bound with both shared
integer cofactor equations retained. A future independent examination
must assess the prose reductions and computational coverage separately.
