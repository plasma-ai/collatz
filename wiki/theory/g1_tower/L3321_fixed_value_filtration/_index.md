---
name: theory/g1_tower/L3321_fixed_value_filtration
desc: |
  A fixed two-primary value lattice eventually filters to a scaled
  single congruence, whose positive-price escape excludes exactly negative rationals.
tags: []
sources: []
id: L3321
statement: |
  Let E be a full-rank odd-saturated sublattice of Z^2, with row HNF
  ((2^a0,r),(0,2^b)). Fix alpha in Z_2 and put
  d=v2(r-2^a0 alpha), a=a0+max(0,b-d), with max(0,b-infinity)=0.
  For every W>=max(b,a),
  E intersect {(u,v):v-alpha u in 2^W Z_2}
  equals 2^a Lambda_(W-a)(alpha), where
  Lambda_T(alpha)={(s,t) in Z^2:t-alpha s in 2^T Z_2}.
  Moreover, if P_T(alpha) is the minimum of s+t over points in
  Lambda_T(alpha) with s>0 and t>=0, then 2^T/P_T(alpha) tends
  to infinity as T tends to infinity if and only if alpha is not
  a negative rational number. In particular, increasing precision
  in a fixed full-rank source image cannot by itself exclude the
  compatible value alpha=-Y of an ordinary positive integer bank.
status: proved
tier: 0
depends_on: [L3320]
created: 2026-10-28T08:00:00Z
updated: 2026-10-28T08:04:35Z
---

# theory/g1_tower/L3321_fixed_value_filtration

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3321_fixed_value_filtration/_proof|_proof]]: Exact HNF filtration and a shortest-vector argument characterize
positive-price escape without confusing a formal series with its value.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
both lattice inclusions and the qualitative price characterization.
No quantitative irrationality estimate is assumed or obtained.

**Dependency role.**
[[theory/g1_tower/L3320_priced_source_images/_index|L3320's positive-box lemma]]
turns a reduced rank-two basis bound into a positive-price bound.

**Scope.** Formal nonrationality of a series does not imply nonrationality
of its dyadic value. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/filtration_tests|literal image counterexamples]]
show why the finite threshold and scaling in this theorem cannot be
omitted. This is neither L527 nor a certified weaker keystone.

## Roadmap

The fixed-image reduction is complete. A literal-source proof excluding
negative rational compatibility, with the actual H1 support and clock
coupling, is still missing. A precision filter alone supplies no such input.
