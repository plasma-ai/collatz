---
name: wall/format/L175_windowed_format_infeasibility/evidence
desc: |
  Machine evidence for L175: the slot system (zero violations, 8
  tight slots per gauge, acyclic tight graph, beta' slack >= 1),
  exact tail ratios at 21/20, the frozen 4-subinterval corner
  certificates in both gauges, the conjugacy table facts, the pin
  pair, and the consequence bigints. Quick ~1.5 s; full ~5 s.
tags: []
sources: []
created: 2026-07-23T23:08:07Z
updated: 2026-07-23T23:08:07Z
---

# wall/format/L175_windowed_format_infeasibility/evidence

[[wall/format/L175_windowed_format_infeasibility/_index|..]]

[[wall/format/L175_windowed_format_infeasibility/evidence/main.py|main.py]]:
Exact-certificate verifier: the U27 transfer tables rebuilt from scratch with
the negation-conjugacy facts, the strict-DAG potential (zero violations,
exactly 8 tight slots per gauge) with the perturbed potential's slack floors,
tail domination R_a(21/20) < 1 on all 18 rows in both gauges, the frozen
4-subinterval corner certificates covering [100663/10^5, 21/20], the L160
feasibility pin against the ceiling, the bigint digit bounds gamma(C1=0) >=
0.6092 and ceiling <= 0.6102, and the Krasikov-Lagarias separation arithmetic.
~1.5 s quick, ~5 s full.

***

Machine evidence for L175 on the shared harness; exact
arithmetic in every committed certificate. Quick mode ~1.5 s (skips
the 640000-exponent bigint digit certificates); default/full ~5 s.
