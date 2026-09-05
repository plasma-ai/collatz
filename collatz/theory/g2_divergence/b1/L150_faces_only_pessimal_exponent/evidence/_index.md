---
name: theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence
desc: |
  Machine evidence for L150: the four mass certificates by exact
  rational brackets (q-th-power verified), the realization and
  sterility-phase censuses to 10^6, the placement structure with
  kill-smallest termwise minimality, supercritical certificates for
  the two alternative placements, and the struck-recipe controls.
tags: []
sources: []
created: 2026-07-23T21:20:18Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence

[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|..]]

[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/verify/_index|verify/]]: Second-route check for L150 from the fresh-context adversarial
round: all eleven mass facts re-certified with an independent
bracket engine (float-proposed, exactly-verified dyadic brackets
-- no decimal module), theta* independently tightened to width
2^-13 strictly inside the claimed bracket, a geometric-sum stress
test by exhaustive word enumeration at x = 2^30, and a
realization/phase census deeper than the primary evidence. Exit 0
= all legs pass.

***

`main.py` is the single entry point (`--quick` for the reduced
census range); every decided inequality is exact integer or Fraction
arithmetic, and the docstring lists the six check legs.
