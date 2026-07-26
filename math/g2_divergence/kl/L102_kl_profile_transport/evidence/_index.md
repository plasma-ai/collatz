---
name: g2_divergence/kl/L102_kl_profile_transport/evidence
desc: |
  Machine evidence for L102: exact-integer verification of both
  order isomorphisms' affine forms and two-sided bounds (five m
  values, negative controls), the track partition and monotonicity,
  both theorem ratio floors including small-q cases, a depth-capped
  transport instance of the counting lemma through phi_G at m = 3,
  and the exact-rational Corollary 3 constant brackets.
tags: []
sources: []
created: 2026-07-23T21:22:40Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/kl/L102_kl_profile_transport/evidence

[[g2_divergence/kl/L102_kl_profile_transport/_index|..]]

[[g2_divergence/kl/L102_kl_profile_transport/evidence/main.py|main.py]]: All
finite legs of L102 in exact integers: affine forms and bounds, track partition,
ratio floors, the pushforward counting instance, and the 64th-power constant
brackets. 18 checks; quick under a second, full about ten seconds; exit
0 = green.

[[g2_divergence/kl/L102_kl_profile_transport/evidence/verify/_index|verify/]]:
Second-route check for L102 from the fresh-context adversarial round: end-to-end
transported floors on both tracks at m in {3, 5, 8} with empirical per-root
(theta, c) from genuine predecessor trees, checked at ~4000 x-points per
combination in exact rational arithmetic (closing the primary's
near-tautological transport check), the c <= 1 gap-range necessity by
counterexample, Corollary-3 brackets recomputed, and Part 1 verified by
forward-scan BFS. Exit 0 = all attacks survived.

***

One script carries every finite leg of the claim in exact integers —
both order isomorphisms with negative controls, the track partition,
both theorem ratio floors, the pushforward counting instance, and the
Corollary 3 constant brackets. Exit 0 is green.
