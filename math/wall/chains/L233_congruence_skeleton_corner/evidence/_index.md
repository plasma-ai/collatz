---
name: wall/chains/L233_congruence_skeleton_corner/evidence
desc: |
  Machine evidence for L233: the corner family reproduced at
  t = 1..10, the backward parity law, the t-free class closure
  (zero survivors below R*), the cost-ordered frontier derivation
  of (1, 8, 26), the pairing law to t = 12, the t <= 3 enumeration
  cross-check, the margin-Collatz iff census, the walked append
  law with the general-q witness, and the ladder census
  reproducing the 41/21 and 34/9 counts.
tags: []
sources: []
created: 2026-07-23T21:31:12Z
updated: 2026-07-23T21:31:12Z
---

# wall/chains/L233_congruence_skeleton_corner/evidence

[[wall/chains/L233_congruence_skeleton_corner/_index|..]]

[[wall/chains/L233_congruence_skeleton_corner/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green): the corner family reproduced
from scratch at t = 1..10 with both chains replayed forward to 1, the
backward parity law on a grid both signs, the t-free class closure (zero
survivors below R*), the cost-ordered frontier deriving (1, 8, 26) at
cost 527 from all 561 tails, the pairing law to t = 12, the independent
t <= 3 enumeration cross-check, the margin-Collatz iff census to q = 31,
the append law on walked chains with the general-q witness rho' = 69,
and the ladder census reproducing the 41/21 and 34/9 counts. Fences are
stated loud on the page; deterministic, no floats.

***

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
~0.1 s in `--quick` mode, ~0.1 s full) checks, in order: the corner
family from scratch at t = 1..10 (rho = 608/527 2^(2t) + 27, the
3^4 2^(2t) gap, 81v/81v_0 integral and odd, both chains replayed
forward to 1); the backward parity law against brute-force
integrality on a grid, both signs; the t-free class closure (the
undercut region d <= 4 with minimum tail cost 19, every in-region
word killed by the cascade plus the terminal parity demand); the
frontier derivation (all 561 tails of sum 35, minimum-cost survivor
exactly (1, 8, 26) at cost 527, every cheaper tail dead); the
pairing law at t = 1..12 (v_2(v + v_0) = 2t, v_2(v_0 - v) = 1, the
+-3^{-1} congruences, the symbolic forms); the independent
enumeration at t <= 3 (no realized word undercuts R* inside the
partner residue class; the partner attains it); the margin-Collatz
iff census to q = 31 with the pole-distance identity at precision
2^64; the append law on walked chains at every loop-admitting
(q, c) with the general-q witness rho' = 69 at (5, -1); and the
ladder census at the fence reproducing c = -1: 41 pairs / 21 exact
and c = +1: 34 / 9 with the <= direction asserted on every pair.
FENCES: source minimality checked only at t <= 3; the ladder counts
are fence-bounded data; the census fence is q <= 31 (the iff law is
proved at every odd q). `--quick` trims the family range, the
enumeration to t <= 2, and the census to q <= 19; the closure,
frontier, pairing, and ladder checks run identically in both modes.
