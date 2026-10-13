---
name: theory/g0_cycles/L574_corner_unit_interval_certificate
desc: |
  L574 -- repaired corner unit-interval certificate. Theorem G
  (depth 1) stands. Corollary G2 is stated over the necessary outer
  box 2 <= t < t' <= 400, t <= 28, with an exact liveness
  predicate: 9654 pairs certify covered words live and 741 certify
  them non-live; (28,400) is the regression witness. All 10395 bases
  are certified off the integers. Map: shortcut T.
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
  w = (a_1..a_K) of weight A, put c_0=0,
  c_j=a_1+...+a_j and
  S(w)=sum_{j=0}^{K-1}3^{K-1-j}2^{c_j}; list its deviation levels
  below K --
  the multiset {i < K : counted a_i - 1 times} -- increasingly as
  s_1 <= ... <= s_J (so J = sum_{i<K} (a_i - 1) and
  a_K - 1 = L - J). Let n_t (t = 2..26) be the certified integers
  with n_t + 1/100 < T(1 + q^t) < n_t + 99/100. THEOREM G
  (unconditional at the cell): if (G1) a_1 = 1, J >= 2, s_1 = t for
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
  >= 2). COROLLARY G2 (depth 2, outer-box certificate): retain (G3)
  and replace (G1) by "the two lowest deviation levels are
  s_1 = t and s_2 = t', both simple, with
  2 <= t < t' <= 400 and t <= 28"; replace (G2) by
  sum_{m>=3} 2^{m-1} q^{s_m} < dist(b_{t,t'}, Z)/T, where
  b_{t,t'} = T(1 + q^t + 2q^{t'}). Liveness requires t <= 28; the
  t' <= 400 restriction is the stated finite cut. Every one of the
  10395 outer-box bases is certified off Z (the least certified
  distance is > 10^{-4}, at (t,t')=(5,119); none is within 10^{-6}).
  Define a pair to be LIVE-TESTED when
  floor(T)(q^t+2q^{t'}) - 2^{-15} > 2^{58}, and NONLIVE-TESTED when
  (floor(T)+1)(q^t+2q^{t'}) + 1/2 <= 2^{58}. Exact enumeration
  partitions the outer box into 9654 LIVE-TESTED and 741
  NONLIVE-TESTED pairs, with no undecided pair; (28,400) is
  NONLIVE-TESTED. For any word meeting the corollary's hypotheses,
  its rational fixed point remains in the unit interval containing
  b_{t,t'} and is nonintegral; at a LIVE-TESTED pair it also lies
  above F+2^58, while at a NONLIVE-TESTED pair it lies at or below
  that cleared slice. The uniform sufficient staircase FOR 92-BLOCK
  MINIMAL-EXCESS WORDS (J = 91), with
  P_m = min{ P : 89 * 2^{m-1} * 2^P * (floor(T)+1) < d_min * 3^P }
  and d_min the least certified distance above, is
  P_3=163,...,P_91=313; for general J the 89 must be replaced by a
  budget depending on J-2 (witness that the unfenced sentence is
  false: J=1,335,003, s_1=5, s_2=119, s_m=P_m thereafter meets the
  displayed thresholds and violates the exact tail hypothesis). Every covered x lies in one of finitely many
  certified unit intervals -- 25 at depth 1 and at most 10395 over
  the stated depth-2 outer box. Nonintegrality, not a purported live
  interval census, is why the exclusion subtracts ZERO integers from
  the corner window's live population. CANDIDATE-FENCE CONTEXT
  (conditional on L575 at tier >= 1; L575 currently holds tier 0, so
  this clause carries L575's stated hypotheses and its provisional
  standing, never more):
  under L575's repaired cell hypothesis v_2(n+1)<A, satisfied by
  every corner application because n+1<2^74<2^A, Theorem G's depth-1
  family is candidate-vacuous (exact (G2) forces s_2>=139 versus
  the repaired cap s_2<=114; the uniform sufficient staircase starts
  at P_2=150); Corollary G2 includes fence-allowed patterns.
  COMPOSITION:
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
depends_on: [L2, L229, L370, L575]
created: 2026-07-29T13:37:02Z
updated: 2026-10-07T19:29:02Z
---

# theory/g0_cycles/L574_corner_unit_interval_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L574_corner_unit_interval_certificate/_proof|_proof]]: Proof of L574 (Theorem G and Corollary G2): the exact decomposition
x = b_t + tail - corr, the certified base sandwich, the staircase
bound, liveness, the saturation identity, the exhaustive falsehood
control, subsumption of L573's tail half, and the exact
anticorrelation fence on the whole route.

[[theory/g0_cycles/L574_corner_unit_interval_certificate/_refutation|_refutation]]: Refutation of L574 as stated: Corollary G2's clause "exactly
10395 pairs (t, t') are live" is false — (28, 400) is provably
non-live (its fixed point sits below the L369-cleared 2^58
slice), and exact reverse enumeration rules out 741 of the
10395 pairs. Theorem G at depth 1 is untouched.

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/_index|evidence/]]: Machine evidence for L574, two legs: Theorem G (certified 1200-bit
T sandwich validated by exponentiating back, the 25 base floors,
the P_2 = 150..P_91 = 302 staircase, saturation by exact identity,
the exhaustive 2014585-word small-cell control with zero false
kills, SC-tail subsumption, the coverage lower bound) and
Corollary G2 (the 10395-pair outer-box census: every base decided
off Z, 9654 live-tested pairs, 741 nonlive-tested pairs, and the
(28,400) predecessor witness).

***

**Significance.** The prime-free generalization of
[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|L573]]'s
Archimedean engine: certified fractional separation of a truncated
carry sum from Z, transported across a word family ~10^1665 times
larger than (SC), with the saturation fixture passed by an exact
identity (at c* = Delta the base 3^K(1 + q^t) = 3^K + 2^t 3^{K-t} IS
an integer, so the certificate provably cannot fire) rather than by a
prime. The row's real value is structural and it must be read with
its clauses:

1. **Zero integer measure.** All covered x land in 25 (depth 1) or
   at most 10395 (depth-2 outer box) unit intervals; the live
   population of
   [[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]]'s corner interval
   is untouched.
2. **Theorem G is provably vacuous on the candidate set
   ([[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|the repaired L575]]);
   Corollary G2 is not fence-vacuous.** A corner candidate with
   s_1 <= 26 has s_2 <= 114, while Theorem G's exact (G2) forces
   s_2 >= 139 -- a 25-level gap; the uniform sufficient staircase
   starts at P_2 = 150, a 36-level margin. The obstruction is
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
   [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/recorded_ideation_kills_corner/_index|the
   recorded_ideation_kills_corner door]].

**Dependency roles.**
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
closure identity x Delta = S(w)]] from which Theorem G's exact decomposition
starts, and
[[theory/g0_cycles/L229_w92_window/_index|L229's hypotheses are imported
verbatim -- conditional on, consumed as stated hypotheses -- only by the
composition clause that reads the exclusion against a hypothetical 92-cycle
pinned to this cell]]; the fixed-cell theorem itself consumes none of them.

**How to verify.** Walk [_proof.md](_proof.md). Then run
`python3 evidence/main.py` (~5 s, standard library only): it runs
both legs (`util/theorem_g.py`, 24 checks; `util/depth2.py`, the
failing outer-box census) and exits 0 iff both pass.

**Standing.** Author-recorded repaired whole. Corollary G2 names
the necessary outer box and defines the exact predicates actually
tested: 9654 live-tested pairs and 741 nonlive-tested pairs, with no
undecided pair. The predecessor witness (28,400) is an executed
nonlive regression. The census leg exits nonzero on any mismatch;
an expected-count mutation is an executed failure probe. The
candidate-vacuity sentence uses the exact (G2) threshold s_2>=139 and
distinguishes it from the sufficient staircase value P_2=150; it
consumes only the repaired L575.
Independent adversarial audit of this restated whole is the open act;
no independent tier is asserted.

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
now points, while each folder's `_index.md` was dropped on 2026-08-05
and its `SHA256SUMS.txt`, renamed into `output/independent/` and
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

- [x] Theorem G (depth 1) proved and certified; staircase and
  coverage count re-derived by the independent pass.
- [x] Saturation passed by exact identity; falsehood control
  exhaustive at small cells, zero false kills (vacuous there: no
  integral word in range meets the first-letter hypothesis, as the
  proof records).
- [x] Independent adversarial audit returned: refuted-as-stated on
  the depth-2 exact-live-census clause
  ([_refutation.md](_refutation.md)).
- [x] REPAIR: Corollary G2 is scoped to the necessary outer box with
  liveness as an exact tested predicate; the 9654/741 census and
  (28,400) regression are exit-determining, the census leg fails on
  mutation, the Theorem-G check count is corrected to 24, and the
  candidate-fence clause distinguishes the exact threshold s_2>=139
  from the sufficient staircase value P_2=150.
- [x] The batch fresh-context verification (report of record at
  `evidence/verify/report.md`): refuted-as-stated on two
  sentences — the predecessor _refutation.md's "below 2^30"
  parenthetical (exact floor 221648310657874607 > 2^57; the needed
  < 2^58 bound survived) and the falsehood control's "both signs"
  execution claim (positive-Delta only, 953 words skipped); both
  repaired in place. Theorem G, the exact threshold 139, the
  infinite-tail enclosure, and the depth-two census survived all
  attacks; part (e)'s batch reading clears with L575's repair in the
  same batch. Keeper harness: evidence/verify/ (the reviewer's
  frozen-pin instrument; NOTE its main.py requires --repo-root and
  --out-dir explicitly).
- [x] The later batch corner re-verification returned:
  REFUTED-AS-STATED (its L574 section,
  `evidence/verify/corner_rescope_report.md`) —
  "The repaired rational floor, exact Theorem-G threshold 139,
  depth-one core, 10,395-pair depth-two census, and Corollary G2
  conditional on its exact tail inequality survived fresh independent
  derivations"; the whole-row kills were three surfaces: the
  depth-two staircase advertised without its J = 91 fence (exact
  witness J=1,335,003, s_1=5, s_2=119, s_m=P_m thereafter), two
  reproducibility notes (the theorem_g utility docstring's "both
  signs"; the first report's "34 pass rows" where the run prints 44),
  and part (e)'s L575 consumption at tier 0. The repaired staircase
  sentence carries its J = 91 fence
  with the witness in statement and proof, the docstring aligned to
  the proof's sign domain, the first report line carries a bracketed
  correction from the re-verification (frozen record, never silently
  rewritten), and the candidate-fence clause declares its L575
  conditionality — a successor tier-0 statement, not an upgrade. The
  re-verification's exhibit commands are the regression (from the
  repository root,
  `python3 wiki/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/staircase_attack.py --repo-root .`
  → REFUTATION EXHIBITED; `--controls` → CONTROL FLIPPED with the
  J=91 fence inserted).
- [ ] Nothing else: the depth-3 census (~1.1e7 certified residues) is
  feasible but buys a smaller word yield than depth 2 (clause 3's
  anticorrelation), and the honest successor question -- indexing the
  certified object by the window integer n instead of the word's low
  pattern -- is priced as
  [[research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/_index|the
  window_minimum_sweep lead]] (the decoder IS L369's census; the
  rename self-kill is recorded there).

**Next:** independently audit the restated whole. Then treat this row
as a fence exhibit, not a base to extend: any future corner word
family is checked against
[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|the repaired
L575]]'s design fence before a single certificate is computed.
