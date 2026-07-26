---
name: models_computation/L140_nonaffine_boundary_empty/evidence
desc: |
  Machine evidence for L140: the v_2-step facts F1-F3, exact key
  periodicity of min(v_2(n+1), K) with the collision below the
  exact period, flat-tie kill instances on the realized halving
  cycles of a 13-modulus grid, per-edge constancy of generalized
  secondaries, the B = n scope note, and mutation probes. Exact
  integer arithmetic; quick about 0.1 s, full about 1.4 s.
tags: []
sources: []
created: 2026-07-23T18:32:52Z
updated: 2026-07-25T00:56:51Z
---

# models_computation/L140_nonaffine_boundary_empty/evidence

[[models_computation/L140_nonaffine_boundary_empty/_index|..]]

[[models_computation/L140_nonaffine_boundary_empty/evidence/main.py|main.py]]:
Single evidence program: seven checks covering the v_2-step facts, key
periodicity, flat-tie kill instances, generalized secondaries, the B = n scope
note, and two mutation probes; exit 0 iff all pass.

***

Entry point: `main.py` (see the claim page for what each leg
checks and measured runtimes); the halving-cycle realization
follows L139's walk-landing construction, re-implemented here
claim-locally.
