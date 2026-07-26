---
name: g2_divergence/gf/L172_rational_genfun_periodicity/evidence
desc: |
  Machine evidence for L172: exact return-map data for the
  expanding-cycle realization table (3x-1 cycles, mirrors, 5x+1
  companions), the C1 identity (1 - z^p) F_n = polynomial on ~200
  eventually periodic orbits across all six covered systems, the
  onset sharpening, parity structure, the 5x+1-of-7 divergent-side
  control, and mutation controls. Exact arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T22:28:19Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/gf/L172_rational_genfun_periodicity/evidence

[[g2_divergence/gf/L172_rational_genfun_periodicity/_index|..]]

[[g2_divergence/gf/L172_rational_genfun_periodicity/evidence/main.py|main.py]]:
Exact-arithmetic checks (exit 0 = green, ~0.1 s): the realization table of
return-map data across all six covered systems (periods, multipliers,
odd-denominator fixed points, the 17-cycle member list), the C1 easy half as
the formal (1 - z^p) F_n truncation identity on every sample orbit, onset
sharpening, structure facts, a divergent-side control on the 5x+1 orbit of 7,
and mutation controls.

[[g2_divergence/gf/L172_rational_genfun_periodicity/evidence/verify/_index|verify/]]:
Second-route check for L172 from the fresh-context adversarial round: an
exotic-system sweep -- the claim is uniform in (a, k, sigma) but the primary
evidence lives on 6 systems; this harness sweeps 100 (a in {3,5,7,9,11}, odd k
in [-9, 9], both norms, seeds |n| <= 200; 14,708 closed orbits), verifying the
Step-5 by-products a false proof would break (onset/period sharpening,
return-map integrality, e >= 1, x* a cycle member, the C1 identity). Exit
0 = all survived.

***

Run `python3 main.py` (full, ~0.1 s) or `python3 main.py --quick`
(~0.05 s); exit 0 = green. The docstring's "What this checks" list
is the check-by-check contract; every cited constant in _proof.md's
realization table is certified here in exact arithmetic.
