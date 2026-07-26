---
name: wall/wallb/connector/L331_prepayment_ledger/evidence
desc: |
  Machine evidence for L331: the cell constants and certificates,
  the ladder rebuilt from (a, b) with the double-entry return
  executed, both witness core pins and D3_7 reads, the ramp with
  the full slope-1 failure set and shift-5 control, the ceiling
  with tightness and the 510-class funnel, the constancy table
  with the spectrum sweep, the countdown reads, the
  816-LCD cycle ledger double-routed, and the pivot spine,
  bracket, and minimality sweep. Exact arithmetic; ~0.1 s --quick,
  ~0.3 s full.
tags: []
sources: []
created: 2026-07-24T00:21:47Z
updated: 2026-07-24T00:21:47Z
---

# wall/wallb/connector/L331_prepayment_ledger/evidence

[[wall/wallb/connector/L331_prepayment_ledger/_index|..]]

[[wall/wallb/connector/L331_prepayment_ledger/evidence/main.py|main.py]]: 47
exact-integer checks re-derived fresh from the cell constants (a, b): the s = 7
identities and ceiling certificate, the certified shift-s evaluator with an
executed falsifier, the modular-inversion ladder with the double-entry witness,
Lemmas CP1/CP2 with their ramp, funnel, and control legs, Theorem FS with the s
<= 10^4 spectrum sweep, the Corollary TG countdown reads, the CC(iv) cycle
ledger double-routed through exact rationals, and the Addendum PV
continued-fraction spine. `--quick` ~0.1 s, full ~0.3 s.

***

One leg, `main.py`, self-contained on the shared harness (47
checks); everything is re-derived fresh from the cell constants
(a, b) — the ladder by modular inversion, the evaluator from its
stopping rule, the funnel classes from their parity words — and
every machine value quoted in prose is transcribed verbatim from
its output. Runtimes: ~0.1 s `--quick`, ~0.3 s full.
