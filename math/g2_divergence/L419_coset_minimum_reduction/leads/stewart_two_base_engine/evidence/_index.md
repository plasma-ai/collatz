---
name: g2_divergence/L419_coset_minimum_reduction/leads/stewart_two_base_engine/evidence
desc: |
  The Stewart crossover check: recomputes both signed coset
  minima at L419's live rungs, sweeps the published floor over
  disclosed constants against the recorded window demand, and
  exits nonzero if any valid swept floor reaches the demand.
  Exit 0 = green.
tags: []
sources: []
created: 2026-07-26T07:37:13Z
updated: 2026-07-26T07:40:35Z
---

# g2_divergence/L419_coset_minimum_reduction/leads/stewart_two_base_engine/evidence

[[g2_divergence/L419_coset_minimum_reduction/leads/stewart_two_base_engine/_index|..]]

[[g2_divergence/L419_coset_minimum_reduction/leads/stewart_two_base_engine/evidence/main.py|main.py]]:
The priced-crossover check: parses the rung list from L419's live
evidence, recomputes both signed full-period coset minima and z_max
by exact integer arithmetic, and evaluates Stewart's displayed floor
over the disclosed C sweep against the Poisson-scale window demand.
Deterministic; runtime under 2 s.

***

The sweep is a sensitivity diagnostic, not an application with
Stewart's actual effective constant (which the paper does not make
explicit); the C = 0 column is formal and the D <= 25 rows are
outside the theorem's range, both labelled rather than used. The leg
prices the engine at computable scales; it discharges no bridge
obligation.
