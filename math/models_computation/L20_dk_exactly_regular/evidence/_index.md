---
name: models_computation/L20_dk_exactly_regular/evidence
desc: |
  Machine evidence for L20: the prefix affine identity and Terras
  bijection, the descent threshold identity, DFA-vs-oracle
  agreement (exhaustive, a deterministic adversarial per-class
  sweep at threshold-straddling members, and every class at deep
  high-part members m in {3, 5, 17, 1000} for k = 16 and 18),
  exact minimal complete-DFA counts at all nine even k <= 18, the
  M_c in {0, 1} census, and two mutation-falsifiability probes.
  Exact integer arithmetic; quick ~0.2 s, full ~13 s.
tags: []
sources: []
created: 2026-07-23T16:28:46Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L20_dk_exactly_regular/evidence

[[models_computation/L20_dk_exactly_regular/_index|..]]

[[models_computation/L20_dk_exactly_regular/evidence/main.py|main.py]]:
Exact-integer verifier (deterministic, exit 0 = green, ~13 s full /
~0.2 s --quick): the prefix affine identity and Terras bijection to
j <= 12, the descent threshold form T^j(n) < n iff n d > rho, the
constructed complete DFA against the direct orbit oracle
(exhaustively, on a threshold-straddling per-class sweep, and at deep
high-part members for k = 16, 18), the exact minimal state counts
5..645 at even k = 2..18 with the M_c in {0, 1} census, and two
mutation probes proving the sweep catches a false machine.

[[models_computation/L20_dk_exactly_regular/evidence/verify/_index|verify/]]:
Second-route check for L20, preserved from the fresh-context adversarial
verification round: a complete-DFA rebuild under a THIRD comparator semantics
(boolean geq-flag against the page's relation-state and ceil-halving forms) with
its own Moore minimization -- even-k minimal counts diffed exactly, the odd-k
minimal table computed, DFA-vs-oracle exhaustion, the threshold-straddling
sweep, and the M_c = 1 census extended to all k <= 18 including odd. Exit
0 = all six legs green.

***

Entry point: `main.py` (see the claim page for what each leg
checks and measured runtimes); `util/dk_dfa.py` holds the DFA
construction.
