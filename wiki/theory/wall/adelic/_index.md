---
name: theory/wall/adelic
desc: |
  The adelic family: the rigidity substrate in adelic coordinates —
  the dichotomy theorem with its certified void, the halo law tying
  2-adic valuation to word agreement, perfect anti-collision at the
  place 2, and the deep-agreement forcing theorems with the corner
  certification, pricing the wedge's immunity to
  irrationality-measure improvements place by place.
tags: []
sources: []
created: 2026-07-23T21:45:00Z
updated: 2026-10-07T20:22:08Z
---

# theory/wall/adelic

[[theory/wall/_index|..]]

[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218_adelic_dichotomy_void/]]: L218 (adelic dichotomy + certified void): for the shortcut map on
Z \ {0}, both twins at once, the canonical residue rhat_w of a
pointed word at (K, N) is word-computable by modular arithmetic
alone and either |rhat_w| <= B (then rhat_w IS an exact cycle
value, sign = sign(Delta), and every cycle arises so) or the miss
overshoots: |rhat_w| > (2^K - 1) B. The interval (B, (2^K - 1)B)
holds no residue of any word: no near-cycles, at any cell, on
either twin. Proved; map: shortcut T.

[[theory/wall/adelic/L219_halo_law/_index|L219_halo_law/]]: L219 (the halo law): for the signed shortcut maps T_d (d = +1
Collatz, d = -1 the 3n-1 twin) on the 2-adic integers, every
finite parity word V has a branch fixed point x_d(V) =
d C(V)/Delta(V) in Z_2, and for EVERY y in Z_2 the 2-adic
valuation of the cycle-equation discrepancy equals the
word-agreement length: v2(Delta(V) y - d C(V)) =
ell(W(y), V^infinity). Proved; map: signed shortcut T_d.

[[theory/wall/adelic/L220_anti_collision_place_two/_index|L220_anti_collision_place_two/]]: L220 (perfect anti-collision at the place 2): within a stratum —
words of fixed length A and fixed number of ones k — the word
sums collide 2-adically exactly as the words themselves do:
v2(C(V) - C(W)) equals the agreement length of the periodized
words, at most A - 1. So V -> C(V) mod 2^A is injective per
stratum and the full 2-adic collision tree of the k-term sums IS
the prefix tree. The ultrametric half of W1, exact and k-uniform.
Proved; map: signed shortcut T_d.

[[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221_deep_agreement_rigidity/]]: L221 (deep-agreement rigidity, R/R1/R2): for the signed shortcut
maps, an integer whose parity itinerary agrees with a candidate
word's periodization for ell letters satisfies 2^ell <=
|Delta(V) n - d C(V)|; past the threshold log2(|Delta| x_max) on
a window, agreement forces n to BE the fixed point (an exact
cycle); with the in-window candidate-word hypothesis, one period
plus 27 letters suffices at the certified corner: 2^26 <
Lambda(q') x_max(92) < 2^27. Proved; map: signed shortcut T_d.

***

The adelic family states the wall in place-by-place coordinates: the
ledger of R = 2^N 3^{-K} - 1 spends the places 2 and 3 exactly once
per word, the void and halo theorems rigidify what a candidate
integer point may look like near agreement, anti-collision at 2 makes
the ultrametric half exact, and deep agreement forces genuine cycles.
The consequence, recorded on L218's walled mu-improvement door, is
per-word immunity: irrationality-measure improvements and linear
forms in logarithms buy no per-word exclusion beyond what the spent
places already priced, only candidate-list shrinkage.
