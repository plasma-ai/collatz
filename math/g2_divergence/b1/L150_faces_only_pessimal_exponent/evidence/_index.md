---
name: g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence
desc: |
  Machine evidence for L150: the four mass certificates by exact
  rational brackets (q-th-power verified), the realization and
  sterility-phase censuses to 10^6, the placement structure with
  kill-smallest termwise minimality, supercritical certificates for
  the two alternative placements, and the struck-recipe controls.
tags: []
sources: []
created: 2026-07-23T21:20:18Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence

[[g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|..]]

[[g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/main.py|main.py]]:
Six-leg exact verifier (int/Fraction decides everything, exit 0 =
green, ~1.5 s full / ~0.3 s --quick): the four mass certificates as
exact rational brackets (M(407/1024) > 1, M(51/128) < 1, M(27/64) < 1,
M(21/32) < 0.5003, endpoints proved by q-th powering), the Lemma-1
menu census (start at 1 or 2, never 4) and Lemma-2 sterility phase
over fertile odd w <= 10^6, the placement inventory with kill-smallest
termwise minimal, supercritical floors for the two alternative
placements, and the struck-recipe consequence control (M_fmin < 0.6
at 407/1024).

[[g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/verify/_index|verify/]]:
Second-route check for L150 from the fresh-context adversarial round: all eleven
mass facts re-certified with an independent bracket engine (float-proposed,
exactly-verified dyadic brackets -- no decimal module), theta* independently
tightened to width 2^-13 strictly inside the claimed bracket, a geometric-sum
stress test by exhaustive word enumeration at x = 2^30, and a realization/phase
census deeper than the primary evidence. Exit 0 = all legs pass.

***

`main.py` is the single entry point (`--quick` for the reduced
census range); every decided inequality is exact integer or Fraction
arithmetic, and the docstring lists the six check legs.
