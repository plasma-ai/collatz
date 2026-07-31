---
name: spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/evidence
desc: |
  Four exact-integer drivers, stdlib only, no arguments needed, exit 0
  = green: main.py (52 checks) membership and firing on the sub-half
  rows; family_kill.py (118 checks) THEOREM M+'s position bound and
  firing at K up to 200 on four schedules through theta = 1;
  entropy_wall.py (15 checks) the free-filler wall with K_0 = 65 on
  the sqrt witness; n_tail.py (25 checks) LEMMAS T1/T2 closing the
  K > 90 tail.
tags: []
sources: []
created: 2026-07-30T22:30:52Z
updated: 2026-07-30T22:30:52Z
---

# spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/evidence

[[spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/evidence/entropy_wall.py|entropy_wall.py]]: THEOREM N's wall: the free {100,010}-filler word on the sqrt
schedule keeps membership, clearance and DIV* unchanged while its
complexity doubles per +3 letters; the n*(K)-vs-2^floor((K-2)/3)
blocking table to K = 90 with K_0 = 65 on the witness; the honesty
clause that moderate K still fires — 15 checks, 0 failures.

[[spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/evidence/family_kill.py|family_kill.py]]: THEOREM M+ across the family: membership at theta = 2/3
(SUPERLIN) and theta = 1 (GEO) plus LIN and SQRT; the position bound
p_w(K) <= r_{i_K} + 2K + 3 and the deep-start count <= 2K + 3 at K up
to 200; the D_{i_K} cap; the two-variants-per-depth fact; the
carry-identity self-test; firing by BOTH the peak certificate (all
blocks starting <= p, the containing block included) AND the exact
Theta_w(K); the GEO slope datum — 118 checks, 0 failures.

[[spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/evidence/main.py|main.py]]: THEOREM M on the sub-half rows: membership (DIV*, tending H1, pd
structure, the Q_i identity, the ceil(Q/5) pd-depth floor) for
schedules at theta = 1/3, theta = 2/5 and an irregular member; exact
stabilized subword complexity of the infinite word; the firing
certificate at K = 40, 60, 80, 100 for every seed M <= 2^4, 2^18,
2^32, 2^46, checking the full peak of every block starting at or
before p_w(K) — 52 checks, 0 failures.

[[spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/evidence/n_tail.py|n_tail.py]]: LEMMAS T1/T2 closing THEOREM N's K > 90 tail: n*(K) <= F(K)
empirically at eight K (matching entropy_wall.py's table —
choice-independence) and structurally for K = 40..210; F(K) <
2^floor((K-2)/3) exactly for K = 65..210 with the ratio lemma beyond;
the 1/3 >= 1/8 first-increment constant — 25 checks, 0 failures.

***

All four drivers run from this directory with `python3 <name>.py`, stdlib
only, exact integers and Fractions throughout, and exit 0 exactly when
every check passes (each prints `CHECKS=<n> FAILURES=0`). `family_kill.py`
accepts an optional output path for its results JSON as its first argument
and writes no file without one.
