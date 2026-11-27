---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/exit_selection
title: "Native exit-suffix selection evidence"
desc: "Exact finite decoder checks, positive size-potential counterexamples, actual carry failures, scoped prefix and donor tests, and control cycles."
tags: []
sources: []
created: 2026-10-29T12:30:00Z
updated: 2026-10-29T12:43:32Z
---

# Native exit-suffix selection evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/exit_selection/main.py|main.py]]: ...

***

This supports the author-recorded
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_coalescence|exit-coalescence sketch and its precise selection gaps]].
Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/exit_selection/main.py
```

The default checks every stated finite diagnostic in about fifteen seconds.
It reads the retained `late_boundary/assets/fixed_source.json` in the sibling
evidence folder and reconstructs all other inputs. The complete word/count
cross-check runs through length twelve on sixteen actual family residues;
the proof of decoder completeness is algebraic, not inferred from that test.

Actual fixed-source constants at clocks 473,474,475 have no power-suffix
representation, while the 1165-letter payer is reconstructed. The analogous
j=25 failures and payer, positive canonical OOE pairs, a prescribed
256-letter ordinary prefix, the two scoped delay panels, 3333 nearby
canonical entrances, fixed-seed independent-bit trials and all four control
cycles are rerun. No cached success is read. Outputs go only to ignored
`output/`. Every check remains active under `python -O`.

The finite donor and delay tests are not all-height exclusions. The random
trials prove no recurrence or tail theorem. No whole-family or all-source
supplier, Collatz solution, or independent verification is claimed.
