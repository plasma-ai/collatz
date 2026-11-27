---
name: theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/evidence
desc: >-
  Exact finite diagnostics for four binary inverse flows through depth
  eight: literal paths, boundary identities, norm bounds and independence
  coordinates, with rational and affine cycle controls.
tags: []
sources: []
created: 2026-10-24T09:25:00Z
updated: 2026-10-24T09:29:11Z
---

# theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/evidence

[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|..]]

[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/evidence/main.py|main.py]]: ...

***

This is author-recorded finite evidence for
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]] and the
controls of the linked finite-support cycle argument. It does not prove
an infinite theorem by enumeration. The norm estimates and limits in
the claim's proof supply that theorem.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/evidence/main.py
```

The default checks roots `k=2,4,5,7` through inverse depth eight; each
tree has 511 odd vertices. The optional `--quick` uses depth four and
keeps all four roots and all controls. Expected runtime is below five
seconds, with memory far below 1 GiB. Dependencies are Python's standard
library and the repository's `tools.Checker` and `evidence_parser`.
Arithmetic uses unbounded integers and exact `Fraction` values. The
program reads no external input and writes no files.

The checked clauses are:

- Every selected inverse child is an odd positive integer, avoids three,
  exceeds its parent, and has the claimed literal shortcut path with one
  odd step and at most six even steps.
- Each level has the stated binary size, tree vertices do not repeat,
  and the four odd trees are disjoint.
- Each finite flow satisfies the exact boundary identity and the stated
  square-norm bound. Flow differences have the predicted residual norm
  and separating root coordinates.
- Finite doubling chains satisfy the adjoint and `ell^1` residual
  formulas used in the two nonclosed-range arguments.
- The actual shortcut cycles through `1,-1,-5,-17` for `3x+1`, through
  `1,5,17` for `3x-1`, and through `1,13,17` for `5x+1` satisfy both the
  transfer fixed-vector identity and the corresponding polynomial or
  Laurent-polynomial identity.
- The two positive rational witnesses of denominator five have their
  stated literal words, block counts, minima and minimum real spacings.

All fixed inputs are explicit in `main.py`. Every failed obligation
exits nonzero, including under `python -O`. These tests do not bound
cycle length or the number of blocks, verify a source theorem, or
constitute an independent examination.
