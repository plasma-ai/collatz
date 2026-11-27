---
name: theory/g0_cycles/L13057_paired_subcritical_height/evidence
desc: "Exact rational rotation gaps and complete integer-minimum exclusion for the paired ratio-5333/2000 band."
tags: []
sources: []
created: 2026-10-30T06:00:00Z
updated: 2026-10-30T06:06:07Z
---

# theory/g0_cycles/L13057_paired_subcritical_height/evidence

[[theory/g0_cycles/L13057_paired_subcritical_height/_index|..]]

[[theory/g0_cycles/L13057_paired_subcritical_height/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L13057_paired_subcritical_height/evidence/main.py
```

Both modes run the complete check, in seconds, with exact Python
integers and fractions. The only dependencies are the standard library
and the repository's evidence interface. All required certificate
constants are exposed in the [proof](../_proof.md) and entry point;
there are no external assets or cached-success inputs.

The program verifies the circular ordering of all 18641 rotation
points, both exact gap inequalities, and the rational height bound
below 548000000. It then checks every possible integer minimum
$199+1152t\le548000000$ twice: by the native odd recurrence with
its phase automaton, and by the exact complete-block recurrence.
There are 475695 candidates. Each must leave the grammar or fall below
its start. The native row check rejects 352090 by grammar and 123605
by descent; its longest accepted prefix has nineteen rows. The block
check rejects 444075 by grammar and 31620 by descent. Their stopping
points differ because a block check may reject a partial block at once.
A detected return, unfinished path, or exhausted guard fails with a
nonzero exit, including under optimization. The second implementation
is another author check, not independent review.

Eight native control cycles are recomputed with their own recurrences,
affine numerators, and cylinders. The positive base must remain cyclic
paired; the other seven must not. An exact positive rational paired
cycle inside the excluded band is also replayed, preserving the
ordinary-integrality distinction. Disposable results go to `output/`.

The mathematical link from these finite checks to arbitrary cycle
periods is the height bound and minimum congruence in the owning proof.
The entry point does not verify the whole paired branch, any asymptotic
input-cylinder floor, or an independent mathematical review.
