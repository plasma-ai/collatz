---
name: theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/report
title: L12 whole-claim refutation-charge review
desc: |
  Refutation-charge whole-claim review of L12 at revision 01e88d5a0 by a
  fresh-context session (Claude Fable 5.1): the odd branch, exactness and
  Corollary B re-derived by hand, the preimage sets recomputed by backward
  inversion to m <= 2*10^5 and by brute filter to m <= 3000, a residue-class
  certificate over all m with the mod-18 table symbolic, the 3-adic Remark
  checked for j = 1..5, six planted defects; verdict refutation-failed, five
  findings, none a defect of the statement or its proof.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# L12 whole-claim refutation-charge review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; given only this assignment; read only the frozen extraction,
  the shared package `tools/` and the two law pages named below; no messages
  received or sent; no delegation.
- **Frozen subject revision:** `01e88d5a0` (full
  `01e88d5a0095d98557da460abc3b43cf79eda510`). A read-only worktree of that
  revision has HEAD at that commit with a clean tree;
  `git diff --quiet 01e88d5a0 HEAD -- tools/` is empty.
- **Extraction folder:** a frozen extraction folder in scratch, not filed,
  containing exactly `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `standing_rows.md`. No `premises/` folder is present,
  consistent with an empty `depends_on`.
- **Repository-relative paths the extraction was taken from** (as the files
  name themselves; `statement.md` says "L12 statement field (frozen at
  01e88d5a0)" and the proof and evidence frontmatter carry the wiki names):
  - claim card statement field:
    `collatz/theory/g2_divergence/c1/L12_preimage_characterization/_index.md`
    (statement field only; the card itself was not opened)
  - proof: `collatz/theory/g2_divergence/c1/L12_preimage_characterization/_proof.md`
  - evidence index:
    `collatz/theory/g2_divergence/c1/L12_preimage_characterization/evidence/_index.md`
  - evidence program:
    `collatz/theory/g2_divergence/c1/L12_preimage_characterization/evidence/main.py`
  - standing row: `collatz/standing.md` (the L12 row, as `standing_rows.md`)
- **Subject integrity check:** `git show 01e88d5a0:<path> | cmp -s - <extraction
  file>` reports IDENTICAL for `_proof.md`, `evidence/main.py` and
  `evidence/_index.md`. Nothing was printed from the repository copies; the
  comparison only reported identical/different. `statement.md` is the
  extractor's copy of the card's statement field and could not be compared
  without opening the card (see Limitations).
- **Exact claim scope and convention:** the whole statement field of L12
  quoted in `statement.md`: C is the charter map on Z_{>=1}, C(n) = n/2 (n
  even), 3n+1 (n odd); the preimage-set formula; the distinctness sentence;
  consequence (A); consequence (B); tag `[map: C]`. `status: proved`,
  `tier: 0`, `depends_on: []`. The extraction found no separate conventions
  paragraph; the statement field carries its own conventions.
- **Read set (everything I read):**
  - the five extraction files above, in full;
  - `wiki/verification.md` (full) and `wiki/anatomy.md` section "Tiers"
    (full), plus that page's heading list (`grep '^#'`, headings only);
  - `tools/__init__.py`, `tools/core/__init__.py`, `tools/core/maps.py`
    (lines 1–140: `collatz_c`, `collatz_t`, `syracuse`, `c_step`, `t_step`,
    head of `syr_step`), `tools/core/harness.py` (full: `Checker`,
    `evidence_parser`); a `grep` over `tools/` for import lines and for the
    definitions `c_step`, `t_step`, `Checker`, `evidence_parser` (import
    lines and def lines only); `ls tools tools/core`.
- **Not read:** the L12 card (`_index.md`) beyond `git cat-file -e`
  existence; any other card (L14's card: existence check only, not opened);
  any research page; any `evidence/verify/` folder; any review or grade;
  `collatz/lemmas.md`; anything else in the tree. No tree search was run.
- **Independent reasoning and code:** re-derivations are in sections (c) and
  (d). Reviewer code is retained in this folder,
  `collatz/theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/`:
  `leg_inversion.py` (independent leg, standard library only, no `tools`
  import), `remark_3adic.py` (check of the proof-page Remark), and
  `plants/plant_[A-F]_*.py` (planted-defect copies of the author program).
  Rerun, from this folder: `python3 leg_inversion.py 200000` (exit 0
  expected, ~10 s); `python3 remark_3adic.py` (exit 0). Plants: from
  `plants/`,
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 plant_X.py --quick`
  (exit 1 expected for each).

## Independence

- Separation from authorship: the reviewer had no part in constructing L12,
  its proof or its evidence and had no prior context on them.
- Allowed material: the extraction folder, `tools/`, `wiki/verification.md`,
  `wiki/anatomy.md` "Tiers". Actually read: as listed in the read set above.
- Frozen subject unchanged: commit `01e88d5a0` resolves in the worktree; the
  worktree HEAD is that commit; the three subject files the extraction holds
  are byte-identical to the commit's copies; `tools/` is identical to the
  commit's copy.
- Excluded communication or search exposure: none. No messages were received
  during the review. The only repository operations outside the extraction
  were the `cmp` comparisons above and `git cat-file -e` existence checks on
  the L12 and L14 card paths (no content read).

## (a) Restatement

Let C: Z_{>=1} -> Z_{>=1} be C(n) = n/2 for even n and 3n+1 for odd n. For
every positive integer m, the set {n in Z_{>=1} : C(n) = m} equals {2m} when
m is not congruent to 4 modulo 6, and equals {2m, (m-1)/3} when m is
congruent to 4 modulo 6; in the second case (m-1)/3 is an odd integer, is at
least 1, and differs from 2m. Consequently (A): every m has exactly one or
exactly two preimages; exactly two happens precisely when m is congruent to 4
modulo 6; such m are even and congruent to 1 modulo 3; an odd m, or an m
divisible by 3, has exactly one preimage. (B): if m is congruent to 4 modulo
6 and n = (m-1)/3, then n modulo 6 is a function of m modulo 18, namely m
congruent to 4, 10, 16 modulo 18 gives n congruent to 1, 3, 5 modulo 6
respectively. The map is the charter map C (not the Terras or Syracuse map).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present / inapplicable.** No density
  language; the statement is exact for every m and the proof is a complete
  parity case split.
- induction presupposing termination: **inapplicable.** No induction.
- probabilistic or averaging heuristics as proof: **inapplicable.**
- circular use of an equivalent statement: **not present.** The proof uses
  only the definition of C and integer arithmetic; it cites no claim.
- exceptional sets dropped from density arguments: **inapplicable.**
- finite verification cited as more than base-case coverage: **not present.**
  The evidence is bounded (m <= 10^6) and its index says "for every m up to
  the bound"; the infinite statement rests on the algebraic proof, which I
  re-derived (section (c)) and closed independently by a residue-class
  certificate covering all m (leg 2).
- convergence of a relaxed or averaged system: **inapplicable.**

Named patterns:

- Model-class transport instead of entailment: **inapplicable.**
- Uniformity over an infinite family from finitely many instances: **not
  present.** There are no constants; the mod-6 and mod-18 rules are proved
  symbolically in the parameters t and s for all values.
- Extremal claims audited in their own units: **inapplicable** (no extremal
  sentence). The mod-18 table was nonetheless checked in its own units
  (residues), symbolically over every residue class (leg 2).
- Consequence sentences are claim surfaces: **checked; both hold.** (A) and
  (B) were attacked as separate surfaces on the independently inverted
  relation (leg 3) and by symbolic residue arithmetic (leg 2).
- Carry hypotheses actually used: **not present.** The only hypothesis is m in
  Z_{>=1}, which the statement carries; positivity is used and stated.
- A composition inherits its unproved premises: **not present.** No premise is
  consumed (section (e)); the L14 mention is a forward pointer in a Remark.
- Reproducibility notes are claims: **checked; hold.** The stated rerun line
  was executed verbatim from the frozen bytes: `--quick` exit 0, 8 checks,
  0.14 s wall (index: "~0.1 s"); full exit 0, 8 checks, 1.33 s wall (index:
  "~2 s"); bounds 10^4 / 10^6 match the code; "exit 0 = green" holds
  (`Checker.finish` returns 0 only when at least one check ran and none
  failed).
- Verifier quotations are claims: **outside the reviewer's subject** (the
  card's standing text was not read; the grader or integrator checks this).
- Verdict words spelled in full: **complied with** in this report.
- Certified-bracket functions fail loudly: **inapplicable.** Exact integer
  arithmetic only; no numerics or caps.
- A harness leg with no failing input is decoration: **examined; see Finding
  1.** Leg 1 (set equality) fails on every planted relation defect. Legs 2–4
  are computed from the closed form and the constants, not from the scanned
  relation; leg 3's first clause has no failing input by construction. The
  harness as a whole is not decoration because leg 1 binds the closed form to
  the recomputed relation.
- A gate that reads caches instead of re-running: **not present.** `main.py`
  recomputes the forward scan on every run and reads no cached output.

Collatz-specific:

- 2-adic conjugacy misuse: **inapplicable.** The statement and proof are
  about integers under C directly; no shift-space argument appears.

The two neighboring disciplines: no statistical inference occurs (correlated
samples inapplicable); coverage is matched — the evidence covers m <= 10^6
and the proof covers all m.

## (c) Weakest steps, re-derived

1. **Odd branch: an odd positive n with 3n+1 = m exists iff m is congruent
   to 4 modulo 6, and then n = (m-1)/3.** If n = 2t+1 with t >= 0 then
   m = 6t+4, so m is congruent to 4 modulo 6 and m >= 4. Conversely, a
   positive m congruent to 4 modulo 6 is 6t+4 with t >= 0 (the least such m
   is 4), and (m-1)/3 = 2t+1 is an odd integer >= 1 with C(2t+1) = 6t+4 = m.
   The trap is m congruent to 1 modulo 6: there (m-1)/3 = 2t is an integer
   but even, so it is not an odd preimage, and as an even number it maps to
   t, not to m (t = 6t+1 is impossible); at m = 1 it is 0, outside Z_{>=1}.
   So the correct modulus is 6, not 3, and the statement uses 6.
2. **Exactness and distinctness.** Any preimage n is even or odd. Even n:
   n/2 = m forces n = 2m, and 2m is a preimage for every m. Odd n: 3n+1 = m
   forces n = (m-1)/3. Hence at most one preimage per parity class, so
   |C^{-1}(m)| is 1 or 2, and it is 2 exactly when the odd branch is
   realized, i.e. m congruent to 4 modulo 6. 2m is even and (m-1)/3 is odd,
   so they are distinct (also (m-1)/3 < m < 2m).
3. **Corollary B.** m congruent to 4 modulo 6 lifts to exactly the residues
   4, 10, 16 modulo 18 (18 = 3·6, three lifts). With m = 18s + r,
   n = (m-1)/3 = 6s + (r-1)/3 = 6s+1, 6s+3, 6s+5 for r = 4, 10, 16. So n
   modulo 6 is 1, 3, 5 respectively, a bijection {4,10,16} -> {1,3,5}. The
   modulus 18 is not vacuous: m = 4 and m = 10 agree modulo 6 but give
   n = 1 and n = 3.

## (d) Strongest attack

**The m congruent to 1 modulo 3 trap.** I tried to exhibit an m not
congruent to 4 modulo 6 with a second preimage, targeting m congruent to 1
modulo 6, where (m-1)/3 is an integer. It failed: for m = 6t+1 the integer
(m-1)/3 = 2t is even, and C(2t) = t is not m; concretely m = 7 gives 2 and
C(2) = 1, while m = 1 gives 0, which is outside the domain. Independently
of the author's forward scan, a brute-force filter {n <= 3m+3 : C(n) = m}
for every m <= 3000 and a backward inversion (divisibility and parity tests
on each branch equation) for every m <= 200000 both reproduce the closed
form exactly, and the residue-class certificate (leg 2) shows the odd branch
is realized for a residue r modulo 6 iff (r-1)/3 is an odd integer, which
holds only for r = 4. The edge cases m = 1 (preimage set {2}) and m = 4
(preimage set {8, 1}, the odd preimage being 1 on the trivial cycle) hold.

Against the evidence, six planted defects were run in `--quick` mode: (A)
closed-form branch residue changed to 1 modulo 6; (B) table entry 10 -> 3
changed to 10 -> 5; (C) the scanned map changed to 3n+3; (D) forward scan
shortened to n <= N; (E) closed-form odd element shifted by 2; (F) odd n
dropped from the scan. Every plant exits 1. Plants A, C, D, E, F are caught
only by leg 1 (set equality); plant B is caught only by leg 4 (table).

## (e) Dependencies

None consumed. `depends_on` is empty. The proof cites no claim in the Claim,
Corollary A or Corollary B arguments. The only `L<n>` mention in the frozen
proof bytes is L14 in the Remark ("This bookkeeping is made global and exact
in L14"), which points forward to later development and supports no step of
the proof or any sentence of the statement: **mention-only, not an (e)
citation.** The extraction holds no premise statement files, consistent with
this. `standing_rows.md` contains only L12's own row: proved, tier 0, no
`stale` mark. No dependency is pending, so a single reading applies.

## Attacks run

1. Author evidence rerun, verbatim line, `--quick`: exit 0, 8 checks, 0.14 s.
2. Author evidence rerun, verbatim line, full: exit 0, 8 checks, 1.33 s.
   `tools` resolved to the worktree copy (`tools.__file__` printed).
3. Unknown flag `--bogus`: exit 2 (argparse error), as expected.
4. Independent leg 1 (backward inversion, m <= 200000; brute filter,
   m <= 3000; odd-preimage properties incl. C(n) = m and n < m; the
   integer (m-1)/3 is 0 or a non-preimage whenever m is not 4 modulo 6):
   all pass.
5. Independent leg 2 (residue-class certificate over all r modulo 6 with
   exact Fractions; even branch pinned; mod-18 table over every residue
   congruent to 4 modulo 6; bijection check): all pass. This covers all m.
6. Independent leg 3 (edge table m = 1..40 printed with brute preimages;
   m = 1, m = 4, m = 7 singled out; consequence (A) and (B) on the inverted
   relation for m <= 200000; CRT identity 4 mod 6 <=> even and 1 mod 3 over
   all residues; non-vacuity of modulus 18; cousin 3n-1 mirror for
   m < 3000): all pass.
7. Proof-page Remark (3-adic level bookkeeping), exact check for j = 1..5:
   holds (n mod 3^j is determined by m mod 3^{j+1} and not by m mod 3^j;
   2m mod 3^j by m mod 3^j).
8. Planted controls A–F on copies of `main.py`: each exits 1 (see (d)).
9. Reading attack on each statement sentence: preimage formula; "odd
   positive integer distinct from 2m"; (A) each clause; (B) completeness of
   the residue list and the table. No sentence fails.
10. Subject integrity: `cmp` of the three subject files against the frozen
    commit: identical.

## Findings

1. **Evidence hygiene — legs 2–4 are anchored to the relation only through
   leg 1.** Severity: minor. Load-bearing: no. In `main.py` `check_map`,
   `props_ok`, `branch_ok` and `transition_ok` are computed from
   `formula_preimages(m, b)`, `(m - b) // 3` and the constants
   `branch_residue`, `table`, never from `scanned`. The first clause of
   `branch_ok`, `(len(expected) == 2) == (m % 6 == branch_residue)`, is true
   by construction of `formula_preimages` for every m and cannot fail on any
   input. Plants C, D, F (relation corrupted) fail only the set-equality leg
   while legs 2–4 print `[ok]`. The harness verdict is still sound because
   leg 1 verifies `scanned[m] == expected` for every m before the other legs
   are meaningful, and legs 2 and 4 do fail on wrong statement constants
   (plant B). This does not affect the claim.
2. **Undefined term "backward C-tree".** Severity: informational. Load-bearing:
   no. The statement's (A) speaks of "branching in the backward C-tree"
   without defining the tree. The preimage graph of C on Z_{>=1} contains the
   cycle 1 -> 4 -> 2 -> 1 (the odd preimage of 4 is 1), so it is not
   literally a tree. The mathematical content is fixed by the surrounding
   sentence ("exactly one or exactly two preimages ... branching occurs
   exactly at ...") and by the proof's Corollary A: branching means two
   preimages. No refutation surface.
3. **Clumsy parenthetical in the proof's odd-branch paragraph.** Severity:
   cosmetic. Load-bearing: no. "an even value of (m-1)/3 cannot be an odd
   preimage, and it is already covered as no preimage at all: the even
   preimage is 2m alone" reads awkwardly, but the argument is complete: the
   even-branch paragraph shows every even preimage equals 2m, so an even
   value of (m-1)/3 (which is < 2m) is not a preimage. The "Distinctness and
   exactness" paragraph makes the per-parity pinning explicit.
4. **L14 classification.** Severity: none (record). The L14 link in the
   Remark is a forward pointer to later bookkeeping; it is not used by any
   step of the proof and is not a premise. `depends_on: []` is correct.
5. **Proof-page extras verified.** Severity: none (record). The Remark
   (3-adic levels) and the cousin 3n-1 mirror are not in the statement field;
   both were checked and hold (attacks 6 and 7).

No finding is a defect of the frozen statement or of its proof.

## Dependency standing read

From `standing_rows.md` at 01e88d5a0:

| claim | standing | tier |
| --- | --- | --- |
| L12 (the subject) | proved | 0 |

No premises are cited; there are no premise rows to read.

## Verdict

**refutation-failed.** The statement field of L12 at 01e88d5a0 survives the
attacks above: the preimage-set formula, the distinctness sentence,
consequence (A) and consequence (B) are each correct for every m in Z_{>=1},
the supplied proof is complete (parity split, explicit inverse formulas,
positivity handled at m = 1 and m = 4), and the author evidence re-executes
green from the frozen bytes with `tools` at the frozen revision, with every
planted defect detected.

## Limitations

- `statement.md` is the extractor's copy of the card's statement field. I
  could not compare it with the card at 01e88d5a0 without opening the card,
  which the assignment forbids; I reviewed the statement as extracted.
- The finite evidence covers m <= 10^6 only; the claim for all m rests on the
  algebraic proof, which I re-derived, and on my residue-class certificate.
- L14's classification as mention-only is from the frozen proof bytes alone;
  its card was not read.
- The interpreter used was the pyenv `python3` 3.13.12 (typer 0.27.0,
  plasma-wiki 1.4.0). The importable module name of plasma-wiki is `wiki`
  (there is no `plasma_wiki` module); `tools/core/ledger.py` imports
  `wiki.core`. The repository `.venv` was not used.
- "backward C-tree" is undefined in the extraction; I read "branching" as
  having two preimages, the reading the proof's Corollary A states.
- My independent leg was written in a review scratch folder (its filed copy
  is in this folder); filing it under the claim's durable verification home
  is the integrator's step, outside this reviewer's write scope.

## Independence facts

- Fresh context; the reviewer received only this assignment.
- Read only the extraction folder, `tools/` (files listed in the read set),
  `wiki/verification.md`, and `wiki/anatomy.md` "Tiers" (plus its heading
  list).
- No messages sent or received; no delegation; no subagents.
- No tree search; the only repository operations outside the read set were
  `git cat-file -e` existence checks of the L12 and L14 card paths and `cmp`
  of the three subject files against `git show 01e88d5a0:<path>`, printing
  only identical/different.
- Nothing under the worktree or the main checkout was created, edited or
  deleted. All reviewer writes are under the review scratch folder.
