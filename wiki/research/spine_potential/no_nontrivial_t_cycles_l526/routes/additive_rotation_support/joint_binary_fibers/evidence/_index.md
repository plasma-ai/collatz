---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/joint_binary_fibers/evidence
title: Exact joint-fiber controls
desc: |
  Reconstructs five fixed integer controls, complete binary profiles,
  profile coalescence, exact conditional marginal kernels and their norms.
  It distinguishes fixed-subset joint probabilities from conditional
  resampling and retains every forcing and sign qualification.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T10:38:07Z
---

# Exact joint-fiber controls

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/joint_binary_fibers/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/joint_binary_fibers/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/joint_binary_fibers/evidence/main.py
```

The deterministic full check takes a few seconds, uses exact integers
and rational numbers, and writes no files. Its inputs are explicit
small witnesses in the checker. It enumerates all subsets of each
control, rather than drawing independent bit samples.

The check reconstructs the carry equations and verifies full profile
recombination, the aggregate binary carries, every marginal transfer,
stochastic normalization and the stated norm bounds. It pins the
four-state path's sum-58 collision, the denominator-59 word and its
original gcd, its differing actual and resampled triple probabilities,
the two positive minus cycles, and the repeated trivial control.
A shifted profile or omitted coalescing profile fails the witness
checks. The two minus controls have forcing minus one; the path has
one nonunit closing row; the denominator-59 control has common forcing
59. None is labeled a nontrivial positive unit-forcing cycle.

The universal identities and the limitations of the proposed estimates
are proved on the [mathematical page](../_index.md). This is finite
author evidence by Plasma AI. It proves no unrestricted fiber estimate,
cycle exclusion, or independent verification standing.
