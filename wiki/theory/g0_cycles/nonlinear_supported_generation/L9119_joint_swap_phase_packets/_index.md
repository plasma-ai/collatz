---
name: theory/g0_cycles/nonlinear_supported_generation/L9119_joint_swap_phase_packets
desc: "Two unpaid swaps can jointly close a native cycle and give literal ordinary packets outside the single-swap class."
tags: []
sources: []
id: L9119
statement: |
  For words w=abcd and v=badc, write K_ab=D_b*C_a-D_a*C_b
  and K_cd=D_d*C_c-D_c*C_d. Then C_v-C_w=Y_c*Y_d*K_ab
  +X_a*X_b*K_cd. For blocks(1,1),(1,1,3,1),(2,1,2),(3),
  the two increments are29160 and35840, neither zero modulo13,
  with sum65000. At offset499 both words are primitive positive
  integer cycles, with maxima37895 and36599. No rotation and
  single adjacent two-block swap of the source gives this target.
  For the corresponding ordinary words, H_1(x)=(25*x+2745)/128
  and H_2(x)=(1708287*x+1139935)/1048576 both satisfy
  T_v H_i=H_i T_w. H_2 is the positive phase combination
  (717*P_0+1983*P_1+1396*P_7)/4096. For every x>=17,
  source prefix4 exceeds every target prefix under either map.
  Both maps have literal positive ordinary open-window realizations.
  These witnesses do not supply a complete ordinary cyclic source
  or inherited target support.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:50:48Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9119_joint_swap_phase_packets

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9119_joint_swap_phase_packets/_proof|_proof]]: Two unpaid swaps can jointly close a native cycle and give literal ordinary packets outside the single-swap class.

***

**Standing.** Author-recorded, tier0. The [proof](_proof.md)
states the argument and its scope. No independent review is claimed.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/_index|joint carry and phase-mixture sketch]]
uses this result while retaining whole ordinary-source coverage and frozen
support as separate open obligations.

## Evidence

Run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence/_index|evidence scope]]
distinguishes finite checks from the written all-period arguments.
This result does not prove L526.

## Roadmap

The stated joint-swap phase packet construction is closed at author standing (tier 0; no independent review or Lean formalization). Whole ordinary-source coverage and frozen-support payment remain open in [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/_index|the joint carry and phase-mixture sketch]].
