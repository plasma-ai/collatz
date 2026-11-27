---
name: theory/g2_divergence/L4529_changed_phase_pullback_boundary/evidence
title: "Exact changed-phase reduction and guarded source evidence"
desc: "Twenty analytic constants, all 65 rational shadows, the twelve short words, and the complete guarded source identity are recomputed exactly."
tags: []
sources: []
created: 2026-10-27T11:45:00Z
updated: 2026-10-27T11:54:14Z
---

# Exact changed-phase reduction and guarded source evidence

[[theory/g2_divergence/L4529_changed_phase_pullback_boundary/_index|..]]

[[theory/g2_divergence/L4529_changed_phase_pullback_boundary/evidence/main.py|main.py]]: ...

***

From the repository root, run:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4529_changed_phase_pullback_boundary/evidence/main.py
~~~

The entry point uses exact integers and rational numbers, has no external
or cached input, and takes a few seconds or less. It recomputes all
twenty constants in the analytic lower bound, the complete finite
candidate box, every resulting rational orbit, all eight relevant
core visits and their nondyadic affine constants, and the twelve short
word inequalities. A replay that has not closed fails explicitly.

It also verifies L4530's whole affine identity and congruences, six
ordinary lifts, the fixed tenth-delay witness with both literal joins,
and the signed and quinary controls. Those finite positive examples
are not asserted to be divergent. The infinite scope of L4529 rests
on its written reduction; the checks do not replace independent
mathematical review. Checks remain active under Python optimization.
