---
name: models_computation/L67_transducer_dk_rederivation/evidence
desc: |
  Machine evidence for L67: exact minimal one-step relation sizes
  (9/9/11) with an exhaustive T-arithmetic check, the composition
  ladder reproducing the exact |R_j| table to the certified
  horizons, per-k canonical isomorphism of the algebra-free D_k^A
  against the independently built parity-prefix automaton B_k,
  fresh direct-orbit oracles for both machines, exact-rational
  growth-ratio brackets, and two mutation-falsifiability probes.
  Exact integer arithmetic; quick ~0.2 s, full ~28 s.
tags: []
sources: []
created: 2026-07-23T17:20:00Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L67_transducer_dk_rederivation/evidence

[[models_computation/L67_transducer_dk_rederivation/_index|..]]

[[models_computation/L67_transducer_dk_rederivation/evidence/main.py|main.py]]:
Exact re-derivation of the one-step carry automata (minimal sizes
9/9/11) and the composition ladder's |R_j| table, isomorphism of the
algebra-free and algebra-side D_k builds, agreement of both with the
direct dip oracle, growth-ratio brackets in exact rationals, and two
mutation controls.

***

Entry point: `main.py` (see the claim page for what each leg checks
and measured runtimes); `util/dfa.py` holds the generic automaton
operations (subset construction, relation composition, trailing-pad
closure, minimization, canonical form), `util/rel.py` the
rig-specific builders and the independent algebra-side construction.
