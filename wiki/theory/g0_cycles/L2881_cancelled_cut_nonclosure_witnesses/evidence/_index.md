---
name: theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/evidence
desc: |
  Exact witness replay, trial-division primality, all ten chords, the
  saturation repair, and native-forcing controls.
tags: []
sources: []
created: 2026-10-27T15:08:20Z
updated: 2026-10-27T15:08:20Z
---

# theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/evidence

[[theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/_index|..]]

[[theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/evidence/main.py
```

This deterministic check takes a few seconds and uses the repository
tools and GMP Jacobi symbols. It imports the retained cut implementation
beside L2880 by repository-relative location. The exact witness words
are in its source and the
[shared witness checker](../../L2880_fixed_block_cut_compression/evidence/util/validation.py).
No saved outputs are inputs, and no output file is written.

It recomputes rho and Delta, checks both positive conductors prime by
trial division, verifies every chord has two unit segment gcds and
matching symbols, and checks ordinary nondivisibility. It also verifies
the strict cancellation improvement at Delta=1805, the radical-saturated
gcd mismatch at Delta=175, and every native control with the correct
forcing modulus. Obligations remain active under `python -O`.

This is finite author evidence for the stated witnesses and controls.
The cancellation implication is the elementary argument in the proof,
not a consequence of a finite search.
