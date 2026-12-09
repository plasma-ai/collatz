---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/full_modulus_m2
desc: |
  The two-block (m = 2) kill engine for the
  full_modulus_exponential_congruence lead: two_block_kill.py exhausts
  small-cell two-block compositions and checks the corner's exact
  exponent inequalities without constructing Delta,
  independent_audit.py re-derives the reduction by affine
  concatenation, twin_certificate.py is the exact twin-spend
  certificate for the (11,7) 3n-1 cycle, and run_all.py aggregates
  the suite with planted controls and a deterministic rerun.
tags: []
sources: []
created: 2026-07-31T03:39:09Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/full_modulus_m2

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/full_modulus_m2/README|README]]: Run instructions for the m = 2 kill engine of the
full_modulus_exponential_congruence lead: the run_all.py command
with its scratch output-directory argument, and the expected
AGGREGATE RESULT PASS terminal line with its row counts, planted
controls, compile leg, and deterministic-rerun check.

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/full_modulus_m2/independent_audit.py|independent_audit.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/full_modulus_m2/run_all.py|run_all.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/full_modulus_m2/twin_certificate.py|twin_certificate.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/full_modulus_m2/two_block_kill.py|two_block_kill.py]]: ...

***

The 2.12 two-block candidate's evidence suite: a primary engine, a
structurally independent audit, and the twin-spend certificate, run
whole by run_all.py toward its AGGREGATE RESULT PASS line. The corner
Delta is never constructed — the corner leg checks only the exact
exponent inequalities of the proof.

The Python scripts in this subdirectory are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
