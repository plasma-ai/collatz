---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/evidence
title: "Preterminal splice evidence"
desc: "Exact native certificates, full declared finite domains, terminal completions and signed height intervals reconstructed from retained inputs."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-12-04T04:00:12Z
---

# Preterminal splice evidence

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/evidence/main.py

The default is the full check, with no reduced mode. It uses standard-library
integer and rational arithmetic and the repository's `Checker` from `tools`. Expected
runtime is below five seconds. All witnesses and complete finite ranges are
literal inputs in the local helpers. Disposable JSON output goes to ignored
`output/`. Checks also fail with Python optimization enabled.

The entry point checks the exact finite claims on the owning page, both
splice certificates, their full divisors and phases, the prime-adic lifts,
and the required original controls. It does not prove a unit supplier,
certify external analytic premises, or constitute independent review.

`util/README.md` describes the files in `util/`.
