---
name: g2_divergence/b1/L173_canonical_pessimal_fence/evidence
desc: |
  Thin machine evidence for L173: re-certifies the four legs'
  certified endpoints only -- placement minimality over 3^8
  canonical placements, the floor endpoints at safe margins
  (1.00233473 / 0.99924336) by exact rational brackets, the two
  channel identities, and the sub-inventory crossing endpoints with
  the gap identity. The full refutation-and-survivor estate lives
  with L161's evidence and is not duplicated.
tags: []
sources: []
created: 2026-07-23T21:57:36Z
updated: 2026-07-24T02:44:03Z
---

# g2_divergence/b1/L173_canonical_pessimal_fence/evidence

[[g2_divergence/b1/L173_canonical_pessimal_fence/_index|..]]

[[g2_divergence/b1/L173_canonical_pessimal_fence/evidence/main.py|main.py]]: Exact
rational re-certification of the four legs' endpoints (exit 0 =
green, ~1 s): kill-smallest as termwise minimum over all 3^8
placements with the closed-form floor series, the floor bracket
M(407/1024) > 1.00233473 and M(51/128) < 0.99924336 by exact
power brackets, the two channel identities, and the sub-inventory
crossing endpoints with the positive gap identity.

[[g2_divergence/b1/L173_canonical_pessimal_fence/evidence/verify/_index|verify/]]:
Second-route check for L173, preserved from the fresh-context adversarial
verification round: independent 2^-120 dyadic enclosures of all four mass
endpoints, the declared statement repair certified at its SHARP form (the old
truncated display was genuinely unsafe by +2.35e-9; the repaired bound is safe),
a q = 2048 midpoint probe, and a 500-placement random extension of the termwise
floor domination. Exit 0 = all attacks survived.

***

`main.py` is the single entry point (`--quick` and the default run
are identical -- no census here); every decided inequality is exact
integer or Fraction arithmetic, one check block per leg.
