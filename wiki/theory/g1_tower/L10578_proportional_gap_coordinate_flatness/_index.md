---
name: theory/g1_tower/L10578_proportional_gap_coordinate_flatness
desc: "A fixed integral field multiplier turns mixed scalar descent into coordinate equations and preserves the cofinal flat-output supplier in both directions."
tags: []
sources: []
id: L10578
statement: "In Q(t), t^20=2, let c=2+t^17+2t^12+2t^9+2t^5+2t^4 and Delta=Norm(c)=2^17*224047. The mixed projection is pi(y)=[cy]_0/2. For B=sum V_delta P_delta, the coordinate equations 2B17=B0 and B12=B9=B5=B4=B0, with scalar B0/2, are equivalent to the original formal FLAT supplier up to fixed integer multipliers: V=cU and U=(Delta/c)V preserve degree and gap and multiply total coefficient norm by constants independent of h. At h6,a3,d14, the full coordinate integer kernel has rank65, is obtained by saturation indices 2^56 and224047^60 from c times the original full kernel, and has polynomial rank65 modulo224047 at u=2. Consequently every finite family of shifts of these65 rows is primitive at224047. No uniform input-height supplier is asserted."
status: proved
tier: 0
depends_on:
- L10563
- L10576
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T20:49:48Z
---

# theory/g1_tower/L10578_proportional_gap_coordinate_flatness

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10578_proportional_gap_coordinate_flatness/_proof|_proof]]: A fixed integral field multiplier turns mixed scalar descent into coordinate equations and preserves the cofinal flat-output supplier in both directions.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent
review, proof of the fixed-tape exclusion, or strict-keystone classification
is asserted. The finite clauses have only their stated domains.

[[theory/g1_tower/L10578_proportional_gap_coordinate_flatness/_proof|The proof]] gives the complete argument, dependency roles,
controls and limits.

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --integral-selection-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] states the exact
inputs, reconstruction, arithmetic and selectable finite parts. The full
check takes about five to eight minutes and does not test a cofinal height theorem.

## Roadmap

The stated auxiliary result is complete at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|The integral-selection sketch]] keeps the
nonzero-constant coefficient-height supplier open and states the tested
coordinate continuation.
