---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/value_provenance/evidence
title: Value and provenance evidence
desc: "Deterministic exact checks of full prices, structural controls, finite native windows, global local-row minima, literal incidence and an exact finite replacement."
tags: []
sources: []
created: 2026-10-29T12:00:00Z
updated: 2026-10-29T12:40:06Z
---

# Value and provenance evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/value_provenance/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/value_provenance/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/value_provenance/evidence/main.py
```

Use `python -O` in the same command to check the identical obligations with
assertions disabled. The entry point has no reduced domain: `--quick` runs
the same checks. Expected runtime is tens of seconds, depending on the host;
memory remains within 4 GiB. Dependencies are the repository environment,
L11328's literal clearing implementation and L11333's exact row census.
All required inputs are in the scripts and `assets/census_inputs.json`.

The checks cover 3997 exact price identities including both native cycle
controls; 16 independently enumerated density domains; 32, 128 and 512
macro finite tape realizers; every declared native window combination at
16, 174 and 14 full-pd cuts; 44 complete row-census samples with six seeded
control integers each; and 15455 plus 179913 positive-conductor clearing
records in the incidence domains described on the owning page. A separate
literal replacement check rebuilds two explicit descriptors, every storage
letter 71..112 and every full-pd direct switch in 72..112. It also checks
that the incoming row stores alone through 112, and that the unchanged
$(1,1)$ original for $4194303$ stores through 49 and first fails at 50.
The discovery search is unnecessary for these explicit witness checks.

Only integers and exact fractions determine acceptance. Floating summaries
are descriptive. Every failed obligation raises or produces a failed shared
`Checker` result even under optimized Python. Output is reproducible and
ignored under `output/`; no cached success data is required.

The theoretical formula, count and incidence propositions have their own
author proofs. Finite replays do not prove a uniform budget, infinite-bank
absence, infinite realization of a formal tape, or L528.


## Optional discovery replay

The explicit two-row witness suffices for the claimed finite repair.
The completed search is also retained: `util/replacement_data.py`
regenerates every positive clearing at endpoints 86..148 of the same source,
and `util/replacement_scan.cpp` examines every same-conductor pair with
increasing endpoints and odd counts using GMP integers. It filters by the
exact storage predicate at cut 71, including zero-form rejection and both
complete contents. This quadratic search is not required by `main.py`.

The optional replay requires a C++17 compiler and GMP development headers and
libraries. From this evidence directory, with those dependencies available:

```sh
uv run --no-sync python util/replacement_data.py
c++ -O3 -std=c++17 util/replacement_scan.cpp -lgmpxx -lgmp -o output/replacement_scan
output/replacement_scan output/replacement_input.txt output/replacement_hits.txt
```

Compiler include and library search paths depend on the local GMP setup.
The search is single-threaded and takes several minutes; its integer input
and results stay in ignored `output/`. It is a discovery procedure, not an
additional unbounded-horizon assertion or a required acceptance computation.
