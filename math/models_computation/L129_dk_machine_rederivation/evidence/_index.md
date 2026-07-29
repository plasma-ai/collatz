---
name: models_computation/L129_dk_machine_rederivation/evidence
desc: |
  Machine evidence for L129: the general-(m, b) descent layer
  re-derived from claim-local code — affine identity derived
  two ways at all three rigs, descent trichotomy vs orbit
  simulation, threshold-fold and event-union DFAs checked
  language-equivalent per k, minimal-size and survivor tables,
  stability levels, the b = -1 finite-piece inventory with
  semantic witness, straddle-and-lift adversarial samples, and
  mutation probes. Quick ~0.2 s, full ~15 s.
tags: []
sources: []
created: 2026-07-23T17:33:57Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L129_dk_machine_rederivation/evidence

[[models_computation/L129_dk_machine_rederivation/_index|..]]

[[models_computation/L129_dk_machine_rederivation/evidence/main.py|main.py]]:
Deterministic verifier (exit 0 = green; --quick ~0.2 s, full ~15 s): the affine
prefix identity two ways at all three rigs, the descent trichotomy against
direct orbit simulation, threshold-fold vs event-union DFA language equivalence
per k, minimal-size and survivor tables against the recorded and DP values, the
exhaustive-plus-adversarial oracle (straddle-and-lift samples at 63 bits),
coefficient blindness, the stability levels, the b = -1 finite-piece inventory
(1,755 pieces, semantic witness), ray bounds <= 1, and three
mutation-falsifiability probes.

[[models_computation/L129_dk_machine_rederivation/evidence/verify/_index|verify/]]:
Second-route check for L129, preserved from the fresh-context adversarial
verification round: a THIRD minimal-DFA construction (residual-descriptor
consing — per-class trichotomy folded to a two-integer tail descriptor, a
Moore-minimized descriptor tail system, bottom-up consing of the prefix layers,
a final cross-system Moore pass) matching all recorded minimal complete sizes,
with a semantic oracle, the b = -1 piece census, and a sabotage control. Exit
0 = green (~5 s).

***

Run `python3 main.py --quick` (0.2 s measured) or `python3 main.py`
(full, ~15 s measured niced under concurrent load). Exit 0 iff every
check passes. The
constructions live in `util/descent.py`; everything is exact integer
arithmetic, deterministic, with no sampling.
