---
name: g0_cycles/L574_corner_unit_interval_certificate
desc: |
  L574 -- REFUTED AS STATED: Corollary G2's census clause "exactly
  10395 pairs (t, t') are live" (with its complete/10395-interval
  consequences) is false — the inventory t <= 28, t' <= 400 is a
  necessary outer box whose liveness was never tested; (28, 400) is
  provably non-live (its x sits below F + 2^58, the L369-cleared
  slice), and exact reverse enumeration rules out 741 of the 10395
  pairs. Theorem G (depth 1), its staircase, and its ~10^1691-word
  coverage count survive. Repair = restate the depth-2 clause as
  the outer box with a real liveness test. Map: shortcut T.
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
status: refuted
tier: 0
depends_on: [L2, L229, L370]
created: 2026-07-29T13:37:02Z
updated: 2026-07-29T19:48:53Z
---

# g0_cycles/L574_corner_unit_interval_certificate

[[g0_cycles/_index|..]]

[[g0_cycles/L574_corner_unit_interval_certificate/_proof|_proof]]: Proof of L574 (Theorem G and Corollary G2): the exact decomposition
x = b_t + tail - corr, the certified base sandwich, the staircase
bound, liveness, the saturation identity, the exhaustive falsehood
control, subsumption of L573's tail half, and the exact
anticorrelation fence on the whole route.

[[g0_cycles/L574_corner_unit_interval_certificate/_refutation|_refutation]]: Refutation of L574 as stated: Corollary G2's clause "exactly
10395 pairs (t, t') are live" is false — (28, 400) is provably
non-live (its fixed point sits below the L369-cleared 2^58
slice), and exact reverse enumeration rules out 741 of the
10395 pairs. Theorem G at depth 1 is untouched.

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

**Standing.** Refuted as stated: the independent verify pass (docket
#1, pinned commit 92e35f0) refuted Corollary G2's exact-live-census
clause, re-verified by the commissioning front before this label
moved ([_refutation.md](_refutation.md)). Theorem G at depth 1 — the
interval decomposition, the staircase endpoints (150, 302), and the
1692-digit coverage count — survived the independent pass; a
surviving fragment, recorded not promoted. The census evidence leg is
additionally recorded as non-failing decoration (it exits 0
unconditionally); the repair replaces it with a leg that fails on any
census mismatch. The statement's candidate-vacuity clause cites L575,
itself refuted as stated. The steward report's formal grading and the
root countersign are pending; no tier is asserted.

## Roadmap

- [x] Theorem G (depth 1) proved and certified; staircase and
  coverage count re-derived by the independent pass.
- [x] Saturation passed by exact identity; falsehood control
  exhaustive at small cells, zero false kills.
- [x] Independent adversarial audit returned: refuted-as-stated on
  the depth-2 exact-live-census clause
  ([_refutation.md](_refutation.md)).
- [ ] REPAIR (the successor statement): restate Corollary G2 over
  the necessary outer box t <= 28, t' <= 400 with liveness as a
  tested predicate (exact reverse enumeration already rules out 741
  pairs; (28, 400) is the recorded witness), replace the
  non-failing census leg with a failing one, repair the 25-vs-24
  check-count note, and re-enter the verify channel as the restated
  whole.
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
