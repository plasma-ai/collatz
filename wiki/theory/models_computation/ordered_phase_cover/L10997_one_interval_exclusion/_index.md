---
name: theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion
desc: Every nonempty single-interval binary lift has a proper original-unit denominator; the infinite tail uses the qualified Rhin bound.
tags: []
sources: []
id: L10997
statement: |
  Let r>=2, r<A<2r, gcd(r,A)=1, D=2^A-3^r>0, and
  1<=l<d<=A-r. Put b_j=floor((j+1)A/r)-floor(jA/r),
  k_j=1_[l,d)(Aj mod r), and a_j=b_j+k_j-k_{j+1} cyclically.
  Then a_j is in {1,2,3} and D does not divide its original-unit cyclic
  numerator C_0. Thus an ordinary nonterminal source with M<=3h+1 cannot
  have a single lift interval. The infinite-period bound consumes L328's
  published-source-qualified effective irrationality measure.
status: proved
tier: 0
depends_on: ["L10996", "L328"]
created: 2026-10-28T23:00:00Z
updated: 2026-12-24T10:51:36Z
---

# theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_proof|_proof]]: Proof with exact scope, original-unit arithmetic, and control checks.

***

Let r>=2, r<A<2r, gcd(r,A)=1, D=2^A-3^r>0, and
1<=l<d<=A-r. Put b_j=floor((j+1)A/r)-floor(jA/r),
k_j=1_[l,d)(Aj mod r), and a_j=b_j+k_j-k_{j+1} cyclically.
Then a_j is in {1,2,3} and D does not divide its original-unit cyclic
numerator C_0. Thus an ordinary nonterminal source with M<=3h+1 cannot
have a single lift interval. The infinite-period bound consumes L328's
published-source-qualified effective irrationality measure.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Any published-source qualification in the
proof remains part of this warrant.

**Significance:** Every nonempty single-interval binary lift has a proper original-unit denominator; the infinite tail uses the qualified Rhin bound.

The [proof](_proof.md) states the hypotheses and limitations. Reproduce the
finite checks from the repository root with
`uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py`.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] specifies its full and quick scopes.

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] distinguishes this result from
its missing all-source arithmetic consumer.

[[theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/_index|L15012 (tier 0, author-recorded) identifies the single-lift words]]:
up to rotation they are exactly the three-jump words of
[[theory/models_computation/L9723_three_jump_exclusion/_index|L9723]],
whose interval form is then f=1 on [r-d,r-d+l) and 0 elsewhere on
[0,r), and the positive raised-intercept words of
[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_index|L1065]],
with (p,q)=(d-l,d). So in each cell each of the three exclusions implies
the other two.
