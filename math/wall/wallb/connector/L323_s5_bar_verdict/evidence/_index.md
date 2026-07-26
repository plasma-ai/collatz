---
name: wall/wallb/connector/L323_s5_bar_verdict/evidence
desc: |
  Machine evidence for L323: the margin and window certificates,
  the certified shift-7 evaluator with its executed falsifier, the
  exhaustion closed form with shift-5 and perturbation controls,
  both TQ7 faces on the full grids (members to ~2^600), the
  class-exit pair probe-for-probe, the jump pins, the exponent-816
  absorption signs double-routed, and the kill-only budget. Exact
  integer arithmetic; ~0.15 s --quick, ~0.2 s full; exit 0 =
  green.
tags: []
sources: []
created: 2026-07-23T23:50:52Z
updated: 2026-07-23T23:50:52Z
---

# wall/wallb/connector/L323_s5_bar_verdict/evidence

[[wall/wallb/connector/L323_s5_bar_verdict/_index|..]]

[[wall/wallb/connector/L323_s5_bar_verdict/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.15 s, full ~0.2 s; 33 checks): the margin
and window integer certificates, the certified shift-7 evaluator with its
executed falsifier, the TQ7a exhaustion closed form with shift-5 and
perturbation falsifiers, both TQ7 faces on the anchor and deep grids (members
to ~2^600), the class-exit pair probe-for-probe, the Lemma JP jump pins, the
exponent-816 absorption signs double-routed, and the kill-only budget.

***

One leg, `main.py`, self-contained on the shared harness (33
checks). The evaluator protocol (the certified stopping rule and
its falsifier), the grids, and the probe menu are documented in its
docstring; every machine value quoted in the claim's prose is
transcribed verbatim from this leg's output. Runtimes: ~0.15 s
`--quick`, ~0.2 s full (full extends the TQ7a sweep, the deep grid
to t = 600, and the battery sizes).
