---
name: theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence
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
updated: 2026-12-09T05:59:14Z
---

# theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|..]]

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/verify/_index|verify/]]: Second-route adversarial check for L172: exotic-system sweep over 100
systems (a in {3,5,7,9,11}, odd k in [-9, 9], both norms, |n| <= 200; 14,708
closed orbits, expanding on the 6 primary systems), verifying Step-5
by-products (onset/period sharpening, return-map integrality, e >= 1, x* on
cycle, C1 identity); exit 0 = all survived. Beside it: focused C3
attribution review (2026-12-05; no tier).

***

From the repository root, run `uv run --no-sync python wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/main.py` (full, ~0.1 s) or
`uv run --no-sync python wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/main.py --quick`
(~0.05 s); exit 0 = green. The docstring's "What this checks" list
is the check-by-check contract; every cited constant in _proof.md's
realization table is certified here in exact arithmetic.
