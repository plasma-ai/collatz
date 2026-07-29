---
name: g0_cycles/L574_corner_unit_interval_certificate
desc: |
  L574 (the corner unit-interval certificate): at the m = 92 corner
  cell, a word with simple lowest deviation level t <= 26 whose
  remaining levels clear an explicit staircase has its fixed point
  strictly inside a certified unit interval -- nonintegral; no
  conductor prime, no floor, no ceiling. ~10^1691 words, complete
  at depth 2. Zero integer measure; Theorem G provably
  fence-vacuous on candidates (L575), the depth-2 corollary off
  the candidate set only by its own conclusion. Map: shortcut T.
tags: []
sources: []
id: L574
statement: |
  Map convention: the shortcut map T_sh(x) = x/2 (x even), (3x+1)/2
  (x odd); equivalently the odd Syracuse map whose letters are the
  2-adic exponents. Corner cell: K = 205632218873398596256,
  A = 325919355854421968365, L = A - K, Delta = 2^A - 3^K > 0,
  T = 3^K/Delta, F = T(1 - (2/3)^K), q = 2/3,
  X* = 17233559145553948757361. For a positive-letter word
  w = (a_1..a_K) of weight A, list its deviation levels below K --
  the multiset {i < K : counted a_i - 1 times} -- increasingly as
  s_1 <= ... <= s_J (so J = sum_{i<K} (a_i - 1) and
  a_K - 1 = L - J). Let n_t (t = 2..26) be the certified integers
  with n_t + 1/100 < T(1 + q^t) < n_t + 99/100. THEOREM G
  (unconditional at the cell): if (G1) a_1 = 1, J >= 1, s_1 = t for
  some 2 <= t <= 26, and s_2 > s_1 (the first level is simple);
  (G2) sum_{m=2}^{J} 2^{m-1} q^{s_m} < 1/(100 T); and (G3)
  J <= L - 90 (equivalently a_K >= 91) -- then
  n_t < S(w)/Delta < n_t + 1, so S(w)/Delta is not an integer and w
  is not the word of any 3x+1 cycle at this cell; moreover
  F + 2^58 < S(w)/Delta < (3/2) T < X*, so every covered word is a
  live corner candidate location. A checkable sufficient form of
  (G2) for 92-block minimal-excess words (J = 91): with
  P_i = min{ P : 9000 * 2^{i-1} * 2^P * (floor(T)+1) < 3^P } (so
  P_2 = 150, ..., P_91 = 302, all <= 400), it suffices that
  s_m >= P_m for every m >= 2; hence at least 25 * C(K-489, 90)
  words are covered on that stratum (t in [2,26], s_2 >= 400, gaps
  >= 2). COROLLARY G2 (depth 2, complete): Theorem G holds verbatim
  with (G1) replaced by "the two lowest deviation levels are
  s_1 = t and s_2 = t', both simple, with t < t' <= 400", (G2)
  replaced by sum_{m>=3} 2^{m-1} q^{s_m} < dist(b_{t,t'}, Z)/T
  where b_{t,t'} = T(1 + q^t + 2 q^{t'}): liveness forces t <= 28,
  exactly 10395 pairs (t, t') are live, every one of their bases is
  certified off the integers (worst distance to Z is 1.047e-4, at
  (t,t') = (5,119); none within 1e-6), and the sufficient staircase
  is P_3 = 163, ..., P_91 = 313. Every covered x (either depth)
  lies in one of finitely many certified unit intervals -- 25 at
  depth 1, 10395 at depth 2 -- so the exclusion subtracts ZERO
  integers from the corner window's live population. COMPOSITION:
  reading the exclusion against a hypothetical 92-cycle pinned to
  this cell imports L229's hypotheses verbatim -- conditional on,
  consumed as stated hypotheses: C2 (the verified floor
  X0 = 2^71 - 1; computational provenance), C7 (the SdW printed
  ceiling band), C8 (the 21'-certified ladder stall K >= q' --
  L119), and Theorem 21' (L183); no input from SdW Lemma 7. The
  fixed-cell theorem itself consumes none of them.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L2, L229, L370]
created: 2026-07-29T13:37:02Z
updated: 2026-07-29T13:37:02Z
---

# g0_cycles/L574_corner_unit_interval_certificate

[[g0_cycles/_index|..]]

[[g0_cycles/L574_corner_unit_interval_certificate/_proof|_proof]]: Proof of L574 (Theorem G and Corollary G2): the exact decomposition
x = b_t + tail - corr, the certified base sandwich, the staircase
bound, liveness, the saturation identity, the exhaustive falsehood
control, subsumption of L573's tail half, and the exact
anticorrelation fence on the whole route.

[[g0_cycles/L574_corner_unit_interval_certificate/evidence/_index|evidence/]]: Machine evidence for L574, two legs: Theorem G (certified 1200-bit
T sandwich validated by exponentiating back, the 25 base floors,
the P_2 = 150..P_91 = 302 staircase, saturation by exact identity,
the exhaustive 2014585-word small-cell control with zero false
kills, SC-tail subsumption, the coverage lower bound) and
Corollary G2 (the complete depth-2 census: 10395 live pairs, all
decided off Z, worst distance 1.047e-4).

***

**Significance.** The prime-free generalisation of
[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|L573]]'s
Archimedean engine: certified fractional separation of a truncated
carry sum from Z, transported across a word family ~10^1665 times
larger than (SC), with the saturation fixture passed by an exact
identity (at c* = Delta the base 3^K(1 + q^t) = 3^K + 2^t 3^{K-t} IS
an integer, so the certificate provably cannot fire) rather than by a
prime. The row's real value is structural and it must be read with
its clauses:

1. **Zero integer measure.** All covered x land in 25 (depth 1) or
   10395 (depth 2) unit intervals; the live population of
   [[g0_cycles/L370_duty_atlas_descent/_index|L370]]'s corner interval
   is untouched.
2. **Theorem G is provably vacuous on the candidate set
   ([[g0_cycles/L575_corner_deviation_gap_fence/_index|L575]]);
   Corollary G2 is not fence-vacuous.** A corner candidate with
   s_1 <= 26 has s_2 <= 114, while Theorem G requires
   s_2 >= P_2 = 150 -- a 36-level gap (~2^36 in element size), and
   structural: raising t past 26 drops the single-level base below
   F + 2^58, so the liveness cap and the staircase cannot both move;
   reaching s_2 in [150, 190] needs s_1 >= 49. Corollary G2's
   covered patterns include fence-allowed ones (s_2 = t' <= 114 with
   s_3 in [163, 252] clears both the fence's gap cap at s_2 = 114
   and the depth-2 staircase's first rung P_3 = 163), so its
   candidate-vacuity holds only through its own conclusion -- the
   tautology every valid exclusion carries, never a fence verdict.
   **The 10^1691 word count must never be printed without this
   clause.**
3. **The route's fence is exact.** dist(b, Z) and x - b are both
   positive multiples of 1/Delta; depth-d coverage costs one certified
   residue per admissible low pattern -- C(cut, d) of them -- while
   the word count bought shrinks like K^{-(d-1)}: word coverage and
   integer coverage are anticorrelated along this route, exactly. This
   sharpens -- and does not cross -- the syllable-sieve wall recorded
   on
   [[spine_potential/L526_no_nontrivial_t_cycles/doors/recorded_ideation_kills_corner/_index|the
   recorded_ideation_kills_corner door]].

**How to verify.** Walk [_proof.md](_proof.md). Then run
`python3 evidence/main.py` (~1 min, standard library only): it runs
both legs (`util/theorem_g.py`, 25 checks; `util/depth2.py`, the
complete depth-2 census) and exits 0 iff both pass.

**Standing.** Proved at tier 0, author-recorded, with no non-author
audit -- this row enters the verify pool behind L573 and warrants
nothing more until the audit lands.

## Roadmap

- [x] Theorem G proved and certified; Corollary G2 complete (no
  exceptional progressions at depth 2).
- [x] Saturation passed by exact identity; falsehood control
  exhaustive at small cells, zero false kills.
- [ ] Independent adversarial audit (the verify pool).
- [ ] Nothing else: the depth-3 census (~1.1e7 certified residues) is
  feasible but buys a smaller word yield than depth 2 (clause 3's
  anticorrelation), and the honest successor question -- indexing the
  certified object by the window integer n instead of the word's low
  pattern -- is priced as
  [[spine_potential/L526_no_nontrivial_t_cycles/leads/window_minimum_sweep/_index|the
  window_minimum_sweep lead]] (the decoder IS L369's census; the
  rename self-kill is recorded there).

**Next:** treat this row as a fence exhibit, not a base to extend: any
future corner word family is checked against
[[g0_cycles/L575_corner_deviation_gap_fence/_index|L575]]'s design
fence before a single certificate is computed.
