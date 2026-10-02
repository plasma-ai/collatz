---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence/verify/rereview_grade
title: Grade of the blind re-review report
desc: Grade, by a distinct grader in a fresh context, of the blind re-review report of the shift_coordinate_constant2_kill lead frozen on 2026-10-02, with the report checked as a record, every verdict re-derived, each correction accepted, downgraded or rejected with its text, and the lead's outcome. No tier is asserted.
tags: []
sources: []
created: 2026-10-02T20:05:00Z
updated: 2026-10-02T20:05:00Z
---

# Grade of the blind re-review report

***

## Subject

- **Graded report.**
  `collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence/verify/rereview.md`,
  as it stood on 2026-10-02.
- **Reviewed subject.** The lead page
  `collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/_index.md`
  and its evidence index
  `collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence/_index.md`,
  frozen on 2026-10-02 as a blind extraction kept outside the
  repository (the files `lead.md` and `evidence_index.md` in the
  subjects folder `shift_coordinate_constant2_kill` of the leads
  re-review notes), together with the evidence program
  `collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence/main.py`
  of that date.
- **Date of this grade.** 2026-10-02.

## Independence

- **Grader.** Distinct grader in a fresh context, model: Claude
  Fable 5.1; not the author of the lead, not the reviewer, and not a
  consumer of either.
- **History.** This grade is from the blind extraction of the lead page
  frozen on 2026-10-02 and kept outside the repository, and from the
  review record it grades; the earlier review records under this
  folder were not read.
- **Order of reading.** The extraction was read at proof depth and
  every arithmetic claim in it was re-derived by the grader's own
  code, and the evidence program was read and run, before the report
  was opened. The grader's checks ran in scratch outside the
  repository and are not retained; each is described below closely
  enough to re-implement.
- **Read in the tree of that date.** In full: `wiki/verification.md`,
  `wiki/evidence.md`, `wiki/research.md`, `wiki/approach_vetting.md`,
  `wiki/math_authoring.md`, the lead's `evidence/main.py`, and the
  graded report. Mathematics only: the body below the separator of
  `collatz/research/spine_potential/g2_prime_top_density_kill_l528/_index.md`.
  A path-only search of `collatz/theory/` and `collatz/research/` for
  pages linking the lead (file names only, no page text). Not opened:
  the live lead page, the file `verification_record.md` beside it,
  any other file under any `evidence/verify` folder, any sibling lead,
  door or route page, the ledger views, and the reviewer's scratch
  files.
- **Exposures.** None. No standing, review-status or tier text was
  met beyond the extraction's own words "Tier 0 (author-recorded)" and
  "No tier is asserted; the lead remains tier 0", which this grade,
  like the report, reads as the lead's self-description.
- **Ruling on the reviewer's exposures.** The report discloses six
  exposures: the skeleton of an unrelated review record under another
  lead's `evidence/verify` folder (a folder closed to the reviewer),
  and standing or tier words met on sibling lead pages, a door page,
  the frontier map and one claim statement field. By the content
  test, the exposures are immaterial: every verdict in the report is
  carried by a re-derivation from the extraction or by a leg the
  grader reproduced; the one refutation (S11) and the one checklist
  finding (S29) follow from the extraction's own sentence and from
  the evidence program; the tier words seen about this lead restate
  the extraction's own "Tier 0"; and nothing in the report could only
  have come from the exposed text. The reviewer's reading of sibling
  lead pages and the door page went beyond the owning route and
  collection pages the assignment allowed; the overreach is disclosed
  in the report and is likewise immaterial. The report stands.

## Report checks

- **Independence stated.** Yes: role, fresh context and model, with the
  allowed and actually read material listed by path and depth, the
  files not opened, the run, and the exposures.
- **Subject frozen by paths and date.** Yes: repository-relative paths
  and the date 2026-10-02; the extraction is named by its folder, not
  by a private path.
- **Coverage.** Every mathematical statement of the extraction has a
  verdict line (S1 to S31) except one: the section 5 sentence "The
  full digit-window successor is PP-COS-ESC: every reachable
  `<2^S>`-coset in a divisor of `M_pi 3^M` must hit the complement of
  the mixed-radix digit window." The grader supplies its verdict under
  S21a below. The section 4 histogram is covered (S18) but with a
  verdict the grader changes.
- **Verdict words.** "refutation-failed" and "refuted-as-stated" are
  written in full everywhere; no abbreviation appears.
- **History sentence.** Present in the Subject and independence block.
- **Identifiers.** No commit, tree or blob id and no hash; the one
  commit identity the reviewer met is described, not quoted.
- **Names.** No person, seat, session, channel or tool name; the model
  is named as the contract allows.
- **Checklist.** Every canonical failure mode and named pattern,
  including the repository's 2-adic conjugacy item, has an explicit
  verdict for the section 3 theorem.
- **Independent legs.** Five legs, structurally different from the
  filed gate, described but not retained. For a lead re-review that
  asserts no tier this is acceptable; the grader reproduced the result
  of each leg from its description (see S3, S13, S11, S20, S28 below),
  so the report's computational statements do not rest on the
  description alone.
- **Result.** The report passes as a record, with the coverage gap and
  the two verdict changes recorded below.

## Per-verdict re-derivations

Each item names the report's verdict, the grader's finding, and
agree or disagree.

- **S1 ((PT) unconditional on the grammar).** Agree. Re-derived:
  `C_{N+1} Q_{N+1}^{-1} = (3^{d_N} C_N Q_N^{-1} + 1) 2^{-e_N}` modulo
  `P_{N+1}`, so `b_{N+1} = A_N 2^{-e_N} (mod P_{N+1})`; with
  `0 < A_N < P_{N+1}` and `0 <= j_N < 2^{e_N}` the quotient
  `(A_N + j_N P_{N+1})/2^{e_N}` lies in `(0, P_{N+1})`, and `A_N = 1
  (mod 3)` keeps every representative off `0`.
- **S2 to S5 ((U0) to (U3) and the state form).** Agree. The grader's
  exact-rational leg (Python `Fraction`, five fresh 120-letter words
  from another seed, 118 hops each) confirmed `v_2(u) = v_2(A)`, the
  reading of `j` as `u mod 2^e`, `b' = -P'(u - j)/2^e`, the parity read
  as bit `e`, and the renewal `u' = (u - j)/2^e - 3^{-D''}` with no
  truncation.
- **S6, S10 (unretained development legs).** Agree that these are
  historical run reports marked unretained by the lead; the filed
  gate's figures were rerun by the grader and match the evidence
  index line for line.
- **S7 (C1).** Agree. The grader summed the series
  `sum_{k>=0} 8^{k+1} 3^{-(M+2k+2)}` to 600 terms modulo `2^1536` and
  obtained `8 3^{-M}` exactly; the congruence characterization was
  checked on 300 random even states: the iterated `kappa` equals the
  count of leading base-8 digits of `(u - 8 3^{-M})/2` in `{0,1,2,3}`
  and the next digit exceeds 3.
- **S8, S9, S12 (C2, C3, residue classes, no fixed-modulus
  automaton).** Agree; the fixed point was followed 200 self-similar
  hops, and (C3) agreed with iteration on 500 random even states. The
  reading of "no finite certificate can kill it" as "`C(M)` is nonempty
  and not a finite union of cylinders" is the natural one.
- **S11 (the repunit family is the ray `sigma_k = 1`).** Agree with
  refuted-as-stated; the correction text is amended. The grader
  derived independently that the ray `sigma_k = 1` is the state
  `b = (2 3^M/7 - 9)/3^d`, equal to the repunit limit `-1/7` only at
  `(d_N, M) = (2, 3)`, and computed `kappa` for `b = (8^m - 1)/7`,
  `m = 2..8`: the run `m - 1` holds for every `m` at the phases
  `(2, 3)`, `(2, 4)`, `(2, 5)` and `(1, 3)` (the base rays `-1/7`,
  `-1/21`, `-1/63` and `-10/63` all lie in `K`, and the truncation adds
  4 to digit `m - 1`), and fails for some `m` at every other phase
  with `M <= 9`. The reviewer's Leg D table was reproduced exactly
  (`kappa = 5` at `M = 2, 3, 4, 5`; `3` at `M = 8`; `2` at `M = 14,
  15, 17`; `1` at the other eight phases). Two points of the proposed
  correction do not survive: the phase `M = 2` with `d_N = 2` is no
  state of the grammar, since `M = D_N + d_N >= 3` there (the report's
  own S13 uses `D_N >= 1`), and "at the other phases (C3) gives the
  shorter runs" contradicts Leg D at `M = 4` and `M = 5`, where the run
  is again `m - 1`. The amended text is under Corrections.
- **S13 (the section 3 theorem).** Agree: refutation-failed. The
  grader re-derived (i) to (v) before reading the report and found the
  same single unstated step, the bound `0 < c' < 3^v`, which follows
  from pure periodicity (`-D/(8^p - 1)` with `0 <= D < 8^p` lies in
  `(-1, 0]`) or from the shift of numerators. Grader's checks: the
  group facts for `v = 1..11` (`ord(2) = 2 3^{v-1}`, `ord(8) = 2 3^{v-2}`
  for `v >= 2`, `8^{3^{v-2}} = -1`); for `v = 1..6` and every unit
  `c'`, the coset `c'<8>` lies in the lower half exactly when all
  base-8 digits of `-c'/3^v` are at most 3, and no coset does; the
  period block of `-c'/3^v` repeats the digits of `c'(8^p - 1)/3^v`
  (checked at `v = 4`, `c' = 25`, `p = 18`); a brute-force scan of
  `-c/3^M` for `M <= 7`, `c < 3^M + 50` found no stream with 60 leading
  digits in `{0,1,2,3}`; and Leg C was reproduced exactly by reading
  digits of the fraction `-(A + 8)/(2 3^M)` over one full period for
  every odd `b` coprime to 3 with `b < 3^{M-d}`, `M = 2..9`: 4,373
  states, every `kappa` finite, maxima `1, 1, 2, 8, 9, 8, 9, 9`.
- **S14 to S17 (fences).** Agree. For the twin item the grader
  confirmed `u^- = -1 - u` from `b^- = P_N - b_N`, the odd-unit
  difference `(2 - P')/P'`, and the `(1,1)` witness (`-5/9` odd, `2/9`
  even); for the survivor, `b = 1`, `d = 1` gives `A = 4`, `j = 0`,
  `b' = 1`.
- **S18 (section 4).** Agree for the mathematical clauses (the gate's
  five jump states were rerun; the depth-2 spend of exactly 1 is the
  digit shift; the unboundedness construction and the relative measure
  `2^{-k}` were re-derived). Disagree on the histogram: it is not
  merely "not a mathematical claim (unretained)". Its bins
  `226 + 58 + 32 + 27` total 343 moves against the stated 312-state
  sample, so under the natural reading (one depth-1 move per state)
  the sentence is refuted-as-stated as a report of its own sample,
  and under the only reconciling reading (the bins also count depth-2
  spends) its parenthesis is mislabeled. Reproducibility notes are
  claims; the report's closing note "No reproducibility mismatch was
  found" overlooks this one. The lead's conclusion (the `gamma <= 2`
  ledger is dead) rests only on the existence of a jump `>= +3`, which
  the filed gate reproduces, so the conclusion stands. A required
  correction is added below.
- **S19 (the traveling point and `M_pi`).** Agree, including the
  wording note: the displayed `z_pi` is the exponent-0 value. The
  grader applied one period of the pattern map, with exact rationals
  and residues read 2-adically, to `C_pi/(F 3^M)` for `(2,2,2,1)`,
  `(1,2,2,2,2)`, `(2,2,2,2,1)` and `(1,1,2,2,2,2,2,2)` and landed on
  `C_pi/(F 3^{M+Delta})` each time.
- **S20 (the witness and the earlier cancellations).** Agree. Own
  forward recurrence: `C_pi = 49350364`, `F = 588665 = 5 7 11^2 139`,
  `gcd = 7`, `7050052/84095`; enumerating by length then
  lexicographically, `(1,2,1,2)` (`C = 4012`, `F = -295`, `gcd = 59`)
  is the first nonconstant cancellation, `(1,1,2,2,2)` (`C = 48188`,
  `F = -1631`, `gcd = 7`) the first primitive one, and both are
  subcritical.
- **S21 (the single `<3>`-coset).** Agree, including the wording note.
  The grader found independently that the literal reading (the
  numerator `C_pi/G` of `z_pi` lies in `(C_pi/(2G))<3>`) requires `2`
  in `<3>` modulo `M_pi`, which fails for `M_pi = 84095` and `3299`
  (`2` is not in `<3>` modulo 11, nor modulo 3299), and that the
  rotations of a pattern do not share one coset; the digit-variable
  reading holds: for 200 random even `A` per pattern,
  `n' = (A F + C_pi)/2` has `gcd(n', F) = G` and
  `n'/G = C_pi/(2G) (mod M_pi)`.
- **S21a (the PP-COS-ESC sentence; no verdict in the report).**
  Grader's verdict: refutation-failed as a formulation. The sentence
  states the successor's obligation, not a result: for a pattern `pi`
  the digit variable's tail numerators run over a `<2^S>`-coset
  modulo a divisor of `M_pi 3^M`, and sustainment is the digit window
  on that coset, so "every reachable coset hits the complement" is
  exactly the sufficient condition that generalizes steps (iv) and (v)
  of section 3. The sentence claims nothing about its truth.
- **S22, S23 (the `(2,2,2,1)` instance; `(1,2,2,2,2)` not
  pattern-uniform).** Agree. Grader: `C = 7256`, `gcd(7256, 139) = 1`,
  `ord_139(2^11) = 138`, `-1` in `<2^11>` modulo `139 3^M` for
  `M = 0..6`; `3299` prime by trial division, `C = 105124` coprime to
  it, `ord_3299(2^14) = 1649` odd, `-1` absent.
- **S24 (description of the successor sibling).** Agree that the
  sentence describes another page and is not this lead's claim. The
  grader did not open the sibling; the count of 2,508 primitive
  supercritical words of lengths 2 to 14 (by length: 0, 0, 4, 5, 6,
  28, 32, 45, 50, 231, 288, 377, 1442) was reproduced independently,
  and the reviewer's statement of the sibling's gate scope is taken as
  the reviewer's reading.
- **S25 (the restricted traveling-phase parity fact).** Agree with
  refutation-failed; the "required insertion" is downgraded. Before
  reading the report the grader derived from the page alone that the
  least canonical representative is `b_D = (t 3^D - 26281)/3299` with
  `t = [26281 3^{-D}]_{3299}` once `3^D > 26281`, confirmed
  `-26281/3299` as the depth-1-phase traveling point of the pattern
  (`C_pi/4` for `(1,2,2,2,2)`; equivalently `(-C/F - 1)/3` for the
  rotation `(2,2,2,2,1)` with `C = 75544`), `ord_3299(3) = 1649`,
  `t = 2187` on the class `D = 2 (mod 1649)`, even `b_D` at
  `D = 1651, 3300, 4949, ...`, and the small-`D` guard (`t = 5486`,
  `b_2 = 7`, unreduced quotient `-2`). The lead's small-`D` sentence
  already exhibits the dictionary; spelling it out is an improvement,
  not a repair.
- **S26, S27 (the identity; the whole-pattern route is dead).** Agree;
  the identity was checked with exact rationals on sampled `(M, A)`.
- **S28 (the census count).** Agree. Own enumeration: 143,135
  primitive supercritical words of lengths 1 to 21 counting rotations
  as distinct (lengths 15 to 21: 1935, 2480, 3213, 12564, 16663,
  21640, 82131; 7,240 up to rotation); the per-slice finding is an
  unretained computation.
- **S29 (the evidence program; bare `assert`).** Agree. The grader's
  rerun printed the eight quoted lines and exited 0 in the default
  mode and under `python -O`; under `-O` every check is stripped. The
  T leg's completeness (the cosets of 1, 2, 4 are all three cosets of
  `<8>`, since 2 and 4 are not cubes modulo `3^v`) was confirmed for
  `v = 2..9`.
- **S30, S31.** Agree. The grader's interpreter was Python 3.13 and
  reproduced the output.

## Corrections accepted and rejected

### Required corrections accepted

- **Section 2, paragraph "Consequences the corpus already observed",
  first sentence** (the report's first required correction, text
  amended). Replace "the repunit family `b ≡ (8^m-1)/7` of the
  all_odd_archimedean_budget lead's failed-approach record is the ray
  `σ_k = 1` of `C(M)` (the run-length law `run = m-1` is (C3)
  evaluated on that ray)" with: "the repunit family `b ≡ (8^m-1)/7` of
  the all_odd_archimedean_budget lead's failed-approach record lies,
  at `d_N = 2` and conductor phase `M = 3`, on the ray `σ_k = 1` of
  `C(M)`: its 2-adic limit `b = -1/7` is exactly that ray's state, and
  truncating at `m` digits changes digit `m-1` of `y/2` from 1 to 5,
  so (C3) gives the run `m-1`; the identification is phase-dependent
  (the same run recurs along other rays of `C(M)` at
  `(d_N, M) = (2, 4)`, `(2, 5)` and `(1, 3)`, and at other phases the
  run law need not hold)". Reason for the amendment: see S11.
- **Section 4, first sentence** (grader's addition). Replace "on the
  measured ledger (development records not retained in this tree), a
  depth-1 move jumps κ by up to **+9** in a 312-state sample
  (histogram mass: Δκ ≤ 0: 226, +1: 58, +2: 32, ≥+3: 27), and the jump
  size is structurally unbounded" with: "on the measured ledger
  (development records not retained in this tree), a depth-1 move
  jumps κ by up to **+9** in a development sample whose recorded
  histogram (Δκ ≤ 0: 226, +1: 58, +2: 32, ≥+3: 27) totals 343 moves
  against its stated 312 states, a discrepancy the unretained records
  cannot resolve; the load-bearing datum, a depth-1 jump ≥ +3, is
  reproduced by the filed gate on 5 of its word's 144 odd orbit
  states; and the jump size is structurally unbounded". Reason: see
  S18.
- **Evidence index, last paragraph; the lead's "Evidence" section; the
  evidence index `desc`** (the report's third required correction,
  extended to the `desc`). In the evidence index replace "Exit code 0.
  No third-party dependency (stdlib only, Python 3.13)." with: "Exit
  code 0 in the default interpreter mode. Every check is a bare
  `assert`, so a run under `python -O` prints the same lines and exits
  0 with no check performed; the program does not meet the evidence
  contract's nonzero-exit requirement under `python -O` until its
  checks move to the shared `tools.Checker`. No third-party dependency
  (stdlib only, Python 3.13)." In the lead's Evidence section replace
  "Exit 0 = green. Standard library, integers only." with: "Exit 0 =
  green in the default interpreter mode only: the checks are bare
  `assert`s, which `python -O` strips (see the evidence index).
  Standard library, integers only." In the evidence index `desc`
  replace "exit 0 = green." with "exit 0 = green in the default
  interpreter mode." (the generated link row on the lead page follows
  the `desc`). The repair of `main.py` itself is a maintainer's change
  outside this grade.

### Required correction downgraded to suggested

- **Section 6, first paragraph, the sentence beginning "on that
  class"** (the report's second required correction). Downgraded:
  the sentence is correct and checkable from the page (S25). As a
  suggestion, insert the reviewer's text: replace "on that class
  `[26281·3^{−D}]_{3299} = 2187` — odd, as is `26281` — so the least
  canonical representative of the traveling point is EVEN, infinitely
  often along that slice" with "the least canonical representative at
  exponent `D` is the integer `b_D` in `(0, 3^D)` with
  `3299 b_D ≡ −26281 (mod 3^D)`, that is `b_D = (t 3^D − 26281)/3299`
  with `t = [26281·3^{−D}]_{3299}` once `3^D > 26281`; on that class
  `t = 2187`, odd, as is `26281`, so `b_D` is EVEN, infinitely often
  along that slice".

### Suggested corrections accepted (as suggested)

- **Section 5, first paragraph.** After "the sustaining constant is the
  traveling point `z_π = C_π/(3^Δ - 2^S)`" add "at conductor exponent
  0; at exponent `M` it is `u*_π(M) = 3^{-M} z_π`, as section 6 writes
  it".
- **Section 5, sentence "The reduced numerator moreover lies ...".**
  Begin it "The reduced numerator of the digit variable
  `(u − u*_π(M))/2 = −(A(3^Δ − 2^S) + C_π)/(2(3^Δ − 2^S)·3^M)` moreover
  lies ...".
- **Section 5, parenthesis "earlier cancellations".** Add "(both
  subcritical)" after `gcd = 7`.
- **Section 5, last sentence.** Replace "killing every supercritical
  pattern of period ≤ 14" with "with an author-recorded exact sweep
  reporting zero survivors among the 2,508 primitive supercritical
  patterns of periods 2 to 14". The reviewer's parenthesis about the
  sibling's committed gate is dropped from the landed text because
  the grader's read set did not include the sibling; the maintainer
  may restore it after checking the sibling's own words.
- **Section 3, step (ii).** After "`0 < c' < 3^v`" add "(each digit
  shift sends the numerator `c` to `(c + d_0 3^M)/8`, which stays in
  `(0, 3^M)`; equivalently, the block `D` of a purely periodic stream
  satisfies `0 ≤ D < 8^p`)".
- **Section 4.** Write "relative Haar measure `2^{-k}` among even
  states" for "measure `2^{-k}`".

### Suggested corrections rejected

- **Section 3, step (i), tightening `0 < A < 3^M + 1` to
  `0 < A ≤ 3^M − 2`.** Rejected. The lead's bound is true, and no step
  consumes the tighter one: with `A ≤ 3^M − 1` even, `c = A/2 + 4 ≤
  (3^M + 7)/2 < 3^M` for every `M ≥ 2`, and the bound `0 < c' < 3^v`
  also follows from pure periodicity with no bound on `c` at all. The
  suggestion's stated reason ("what (ii) needs") does not hold.
- **Evidence index, "Python 3.13" to "Python 3.13 or later".**
  Rejected. The recorded version is the one the output was produced
  and reproduced with (this grade's rerun used Python 3.13); "or
  later" asserts compatibility with versions nobody ran.

## Outcome

- **Review status.** After the accepted corrections land, every
  statement the route rests on is refutation-failed or an explicitly
  stated premise: the section 3 theorem and its inputs (U0) to (U3),
  (C1) to (C3) are refutation-failed; its only consumed result, (PT),
  is a standing hypothesis the lead states in full and the review
  re-derived from the conventions; the classical primitive-root fact
  is proved for every `v`. The refuted sentences (the section 2
  repunit remark and the section 4 histogram figures) are consequence
  and reporting remarks off the route's spine, and their corrections
  are above. Sections 4 to 6 present the (H)-continuation as dead or
  open, which it is. Outcome: review_status `reviewed` once the three
  required corrections are landed as written; until then
  `needs_update`, since this grade asks for changes.
- **Research state.** `closed`, outcome `resolved`. The lead's named
  objective, the kill of eventually-constant-depth-2 all-odd tails on
  the grammar, is reached by the section 3 theorem; the capital ledger
  toward (H) is recorded dead with its brick; the whole-pattern
  phase-parity route is recorded dead with its reopening condition;
  the periodic-pattern bridge is corrected to `M_π` and its
  continuation is handed to the sibling general_orbit_cardinality_criterion
  lead. The body names no bounded next investigation for this page,
  so neither `ready` nor `blocked` nor `deferred` fits.
- **Tier bearing.** None. No page under `collatz/theory/` links this
  lead, so no tier-1 or tier-2 theory claim relies on either refuted
  sentence; the pages that link it are research pages (the leads
  index, two doors, three routes and the sibling lead).
- **No tier is asserted** by this grade; the lead remains
  author-recorded.
