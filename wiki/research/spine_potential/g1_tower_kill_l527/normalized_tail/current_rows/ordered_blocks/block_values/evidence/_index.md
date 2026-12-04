---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/evidence
desc: "Deterministic exact checks of projected values, complete content, mixed-window optimization and the retained failure witnesses."
tags: []
sources: []
created: 2026-10-27T20:31:04Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/evidence/main.py|main.py]]: ...

***

Run the full check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/evidence/main.py
```

All exact inputs are explicit in the retained helper programs. They regenerate
the full words, affine prefix rows and source coefficients. No external data,
private path, saved output, installation or solver is required. The runtime
dependencies are Python's integers, fractions and standard library plus the
repository's Checker and argument parser. Expected runtime is seconds to a
few minutes. The default is the full check; there is no reduced quick mode.
Explicit Checker failures raise a nonzero exit, including under Python -O.

The entry point runs every following leg:

- value_checks.py: 2,629 rational endpoint pins with denominators1,3,7,
  1<=numerator(A)<15, numerator(A)<numerator(B)<20 and E=0,...,6,
  restricted to intervals containing an integer, including606 cases M<B;
  comparison with complete bounded independent enumeration; the signed17
  full-price witness; seed27's fixed effective precision; twenty primitive
  gain counterexamples at bank8; five declared full contact-projection
  cases and252 shifted-current entries on both controls; 1,378 arbitrary-gap
  full-content forms and signed transitions, including246 unequal-depth
  exact precisions, on seeds27,35,751,4095,signed17 and five7; 240
  partial-gap-one cases; exact P9 real states through depth18; and the
  exact qualifier census of every odd seed below2^15.
- mixed_blocks.py: 180 small three-coordinate metrics compared with a
  separate complete bounded oracle, 92 actual mixed pairs across the six
  declared source cases and36 formal-word transitions across the three
  controls. Each checks the full polynomial lift, denominator clearing,
  complete endpoint gcd, exact root test and effective precision. The
  seed27 Gaussian root witness is recomputed from its full source.
- block_windows.py: 28 small full-window lattice enumerations and125 dense
  lifts against the sparse norm, 4,096 block-type determinant checks for
  a in {3,5}, eta in {-1,1}, d,e=1,...,8 and g,h=1,...,4;
  twelve actual windows with2,4,6 blocks; 39 exact Gaussian bound checks
  for depth2,...,40; five nested-family transitions; and actual qualifying
  gain witnesses at seeds2^24-1 and2^28-1, from the stated finite search
  among exponents12,16,20,24,28,32.

The count/logarithm maximizer is compared by exact integer powers.
Logarithms and rounded margins are display values only, never guards for
an inequality or root exclusion. A finite orbit that fails to repeat within
its explicit cap makes the census fail. A witnessed future anchor proves
the needed clearance lower bound; a truncated maximum is not presented as
the full infinite maximum.

Disposable exact JSON records are written only to ignored evidence/output.
They are not premises and are not read to certify a run. The written
proofs justify the all-order algebra and finite reductions. These tests
neither establish an arbitrary-H1 upper estimate nor confer independent
verification. No Lean or external theorem is used.

`util/README.md` describes the files in `util/`.
