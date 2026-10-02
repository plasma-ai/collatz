---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/rereview_grade
desc: |
  Grade of the blind re-review of the ladder_step_closure lead frozen on
  2026-10-02, by a distinct grader in a fresh context. All thirty-two
  verdicts re-derived and agreed; the report passes as a record; the six
  required corrections accepted (two with amended wording) and the eight
  suggested ones kept as suggested; the exposure in the extraction ruled
  immaterial. Outcome: review_status reviewed once the corrections land,
  research_state ready, no tier-bearing consequence. No tier moved.
tags: []
sources: []
created: 2026-10-02T20:18:00Z
updated: 2026-10-02T20:18:00Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/rereview_grade

***

**Grade: pass.** The review record `rereview.md` in this folder meets the
record contract for a lead re-review, every one of its thirty-two verdicts
re-derives, and its six required corrections are accepted, two with the exact
wording amended below. No tier is asserted or moved; a lead carries none.

## Subject

- **Graded record.** The review record
  `collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/verify/rereview.md` as
  it stood on 2026-10-02.
- **Reviewed lead.** The lead page
  `collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/_index.md` and
  its evidence index
  `collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/evidence/_index.md`, both
  frozen on 2026-10-02 and read through the same blind extraction the review
  used: two files kept outside the repository, the lead body with its lead
  metadata removed and the evidence index with its review-report sentences
  cut. With them, the lead's evidence under that `evidence/` folder outside
  `verify/`: `main.py`, `phase_orders.py`, `prune_census.py`,
  `transport_shift.py` and `prune_census.json`.
- **Role.** Distinct grader in a fresh context; model: Claude Fable 5.1. The
  grader had no part in the lead's authorship, its evidence or the review.

## Independence

- **History.** This grade is from the blind extraction of the lead page
  frozen on 2026-10-02 and kept outside the repository, and from the review
  record it grades; the earlier review records under this folder were not
  read.
- **Read.** The extraction, both files, in full at proof depth before the
  review record; the five evidence files above in full; the review record in
  full. Theory cards at statement and proof depth only, with their status and
  tier lines filtered out unread: L337's statement field, the N1 and N2
  sections of its proof page and its index headings; L545's statement field;
  L568's statement field. The body of the collection page
  `collatz/research/g2_divergence/coset_minimum_reduction_l568/_index.md` (its
  three lines after the separator). Under L568's evidence, lines 60 to 230
  of `evidence/windowed_table_independent/convention_audit.py`, to see what
  it reads from the lead page. Guidance in full: `wiki/verification.md`,
  `wiki/research.md`, `wiki/approach_vetting.md`, `wiki/math_authoring.md`;
  `wiki/evidence.md` at "Mathematical review", "Living verification
  records", "Reading coverage and dependency changes", "Unpublished
  repository research" and its Collatz-specific section.
- **Not opened.** The other files of this `verify/` folder (an index, a
  README, a report and three `stepcl_*.py` programs, seen by name only); any
  other `evidence/verify/` content; sibling lead, route and door pages; the
  generated claim views; the live lead page and its live evidence index.
- **Programs run.** `main.py` with its output directory outside the
  repository (exit 0, about eleven seconds, 19 `ok` lines, three legs
  aggregated); the three standalone commands of the evidence index verbatim
  from the evidence directory (exit 0; the census in about seven seconds,
  the transport leg in about four, the phase leg well under one). The
  regenerated census equals the committed `prune_census.json` apart from the
  trailing newline the committed copy carries. The grader's own
  re-derivations, 81 exact-arithmetic checks summarized by verdict below, are
  scratch work outside the repository, this page being the grade's only
  write; every figure they establish is stated here with its inputs so it can
  be recomputed. Factoring used the `sympy` package of the repository
  environment beside the grader's own Miller-Rabin and Pollard-rho code;
  primality of every factor below 2^81 is deterministic, and the one 160-bit
  factor, at D(233,147), is a strong probable prime under 61 bases and the
  Baillie-PSW test.
- **Exposures.** (1) The extraction `lead.md` carries the standing text the
  review also discloses: a status word and an author-recorded label in its
  opening line, a three-paragraph passage reporting an earlier adversarial
  cycle (components that "survived attack", claims that "fell", the page
  "records one independent adversarial cycle"), a parenthetical on L337's
  standing, and tier words in its `desc`, "Package boundary", "Evidence
  scope" and "Stride-increment collapse" paragraphs; `evidence_index.md`
  carries one tier word about the external sibling route. All were skipped
  as text; the materiality ruling is below. (2) The frontmatter key listings
  of L337, L545 and L568 showed that `status:` and `tier:` keys exist (their
  lines were filtered out unread); L545's statement field itself carries the
  phrase "quoted at author-recorded standing". (3) A search for theory-side
  mentions of the lead returned two lines of L337's index from its Roadmap
  section (a "Proved:" checkbox line and a "load-bearing clauses" line) and
  three line fragments of a file under L571's `evidence/verify/assets/`
  (that the lead "supplies terminology" and that something "leans on the
  page's cited `ladder_step_closure` identity"); neither file was opened at
  those places. (4) The lead folder's listing showed the file names of this
  `verify/` folder. (5) The review record's own `desc` and verdicts, which
  are this grade's subject. (6) After this page was written, a read-only
  lint pass filtered to this page's name showed the index row the next
  `wiki update` will generate for it and two lint notes about another lead's
  grade record (a long `desc`, a wrapped hyphen), and a status listing
  showed file names under other leads; no content of those files was read.
- **Materiality ruling on the review's exposure (1).** Immaterial, by the
  content test. Nothing in the review record could only have come from the
  earlier-cycle passage: that passage names components without a number,
  witness or argument, while every verdict in the record carries its own
  derivation with specific witnesses (factored conductors, orders, residues,
  counts) the passage does not contain. The direction of the attacks did not
  follow it: the record's six refutations concern sentences the passage does
  not name (a count clause in the `desc`, the mode-word sentence, the
  further-failing-turn count, two corroboration figures and a citation), and
  its refutation-failed verdicts, which coincide with the passage's
  "survived" list, are each re-derived independently here. The preparer's
  cut should have removed that passage; the defect is in the extraction, not
  in the review, and the review's description of the cut ("review-report
  sentences removed") is inexact for that reason. The review's exposures (2)
  to (6) are key names, a heading name, tier words about other claims,
  another record's `desc`, file names and a one-line `desc` seen after the
  record was written; none carries content about this lead's mathematics.

## Report checks

- **Independence stated.** Yes: role and model, separation from authorship,
  the material allowed and actually read, what was not opened, and the
  exposures, disclosed with a request for the grader's ruling.
- **Subject frozen by paths and date.** Yes: the two repository-relative
  `_index.md` paths and the date 2026-10-02; the extraction named by its
  derivation and kept outside the repository with no private path given; the
  evidence files named one by one.
- **Coverage.** Every mathematical statement of the extraction has a verdict:
  the opening paragraph (S1 to S4), the in-tree law (S5), the closure check
  (S6), the 3-index condition (S7), the fan closed form, criterion and
  in-corpus consequence (S8 to S10), the mode-word paragraph (S11 to S13),
  (PROJ) (S14), (C1) to (C3) with the `desc` clause (S15 to S19), (BETA-CL)
  with its three figures and its citation (S20 to S23), the transport shift
  with its corroboration figures, its every-rung sentence and its corollary
  (S24 to S26), the scoping paragraphs (S27), the checks paragraph and the
  evidence index (S28), the phase certificates (S29), the stride collapse
  (S30), the bricks (S31) and the (PRUNE) spot checks (S32). The evidence
  index's 228 + 228 cross-check figure is covered by the rerun under S28
  rather than re-derived, the right check for a reproducibility note about
  an external route's formulas.
- **Verdict words.** Written in full throughout: refutation-failed (25
  times), refuted-as-stated (6), proof defective; statement unresolved (2);
  no abbreviation anywhere. The `desc` summarizes with "survive" and "fall"
  and carries no verdict word, which is acceptable for a summary line.
- **History sentence.** Present: "This record is from a blind extraction of
  the lead page frozen on 2026-10-02 and kept outside the repository; the
  earlier review records under this folder were not read."
- **Identifiers and names.** No commit, tree or blob id and no hash (no
  hex-like token in the file; "commit" occurs only as "committed" program
  text and in the disclosure that another record's `desc` carried a pinned
  commit identifier, without its value). No person, seat, session, channel,
  harness or private path; the model is named as the contract allows; the
  `sympy` package is a mathematical dependency, not a harness.
- **Page mechanics.** Frontmatter with name, desc, tags, sources, created and
  updated; the `***` after the frontmatter; one H1 carrying the page name;
  identifiable sections; a trailing newline.
- **Contract parts and limits.** Subject block, independence section,
  restatements (each verdict restates its sentence), weakest steps and the
  strongest attack (the Notes), dependencies (part (e): no claim row consumed
  as a premise, which the grader confirms). The record gives no item-by-item
  verdict against the canonical failure-mode list, and its independent
  computations are not retained as code (scratch only, inputs stated). For a
  lead re-review that confers no tier these are stated limits, not defects;
  they would bar reuse of this record as a tier-1 warrant, which it does not
  claim.

## Re-derivations by verdict

Labels are the review's. "Agree" means the grader re-derived the verdict from
the extraction and the evidence files and reached the same one.

- **S1 to S3.** Agree, refutation-failed. The identity is the expansion
  2^a (2^A' - 3^K') + 3^K' (2^a - 3^c) = 2^(A' + a) - 3^(K' + c), checked at
  the eight pairs; the e' sequence is +1, -1, -139, +13, -7153, -7153, -7153,
  e(65,41), with -139 = e(11,7), and the step (65,41) first appears at
  (149,94). The gcd riders hold at the eight pairs and are automatic under
  unimodularity: a common odd prime of 2^A - 3^K and 2^R - 3^S divides
  2^(AS - KR) - 1 = 2^(+-1) - 1; checked on 2000 random unimodular pairs.
- **S4, S27.** Agree, not mathematical claims. The sibling-page statements in
  S27 lie outside this grade's read set as well and remain unchecked.
- **S5.** Agree, refutation-failed. L337's statement gives (N1)
  D(uv) = 3^|v| D(u) + 2^(E_u) D(v) for all words, proved on its proof page
  by direct expansion; N5 opens with consecutive-determinant coprimality; N6
  states gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) at the slope determinant. The
  lead's paraphrase is faithful.
- **S6.** Agree, refutation-failed. D(46,29) = 1738366812781,
  x = -2^19 3^(-17) and 2^26849092839 = x (mod D). D(65,41) =
  420491770248316829 = 19 · 29 · 17021 · 44835377399, all prime;
  x = 374237426643346734 = -2^19 3^(-29) (mod D); ord_P(2) = 22417688699 at
  P = 44835377399 and x^(ord_P(2)) = -1 (mod P), so x is outside <2>;
  2^1926357457633994 = -x (mod D). At (149,94), u = r = (65,41) and x = 1.
- **S7.** Agree, refutation-failed. D(84,53) = 11 · 467 · 11979433 ·
  657030219467 gives I = 32. D(149,94) = 7^3 · 30809 · 1765553 ·
  1009273943 · 353617911534038093791, all prime by deterministic
  Miller-Rabin and confirmed by `sympy`; I = 1920 and gcd(94, 1920) = 2;
  ord_343(2) = 147 and 3^147 = -1 (mod 343), so q = 2 exactly and 9 lies in
  <2> by that deduction, with no discrete log.
- **S8, S9.** Agree, refutation-failed. Beyond the algebra, the closed form
  and the criterion were checked on an exhaustive family of 74294 small
  unimodular triples (A below 56, K below 36, both determinant signs, n from
  -4 to 5; 26748 turns, 47546 straights): the twist equals 2^(nA) or
  -2^a 3^(-S) at every cell, and at every turn with D <= 5000 direct signed
  membership equals "q = 1, or q = 2 with 3H = -H".
- **S10.** Agree: (K, I) = (5, 1), (29, 48), (41, 112) from the factored
  conductors 13, 39409 · 44110909 and D(65,41); each gcd is 1, so q = 1.
- **S11.** Agree, refutation-failed. (i) to (iii) hold at every path step to
  depth 58, with (ii) checked against the bracket endpoints; the direction
  run lengths from (3,2) are 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1 and so on,
  and each run of length a yields a - 1 turns and one straight.
- **S12.** Agree, refuted-as-stated for the recorded ladder. The recorded
  spine's mode word differs from the path's at exactly one rung,
  v = (19,12): straight on the recorded spine (u = r = (8,5)), turn on the
  path (det((19,12),(11,7)) = 1 against det((19,12),(8,5)) = -1). It agrees
  at (5,3), at (8,5) and from (27,17) on.
- **S13.** Agree: 10 turns and 6 straights at depth 19, 21 and 6 at depth
  30, the straights at v = (19,12), (27,17), (84,53), (149,94), (569,359)
  and (1539,971).
- **S14.** Agree, refutation-failed; the divisor sweep repeated to D below
  1500, and q_D equals the lcm of the local q wherever the local orders of 2
  are pairwise coprime.
- **S15.** Agree, refutation-failed. Each of the nine displayed divisors
  divides its conductor, is a prime or 31^2, and has the displayed q by
  enumeration and by the exponent test; the bit lengths are 310 and 125725;
  all seven conductors are rungs of the regenerated spine.
- **S16.** Agree, refuted-as-stated. The step at v = (25781,16266) is a
  straight with u = r = (24727,15601) and x = 1, so signed closure holds
  there; six of the seven C1 conductors sit at turns. The parenthetical
  "(q <= 2)" names a necessary condition, not closure.
- **S17.** Agree, refutation-failed: a genuine turn with u + r = v;
  x = 886 (mod 2593), |<2>| = 81, neither 886 nor 1707 in <2>; at 6791,
  |<2>| = 679 and both signs of x lie outside it.
- **S18.** Agree, refutation-failed and settled. D(233,147) = 5 · 73984847 ·
  175717536307 · 1541724869331146741457189065587760714621213897909;
  v_3(I) = 1 and v_7(I) = 0 by residue tests alone, so q divides
  gcd(147, I) = 3 and the 3-Sylow subgroup of the quotient is Z/3; the full
  I = 8112 = 2^4 · 3 · 13^2 also recomputes. Only p = 175717536307 has
  3 | p - 1, and 2^((p-1)/3) = 3^((p-1)/3) = 1 (mod p), so every cubic
  character trivial at 2 is trivial at 3 and q = 1: the turn closes, with x
  in -<2>. The character test was checked against enumeration on 282 small
  composite conductors with v_l(I) = 1 and on the review's two controls
  (q = 3 at 601 · 173 and at 43 · 5953). (233,147) is the first turn past
  (149,94) and (317,200) the second.
- **S19.** Agree, refuted-as-stated as a count. Applying the lead's own
  criterion to the lead's own census divisors, the twist at every census
  turn row was reduced modulo each divisor and tested against +-<2>_m
  directly; the result agrees with the rule "q_m > 2, or q_m = 2 with b0
  different from 1" at every row and certifies exactly ten failing turns to
  depth 46: (317,200) through 2593, (3647,2301) through 601, (6809,4296)
  through 31, (13133,8286) through 8719, (22619,14271) through 43 and
  (125743,79335) through 42937, each with q_m > 2; and (485,306) through
  929, (2593,1636) through 39737, (4701,2966) through 17 and (21565,13606)
  through 17, each with q_m = 2 and -H different from 3H. The witness at
  (485,306) recomputes as stated (ord_929(2) = 464, -1 in <2>, 3 outside,
  x outside +-<2>). Of the 32 eligible turns to depth 46, four close ((8,5),
  (46,29), (65,41) and (233,147)) and eighteen are undetermined by the
  census divisors. The lead's "five" is the number of C1 turns other than
  (317,200); read as the count of failing turns the filed computation
  establishes, which is how a reader takes it, it undercounts by four.
- **S20.** Agree, refutation-failed; also checked on 2921 small cells.
- **S21.** Agree, refuted-as-stated. The committed loop, executed with
  counters, visits 1107 cells, 691 by the straight formula and 416 by the
  turn formula; no evidence program carries 1998, 1168 or 830.
- **S22.** Agree, proof defective; statement unresolved as a reproducibility
  note. No evidence program carries the figure 1296 or a loop producing it;
  the membership itself follows from (BETA-CL).
- **S23.** Agree, refuted-as-stated as a characterization. L545's clause (c)
  measures the pointwise gap of the 3-adic kernel aggregate from five
  directions (polynomial Fourier supremum decay, the moment barrier, the
  tail against the proved exponent, one-shot extremes, the completion route),
  declares the Fourier, moment and completion detours quantitatively closed
  for pointwise minima, and names L568's coset-segment family as the
  residual; L568's statement is the coset dictionary, the sieve lemma and a
  conditional reduction, with no Fourier clause. Neither states anything
  about character sums over discrete-log positions.
- **S24, S26.** Agree, refutation-failed. The two rows re-derive from
  x^(-1) = -2^(-a) 3^S at a turn and x^(-1) = 2^(-nA) on a straight, with
  3^(-K) = 2^(-A); they held at every cell of the exhaustive family above at
  sigma = +-1 and beta from -3 to 3, a route disjoint from both the mediant
  spine and the review's random triples. The parity corollary follows.
- **S25, S28.** Agree, refutation-failed. The reruns print 10/6 modes, 96
  cells and 3637 bits; 27 steps, 702 cells, 15230 bits and controls at
  27/27, 20/20 and 27/27; 38 census rows, 14 with some q_m > 1, 21 empty
  swap lanes and the six witness rows; the snapshot equals the regenerated
  census up to the trailing newline; the phase leg runs well under ten
  seconds.
- **S29.** Agree, refutation-failed. The seven conductors factor as
  displayed by independent factoring, the orders of 2 recompute from the
  factored totients, every phase is canonical and realizes the base up to
  the displayed sign, and exhaustive discrete logs at D = 5, 13, 7153 and
  5077565 return exactly the phases 3, 11, 1686 and 1001113 with signs
  +, +, -, +.
- **S30.** Agree, refutation-failed. The premise gcd(K, phi(D)) = 1 holds at
  (5,3), (8,5), (27,17), (46,29), (65,41) and (84,53) and fails at (19,12)
  (gcd 4) and (149,94) (gcd 2); the (1,2,7) witness checks; the bijection
  step was also spot-checked on all odd D below 2000 and K below 30.
- **S31, S32.** Agree, refutation-failed. The arithmetic of both bricks
  checks. For (PRUNE): q = 1 with -H outside <3H> at 23; q = 2 at 7, 49,
  343 and 30809 with b0 = 1, 1, 1, 0, so the swap lane is empty and the
  plus-lane is b = 0 mod 2; at (317,200), q = 8 at 2593 with b0 = 4 and
  q = 5 at 6791 with no b0, so the plus-lane is b = 0 mod 40 and the swap
  lane is empty; q = 1 and b0 = 0 at 5 and at 11, 467 and 5137, so the
  ground-truth leg cannot fail on b, as the review says.

No verdict changes. The grader's premise reading agrees with the review's
Premises section.

## Corrections

Required corrections of the review, each with the text to land.

- **Accepted, amended.** Frontmatter `desc`: the clause "signed closure
  (q <= 2) is refuted at seven deep conductors," becomes "signed closure
  fails at ten certified turns past (149,94) (six through a divisor with
  q > 2, four through the q = 2 branch),". The amendment replaces the
  review's "deep" with the exact scope; the `desc` stays under 500
  characters.
- **Accepted as written.** Mode-word paragraph, the sentence beginning "So
  the ladder's turn/straight word" becomes: "So the Stern-Brocot path's
  turn/straight word is the continued fraction of `log_2 3` read as run
  lengths, and the mode at any depth of that path is read off the partial
  quotients with no search and no census; the recorded spine, which omits
  `(11,7)`, agrees with the path from `(27,17)` on but differs at `(19,12)`,
  where the skip makes the step `(19,12) -> (27,17)` a straight
  (`u = r = (8,5)`) while the path's mode there is a turn."
- **Accepted, amended.** (C3), the sentence "under that reconstruction the
  failing turn is the second turn past (149,94) and the first that fails,
  with five further failing spine turns." becomes: "under that
  reconstruction the failing turn is the second turn past (149,94) and the
  first that fails — the first turn, at (233,147), closes (q = 1, settled by
  a cubic-character test on the factored conductor in the re-review record
  `evidence/verify/rereview.md`) — and the census divisors certify nine
  further failing spine turns to depth 46: (3647,2301), (6809,4296),
  (13133,8286), (22619,14271), (125743,79335) by q_m > 2 and (485,306),
  (2593,1636), (4701,2966), (21565,13606) by the q_m = 2 branch of the
  criterion." The amendment names the record by path.
- **Accepted as written.** (BETA-CL) paragraph, "Verified on 1998 generic
  fan cells (1168 straight, 830 turns) and on the spine." becomes
  "Corroborated on the 1107 generic fan cells (691 straight, 416 turns) that
  the bounded loop in `main.py` visits, and on the spine."
- **Accepted as written.** (BETA-CL) paragraph, "that reading was tested and
  is false (all 1296 transported bases at the failing turn stay inside the
  predecessor's signed family)." becomes "that reading is false: by the
  closed form every transported base at the failing turn stays inside the
  predecessor's signed <2,3>-family."
- **Accepted as written.** (BETA-CL) paragraph, "its Fourier fence rides
  with it (character-sum equidistribution of the dlogs is ruled out at
  L545(c)/L568)." becomes "its Fourier fence rides with it (L545(c) prices
  the Fourier, moment and completion detours of the kernel aggregate as
  closed for pointwise minima and names L568's coset-segment family as the
  residual; no card records a result on character sums over the dlog
  positions themselves)."

Suggested corrections: all eight stay suggested; none is promoted and none
is rejected.

- The (C1) note that (25781,16266) is a straight step: a clarification; the
  C1 sentence is true as a fact about the conductor.
- The bare `assert` statements in `main.py` (step identity, gcd riders, the
  `canon()` guard): a real `python -O` trap, but the lead's checks paragraph
  does not count the step identity among its 19 named checks, so no
  reproducibility sentence is false.
- The ground-truth leg of `prune_census.py`: it can fail only through an
  empty swap lane; renaming or dropping it is housekeeping.
- Control 2 of `transport_shift.py` on an empty set of rung-skipping triples:
  the aggregate's control count already catches the case.
- The note that both gcd hypotheses follow from unimodularity: correct (S2)
  and useful.
- The closure-certifying complement of (PROJ): correct as the review states
  it when the l-Sylow subgroup of (Z/D)^*/<2> has exponent l (so when
  v_l(I) = 1, as at (233,147)); when that subgroup has a larger exponent the
  characters of order l detect only that 3<2> is not an l-th power, which is
  weaker. Record it with that qualification.
- The trailing newline in the census writer and the `main.py` docstring:
  mechanical.

No correction is rejected and the grader adds none. For later extractions,
the preparer's cut should remove the earlier-cycle passage from the lead
body.

## Outcome

- **review_status: reviewed**, once the six accepted corrections land
  exactly as written above and the lead body names the review record and
  this grade by path. After those corrections every statement the route
  rests on is refutation-failed (the step identity and riders, the fan
  closed form and criterion, (PROJ), the C1 and C2 refutations of signed
  closure, (BETA-CL), the closed-form transport shift and the phase
  certificates) or an explicitly stated unproved premise (the stride
  collapse's gcd(K, phi(D)) = 1, the Stern-Brocot reconstruction past
  (149,94), and the open route obligations (1), (4) and (5)). Until the
  corrections land the page reads needs_update, since this grade asks for a
  change. This page's link row in the `verify/` index is generated by
  `wiki update` at integration; the grader wrote only this page.
- **research_state: ready.** The question the lead set out to settle is
  settled: signed closure is false at the <2> level (C1, C2, and now ten
  certified turns) and automatic at the <2,3> level (BETA-CL), and the
  transport shift is in closed form at every eligible step. The bounded next
  investigation has its inputs on the page: route obligation (4), the
  orientation attachment, reduced to a parity count plus one anchor-side bit
  from L568's BOTH SIGNS clause. A second bounded item is the eighteen
  undetermined turns to depth 46, decidable by the S18 character test at any
  turn whose conductor can be factored. The lead is not closed, since the
  page keeps obligations (4) and (5) open, and not blocked, since (4) lacks
  no stated prerequisite; the route's remaining load, DL-POSITION, is the
  sibling lead's obstruction, not this lead's.
- **closed_outcome: none.**
- **tier_bearing: none.** The refuted sentences are the `desc` count clause,
  the mode-word sentence, the further-failing-turn count, two corroboration
  figures and a citation characterization. The theory-side mentions of the
  lead are: L337's index, which names the lead in body prose as an instance
  of N1 (the lead consumes L337, not the reverse); L568's evidence program
  `convention_audit.py`, which reads the lead page from a frozen artifact
  root but pins no text from it; and a closed asset under L571's
  `evidence/verify/`, whose search fragments speak of terminology and of the
  step identity (S1, refutation-failed), while L571's own statement and
  proof pages do not name the lead. No claim's statement or proof relies on
  a refuted statement, so no tier-1 or tier-2 claim does.
