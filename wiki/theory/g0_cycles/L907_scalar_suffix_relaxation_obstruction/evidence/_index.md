---
name: theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/evidence
desc: |
  Rational certificates place the explicit family in the target
  domain from t=64 onward. Finite controls check the prefix weight,
  rotation selector and distinction between fake and actual suffixes.
tags: []
sources: []
created: 2026-10-21T09:40:05Z
updated: 2026-10-21T09:40:05Z
---

# theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/evidence

[[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_index|..]]

[[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/evidence/main.py`.
Default and `--quick` run identical checks in seconds and write no files.
The entry point loads the repository-relative helper
`wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/util/compact_phase_checks.py`;
its only other nonstandard dependency is `tools.Checker`.

Integer and rational arithmetic checks `kappa<p0<pc`, `rho0<1/2`
and `8*1000000^2*64^2<2^64`. The monotonicity inequality used
for all larger parameters is checked at its elementary base. No huge
family word is constructed. The universal family and the parameter
choice defeating arbitrary `C,d,epsilon` rest on the proof.

The finite controls compare the actual and relaxed phase sums through
length eight, detect an unrealizable fake predecessor, check the
falling-factorial lower bound for `2<=b<=10`, and check contracting
rotation selectors on the deep cells in that range. Trivial closures
and the negative-conductor cycle through `-17` remain explicit controls.
