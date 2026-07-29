---
name: spine_potential/L529_no_divergent_orbit/leads/dissipative_skew_product_frame/evidence
desc: |
  Obstruction-confirming probe for the dead skew-frame lead: exact
  certification of the re-coordinatization identity (the marked
  fiber coordinate is log(n_0 M_p), the T-step/C-cut transport
  dictionary), the L189 corridor replay, the packing cap with its
  injectivity dependence exhibited, the negation conjugacy, the
  dense-return realization, the word-length no-return intervals,
  and the {2,3}/{2,6} basis shear of the record thresholds.
tags: []
sources: []
created: 2026-07-29T13:20:10Z
updated: 2026-07-29T13:20:10Z
---

# spine_potential/L529_no_divergent_orbit/leads/dissipative_skew_product_frame/evidence

[[spine_potential/L529_no_divergent_orbit/leads/dissipative_skew_product_frame/_index|..]]

[[spine_potential/L529_no_divergent_orbit/leads/dissipative_skew_product_frame/evidence/main.py|main.py]]:
Driver for the obstruction probe. Exact-arithmetic legs: the marked-orbit
identities (fiber coordinate = log(n_0 M_p), defect telescoping, share
recursion) on integer orbits; the transport dictionary certificate (m
shortcut steps with r odd = the charter cut k = m + r, a(k) = r, e(k) = m,
certified on 130 (T-step, C-cut) pairs, 95 with the packing cap in force);
the L189(2) corridor replay on four orbits; the packing cap under its own
pairwise-distinct hypothesis for all r <= 200000, with the bound exhibited
BROKEN tenfold on cycle-reaching orbits (injectivity is load-bearing, not
decorative); the negation conjugacy on 32,000 integer orbit steps with the
cylinder bijection at every level k <= 12 and the -5 <-> 5, -17 <-> 17
cycle transports; the dense-return realization of all 81 slopes with
|a|,|b| <= 4 inside a fixed positive-measure set; the wandering intervals
for the word-length balls of radius 2, 3, 4 (16/52/160 non-identity
elements, no image meets the interval); and the basis shear (thresholds
[1,2,3,8,19,65,84] for basis {2,3} vs [1,2,3,5,13,31,106] for {2,6}, same
group, same relation). Deterministic, standard library only, under a
minute; exit 0 = every exact check passes; accepts --output for the JSON
results path.

Sign-site note: the probe confirms an obstruction (redundancy), so its
sign content is the dead card's — the bridge's direction asymmetry is
carried by the sign of the affine constant (L63(v)'s law), and the
conjugacy legs confirm the frame itself is twin-blind. The same script,
byte-identical, serves the
[[wall/foundations/L211_solenoid_grade_blindness/leads/nonsingular_category_twin_blindness/evidence/_index|twin-blindness
lead's evidence]], whose relevant legs are the conjugacy and dichotomy
ones.

***

main.py is self-contained (no util/ tree); one recorded run's printed
output is reproduced by any fresh run — every comparison is exact
rational or integer arithmetic, no floating-point decisions.
