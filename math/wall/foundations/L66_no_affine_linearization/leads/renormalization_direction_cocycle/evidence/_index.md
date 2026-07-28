---
name: wall/foundations/L66_no_affine_linearization/leads/renormalization_direction_cocycle/evidence
desc: |
  Exact first probe of the renormalization-direction reading: the
  standard words and companion transfers at L261's ten certified
  rungs, all nine Wronskians, the distinction between the singular
  axis chart and genuine projective separation, the unconditional
  last-term bound with its Christoffel-free rate, sign covariance,
  endpoint alternation, and the nested slope brackets at log_2 3.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# wall/foundations/L66_no_affine_linearization/leads/renormalization_direction_cocycle/evidence

[[wall/foundations/L66_no_affine_linearization/leads/renormalization_direction_cocycle/_index|..]]

[[wall/foundations/L66_no_affine_linearization/leads/renormalization_direction_cocycle/evidence/main.py|main.py]]:
Exact integer/rational checks at the ten L261-certified convergents.
The script constructs L337's standard words, checks their length,
letter sum, and prefix discrepancy, verifies the common second-order
recurrence and its companion matrices, and checks all nine
Wronskians. It then compares
the raw axis chart rho/D with the inverse chart D/rho and the squared
normalized wedge, checks the coarse q_j q_{j+1}/32 bounds where the
next certified rung is available together with the unconditional
last-term bound rho_j >= 2^(p_j - 2) and its Christoffel-free
q_{j+1}/8 rate, and verifies that changing the
Collatz sign flips rho and the oriented Wronskian while leaving D,
the transfer matrices, and the absolute determinant unchanged. It
closes with the endpoint sign alternation and the nested slope
brackets around log_2 3 of width 1/(q_j q_{j+1}).

***

The domain is exactly ten rungs and nine adjacent pairs. The finite
projective-collapse pattern is evidence, not an all-rung asymptotic
or a cohomology computation on a compact carrier. `main.py` is
deterministic, standard library, exact arithmetic, about one second;
`--quick` is accepted and runs the same finite inventory. Exit 0 =
every stated check passes.
