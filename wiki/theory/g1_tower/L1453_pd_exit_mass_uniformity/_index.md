---
name: theory/g1_tower/L1453_pd_exit_mass_uniformity
desc: |
  Present-dominated runs occupy more than two fifths between their exits.
  A restricted linear term-count loss would exclude H1; all-times density fails.
tags: []
sources: []
id: L1453
statement: |
  On an actual positive shortcut-T orbit satisfying H1, let c_i be successive
  present-dominated anchors sufficiently far out, d_i their depths, and
  G_i=c_(i+1)-e(c_i). Then Q_i=3d_(i+1)-2G_i>0 and, for every j>=1,
  sum_(i=1..j)d_i > (2/5)(e(c_j)-e(c_0)). There are positional H1 words
  with multiplier P_t tending to infinity for which the lower density of
  time in runs of total depth at least 3 is zero at anchor starts.
  If the exact stretch-chain inequality (4) of L1452 admits constants
  c(k,epsilon)<=A(epsilon)k+B(epsilon) on all actual positive-integer
  chains, then no positive-integer orbit satisfies H1, hence L527 holds.
  The displayed uniformity hypothesis is not asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: [L577, L1452]
created: 2026-10-24T21:10:00Z
updated: 2026-12-24T10:51:36Z
---

# theory/g1_tower/L1453_pd_exit_mass_uniformity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_proof|_proof]]: Proof of L1453: Present-dominated runs occupy more than two fifths between their exits.
A restricted linear term-count loss would exclude H1; all-times density fails.

***

**Standing.** Proved, tier 0: the exit inequality, word counterexample and
conditional implication are author-recorded. The uniformity hypothesis is
open. No unconditional proof of L527 is claimed.

[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies pd-anchor
recurrence and the exact clearance characterization of H1]].
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies the
fixed-term budget to which the additional linear-loss hypothesis is applied]].
The [proof](_proof.md) keeps the favorable endpoint condition and gives the
counterword explicitly. The [[theory/g1_tower/_index|G1 area]] contains the
whole target; the implication applies to that target with all its quantifiers.
The first exact counterword parameters are checked by
[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/evidence/_index|the
shared smooth-sum and endpoint evidence]]; the infinite density statement
rests on the written proof.

The inequality `Q_i > 0` says that `G_i/d_(i+1) < 3/2`. A large enough
linear rate would push the residence exponent below 1/2:
[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|L15009
(tier 0)]] proves that a divergent H1 orbit with
`liminf Q_i/d_(i+1) > 0.5716162...` has at most `X^(1/2 - delta)`
consecutive values at most X, for some `delta > 0` and all large X. No such
rate is proved here.

## Roadmap

The stated implication and endpoint claims are closed at author standing.
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|growing-cluster
argument]] keeps the actual-chain uniformity estimate open. It has not been
shown equivalent to, or strictly weaker than, L527. It is at least as strong
as a linear floor for the even steps, which is also open:
[[theory/g1_tower/L15003_linear_loss_implies_linear_floor/_index|L15003
(tier 0) derives that floor from the estimate at one epsilon below 1/log2 3]].
Generic positive S-unit uniformity cannot supply the estimate.
