---
name: theory/g1_tower/L3100_signed_complementary_pullback/evidence
desc: |
  Exact finite checks of signed return identities, prefix contents,
  primitive roots, actual integer lifts, and all three cyclic controls.
tags: []
sources: []
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T06:14:50Z
---

# theory/g1_tower/L3100_signed_complementary_pullback/evidence

[[theory/g1_tower/L3100_signed_complementary_pullback/_index|..]]

[[theory/g1_tower/L3100_signed_complementary_pullback/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3100_signed_complementary_pullback/evidence/main.py
```

The entry point uses the shared `Checker` through a fail-fast local wrapper;
obligations remain active under `python -O`. It writes no output files and
normally takes a few seconds. Dependencies are the repository environment,
including SymPy, and the local helpers under `util/`.

The checked domain comprises 558 two-half/period comparisons over the 10/01
alphabet with half lengths one through five and three explicit prefixes;
5766 prefix-content checks on all words in the stated lengths of the helper;
and 3348 four-row checks for three macro alphabets, half lengths two through
six, and the three controls `(3,1)`, `(3,-1)`, `(5,1)`. Each four-row test
checks the affine identity, cancellation, an actual finite integer lift,
and complete prefix precision. The specific completed-prefix fixture is
1110 followed by 10010110, with original seed 2567.

Additional checks retain the noncyclotomic content example and the bounded
cycles at seeds 1, 5 and 1 respectively. The 5x+1 tests preserve the actual
x-coordinate and its transformed residue condition. All theorem obligations
use integers or exact fractions; printed logarithms are size displays only.

The [proof](../_proof.md) supplies the universal finite-certificate theorem.
This finite evidence supplies neither infinite occurrences nor independent
verification standing. The word helpers are reused by the diffuse-ramp and
weighted-selection evidence through their explicit repository paths.
