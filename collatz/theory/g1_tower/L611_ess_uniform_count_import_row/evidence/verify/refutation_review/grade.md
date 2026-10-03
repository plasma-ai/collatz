---
name: theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review/grade
title: Grade of the L611 post-repair verification report
desc: |
  Grade of the L611 post-repair refutation-charge review by a separately
  spawned fresh-context session (Claude Fable 5.1): contract and independence
  checks of the report recovered from git history, the grader's own
  re-derivation of the ESS transcription, the carrier seam and the B_W
  substitution against the held sources, reruns of the reviewer's leg and of
  the author evidence at the pin and as of 2026-09-18; grade PASS, tier 1
  asserted, in force under five refiling conditions.
tags: []
sources: []
created: 2026-09-18T04:20:00Z
updated: 2026-09-18T04:20:00Z
---

# Grade of the L611 post-repair verification report

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Role facts: distinct from the author of L611 and from the reviewer; given
only this grading assignment; read the repository read-only as of
2026-09-18 and the review materials from git history; edited nothing
under the repository.

## Subject and report identity

- Report graded: `.fractal/<the reviewer's node>/REPORT.md` as it stood on
  2026-07-31, sections Header, Independence, L611 (a) Restatement, L611 (b)
  Checklist, L611 (c) Weakest steps, L611 (d) Strongest attack, L611 (e)
  Dependencies, L611 Verdict, and Batch ordering (for L611's position
  only).
- Reviewer's disjoint leg:
  `.fractal/<the reviewer's node>/harness/verify_l611_repair.py` as it
  stood on 2026-07-31 and
  `.fractal/<the reviewer's node>/harness/README.md` as it stood on
  2026-07-31.
- Reviewer: the fresh-context reviewer of the post-repair pass (model not
  disclosed in the report).
- Subject as reviewed: the tree as it stood on 2026-07-30T23:11:06Z,
  path `math/g1_tower/L611_ess_uniform_count_import_row/_index.md`
  and the complete `evidence/` tree beneath it (no `_proof.md`
  exists).
- Subject today: the tree as it stood on 2026-09-18, path
  `collatz/theory/g1_tower/L611_ess_uniform_count_import_row/_index.md`.
- Statement freeze check: the `statement:` front-matter field at
  `math/g1_tower/L611_ess_uniform_count_import_row/_index.md` as it stood
  on 2026-07-30T23:11:06Z equals the `statement:` field at
  `collatz/theory/g1_tower/L611_ess_uniform_count_import_row/_index.md` as
  it stood on 2026-09-18 byte for byte (29 lines each; `diff` empty). The
  graded review therefore covers the statement that stands today. Card
  prose outside the statement changed between the two commits (source pins
  became library-card links, the standing section was updated, the author
  evidence driver was reduced from nine checks to seven when the digest
  checks moved to library-card provenance lines); the seam audit,
  specialization interface, and scope text are unchanged in substance, and
  the reviewer's leg passes on both cards.
- Contract in force at the pin: `wiki/nodes/verify.md` as it stood on
  2026-07-30T23:11:06Z, sections "Report contract" and "Audit checklist".
  The current `wiki/verification.md` as of 2026-09-18 postdates the
  review; where its checklist is longer, this grade says so and applies
  the added items itself.

## Grade

**PASS.**

## Tier asserted

**Tier 1.** This is a refutation-charge whole-claim review whose L611
verdict is refutation-failed, spelled in full, and whose report meets the
contract; under the tier law in `wiki/anatomy.md` and the grading rule in
`wiki/verification.md`, this PASS is the tier-1 acceptance. The card
records the tier citing this grade and asserts none of its own. The
acceptance is in force only under the conditions below.

## (1) Contract check

Every required part is present for L611.

- Subject identification: the Header names the pin (the tree as it stood
  on 2026-07-30T23:11:06Z), states that subjects were read from a
  `git archive` of that tree and never from a working tree,
  and lists L611's rooted paths (the card and the complete `evidence/`
  tree including `evidence/verify/`). It names the harness location.
- (a) Restatement: present, in the reviewer's own words, preserving the
  algebraically closed characteristic-zero field, `n >= 1`, finite rank
  `r`, nonzero coefficients, nondegeneracy over nonempty
  `I ⊆ {1,...,n}`, uniformity in the coefficients but not in `n` or `r`,
  the separate Evertse-Gyory precursor with its non-explicit `n > 2`
  qualification, the `n = r = 2W+1` substitution with `B_1 = exp(4·18^9)`,
  the count-only scope, and the consumer's owed obligations. It also
  restates the card notes as claim surfaces.
- (b) Checklist: sixteen items, one per bulleted mode and named pattern of
  the checklist in force at the pin (eight canonical modes including the
  2-adic item, eight named patterns), each with an explicit verdict;
  inapplicable modes are marked, not skipped. The two pointed-elsewhere
  disciplines are addressed. The checklist of 2026-09-18 adds four named
  patterns the report does not itemize: extremal claims audited in the
  claim's own units, a composition inherits its unproved premises,
  verifier quotations are claims, and a gate that reads caches is
  defective. I checked each against L611 myself. None bites: the card
  asserts no extremum of its own (the cited lower bounds are described as
  fences and are not the row's claim); the row composes nothing and states
  the consumer's obligations explicitly; the card's two quotations of the
  prior verdict match
  `.fractal/<the pre-repair reviewer's node>/REPORT.md` as it stood on
  2026-07-30T23:11:06Z verbatim (its L611 checklist entry and its L611
  Verdict), and its paraphrase of this report's verdict matches the L611
  Verdict text; both evidence programs re-execute their generators and no
  gate parses cached output.
- (c) Weakest steps: three, re-derived (source transcription and seam;
  the specialization including monotonicity of the bound in the rank
  parameter; the count-only scope).
- (d) Strongest attack: the pre-repair refutation replayed against the
  repaired bytes with independently retrieved, digest-matched sources and
  independent text extraction, plus an attack on the evidence's "source
  identity" scope sentence; the disjoint leg is named and its route
  disjointness explained (semantic source-text audit, repeated
  multiplication, closed-form anchor generation, against the author's
  direct power and forward orbit walk).
- (e) Dependencies: `depends_on` empty; the three theorems are published
  sources, not ledger rows; L591, L580 and L5 appear only in contextual
  notes; the live ledger reading at filing is recorded. Batch ordering
  places L611 third with no batch-internal premise.
- Verdict: refutation-failed, written in full.
- Independence facts: present (see (2)).

## (2) Independence check

Judged from the report's Independence section and Header disclosures.

- Separation from authorship: the review ran as a distinct assignment in
  its own isolated worktree, reading the subject only from a `git archive`
  of the pin. The reviewer is not the author and did not build on the
  subject.
- Allowed material actually read: the five pinned rows' cards, proofs and
  evidence trees; the pinned ledger; the two prior review reports the
  assignment named (the earlier refutation whose repair this pass
  re-verifies, and the prior repair-wave report); and the three published
  source PDFs, freshly retrieved and matched to the card's digests. This
  is inside the commissioned read set. Reading the prior refutation report
  is the second-cycle exception the contract allows, not a contamination.
- Frozen subject unchanged: the pin still resolved as a commit at each
  filing check and a fresh archive compared byte-identically with the
  extraction. I confirmed the pin resolves today and that its statement
  field equals today's.
- Excluded communication or search exposure: none disclosed. The report
  records zero inbox arrivals, two auto-wired subscriptions removed before
  any feed read, and outbound-only signals. It discloses one deviation
  from the "merge-base unmoved" isolation fact: the merge-base moved from
  the pin to the reviewer's own seed commit of 2026-07-30T23:14:47Z. I
  checked that commit: its sole parent is the pin, and its diff touches
  only the reviewer's own node directory. The deviation is benign
  and was disclosed, so it does not void the review.
- Model: not disclosed for the reviewer; the contract makes this optional.
- Defect of form, not of independence: the report identifies the reviewer
  by a vehicle label rather than by role, and carries signal identifiers.
  Under the git-identity convention such names are removed when the record
  is filed in place; this is a refiling condition below.

## (3) Mathematical check

I did not take the verdict on trust. I re-derived the two load-bearing
steps of the import row against the card as of 2026-09-18 and the held
sources, and reran the reviewer's leg.

### Step 1: the ESS uniform count bound (transcription)

I extracted text from the three PDFs held on the library cards as of
2026-09-18 (the Evertse--Schlickewei--Schmidt 2002, Evertse 2004 and
Evertse--Gyory 1988 PDFs, the files the cards hold, whose digests equal
the harness's expected values) with `pdftotext -layout` and read the
relevant passages.

- Annals primary, pages 1-2: "Let K be an algebraically closed field of
  characteristic 0"; `Γ` a subgroup of `(K*)^n`; equation (1.1)
  `a_1 x_1 + ... + a_n x_n = 1`; "A solution x of (1.1) is called
  non-degenerate if no subsum of the left hand side of (1.1) vanishes,
  i.e., if Σ_{i∈I} a_i x_i ≠ 0 for every nonempty subset I of {1,...,n}";
  Theorem 1.1: "Suppose Γ has finite rank r. Then the number
  A(a_1,...,a_n;Γ) of non-degenerate solutions x ∈ Γ of equation (1.1)
  satisfies the estimate (1.2) A(a_1,...,a_n;Γ) ≤ A(n,r) =
  exp((6n)^{3n}(r+1))"; the next paragraph: "Our bound (1.2) depends only
  upon the dimension ... and upon the rank r". The card's statement
  matches this exactly: field, group, equation, nondegeneracy convention,
  constant, and coefficient-uniformity.
- Evertse 2004 carrier, page 2, equation (1.3): "Σ_{i∈I} a_i x_i ≠ 0 for
  each non-empty subset I of {1, . . . , r}". The carrier literally prints
  `r`; the card's seam disclosure is accurate, and its reading of the slip
  as typographical is forced by the `n`-term sum. The carrier's passage
  also opens "Now let n ⩾ 3", which the card does not import; the card's
  `n >= 1` comes from the Annals, correctly. The carrier's Rémond sentence
  (`2^{n^{4n^2}(r+1)}`, `n ⩾ 3`) matches the card's named-not-imported
  note.
- Evertse-Gyory 1988, pages 329-331: field a finitely generated extension
  of `Q`, `n ≥ 1`, coefficients in `K*`, unknowns in a finitely generated
  subgroup of `K*`, nondegeneracy over nonempty `J ⊆ {1,...,n}`;
  "THEOREM 1. The number of non-degenerate solutions of (1) is at most
  C_1 = C_1(n, Γ), where C_1 is a number depending only on n and Γ"; "for
  n > 2 we are not able to make explicit the bound C_1". The card's
  `F`, `G`, `C_1(n,G)` and "not explicit for general n > 2" match; the
  letters differ from the print (`K`, `Γ`), which the card discloses as
  the paper's "own, narrower notation". No defect.
- Algebraic-closure step: solutions are counted in `Γ` itself, and `Γ`
  keeps its rank inside `(K̄*)^n`, so embedding a characteristic-zero
  field in its algebraic closure neither adds nor loses counted solutions
  nor enlarges `r`. The card's "harmless" sentence is correct.

### Step 2: the bridge specialization `B_W`

With `n = r = 2W+1`, the ESS exponent `(6n)^{3n}(r+1)` becomes
`(6(2W+1))^{3(2W+1)}(2W+2)`, which is the card's `log B_W`. I computed
both sides independently in Python integers for `W = 1..4`; they agree,
and they agree with the constants in the adopted keeper leg. At `W = 1`:
`6·3 = 18`, `3n = 9`, `r+1 = 4`, so `log B_1 = 4·18^9 = 793437161472`,
as the card says. The exponent is strictly increasing in `r` at fixed
`n`, so a consumer whose group has rank at most `2W+1` is covered by
`B_W`; the report's weakest-step 2 says this and it is right. A wrong
substitution `r = n-1` gives `595077871104 ≠ 4·18^9`, so the constant is
sensitive to the rank term. The card presents the substitution as
arithmetic only and leaves group membership, rank, nondegeneracy and
injection to the consumer; nothing more is claimed.

### Reruns

Recovered leg, written to
`collatz/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review/`
and run with its inputs reconstructed from the repository: the card as
of 2026-07-30T23:11:06Z (and separately as of 2026-09-18), the three
library PDFs, and `pdftotext -layout` extractions of them.

| Run | Result | Exit |
| --- | --- | --- |
| green, card as of 2026-07-30T23:11:06Z | `checks: 9/9`, `RESULT PASS` | 0 |
| green, card as of 2026-09-18 | `checks: 9/9`, `RESULT PASS` | 0 |
| `--mutation seam-hidden` | 8/9, `repaired_card_discloses_carrier_seam` FAIL | 1 |
| `--mutation rank-off-by-one` | 8/9, `B1_specialization` FAIL (value 595077871104, `rank_plus_one=3`) | 1 |
| `--mutation carry-sign` | 8/9, `standing_boundary_family_normalization` FAIL, `first_failure=2^64-1` | 1 |

The exit codes and named first failures match the README's statements.
Each leg has a named failing input; none is decoration.

Reproducibility notes, rerun verbatim from committed bytes:

- Pinned author evidence (as it stood on 2026-07-30T23:11:06Z, extracted
  to scratch with the ESS PDF placed at the pin's library path): default
  run printed nine `PASS` lines, the literal
  `SKIPPED optional frozen E-G/carrier bytes` line,
  `real-hop battery: 3106 hops`, `log B_1 exponent: 793437161472`, exit
  0. With `--frozen` and the two optional files under the manifest's
  names: ten `PASS` lines, exit 0. This is exactly what the report's
  checklist item 13 claims.
- Author evidence as of 2026-09-18 (`--output` redirected to scratch):
  seven `PASS` lines, 3106 hops, `log B_1 exponent: 793437161472`, exit 0.
- Adopted keeper leg as of 2026-09-18 (unchanged from the pin except
  one comment word), run from a scratch copy with the documented line:
  `checks: 9/9`, `RESULT PASS`, exit 0; mutations `rank-two`, `n-ge-3`,
  `carry-sign` each print `RESULT FAIL` and exit 1, as
  `evidence/verify/_index.md` states.

The worktree remained clean throughout.

### Dependency reading at grading

`depends_on: []` at both 2026-07-30T23:11:06Z and 2026-09-18. The ledger
row for L611 as of 2026-09-18 reads `proved`, tier 1, no `lean`, no
stale mark. No ledger row is consumed as a premise: the three theorems
are published sources, and L591, L580 and L5 are contextual mentions
whose assertions the import does not use. The report's (e) reading is
correct and remains correct today.

## (4) Verdict on the review

The report meets the contract in force at the pin and, on the four items
the current contract added, the grader's own check finds nothing that
bites. The reviewer was fresh-context and read only the commissioned set.
The refutation-failed verdict is warranted: the statement transcribes the
Annals primary exactly, the carrier seam is disclosed truthfully, the
Evertse-Gyory precursor is transcribed within its own scope, the `B_W`
substitution is exact arithmetic that I recomputed, every reproducibility
note reran as stated, the disjoint leg fails on its named inputs, and no
load-bearing dependency exists. Grade PASS.

## (5) Conditions on the tier-1 acceptance

1. Refile the record into the repository. The acceptance is in force only
   when the review and this grade live under
   `collatz/theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/`
   with date-and-path provenance: the report as
   `.fractal/<the reviewer's node>/REPORT.md` as it stood on 2026-07-31
   (L611 sections, Header, Independence), the leg as
   `.fractal/<the reviewer's node>/harness/verify_l611_repair.py` as it stood
   on 2026-07-31 with its `README.md`, and the subject as
   `math/g1_tower/L611_ess_uniform_count_import_row/` as it stood on
   2026-07-30T23:11:06Z (card and evidence tree). Until then the card's
   `tier: 1` rests on a record that exists only in an out-of-tree runtime
   directory in git history.
2. Scrub the refiled record per the git-identity convention: remove the
   vehicle label used as the reviewer's identity and the signal
   identifiers, keeping subject revision, paths, scope, dates and verdict.
   Name the reviewer as the fresh-context reviewer of the post-repair pass
   and the grader as a separately spawned fresh-context session, Claude
   Fable 5.1.
3. Make the reviewer's leg runnable from the repository by mechanical path
   maintenance only: its default paths point at the reviewer's scratch
   (`tmp/pin/...`, `tmp/external_sources_l611/...`). Point the three PDF
   arguments at the library cards (same digests), the card argument at the
   card's own path, and generate or preserve the `pdftotext -layout` text
   inputs; leave the checks unchanged and record the rerun line with the
   exit codes above.
4. Reconcile the card's standing prose in the same change: the "Current
   standing" section opens "Proved as repaired, tier 0" while the front
   matter and its later sentence say tier 1; the Roadmap item for the
   post-repair re-verification is unchecked; the "How to verify" sentence
   still says an independent review "must audit" before consumption. State
   that the reviewed text is the card as of 2026-07-30T23:11:06Z, that the
   statement field is byte-identical as of 2026-09-18, and that the author
   evidence driver was reduced after the review when its digest checks
   moved to the library cards. Cite this report by its git identity rather
   than "its recorded pin".
5. Record reviewer and grader on the card by role (and model where
   disclosed: the grader's is Claude Fable 5.1; the reviewer's was not
   disclosed).

Observation, not a condition: a future review cycle of this row should
itemize the four checklist patterns added after the pin, so that the (b)
coverage is explicit rather than supplied by the grader.
