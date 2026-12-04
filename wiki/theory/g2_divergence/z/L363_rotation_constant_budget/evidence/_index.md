---
name: theory/g2_divergence/z/L363_rotation_constant_budget/evidence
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
updated: 2026-12-04T02:12:50Z
---

# theory/g2_divergence/z/L363_rotation_constant_budget/evidence

[[theory/g2_divergence/z/L363_rotation_constant_budget/_index|..]]

[[theory/g2_divergence/z/L363_rotation_constant_budget/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/z/L363_rotation_constant_budget/evidence/verify/_index|verify/]]: Second-route check for L363 from the fresh-context adversarial
round: independent CF-ladder certification on the power oracle,
disjoint Lemma A/B and margin implementations exhaustive through
(84,53) and sampled at (1054,665), 60 random coprime pairs with
h <= 8000 (20x the primary's cap), the sharpness census (max
deviation h-1 exactly once per pair, at r*), and P1 at every
rotation. Exit 0 = all attacks survived.

***

One harness, exact integers only, run from the repository root:
`uv run --no-sync python wiki/theory/g2_divergence/z/L363_rotation_constant_budget/evidence/main.py --quick` (~0.6 s)
verifies every clause with exhaustive rotations through rung
(84, 53); the default full mode (~45 s) extends every exhaustive
scan to rung (1054, 665), including the 706-kilobit upper-margin
powers and three 16.6-megabit lower-margin certificates. Exit 0 =
green. The author-time record through rung (16785921, 10590737) is
quoted in the claim's standing as provenance, not re-run.
