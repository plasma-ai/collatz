---
name: g2_divergence/z/L363_rotation_constant_budget/evidence
desc: |
  Machine evidence for L363: from-scratch derivation of the CF
  ladder of log2 3 against the exact power oracle, exhaustive
  Lemma A/B closed-form checks through rung (1054,665), the strict
  A = 3 margins in q-th-power integer form, the profile order, the
  published extremal-ratio ranges reproduced, convergent-free scope
  on deterministic coprime pairs, and negative controls.
tags: []
sources: []
created: 2026-07-24T00:38:53Z
updated: 2026-07-24T05:14:26Z
---

# g2_divergence/z/L363_rotation_constant_budget/evidence

[[g2_divergence/z/L363_rotation_constant_budget/_index|..]]

[[g2_divergence/z/L363_rotation_constant_budget/evidence/main.py|main.py]]:
Exact-integer verifier (no floats, exit 0 = green, ~45 s full /
~0.6 s --quick): the CF ladder of log2 3 derived from scratch against
the integer power oracle, Lemma A's intercept-shift floor form and
Lemma B's deviation-multiset closed form exhaustive in rotations
through rung (1054, 665), the convergent-free scope on 30
deterministic coprime pairs, the theorem and P1 compares plus the
strict A = 3 margins in q-th-power integer form, Prop P's profile
order, Prop L's published extremal-ratio ranges reproduced, and two
negative controls (a flipped letter and a wrong index formula are
both detected).

[[g2_divergence/z/L363_rotation_constant_budget/evidence/verify/_index|verify/]]:
Second-route check for L363 from the fresh-context adversarial round:
independent CF-ladder certification on the power oracle, disjoint Lemma A/B and
margin implementations exhaustive through (84,53) and sampled at (1054,665), 60
random coprime pairs with h <= 8000 (20x the primary's cap), the sharpness
census (max deviation h-1 exactly once per pair, at r*), and P1 at every
rotation. Exit 0 = all attacks survived.

***

One harness, exact integers only: `python3 main.py --quick` (~0.6 s)
verifies every clause with exhaustive rotations through rung
(84, 53); the default full mode (~45 s) extends every exhaustive
scan to rung (1054, 665), including the 706-kilobit upper-margin
powers and three 16.6-megabit lower-margin certificates. Exit 0 =
green. The author-time record through rung (16785921, 10590737) is
quoted in the claim's standing as provenance, not re-run.
