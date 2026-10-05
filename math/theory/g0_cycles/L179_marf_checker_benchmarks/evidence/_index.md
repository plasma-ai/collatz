---
name: theory/g0_cycles/L179_marf_checker_benchmarks/evidence
desc: |
  Machine evidence for L179: the enclosure witnesses and exact
  window decision, the five GCD branch certificates with coverage,
  the re-derived twin cycles and [1,136] basin audit, exact
  decrease witnesses for all 444 zoo rows (twin, basin re-run,
  honest T), the four-family A_J transport with Farkas kill on all
  40 templates, the seven-class exact S7 PASS derivation with
  brute-force cross-check and the alpha-only infeasibility, and
  mutation controls. Big ints and Fractions only; ~0.2 s.
tags: []
sources: []
created: 2026-07-23T18:14:37Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L179_marf_checker_benchmarks/evidence

[[theory/g0_cycles/L179_marf_checker_benchmarks/_index|..]]

[[theory/g0_cycles/L179_marf_checker_benchmarks/evidence/main.py|main.py]]: ...

***

One driver, no committed output: witnesses, certificates, and
margins are recomputed at run time from the definitions, so a
green exit is the whole evidentiary content. Claim-local helpers
live in `util/bench.py` (excluded from wiki indexing by design).
