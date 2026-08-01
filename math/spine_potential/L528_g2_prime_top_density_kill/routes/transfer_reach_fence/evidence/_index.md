---
name: spine_potential/L528_g2_prime_top_density_kill/routes/transfer_reach_fence/evidence
desc: |
  The reach-profile computation (exact integers: collision index,
  3-exponent, and reach(K) per prefix length K up to 500 — the
  291-bit ceiling near K = 320 and the collapse to negative by
  K = 500) and the prefix-exclusion table with the L567
  depth-equality refinement check (408 collision pairs, 0
  violations). main.py re-runs both probes and asserts the decisive
  markers; exit 0 is the pass.
tags: []
sources: []
created: 2026-07-31T23:50:00Z
updated: 2026-07-31T23:46:17Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/transfer_reach_fence/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/transfer_reach_fence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/transfer_reach_fence/evidence/main.py|main.py]]: The driver: runs both util probes and asserts the reach ceiling
(291 bits), the collapse (negative reach at K = 500), and the
zero-violation L567 refinement table; exit 0 is the pass.

***

- `main.py` — the driver: runs both util probes, asserts the reach
  ceiling (291 bits), the collapse (negative reach at K = 500), and
  the zero-violation L567 refinement table, exit 0.
- `util/reach_profile.py` — exact-integer reach profile on the {P,Q}
  word family: per K, the first collision index, the 3-exponent at
  the collision, and reach(K).
- `util/prefix_exclusion.py` — the prefix-exclusion table and the
  L567 depth-equality collision refinement check over all equal
  length-K factor pairs beyond the max depth.
