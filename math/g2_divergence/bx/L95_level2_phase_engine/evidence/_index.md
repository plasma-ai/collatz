---
name: g2_divergence/bx/L95_level2_phase_engine/evidence
desc: |
  Machine evidence for L95: the mod-9 transfer tables recomputed
  from the package axioms in both gauges with the ray-pattern
  cross-check, the 12 certificate inequalities as integer
  comparisons, the exponent/constant/KL-Count-conversion
  certificates, the level-2 ceiling certificates (feasibility,
  5/4 infeasibility, rho* brackets, the 0.001 gap), and worst-case
  adversarial dynamics from every start class.
tags: []
sources: []
created: 2026-07-23T20:53:26Z
updated: 2026-07-24T01:27:34Z
---

# g2_divergence/bx/L95_level2_phase_engine/evidence

[[g2_divergence/bx/L95_level2_phase_engine/_index|..]]

[[g2_divergence/bx/L95_level2_phase_engine/evidence/main.py|main.py]]:
Exact-integer verifier: the mod-9 transfer system rebuilt from the package
axioms (live sets, child labels, ray-pattern cross-check), the 12 transfer
inequalities at (R, S) = (1249, 1000), the gamma > 1/4 and gamma > 8/25 power
certificates with c0 and c' > 1/6, the level-2 method ceiling (5/4 infeasible,
the rho* brackets, the ceiling-gap comparison), and D rounds of worst-case
adversarial population dynamics from every start class in both gauges. ~0.1 s.

[[g2_divergence/bx/L95_level2_phase_engine/evidence/verify/_index|verify/]]:
Second-route check for L95, preserved from the fresh-context adversarial
verification round: rho* isolated independently by Fraction bisection on
r^6 - r^2 - r - 1, an adaptive-adversary count recursion (the true MDP optimum,
not the potential's static relaxation) to depth 64 in both gauges, and an
end-to-end genuine-T backward tree of u0 = 8 to depth 40 with the count floor at
every dyadic boundary. Exit 0 = all checks green.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.05 s, full ~0.1 s) checks, in order: the mod-9
transfer system recomputed from the package axioms (doubling 6-cycle,
O-enabled classes, Lemma-A child labels, live sets, the live-live-dead
ray pattern) in both gauges; the 12 transfer inequalities
1000 * LHS >= 1249 * u(a) in integers, the eps = -1 vector being the
a -> 8a gauge pullback; the exponent certificates
1249^4 = 2433603120001 > 2 * 10^12 (gamma > 1/4) and
1249^25 > 2^8 * 1000^25 (gamma > 8/25); u_min/u_max and the constant
c0 = 10^6/2438048; the KL-Count conversion c' = c0 (1000/1249)^4 > 1/6
and the small-x window closure c' < (1000/1249)^4, both as exact
Fractions; the ceiling certificates (1249/1000 feasible, 5/4
infeasible via 15616 < 15625, the rho* brackets at 12497/10^4 and
1249866/10^6, and the full-mode gap certificate
1249866^1000 < 2 * 1249000^1000); and 12 (quick) or 24 (full) rounds
of worst-case adversarial population dynamics from every unit start
class in both gauges, verifying Phi_D S^D >= Phi_0 R^D in integers.
