---
name: theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count
desc: "The fixed-depth native joint-count estimate sufficient for full band exclusion remains open, with its finite cutoff specified."
tags: []
sources: []
id: L11024
statement: |
  For every coprime cell r<A<7r/4 with r>q_35227 and
  0<A-r log_2(3)<1/r, define C_*,U,h_lo,h_hi,B and J(r,A) exactly
  as in L11020. Here q_35227 is the zero-based continued-fraction
  denominator of log_2(3) used by L11015. At the first native powers
  2^M and 3^n strictly above B, the correlated integer join satisfies
  |J(r,A)|<=2^4096 B^(1/16). An empty minimum interval has empty join.
  This is a proposed uniform estimate; finite tested cells do not prove it.
status: open
depends_on: ["L11020", "L11014", "L11015", "L328"]
created: 2026-10-29T10:52:00Z
updated: 2026-10-29T14:25:53Z
---

# theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/consumer|consumer]]: An explicit count constant gives a period cutoff below the retained finite exclusion; its count premise remains unproved.

***

For every coprime cell r<A<7r/4 with r>q_35227 and
0<A-r log_2(3)<1/r, define C_*,U,h_lo,h_hi,B and J(r,A) exactly
as in L11020. Here q_35227 is the zero-based continued-fraction
denominator of log_2(3) used by L11015. At the first native powers
2^M and 3^n strictly above B, the correlated integer join satisfies
|J(r,A)|<=2^4096 B^(1/16). An empty minimum interval has empty join.
This is a proposed uniform estimate; finite tested cells do not prove it.

**Standing:** Open; no verification tier is asserted.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]] defines the original-unit joint cover.
[[theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_index|L11014]] supplies the height bound,
[[theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion/_index|L11015]] supplies finite coverage, and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies only the qualified published measure in the conditional consumer, not a proof of this count.

The [conditional consumer](consumer.md) proves the implication to full band exclusion with checked finite overlap. The count itself and the arbitrary-height consumers remain open.

The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] checks the stated
finite domains and controls. From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/native_windows.py
```

Its `--quick` mode omits the largest cells. Finite tests do not establish
uniform exclusion or promote verification standing.

## Roadmap

[[theory/models_computation/ordered_phase_cover/L11030_shell_envelope_consumer/_index|L11030]]
proves that an original-anchor per-class shell envelope, H8, implies
the stronger bound E<2^20 B^(1/16). H8 is unproved; its finite first
tests do not discharge this claim's uniform-count obligation.

The [[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] retains the
uniform native-count, arbitrary-height, noncoprime, nonidentity-order and
strict ordinary-descent obligations. No whole-cycle or divergence result
is asserted here.
