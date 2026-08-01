---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/mcld_start_moment_stratification
desc: |
  The moving-conductor start-side moment survives only in quenched or
  stratified form: on exhaustive finite populations (odd starts to
  2^22, 14 crossings, certified dyadic brackets) the annealed and
  quenched per-crossing exponents separate exactly (~2.69 vs ~12.5
  bits in the upper-half cohort), the certified annealed mean
  E[1/L_r] exceeds 46^(-r) from r = 7 on, and survivor-conditioned
  lag-1 prime recycling is ZERO at 9 of 12 tested primes (strong
  suppression, not independence; unconditional one-point frequencies
  sit at 1/p, not 1/(p-1)). A plain-moment decay target of > 5.52
  bits per crossing therefore fails at toys as posed, while a
  smooth-stratum refutation of the decay lemma also does not follow:
  it would need a hard conductor cap (5^100 is 5-smooth and exceeds
  (2^71)^3), the survivor-conditioned smoothness probability, and a
  two-sided fiber bound at the actual signed target. The honest pose
  is stratified: P_x(log2 L_r <= y r) <= 2^(-g(y) r) plus a
  smooth-moduli multiplicity input. Tier 0.
tags: []
sources: []
status: open
created: 2026-08-01T01:40:00Z
updated: 2026-08-01T01:47:30Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/mcld_start_moment_stratification

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/mcld_start_moment_stratification/evidence/_index|evidence/]]: moment_probe.py: certified dyadic brackets for annealed vs quenched
conductor-lcm exponents over exhaustive odd-start populations
(--max-x 4194304 --max-r 14 reproduces the recorded rows).
mixing_probe.py: exact one-point and lagged two-point conductor-hit
counts at twelve primes, with and without crossing-survival
conditioning ([2^19, 2^20) exhaustive). dickman_audit.py: exact
controls for the two gaps between a principal-moment floor and a
refutation (--smooth-exponent 100). dickman_audit.md: the audit
prose. Integer-only decisions; all scripts exit 0 from this
location.

***

**Standing: author-recorded, tier 0.** A measured re-posing of the
start-side half of the moving-conductor decay obligation (the corner
door's named open lemma), with its decisive finite computations inlined
and carried in `evidence/`. It asserts no tier, touches no door page,
and states no conclusion about the corner-scale asymptotics.

## The separation, exactly

Over all odd starts in [2^21, 2^22) (N = 1,048,576), at crossing depth
r = 14, with L_r the lcm of the first r conductors
c_nu = u_nu / 3^min(v_3(u_nu), f_nu), u_nu the odd part of x_nu + 1:

- the annealed per-crossing exponent (from a certified dyadic bracket of
  E[1/L_r]) lies in [4813/1792, 9627/3584] bits -- about 2.69;
- the quenched per-crossing exponent (bit-length bracket of the typical
  L_r) lies in [11474541/917504, 11540077/917504] bits -- about 12.5;
- the intervals are disjoint by exact cross-multiplication, and the
  certified lower bound on E[1/L_r] exceeds 46^(-r) from r = 7 through
  r = 14 (11,347 of the cohort's starts still have L_r <= 46^r at
  r = 14).

The annealed mean is floor-dominated: a small population of
small-conductor paths carries it. Any decay demand stated against the
plain moment inherits that floor at these scales; population
contamination by orbits reaching 1 (67,410 in the cohort) blocks any
corner-scale asymptotic inference in either direction.

## The conditioning, exactly

Over all 262,144 odd starts in [2^19, 2^20), 14 crossings, primes
5..199 (twelve values), lags 1..4: eleven of twelve unconditional
one-point hit frequencies sit closer to 1/p than to 1/(p-1); and
conditioned on the crossing-survival event at the later endpoint, the
lag-1 joint hit count is ZERO at nine of twelve primes (at p = 5 the
independence ratio is 3033593/89959725). Unconditioned ratios return
near one by lags 2-4. Consequences for any proof: the short-range
regime is deterministic (the collision law and its size bound), the
long-range regime is mixing-shaped, the null law is 1/p, and survivor
conditioning is mandatory -- an unconditioned product model is wrong at
lag 1 in the exact data.

## The two gaps that block a refutation

A smooth-stratum lower bound on the annealed moment does not refute the
decay lemma: (i) bounding L on an all-smooth event by cbar^pi(y) needs a
hard per-conductor cap, and no such cap holds (5^100 is 5-smooth and
exceeds (2^71)^3); (ii) an upper multiplicity constant on completion
fibers cannot convert a principal-moment floor into actual survivors --
the exact fiber vector (0, 11, ..., 11) modulo 11 has max/mean = 11/10
while its specified target is empty. A refutation would need the hard
cap, the survivor-conditioned smoothness probability, and a lower or
two-sided bound at the actual signed completion target
(`evidence/dickman_audit.md`).

## What would sharpen it

(i) The stratified law P_x(log2 L_r <= y r) <= 2^(-g(y) r) with an
explicit rate function, proved against the conditioned band law; (ii)
the smooth-moduli fiber-multiplicity input (the named hole -- the one
conductor-side direction the saturation wall's own scope clause leaves
open); (iii) mixing constants for the affine 2-3 walk mod p uniform in
p outside a thin set, with the survivor-cone conditioning retained.
Sign-site: the conductors are produced by the actual +1
(x + 1 = 2^s u); every computation here is a density statement with no
exclusion content, so the inhabited twin is untouched by construction.
