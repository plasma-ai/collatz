---
name: theory/spine_potential/L1546_previous_depth_clock_classification
desc: Complete arbitrary-clock affine classification on the previous-depth state for depths two, three and four.
tags: []
sources: []
id: L1546
statement: |
  Let D={2,3,4}, c_d=2^(d-2)-3^(d-2), M_d=3^d/2^(d+1),
  and v'=(3^d*v+c_d)/2^(d+1). Consider maps y=a_r*v+b_r,
  a_r>0, with state the preceding depth r, and one arbitrary fixed finite
  binary output word on each edge r->d. Require the corresponding affine
  identity on every edge and integer values on each full progression below.
  For first-anchor progressions v=0 mod 1, 2 mod 3, 8 mod 9,
  no such map has a_r*M_r/36<1 for any r. There are exactly 84
  maps with at least one such factor <=1, and all 101 equal-factor
  cases return the original integer. For second-anchor progressions
  v=0 mod 9, 5 mod 27, 53 mod 81, no such map has
  a_r*M_u*M_r/36<1 for any u,r. There are exactly 60 maps with
  at least one such factor <=1, and all 74 equal-factor cases return
  the original integer. Empty output words are permitted. No word-length
  cutoff is assumed; the coefficient identities force a finite search.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:27:29Z
---

# theory/spine_potential/L1546_previous_depth_clock_classification

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1546_previous_depth_clock_classification/_proof|_proof]]: Complete author argument with exact integer guards and stated scope.

***

The full residue-class integrality hypothesis is part of the theorem.
It does not classify maps defined only on the unknown positive integer
realizers of a smaller infinite parity language. Every finite classification
and equality case is recomputed by the retained exact program.

**Standing.** Author-recorded, tier 0. The exact statement has a complete
author argument in [_proof.md](_proof.md); no independent review or Lean
verification is asserted. Its qualifications apply to every use.

**How to verify.** Read the stated proof and run the finite checks described
in the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/_index|profile-descent research page]]. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/main.py
```

The finite program is evidence for the specified finite classifications and
witnesses. General parameter assertions rest on the written arguments.

## Roadmap

The stated result is established at author standing. The research page names
the actual-source selection and original-prefix obligations it leaves open.
