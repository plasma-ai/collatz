---
name: theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/evidence
desc: >-
  Complete integer enumeration of the three-block counterexample,
  four complementary test families, literal affine cycle controls,
  and rational parity controls for the rotation-counting argument.
tags: []
sources: []
created: 2026-10-24T14:25:16Z
updated: 2026-10-24T14:33:27Z
---

# theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/evidence

[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_index|..]]

[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/evidence/main.py
```

The default run is complete and normally takes a few seconds or less.
There is no reduced-coverage mode. It uses standard-library integers and
fractions with the shared checker, and writes no files. All inputs are
defined in the program; no discovery output or external assets are needed.
Checks remain active under `python -O`.

The complete primitive families are: all words at $(N,K)=(5,3)$ and
$(8,5)$, exactly two cyclic odd/even blocks at $(8,5)$ and $(23,14)$,
and exactly three blocks at $(16,10)$. General families are reconstructed
from all subsets of one positions. Two-block families are reconstructed
from every positive pair of run-length compositions and every rotation.
The checker verifies cell membership, rotation closure, the numerator
rotation identity, exact second and fourth moments, and the strict integer
comparisons used in the proof and research page.

It also tests the single-necklace collision identity on the complete
families selected in the program; literal positive cycles through $1$ for
$3x+1$, through $5$ and $17$ for $3x-1$, and through $13$ and $17$ for
$5x+1$; and the two rational $3x+1$ cycles starting at $19/5$ and $23/5$.
These are controls on the argument's integrality requirement, not an
exhaustive cycle search for any of the maps.

The finite claim L1132 depends on its complete three-block enumeration and
the displayed moment proof. The other fixtures support the
[[research/g0_cycles/rotation_fourier_counting/_index|scope and failure analysis]].
The universal rotation and single-necklace identities rely on their
written proofs, not on finite sampling. All evidence is author-recorded.
