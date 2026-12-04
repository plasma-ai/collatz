---
name: theory/models_computation/ordered_phase_cover/L11021_good_cell_basin
desc: "Arbitrarily deep relaxed good-cell codes lead an ordinary integer orbit into a band cycle; existential clearing is not a quantitative bound."
tags: []
sources: []
id: L11021
statement: |
  Let gcd(r,A)=1, 1<A/r<2 and 0<A-r log_2(3)<1/r. If a positive
  odd integer x belongs to the relaxed forward common-level cube unions
  R_M for arbitrarily large M, its ordinary 3x+1 orbit eventually enters
  a positive ordinary common-J cycle of primitive period r, exponent
  sum A and maximum below 3h+1. Conversely every phase of such a cycle
  survives every sufficiently large modulus. Thus absence of this band
  cycle implies eventual clearing of every fixed finite integer interval;
  this existential depth statement gives no logarithmic-depth estimate.
status: proved
tier: 0
depends_on: ["L11020", "L10995", "L10996"]
created: 2026-10-29T10:52:00Z
updated: 2026-10-29T11:06:37Z
---

# theory/models_computation/ordered_phase_cover/L11021_good_cell_basin

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11021_good_cell_basin/_proof|_proof]]: Bounded native dynamics from unbounded precision, followed by fixed-order and full-word recovery.

***

Let gcd(r,A)=1, 1<A/r<2 and 0<A-r log_2(3)<1/r. If a positive
odd integer x belongs to the relaxed forward common-level cube unions
R_M for arbitrarily large M, its ordinary 3x+1 orbit eventually enters
a positive ordinary common-J cycle of primitive period r, exponent
sum A and maximum below 3h+1. Conversely every phase of such a cycle
survives every sufficiently large modulus. Thus absence of this band
cycle implies eventual clearing of every fixed finite integer interval;
this existential depth statement gives no logarithmic-depth estimate.

**Standing:** Proved, tier 0 (author-recorded). No independent examination or kernel proof is claimed.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]] supplies the native cube identity. [[theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover/_index|L10995]] supplies fixed order below eight-spread, and [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] supplies the good-cell common-J conclusion.

The [proof](_proof.md) uses positive forcing and one deterministic integer orbit; its mechanical comparison profile is rational, not a replacement integer source.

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
