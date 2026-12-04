---
name: theory/models_computation/L9723_three_jump_exclusion/evidence
title: "Executable evidence"
desc: "Exact integer and rational checks; the prose states the infinite reductions and remaining limitations."
tags: []
sources: []
created: 2026-10-29T14:00:00Z
updated: 2026-10-29T14:11:15Z
---

# Executable evidence

[[theory/models_computation/L9723_three_jump_exclusion/_index|..]]

[[theory/models_computation/L9723_three_jump_exclusion/evidence/main.py|main.py]]: ...

***

The finite calculation checks all 74282 admissible conductor types with
3<=n<600, the four exceptional interval norms, all 2941 relevant small
necklaces (128 with three jumps), and 525 exact norm matrices. The
infinite interval classification, adjugate argument and Rhin reduction
are proved in the parent proof. There are no input assets or output files.
The arithmetic is integer and rational, using the standard library and
the repository Checker. Typical runtime is below one second and memory
below 1 GiB. The expected verdict is ALL CHECKS PASS. This is author
evidence, not independent verification or a proof of the published input.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L9723_three_jump_exclusion/evidence/main.py
```

The same checks remain active with `python -O`; every failure raises and
returns a nonzero exit. Cached output is not a certificate.
