---
name: g2_divergence/realization/L131_joint_involution_statement/evidence
desc: |
  Evidence for L131: congruence-native derivation of the deviation
  table (prefix recursion on chain data, classes through the mixed
  congruence, never orbit iteration, each sign independent) with
  the chain transport, count identity, boundary and support laws,
  column openings, and the m = 5 first-cell flip all checked; the
  12-cell table on l <= 22, j <= 8 reproduced exactly. Exact
  integer arithmetic; ~0.2 s quick, ~18 s full.
tags: []
sources: []
created: 2026-07-23T21:33:47Z
updated: 2026-07-24T03:39:31Z
---

# g2_divergence/realization/L131_joint_involution_statement/evidence

[[g2_divergence/realization/L131_joint_involution_statement/_index|..]]

[[g2_divergence/realization/L131_joint_involution_statement/evidence/main.py|main.py]]:
Exact integer verifier (~0.2 s quick, ~18 s full): the ord_{2^j}(3) table, the
word <-> class chain-coding bijection per word at both signs (l <= 12), Lemma
1's chain transport including the all-E fixed point, the state sets S_eps(l)
to l = 22 derived congruence-natively with the count identity and set-level
involution, the deviation table reproduced as exactly the 12 pinned +1 cells
with the boundary and support laws at every (l, j), the m = 3 column
openings, and the m = 5 first-cell sign flip with its silent (1, 2) branch.

[[g2_divergence/realization/L131_joint_involution_statement/evidence/verify/_index|verify/]]:
Second-route check for L131 from the fresh-context adversarial round: a
formalism-free fourth route -- direct orbit iteration over all 2^l classes, both
signs -- reproducing the full l <= 22, j <= 8 deviation table by brute force
(the 12 pinned cells all +1), the count identity and prefix, the set-level
involution at every level, and the m = 5 predictions pushed to l = 12 with the
general-m support law. Exit 0 = all legs pass.

***

One script: `main.py` re-derives the 12-cell deviation table
congruence-natively and checks every layer of the involution claim
(transport lemma per word, count identity and set-level involution
per level, boundary and support laws at every (l, j), column
openings, and the m = 5 first-cell flip). Exit 0 = all checks pass.
