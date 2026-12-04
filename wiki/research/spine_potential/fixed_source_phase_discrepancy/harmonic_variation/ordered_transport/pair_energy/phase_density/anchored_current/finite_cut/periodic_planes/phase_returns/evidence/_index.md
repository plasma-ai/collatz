---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/evidence
desc: "Exact rational phase languages and complete ordinary-source fixtures check confinement, return bases, quotient failures and exchange boundaries."
tags: []
sources: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:33:09Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/phase_returns/evidence/main.py
```

The default runs every declared test, using Python integers and exact
fractions with the shared Checker. Runtime is under a minute on the
development machine, with a single process and less than 1 GiB. No test
requires a network, a solver, a private path, or cached success output.

The exact domains are 108 phase windows through length 32; 64 periodic
six-gap choices per family in the four declared families; fixed finite
source fixtures with explicitly compatible formal terminal phases;
source-bound cylinders through $2^{30}$ with direct small-source
cross-checks; original 27/31 through 400; and translated all-odd horizons
22,55,100. The return tests check five twelve-return bases, sixteen full
primitive-content pairs, the quotient and short-shift witnesses, and
48 ordered exchanges with full original cut masks.

Every fixture is constructed deterministically from the parameters in
`util/phase.py` and `util/basis.py`; those files retain the complete words
and source-selection rules. Each test family fixes its source before
checking its horizons. Outputs, including full sources and terminal
phases, are disposable under `output/finite_checks.json` and are not
inputs to the checker. Different exchange words use different declared
finite realizers; they are not a single infinite orbit.

The phase portion has 101080 predicates and the return-basis portion 6495, including an explicit pin of the stated boundary witness.
These counts describe coverage, not evidence weight. The universal proof
of L10722 is the elementary lift and original-integer count. The proof
of L10723 is affine algebra and its exposed integer witness. A finite
success gives no full current estimate, no independent tier and no L529
conclusion. A failed predicate exits nonzero, including with Python
optimization enabled.
