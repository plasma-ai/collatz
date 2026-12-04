---
name: theory/models_computation/L10953_correlated_joint_bank_certificates/evidence
title: "Exact finite certificate replay"
desc: "Integer scalar replay of full row domains, six separators, four branching fits, selected-bank duals and literal failures."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:33:44Z
---

# Exact finite certificate replay

[[theory/models_computation/L10953_correlated_joint_bank_certificates/_index|..]]

[[theory/models_computation/L10953_correlated_joint_bank_certificates/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10953_correlated_joint_bank_certificates/evidence/main.py
```

Default and `--quick` check the same full finite subject. Dependencies are
the repository Python environment, `tools.Checker`, `tools.evidence_parser`
and python-flint for exact integer matrix multiplication. No optimization
solver is imported. Runtime is several seconds to a minute; peak memory is
below 2 GiB. Arithmetic is Python integers, exact fractions and FLINT
integers. Every failed obligation yields a nonzero exit, including under
`python -O`; no theorem check uses a bare assertion.

The local helpers perform these checks:

- `validation.py` reconstructs all 1294 rows, including the unchanged 331
  core, the 65 original unit edges, the nine further unit edges and all
  889 prescribed swap rows. It independently constructs the small feature
  lists and the ungated 511-body pool, checks complete row and column
  coverage, positive integer weights, index domains, and the claimed
  height-truncated domains. It validates the two open finite subjects'
  definitions without asserting a verdict for them.
- `replay.py` implements scalar features directly, replays every literal
  path, checks all six small-bank duals and the 14-term swap primal, and
  checks the 264-term calibration primal. It uses no discovery imports.
- `fresh_failures.py` recomputes all 2187 fresh rows of the fixed 264-term
  function, the 1049 failures and their partition, and the eight retained
  exact signed counterexample drops.
- `selected_replay.py` checks the 726- and 1026-column duals, then prices
  every one of the 261121 ordered products against each exact endpoint
  charge. It verifies all three height-truncated primals, evaluates them
  on all 1294 original rows, and checks their complete failure lists.
- `previous_fit.py` evaluates L10950's retained 41-term halted function
  on the same 889 swap rows and verifies its 613 failures and the first
  literal counterexample 2729 ->2047. It imports the scalar recurrence
  in L10949's `evidence/util/body_readout.py` and reads L10950's
  `evidence/assets/unit_arithmetic_primal.json`; it preserves that function's
  original image-body convention at 1.

The assets contain only exact mathematical inputs: row and feature lists,
integer weights, exact ratios and failure witnesses. Numerical discovery
statuses and timing histories are not required. The two selected lists in
`open_subjects.json` define undecided matrices and are explicitly not
certificates. A validation success for their definitions is not a success
for either matrix inequality problem.

Three older retained asset paths, all relative to the models_computation
chapter, fix the unchanged source domain and pool: L9501's
`branching_cores.json`, L9496's `binary_dual.json` and L10949's
`return_data.json`, each under `evidence/assets/`. These are available in an
ordinary clone, and the proof states their exact consumption. All paths
resolve from the scripts. No private workspace or cached success is used.

The linear primal-dual reduction is given in the owning proof. A finite
sample supplies no all-source payer or cone. These are author checks, not
an independent verification record or a standing promotion.
