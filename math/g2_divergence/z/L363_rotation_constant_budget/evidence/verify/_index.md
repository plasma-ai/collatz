---
name: g2_divergence/z/L363_rotation_constant_budget/evidence/verify
desc: |
  Second-route check for L363 from the fresh-context adversarial
  round: independent CF-ladder certification on the power oracle,
  disjoint Lemma A/B and margin implementations exhaustive through
  (84,53) and sampled at (1054,665), 60 random coprime pairs with
  h <= 8000 (20x the primary's cap), the sharpness census (max
  deviation h-1 exactly once per pair, at r*), and P1 at every
  rotation. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:20:00Z
updated: 2026-07-24T05:20:00Z
---

# g2_divergence/z/L363_rotation_constant_budget/evidence/verify

[[g2_divergence/z/L363_rotation_constant_budget/evidence/_index|..]]

[[g2_divergence/z/L363_rotation_constant_budget/evidence/verify/main.py|main.py]]:
Six exact-integer legs disjoint from the primary: the CF ladder of
log2 3 re-derived by its own algorithm on the exact power oracle,
Lemma A by the intercept-formula word against direct rotation,
Lemma B's deviation-multiset law with the sharpness census (max
deviation h-1 attained exactly once per pair, at r*), the P1
integer form at every rotation of every supercritical rung through
(1054, 665) with Horner-computed c_w, the Prop P total order, and
the theorem's strict margins in q-th-power integer form.

***

**Provenance.** `main.py` was written by the fresh-context verifier of
the z/c2 stragglers band during L363's adversarial verification round
and committed here verbatim from its staged copy (no edits; no flags
parsed -- `--quick` is accepted and ignored). One known docstring
drift, left as delivered: the header advertises 120 random pairs with
h up to 20000, while the executed leg draws and checks 60 pairs at
h <= 8000 -- the printed check lines and this index describe the
executed behavior.

**What it adds.** The ladder itself is certified from scratch rather
than assumed: the CF recurrence, the determinant +-1 identity, and
alternating sides against the exact power oracle. Lemma A and Lemma B
are re-implemented by routes disjoint from the primary evidence
(intercept-formula word generation vs direct rotation; Horner-composed
word constants vs the closed-form sum), and the random-coprime sweep
runs at h <= 8000 -- 20x the primary's cap. The sharpness census turns
the "attained exactly once per pair" clause into a tested fact, and
the r* = h- identity is verified at all supercritical rungs (the
verifier's own contrary expectation at (84,53) was corrected by the
page: r* = 65, the previous convergent numerator).

**Runtime.** ~0.3 s; no quick/full split.
