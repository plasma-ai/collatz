---
name: research/g0_cycles/w92_window_l229/doors/m92_residue
desc: |
  Door (open): the named residue target (M92)/(M92+) -- the one
  statement whose truth closes m = 92 without the brute-force floor
  raise to X*.
  The target statement at the corner cell, its sharpenings (both-signs
  duty, harmonic-mean pin, the one-bit word-realization form), the
  twin duty any closing argument must satisfy, the shape of the target
  (the minima-population profile, the counting ledger, the valuation
  floor), and the two live currencies. A target, never citable as a
  result.
tags: []
sources: []
status: open
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T22:28:54Z
---

# research/g0_cycles/w92_window_l229/doors/m92_residue

[[research/g0_cycles/w92_window_l229/doors/_index|..]]

***

**Status: open.**

**The target.** Everything the m = 92 machinery proves funnels into one
residue statement, named (M92). It is a target, not a theorem: nothing
on this page is citable as a result.

(M92): there is no sequence (k_1, l_1, ..., k_92, l_92) of positive
integers with Sum k_i = q' = 205632218873398596256 and
Sum (k_i + l_i) = p' = 325919355854421968365 whose Hercher chain system
n_i = a_i 2^{k_i} - 1, a_i 3^{k_i} - 1 = n_{i+1} 2^{l_i} (cyclic) has a
positive integer solution -- equivalently, whose word solution
a_1 = N(word)/(2^A - 3^K) is a positive integer -- with min_i n_i in
(3.745000e21, 1.723356e22).

The cell and the window are exactly what
[[theory/g0_cycles/L229_w92_window/_index|L229]] proves: (K, A) = (q', p') is
the only exponent pair a 92-cycle can occupy, and the window is the
single interval its minimal element is confined to. (M92) is the
statement that the trap is empty. An older frozen print of this target
carries the window lower end as 3.745001e21; that print predates the
strict-bound rounding corrigendum recorded on L229 (a strict lower
bound with certified value 3.74500056e21 rounds DOWN), and the
corrected end 3.745000e21 is the one of record.

**The sharpening (M92+).** Any solution the target must kill is already
pinned three ways:

- its composition contains blocks of both signs
  ([[theory/g0_cycles/L231_corner_both_signs_duty/_index|L231]],
  unconditional at the cell given the pinned CF facts);
- the harmonic mean of its odd elements is pinned, at relative width
  2^-73, to q'/(3 Lambda(q')) = 7.700928e41 = 2^139.14, forcing a
  maximal element at or above 2^139.14 while the minimum sits below
  2^73.87
  ([[theory/g0_cycles/L232_corner_harmonic_mean_pin/_index|L232]]);
- (M92) is equivalent, by the exact local dictionary at places 2 and 3,
  to a word-realization statement: no admissible corner word V has its
  canonical residue x_d(V) = C(V)/Delta in the window with orbit-word
  agreement one letter past one period. The total analytic slack in
  that form is ONE bit: Lambda(q') * X* = 1.5339, certified inside
  (1, 2). The sign anchor (any solution has Delta = 2^A - 3^K > 0) is a
  consequence of the block ledger, not an extra input.

**The twin duty.** Any true statement implying (M92) must consume
Delta = 2^A - 3^K > 0. The 3n-1 twin map realizes the mirrored
statement -- the twin cycles {1}, {5, 7}, and the 17-cycle exist and
satisfy every sign-blind constraint above -- so a closing argument that
never uses the sign of Delta would kill the twins too, and is wrong.
This is the same gate every evidence leg in this cluster runs
mechanically (admit the twins, never exclude them).

**The shape of the target.** The exact block ledger at the corner pins
what any surviving cycle's minima multiset must look like -- population
data any attack on (M92) must respect, and which shapes the target
without excluding anything:

- The ledger budget is Sum_i 1/(n_i + 1) < 3 Lambda(q') = 2.670e-22
  over the 92 minima. Hence at most floor(3 Lambda(q') N) minima lie
  below N: at most 2 minima below 10^22, at most 6 below 2.4e22. The
  minimum itself lives in the 2.2-bit window; almost every other
  minimum sits far above it.
- The k-composition needs Sum_i log2(n_i + 1) >= q', forcing the
  largest minima above roughly 2^{2.2e18} -- astronomically large, and
  the reason per-candidate testing inside the window is bound by
  orbit length (the largest minima force orbits at the scale of A).
- Both constraints are simultaneously satisfiable by real chain
  templates at every scale (the real relaxation of L5 in miniature;
  L5's own equal-element templates sit at large upper convergents, not
  at this cell), so the counting side stays open: the profile is a
  description of the object (M92) must kill, not an obstruction to its
  existence.
- The counting ledger: words at (m, K, A) = (92, q', p') number about
  2^{1.1e4} compositions, against the modulus Delta = 2^{p'} - 3^{q'}
  of size |Delta| ~ 2^{3.2592e20} (certified enclosure log2 Delta in
  [3.2591935e20, 3.2591936e20]; an earlier print of this exponent as
  ~2^{5.4e20} was erroneous and the certified enclosure settles it).
  The equidistribution expectation for the divisible-word count is
  ~2^{10^4 - 3.26e20} ~ 0: emptiness with overwhelming heuristic margin
  and zero proof leverage.
- The valuation floor: v2(Delta) = v3(Delta) = 0 -- the modulus is odd
  and prime to 3, so no valuation obstruction exists at its own
  2,3-part. Integrality is a condition purely at the wild primes
  p >= 5 of Delta, whose factorization is unknown.

**What would close it.** Two live currencies, plus the general form:

- **The verified floor.** Raising the verified no-cycle floor to
  X* = 17233559145553948757361 = 2^73.8676 empties the window outright
  -- the closing price, stated exactly in
  [[theory/g0_cycles/L230_w92_closing_price/_index|L230]]. This is a
  computation (a verified floor at 7.30x the floor of record), not
  mathematics.
- **Form-C integrality arithmetic.** Genuinely new arithmetic at the
  wild primes of Delta: any candidate residue construction inherits the
  window and the minima profile above as side constraints.
- **Any statement implying (M92)** -- subject to the twin duty, and to the fact
  that every classical analytic channel is recorded as spent at this cell
  (author-recorded findings, with no proof retained): the
  [[theory/g0_cycles/L229_w92_window/obstruction_map|obstruction map]] is the
  channel-by-channel record, and the
  [[research/g0_cycles/w92_window_l229/doors/zero_bin_automaton/_index|zero_bin_automaton]]
  door holds the one reformulation never pursued.
