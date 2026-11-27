---
name: theory/g0_cycles/L2939_two_edit_ordinary_cycle_rigidity
desc: "Two positive ordinary 3x+1 cycles with a common presentation length at least 512 cannot differ at only one or two exponent positions."
tags: []
sources: []
id: L2939
statement: |
  Every positive ordinary accelerated 3x+1 cycle presented with K>=512
  odd phases has maximum X<3^(K/2-1). Consequently, if two such cycles
  have aligned exponent words of common length K that differ at at
  most two positions, then their aligned states and words coincide.
  The division totals may differ initially and the presentations may
  be repetitions. More generally, for two positive ordinary cycles
  with a common presentation length, an aligned common arc of L
  letters forces coincidence whenever both maxima are below 3^L.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:08:36Z
---

# theory/g0_cycles/L2939_two_edit_ordinary_cycle_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2939_two_edit_ordinary_cycle_rigidity/_proof|_proof]]: Explicit minimum-to-maximum growth and integer spacing on a shared arc, with separate finite and infinite logarithm ranges.

***

**Standing.** Author-recorded, tier 0, inheriting the author standing of
its logarithm premise. The [proof](_proof.md) retains the exponential
factor between minimum and maximum; it does not turn a minimum bound
into a polynomial maximum bound.

**Dependency roles.**
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
supplies its all-height minimum estimate and the stronger finite-range
estimate proved there. Its explicit finite certificate remains part of
that premise's warrant, without a new independent tier.

This rules out the proposed one- and two-position changed-count repairs
in the [[research/g0_cycles/ordinary_cycle_surgery/sparse_edits|sparse-edit
construction]]. It does not exclude distributed edits or all cycles.

**How to verify.** Read the argument and its cited premise. The exact
base inequalities and native controls are replayed from the repository
root by `uv run --no-sync python wiki/research/g0_cycles/ordinary_cycle_surgery/evidence/main.py`.
Finite replay does not replace the all-K proof.

## Roadmap

The stated obstruction is complete at author standing. The source-dependent
distributed target construction remains open.
