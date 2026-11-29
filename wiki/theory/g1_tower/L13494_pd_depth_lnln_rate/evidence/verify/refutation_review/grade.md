---
name: theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/grade
title: "Grade: refutation review of L13494"
desc: |
  Grade of the refutation-charge review of L13494, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the proof and of the fallback with the
  library's definitions page that the reviewer did not have, reruns of
  the frozen evidence and the reviewer's programs, checks by a third
  route, and ten corrections word for word, one of them a condition of
  the grade. Grade pass; accepted verdict refutation-failed; tier 1
  asserted as of 2026-11-29, as a theorem conditional on L13493 and
  through it on a published theorem, on the conditions it lists. The tier
  does not cover the fallback.
tags: []
sources: []
created: 2026-11-29T13:17:13Z
updated: 2026-11-29T13:17:13Z
---

# Grade: refutation review of L13494

***

**Grade: pass.** **Accepted verdict: refutation-failed.** **Tier 1 asserted
for the claim as of 2026-11-29, under the conditions of section 6.** The
grade depends on one correction, C1, outside the `statement:` field.

## Grader and independence

- **Role.** I am a fresh-context grader. I am not the author of L13494 and
  not its reviewer. I had no part in constructing the claim, its proof, its
  evidence, L13493, the library pages or the report. I was given only the
  grading assignment. Model: Claude Opus 5.5.
- **What I read.** The files of the review folder: `grading_assignment.md`,
  `assignment.md`, `contract.md`, `independence.md`, `report.md`, and every
  file under `subject/` (`statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L13493.md`, `premises/theorem_20_1.md`,
  `context/L13493_proof.md.txt`).
- **The page the reviewer did not have.** I also read
  `grader_only/definitions_2002.md`: the library's page of definitions
  (norms and heights) that the library's page of Theorem 20.1 points to,
  whole, as held at the frozen revision. I had it; the reviewer did not. It
  was given to me to rule on F6 (i).
- **Nothing else.** I opened no other file on this machine, opened no file
  of the frozen checkout, and did not search the web. Organization-wide
  agent instructions shown at the start set rules for running commands;
  they contain nothing on this claim.
- **What I ran**, each under `nice -n 19`, one at a time, with
  `PYTHONDONTWRITEBYTECODE=1` so that no compiled cache was written:
  - the frozen evidence in the frozen checkout, with and without `--quick`;
  - the reviewer's two programs, copied from their fenced blocks in
    `report.md` into the grader's scratch folder. A byte-for-byte comparison
    with the fenced blocks found both copies identical;
  - my own programs `grader_checks.py` and `corrections_check.py`, given in
    full at the end.

  I changed nothing outside the grader's scratch folder.

## 1. The assignment against `independence.md`

1. **Refutation charge.** Present in section 1 of the assignment, and
   repeated with the commissioned attacks in the hand-off message. Met.
2. **Statement, convention, consumed rows.** The statement field is copied
   whole, and the convention `[map: T]` is stated with log2, ln and exp. The
   assignment lists one consumed row, L13493. I derived the list from the
   frozen bytes and agree:
   - Sections 2, 3 and 6 of the proof page rest only on the step facts (F1)
     and (F2), which the page proves.
   - Sections 4 and 5 use L13493 only through its `statement:` field, which
     is supplied with its standing row.
   - `D3` is defined inline in the statement field and in the Statement
     section, so L527 is terminology, not a premise.
   - Section 7, outside the claim, uses Theorem 20.1 of Evertse and
     Schlickewei (2002) and sections 1 to 7, 9 and 10 of L13493's proof
     page. Both are supplied.
   - Section 8 names parts of L13493's proof page only inside controls that
     the page says are not used.

   Met.
3. **Exact subject.** The four repository paths and the freeze time
   (2026-11-29, 12:30:33Z) are named. The extraction holds the card's
   statement field and Statement section, the proof page, and the evidence
   without `evidence/verify/`; the evidence index holds no sentence about an
   earlier review. The premise's statement field and standing row are
   supplied. Met, with defects A1 to A3 below.
4. **Contract and checklist.** `contract.md` is the whole text. Met.
5. **Verification home and preservation.** Section 5 of the assignment.
   Met.
6. **Dependency standing at filing.** The frozen row is supplied and part
   (e) asks for it. The reviewer cannot read the live ledger, so I make the
   live check a condition of the tier (section 6). Met in substance.
7. **Batch or second cycle.** Not applicable: one claim, first cycle.

Defects and rulings:

- **A1. No revision identifier.** Item 3 asks a private commission to name
  the pinned revision. The assignment instead states the repository's
  convention (paths and freeze time), and the hand-off message names the
  frozen checkout. Immaterial. The reviewer read only the extraction. The
  evidence reruns in the frozen checkout print exactly the 18 check labels
  of the extracted `main.py`, with orbit counts (11500 full, 1150 quick)
  that match its constants. My reruns reproduce every figure the report
  quotes.
- **A2. The 2002 definitions page was not supplied to the reviewer.** The
  supplied theorem page defers its norms and its height `H_2` to that page.
  The gap touches section 7 only; the claim does not use the 2002 theorem.
  The reviewer disclosed it (F6 (i)). I had the page and rule on it under
  F6. Immaterial to the claim, and cured for section 7 by this grade.
- **A3. Material beyond the bare cut.** The theorem page and L13493's proof
  page go beyond item 3's list. They are the mathematical context needed to
  judge section 7, which the exclusions paragraph admits. The theorem
  page's lines naming L13494 as a consumer repeat section 7's parameters and
  give no ruling, and the assignment marks them as evidence for nothing.
  The remark that L13493's proof page "has its own filed review" adds no
  verdict content beyond the tier-1 standing row that item 3 requires.
  Immaterial.
- **Exclusions.** Nothing excluded reached the reviewer: no plans,
  narrative, advocacy, sibling verdict or reconciliation. The hand-off
  message carried the charge, the read set, the commands and the reporting
  rules only. The reviewer saw `independence.md` listed in its folder and
  did not open it; that file is procedural in any case.

## 2. The report against the contract

The report meets the contract in every part. It is not void.

- **Subject block:** role and independence facts with the model, the four
  frozen paths and the freeze time, scope and convention, the independent
  reasoning, code location and rerun commands.
- **Independence section:** separation from authorship, material allowed and
  read, the frozen subject unchanged, and excluded exposure (none), with the
  start-up instructions and the missing definitions page disclosed.
- **(a) Restatement:** keeps divergence, the pd definition, "after every
  time", the liminf over pd times with `h_t > e`, the bound `10^7` and the
  dependency.
- **(b) Checklist:** verdicts for the seven canonical modes, the
  repository's 2-adic mode, and all twelve named patterns, with the
  inapplicable ones marked.
- **(c), (d), (e):** three weakest steps re-derived, four attacks with the
  reasons they failed, and the dependency reading used.
- **Findings F1 to F10** with witnesses; the verdict **refutation-failed**
  spelled in full; both programs in fenced blocks with commands and the
  outputs relied on; the independent routes named.

Two checklist items that the reviewer passed need an addition, G1 and G2 in
section 4. Neither reverses a verdict or touches the claim.

## 3. My own re-derivations and checks

### The claim: sections 1 to 6

- **Step facts.** An odd value sends `y` to `3y/2`, so the depth falls by 1
  and the score `B = 3a - 2t` by 5. An even value has depth 0 and sends `y`
  to `(y+1)/2 <= y`. So the height rises by at most `b = log2 3 - 1` per
  step, and the run from an anchor c lasts exactly `a_c` steps.
- **(P1).** `B_s <= 3 h_(t0) - 2 t0 - (5 - 3 log2 3)(s - t0)`, and
  `5 - 3 log2 3 > 0` because `3^3 < 2^5`. So the scores tend to minus
  infinity and the last maximiser at or after any `t0` is pd. This holds on
  every orbit, so the claim's first clause needs no hypothesis.
- **(P2), (P3).** Inside a run the score falls by 5 per step, so a pd time
  in a run makes its anchor pd. (P3) needs H1 only with `V = 0`.
- **(P4).** I re-derived each bullet. The least maximiser `s*` of B on
  `[e, infinity)` is odd, is an anchor and is pd. A pd time strictly
  between `e` and `s*` would itself attain the maximum, against the
  minimality of `s*`. Nothing in this uses what lies between `e` and `s*`,
  so other runs in between are covered. In fact no pd time at all lies
  strictly between `e` and `s*`.
- **(P5).** `(1 - 3b/2) h' < (1 + b) h`, and `3^5 < 2^8` gives the ratio
  bound 16. The true constant is 12.9325 (my Part B).
- **Section 3.** `phi(u) = u / ln ln u` is increasing on `[e^e, infinity)`
  because `ln u ln ln u >= e > 1` there. The passage to H1 and to `T_1`,
  `t_1`, `T_2`, `c_*`, `U_*` is correct.
- **Sections 4 and 5.** I checked admissibility clause by clause against
  L13493's statement field and agree with F1. The window's integer is
  `x_0`; its anchors are anchors in that field's sense; `G_i` counts every
  step from the exit of `c_i` to `c_(i+1)`, other runs included; (W1) is
  (P4); (W2) follows from `N > 5000 U > 1600 U > 100 h_(c_0)`; (W3) from
  `5000 k^3 >= 4000 k^2 >= 1000 (k+1) log2(2k+2)`. The choices are made in
  the order orbit, k, scales. L13493's bound holds for every finite sequence
  of admissible windows with increasing hops, for each k, so applying it to
  windows chosen after k is an instance of a universal statement. Each hop
  at scale `U_(j+1)` exceeds `5000 * 16^(k+2) U_j`, which is 32000 times the
  largest possible hop at scale `U_j`, so every hop index increases
  strictly. For the count, put `X = e^(1000 k)`. Then `X > 13k`,
  `ln rho < 10k` and `ln U_0 <= 3k` give
  `X^2 - ln U_0 > 13 k X - 3k >= 10 k X > X ln rho`, so `J + 1 > X`. Every
  inequality points the right way, at `k = 3` as at large k.
- **Section 6** is correct: the constant enters only through the lower hop
  bound, and the third window condition needs `k >= 2`.

### Section 7, with the definitions page

The definitions page fixes, for a number field K and a place v,
`N_(K,v)(x) = (sum_j |x_j|_v^2)^(a_K(v)/2)` at infinite places and
`max_j ||x_j||_v` at finite places, with `a_K(v) = [K_v : Q_p] / [K : Q]`,
and `H_2(x)` the product over all places. It states that
`H_2(x) = (sum_j x_j^2)^(1/2)` for a primitive integer vector, that the
height of a form is the height of its coefficient vector, and that the
logarithms in the bounds are natural. So for `E = Q` and primitive x:

- the ratio at infinity is `x_j / H_2(x)`, and at 2 and 3 it is L13493's
  `r_(j,v)`, as section 7 says;
- the coefficient heights are 1 for `X_j` and `sqrt n` for the sum form, so
  `H = sqrt n`; `D = 1`; `Delta_v = 1` at all three places;
- `H <= H_2 <= x_0 + ... + x_k`, so `log2 H_2 < 2N`, the product margin
  `(3/100) N` exceeds `(1/100) log2 H_2`, and every variation sum stays at
  most 12 because `log2 H_2 >= log2 H`;
- the cutoff holds: `log2 H_2 >= 1000 n log2(2n) - log2 n`, and this
  exceeds `400 n log2 n` by `1000 n + (600 n - 1) log2 n > 0`;
- the count `2^(3(n+8)^2) 200^(n+4) ln(4(n+1)) ln ln(4(n+1))` is below
  `e^(3(n+8)^2)`, with smallest margin 59.4498 at `n = 2` (my Part B, to
  `n = 4000`, agreeing with the reviewer's 59.45).

Every item of the theorem page is met. 7.1 and 7.2 are correct when 7.2 is
read with section 5's choice of k (F6 (iii)).

### Sections 8 and 9

The three controls are right: the conjugacies `y = 3x + 1` and `y = x - 1`
give the stated steps, `5^3 > 2^5` breaks the toll budget and the
coefficient of (P5), `5 -> 7 -> 10 -> 5` is a cycle of the `3x-1` map, and
the residue map has `y_(2j) = 3 * 2^j`, `y_(2j+1) = 9 * 2^j` with pd times
exactly at even times. Section 9 is discussed under F7.

### Computations

- **Frozen evidence.** Full run: 18 checks, "ALL CHECKS PASS (18 checks)",
  11500 orbits, 324989 pd exits that are not pd, 166489 skipped, largest
  bit-length ratio 1.429, exit status 0. Quick run: 18 checks, 1150 orbits,
  29477 and 15105, exit status 0. Both match the report.
- **The reviewer's programs.** `pd_structure.py` and
  `exact_inequalities.py` printed exactly the outputs the report relies on,
  and both ended in PASS.
- **My own route, `grader_checks.py`.** Part A decides each pd status by
  the definition itself: it compares a score with every later computed
  score, one by one, after a cut proved from the scores of the cycle
  {1, 2}. The author uses a backward suffix maximum with an eight-step
  tail; the reviewer uses a forward scan stopped by a bit-length bound. A
  fault in a suffix recurrence or in a stopping bound cannot recur in a
  pairwise comparison. On 2139 orbits, with 25535 cases of a pd anchor
  whose exit is not pd (2578 of them with other anchors between), (P2),
  (P4) and (P5) held with no failure; the largest `2G/(3d')` was 0.963 and
  the largest height ratio `h'/h` was 1.572.
  Part B uses the decimal module's correctly rounded `exp` and `ln` at 80
  digits, a primitive distinct from the author's ball arithmetic and the
  reviewer's hand-built rational brackets. It confirms the thin margins
  (`3 ln 2 = 2.0794 < 2.1`, `ln 200 = 5.2983 < 5.3`, `ln 16 < 3`), the
  ratio 12.9325, the count of section 7 for `n = 2..4000`, and the counts
  of sections 5 and 7.2 at the smallest admissible `k = 3`.

What a finite computation cannot test here: no divergent orbit is known,
and under the hypothesis every late pd time has `h_t > exp(exp(10^7))`. The
orbit checks test the universal lemmas of section 2 on convergent orbits;
the inequality checks test numbers. The claim rests on the proof.

## 4. Rulings on the findings

**F1 (L13493 applied exactly as stated). Accepted.** No change. My
clause-by-clause check in section 3 agrees.

**F2 (section 2 correct). Accepted.** No change. My re-derivation and my
third route (Part A) agree.

**F3 (the hypothesis forces `ln ln h_t > 10^7`). Accepted as an
observation.** At a pd time `t >= T_1`, `a_t > 10^7 h_t / ln ln h_t` and
`a_t <= h_t` give `ln ln h_t > 10^7`. So `U_* > exp(exp(10^7))`, every k the
proof uses exceeds `e^(10^7)`, and (7) has an empty range of U for every
`k < 5000`.

- **No sentence of the proof page is false or misleading.** "as
  `U_* >= e^e`, `k >= 3`" is true and is all the algebra needs; section 6's
  "Since `k >= 3`" likewise.
- **No sentence of the evidence page is false.** Item 2's "for 1 to 2000
  hops" is accurate, and the "What is not checked" paragraph says the
  selection of scales concerns "all large numbers of hops" on a
  hypothetical orbit. It does not say that the whole checked range lies
  below every number of hops the argument uses, so a reader can take the
  S and F groups as tests of the parameters used. Optional correction C7
  says so.

**F4 (every numerical inequality holds exactly). Accepted.** No change. The
rerun reproduces all 44 checks, and my Part B agrees on every overlapping
value.

**F5 (the Statement section omits the field's last sentence). Accepted.
My grade depends on correction C1.** The contract asks that no conditional
conclusion be presented as unconditional. The Statement section's
**Claim** paragraph is what the rendered card shows, and it gives the
conclusion with no condition. The statement field carries the condition in
the library's usual form (L13493's own field uses the same form), so the
field needs no change. C1 adds the field's sentence to the Statement
section, with a link to L13493, and states plainly that the claim is proved
conditional on the published theorem. It lies outside the `statement:`
field.

**F6 (section 7). Accepted, with the three parts ruled separately.**

- **(i) Resolved; no change needed.** The reviewer could not confirm the
  norm definitions. With the definitions page (section 3 above), section
  7's paraphrase is exact: Euclidean norm raised to `a_K(v)` at infinite
  places, the maximum of normalized absolute values at finite places, and
  `H_2` their product, equal to `(sum_j x_j^2)^(1/2)` for primitive integer
  x. The reviewer's row "met, given the norm definitions below" is met
  outright.
- **(ii) Accepted; optional correction C3.** Both library pages record the
  author preprint's text and say it was not compared with the journal
  edition. Section 7 says so later, but its opening sentence states the
  condition as the 2002 theorem without that qualification. The reviewer's
  S24 shows that the count survives the one variant the theorem page
  records.
- **(iii) Accepted; correction C2.** 7.2 uses `U_0`, `rho`, `J` and
  `ln U_0 <= 3k`, which need section 5's choice `k >= ln U_*`. Its text
  says only that sections 2 to 4 apply and that "the thresholds and windows
  are defined as before". My ruling on section 7 depends on C2; my grade on
  the claim does not.

**Section 7, ruled apart from the claim.** The fallback's assertion survives
my check, conditional on Theorem 20.1 as stated in the author preprint and
recorded on the library's theorem and definitions pages, at read status
"claims checked in the author preprint; proof not verified", not compared
with the journal edition, and read with C2. I accept the reviewer's separate
ruling on section 7, **refutation-failed** for that section alone,
conditional as just stated. It has no bearing on the claim's verdict. **No
tier I assert covers section 7.** It is not part of the claim and stays
author-recorded text.

**F7 (two imprecisions in section 9). Accepted; optional corrections C5 and
C6.**

- (i) For a smallest new hop above `sqrt U'` to exceed a largest old hop of
  up to `(5/2) 16^(k+1) U`, the condition is
  `U' > (25/4) 16^(2k+2) U^2`. The page drops `U^2`. Its weaker condition is
  still necessary, so "that needs" and "not even two scales fit" stay true
  (the reviewer's S28). C5 restores the exact condition.
- (ii) "the method needs depths of order at least `h / ln ln h`" is a
  forcing sentence about an informally defined method. The reasoning
  behind it is sound for this construction, but it is not proved. C6 states
  it as a heuristic.

Neither sentence is used by the proof.

**F8 (sections 6 and 8 correct). Accepted.** No change required. The reuse
of the letter c in section 6 is cosmetic.

**F9 (the evidence runs and can fail). Accepted.** No change required. I add
G1 and G2 below.

**F10 (abstract model). Accepted.** No change. One sentence of Attack C is
loose: "inside runs, pd forces `a >= 0.95 h`" holds with h the height of
the run's anchor (`a >= 0.951 h - 1`); measured against the height at that
time the ratio is above 0.92 at the model's heights. The quotient stays
above `10^7` either way, so the attack's conclusion stands.

**G1 (grader's addition: an evidence coverage sentence overstates).** The
evidence page's item 1 and the docstring of `main.py` say the exit-rule
checks run "at every" pd anchor whose exit is not pd. The code pairs
consecutive pd anchors up to the first 1, so it never checks the last of
them: the first arrival at 1, which is pd with an exit at 2 that is not pd.
My Part A finds that case once on every orbit (2139 of 2139) and finds the
rule true there (`G = 1`, `d' = 1`). So the sentence overstates the coverage
by one trivial case per orbit. This falls under "Reproducibility notes are
claims", which the reviewer passed. Optional corrections C8 and C9.

**G2 (grader's addition: a false reason in a docstring).** The docstring of
`pd_data` says that in the cycle {1, 2} "the score 3 a_t - 2t falls by 1 or
2 per step". That is false: from a time s at 2 to the next time at 1 the
score goes from `-2s` to `1 - 2s`, up by 1. Witness: on the orbit of 3,
`x_6 = 2` and `x_7 = 1`, with scores -12 and -11. The conclusion, that the
computed future maxima are exact, is still true for another reason: every
score after a time at 1 is below the score there, and the eight-step tail
ends at a 1. This is the "period-safe windows" clause of "Certified-bracket
functions fail loudly": the window is period-safe because the tail length
is even, but the stated reason is wrong, and an odd tail would end at a 2
and misjudge the last time. Optional corrections C9 and C10.

**G3 (grader's addition: 7.2's hypothesis).** 7.2 supposes
"`liminf a_t sqrt(ln ln h_t) / h_t > c_2`" without saying "over pd times"
or that the orbit is divergent. Both are clear from section 7's opening.
Optional correction C4.

## 5. Corrections

All ten corrections lie outside the `statement:` field. C1 is required for
the grade. C2 is required for my ruling on section 7 and not for the grade.
C3 to C10 are optional. `corrections_check.py` confirms that each old text
occurs exactly once in the extracted file, still once after the earlier
corrections to the same file, and that no new line exceeds 72 characters.
The card `_index.md` was extracted only in part, so the integrator confirms
there that the C1 old text occurs once in the whole file.

**C1 (F5). Required for the grade. Outside the `statement:` field.**

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_index.md`

Old text:

```text
with `ln` the natural logarithm. The quotient is taken at the pd times
with `h_t > e`, which include all sufficiently late times.
```

New text:

```text
with `ln` the natural logarithm. The quotient is taken at the pd times
with `h_t > e`, which include all sufficiently late times.

The proof uses
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493]],
and through it Evertse and Ferretti (2013), Theorem 3.1, as published:
the claim is proved conditional on that published theorem.
```

**C2 (F6 (iii)). Required for the section 7 ruling only. Outside the
`statement:` field.**

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md`

Old text:

```text
by psi and `10^7` by `c_2`: H1 holds, and the thresholds and windows
are defined as before. Put `beta = 4 (k+30)^2` and let the scales run
in `[U_0, exp(exp(2 beta))]`. For such U, `ln ln U <= 8 (k+30)^2`, and
```

New text:

```text
by psi and `10^7` by `c_2`: H1 holds, and the thresholds and windows
are defined as before. As in section 5, fix an integer `k >= ln U_*`,
so `k >= 3`, and put `U_0 = max(U_*, k^3)` and `rho = k 16^(k+2)`.
Put `beta = 4 (k+30)^2` and let the scales `U_j = U_0 rho^j` run in
`[U_0, exp(exp(2 beta))]`. For such U, `ln ln U <= 8 (k+30)^2`, and
```

**C3 (F6 (ii)). Optional. Outside the `statement:` field.**

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md`

Old text:

```text
This section proves, conditional on Theorem 20.1 of Evertse and
Schlickewei (2002) in place of Evertse and Ferretti's Theorem 3.1, that
every divergent positive orbit has
```

New text:

```text
This section proves, conditional on Theorem 20.1 of Evertse and
Schlickewei (2002) as stated in the author preprint that the library
reads, in place of Evertse and Ferretti's Theorem 3.1, that every
divergent positive orbit has
```

**C4 (G3). Optional. Outside the `statement:` field.**

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md`

Old text:

```text
**7.2 The rate.** Suppose `liminf a_t sqrt(ln ln h_t) / h_t > c_2` with
`c_2 = 1.5 * 10^5`. Put `psi(u) = u / sqrt(ln ln u)`, increasing on
```

New text:

```text
**7.2 The rate.** Let the orbit be divergent and suppose that the
liminf over pd times t of `a_t sqrt(ln ln h_t) / h_t` exceeds `c_2`,
with `c_2 = 1.5 * 10^5`. Put `psi(u) = u / sqrt(ln ln u)`, increasing on
```

**C5 (F7 (i)). Optional. Outside the `statement:` field.**

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md`

Old text:

```text
`(5/2) 16^(k+1) U`; that needs `U' > (25/4) 16^(2k+2)`, far above
```

New text:

```text
`(5/2) 16^(k+1) U`; that needs `U' > (25/4) 16^(2k+2) U^2`, far above
```

**C6 (F7 (ii)). Optional. Outside the `statement:` field.**

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md`

Old text:

```text
nothing. More generally the scales must reach `ln ln U` of order k to
supply `e^(O(k))` windows, so the method needs depths of order at least
`h / ln ln h`; smaller depths need a different supply of windows or a
different way to pay for their starting heights.
```

New text:

```text
nothing. More generally the scales must reach `ln ln U` of order k to
supply `e^(O(k))` windows, while `N >= 100 h_(c_0)` asks for hops of at
least about `100 U / k`. This heuristic, which is not a proved limit,
suggests that the method needs depths of order at least `h / ln ln h`,
and that smaller depths need a different supply of windows or a
different way to pay for their starting heights.
```

**C7 (F3). Optional. Outside the `statement:` field.**

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/_index.md`

Old text:

```text
all large numbers of hops on one hypothetical divergent orbit, which no
computation can exhibit. The run does not rerun the evidence of L13493
or any published theorem, and it does not replace the proof.
```

New text:

```text
all large numbers of hops on one hypothetical divergent orbit, which no
computation can exhibit. Under either hypothesis to be refuted, every
number of hops the argument uses exceeds `e^(10^7)`, so the second and
third groups check the algebra of the inequalities at small numbers of
hops, not at the numbers the argument uses. The run does not rerun the
evidence of L13493 or any published theorem, and it does not replace
the proof.
```

**C8 (G1). Optional. Outside the `statement:` field.**

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/_index.md`

Old text:

```text
   a run makes its anchor present-dominated; and at every
   present-dominated anchor whose exit is not present-dominated, the
   first time the score reaches its future maximum is the next
   present-dominated anchor, the exit rule `2G < 3d` holds there, the
   height step holds exactly, and the height ratio is below 16.
```

New text:

```text
   a run makes its anchor present-dominated; and at every
   present-dominated anchor before the first 1 whose exit is not
   present-dominated, the first time the score reaches its future
   maximum is the next present-dominated anchor, the exit rule
   `2G < 3d` holds there, the height step holds exactly, and the height
   ratio is below 16.
```

**C9 (G1 and G2). Optional. Outside the `statement:` field.** The changed
lines of the module docstring, part D:

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py`

Old text:

```text
   into the cycle {1, 2}, where the scores keep falling, so the future
   maxima are exact. For every anchor, a pd time inside its run makes
   the anchor pd. For every pd anchor c whose exit e is not pd: the first
   time after e at which the score reaches its future maximum is the next
```

New text:

```text
   into the cycle {1, 2}, ending at a 1; every score after a time at 1
   is below the score there, so the future maxima are exact. For every
   anchor, a pd time inside its run makes the anchor pd. For every pd
   anchor c before the first 1 whose exit e is not pd: the first time
   after e at which the score reaches its future maximum is the next
```

**C10 (G2). Optional. Outside the `statement:` field.** The changed lines
of the docstring of `pd_data`:

File: `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py`

Old text:

```text
    the score 3 a_t - 2t falls by 1 or 2 per step, so a maximum over the
    computed times is the maximum over all later times.
```

New text:

```text
    the score 3 a_t - 2t is 3 - 2t at the times at 1 and -2t at the
    times at 2, so every score after a time at 1 is below its score.
    TAIL is even, so the last computed time is a time at 1, and a
    maximum over the computed times is the maximum over all later times.
```

C9 and C10 change docstrings only; the checks, their output and the exit
status of `main.py` stay the same.

## 6. Grade, verdict and tier

- **Grade: pass.** The assignment's defects are immaterial (section 1). The
  report meets the contract in every part (section 2). My own checks
  confirm its mathematics (section 3).
- **Accepted verdict: refutation-failed.** The claim L13494, exactly as its
  `statement:` field reads, survived the commissioned attacks. Its proof
  uses L13493 as L13493's field states it, with every hypothesis met and
  the choices made in a sound order.
- **Tier.** I assert **tier 1** for claim L13494, as its frozen
  `statement:` field reads, as of 2026-11-29. The tier holds under these
  conditions:
  1. **Conditional theorem.** L13494 is a theorem conditional on the
     consumed claim L13493. L13493 itself stands at tier 1 as a theorem
     conditional on Theorem 3.1 of Evertse and Ferretti (2013), as
     published, whose own proof the library has not verified. Through
     L13493, L13494 is conditional on that published theorem too. The tier
     warrants the implication, not the published theorem.
  2. **L13493's standing as supplied.** The supplied row of
     `wiki/standing.md` reads: id L13493, status proved, tier 1, lean column
     empty, with no `standing: stale` mark. Its `statement:` field, in
     `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_index.md`,
     is the one supplied in the extraction.
  3. **L13493's live row at filing.** When this record is filed, the
     integrator must confirm that L13493's live row in `wiki/standing.md`
     shows tier 1 or higher with no `standing: stale` mark, and that its
     live `statement:` field is the supplied one, unchanged. If any of these
     fails at filing, this grade warrants no tier for L13494.
  4. **Correction C1** is made exactly as given and disclosed on the card as
     the place where the current text differs from the reviewed text. It
     lies outside the `statement:` field, so the acceptance stays in force.
  5. **Scope.** The tier covers the claim as its `statement:` field reads.
     It does not cover section 7 (the fallback with the 2002 count), the
     controls of section 8, section 9 or the evidence. Corrections C2 to
     C10, if made, are made exactly as given and disclosed the same way. Any
     other change to the frozen bytes is not covered, and any change to the
     `statement:` field makes a new subject that this grade does not cover.
- **Card sentences.** The card's standing text was outside my read set. Any
  card sentence that describes this grade must state: pass, the verdict
  refutation-failed, tier 1 as of 2026-11-29, and conditions 1 to 5.

## Programs

The commands I used, from any directory:

```text
PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/grader_checks.py
PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/corrections_check.py <this grade> <the review folder>/subject
```

`grader_checks.py` uses only the Python standard library.
`corrections_check.py` reads this grade and the review's extraction folder.

### grader_checks.py

```python
#!/usr/bin/env python3
"""Grader's own checks for the review of L13494, by routes of its own.

Part A. Section 2 on actual orbits, by the direct definition of a pd time.
A time t is pd when B_t >= B_s for every s >= t, with B_s = 3 v2(y_s) - 2s
and y_s = x_s + 1. Each orbit is followed to its first 1, at time tau, and
then CUT more steps around the cycle 1 -> 2 -> 1. In the cycle the scores
are B_(tau+2j) = 3 - 2(tau+2j) and B_(tau+2j+1) = -2(tau+2j+1), so every
score after tau + 2m is below B_(tau+2m). Hence for t <= tau + CUT - 2 the
condition "B_t >= B_s for s in [t, tau + CUT]" is the definition exactly.
Each pd status is decided by comparing B_t with every later computed
score one by one: no suffix maximum and no forward stopping rule.

For every anchor c <= tau: a pd time in its run makes c pd (P2). For every
pd anchor c <= tau whose exit e is not pd: the least s >= e with B_s equal
to the maximum of the later scores is the next pd anchor found by direct
search, 2 (c' - e) < 3 a_(c') (P4), and 2^(a_c + G) y_(c') <= 3^(a_c + G)
y_c and y_(c') < y_c^16 (P5), in exact integers. It counts the cases where
c is tau itself (the first arrival at 1) and the cases with other anchors
strictly between e and c'.

Part B. Numerical inequalities of sections 4, 5 and 7 with the decimal
module: exp and ln are correctly rounded at 80 significant digits, and a
comparison counts only if its margin exceeds 10^-40 of the larger side.
"""

import math
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

CUT = 24
ODD_TOP = 4001
MERSENNE_TOP = 80
RANDOM_COUNT = 60
RANDOM_BITS = (48, 160)
SEED = 2911
TOLERANCE = Decimal(10) ** -40
FAILS: list[str] = []


def check(label: str, ok: bool) -> None:
    """Print a labelled result and record a failure."""
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILS.append(label)


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v2(n: int) -> int:
    """Return the exponent of 2 in a positive integer."""
    count = 0
    while n % 2 == 0:
        n //= 2
        count += 1
    return count


def orbit_cases(x0: int, tally: dict[str, object]) -> None:
    """Check P2, P4 and P5 on the orbit of x0 by the direct definition."""
    xs = [x0]
    while xs[-1] != 1:
        xs.append(step(xs[-1]))
    tau = len(xs) - 1
    for _ in range(CUT):
        xs.append(step(xs[-1]))
    depth = [v2(x + 1) for x in xs]
    score = [3 * depth[t] - 2 * t for t in range(len(xs))]
    horizon = tau + CUT - 2
    pd = [all(score[t] >= score[s] for s in range(t, len(xs))) for t in range(horizon + 1)]
    anchor = [xs[t] % 2 == 1 and (t == 0 or xs[t - 1] % 2 == 0) for t in range(horizon + 1)]
    for c in range(tau + 1):
        if anchor[c]:
            tally["anchors"] += 1
            if any(pd[c + i] for i in range(depth[c])) and not pd[c]:
                tally["P2 fail"] += 1
    for c in range(tau + 1):
        if not (anchor[c] and pd[c]):
            continue
        e = c + depth[c]
        if pd[e]:
            tally["pd exits that are pd"] += 1
            continue
        tally["P4 cases"] += 1
        tally["P4 cases at the first arrival at 1"] += c == tau
        top = max(score[e:])
        star = next(s for s in range(e, len(xs)) if score[s] == top)
        nxt = next(t for t in range(c + 1, horizon + 1) if anchor[t] and pd[t])
        gap = nxt - e
        ok = star == nxt and 2 * gap < 3 * depth[nxt]
        tally["P4 fail"] += not ok
        if any(anchor[r] for r in range(e + 1, nxt)):
            tally["P4 cases with other anchors between"] += 1
        tally["largest 2G/(3d')"] = max(tally["largest 2G/(3d')"],
                                       Fraction(2 * gap, 3 * depth[nxt]))
        y, y2 = xs[c] + 1, xs[nxt] + 1
        span = depth[c] + gap
        tally["P5 fail"] += not (2 ** span * y2 <= 3 ** span * y and y2 < y ** 16)
        tally["largest h'/h"] = max(tally["largest h'/h"], math.log2(y2) / math.log2(y))


def part_a() -> None:
    """Run Part A on odd starts, starts 2^m - 1 and random odd starts."""
    rng = random.Random(SEED)
    starts = list(range(3, ODD_TOP + 1, 2))
    starts += [2 ** m - 1 for m in range(2, MERSENNE_TOP + 1)]
    starts += [rng.getrandbits(rng.randint(*RANDOM_BITS)) | 1 for _ in range(RANDOM_COUNT)]
    tally: dict[str, object] = {
        "anchors": 0, "P2 fail": 0, "P4 cases": 0, "P4 fail": 0, "P5 fail": 0,
        "pd exits that are pd": 0, "P4 cases at the first arrival at 1": 0,
        "P4 cases with other anchors between": 0,
        "largest 2G/(3d')": Fraction(0), "largest h'/h": 0.0}
    for x0 in starts:
        orbit_cases(x0, tally)
    print(f"  orbits: {len(starts)}")
    for key, value in tally.items():
        shown = f"{float(value):.4f}" if key.startswith("largest") else value
        print(f"  {key}: {shown}")
    check("A P2: a pd time in a run makes its anchor pd", tally["P2 fail"] == 0)
    check("A P4: first maximiser after a non-pd exit is the next pd anchor, 2G < 3d'",
          tally["P4 fail"] == 0 and tally["P4 cases"] > 0)
    check("A P5: height step exact and y' < y^16", tally["P5 fail"] == 0)
    check("A one P4 case per orbit is the first arrival at 1",
          tally["P4 cases at the first arrival at 1"] == len(starts))
    check("A other anchors lie between the exit and the next pd anchor in some cases",
          tally["P4 cases with other anchors between"] > 0)


def less(small: Decimal, large: Decimal) -> bool:
    """Return whether small < large with a margin above the tolerance."""
    return large - small > TOLERANCE * max(abs(small), abs(large), Decimal(1))


def part_b() -> None:
    """Run Part B with correctly rounded decimal exp and ln."""
    getcontext().prec = 80
    ln = lambda value: Decimal(value).ln()
    ln2, ln3 = ln(2), ln(3)
    b = ln3 / ln2 - 1
    check(f"B (1+b)/(1-3b/2) = {float((1 + b) / (1 - 3 * b / 2)):.6f} < 16",
          less((1 + b) / (1 - 3 * b / 2), Decimal(16)))
    check("B 5 - 3 log2 3 > 0", less(Decimal(0), 5 - 3 * ln3 / ln2))
    check(f"B 3 ln 2 = {float(3 * ln2):.6f} < 2.1", less(3 * ln2, Decimal("2.1")))
    check(f"B ln 200 = {float(ln(200)):.6f} < 5.3", less(ln(200), Decimal("5.3")))
    check(f"B ln 16 = {float(ln(16)):.6f} < 3", less(ln(16), Decimal(3)))
    worst, where, ok = None, None, True
    for n in range(2, 4001):
        inner = ln(4 * (n + 1))
        value = 3 * (n + 8) ** 2 * ln2 + (n + 4) * ln(200) + inner.ln() + inner.ln().ln()
        bound = Decimal(3 * (n + 8) ** 2)
        ok = ok and less(value, bound)
        if worst is None or bound - value < worst:
            worst, where = bound - value, n
    check(f"B ln C_2(n) < 3(n+8)^2 for n = 2..4000; smallest margin {float(worst):.4f}"
          f" at n = {where}", ok)
    k = 3
    rho = k * 16 ** (k + 2)
    check(f"B k = 3: ln rho = {float(ln(rho)):.6f} < 10k, and 5000 k^3 = 135000 >="
          f" 1000 (k+1) log2(2k+2) = 12000",
          less(ln(rho), Decimal(10 * k)) and 5000 * k ** 3 >= 1000 * (k + 1) * 3)
    for beta, name in ((1000 * k, "section 5"), (4 * (k + 30) ** 2, "section 7.2")):
        left = Decimal(2 * beta).exp() - 3 * k
        right = Decimal(beta).exp() * ln(rho)
        check(f"B k = 3, {name}: (e^({2 * beta}) - 9)/ln rho > e^({beta})", less(right, left))
    check("B k = 3, section 7.2: sqrt(8) * 33 <= 88 * 3 and"
          " ln 3 + 48 * 4 + 3 * 12^2 <= 4 * 33^2",
          less(Decimal(8).sqrt() * 33, Decimal(264))
          and less(ln(3) + 192 + 432, Decimal(4 * 33 ** 2)))


def main() -> int:
    """Run both parts and return the exit status."""
    print("Part A")
    part_a()
    print("Part B")
    part_b()
    print("ALL PASS" if not FAILS else f"{len(FAILS)} FAILED")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on:

```text
Part A
  orbits: 2139
  anchors: 42705
  P2 fail: 0
  P4 cases: 25535
  P4 fail: 0
  P5 fail: 0
  pd exits that are pd: 13021
  P4 cases at the first arrival at 1: 2139
  P4 cases with other anchors between: 2578
  largest 2G/(3d'): 0.9630
  largest h'/h: 1.5723
  [ok] A P2: a pd time in a run makes its anchor pd
  [ok] A P4: first maximiser after a non-pd exit is the next pd anchor, 2G < 3d'
  [ok] A P5: height step exact and y' < y^16
  [ok] A one P4 case per orbit is the first arrival at 1
  [ok] A other anchors lie between the exit and the next pd anchor in some cases
Part B
  [ok] B (1+b)/(1-3b/2) = 12.932531 < 16
  [ok] B 5 - 3 log2 3 > 0
  [ok] B 3 ln 2 = 2.079442 < 2.1
  [ok] B ln 200 = 5.298317 < 5.3
  [ok] B ln 16 = 2.772589 < 3
  [ok] B ln C_2(n) < 3(n+8)^2 for n = 2..4000; smallest margin 59.4498 at n = 2
  [ok] B k = 3: ln rho = 14.961556 < 10k, and 5000 k^3 = 135000 >= 1000 (k+1) log2(2k+2) = 12000
  [ok] B k = 3, section 5: (e^(6000) - 9)/ln rho > e^(3000)
  [ok] B k = 3, section 7.2: (e^(8712) - 9)/ln rho > e^(4356)
  [ok] B k = 3, section 7.2: sqrt(8) * 33 <= 88 * 3 and ln 3 + 48 * 4 + 3 * 12^2 <= 4 * 33^2
ALL PASS
```

### corrections_check.py

```python
#!/usr/bin/env python3
"""Check the word-for-word corrections of a grade against the extraction.

Usage: corrections_check.py GRADE SUBJECT

GRADE is the grade in Markdown. Each correction in it is a line
"File: `<repository path>`", then a line "Old text:" and a block fenced
as text, then a line "New text:" and a block fenced as text. SUBJECT is
the review's extraction folder. For each correction this prints whether
the old text occurs exactly once in the extracted file, whether it still
occurs exactly once after the earlier corrections to the same file are
applied in order, and whether every line of the new text has at most 72
characters. The card file is extracted only in part (its statement field
and Statement section), so for it the count covers the extraction only.
"""

import sys
from pathlib import Path

PREFIX = "wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/"
EXTRACTED = {
    PREFIX + "_index.md": "statement.md",
    PREFIX + "_proof.md": "_proof.md",
    PREFIX + "evidence/_index.md": "evidence/_index.md",
    PREFIX + "evidence/main.py": "evidence/main.py",
}


def fenced(lines: list[str], start: int) -> tuple[str, int]:
    """Return the text block opened at or after start, and the next index."""
    i = start
    while lines[i] != "```text":
        i += 1
    j = i + 1
    while lines[j] != "```":
        j += 1
    return "\n".join(lines[i + 1:j]) + "\n", j + 1


def corrections(grade: str) -> list[tuple[str, str, str]]:
    """Return (path, old, new) for every correction of the grade."""
    lines = grade.split("\n")
    found = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("File: `"):
            path = lines[i][len("File: `"):-1]
            while lines[i] != "Old text:":
                i += 1
            old, i = fenced(lines, i)
            while lines[i] != "New text:":
                i += 1
            new, i = fenced(lines, i)
            found.append((path, old, new))
        else:
            i += 1
    return found


def main() -> int:
    grade = Path(sys.argv[1]).read_text()
    subject = Path(sys.argv[2])
    current: dict[str, str] = {}
    ok = True
    for number, (path, old, new) in enumerate(corrections(grade), 1):
        original = (subject / EXTRACTED[path]).read_text()
        text = current.get(path, original)
        once = original.count(old) == 1
        still = text.count(old) == 1
        longest = max(len(line) for line in new.split("\n"))
        short = longest <= 72
        current[path] = text.replace(old, new)
        good = once and still and short
        ok = ok and good
        print(f"  [{'ok' if good else 'FAIL'}] correction {number}, {path}:"
              f" old text once {once}, once after earlier corrections {still},"
              f" longest new line {longest}")
    print("ALL PASS" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on:

```text
  [ok] correction 1, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_index.md: old text once True, once after earlier corrections True, longest new line 70
  [ok] correction 2, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md: old text once True, once after earlier corrections True, longest new line 69
  [ok] correction 3, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md: old text once True, once after earlier corrections True, longest new line 68
  [ok] correction 4, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md: old text once True, once after earlier corrections True, longest new line 72
  [ok] correction 5, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md: old text once True, once after earlier corrections True, longest new line 69
  [ok] correction 6, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md: old text once True, once after earlier corrections True, longest new line 71
  [ok] correction 7, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/_index.md: old text once True, once after earlier corrections True, longest new line 71
  [ok] correction 8, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/_index.md: old text once True, once after earlier corrections True, longest new line 71
  [ok] correction 9, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py: old text once True, once after earlier corrections True, longest new line 70
  [ok] correction 10, wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py: old text once True, once after earlier corrections True, longest new line 72
ALL PASS
```
