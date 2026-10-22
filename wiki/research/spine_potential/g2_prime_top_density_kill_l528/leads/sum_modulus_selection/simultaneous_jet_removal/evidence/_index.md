---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_jet_removal/evidence
title: Exact evidence for the simultaneous-removal lattice
desc: |
  Replay the actual qualifying window and verify complete integer
  jet kernels, saturation, an all-output height lower bound and
  the distinct row-change and filtered-degree repairs.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T06:22:32Z
---

# Exact evidence for the simultaneous-removal lattice

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_jet_removal/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_jet_removal/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python main.py` from this directory, or give
its repository-relative path from the repository root. `--quick`
has the same coverage. Python optimization does not remove the checks.

The sole input asset is the unchanged literal
`c_local_removal/evidence/assets/removal.json.gz` beside this lead.
The driver imports that owner's `evidence/main.py` and its declared
`primitive_order_basis/evidence/util/primitive.py` helper. The
remaining runtime imports are the standard library, python-flint
with one thread, and `tools.Checker` and `tools.evidence_parser`.
Nothing is downloaded or written, and no private or cached verdict
is consumed.

The original checker replays the actual jump, both ranks and complete
signed scan through its qualifying-window function; its separate
r569/570 calibration is not run here. The new checks construct the full m=1 and m=2 jet
kernels by exact integer Hermite transformations, certify saturation
of their denominator images, and verify the exact lower bound in
the accompanying argument. They also check both row-change repairs
and the distinct degree-1359 control. The short reduction of the
multiplier kernel is unimodular preprocessing, not a shortest-vector
claim or the basis of the height lower bound.

These are author checks of finite statements. They certify neither
selection from a minimum-index bounded family nor an asymptotic
source hypothesis, and confer no independent tier.
