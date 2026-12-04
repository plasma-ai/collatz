---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence
desc: "Reconstructed exact words, controls, phase moments, support differences and finite coarse assembly tests."
tags: []
sources: []
created: 2026-10-28T20:50:48Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence/main.py

The entry point runs every required module with integer, Fraction and exact
SymPy arithmetic. All witness inputs are embedded in the retained code;
outputs are disposable and regenerated under ignored output/. Default and
--quick have identical coverage. Runtime is normally under a minute.

Coverage includes the retained native3x-1, negative ordinary, multiplier-five
and positive1 controls; the clock-resultant and transposition bounds; all
rotations and cut representations of the listed swap words; the joint offset499
witness and exclusion of all single-swap representations; both ordinary open
packets and complete affine peak comparisons; positive phase smoothing and
primitive binary two-phase tests through length10; complete same-clock moment
tests on the three stated words; and all quarter-weight packet edges of length
at most one source period on four stated rational sources, followed by directed
cycle detection. Search for the native joint witness stops at its first
qualified witness; it is not a larger census. The written proofs carry the
all-period conclusions. No script proves universal ordinary source coverage.

`util/README.md` describes the files in `util/`.
