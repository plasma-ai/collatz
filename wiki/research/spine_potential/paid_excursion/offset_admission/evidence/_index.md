---
name: research/spine_potential/paid_excursion/offset_admission/evidence
title: "Exact offset-admission evidence"
desc: "Deterministic source residues, terminal payments, native local-charge witnesses and formal controls."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T12:18:04Z
---

# Exact offset-admission evidence

[[research/spine_potential/paid_excursion/offset_admission/_index|..]]

[[research/spine_potential/paid_excursion/offset_admission/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/offset_admission/evidence/main.py
```

The default and `--quick` have identical coverage and use exact integers
and rational arithmetic, under a minute on one core and less than
1 GiB. All required inputs are the explicit sources, words and formulas
in the helpers and carrying proofs. They are reconstructed on every run;
no private file, saved search output, network source or success log is
an input. The scripts return nonzero on failed obligations, including
under Python optimization.

The entry point checks the following groups:

- All forced cylinders through depth 42, their least positive residues,
  the native stalled minimum, and all 43 depth-12 ceiling recurrences.
- All positive originals below 2^46 at every feasible prefix length,
  by the complete cutoff reduction in
  [[research/spine_potential/paid_excursion/offset_admission/source_escape|the source-escape argument]], followed by direct
  Gamma-interval replay of all 4095 small sources and 32 large records.
- Every endpoint in the 183-step positive local-charge counterexample,
  including the original and current cylinder widths and the original
  bit length. It checks the actual parity admission and distinctness.
- The complete expansion product on the eleven original finite-optimum
  benchmark records, with terminal t_H=1, and separate negative native
  three and native-five controls. These are finite terminal-tail tests,
  not evaluations at an assumed infinite normalized limit.
- Four long-drop records with their exact terminal tail, the original
  early-dip and preperiodic controls, and 64 postcritical denominators.
- Fifteen primitive return-ancestry examples and every prefix of 32
  burst blocks, including the explicit source-27 failure and a finite
  lift of four blocks.
- The exact locked block coordinates, the block-precision counterfamily,
  and 6395 complete block pairs in the small-source test and named controls.
  The actual native-five lattice and negative rational mirrors remain explicit.
- The late-tail lifting map for 16 binary valuations and six prescribed
  tail lists. The complete 1083-step native witness keeps its original,
  every offset, live coefficients and the actual source-bit cutoff.
  A larger exact integer control is checked through its compressed block
  identity; sampled endpoints are not called a full per-letter replay.
- A targeted depth-40 search gives 381 post-cutoff pairs and 41 potential
  increases certified by rational inequalities. Floating drift estimates
  are diagnostic only. This is a refutation search, not a new QS bound.

The earlier
[[research/spine_potential/paid_excursion/evidence/_index|finite-optimum
evidence]] retains the original selected incoming-mass corrections and
repeated-core controls. They are not replaced by the offset tests.

These executions support their exact finite coverage and counterexamples.
The infinite identities and graph assertions have textual author proofs.
The universal quadratic residue bound, positive-integer exclusion and
native source-energy upper estimate remain open. The direct replay is
another author derivation, not an independent review or tier promotion.

The `endpoint_tests` group reconstructs the full reciprocal endpoints on the
1083-step and 183-step witnesses, the longest admitted finite forced prefix,
m41727 and the 64-bit ledger counterexample. It checks zero interval loss at
every coincidence, the exact quadratic mass failure at m27,B5,n24, six
variable-tail lifts and six partial canonical lifts. The latter use complete
modular and endpoint identities, not a per-letter replay of enormous sources.
Actual signed-three cycles, fixed negative rational shadows and native-five
arithmetic are separate domains. The group also repeats the 22-bit forced
exhaustion mass test, 464 specified source/window tests and the entire positive
source range below 2^20 for six integer windows. Those searches decide only
the explicitly finite tests, not either open mass supplier. The exact recipes
and source formulas are retained in the helpers; no saved output is required.
