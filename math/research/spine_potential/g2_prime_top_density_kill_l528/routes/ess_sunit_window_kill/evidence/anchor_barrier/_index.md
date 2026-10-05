---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/anchor_barrier
desc: |
  The anchor-barrier probe behind the route's scope bar: exact
  enumeration of <2,3> mod D at every enumerable rung (K<=17) shows
  the unbounded-anchor minimum representative is 1,1,1,1,13 while
  bits(D) grows 3->23; a BSGS discrete log exhibits the hit
  13·D' ≡ 2^1741951129 mod D at K=29 (41-bit conductor); the exact
  index table shows <2> has index at most 112 in (Z/D)* at every
  spine rung with K<=53. Exit 0; ~3 min.
tags: []
sources: []
created: 2026-07-31T05:30:00Z
updated: 2026-09-05T01:00:21Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/anchor_barrier

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/anchor_barrier/main.py|main.py]]: ...

***

Range boundaries, stated: subgroup enumeration is affordable to
D ≤ 6·10^6 (K ≤ 17); BSGS on ⟨2⟩ becomes infeasible at K = 41
(sqrt(D) ≈ 7.6·10^8); the index table needs only factoring and reaches
K = 53 (76-bit conductors). These are resource boundaries, not chosen
targets. The index-to-reachability inference is heuristic and carries
no verdict — the exhibited hits at K = 3, 5, 7, 12, 17, 29 carry it,
each self-verifying by direct exponentiation. Rungs K = 41 and K = 53
are undecided for membership (a Pohlig–Hellman decision with D
factored would decide them; not spent).
