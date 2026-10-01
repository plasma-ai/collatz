---
name: theory/g1_tower/L600_post_tape_universality/evidence/verify/README
title: L600 independent attack harness
desc: |
  Run sheet for the independent L600 attack harness: the exact
  bounded rerun commands, structural disjointness (backward cylinder
  residues by the closed carry formula, bitwise Hensel lifting of q,
  forward T only as the final check), what each leg establishes — the
  surviving THEOREM 1 reproduction and the CLEARANCE FENCE's
  unbounded-clearance refutation — and both negative controls.
tags: []
sources: []
created: 2026-07-30T15:57:27Z
updated: 2026-09-05T00:54:50Z
---

# L600 independent attack harness

***

Exact bounded reruns from the repository root:

```sh
python3 collatz/theory/g1_tower/L600_post_tape_universality/evidence/verify/l600_reproduction.py \
  --max-h 8 --boundary-max-n 64
python3 collatz/theory/g1_tower/L600_post_tape_universality/evidence/verify/l600_clearance_refutation.py \
  --max-depth 64
```

The bounds are explicit on the command line. Both programs are
standalone, use only Python integers and the standard library, and
exit nonzero on the first failed assertion; no floating-point value
enters a claim-bearing check.

## Structural disjointness

The author enumerates candidate residues and `q` forward by scanning.
These legs instead send a parity word backward to its cylinder residue
by the closed carry formula and recover `q` one binary digit at a time
by Hensel lifting through `f(q) = (9^q − 1)/8`, using forward
shortcut-`T` iteration only as an independent final check. Thus a
forward-scan error in the author's route is not shared here.

## What each leg establishes

- `l600_reproduction.py` — the surviving parts: THEOREM 1 end-to-end
  on all 255 odd-start words through `H = 8`, and the cylinder/η-bit
  boundary data on the nine seeds `2^N − 1, 2^N − 3, 2^N − 5` at
  `N = 16, 32, 64`.
- `l600_clearance_refutation.py` — the CLEARANCE FENCE: the pre-repair
  THEOREM 2 part 3 claimed eventual constancy of clearance on a fixed
  finite word; this leg constructs, inside the fixed `H = 2`,
  `w = (1,0)` family, compatible classes realizing `W_r = (1,0,0,1^r,0)`
  with certified lower bounds `Q_0 ≥ 3r − 4` on arbitrarily late
  representatives — unbounded clearance, so eventual constancy is
  false. The repaired statement fences exactly this.

## Failing inputs

The reproduction leg rejects a flipped first parity letter (the
residue check must refuse it); the refutation leg rejects a flipped
top bit of the lifted `q` residue at every depth. Both negative
controls print their rejection lines on a green run.
