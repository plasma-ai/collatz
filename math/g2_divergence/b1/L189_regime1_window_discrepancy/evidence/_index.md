---
name: g2_divergence/b1/L189_regime1_window_discrepancy/evidence
desc: |
  Machine evidence for L189: L92-identity replays and corridor
  integer certificates at every prefix of the 27 and 703 orbits
  (the (2b) form), the exact e^(1/2) < 1649/1000 chain, p*
  minimality and assembled contradictions at four (x_0, W) samples,
  the level-1 marginal-band control (p_cross = 22 <= p* = 59), the
  3x-1 and 5x+1 sign controls, and the packing-cap transcription
  range. 38 checks, exact arithmetic, no floats.
tags: []
sources: []
created: 2026-07-23T21:53:32Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/b1/L189_regime1_window_discrepancy/evidence

[[g2_divergence/b1/L189_regime1_window_discrepancy/_index|..]]

[[g2_divergence/b1/L189_regime1_window_discrepancy/evidence/main.py|main.py]]:
Exact prefix-level verification of the L92 identities and the (2b) corridor
certificate on the rides of 27 and 703, the e^(1/2) and p* certificate chains,
the marginal-band packing control, the sign controls, and the packing-cap
transcription.

[[g2_divergence/b1/L189_regime1_window_discrepancy/evidence/verify/_index|verify/]]:
Second-route check for L189 from the fresh-context adversarial round: a
fresh-region corridor sweep (an integer certificate at every prefix of every odd
x0 in (99999, 200000) plus all odd x0 <= 60000 -- 3,225,557 certificates, a
region no prior campaign touched), a band-persistence attack over 30k seeds
(worst run/p* = 0.0385), eight record climbers corridor-clean, and the p*
thresholds re-derived by pure bisection. Exit 0 = all attacks survived.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0
= green; `--quick` ~0.1 s, full ~0.3 s) checks, in order: the L92
identities (i)/(i') and the corridor's integer certificate -- the
(2b) form -- at every prefix of the Syracuse orbits of 27 (41
blocks) and 703 (62 blocks), with pairwise-distinctness asserted;
the exact e^(1/2) < 1649/1000 certificate chain; p* minimality
(7, 59, 26207, 11243492) and the assembled contradiction inequality
at p = p* for (x_0, W) in {(1,0), (1,1), (27,2), (703,3)}; the
synthetic level-1 marginal-band control (the forced linear floor
crosses the exact packing product at p_cross = 22 <= p* = 59, so
the band word admits no realization by pairwise-distinct odd
positive integers past the crossing); the sign controls (3x-1
cycles of periods 1, 2, 7 with b = -1 identity and per-period
products 2/3, 8/9, 2048/2187 < 1; the 5x+1 orbit of 7 with a = 5
identity and ratio crossings of 6, 6^2, 6^3, 6^4 at j = 4, 7, 9,
14); the packing-cap transcription Q_p^6 <= (1649/1000)^6 p on
1 <= p <= 2000 (300 in quick mode). The instrument surface
extracted from part (2) -- the demand table, cadence, and worked
kill shapes -- is checked by the machine leg of its own claim,
[[g2_divergence/b1/L192_bs4_excursion_profile/_index|L192]].
