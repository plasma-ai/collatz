---
name: theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover
desc: "One integer, rank and level determine a correlated pair of native residue cubes, with exact full-numerator endpoints."
tags: []
sources: []
id: L11020
statement: |
  For a primitive positive ordinary 3x+1 cycle with minimum h>2,
  maximum X<=3h+1, period r and exponent sum A, retain the complete
  common-level representation and original D=2^A-3^r. The endpoint
  congruences and paired middle decoder in the proof exactly test the
  same full binary numerator equation. At the fixed powers 2^M and 3^n
  just above B=3h_hi+1, every source phase lies in the correlated
  join J(r,A) defined in the proof, so r<=|J(r,A)|. Endpoints share one
  integer, starting rank and starting level. Reflected coefficients satisfy
  c_l*c_(t-l)=2^(A-1)3^(r-3). No uniform bound on |J| is asserted.
status: proved
tier: 0
depends_on: ["L10996"]
created: 2026-10-29T10:52:00Z
updated: 2026-10-29T11:06:37Z
---

# theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_proof|_proof]]: Native identities, one-source endpoint and phase joins, reflected coefficients and exact paired completion.

***

For a primitive positive ordinary 3x+1 cycle with minimum h>2,
maximum X<=3h+1, period r and exponent sum A, retain the complete
common-level representation and original D=2^A-3^r. The endpoint
congruences and paired middle decoder in the proof exactly test the
same full binary numerator equation. At the fixed powers 2^M and 3^n
just above B=3h_hi+1, every source phase lies in the correlated
join J(r,A) defined in the proof, so r<=|J(r,A)|. Endpoints share one
integer, starting rank and starting level. Reflected coefficients satisfy
c_l*c_(t-l)=2^(A-1)3^(r-3). No uniform bound on |J| is asserted.

**Standing:** Proved, tier 0 (author-recorded). No independent examination or kernel proof is claimed.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] supplies the complete common-level source representation and original numerator.

The [proof](_proof.md) defines every set and preserves both native identities and full cyclic closure obligations.

The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] checks the stated
finite domains and controls. From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/native_windows.py
```

Its `--quick` mode omits the largest cells. Finite tests do not establish
uniform exclusion or promote verification standing.

## Roadmap

The [[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] retains the
uniform native-count, arbitrary-height, noncoprime, nonidentity-order and
strict ordinary-descent obligations. No whole-cycle or divergence result
is asserted here.
