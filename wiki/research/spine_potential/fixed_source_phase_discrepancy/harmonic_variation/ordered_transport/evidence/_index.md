---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence
desc: "Exact finite current, carry, complete block and ordinary-source checks with rational enclosures."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:49:56Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/main.py
```

The default covers the full declared domain. The ordered module enumerates
every word at depths 1 through 16, checks the direct and commutator formulas,
and certifies the separate and complete primitive budgets.
The controls module checks 511 root phases, 127 finite loss fibers,
9611 cumulative fair transport events, and original starts 27/31 at
horizons 22, 55, 120, 400 and 2000, together with signed-map controls.
Its 231 odd loss checks before repeats do not independently verify L6000.

The marked module checks the original negative coefficient bound for every
odd count at depths 1 through 16, 408 tail identities at three rational
parameters, and 45 complete terminal measure identities, including final
mark rows. The coalesced module keeps all prefixes and all four suffixes
through total terminal depth 16. It certifies the strict two-step gain
at input depth 12, fourteen cycle-state phase checks, six carry-payment
witnesses, and sixteen inverse blocks realizing the state-7 family.
Five displayed family members are diagnostics of those checked blocks.

All assertions use exact integers, rational intervals or explicit failure
guards and remain active under `python -O`. Rounded diagnostics are
disposable. Runtime is a few minutes, depending on hardware. Dependencies
are the standard library, the repository harness and the existing
harmonic-variation interval helper. Inputs are reconstructed from exact
parameters in code, and paths resolve relative to the scripts.
Output is written only to ignored `output/`.

Finite inequalities support L10425 and the exact witness coverage.
The analytic proofs of L10419--L10423 and L10426 remain author-recorded.
No finite check proves L10424, L7799 or L529.
