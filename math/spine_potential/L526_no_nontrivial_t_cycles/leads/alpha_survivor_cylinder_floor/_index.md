---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/alpha_survivor_cylinder_floor
desc: |
  An exact survivor floor for the alpha-only crossing filter: the
  cylinder g = 5, all delta_i = 1, all h_i = 2 has
  alpha_n = (64/81)(1 - (8/9)^n) < 1 exactly and Haar probability
  2^(-3n-4), so sigma_n >= (1/16) 8^(-n) for every n -- no alpha-only
  exponential kill with base below 1/8 exists, and in particular no
  crossing-filter mechanism alone meets the corner door's
  theta < 1/46 bar. The general form: any fixed delta = 1 periodic
  run pattern with 2^(n+H) < 3^H survives, and the contraction
  inequality is identically the statement that its band-census
  multiplier outgrows its probability cost; survivor cylinders
  approach the critical slope H/n = log_{3/2} 2, so conditioned run
  statistics differ from the unconditional law. Tier 0.
tags: []
sources: []
status: open
created: 2026-08-01T01:40:00Z
updated: 2026-08-01T01:47:30Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/alpha_survivor_cylinder_floor

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/alpha_survivor_cylinder_floor/evidence/_index|evidence/]]: cylinder_certificate.py: exact verification of the g = 5,
delta = 1, h = 2 survivor floor at depths 1..200, with the g = 4
death mutation control (dies at depth 16). periodic_cylinder.py:
the periodic generalization through period 128, including the
(7,12) witness and the H = 11 noncontractive control.
cylinder_certificate.md: the self-contained derivation. All
arithmetic exact (int/Fraction); both scripts exit 0 from this
location.

***

**Standing: author-recorded, tier 0.** An exact obstruction on the
crossing-survival machinery of L620 (tier 0, read live from
`math/lemmas.md`), carried by a closed-form cylinder and two exact
engines (`evidence/`). It asserts no tier and touches no ledger row.

## The floor

In L620's band coordinates (delay g, jumps delta_i, runs h_i,
independent with P(delta = k) = P(h = k) = 2^(-k) under Haar measure on
the first-order class), fix g = 5, every delta_i = 1, every h_i = 2.
The survival sum telescopes exactly:

    alpha_n = (64/81) (1 - (8/9)^n) < 1   for every n,

while the cylinder's probability is 2^(-3n-4). Hence the survival
probability sigma_n = Pr[alpha_n <= 1] obeys

    sigma_n >= (1/16) 8^(-n)   for every n >= 1.

Consequently no bound of the form sigma_n <= C theta^n with theta < 1/8
holds, and the crossing-filter close criterion theta < 1/46 -- what the
door's fixed-density law leaves as the bar for a deciding per-band decay
-- is unreachable by the alpha statistic alone. Equivalently: this
cylinder advances two band units per crossing, so its census factor
3^2 = 9 beats its probability cost 8, net 9/8 > 1 per crossing after the
constant prefix.

## The periodic family

The mechanism is not one cylinder. With every delta = 1, a period of n
runs totaling H halvings contracts exactly when P = 2^(n+H)/3^H < 1; a
sufficient fixed initial buffer g then makes the infinite carry sum
survive. The pattern's probability cost 2^(-(n+H)) is outgrown by its
band-census factor 3^H exactly when the same inequality holds -- the
contraction condition and the census-beats-probability condition are one
statement. Witness beyond the base cylinder: (n, H) = (7, 12),
h = (2,2,2,2,2,1,1), P = 524288/531441, minimum buffer g = 14,
alpha_infinity = 30767939584/34212577257 < 1. Verified for all periods
through 128. Because contractive patterns exist arbitrarily close to
the critical slope H/n = log_{3/2} 2, run statistics conditioned on
survival drift toward the critical slope: the unconditional mean
E[h] = 2 is not a licensed input after survivor conditioning.

## What this does and does not obstruct

It kills: any census-route close built on the alpha-only survival law
(counting, perpetuity-rate, or kernel-method instruments included) --
their decay is floored at base 1/8 per crossing-depth unit. It does NOT
obstruct instruments that consume the value-side conductor divisibility
(the moving-conductor layer): the floor concerns the crossing filter
alone. The sharpening this buys: the conductor layer is provably the
only lever on that flank, by an exact statement rather than a measured
rate.

Sign-site: the crossing phase is produced by the actual +1
(x + 1 = 2^s u feeds g, delta, h). The floor is sign-blind by design --
a lower-bound obstruction must survive at the 3n-1 twin, and does.

## What would sharpen it

(i) A matching upper bound sigma_n <= C' 8^(-n) (or the true base),
turning the floor into a sandwich and settling the rate question the
crossing machinery's roadmap poses; (ii) the exact characterization of
the contractive periodic family (the delta = 1 case is verified; mixed
delta patterns are unexplored); (iii) a conditioned-law version of the
run statistics near the critical slope. Each is exact-arithmetic work at
any scale; no corner constants are consumed.
