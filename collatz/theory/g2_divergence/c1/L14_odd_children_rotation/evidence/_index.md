---
name: theory/g2_divergence/c1/L14_odd_children_rotation/evidence
desc: |
  Machine evidence for L14: child formulas vs brute force both signs,
  single 3^h-cycles (h <= 7), zero-error equidistribution (h <= 4),
  the valuation identity numerically and by orders, depth-D rigidity
  sufficiency (D <= 8 full) with minimality witnesses D = 2..6, the
  u = 1 self-loop, and the cousin conjugation.
tags: []
sources: []
created: 2026-07-23T20:14:23Z
updated: 2026-09-18T22:31:09Z
---

# theory/g2_divergence/c1/L14_odd_children_rotation/evidence

[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|..]]

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/_index|verify/]]: Independent verification records for L14: refutation_review_4b32b39b7/
holds the fresh-context refutation-charge whole-claim review at subject
revision 4b32b39b7 -- the reviewer's report with its runnable
independent leg, a cross-check of the author's shape routine and twelve
planted controls, and the grade (PASS; tier 1 asserted, the acceptance
L14's tier 1 cites; no tier 2, L14 having no Lean declaration) -- the
record the card's tier 1 cites.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.1 s, full ~0.2 s) checks: the closed-form child lists
against brute-force scans of 3v + 1 = 2^k u (and the mirrored
3v - 1 = 2^k u) for odd u through the sweep bound, with 3-multiples
barren; the rotation v_(t+1) = 4 v_t +- 1 along every list; sigma and
sigma_- as single 3^h-cycles mod 3^h for h <= 7 by explicit orbit;
v_3(4^N - 1) = 1 + v_3(N) numerically (N <= 6561 full) and the order
of 4 mod 3^h as 3^(h-1) for h <= 12; zero-error equidistribution of
any 3^h consecutive children for h <= 4 at several u and offsets;
rigidity sufficiency exhaustively over all residues mod 2*3^J(D) with
shift multipliers 1, 2, 7, 61, 199 (D <= 5 quick, D <= 8 full) and
searched minimality witnesses for D = 2..6; the u = 1 self-loop list
1, 5, 21, 85; and the conjugation sigma_-(-z) == -sigma(z) mod 3^h.
