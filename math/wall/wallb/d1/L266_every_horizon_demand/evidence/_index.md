---
name: wall/wallb/d1/L266_every_horizon_demand/evidence
desc: |
  Machine evidence for L266: certificate and rate-constant replays,
  MF1's exact fd-ledger equality, the MF2 demand at every settled
  battery horizon, the G4 shape control, the self-pricing bound with
  its -1-stress failure witness, the crossing exhibit's exact
  bracket, the cascade replay by own CRT lift with the 115/0
  pd-shadow, and the OL1/OL7 instrument legs. Exact arithmetic;
  quick ~0.6 s, full ~0.7 s; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:21:12Z
updated: 2026-07-24T01:21:12Z
---

# wall/wallb/d1/L266_every_horizon_demand/evidence

[[wall/wallb/d1/L266_every_horizon_demand/_index|..]]

[[wall/wallb/d1/L266_every_horizon_demand/evidence/main.py|main.py]]: Exact
integer/Fraction verifier: the N1/N2/N3 certificate replays with K_up =
62539/39168 and the corollary rate identities, the MF1 pd-advance ledger
equality and advance bound, MF2 at every settled horizon of every battery
window (alphas 53/100 and 62/100), the G4 shape control, settlement
self-pricing with the load-bearing +1, the N*(5/8, 1) crossing exhibit, the
283-letter cascade replay by bit-by-bit CRT lift (zero funded pd hops), and
the MF3 alternation instrument. ~0.6 s quick, ~0.7 s full.

***

Every verdict path is an exact integer or Fraction comparison; the
primitives (T, v, D3 with certified stopping, pd, Phi, words, the
CRT lift) are re-derived in this folder per the area's evidence
self-containment law. The battery deliberately reproduces the
frozen record's calibration data: 60 settled horizons in full mode
with minimum demand margin ~40.63 (exact Fraction), the 115/0
pd-shadow count, and the funded fraction 49/454 on the full hop
battery. --quick trims the battery (thresholds scale with it);
full mode is the documented reference run.
