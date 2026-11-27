---
name: theory/g1_tower/L10765_elementary_substitution_cofactor
desc: |
  A seed cofactor is conserved under positive elementary two-block substitutions.
tags: []
sources: []
id: L10765
statement: |
  For an odd Q>=3 and nonempty positive-letter words A,B, put C(A,B)=S_A Delta_B-S_B Delta_A. Under (A,B)->(AB,B),(BA,B),(A,AB),(A,BA),(B,A), the value C is respectively multiplied by Q^len(B), 2^sum(B), 2^sum(A), Q^len(A), or -1. If C(A,B) is nonzero, the numerator gcd of either word in any resulting pair divides the largest divisor of |C(A,B)| coprime to 2Q. In particular, for distinct equal-length equal-sum seeds, any resulting word containing at least three seed occurrences has nonintegral periodic point. If C(A,B)=0, every concatenation has the seeds' common rational fixed point.
status: proved
tier: 0
depends_on: [L10762, L10764]
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10765_elementary_substitution_cofactor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10765_elementary_substitution_cofactor/_proof|_proof]]: Author proof of L10765, with integrality and control scope explicit.

***

## Statement

For an odd Q>=3 and nonempty positive-letter words A,B, put C(A,B)=S_A Delta_B-S_B Delta_A. Under (A,B)->(AB,B),(BA,B),(A,AB),(A,BA),(B,A), the value C is respectively multiplied by Q^len(B), 2^sum(B), 2^sum(A), Q^len(A), or -1. If C(A,B) is nonzero, the numerator gcd of either word in any resulting pair divides the largest divisor of |C(A,B)| coprime to 2Q. In particular, for distinct equal-length equal-sum seeds, any resulting word containing at least three seed occurrences has nonintegral periodic point. If C(A,B)=0, every concatenation has the seeds' common rational fixed point.

Changing the block-clock ratio by these elementary operations cannot supply fresh numerator cancellation. A repair must change the seed cofactor or leave this substitution class.

**Dependency roles.** [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762 supplies composition and coprimality with the return denominator]]; [[theory/g1_tower/L10764_paired_doubling_cofactor_obstruction/_index|L10764 supplies numerator injectivity and the equal-clock seed size bound]].

**Standing.** Proved, tier 0: an author-recorded argument, with deterministic exact counterexample checks. No independent whole-statement examination or Lean verification is claimed.

**How to verify.** Read [_proof.md](_proof.md), then run from the repository root `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py`. The shared evidence page states its finite coverage; the computations do not certify the all-parameter theorem.

## Roadmap

The stated proof has no remaining mathematical gap. [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The periodic-construction sketch]] records the broader open supplier and the exact scope of this result.
