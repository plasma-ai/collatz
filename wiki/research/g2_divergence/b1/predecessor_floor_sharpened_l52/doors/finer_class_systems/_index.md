---
name: research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/finer_class_systems
desc: |
  Dormant door (main branch graduated): replace the lossy
  min-over-lifts by tracking classes at deeper 3-adic levels. The
  child's mod-9 class needs w mod 27 -- the k = 3 system (18 fertile
  classes mod 27) and k = 4 (54 classes mod 81) graduated to the
  rung claims L148 and L149. k >= 5 systems are unbuilt: class count
  triples per level while the certified increment shrank ~0.37x at
  the last rung, so the certified ladder plausibly flattens below the
  untruncated Krasikov-Lagarias ladder (gamma_11 ~ 0.842).
tags: []
sources: []
status: dormant
created: 2026-07-23T20:35:00Z
updated: 2026-10-07T22:31:13Z
---

# research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/finer_class_systems

[[research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/_index|..]]

***

**Status: dormant** (its main branch graduated to claims; the
unbuilt tail is estimated but unattempted).

**The approach.** The single structural loss in L52's k = 2
system is min-over-lifts: the child u_i's class mod 9 is determined
by w mod 27, not w mod 9 — one 3-adic level up, the closure
obstruction of the truncated class system — so Lemma G charges every
child the WORST of its three mod-9 lifts. Tracking states at level
3^k for k > 2 pushes exactly this loss one 3-adic level up per step:
states = fertile classes mod 3^k, each child's class known exactly
mod 3^{k-1} and charged the worst of its three mod-3^k lifts, the
same Lemma F recursion, the same monotone y-induction, a bigger
exact-rational certificate.

**What graduated.** The k = 3 system (18 fertile classes mod 27,
min over the 3 mod-27 lifts) is filed as L148 (theta_3 = 149/256 =
0.58203125); the k = 4 system (54 classes mod 81, min over the 3
mod-81 lifts) is filed as L149 (theta_4 = 41/64 = 0.640625). Each carries
its own certificate and standing prose; rung links are woven on those
pages.

**What remains (the k >= 5 fence).** No k >= 5 system has been
built. The economics flatten fast: the class count triples per level
(162 fertile classes mod 243 at k = 5), certificate search cost grows
with it, and the certified exponent increment DECAYS (9/40 -> 27/64
-> 149/256 -> 41/64 gains ~0.197, ~0.160, ~0.059, ratios ~0.81 then
~0.37, against rising truncation losses; the rung pages tabulate
this). Extrapolating the certified increments against the
growing truncation cost, the net certified gain plausibly turns
negative around k = 6-7 — the certified route flattens well below
the untruncated ladder's own limit. This door therefore offers
diminishing returns for the FLOOR EXPONENT program; it stays dormant
rather than walled because each further rung is still a finite,
mechanical build whose certified gain at k = 5 is extrapolated to
stay positive, if shrinking.
