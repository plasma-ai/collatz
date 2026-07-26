---
name: g2_divergence/bx/L103_level3_phase_engine/evidence/verify
desc: |
  Second-route check for L103, preserved from the fresh-context
  adversarial verification round: rho*_3 re-bracketed by power
  iteration from u = 1 (no pinned vector), the adaptive-adversary
  count floor mod 27 to depth 48 in both gauges, a genuine-T
  level-3 backward tree to depth 34 with the gamma_3 floor at
  every dyadic boundary, and exact-integer placement of 2^(27/64).
  Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/bx/L103_level3_phase_engine/evidence/verify

[[g2_divergence/bx/L103_level3_phase_engine/evidence/_index|..]]

[[g2_divergence/bx/L103_level3_phase_engine/evidence/verify/main.py|main.py]]:
four-leg attack: re-brackets rho*_3 by power iteration on the
adversarial min-system (Collatz-Wielandt bounds started from u = 1,
no pinned vector) and requires the pinned bracket to lie inside;
runs the adaptive-adversary MDP count recursion mod 27 checking
N_D >= c0_3 (R/S)^D exactly for all D <= 48 in both gauges; builds
the genuine-T backward tree of u0 = 8 to depth 34 verifying Lemma A's
level-3 drop, live-set membership, and the gamma_3 floor at every
dyadic boundary in exact Fractions; and re-places 2^(27/64) against
both bracket ends by exact integer comparison.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the BX band during L103's adversarial verification round and is
committed verbatim (the script accepts and ignores `--quick`; the
run is identical). It is fully independent of the primary
[[g2_divergence/bx/L103_level3_phase_engine/evidence/_index|evidence]]
harness.

**What it closes.** A recomputes rho*_3 by power iteration on the
adversarial min-system -- Collatz-Wielandt bounds for the monotone
homogeneous map (Fu)(a) = u(2a) + [live] min_lift u(b), started
from u = 1 with no pinned data -- and confirms the pinned bracket
[1307498, 1307500]/10^6 lies inside the iteration's bounds. B runs
the adaptive-adversary MDP count recursion mod 27 (the adversary
re-optimizes each lift per vertex per depth) and checks
N_D >= c0_3 (R/S)^D exactly for all D <= 48 in both gauges. C
builds the real backward tree of u0 = 8 under shortcut T to depth
34, verifying Lemma A's level-3 drop (the mod-27 parent class
determines the O-child mod 9) and live-set membership against
actual arithmetic, then checks the gamma_3 floor at every dyadic
boundary as exact Fractions. D re-places 2^(27/64) against both
bracket ends by exact integer comparison.

**Running it.** `python3 main.py` (~0.1 s; `--quick` is identical;
exit 0 = green).
