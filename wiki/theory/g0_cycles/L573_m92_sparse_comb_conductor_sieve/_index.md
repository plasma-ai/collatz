---
name: theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve
desc: |
  L573 -- repaired sparse-comb conductor sieve. All
  69431718702602833040578557 sparse-comb words at the m = 92 corner
  cell have nonintegral fixed point (conductor prime 17218217 kills
  the nonexceptional classes; exceptional progressions have
  r >= 154 and die by certified fractional separation). Repair =
  the 25-unit-interval enclosure is stated only for the exceptional
  progressions, and candidate relevance is scoped by L575's repaired
  valuation fence. Map: shortcut T.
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
  r >= 145 (tail guard 1800 * 2^{74+145} < 3^{145}), so every
  EXCEPTIONAL member lies strictly in its corresponding
  (n_t, n_t + 1). Nonintegrality of all members, rather than an
  all-member interval enclosure, is why the exclusion subtracts
  ZERO integers from the corner window's live population.
  CANDIDATE RELEVANCE (conditional on L575 at tier >= 1; L575
  currently holds tier 0, so this clause carries L575's stated
  hypotheses and its provisional standing, never more): under L575's
  repaired cell fence
  v_2(n+1) < A, which every corner application satisfies because
  n+1 < 2^74 < 2^A, a corner candidate in this family must have
  r <= 114 and h <= 138; hence at most 328389 parameter triples are
  candidate-relevant, and all are nonexceptional and killed by the
  conductor prime. COMPOSITION: to read this as excluding word
  shapes of a hypothetical 92-cycle, the W92 prefix rides verbatim
  -- conditional on, consumed as stated hypotheses: C2 (the verified
  floor X0 = 2^71 - 1; computational provenance), C7 (the SdW
  printed ceiling band), C8 (the 21'-certified ladder stall
  K >= q' -- L119), and Theorem 21' (L183); no input from SdW
  Lemma 7. The fixed-cell nonintegrality theorem itself consumes
  none of those W92 hypotheses. [map: shortcut T]
status: proved
tier: 0
depends_on: [L2, L229, L370, L575]
created: 2026-07-29T13:37:02Z
updated: 2026-10-07T20:26:59Z
---

# theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_proof|_proof]]: Proof of L573 (M92+-SC): word shape and distinctness, the
crossing-level expansion and the exact one-bit location, the
conductor reduction to C_t + D_h z^r at p = 17218217, and the
emptying of every exceptional progression by certified base floors
and the r >= 145 tail guard.

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_refutation|_refutation]]: Refutation of L573 as stated: the all-member consequence "every
member's x lies in one of 25 unit intervals" is false — member
(h, t, r) = (2, 2, 16) has rear tail > 1, so x = b_2 + tail
exceeds n_2 + 1, the largest listed endpoint. The primary
nonintegrality theorem is untouched.

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/_index|evidence/]]: Machine evidence for L573: primality/primitivity certificates at
p = 17218217, all 337650 exception-class certificates, the class
table's expected-digest exit gate, the 25 base floors from a 400-bit
directed-series sandwich, the r >= 145 tail guard, the exact family
counts, the saturation and twin-cell controls, the assignment coverage
arithmetic reconciled against L370, and the predecessor witness
(h,t,r) = (2,2,16) checked nonexceptional, non-enclosed, and
nonintegral mod the conductor prime.

***

**Significance.** The first exclusion landed inside the corner
window's live population zone (F + 2^58, X*] -- strictly beyond the
slice [[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]] cleared and the
strip [[theory/g0_cycles/L371_t_equals_f/_index|L371]](iv) closed -- and the
first use of the corner determinant prime 17218217 as a sieve over an
explicitly counted word family rather than as a point certificate. The
residue reduction S == C_t + D_h z^r is a 92-block comb instance of
the affine translate structure recorded in
[[theory/g0_cycles/L531_deficit_ledger_trichotomy/_index|L531]](v), landing
in its one-class branch. The claim is the first construction of the
corner_integrality_path map's g1 (posing and proving a residue
statement at the corner cell), and its honesty clauses below are the
measure of the distance that remains.

**Honesty clauses (part of the row's meaning, never to be dropped):**

1. **Zero integer measure.** The exclusion is word-family coverage: it
   subtracts nothing from the corner window's live population of
   2999134612042387894158 odd minima above F + 2^58 (the count is
   [[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]]'s corner-interval
   count 2999278727230463750030 minus L369's 2^57-odd slice). This is
   because every member has nonintegral x. Only the exceptional
   progressions are enclosed in the 25 displayed unit intervals.
2. **Candidate-relevance scope (the deviation-gap fence,
   [[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|the repaired
   L575]]).** Under its stated valuation fence
   v_2(n+1) < A — satisfied at the corner by
   n+1 < 2^74 < 2^A — a corner candidate word whose first deviation
   level is s_1 <= 26 (in this family s_1 = t <= 26) has second
   deviation level s_2 <= 114 (L575's general cap is s_2 <= 186), while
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
[[theory/g0_cycles/L229_w92_window/_index|L229]]'s hypotheses verbatim, as
stated in the statement block.

**Dependency roles.**
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
closure identity by which x = S(w)/Delta is the word's rational fixed
point]], the setting the statement fixes.

**How to verify.** Walk [_proof.md](_proof.md) (four steps: word
shape, exact location, conductor reduction, exceptional emptying).
Then run the machine leg: `python3 evidence/main.py` (~30 s, standard
library only; writes its recorded tables to `evidence/output/`). Exit
0 = every certificate, count, control, and exact inequality passes,
including the generated class table's expected digest, row count, and
header, the saturation fixture (all 35 words at (K,A) = (5,8) fail
c = 1 closure and realize at c* = Delta = 13) and the twin controls
(the 3x-1 17-cycle's rotations, x = 5, 7 at (2,3), x = 1 at (3,3)).

**Standing.** Author-recorded repaired whole. The 25-unit-interval
sentence is restricted to the exceptional progressions for which its
tail hypothesis is proved; zero integer measure follows directly
from the all-member nonintegrality theorem. Candidate relevance reads
only L575's repaired, explicitly fenced corner caps. The predecessor
counterexample remains in [_refutation.md](_refutation.md) and is an
executed regression fixture: it escapes the interval enclosure because
it is nonexceptional, but the conductor residue still proves it
nonintegral. The generated 337650-row class table is read back and
checked against its expected digest, row count, and header before a
zero exit. Independent adversarial audit of this restated whole is
the open act; no independent tier is asserted.

**Paths the records name.** The batch verification report
(`evidence/verify/report.md`) and the corner re-verification report
(`evidence/verify/corner_rescope_report.md`) list the paths they read at
their pins under the `math/` root that preceded the move of 2026-09-05.
Among them are evidence outputs that this repository treats as
regenerate-on-demand and never commits (`evidence/output/`, under
`docs/anatomy.md`, Claims), removed with no copy kept: L573's
`evidence/output/base_floors.tsv`, `classes.tsv`, `classes.tsv.summary`
and `probe.txt` (removed 2026-07-30), L574's
`evidence/output/depth2_summary.txt` (removed 2026-09-05), L618's
`evidence/output/_index.md` (removed 2026-08-05) and
`evidence/output/report.json` and `python_version.txt` (removed
2026-09-05), and L619's `evidence/output/result.json` (removed
2026-08-05); the records name them, and no retained file answers to
those paths. The re-verification report also names the mixed-rung door's
`evidence/mixed_rung/output_independent/` and `output_kill/` folders:
their `result.json` files are retained under the door's
`evidence/assets/mixed_rung/independent/` and `kill/`, where the report
points, while each folder's `_index.md` was dropped on 2026-08-05 and
its `SHA256SUMS.txt`, renamed into `output/independent/` and
`output/kill/` that day, on 2026-09-05, with no copy. It also names the
L618 size-law addendum's working tree
(`leads/size_law_addendum_package/`, with its `evidence/size_law_135/`),
which was never retained in this repository: the four basenames that
exist under L618's `evidence/size_law_135/` (`_index.md`, `pairs.tsv`,
`probe.py`, `result.json`) belong to the retained evidence and are not
comparable with the files the report read, and no `SHA256SUMS.txt`
exists there. Pages the records name that moved on 2026-09-05 are
re-pointed in the records at their current homes.

## Roadmap

- [x] The primary exclusion survived independent attack: conductor
  sieve + certified fractional separation, counts and first
  exceptional representative re-derived independently.
- [x] Saturation and twin fixtures pass (the +1 is consumed at
  Delta | S; no transport to c* = Delta).
- [x] Independent adversarial audit returned: refuted-as-stated on
  the all-member 25-unit-interval consequence
  ([_refutation.md](_refutation.md)).
- [x] REPAIR: the interval sentence is scoped to the exceptional
  progressions (r >= 154), candidate relevance consumes L575's
  repaired fence, the predecessor witness is an executed regression,
  and the generated class-table digest is exit-determining.
- [x] The batch fresh-context verification (report of record at
  `evidence/verify/report.md`): refuted-as-stated on the
  proof-method sentence (_proof.md section 3, "exhaustive log table" vs the
  actual prime-cofactor exponent certificate); repaired in place. The
  conductor sieve's mathematics survived all attacks; part (e) failed
  because the candidate-relevance clause consumes L575 at tier 0, the
  report's conditional reading clearing only if a separate assessment
  excluded L575's false utility sentence. Keeper harness:
  evidence/verify/ (the reviewer's frozen-pin instrument).
- [x] The later batch corner re-verification returned: REFUTED-AS-STATED (its
  L573 section, `evidence/verify/corner_rescope_report.md`) — "The repaired
  proof-method sentence matches the frozen code, and the sparse-comb fixed-cell
  nonintegrality theorem, 337,650 exception classes, 25 base floors, exact tail
  threshold, and candidate-cap arithmetic survived a new quotient-log/CRT
  route"; the whole-row kill is report-contract part (e) alone: the
  candidate-relevance clause consumes L575 at tier 0 under the strict batch
  rule. The repaired clause declares its L575 conditionality explicitly in the
  statement — a scope annotation, not a math change; the unconditional
  fixed-cell theorem is untouched. The re-verification's ruling on the record
  (its L573 section's dependency check): the batch rule is ROW-level, never
  fragment-level, so the only contract-compliant whole-row verdict was
  refuted-as-stated even though the verifier independently reproduced the exact
  L575 fence/caps this row consumes and recorded that its L575 refutations
  (twin-duty sentence, stale check-count prose) "do not mathematically falsify"
  them. The re-scope answers exactly that ruling: the clause now rides L575's
  stated hypotheses and provisional standing explicitly, and no
  conditional-clear is claimed from the re-verification — the whole-row verdict
  stands as filed, with the surviving fixed-cell fragment and the re-scoped
  clause the row's honest content.
- [ ] The exception-specific interval branch that would extend the
  family past h = 13507 -- worth building only if a successor family
  clears the repaired fence first.

**Next:** independently audit the restated whole. Nothing else on this
row moves the kill; the next move on this front is priced on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|the
corner_window door]] against its stated bar (candidate-relevant
integers per odd step), which this row scores zero on.

## Research

Approaches and exploratory work concerning L573 are collected in
[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/_index|its research collection]].
