---
name: research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/evidence
desc: |
  Exact finite checks of contact reconstruction, natural-state modular
  fibers, pairwise count-path swaps, periodic denominators and two
  retained witnesses; no infinite selector or source theorem is tested.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T04:55:29Z
---

# research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/evidence/main.py|main.py]]: ...

***

This author evidence belongs to the
[[research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/_index|open
chronological selector]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/chronological_fiber_conditioning/evidence/main.py
```

The default checks all 248 binary words of lengths 3 through 7, at
u=ceil(3N/5), reconstructing an exact rational-kernel basis, integral P,Q,
contact, literal evaluation and the mass identity. It also checks the
modular graph on seeds 1 through 100 at u=6,r=8, enumerating each binary
integer box and checking the exact-value upgrade whenever its price
suffices. All 136 unordered pairs of length-four words test the
pair-sum/count-path equivalence. The complete rational contact kernels
at N=3p,u=2p for (k,p)=(3,5),(5,8),(12,19) test the forced periodic
denominator and an exact rational upper bound on the angle.

The printed mixed-sign natural prefix and the zero-angle row are
reconstructed from their literal words and coefficients in `main.py`.
No discovery log or cached receipt is required. The optional
`--mutation contact` changes a mixed-sign coefficient;
`--mutation literal` changes its reconstructed constant evaluation.
Each intentionally fails with nonzero exit, including under `python -O`.
An internal damaged-contact control is also required to fail its
mathematical predicate during an ordinary passing run.

Arithmetic is Python integer and Fraction, using only the standard
library and repository `tools.Checker`/`evidence_parser`. The expected
runtime is under 15 seconds with one thread and no external inputs or
written outputs. The code raises on an invalid reconstruction and uses
no optimization-sensitive assertions. The universal mass theorem,
polytope proof, infinite DIV*/TENDING construction, whole-future tail
import and open selector are prose mathematics, not consequences of
this finite evidence.
