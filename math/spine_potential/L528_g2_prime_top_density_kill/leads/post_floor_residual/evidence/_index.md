---
name: spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence
desc: |
  Corroborating leg for PF-H2-minus: the clock-identity + ghost-law
  harness. On 15 convergent-fixture cells (five seeds, three tail
  bases, widths 0-6) it checks the door tame clock equals L325(e)'s
  W-tame set elementwise, A = R at odd points with the Syracuse
  cross-representation, and the tame-value bound; on the L34 ghost it
  checks the last-tame-time boundary floor(W/(log2(3)-1)) at widths
  0-8, where the width-0 row is a sentinel 0, not a member (T_0 is
  empty; the law holds for W >= 1 — see the lead's verification
  record); plus the mantissa-clock leg (the two-sided bound
  2^-(V+1) A <= m'/m <= 2^(V+1) P A at bounded-depth pairs on real
  orbits, exact, with a dropped-factor negative control). Alignment
  and separation only; proves nothing about divergent orbits.
tags: []
sources: []
created: 2026-07-30T11:25:00Z
updated: 2026-08-05T00:54:49Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence/main.py|main.py]]: runs the harness with pinned arguments (horizon 600) and requires
both verdict lines; exit 0 = green.

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence/mantissa_clock.py|mantissa_clock.py]]: the datum-collapse leg (run `python3 mantissa_clock.py` from this
folder, exit 0 = green, ~1 min): the two-sided bound
2^-(V+1) A <= m_(k1)/m_(k0) <= 2^(V+1) P A at V = 2 on 72k+
bounded-depth pairs of real orbits (seeds 3..2001, horizon 80),
exact Fractions, with the negative control that the bound WITHOUT
the 2^(V+1) factors must violate (it fires on every pair).

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/evidence/q2_clock_ghost.py|q2_clock_ghost.py]]: the harness: I1 (O(N) two ways), I2 (door tame set = L325(e)
tame set, cleared-integer inequalities), I3 (A = R at odd points;
T-clock positions vs Syracuse e_p sums), I4 (tame-value bound), G
(ghost last-tame-time law, exact boundary comparison).

***
