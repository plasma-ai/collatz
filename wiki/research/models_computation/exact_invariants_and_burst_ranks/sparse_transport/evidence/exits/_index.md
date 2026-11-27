---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits
title: "Evidence for coupled exits and sparse boundaries"
desc: "Exact word guards, source-progressive merger certificates, cycle-head enumeration and positive sparse boundary reconstruction."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:59:04Z
---

# Evidence for coupled exits and sparse boundaries

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py|main.py]]: ...

***

This is author evidence for L5184--L5192 and
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries|the coupled positive-boundary sketch]].
The proofs make the reductions from finite word profiles or coefficient
checks to their stated arithmetic families. No finite panel establishes
all-source coverage or a residual occupation estimate.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py
```

Only Python integers, `Fraction` and the shared `Checker` are used for
decisions. Full and `--quick` have identical coverage and normally run
in under ten seconds. All obligations remain active under `python -O`.
The only output is a reproducible diagnostic witness file under ignored
`output/`; no cached output is read as a certificate.

- `util/core.py` composes the actual shortcut words and source cylinders.
- `util/algebra.py` checks every odd joint-guard residue modulo $2^{15}$,
  65536 exit classifications, 90 binary/ternary compatible constructions,
  the two even-E clock witnesses, the rounded-bound block constants,
  nine exact climbing exits, the 46/48-group affine inequalities,
  nine real-tail continuations, six adjacent CRT tests, the depth-18
  class automaton and native burst cycles.
- `util/profiles.py` reconstructs every odd-checkpoint coefficient in
  the initial DP, P, DP and odd-E profiles. It replays eight large-code
  originals, four mixed-group examples, and the ray energy control.
- `util/certificates.py` verifies whole-progression descent from exact
  seed and slope inequalities. Eleven seed integers are retained in
  `assets/exit_seeds.json`; 24 additional specified exit seeds are
  reconstructed deterministically, with requested precision 40, 80 or
  160. Requested precision is not asserted to equal the actual valuation.
- `util/recoveries.py` checks the three seeds in
  `assets/companion_seeds.json`, all affine coefficients through their
  first descent, both original merger clocks, payment and five positive
  lifts. The assets contain integer inputs from finite affine-word
  searches, never cached success verdicts; discovery need not be replayed.
- `util/boundaries.py` checks twelve cycle-head saturation instances,
  six complete rank-bounded extra-burst enumerations, six quotient-shadow
  windows, eighteen boundary reconstructions and six whole-progression
  shadow-to-climb certificates. The generic saturation proof exhausts
  the phase valuations; the extra-burst exclusions remain six cases.
- `util/terminal_suffix.py` constructs 47 guarded low-center terminal
  mergers and three explicit originals at closed-block exponents 13,
  19 and 100, and tests literal control failures.

A failure raises a nonzero process exit even under optimization. `main.py`
binds every check to the shared harness and returns `Checker.finish()`.
The evidence does not depend on a private path, temporary script, external
service, source paper or formal proof installation.
