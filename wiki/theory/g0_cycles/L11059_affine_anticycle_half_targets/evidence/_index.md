---
name: theory/g0_cycles/L11059_affine_anticycle_half_targets/evidence
desc: "Exact template data, common affine factors, boxed profiles, ordinary finite windows, and rational cyclic controls."
tags: []
sources: []
created: 2026-10-29T02:00:00Z
updated: 2026-10-29T01:58:43Z
---

# theory/g0_cycles/L11059_affine_anticycle_half_targets/evidence

[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|..]]

[[theory/g0_cycles/L11059_affine_anticycle_half_targets/evidence/main.py|main.py]]: ...

***

The entry point checks the two inputs in assets/templates.json using exact
integers and fractions. It recomputes the entire U anticycle, both physical
exponent tracks, the S block constants and their smooth parts, target
numerators, the common affine identities, and every box and seam inequality.
It also constructs ordinary positive finite source windows with prescribed
boundary divisibility and checks the actual target valuations and complete
signed correction equations. Rational cyclic orders check the exact
periodic factor without treating their missing ordinary S as admission.

Run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11059_affine_anticycle_half_targets/evidence/main.py

The default is the complete finite check, expected to take a few seconds
and less than 1 GiB. It uses the repository tools and Python's standard
library, writes no output files, and fails nonzero under optimization.
The infinite statement follows from the proof's composition and ordinary
divisibility argument; the finite tests are not a census of source cycles.

The sixteen-edge source data are the literal anticycle retained with
L2729. The seven-edge data are the base anticycle in the positive near-cell
context fixture. The target words and profiles are explicit arithmetic
certificates; replay does not depend on the search that found them.
No independent review or Lean warrant is claimed.
