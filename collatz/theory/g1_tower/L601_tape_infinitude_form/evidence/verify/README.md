---
name: theory/g1_tower/L601_tape_infinitude_form/evidence/verify/README
title: L601 independent attack harness
desc: |
  Run sheet for the independent L601 attack harness: the exact
  bounded rerun commands, structural disjointness (closed cylinder
  residues from C_N and O_N against the author's bit-toggling lift),
  what each leg establishes — the proposition's boundary cases with
  the naive-form fence's exact witness, and the ramp-and-reset
  quantifier fence against weakening H1 — plus both negative
  controls.
tags: []
sources: []
created: 2026-07-30T15:57:27Z
updated: 2026-09-05T00:54:50Z
---

# L601 independent attack harness

***

Exact bounded reruns from the repository root:

```sh
python3 collatz/theory/g1_tower/L601_tape_infinitude_form/evidence/verify/l601_reproduction.py \
  --boundary-max-n 64 --linear-length 512
python3 collatz/theory/g1_tower/L601_tape_infinitude_form/evidence/verify/l601_h1_weakening.py \
  --max-peak 256
```

The bounds are explicit on the command line. Both programs are
standalone, use only Python integers and exact `Fraction` arithmetic,
and exit nonzero on the first failed assertion; no floating-point
value enters a claim-bearing check.

## Structural disjointness

The author's evidence lifts words by bit-toggling an affine invariant.
The reproduction leg instead computes the closed cylinder residue
directly from `C_N` and `O_N` and compares it with actual integer
seeds, checking the exact identity `x_N = P_N(n + S_N)` and both sides
of the fixed-factor sandwich at every prefix. Thus a lift error in the
author's route is not shared here.

## What each leg establishes

- `l601_reproduction.py` — the boundary cases of the proposition
  (all-even `ν = 0`, eventually-zero rational seeds, even-start
  integer words, the standing boundary seeds `2^N − 1, 2^N − 3,
  2^N − 5`), the exact sandwich, and the naive-form fence's exact
  witness: the critical word `O_N = min{o : 3^o ≥ 2^N}` keeps
  `1 ≤ P_N < 3` while `P_N(1 + S_N) ≥ 1 + O_N/6` grows at least
  linearly — `P_N → ∞` is not the exact divergence condition.
- `l601_h1_weakening.py` — the quantifier fence: a ramp-and-reset
  anchor schedule with every anchor pd, unbounded peak depths and
  recurrent depth 2 satisfies DIV* but fails H1, so replacing H1 by
  mere unboundedness changes the word class and breaks the iff.

## Failing inputs

The reproduction leg rejects a cylinder carry recurrence with its
injected term shifted from `2^k` to `2^{k+1}`; the weakening leg
rejects the forbidden depth jump `2 → 5`, which would violate the
pd-score condition. Both negative controls print their rejection
lines on a green run.
