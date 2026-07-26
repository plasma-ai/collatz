---
name: models_computation/L42_cousin_kill_rig/evidence
desc: |
  Machine evidence for L42: word-for-word segment-inventory
  comparison to k = 400, composition on 632 start values, the
  20-step immortal cycle at E(5) and the 640-step cycle at E(17),
  the D-vs-D' contrast on a shared seed, the bridge identity
  T'(n) = -T(-n) swept to 10^6, and two mutation-falsifiability
  probes. Exact string and integer arithmetic; quick ~0.1 s,
  full ~3 s.
tags: []
sources: []
created: 2026-07-23T17:10:51Z
updated: 2026-07-25T00:56:51Z
---

# models_computation/L42_cousin_kill_rig/evidence

[[models_computation/L42_cousin_kill_rig/_index|..]]

[[models_computation/L42_cousin_kill_rig/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.1 s, full ~3 s): word-for-word
segment-inventory comparison of D' runs to k = 400, the composition checkpoint
law on 632 start values, the 20-step immortal cycle at E(5) and the 640-step
cycle at E(17), the D-vs-D' contrast from the shared seed 5, the bridge
identity T'(n) = -T(-n) swept to 10^6, and two mutation-falsifiability probes
-- exact string and integer arithmetic only.

***

One entry point. main.py certifies the claim's exact inventories,
both realized cycles, the D-vs-D' contrast, and the bridge identity
sweep, in quick and full modes, exact integer arithmetic throughout.
