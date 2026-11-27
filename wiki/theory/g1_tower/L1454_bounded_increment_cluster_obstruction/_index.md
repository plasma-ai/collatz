---
name: theory/g1_tower/L1454_bounded_increment_cluster_obstruction
desc: |
  Every fixed-size skipped-anchor score stays bounded on H1 words with
  unbounded nondecreasing depths and bounded increments on the g=1 face.
tags: []
sources: []
id: L1454
statement: |
  Let d_i be positive nondecreasing integers tending to infinity with
  0<=d_(i+1)-d_i<=h for one fixed h>=1. The infinite word
  1^d_0 0 1^d_1 0 ... is positional H1 and its multiplier P_t tends to
  infinity. For every fixed k>=1 and eta>0, the score Phi_eta defined
  in the proof has finite supremum over all k-stretch chains of anchors,
  including arbitrary skips and arbitrary starting anchors. Thus H1 plus
  qualitative boundedness of every fixed-term necessary score does not
  alone supply fixed-term separation. No positive-integer realization of
  any infinite word in this class is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: [L1452]
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:13:46Z
---

# theory/g1_tower/L1454_bounded_increment_cluster_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1454_bounded_increment_cluster_obstruction/_proof|_proof]]: Proof of L1454: Every fixed-size skipped-anchor score stays bounded on H1 words with
unbounded nondecreasing depths and bounded increments on the g=1 face.

***

**Standing.** Proved, tier 0: author-recorded. The [proof](_proof.md) is an
infinite all-skips argument, not an extrapolation from a finite scan.

[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies the
necessary fixed-term budget used to interpret the score]]. The word
construction and the upper bounds themselves are elementary. The
[[theory/g1_tower/_index|G1 area]] supplies the target context; these words
are not counterexamples to the integer conjecture.

## Roadmap

The stated obstruction is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|growing-cluster
argument]] explains why an additional arithmetic input about one fixed
integer, or an estimate for a growing number of terms, is still needed.
Finiteness with unspecified constants is weaker than satisfying the
particular constants of the actual-orbit theorem.
