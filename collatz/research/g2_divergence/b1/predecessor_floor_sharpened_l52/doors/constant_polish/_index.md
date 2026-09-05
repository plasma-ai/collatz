---
name: research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/constant_polish
desc: |
  Open door: recover certified exponent inside the k = 2 system
  without new mathematics. Three quantified slack sources -- the
  J = 2 window truncation (frontier ~0.4261 vs certified 0.421875;
  J = 3 would cap ~0.4350), the delta = 1/16 truncation of the
  advanced term, and the rationalization margin. Constant-level
  polish (larger delta lag, sharper c_*) is also unclaimed. Bounded
  above by the untruncated k = 2 supremum ~0.4366.
tags: []
sources: []
status: open
created: 2026-07-23T20:35:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/constant_polish

[[research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/_index|..]]

***

**Status: open** (mechanical gains inside the proved architecture; no
new mathematics needed, nobody pushing it).

**The approach.** The certified theta = 27/64 = 0.421875 deliberately
sits below what the k = 2 class system can bear, for three reasons
that are each individually removable:

1. **Window truncation (J).** Lemma G keeps only J = 2 ray blocks
   (six branch nodes, four fertile terms per class). The feasibility
   frontier of the truncated system at J = 2 is ~0.4261 — the
   evidence certifies that 273/640 = 0.4265625 is already infeasible for
   the filed class vector while 27/64 passes with ~1e-2 margins.
   Extending the tables to J = 3 (nine branch nodes, six terms) lifts
   the frontier to ~0.4350. The cost is only larger tables and a
   fresh vector search; Lemmas F, G, H hold verbatim for any J (smax
   grows to k0 + 2(3J - 1), so the induction base lengthens with it).
2. **The delta-truncation.** The advanced s = 1 term (argument
   y - 1 + alpha, ahead by alpha - 1 ~ 0.585) is lowered to y - delta
   with delta = 1/16 — the certificate charges it weight
   lambda^{-1/16} ~ 0.9711 instead of the honest lambda^{alpha - 1}
   ~ 1.288. A larger admissible lag (delta is tunable; hypothesis (c)
   only needs t(s) >= delta) or a two-speed induction that exploits
   the advance directly would recover part of this.
3. **Rationalization margin.** The class-vector search stopped at
   comfortable margins (~1.1e-2 to 2.4e-2) and a small-denominator
   theta; pushing the vector toward the frontier trades robustness
   for exponent. This direction is bounded and known lossy at the
   limit: a near-supremum certificate is killed by any sound weight
   perturbation (its margins go negative under independent weight
   re-derivation), so certificates should be filed with visible
   margin — the polish is in the exponent CHOICE, not in shaving
   margins to zero.

Constant-level polish at fixed theta (a sharper c_* via a longer base
interval analysis or a tighter Delta) is also unclaimed and
independent of 1-3.

**The ceiling.** All of 1-3 together cannot pass the untruncated k = 2 supremum
— numerically 0.4365880 (the shortcut-map gamma_2 of Krasikov-Lagarias 2003,
which the C-native system reproduces to the printed precision; see the ladder
rungs' pages for the identity conjecture). Movement past that needs deeper class
systems: the
[[research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/finer_class_systems/_index|finer_class_systems]]
door, graduated as L148/L149.
