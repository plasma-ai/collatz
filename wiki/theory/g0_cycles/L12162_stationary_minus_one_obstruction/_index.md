---
name: theory/g0_cycles/L12162_stationary_minus_one_obstruction
desc: "No stationary correction minus one supplies a legal ordinary target on the conductor-unit twenty-one-edge boundary cycle, even with a source-dependent slope."
tags: []
sources: []
id: L12162
statement: |
  Let g=1004872583 and let l_j be a nonempty cyclic list of length J of
  nonnegative integers. Suppose positive integers N_j satisfy
  2^(36+l_j) N_(j+1)=3^(21+l_j) N_j+2^l_j g,
  gcd(N_j,g)=1 at every boundary, and D=2^a-3^t>0, where
  t=21J+sum l_j and a=36J+sum l_j. There is no rational Gamma
  for which z_j=Gamma*N_j-1 are positive odd integers and each transition
  z_j to z_(j+1) is a positive unit exponent word of length 21+l_j
  and clock 36+l_j. Gamma may be chosen separately for the source.
  This excludes only the stationary correction -1 construction.
status: proved
tier: 0
depends_on: [L11060]
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:12:34Z
---

# theory/g0_cycles/L12162_stationary_minus_one_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12162_stationary_minus_one_obstruction/_proof|_proof]]: Ordinary slope denominators and three valuation ranges reduce every stationary minus-one target to a retained negative spectrum.

***

The [_proof.md](_proof.md) eliminates every dyadic valuation after
ordinary target admission forces the slope's odd denominator to disappear.

**Dependency roles.**
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|L11060 supplies the complete negative (21,36) and (25,40) numerator spectra]].
The gcd and stationary-slope reduction are proved here. No finite cutoff
on the slope and no heuristic distribution premise is used.

**Standing.** Author-recorded proof, tier 0. No independent review or
solution of the complete ordinary half-target implication is claimed.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter supplies the least-period descent context]].
[[research/g0_cycles/full_u_weighted_selection/actual_order_selection|The selection sketch distinguishes the full ordinary implication from these literal-template results]].

## How to verify

Read the proof and replay the consumed finite spectra from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence/main.py

The reduction is algebraic. Varying corrections, different target cuts
and actual-order partial constructions remain outside its conclusion.

## Roadmap

The stationary-family claim is closed at author standing. Actual-order varying corrections remain open in the linked selection sketch.
