---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/evidence
desc: "Exact reconstruction of packet identities, full affine peak certificates, native controls, resets and finite obstructions."
tags: []
sources: []
created: 2026-10-29T00:19:34Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/evidence

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/evidence/main.py|main.py]]: ...

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/evidence/main.py

The default and `--quick` checks have identical coverage. Python integers,
Fractions, and the installed SymPy package are used; no floating-point
bound is used. The driver verifies the entire finite affine-prefix
certificates for E,F,S and U,V, positive donor identities, ordinary open
windows, explicit cyclic native tests, source-first anchors, reset tables,
the three complete native partial graphs, the existing norm counterexample,
and retained native controls. Runtime is expected to be a few minutes or
less. All failures remain failures under Python optimization.

`produce.py` optionally replays the stated exploratory finite dictionaries,
norm range and target-pair packet minima. These are research domains, not
a universal return theorem. Exact words and parameters are embedded in
the local implementation; no cached output is an input. Both entry points
write only under ignored `output/`.

The all-language conclusions use the written proofs, especially the
source-integrality intersection, cyclic joins and full affine guards.
Finite cyclic examples are rational/native controls, not ordinary
countercycles. The evidence is author checking and confers no independent
verification tier.

`util/README.md` describes the files in `util/`.
