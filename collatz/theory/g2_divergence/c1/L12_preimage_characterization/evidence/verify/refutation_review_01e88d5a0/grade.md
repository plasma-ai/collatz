---
name: theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/grade
title: Grade of the L12 whole-claim refutation-charge review
desc: |
  Grade of the L12 refutation-charge whole-claim review at subject revision
  01e88d5a0 by a separately spawned fresh-context session (Claude Fable
  5.1): contract and independence checks (existence and identical/different
  exposures ruled immaterial), hand re-derivations of the odd branch and of
  Corollary B, a third-route brute enumeration, reruns of the author
  evidence, the reviewer's legs and the six plants; grade PASS, verdict
  refutation-failed confirmed, tier 1 accepted with filing conditions.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# Grade of the L12 whole-claim refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this grading
assignment. Read for the grade: `wiki/verification.md` (Independence and
the assignment; Exact subjects and durable evidence; Report contract;
Independent routes and repeated review; Grading and claim standing; Audit
checklist), `wiki/anatomy.md` "Tiers", the report, the extraction folder,
the reviewer's work folder, and at revision `01e88d5a0` the L12 card, proof,
evidence index and evidence program, `collatz/standing.md` (L12 row),
`collatz/lemmas.md` (L12 row), `tools/core/harness.py` and
`tools/core/maps.py`. The grader is not blind and may read the card.

- **Report graded:** `report.md` in this folder
  (`collatz/theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/report.md`;
  reviewer: fresh-context session, Claude Fable 5.1). When filed, the
  record cites the report by its repository-relative path under the claim's
  `evidence/verify/`.
- **Subject:** L12 at revision `01e88d5a0`
  (`01e88d5a0095d98557da460abc3b43cf79eda510`), paths
  `collatz/theory/g2_divergence/c1/L12_preimage_characterization/_index.md`
  (statement field), `_proof.md`, `evidence/_index.md`, `evidence/main.py`;
  standing row in `collatz/standing.md`. A read-only worktree at that
  commit, clean before and after grading.
- **Review type:** refutation-charge whole-claim review (no Lean
  declaration exists for L12; the card's `lean:` field is empty). Not a
  fidelity audit.
- **Verdict under grade:** refutation-failed.

## Grade: PASS

## Tier asserted: 1

Under `wiki/verification.md` (Independence and the assignment) a PASS grade
on a refutation-charge whole-claim review whose verdict is refutation-failed
is the tier-1 acceptance. This grade is that acceptance for L12 at
`01e88d5a0`. The card records tier 1 citing this grade and asserts none of
its own. Tier 2 is not asserted: no kernel proof exists, so the tier-2 law
does not apply.

## (1) Contract check — every part present

| Contract part | Present | Where in the report |
| --- | --- | --- |
| Subject block: reviewer role and independence facts | yes | Subject, first bullet |
| Subject block: frozen commit and repository-relative paths | yes | Subject, revision and paths bullets (full hash given) |
| Subject block: exact claim scope and convention | yes | Subject, "Exact claim scope and convention" (whole statement field, `[map: C]`, no separate conventions paragraph) |
| Subject block: independent reasoning, code location, rerun instructions | yes | Subject, last bullet (`leg_inversion.py`, `remark_3adic.py`, plants, exact rerun lines) |
| Independence section (separation, allowed vs read, subject unchanged, exposure) | yes | Independence, four bullets |
| (a) Restatement | yes | preserves "for every positive integer m", domain Z_{>=1}, both consequences, the map convention |
| (b) Checklist verdicts, item by item | yes | all 7 canonical modes, all 12 named patterns, the Collatz-specific item, and the two neighboring disciplines; each marked present / not present / inapplicable |
| (c) Weakest steps re-derived (up to three) | yes | three: odd branch, exactness and distinctness, Corollary B |
| (d) Strongest attack | yes | the m == 1 (mod 6) trap; six planted defects |
| (e) Dependencies with the reading used | yes | none consumed; L14 classified mention-only from the frozen proof bytes; single reading, nothing pending |
| Attacks | yes | "Attacks run", ten numbered |
| Numbered findings | yes | five, each with severity and load-bearing status |
| Dependency standing read | yes | table from `standing_rows.md` at 01e88d5a0 |
| Verdict spelled in full | yes | "refutation-failed" |
| Limitations | yes | six bullets |
| Independence facts | yes | closing section |

No part is missing. Headings are identifiable. The report is not void.

Grader checks on the subject block's claims: the extracted `statement.md`
is byte-identical to the card's `statement:` field at `01e88d5a0` (the
reviewer could not make this comparison and disclosed it; it is resolved
here). The card at that revision has no `**Conventions**` or `**Scope**`
paragraph, so the extraction's "none found" note is correct. `_proof.md`,
`evidence/_index.md` and `evidence/main.py` in the extraction are identical
to `git show 01e88d5a0:<path>`. `standing_rows.md` matches the L12 row of
`collatz/standing.md` at that revision (proved, tier 0, no stale mark). No
`evidence/verify/` folder exists under L12 at `01e88d5a0`, and the evidence
index carries no sentence recounting an earlier review, so the extraction's
cut is the one the law prescribes.

## (2) Independence check

- **Separation.** The reviewer states fresh context, only this assignment,
  no messages sent or received, no delegation, no subagents. Nothing in the
  report contradicts this.
- **Read set within the allowed set.** Disclosed reads: the five extraction
  files, `wiki/verification.md`, `wiki/anatomy.md` "Tiers" plus its heading
  list, and named files under `tools/`. All are allowed material.
- **Exposures disclosed.** (i) `git cat-file -e` existence checks on the L12
  and L14 card paths; (ii) `cmp` of three subject files against the frozen
  commit printing only identical/different; (iii) `grep '^#'` over
  `wiki/anatomy.md` for headings. **Materiality ruling:** immaterial by the
  content test. An existence bit and an identical/different bit carry no
  mathematical content; the anatomy headings carry none about L12. Nothing
  in the report could only have come from excluded material: the report
  never refers to the card's Significance, Standing or Roadmap text, to the
  earlier review the card's Standing describes, to L13 or L36, or to any
  research page. Every fact it uses (the cousin 3n-1 mirror, the 3-adic
  Remark, the L14 mention) traces to the frozen proof page or evidence
  files, which are inside the extraction. No attack direction follows
  excluded material.
- **Frozen subject unchanged.** Confirmed: the worktree HEAD is
  `01e88d5a0`, `git status --short` is empty before and after grading, and
  the three subject files match the commit.
- **Interpreter.** The reviewer used `python3` 3.13.12 with `PYTHONPATH`
  set to the worktree so `tools` resolved to the frozen copy; the grader
  did the same and confirmed `tools.__file__` under the worktree.

Independence is met.

## (3) Mathematical core — grader spot-checks

Not taken on trust. The grader re-derived the two load-bearing steps and
reran every program.

**Step 1 (odd branch iff m == 4 (mod 6)), re-derived.** An odd preimage is
n = 2t+1, t >= 0, with 3n+1 = 6t+4 = m; so m == 4 (mod 6) and m >= 4.
Conversely m = 6t+4 gives (m-1)/3 = 2t+1, odd, >= 1, mapping to m. Over the
six residues r mod 6, the values 3n+1 for odd n (n == 1, 3, 5 mod 6) are
4, 10, 16 mod 18, all == 4 mod 6, so only r = 4 is realized. The trap
r = 1: (m-1)/3 = 2t is an integer but even, and C(2t) = t != 6t+1; at m = 1
it is 0, outside Z_{>=1}. The reviewer's derivation (section (c) 1) is
correct and complete.

**Step 2 (Corollary B), re-derived.** The residues mod 18 that are 4 mod 6
are exactly 4, 10, 16. With m = 18s + r, n = (m-1)/3 = 6s + (r-1)/3 =
6s+1, 6s+3, 6s+5; so n mod 6 = 1, 3, 5 respectively, a bijection. Modulus
18 is not vacuous (m = 4 and m = 10 agree mod 6 but give n = 1 and n = 3).
The reviewer's derivation (section (c) 3) is correct.

**Exactness and distinctness.** At most one preimage per parity class
(even: n = 2m forced; odd: n = (m-1)/3 forced); 2m even and (m-1)/3 odd, so
distinct. Correct.

**Grader program** (`grader_check.py`, beside this grade, standard library only,
brute enumeration of {n in [1, 2m] : C(n) = m} — a third route distinct from
both the author's forward scan and the reviewer's backward inversion): set
formula for m <= 20000, consequence (A) and (B) on the brute sets, the
residue argument over all r mod 6, the r = 1 trap for 50 values, the mod-18
table symbolically, and edge cases m = 1 -> {2}, m = 4 -> {8, 1},
m = 7 -> {14}. All pass, exit 0.

**Author evidence rerun** from the frozen worktree with the verbatim rerun
line: `--quick` exit 0, 8 checks, 0.14 s wall; full exit 0, 8 checks,
1.34 s wall; `--bogus` exit 2. These match the report's numbers exactly.
`Checker.finish` returns 0 iff `passed`, and `passed` requires at least one
check and no failures, as the report states.

**Reviewer's independent leg rerun:** `python3 leg_inversion.py 200000`
exit 0, 16 `[ok]` lines, 0 `FAIL`. Imports are `sys` and `fractions` only;
C is defined locally; the route is backward inversion with divisibility and
parity tests, structurally different from the author's forward scan, as
the law for independent routes requires. `remark_3adic.py` exit 0.

**Plants A–F:** each is a single-line mutation of the frozen `main.py`
(grader diffed every plant against the author program); each exits 1 in
`--quick`. The failure pattern matches the report: A, C, D, E, F fail only
the two set-equality checks; B fails only the two table checks. The
report's Finding 1 (legs 2–4 are bound to the relation only through leg 1;
the first clause of `branch_ok` is tautological given `formula_preimages`)
is confirmed by reading the code: `len(expected) == 2` holds iff
`m % 6 == branch_residue` by construction, since 2m and (m-b)//3 never
coincide. The harness verdict stays sound because leg 1 checks
`scanned[m] == expected` for every m <= bound against the recomputed
relation. The finding is minor and not load-bearing, as the reviewer
graded it.

**(e) Dependencies.** Confirmed from the frozen proof bytes: the only
`L<n>` reference is L14 in the Remark; the Claim, Corollary A and
Corollary B use only the definition of C and integer arithmetic.
`depends_on: []` is correct. No premise row exists to read at filing;
nothing is pending.

**Verdict warranted.** The statement field of L12 at `01e88d5a0` is true
for every m in Z_{>=1}, the supplied proof is complete, the evidence
re-executes green from the frozen bytes, and the reviewer's attacks are
serious (an independent route covering all m by residue certificate plus
finite checks to 2*10^5, six mutation controls, edge-case handwork, and the
consequence sentences attacked as their own surfaces). refutation-failed is
the right verdict.

## (4) Findings on the review itself

None that affect the grade. The report's five findings are accurate. Two
are worth carrying into the filed record:

1. Finding 1 (tautological clause in `branch_ok`; legs 2–4 anchored only
   via leg 1) is a real evidence-hygiene observation under "A harness leg
   with no failing input is decoration". It does not bear on the claim or
   on the verdict, because leg 1 binds the closed form to the recomputed
   relation and the algebraic proof covers all m. Tightening leg 3 to test
   `scanned[m]` rather than `expected` would remove the tautology; this is
   an author or integrator improvement, not a condition of the tier.
2. Finding 2 ("backward C-tree" undefined; the preimage graph contains the
   cycle 1 -> 4 -> 2 -> 1) is informational. The surrounding sentence fixes
   the meaning (branching = two preimages).

## (5) Conditions

The tier-1 acceptance takes effect when the integrator files the record:

1. File under
   `collatz/theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/`:
   the report, this grade, and the reviewer's independent code
   (`leg_inversion.py`, `remark_3adic.py`, and the six plants or their
   one-line diffs) with the rerun lines the report states. A scratch-only
   leg does not satisfy the recomputation requirement; the filed copies do.
   Strip session and harness names; keep roles and models.
2. The card's Standing paragraph must characterize THIS review (backward
   inversion to 2*10^5, brute filter to 3000, residue-class certificate over
   all m, symbolic mod-18 table, six planted defects, 3-adic Remark for
   j = 1..5) and cite the report and this grade by repository-relative
   path. It must not reuse the card's present description of an earlier,
   unretained review (random-m census at 10^9 to 10^15, mod-18 to 10^7,
   3-adic depth 4); that review is not this one and confers no tier.
   "Verifier quotations are claims": the grader will treat a mismatch
   between the new Standing text and the filed report as a defect.
3. Reconcile the Roadmap in the same change: the "Tier 1 needs a retained
   record" item closes; the `Collatz.L12` formalization item stays open.
4. Record the exposure and ruling on the filed record's index page and in
   the card's Standing paragraph: existence checks on the L12 and L14 card
   paths and identical/different comparisons only; ruled immaterial by the
   content test above.
5. Set the card's `tier:` to 1 citing this grade; the card asserts no tier
   of its own. `depends_on` stays empty; no premise standing needs to be
   read at filing.
6. Disclose Finding 1 in the filed record as a minor evidence-hygiene
   finding; no code change is required for the tier. If the author later
   tightens leg 3, the evidence index says so and the acceptance stays in
   force (the statement and proof are unchanged).

Grader work retained beside this grade (`grader_check.py`, `leg_out.txt`).
Nothing under the worktree or the main checkout was created, edited or
deleted.
