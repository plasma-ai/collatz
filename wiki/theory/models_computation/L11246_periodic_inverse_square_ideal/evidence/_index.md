---
name: theory/models_computation/L11246_periodic_inverse_square_ideal/evidence
title: "Exact periodic inverse and source-pair evidence"
desc: "Finite whole-image, cubic-ideal, primitive-pair and carry-correction checks."
tags: []
sources: []
created: 2026-10-30T01:06:39Z
updated: 2026-10-30T01:06:39Z
---

# Exact periodic inverse and source-pair evidence

[[theory/models_computation/L11246_periodic_inverse_square_ideal/_index|..]]

[[theory/models_computation/L11246_periodic_inverse_square_ideal/evidence/main.py|main.py]]: ...

***

The entry point recomputes twenty-two retained source pairs plus three mandatory inverse fixtures, sixteen cubic ideal quotients through d=257, complete product images through d=41, twelve late-defect images, and the carry correction. It reads the declared L11244 inverse assets by path. All needed words are either held there or constructed explicitly by these scripts. Generated tables go to ignored output/. No cached success table is an input.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L11246_periodic_inverse_square_ideal/evidence/main.py
```

Expected runtime is a few minutes, single-threaded under 4 GiB. Arithmetic is exact integers/rationals with python-flint and tools.Checker. Every mathematical failure raises or returns a nonzero exit, including under python -O. These are author checks with finite scope; they do not prove a native cofinal coefficient bound or provide independent verification. The infinite statements rest on the separate argument.
