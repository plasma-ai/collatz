---
name: g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/verify
desc: |
  Second-route check for L326 from the fresh-context adversarial
  round: fresh greedy recomputation of every extremal packing
  minimum (1266/2571, 6247/18775, 6676, the 1687/1000 dividend),
  the global and window ninth-power caps verified against certified
  LOWER e-brackets (closing the upper-bracket slack), and a
  real-orbit hunt -- 14,681 maximal all->=41 windows over odd seeds
  < 60000 all obey the window cap. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:30:00Z
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/verify

[[g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/_index|..]]

[[g2_divergence/div/L326_mod3_sieved_packing_cap/evidence/verify/main.py|main.py]]:
three-leg attack harness: recomputes every extremal packing minimum
(1266/2571, 6247/18775, 6676, the dividend cap) by direct greedy
accumulation written without reading the primary's loops; verifies
the window and global ninth-power caps against certified LOWER
e-brackets (partial factorial sums, one 40th-power integer
comparison), closing the upper-bracket slack the primary leaves; and
hunts real orbits — every maximal all->=41 window over odd seeds
< 60000 must obey the window cap. Exit 0 iff no leg finds a
violation.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the div
rows band during L326's adversarial verification round, delivered
as a complete self-contained script and committed here verbatim
(the verifier-worktree path shim dropped, the only edit; no flags
parsed -- `--quick` is accepted and ignored).

**What it adds.** leg B is the sharper-than-primary form: certified lower
brackets (5389/5000 <= e^{3/40} by one 40th-power integer comparison against
the factorial-sum lower e-bracket), the form the primary evidence
adopted at the campaign fold; leg C exercises the cap in vivo on
real maximal windows (longest 121), where the primary tests only
the extremal packing and one climb prefix.

**Runtime.** ~1-5 s depending on load; no quick/full split.
