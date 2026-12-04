---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence
title: "Exact evidence for the source budget"
desc: "Portable integer and rational checks for endpoint payment, shifted-cycle witnesses, coupled parity windows, scale dissipation and persistent source charges."
tags: []
sources: []
created: 2026-10-27T17:05:33Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for the source budget

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/main.py

The entry point uses the repository's Checker and optimization-safe guards. Every deciding comparison is exact integer or rational arithmetic using python-flint. No private path, cached success file or network input is required. Expected runtime is a few minutes; --quick has the same coverage. Optional --outdir writes recomputed records to disposable storage.

The seven helpers reconstruct 310 endpoint systems, 90 grid comparisons, six internal-forcing failures, shifted-word census through length 18 (positive-root scan through length nine), 102 coupled cycle windows through formal cut 2^32, 490 scale-closed successor systems with 420 scale identities, four full-pd glide counterexamples, 30 exact constant profiles, six completed all-lag controls, 13 deeper budgets with 103 Schur checks, and the fixed-phase moment and periodic-tail identities.

All large cycle cuts use closed integer counts; the largest completed halving prefix checked directly has length 512. Runs are single-threaded. All finite tests have their explicit scopes; the proofs of L4819-L4821 supply the infinite reasoning. Neither these tests nor a successful repository gate proves L4822.

The same-source bank helpers and formal marking generators are imported from their existing corpus homes. The witness checker receives freshly computed scale records in memory, never reading a success cache.

`util/README.md` describes the files in `util/`.
