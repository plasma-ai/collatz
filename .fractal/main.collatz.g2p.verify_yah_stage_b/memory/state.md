---
name: state
desc: Current verified state of the frozen YAH stage-(b) three-lot audit.
tags: []
sources: []
created: 2026-07-31T16:41:13Z
updated: 2026-07-31T16:41:13Z
---

# state

Lot 1 has a contract-complete `refuted-as-stated` verdict in `REPORT.md`.
The compact arithmetic itself survived an opposite-direction audit: 223 rules,
91 counter rules, exact macro transitions, and exact `+581`/conditional `-1419`
semantics on the bounded attack domains recorded in
`harness/results/lot1_independent.json`. The frozen bundle nevertheless fails
artifact fidelity: `run_fresh_stage_a.py` builds a duplicated
`math/g2_divergence` path and exits 2, the PDF named by `source_sha256.txt` is
not frozen, and `generated_rules.json`/`typed_rules.json` are cited but absent.

Lots 2 and 3 remain open. The next action is to audit the exact quota-gap
certificate and its consuming role, then the conditional one-way E-prime bridge
and every imported hypothesis, without reopening or weakening the filed Lot 1
verdict.
