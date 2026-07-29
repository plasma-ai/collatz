---
name: g2_divergence/b1/L9_bad_set_structure/leads/furstenberg_slicing_import/evidence
desc: |
  Machine support for the lead's priced bridge: the L47 survivor
  recursion cross-checked against literal word enumeration and
  L498's integer anchor hinges, the L497 and L498 bounds on the
  rebuilt counts at every level, exhaustive both-sign fidelity of
  the threshold-window chain at low starts and just above the
  floor, the exact rational reciprocal bound as a function of the
  floor with its toll floors, and the T_{3,-1} basin census
  pricing the twin.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-07-28T10:09:56Z
---

# g2_divergence/b1/L9_bad_set_structure/leads/furstenberg_slicing_import/evidence

[[g2_divergence/b1/L9_bad_set_structure/leads/furstenberg_slicing_import/_index|..]]

[[g2_divergence/b1/L9_bad_set_structure/leads/furstenberg_slicing_import/evidence/main.py|main.py]]:
Pricing probe for the lead's threshold-window bridge. Rebuilds N3 by
the L47(ii) recursion and cross-checks it against literal enumeration
of every word through length 20, against L498's integer anchor hinges
for the tail ratio, and against L497's floor and L498's ceiling at
every level to 1024; walks every start below 60000 and every start in
a window just above 2^68 on both signs, checking the prefix affine
identity at each step and the threshold chain at each first
coefficient deficit; assembles the exact rational reciprocal bound
over never-dipping roots above a general dyadic floor, its
admissible-constant threshold, and the toll floor for each recorded
annealed constant; and censuses the three T_{3,-1} basins.
Deterministic, standard library, seconds; writes output/results.json.

***

main.py is deterministic, standard library only, and runs in
seconds; exit 0 = every exact assertion holds. Scope, stated in the
file header and repeated here: the counting and the reciprocal
bounds are exact integer and rational arithmetic over their stated
ranges, b-blind by construction, so the reciprocal bound states one
and the same number for both signs' never-dip root sets; the
both-sign threshold-chain checks are finite fidelity over stated
start windows and corroborate the symbolic chain rather than
establishing it; the twin figures are proportions measured over a
finite census, exact as a partition of that segment only, and
assert nothing about minus starts above it. Ladder-grade support for
an open lead, not a claim of record. Nothing here bears on the
quenched per-root estimate or the +1-specific excursion bound that
the dead annealed route's reopening condition names.
