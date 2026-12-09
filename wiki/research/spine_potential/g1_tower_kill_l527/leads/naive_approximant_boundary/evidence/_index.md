---
name: research/spine_potential/g1_tower_kill_l527/leads/naive_approximant_boundary/evidence
desc: |
  Exact check of the naive-approximant boundary: closed form equals the
  direct series 2-adically, denominators exactly 3^{D_{i-1}} in lowest
  terms, error valuation exactly D_i + i - 1, and the deficit crossover
  by integer power comparisons; stdlib only, exit 0 = green.
tags: []
sources: []
created: 2026-08-01T07:23:26Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/leads/naive_approximant_boundary/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/naive_approximant_boundary/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/naive_approximant_boundary/evidence/naive_boundary_check.py|naive_boundary_check.py]]: ...

***

A single exact checker, naive_boundary_check.py, backs the
naive-approximant boundary lead: it verifies 2-adically (to at least
900 bits) that the closed form for the ray value equals the direct
per-'1' series, that the partial sums have denominators exactly
3^{D_{i-1}} in lowest terms with error valuation exactly D_i + i - 1,
and that the crossover deficit sign pattern falls out of integer power
comparisons. Stdlib only; exit 0 is the green gate. Survived-probe
evidence for finite identities — it proves nothing beyond what it
checks.

`naive_boundary_check.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
