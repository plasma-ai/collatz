---
name: theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/refutation_review/grade
title: 'L411 grade: PASS (verdict refuted-as-stated upheld; no tier asserted)'
desc: |
  Grade of the L411 refutation-charge review as of 2026-09-18T14:25:53Z
  by a separately spawned fresh-context session (Claude Fable 5.1):
  contract and independence checks, one disclosed exposure ruled
  immaterial, the extraction confirmed against the frozen bytes, reruns
  of the author evidence and the reviewer's legs, the grader's own
  witness computation and counterexample search; grade PASS on the
  verdict refuted-as-stated, no tier asserted, with the standing to
  record and five conditions.
tags: []
sources: []
created: 2026-09-18T21:20:00Z
updated: 2026-09-18T21:20:00Z
---

# L411 grade: PASS (verdict refuted-as-stated upheld; no tier asserted)

***

- Grader: separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this assignment,
  the law pages, the frozen subject and the report.
- Subject: L411 frozen on 2026-09-18T14:25:53Z, read in a read-only worktree
  of the repository as it stood on that date; the claim folder
  `collatz/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/` holds
  `_index.md`, `evidence/_index.md` and `evidence/main.py` and nothing else.
- Report graded: `report.md` in this folder (reviewer: fresh-context
  session, Claude Fable 5.1; verdict **refuted-as-stated**, with the
  inequality TP itself recorded as "proof absent; statement unresolved").
- Grader code and run output: `grader_check.py` in this folder (standard
  library only; rerun with `python3 grader_check.py`, about 45 s).

## 1. Contract check: met

Every required part is present and identifiable.

- Subject block: reviewer role and model, full frozen hash and commit date,
  the extraction's repository-relative source paths, the exact claim scope
  (the whole statement field from "Conventions:" to the map bracket, with
  `depends_on: ['L1']`), what was and was not read, code location and rerun
  lines. Confirmed against the worktree: the commit resolves, the folder
  listing is as stated, and the extraction's `evidence/main.py` and
  `evidence/_index.md` are byte-identical to the committed files.
- Attacks: eleven, each with its script, outcome and the finding it feeds.
- (a) Restatement: preserves the convention `T_c`, the Farey-adjacency,
  same-sign and `|D(u) D(v)| >= 2` hypotheses, the quantifiers "for ALL
  m, n >= 1 and both signs c", and lists the consequence, engine, inventory
  and caveat sentences as separate claim surfaces.
- (b) Checklist: an explicit verdict on all seven canonical modes, all twelve
  named patterns, the two neighboring disciplines, and the Collatz-specific
  2-adic conjugacy item.
- (c) Three weakest steps re-derived; (d) strongest attack with the exact
  witness; (e) dependencies with the reading used disclosed.
- Findings: nine, numbered, each with severity and load-bearing status.
- Verdict spelled in full, with the exact defect and the standing the record
  warrants. Limitations and Independence sections present.

## 2. Independence check: intact; one disclosed exposure ruled immaterial

- Read set: the five extraction files, `wiki/verification.md` and the "Tiers"
  section of `wiki/anatomy.md`, and the author's `main.py` run unchanged.
  No tree search, no other card, research page, `evidence/verify/` folder,
  review or grade. Nothing delegated, nothing received, per the report's
  disclosures; the report's content is consistent with that read set.
- Exposure: while confirming the frozen subject with `git show ... | grep`,
  the reviewer saw the card's front-matter lines `status: proved` and
  `tier: 0` and L411's own `collatz/standing.md` row. These are outside the
  reviewer's subject.
- **Materiality ruling: immaterial.** Content test: the exposed lines carry no
  mathematics, no proof material and no author advocacy. Nothing in the
  report could only have come from them: the word THEOREM is in the
  statement field; the absence of a proof page is visible from the claim
  folder listing, which the contract's "frozen subject unchanged" check
  requires; every attack (counterexample search, interval lemma, engine
  probe, fence analysis, planted control) is dictated by the statement text
  and the evidence program; the refutation charge (a THEOREM label with no
  proof, and a false consequence sentence) rests on the statement and the
  witness, not on the status field. The reviewer states the exposure came
  after every attack had run and every finding was drafted, which the
  timestamps of the work folder (scripts and log 14:08 to 14:28, report
  14:34) do not contradict. Neither the direction of any attack nor the
  strength of the charge followed the exposure. This ruling is to be recorded
  on the filed record's index page and in the card's Standing paragraph.
- Non-material note: the Independence section says finding 1 remarks that
  "the card labels the claim proved"; finding 1 as filed contains no such
  remark (it speaks only of the statement's word THEOREM). Harmless.

## 3. Mathematical check: the verdict is warranted

I did not take the verdict on trust. Checks run from the frozen bytes:

**Author evidence rerun.** `main.py` as it stood on 2026-09-18T14:25:53Z,
extracted from the frozen tree: `--quick` prints `GREEN: TP gcd bound on 4176
cases (p <= 13, q <= 8, m,n <= 3)`, `--full` prints `GREEN: TP gcd bound on
20480 cases (p <= 21, q <= 13, m,n <= 4)`, both exit 0, full in about 0.2 s.
The program regenerates everything, has no cache, and the reviewer's planted
control (which I reran) shows it goes RED and exits 1 when one grid case is
forced to fail. The predicate `gcd(|rho|, |D|) <= |D| // 2` is exactly "D
does not divide rho": I verified on all words of length at most 12 that the
two are exact negations (`D` is odd and not divisible by 3 when the word has
a one) and that the gcd is the same at every rotation. The program is a
correct finite check of its grid and nothing more.

**Load-bearing step 1, the witness against the "escape" sentence (finding
2).** By my own primitive (composing the affine branch maps with exact
Fractions and solving the fixed-point equation, not the rho sum): the
`T_{-1}` orbit of 17 is the eleven-element cycle
17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34 with parity word `11110111000`,
`D = -139`, `rho_{-1} = -2363`, `rho/D = 17`. So a known cycle inside the
statement's "both signs" bracket has `|D| = 139`, not 1. Using the
balanced-Lyndon characterization of lower Christoffel words (cross-checked
against the statement's floor formula with zero mismatches for all coprime
slopes below 25 and all words of length at most 12, trivial words admitted),
no rotation of that word, or of its square or cube, splits as `u^m v^n` with
both blocks powers of lower Christoffel words at all; and no rotation of it
is balanced, which gives the reviewer's finiteness argument that higher
powers need no checking. The words of `{1, 2}` and `{5, 7, 10}` do split
(`0 . 1`, `0 . 11`, `01 . 1`, `1 . 01`, and rotations), but every such
split pairs `D = +1` with `D = -1`, so those cycles are outside the family by
the same-sign clause. The `|D(u) D(v)| >= 2` clause removes exactly the
pairs `(0, 01)` and `(1, 011)` (the only Christoffel words with `|D| = 1`
are `0, 1, 01, 011`, from the four solutions of `2^n - 3^b = +-1`, which I
enumerated for `n < 80`), and on both pairs no `u^m v^n` with `m, n <= 30` is
an integer cycle word; the reviewer's interval argument extends this to all
`m, n`, and I checked its two steps by hand (the only periodic integers in
`(0, 2)` and `(-10, -1)` are `1`, `-5`, `-7`, whose cycle words have periods
2 and 3, while `0^m (01)^n` contains `00` and `1^m (011)^n` with length a
multiple of 3 contains `111`). So the known cycles do not "escape exactly
through the |D| = 1 Catalan fence": the 17-cycle escapes only by its word,
the two small cycles by the sign clause, and the fence clause excludes
nothing that fails. The sentence is false as written, with a rerunnable
witness.

**Load-bearing step 2, the interval (mediant) lemma behind route B.** I
re-derived the algebra: with `A = 2^{m|u|}`, `B = 3^{m b_u}`, `C = 2^{n|v|}`,
`E = 3^{n b_v}`, one has `rho(u^m v^n) = E rho(u^m) + A rho(v^n)`,
`rho(u^m) = x_u (A - B)`, `D(u^m v^n) = AC - BE = A(C - E) + E(A - B)`, so
`x(u^m v^n) = (x_u Q + x_v P)/(P + Q)` with `P = A(C - E)`, `Q = E(A - B)`;
`A - B` has the sign of `D(u)` and `C - E` that of `D(v)`, so under the
same-sign hypothesis `x(u^m v^n)` is a positive-weight average strictly
between `x_u != x_v`. Numerically, on 11,725 cases (`p <= 24`, `q <= 16`,
`m, n <= 5`, trivial words admitted) the formula, the sign lemma and strict
betweenness held with zero violations. For `u = 011` (slope 2/1, `D = -1`)
and `v = 01011011011` (slope 7/4, `D = -139`), a pair inside the family, the
interval is `(-72.94, -10)` and contains `-17` and seven more points of the
mirrored 17-cycle, which is a genuine `T_{+1}` cycle with the same word. So
the family's hypotheses do not keep the known cycles out by value; only the
word does. This confirms the reviewer's reading of finding 1: TP is,
pair by pair, a statement about the absence of `T`-periodic integers with
family words in intervals that already contain known cycles, and the report
shows those intervals grow without bound along the Stern-Brocot path to the
critical slope.

**No counterexample to TP.** My own search (affine primitive, `p <= 30`,
`q <= 20`, `m, n <= 5`, both signs, trivial words admitted: 744 pairs, 18,600
concatenations) found no integer periodic point, and the trivial-word pairs
`(0, 0^q 1)`, `q <= 12`, and `(1, 01^p)`, `p <= 12`, gave none for
`m, n <= 10`; the reviewer's monotonicity proofs for those pairs are sound.
I reran the reviewer's routes A and B on smaller grids and the reviewer's
definition, witness, fence and planted-control scripts in full; every number
matches `results.txt`. The engine identity for the candidate
`X = rho_u D_v - rho_v D_u` checks by hand from
`rho(uv) = 3^{b_v} rho_u + 2^{|u|} rho_v` and
`D(uv) = 2^{|u|} D_v + 3^{b_v} D_u`; `X(u, v)` is nonetheless undefined in
the subject, so the ENGINE sentence cannot be checked as stated.

**Why refuted-as-stated is the right verdict word.** The frozen statement
field contains an assertion that is false with an exact, rerunnable witness
(the escape sentence), a THEOREM label over an infinite family with no proof
anywhere in the subject (the checklist's "finite verification cited as more
than base-case coverage", demotion on sight), an engine sentence whose
central object is undefined, and inventory paragraphs naming undefined
objects. The reviewer correctly distinguishes this from a disproof of the
inequality TP: TP is not disproved, no counterexample exists in any range
searched, and its standing is "proof absent; statement unresolved". That is
exactly the distinction the law requires. The card body (outside the
reviewer's subject, read by me as grader) confirms the picture: it says the
grid "is a spot check of the adopted statement, not a proof" and that the
claim was "adopted from the source row of record" with its verification
"standing this tree records but cannot warrant". A `status: proved` with no
proof accessible in the repository is not warranted under the self-contained
corpus and tier honesty conventions.

**Verifier quotation (grader's check, not the reviewer's).** The card's
statement notes say the source row "carries an independent fresh-context
adversarial verification THERE (its Tier 1...)". No frozen report in this
tree supports that sentence; the card itself says the tree cannot warrant
it. It must not be leaned on for standing.

**Dependencies.** L1 is declared and not consumed by any clause (I agree with
finding 9: the statement is self-contained on `T_c`). Frozen row as of
2026-09-18T14:25:53Z: proved, tier 1, `Collatz.L1.claim`. Live row in the
main checkout of the repository as it stood on 2026-09-18T19:46:23Z: proved,
tier 1, no stale mark. No (e) issue either way. No claim in the frozen tree
declares L411 in `depends_on`; the pages that mention it are the g0_cycles
chapter index, `theory/wall/_index.md`, and three library cards
(Halbeisen-Hungerbuhler 1997, Knight 2026, Rhin 1987) holding the owed
literature-pass hooks.

## 4. Grade

**PASS.** The report meets the full contract, its independence is intact
(one exposure, ruled immaterial above), and its verdict is warranted by what
I checked: the escape sentence is false with a rerunnable witness, the
THEOREM has no proof in the subject and only base-case finite coverage, and
the inequality TP is correctly left unresolved rather than marked disproved.

## 5. Tier

**No tier asserted.** The verdict is refuted-as-stated, so this PASS is not a
tier-1 acceptance. The standing the record warrants for L411 is: the
inequality TP open (conjecture; proof absent; not disproved), tier 0, with
the finite grid retained as base-case coverage; the consequence sentence
"the known cycles escape exactly through the |D| = 1 Catalan fence" refuted
with the 17-cycle witness.

## 6. Conditions for filing and integration

1. Correct `status` and standing prose to what the record warrants (section
   5); reconcile the chapter-index and wall sentences and the card's
   Significance paragraph, which repeat the false escape sentence. Repair or
   remove that sentence; define `X(u, v)` or drop the ENGINE sentence; move
   the inventory and caveat paragraphs out of the statement field or define
   their terms; if the finite check is kept, describe it as base-case
   coverage and extend it to the trivial words `0` and `1`, which the
   statement's own formula admits and the grid omits.
2. Preserve the reviewer's independent code and witness with the filed
   record under the claim's `evidence/verify/` (at minimum `defs_check.py`,
   `known_cycle_factor.py`, `known_cycle_powers.py`, `route_a_mediant.py`,
   `route_b_interval.py`, `fence_and_grid.py`, `planted_control.py`); a
   scratch-only implementation does not satisfy the recomputation
   requirement. The grader script may be filed alongside. Rewrite the rerun
   lines to repository-relative paths and strip the scratch paths and any
   session identifiers from the filed copies; the mathematical checks stay
   unchanged.
3. Record the exposure and the materiality ruling of section 2 on the filed
   record's index page and in the card's Standing paragraph, naming reviewer
   and grader by role and model only.
4. Reassess consumers by what they actually read. No claim declares L411 as a
   premise; the chapter index, the wall page and the three library cards
   should stop describing TP as a proved theorem.
5. The verdict words are to be carried in full wherever filed:
   refuted-as-stated for the statement field, with TP itself "proof absent;
   statement unresolved".

## 7. Minor observations on the report (not affecting the grade)

- Attack 3 says the `{1, 2}` and `{5, 7, 10}` factorizations are excluded
  "by the same-sign clause, not by the fence clause". Read literally, the
  author's program would also skip them on `|du dv| < 2`; the reviewer's
  reading treats the fence clause as conjoined with the same-sign clause, as
  the statement phrases it. Either way the escape sentence fails on the
  17-cycle, so the verdict does not depend on this point.
- Finding 4's remark about "the assignment's remark that the bound is
  stronger than non-integrality" refers to assignment text I did not see; the
  mathematical content (the bound is equivalent to non-integrality) is
  correct and verified.
