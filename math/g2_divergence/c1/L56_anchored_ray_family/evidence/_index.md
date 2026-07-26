---
name: g2_divergence/c1/L56_anchored_ray_family/evidence
desc: |
  Machine evidence for L56: chain and parity-law validation with the
  depth recursion over the full range, exact BFS-vs-forward depth
  agreement at depths 1-4, both depth-1 closed forms, the rotation
  and one-in-three leaf law, the exact leaf-recursion identity for
  F_2 and F_3 at multiple x, the per-depth word bound, and the 3n-1
  mirror legs with the non-transport witness 5. Exact integer
  arithmetic throughout.
tags: []
sources: []
created: 2026-07-23T20:13:00Z
updated: 2026-07-24T01:27:34Z
---

# g2_divergence/c1/L56_anchored_ray_family/evidence

[[g2_divergence/c1/L56_anchored_ray_family/_index|..]]

[[g2_divergence/c1/L56_anchored_ray_family/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~0.2 s --quick, ~2 s full): chain
and parity-law validation with the depth recursion over every odd m in
range, exact BFS-vs-forward set agreement at depths 1-4, both depth-1
closed forms with the congruence u_j == j (mod 3), the rotation law and
one-in-three leaf law on sampled units, the exact leaf-recursion identity
for F_2 and F_3 at five values of x, the per-depth word bound, and the
3n-1 mirror legs (anchors reach 1, flipped parity law and rotation
4x - 1, the non-transport witness 5 on the cousin's 5-cycle).

[[g2_divergence/c1/L56_anchored_ray_family/evidence/verify/_index|verify/]]:
Second-route check for L56, preserved from the fresh-context adversarial
verification round: a raw forward-simulation depth oracle matched set-exactly
against BFS at depths 1..5, closed forms probed at the anchor boundaries u_j -+
1 for j <= 30, leaf recursion pushed to F_4, word bounds with a tightness
control, and a mirror-side BFS soundness check. Exit 0 = all checks green.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.2 s at X = 5001, full ~2 s at X = 100001 with chain range
200001) checks, in order: chain validation over every odd m in range
(trunk exponent even with j >= 2, non-terminal nodes units, the parity
law at every step, the depth recursion against a memoized table);
BFS-vs-forward EXACT set agreement at depths 1-4 with per-level caps
sized so no member is missed; the two depth-1 closed forms at five
values of x plus the congruence u_j == j (mod 3); the rotation law,
depth increment, and one-in-three leaf law on sampled units; the exact
leaf-recursion identity for F_2 and F_3 at five values of x; the
per-depth word bound and the per-node children bound; and the mirror
legs (mirror anchors reach 1 under the cousin, flipped parity law and
rotation 4x - 1, and the non-transport witness: 5 is a depth-1 charter
anchor on the cousin's 5-cycle).
