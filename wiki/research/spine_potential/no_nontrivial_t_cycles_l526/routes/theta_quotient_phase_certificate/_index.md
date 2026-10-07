---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate
desc: |
  Dead route: the discrete-Gaussian theta quotient (Banaszczyk /
  Aharonov-Regev) evaluated AT the literal avoiding phase t = 0. A
  toy-scale rational Q < 1 certificate is computed exactly at a
  46-dim (7,5) exemplar with planted-hit and twin controls. Killed by
  the normalization identity: F_s(0) = 1 forces Q(t) >= N(t)
  identically, so a Q < 1 certificate can never beat a direct
  emptiness proof — the mechanism survives only as the census-free
  emptiness proof, never as an independent decider.
tags: []
sources: []
status: dead
created: 2026-07-31T15:05:00Z
updated: 2026-10-07T22:47:23Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/_index|evidence/]]: Theta-quotient probes at the literal phase: the interval probe of the
N = 101, 431, 1967 wall models and the c = -1 twin (probe.py), the
exact 46-dim (7,5) exemplar certificate (certificate_probe.py,
ninety-digit directed rounding), the deepening reduction to the
per-translate overlap lemma (deep_probe.py, scaling_reduction.py),
and the unit-shift profile.
Re-run from this location; exit 0 = green.

***

**Status: dead.** Tier-0 throughout; tiers cited below are read live
from `wiki/lemmas.md`. Independent survey convergence: two survey
angles (inhomogeneous geometry of numbers; sparse membership mod N)
arrived at the same object without sight of each other. The
obstruction and reopen condition are stated in the closure section
below; the probe record and the mechanism prose stand as delivered.
Corrected 2026-10-07: the toy-scale bullets are attributed to the
N = 101, 431, 1967 wall models and the twin rather than to the 46-dim
exemplar, and the mechanism's single quotient is named F_s, which the
certificate aggregate Q sums.

## Closure: why the quotient cannot beat emptiness

Three exact facts close the route as an independent decider; at the
door level this closure is the corner_window door's eighth amendment
(the theta-certificate genre is a re-encoding of the corner cell's
question — carried there by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/theta_phase_certificate/_index|theta_phase_certificate
lead]]):

1. **The normalization identity.** With the Gaussian weight normalized
   so that F_s(0) = 1, every actual source residue sitting in the
   target coset contributes at least its unit central weight to the
   numerator, so Q(t) >= N(t) identically, where N(t) is the number of
   source residues at the phase t. A Q < 1 certificate therefore
   PRESUPPOSES N(t) = 0: proving the quotient small is never easier
   than proving the containment empty directly, and the certificate
   can never beat a direct emptiness proof -- it re-encodes one.
2. **The overlap lemma is census-free at (7,5).** The posed
   per-translate overlap lemma (each of the 92 signed coordinate
   translates contains at most 1,730 source residues) is provable at
   the (7,5) exemplar without importing the exhaustive source-residue
   census: the theta_phase_certificate lead proves N(t) <= 1,653 for
   every t, below the census-free sufficient threshold 1,729 (the
   1,730 figure used the census count |S| <= 32,444; the census-free
   bound |S| <= 32,509 needs 1,729) -- so the lemma the
   non-enumerative form depended on lands, but by (1) what it yields
   is an emptiness proof in theta language, not a decider with
   independent reach.
3. **The dual route dies on the T(k) squeeze.** Expanding the quotient
   on the dual side does not escape (1): the dual expansion's terms
   are squeezed through the same T(k) bounds, and the expansion
   yields no route to Q < 1 that does not already know emptiness.

What survives is exactly the census-free emptiness proof: the theta
aggregate with the proved overlap lemma establishes the known finite
miss without enumeration, a re-derivation with no new reach on the
open shell. **Reopen condition:** a phase-consuming aggregate of this
family whose deciding quantity is NOT identically bounded below by the
hit count N(t) -- i.e., a form that escapes the normalization identity
in (1) while still consuming the literal coset -- demonstrated first
on the same toy battery (planted hits flagged, twin phase HIT, avoiding
phase certified) before any depth is spent.

## Mechanism

For a lattice L in R^n, a target t, and a width s, the discrete-Gaussian
comparison quantity

    F_s(L, t) = rho_s(L - t) / rho_s(L),   rho_s(X) = sum_{x in X} exp(-pi ||x/s||^2)

is translation-SENSITIVE by construction; the certificate aggregate Q
sums F_s over the source/target pairs at the phase
(`evidence/formulation.md`), so each pair that hits contributes
F_s = 1. Banaszczyk-type bounds and the
Aharonov-Regev collision framework make Q a certified decider -- Q < 1 at
the actual phase certifies target-avoidance content that no phase-blind
summary can carry, and Q >= 1 flags a hit. This is the one published
quantitative family the relative_phase_wall
(the corner_window door's sixth amendment) leaves live: the deciding
quantity consumes the coset t itself, never |f(xi)| data. Against the
carry_collapse pre-filter the quotient is not an S-degree-<= 2 carry
form; against the door's cost comparison it currently carries the full
census cost honestly (see the gap below).

## What is probed at toy scale (evidence/, re-run from this location)

Toy wall models with eighty-digit directed-rounding Decimal sums
(`evidence/probe.py`, `evidence/assets/theta_models.json`; formulation in
`evidence/formulation.md`): three corner-format models at N = 101, 431
and 1967 (dimension 1 or 2) and the c = -1 twin at (K, A) = (7, 11),
N = 139:

- at the actual avoiding phase t = 0, all three corner-format aggregates
  certify Q < 1 at every scale tested -- largest certified upper bound
  0.456794... at N = 431, s = 2; Gaussian tail bounded below 7.4e-55;
- every planted hit phase certifies Q >= 1 (lower bound at least 1);
- the twin's actual phase returns the HIT verdict (Q >= 3) -- the twin
  answer is correct and the mechanism measurably consumes phase;
- an avoiding twin phase certifies at s = 1/2 and s = 1 but not s = 2
  (Q ~ 1.456), recording the scale-sensitivity honestly.

At the exact 46-dimensional (K, A) = (7, 5) exemplar
(`evidence/certificate_probe.py`, `evidence/assets/theta_certificate.json`;
formulation in `evidence/certificate_formulation.md`), the aggregate at
s = 1/2 certifies the rational bound Q < 7.503e-5 < 1, using the
31,939-residue source set taken from the exhaustive census.

The deepening pass (`evidence/deep_probe.py`, `evidence/assets/dual_norm_census.json`,
`evidence/scaling_reduction.md`) reduces the non-enumerative form of the
certificate to a single named lemma rather than a heuristic: the current
certificate imports the exhaustive source-residue census, so it certifies
a known finite miss in new language and does not scale by itself.

## The posed overlap lemma and its resolution

The route's named gap was: prove from the admissible-triple carry IFS
that each of the 92 signed coordinate translates contains at most 1,730
source residues, converting the toy certificate into a non-enumerative
one. The lemma is resolved -- proved census-free at the (7,5) exemplar
(closure section, item 2) -- but the normalization identity (closure
section, item 1) shows what it yields: a census-free emptiness proof in
theta language, never a decider whose reach exceeds the emptiness it
presupposes.

## Lens, twin, fences

Sign-site: the +1 enters through the literal coset t = 0 of the closure
form at full modulus -- the deciding quantity is evaluated AT the phase,
per the relative_phase_wall's surviving demand. Twin: answered
positively (the inhabited twin phase returns HIT; recorded above). The
route names no divisor of Delta (fixed-conductor fence respected), uses
no expected count (counting-saturation respected), and makes no real
relaxation or local-profile inference (L5/L118/L167 respected, tier 0
read live). The p-adic depth-fence check once owed at the owning
front's intake (the quotient reads the full modulus at the literal
coset, not a p-adic decode or a small invertible modulus) is mooted by
the closure above: the route dies on the normalization identity
regardless of how that check would have resolved.
