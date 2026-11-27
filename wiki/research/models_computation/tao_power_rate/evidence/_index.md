---
name: research/models_computation/tao_power_rate/evidence
title: Finite phase and passage checks
desc: Exact binomial and cyclic identities, complex phase compositions and finite integer passage diagnostics; no asymptotic certificate.
tags: []
sources: []
created: 2026-10-24T17:53:25Z
updated: 2026-10-25T00:07:36Z
---

# Finite phase and passage checks

[[research/models_computation/tao_power_rate/_index|..]]

[[research/models_computation/tao_power_rate/evidence/entropy/_index|entropy/]]: Exact finite composition counts, posterior variance splits, positive packets and actual-field projections; floating entropy outputs do not certify asymptotic rates.

[[research/models_computation/tao_power_rate/evidence/main.py|main.py]]: ...

[[research/models_computation/tao_power_rate/evidence/overlap_continuation/_index|overlap_continuation/]]: Integer conditional word counts and transported pair colors through conductor 1024; finite diagnostics only.

[[research/models_computation/tao_power_rate/evidence/reached_energy/_index|reached_energy/]]: Exact accepted phase and staircase witnesses, independent phase recursions, finite energy censuses and high-precision late-trap diagnostics.

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/tao_power_rate/evidence/main.py

The default covers all inputs listed in the entry-point docstring.
The optional --quick reduces the diagnostic domains, as stated there;
the 2,262 exact binomial checks and 637 rational cyclic products remain.
Dependencies are the repository environment, NumPy and SciPy. A single
thread takes less than one minute and less than 1 GiB.
Limit numerical libraries to one thread on a shared machine.

The [[research/models_computation/tao_power_rate/phase_and_passage_tests|mathematical account]]
states the quantities, truncation errors, observations and limitations.
Output is disposable and regenerated under output/.
The helper modules retain modular residues as integers before converting
phases to floating point. Their failures remain active with python -O.
No finite sample proves a uniform frequency or twist estimate.
