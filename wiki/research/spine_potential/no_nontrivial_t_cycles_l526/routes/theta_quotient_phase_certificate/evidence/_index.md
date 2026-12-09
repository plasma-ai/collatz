---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence
desc: |
  Theta-quotient probes at the literal phase: the interval probe of the
  N = 101, 431, 1967 wall models and the c = -1 twin (probe.py), the
  exact 46-dim (7,5) exemplar certificate (certificate_probe.py,
  ninety-digit directed rounding), the deepening reduction to the
  per-translate overlap lemma (deep_probe.py, scaling_reduction.py),
  and the unit-shift profile.
  Re-run from this location; exit 0 = green.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/certificate_formulation|certificate_formulation]]: The rational Q < 1 certificate formulation at the exact 46-dim (7,5)
exemplar with directed-rounding error control.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/certificate_probe.py|certificate_probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/deep_formulation|deep_formulation]]: The deepening formulation: reducing the non-enumerative certificate
to the per-translate overlap lemma.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/deep_probe.py|deep_probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/formulation|formulation]]: The theta-quotient formulation at the literal phase, fixed before
probing.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/probe.py|probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/scaling_reduction|scaling_reduction]]: The scaling reduction: what the current certificate imports (the
census) and the named lemma that would remove it.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/scaling_reduction.py|scaling_reduction.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/unit_shift_profile.py|unit_shift_profile.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/verdict|verdict]]: Probe verdict: Q < 1 certified at t = 0 at every scale tested;
planted hits and the twin's actual phase return HIT.

***

Three probe generations, each with its formulation fixed before
probing and its verdict recorded beside it: the exemplar certificate,
the deepening reduction, and the scaling reduction that names what the
certificate still imports. Committed logs are provenance only —
re-run the probes; exit 0 is green.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
