---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/theta_quotient_phase_certificate
desc: |
  Open route: the discrete-Gaussian theta quotient (Banaszczyk /
  Aharonov-Regev) evaluated AT the literal avoiding phase t = 0 -- the
  one published quantitative technology whose deciding quantity
  consumes the target coset. Toy-scale rational Q < 1 certificate
  computed exactly at a 46-dim (7,5) exemplar with planted-hit and
  twin controls. Posed: the per-translate overlap lemma (<= 1,730 source
  residues per signed coordinate translate) that would make the
  certificate non-enumerative.
tags: []
sources: []
status: open
created: 2026-07-31T15:05:00Z
updated: 2026-07-31T15:12:48Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/theta_quotient_phase_certificate

[[spine_potential/L526_no_nontrivial_t_cycles/routes/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/theta_quotient_phase_certificate/evidence/_index|evidence/]]: Theta-quotient probes at the literal phase: the exact 46-dim (7,5)
exemplar certificate (probe.py, eighty-digit directed rounding),
the deepening reduction to the per-translate overlap lemma
(deep_probe.py, scaling_reduction.py), and the unit-shift profile.
Re-run from this location; exit 0 = green.

***

**Status: open.** Tier-0 throughout; tiers cited below are read live
from `math/lemmas.md`. Independent survey convergence: two survey
angles (inhomogeneous geometry of numbers; sparse membership mod N)
arrived at the same object without sight of each other.

## Mechanism

For a lattice L in R^n, a target t, and a width s, the discrete-Gaussian
comparison quantity

    Q(L, t, s) = rho_s(L - t) / rho_s(L),   rho_s(X) = sum_{x in X} exp(-pi ||x/s||^2)

is translation-SENSITIVE by construction: Banaszczyk-type bounds and the
Aharonov-Regev collision framework make Q a certified decider -- Q < 1 at
the actual phase certifies target-avoidance content that no phase-blind
summary can carry, and Q >= 1 flags a hit. This is the one published
quantitative family the relative_phase_wall
(the corner_window door's sixth amendment) leaves live: the deciding
quantity consumes the coset t itself, never |f(xi)| data. Against the
carry_collapse pre-filter the quotient is not an S-degree-<= 2 carry
form; against cover-pricing it currently pays the census price honestly
(see the gap below).

## What is probed at toy scale (evidence/, re-run from this location)

An exact 46-dimensional (K, A) = (7, 5)-format exemplar with eighty-digit
directed-rounding Decimal sums (`evidence/probe.py`, `evidence/run.log`;
formulations in `evidence/formulation.md` and
`evidence/certificate_formulation.md`):

- at the actual avoiding phase t = 0, all three corner-format aggregates
  certify Q < 1 at every scale tested -- largest certified upper bound
  0.456794... at N = 431, s = 2; Gaussian tail bounded below 7.4e-55;
- every planted hit phase certifies Q >= 1 (lower bound at least 1);
- the twin's actual phase returns the HIT verdict (Q >= 3) -- the twin
  answer is correct and the mechanism measurably consumes phase;
- an avoiding twin phase certifies at s = 1/2 and s = 1 but not s = 2
  (Q ~ 1.456), recording the scale-sensitivity honestly.

The deepening pass (`evidence/deep_probe.py`, `evidence/deep_run.log`,
`evidence/scaling_reduction.md`) reduces the non-enumerative form of the
certificate to a single named lemma rather than a heuristic: the current
certificate imports the exhaustive source-residue census, so it certifies
a known finite miss in new language and does not scale by itself.

## Posed sub-problem (the named gap)

Prove from the admissible-triple carry IFS that each of the 92 signed
coordinate translates contains at most 1,730 source residues. That
per-translate overlap lemma alone converts the toy certificate into a
non-enumerative one: the theta aggregate then bounds the census without
enumerating it. Until the lemma lands, the route's honest reach is
exactly the toy scale, and any grade prices the lemma, not just the
quotient.

## Lens, twin, fences

Sign-site: the +1 enters through the literal coset t = 0 of the closure
form at full modulus -- the deciding quantity is evaluated AT the phase,
per the relative_phase_wall's surviving demand. Twin: answered
positively (the inhabited twin phase returns HIT; recorded above). The
route names no divisor of Delta (fixed-conductor fence respected), uses
no expected count (counting-saturation respected), and makes no real
relaxation or local-profile inference (L5/L118/L167 respected, tier 1
read live). One standing check is owed at the owning front's intake: the
door's p-adic depth fences (the padic_depth_wall page) -- the quotient
reads the full modulus at the literal coset, not a p-adic decode or a
small invertible modulus, but the content-blindness check against that
page's exact fence text is the front's call, not this entry's.
