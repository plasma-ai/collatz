---
name: theory/g0_cycles/L2784_contextual_padding_clock_obstruction
desc: "A rational tail forbids every padding depth for two returns of a fixed affine dictionary."
tags: []
sources: []
id: L2784
statement: |
  Let F_e(x)=(3x+1)/2^e, U_r=(1,2)^r(1,1,3), and J(x)=(23x+80)/27.
  For r=7 and for r=9, there is no integer s>=0 and no positive exponent
  word v of counts (2r+3+3s,3r+5+5s) satisfying the affine identity
  F_v J=J F_(U_r U_0^s). For r=7 the forced rational test orbit never
  reaches 31/5; for r=9 its first hit has counts (78,123), whose clock
  defect relative to (21,32) is -12 and is invariant under later laps.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2784_contextual_padding_clock_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2784_contextual_padding_clock_obstruction/_proof|_proof]]: Backward literalness turns a formal padding identity into a falsifiable two-clock orbit condition.

***

The claim concerns this exact common affine map and this padding language.
It does not exclude source-conditioned state maps or hypothetical ordinary
cycles. The [[research/g0_cycles/nonaffine_words/mixed_returns|mixed-return sketch]]
explains both the repaired small returns and the remaining selector.

**Standing.** Author-recorded proof with finite rational trajectory
certificates, tier 0. Read [_proof.md](_proof.md), then run the
[[research/g0_cycles/nonaffine_words/evidence/_index|shared exact evidence]],
which regenerates the entire trajectories from their exact seeds and
checks the cycles, first hits and both clocks.

## Roadmap

The stated all-depth obstruction is complete at author standing. It leaves
the ordinary mixed-return coverage problem open.
