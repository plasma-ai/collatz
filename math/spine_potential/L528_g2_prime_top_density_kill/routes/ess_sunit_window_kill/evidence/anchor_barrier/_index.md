---
name: spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/anchor_barrier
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
updated: 2026-08-05T02:50:54Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/anchor_barrier

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/anchor_barrier/main.py|main.py]]: Orchestrates the three exit-determining legs in util/ and fails if
any fails. Exits 0.

The three legs under `util/`: `subgroup_enumeration.py` (exact, K<=17),
`bsgs_hit.py` (the K=29 exhibit, self-verified by direct
exponentiation), `index_table.py` (the exact index table to K=53;
deterministic Pollard rho + Miller-Rabin, no discrete log).

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/anchor_barrier/util/_index|util/]]: Utility drivers for the anchor-barrier legs:
subgroup_enumeration.py (exact <2,3> mod D enumeration at every
enumerable rung), bsgs_hit.py (the decisive translated-window hit
at K = 29 by baby-step giant-step discrete log), and
index_table.py (the index of <2> in (Z/D)*, the structural reason
translated windows reach representatives).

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
