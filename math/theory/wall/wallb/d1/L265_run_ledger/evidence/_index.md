---
name: theory/wall/wallb/d1/L265_run_ledger/evidence
desc: |
  Machine evidence for L265: the RL1 climb/value/census battery
  (engineered members to ~2^180), the RL2 mechanical-word cap scan
  with side certificates, the RL-defer attainment and stretch scans
  with the 0^100 witness, every certified constant (N1/N2/N3, K_up,
  wall, collar, the 39-vs-41 boundary, the 2^20 collar), the exact
  N*/N** headline rationals, and the in-vivo product/anchor/chain
  legs. Quick and full both < 1 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:05:19Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d1/L265_run_ledger/evidence

[[theory/wall/wallb/d1/L265_run_ledger/_index|..]]

[[theory/wall/wallb/d1/L265_run_ledger/evidence/main.py|main.py]]: ...

***

One entry point, `main.py` (`--quick` narrows the scan fences; both
modes run well under a second and cover every certificate). All
verdict paths are exact: integer power comparisons for every
certificate and Phi compare, Fraction arithmetic for the N*/N**
assembly, prefix-sum integer compares for the cap scans. The D3
evaluator stops under the certified majorant (3^3 < 2^5) and fails
loud at its cap rather than returning a capped value. The original
estate's external canonical-checker cross-check (window verdicts
88/88 against a frozen checker) is superseded by self-containment:
this leg re-establishes the same window verdicts from its own
primitives.
