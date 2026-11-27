---
name: theory/g0_cycles/L2933_unbounded_paired_offset_envelopes
desc: "Complete cyclic offset bounds, odd-slope gauge and the remaining strict target choice."
tags: []
sources: []
id: L2933
statement: |
  Let a positive rational 3x+1 odd cycle have a cyclic presentation in
  R_s=(1^s,2,2), s in {0,1,2}, with at least one nonzero label. Index
  its nonzero labels s_i cyclically, let L_i count the following zero
  labels, and put x_i=18w_i+1 at those cuts. Fix a positive odd C.
  Choose odd integers q_i and target boundaries
  Y_i=Cw_i+3^(L_(i-1))*q_i-1. Require group i to output a positive
  exponent word v_i of length s_i+2+L_i and sum s_i+4+3L_i,
  followed by L_i ones, with these exact shared target boundaries.
  For each input q_i there is at most one permitted odd successor,
  and this partial successor map is nondecreasing. Every powered
  closed assignment therefore already closes in one source lap.
  Explicit finite rational intervals derived from the complete cyclic
  equations contain all assignments; exact enumeration within those
  intervals and literal word decoding is a complete decision procedure
  for this specified source, without a preset offset or power cutoff.
  For an ordinary source, closed assignments reconstruct ordinary
  nontrivial positive targets. All positive odd C parametrize the same
  targets by an integral translation of q. If max L_i <= r <= min s_i
  for one integer r, rotation by r actual odd steps supplies an
  assignment whose minimum equals the source minimum.
  Allowing every zero-run clock m_i in [0,2L_i], with main counters
  s_i+2+2L_i-m_i and s_i+4+4L_i-m_i, adds no target beyond clock zero
  when that clock allows every positive composition of its local totals.
  Clock zero admits the identity target on every ordinary source.
  The explicit rational guards and complete rejections in the proof
  concern this construction only. No ordinary-source strict descent,
  uniqueness of the rotation or identity, or cycle exclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:39:23Z
updated: 2026-10-27T16:39:23Z
---

# theory/g0_cycles/L2933_unbounded_paired_offset_envelopes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2933_unbounded_paired_offset_envelopes/_proof|_proof]]: Cyclic envelopes, gauge equivalence, ordinary rotations and exact failures of the tested repairs.

[[theory/g0_cycles/L2933_unbounded_paired_offset_envelopes/evidence/_index|evidence/]]: Complete offset intervals and literal replays for the rational guards, ordinary windows and native controls.

***

**Standing.** Author argument with exact executable finite checks; tier 0.
No independent whole-statement verification is claimed. The result separates
construction of a closed target from selection of a strict descent.

At slope 29 the two explicit seventeen-label rational guards have complete
smallest anchor sets of 65 and 49 odd integers. The grouped long-zero guard
has no odd integer in its complete smallest interval. None has an assignment,
even after allowing arbitrary offsets and source powers. These failures do
not exclude an ordinary source. The [proof](_proof.md) states the exact
scope of changed slopes, grouped returns and variable zero clocks.

On ordinary sources the slope change is a bijection preserving every target
value. Small coefficients therefore give no automatic minimum advantage.
Actual source rotations can close the construction, but preserve the minimum.
The enlarged clock family contains the actual source itself. The strict
consumer of [[theory/g0_cycles/L2931_powered_phase_minimum_descent/_index|L2931]]
is specific to its declared finite graph and does not extend by this result.

The [paired phase construction](../../../research/g0_cycles/dyadic_hole_lifting/reset_height/paired_phase_states.md)
retains the whole-target gap: select a closed target with a proved strict
rank, using the ordinary source's full arithmetic. Neither finite intervals
nor an existing unchanged-rank target supplies that selection.

## How to verify

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2933_unbounded_paired_offset_envelopes/evidence/main.py
```

## Roadmap

The scoped reduction and stated finite checks are complete at author standing.
L526 remains open. The unrestricted smaller-minimum supplier is equivalent to
L526; no strictly weaker keystone is claimed here.
