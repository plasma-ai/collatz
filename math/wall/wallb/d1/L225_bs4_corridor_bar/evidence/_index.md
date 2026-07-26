---
name: wall/wallb/d1/L225_bs4_corridor_bar/evidence
desc: |
  Machine evidence for L225: the exact e-enclosure (CB1), the
  corridor-inequality replay legs A1–A5 on prefixes of 27, 703,
  and a ~2^181 member (with the A4 W-cap contradiction point), and
  the profile legs B1–B5 — staircase exactness with
  p0 = 468047722515 and t_55 = 183, tail-quiet climbs, truncation
  kills, band certificates, and a 382-window soundness sweep.
  Exact integers and Fractions in every verdict path.
tags: []
sources: []
created: 2026-07-24T01:33:10Z
updated: 2026-07-24T01:33:10Z
---

# wall/wallb/d1/L225_bs4_corridor_bar/evidence

[[wall/wallb/d1/L225_bs4_corridor_bar/_index|..]]

[[wall/wallb/d1/L225_bs4_corridor_bar/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green, < 1 s; 42 checks --quick, 44 full): the CB1 rational
e-enclosure certifying 3 e^{1/2} < 4947/1000, the corridor legs A1-A5 replayed
on Syracuse prefixes of 27, 703, and a ~2^181 member (value identity, packing
cap, the bar at every p, the A4 W-cap contradiction points, the value floor),
and the staircase legs B1-B5 (cadence and p_0 exactness, tail-quiet climbs, the
truncation kill table, the band-confrontation certificates, the 382-window
soundness sweep).

***

One self-contained suite covering every load-bearing numeric of the
statement. CB1 certifies the rational e-enclosure
(2718281/10^6 < e < 2719201/10^6, hence 3 e^{1/2} < 4947/1000 via
1649^2 = 2719201) by exact partial sums with a factorial tail bound.
Legs A1–A3/A5 replay the corridor assembly on Syracuse prefixes of 27,
703, and a ~2^181 grid member: the value-identity telescope, strict
y-monotonicity with R_j = x_j/y_j, the packing cap read on data through
the LOWER e-bound, the bar in cleared-integer form
(max R_j · c · x_0)^6 > p^5 at every p, and the x_0-free value floor.
Leg A4 exhibits the W-cap contradiction points (minimal-S capped
schedules realize linear y-growth; the bar fails at the explicit least
p with (6^W c x_0)^6 <= p^5 and not before — PSTAR = 26207 at
(27, 2), 138319 at (3, 4), 17636222 at (1023, 3) full-only). Legs
B1–B5 build and interrogate the
decade staircase: cadence and p_0 exactness with every peak meeting the
corridor demand at its mark within 2 bits (B1), sampled climbs
tail-quiet with Delta D3 = -3K and negative response on grids to 187
bits (B2), the truncation kill table with per-step flatness witnessed
(B3), the band-confrontation certificates — the 10^4 < 3^4 2^7 wedge,
the density ladder, the exact 1/5 rate-floor identity, funding allowed
at ~1/L3 vs certified descent at 1/2, and 5 d_k < p_k (B4) — and the
soundness sweep over 382 certified-descent pd windows, all responding
negatively (B5).

Runtimes: `--quick` executes 42 checks in well under 1 s (prefix caps
shortened to 60/80/50 odd steps, climb sample thinned, A4 skipped);
full mode executes 44 checks, also under 1 s, at the stated caps
(200/250/140). Exit 0 = green in both modes.
