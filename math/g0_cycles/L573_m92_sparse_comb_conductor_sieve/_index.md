---
name: g0_cycles/L573_m92_sparse_comb_conductor_sieve
desc: |
  L573 -- REFUTED AS STATED: the statement's all-member consequence
  "every member's x lies in one of 25 unit intervals" is false —
  member (h, t, r) = (2, 2, 16) has rear tail
  > 2 floor(T) (2/3)^16 > 3.4e19, so its x exceeds every listed
  endpoint. The primary nonintegrality theorem survives: all
  69431718702602833040578557 sparse-comb words at the m = 92 corner
  cell have nonintegral fixed point (conductor prime 17218217 kills
  the nonexceptional classes; exceptional progressions have
  r >= 154 and die by certified fractional separation). Repair =
  scope the interval sentence to the exceptional progressions.
  Map: shortcut T.
tags: []
sources: []
id: L573
statement: |
  Map convention: the shortcut map T(x) = x/2 (x even), (3x+1)/2
  (x odd); equivalently, on odd x, the odd map
  x -> (3x+1)/2^{v_2(3x+1)} whose letters are the 2-adic exponents.
  Corner cell: K = 205632218873398596256, A = 325919355854421968365,
  L = A - K = 120287136981023372109, Delta = 2^A - 3^K > 0,
  T = 3^K/Delta, F = (3^K - 2^K)/Delta, q = 2/3,
  X* = 17233559145553948757361. For a positive-letter word
  w = (a_1..a_K) of weight A with partial sums c_0 = 0,
  c_j = a_1 + ... + a_j, the carry sum is
  S(w) = sum_{j=0}^{K-1} 3^{K-1-j} 2^{c_j}, and x = S(w)/Delta is
  the word's rational fixed point (the closure identity of L2). THE
  FAMILY (SC): for 2 <= h <= 13507, 2 <= t <= 26, and
  max(16, t+2) <= r <= K - 89h - 2, let
  w_{h,t,r} = 1^{t-1} 2 1^{r-t-1} (2 1^{h-1})^{89} 2 1^{K-r-89h-1}
  (L-90), so the nonfinal letters equal to 2 sit exactly at
  t, r, r+h, ..., r+89h. The family holds exactly
  69431718702602833040578557 distinct words, each of weight A with
  min-rotation boundary shape (a_1 = 1, a_K >= 2) and exactly 92
  cyclic maximal blocks of letters >= 2 (L370's word-rung
  definition). THEOREM (unconditional at the cell): every member
  satisfies F + 2^58 < S(w)/Delta < 3T/2 < X*, and S(w)/Delta is
  not an integer -- no member is the word of a 3x+1 cycle.
  Mechanism: p = 17218217 divides Delta (the corner determinant
  prime), z = 2*3^{-1} mod p is a primitive root, and
  S(w_{h,t,r}) == C_t + D_h z^r (mod p) with
  C_t = 3^K(1+z^t) - 2^{K+91},
  D_h = 2*3^K sum_{j=0}^{89} (2z^h)^j, D_h != 0 for every h; hence
  p | S iff r == e_{h,t} (mod p-1) for a single certified class per
  (h,t) -- 337650 classes, every first admissible representative
  >= 154 -- and every non-exceptional word has Delta ∤ S(w). Every
  exceptional word dies by certified fractional separation: the
  r-free base b_t = T(1 + q^t - 2^{91} q^K) lies in
  (n_t + 1/100, n_t + 99/100) for a certified integer n_t
  (t = 2..26), and the rear tail is positive and < 1/100 for every
  r >= 145 (tail guard 1800 * 2^{74+145} < 3^{145}), so x lies
  strictly in (n_t, n_t + 1). Every member's x therefore lies in
  one of 25 unit intervals: the exclusion subtracts ZERO integers
  from the corner window's live population. COMPOSITION: to read
  this as excluding word shapes of a hypothetical 92-cycle, the W92
  prefix rides verbatim -- conditional on, consumed as stated
  hypotheses: C2 (the verified floor X0 = 2^71 - 1; computational
  provenance), C7 (the SdW printed ceiling band), C8 (the
  21'-certified ladder stall K >= q' -- L119), and Theorem 21'
  (L183); no input from SdW Lemma 7. The fixed-cell theorem itself
  consumes none of them. [map: shortcut T]
status: refuted
tier: 0
depends_on: [L2, L229, L370]
created: 2026-07-29T13:37:02Z
updated: 2026-07-29T19:48:53Z
---

# g0_cycles/L573_m92_sparse_comb_conductor_sieve

[[g0_cycles/_index|..]]

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/_proof|_proof]]: Proof of L573 (M92+-SC): word shape and distinctness, the
crossing-level expansion and the exact one-bit location, the
conductor reduction to C_t + D_h z^r at p = 17218217, and the
emptying of every exceptional progression by certified base floors
and the r >= 145 tail guard.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/_refutation|_refutation]]: Refutation of L573 as stated: the all-member consequence "every
member's x lies in one of 25 unit intervals" is false — member
(h, t, r) = (2, 2, 16) has rear tail > 1, so x = b_2 + tail
exceeds n_2 + 1, the largest listed endpoint. The primary
nonintegrality theorem is untouched.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/_index|evidence/]]: Machine evidence for L573: primality and primitivity certificates
at p = 17218217, all 337650 exception-class certificates with
substitution checks, the 25 base floors from a directed-series
400-bit sandwich for T, the r >= 145 tail guard at its exact
threshold, the exact family counts, the saturation control at
(K,A) = (5,8), the twin-cell controls, and the docket coverage
arithmetic reconciled against L370's corner count.

***

**Significance.** The first exclusion landed inside the corner
window's live population zone (F + 2^58, X*] -- strictly beyond the
slice [[g0_cycles/L369_corner_slice_2e58/_index|L369]] cleared and the
strip [[g0_cycles/L371_t_equals_f/_index|L371]](iv) closed -- and the
first use of the corner determinant prime 17218217 as a sieve over an
explicitly counted word family rather than as a point certificate. The
residue reduction S == C_t + D_h z^r is a 92-block comb instance of
the affine translate structure recorded in
[[g0_cycles/L531_deficit_ledger_trichotomy/_index|L531]](v), landing
in its one-class branch. The claim is the first construction of the
corner_integrality_path map's g1 (posing and proving a residue
statement at the corner cell), and its honesty clauses below are the
measure of the distance that remains.

**Honesty clauses (part of the row's meaning, never to be dropped):**

1. **Zero integer measure.** The exclusion is word-family coverage: it
   subtracts nothing from the corner window's live population of
   2999134612042387894158 odd minima above F + 2^58 (the count is
   [[g0_cycles/L370_duty_atlas_descent/_index|L370]]'s corner-interval
   count 2999278727230463750030 minus L369's 2^57-odd slice); every
   member's x lies in one of 25 unit intervals.
2. **Candidate-relevance scope (the deviation-gap fence,
   [[g0_cycles/L575_corner_deviation_gap_fence/_index|L575]]).** A
   corner candidate word has second deviation level s_2 <= 114, while
   this proof's tail argument needs r >= 145: the conductor prime
   carries 100% of the candidate-relevant content, on at most 328389
   of the family's 69431718702602833040578557 words (t <= 26,
   r <= 114, h <= 138; the fraction is 4.7e-21). Printing the family
   count without this clause overstates the row.
3. **The h <= 13507 cutoff is a proof-method frontier, not a
   mathematical one:** at (h, t) = (13508, 9) the exception class
   representative is 97, whose rear tail exceeds 1/100; that candidate
   is separately nonintegral (its x lies just above
   11527249867988800892277). Extending the family needs an
   exception-specific interval branch, not a sharper one-cent bound.

**Conditionality.** The fixed-cell theorem is unconditional: no
verified floor, no minima count, no ceiling, no Theorem 21'. Only the
composition clause -- reading the exclusion against a hypothetical
92-cycle pinned to this cell -- imports
[[g0_cycles/L229_w92_window/_index|L229]]'s hypotheses verbatim, as
stated in the statement block.

**How to verify.** Walk [_proof.md](_proof.md) (four steps: word
shape, exact location, conductor reduction, exceptional emptying).
Then run the machine leg: `python3 evidence/main.py` (~30 s, standard
library only; writes its recorded tables to `evidence/output/`). Exit
0 = every certificate, count, control, and exact inequality passes,
including the saturation fixture (all 35 words at (K,A) = (5,8) fail
c = 1 closure and realize at c* = Delta = 13) and the twin controls
(the 3x-1 17-cycle's rotations, x = 5, 7 at (2,3), x = 1 at (2)).

**Standing.** Refuted as stated: the independent verify pass (docket
#1, pinned commit 92e35f0) refuted the statement's all-member
unit-interval consequence, re-verified by the commissioning front
before this label moved ([_refutation.md](_refutation.md)). The
primary nonintegrality theorem — the count, the modular sieve, the
first exceptional representative at 154, and the exceptional
enclosure — survived the independent pass's strongest attacks and its
full forward-log permutation re-derivation (337650 classes recovered
exactly); it is a surviving fragment, recorded not promoted. The
statement's candidate-relevance clause also cites L575, itself now
refuted as stated (its surviving caps are what the clause consumes —
fragment survival is not a batch pass). The steward report's formal
grading and the root countersign are pending; no tier is asserted.

## Roadmap

- [x] The primary exclusion survived independent attack: conductor
  sieve + certified fractional separation, counts and first
  exceptional representative re-derived independently.
- [x] Saturation and twin fixtures pass (the +1 is consumed at
  Delta | S; no transport to c* = Delta).
- [x] Independent adversarial audit returned: refuted-as-stated on
  the all-member 25-unit-interval consequence
  ([_refutation.md](_refutation.md)).
- [ ] REPAIR (the successor statement): scope the interval sentence
  to the exceptional progressions (r >= 154), restate the
  candidate-relevance clause against L575's repaired fence, and
  re-enter the verify channel as the restated whole.
- [ ] The exception-specific interval branch that would extend the
  family past h = 13507 -- worth building only if a successor family
  clears the repaired fence first.

**Next:** nothing on this row itself moves the kill; the front's next
swing is priced on
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index|the
corner_window door]] against its stated bar (candidate-relevant
integers per odd step), which this row scores zero on.
