---
name: g2_divergence/L541_saturation_ledger_and_dfa/evidence
desc: |
  Exact evidence for L541: exhaustive carry-ledger checks,
  discounted-prefix identities, the enumerated seam-convention
  audit, Fibonacci and phi certificates, a complete finite
  product-automaton proof of the four-triplings obstruction, and
  finite corroboration of clause (e)'s seam identity through thirty
  bits on the saturated stratum.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T00:00:00Z
---

# g2_divergence/L541_saturation_ledger_and_dfa/evidence

[[g2_divergence/L541_saturation_ledger_and_dfa/_index|..]]

[[g2_divergence/L541_saturation_ledger_and_dfa/evidence/main.py|main.py]]:
Deterministic exact checks, the finite-state emptiness certificate, and clause
(e)'s four equivalent forms on every 00-free odd word of at most thirty bits.

***

Run `python3 main.py --quick` from this folder; the default run and `--quick`
execute the same checks.  Expected runtime is under half a minute.  The Cesàro
bound and the bridge from its gauge to the no-\(00\) language remain named
registry inputs, not results of this finite leg.  The 84-convention audit is a
recorded negative on its own list only: clause (e) is where the seam display's
distinguished reading is proved, and `_proof.md` carries that proof.
