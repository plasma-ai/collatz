---
name: theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L55 as of
  2026-09-18T14:25:53Z: the reviewer's report (verdict refutation-failed;
  four findings, none load-bearing) and the separate grader's grade (PASS;
  the tier-1 acceptance in force from its filing), both by fresh-context
  sessions named by role and model, with the reviewer's attack leg and its
  two logs, the seven planted controls with driver and log, and the grader's
  spot-check with its output; the record L55's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-10-03T01:58:43Z
---

# theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/_index|..]]

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/attacks.py|attacks.py]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/attacks_5000.log|attacks_5000.log]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/attacks_60000_fast.log|attacks_60000_fast.log]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/grade|grade]]: Grade of the L55 refutation-charge whole-claim review as of
2026-09-18T14:25:53Z by a separately spawned fresh-context session
(Claude Fable 5.1): contract and independence checks (extraction diffed
against the frozen bytes, content test against the excluded earlier leg),
hand re-derivations of (a)-(e) and the mirror, a third-route spot-check,
reruns of the author evidence and the reviewer's leg; grade PASS, verdict
refutation-failed confirmed, tier 1 asserted with four filing conditions.

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/mut/_index|mut/]]: The seven planted controls of the L55 review: copies of the frozen
evidence/main.py as of 2026-09-18, each with one line changed (the
charter branch class, the ray sum's + 1, cycle-detected orbits
classified as members, the landing sign, the (a) leg's comparand, the
cousin map's sign, the step cap), written by planted_controls.sh in the
parent folder and each exiting 1 in quick mode.

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/planted_controls.log|planted_controls.log]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/planted_controls.sh|planted_controls.sh]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L55 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): the five clauses, the meta
clause and the 3n - 1 mirror restated and re-derived, ten independent
legs (membership by Brent cycle detection, the counting identity at every
x in [1, 5000], the backward tree tested forward, the residual set
equality) and seven planted controls on the author evidence; verdict
refutation-failed, four findings, none load-bearing.

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/spotcheck.out|spotcheck.out]]: ...

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/spotcheck.py|spotcheck.py]]: ...

***

**Subject.** L55 as of 2026-09-18T14:25:53Z, read from a frozen extraction
of these paths, so that the card body was not read: the `statement:` field
of `collatz/theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index.md`
(clauses (a)-(e), the meta clause and the 3n - 1 mirror clause under the
convention `[map: C; 3n-1 mirror in-statement]`) together with the card's
Conventions paragraph and its "Honesty: what this claim does not say"
paragraph (as `statement.md`, which also carried `depends_on: [L12, L13]`);
`_proof.md`; `evidence/_index.md` with its one paragraph about `verify/`
removed; `evidence/main.py`; the `statement:` fields of
`collatz/theory/g2_divergence/c1/L12_preimage_characterization/_index.md`
and `collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/_index.md`
(as `premises/L12_statement.md` and `premises/L13_statement.md`); and the
L12 and L13 rows of `collatz/standing.md` (as `standing_rows.md`). Beyond
the extraction the reviewer read `wiki/verification.md` in full, the Tiers
section of `wiki/anatomy.md` (lines 275-330 at that revision) and the four
`tools` modules the evidence imports (`tools/__init__.py`,
`tools/core/__init__.py`, `tools/core/dyadic.py`, `tools/core/harness.py`),
located by listing the names under `tools` and `tools/core`; nothing of the
card beyond the extracted paragraphs, no other card, no research page, no
`evidence/verify/` folder (so not the earlier leg `main.py` beside this
folder), no review or grade, no ledger, and no tree search. The grader
diffed the extraction against the worktree of the repository as it stood on
2026-09-18T14:25:53Z: `_proof.md` and `evidence/main.py` byte-identical,
`evidence/_index.md` differing only by the removed `verify/` paragraph,
`statement.md` string-identical to the card's statement field, Conventions
paragraph and Honesty paragraph with nothing else of the card leaked into it.
The extraction is not retained; the subject is the named paths as they stood on
2026-09-18T14:25:53Z.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) restated the five clauses, the meta clause ("every clause
is an identity or an equivalence") and the mirror clause with its named
substitutions, gave every canonical failure mode, every named pattern and
the Collatz-specific 2-adic item an explicit verdict, and returned
**refutation-failed** on the whole statement field. By hand: the per-ray
count in (c) (for odd m <= x the ray R(m) meets [1, x] in exactly
floor(log_2(floor(x/m))) + 1 points because 2^k is an integer; m > x
contributes nothing; 3 | 2^k m iff 3 | m; the rays are disjoint by
uniqueness of the odd part), with the structural check that incrementing x
by 1 changes both sides by the same indicator, so that (c) at every x is
exactly (a) restricted to 3-multiples in counting form; the one-step
equivalence in (e) with the m = 1 edge (C(1) = 4, Cm(1) = 2) and the
residual description (the 3-multiple residual is the landing preimage of
the unit residual); and the never-returns half of (d) by unit closure under
one step. By machine (`attacks.py`, standard library only, no `tools`
import, its own `v2` and odd part, membership decided per orbit by Brent
cycle detection with a raising step cap and no shared table): A1 ray
homogeneity and A2 the edges (1 and the powers of two are members; the
one-step equivalence for every n including n = 1) to 60000; A3 brute-force
preimage sets over y <= 2x against L12's set and the mod-6 criteria to
x = 2500; A4 the ancestors of every 3-multiple m <= 60000 computed forward
against the ray, and A5 the exit-step set identity
{i : 3 | C^i(n)} = [0, v_2(n)] with the landing class and pointwise unit
closure; A6 the (c) identity at every integer x in [1, 5000] by explicit
ray enumeration and A7 at every power-of-two crossing x = 2^j m, 2^j m - 1
to 60000; A8 the unit reduction, the residual as a union of full rays and
its 3-multiple part as the predicted set (cousin at 60000: |U| = 26802,
|T| = 13487), and A9 the equivalence's two truth values (both true on C,
both false on Cm); A10 the cousin 5- and 17-cycles recomputed; all on both
maps. The author evidence was rerun verbatim from the frozen bytes
(`--quick` exit 0 and full exit 0, 14 checks each), and seven planted
controls on copies of `main.py` (`planted_controls.sh`, the copies under
`mut/`): the charter branch class 4 -> 2, the ray sum without its + 1,
cycle-detected orbits classified as members, the landing with the wrong
sign, the (a) leg compared against a wrong odd number, the cousin map
replaced by 3n + 1, and the step cap set to 20 -- six fail the legs the
report names (exit 1) and the seventh raises `RuntimeError` on cap
exhaustion (exit 1) without classifying. Four findings, none load-bearing:
the docstring of `evidence/main.py` names in its item 5 a check
("Units-membership and full membership agree with the equivalence's two
sides") that the program does not contain, the evidence index making no
such claim and A9 confirming the equivalence on both maps (minor); the
charter-map legs (a), (c) and (e) cannot fail within the checked range
because every n <= 200000 is a member, so their teeth come from the cousin
leg and its mixedness check, which M3 and M6 trip (observation);
`is_cm_cycle` has no step cap, so a divergent input would hang rather than
misclassify, its two inputs 5 and 17 being fixed and terminating
(cosmetic); and "hold verbatim" in the mirror clause means after the
substitutions the parenthetical itself names, every substitution being
stated (wording). The grader (separately spawned fresh-context session,
Claude Fable 5.1, distinct from author and reviewer; `grade.md`) found
every contract part present, re-derived (a)-(e) and the mirror from the
frozen statement and proof (noting that the (b) induction needs no
non-periodicity hypothesis, so the report's remark that (d) supplies one
is over-cautious and harmless), reran the author evidence in both modes
(exit 0, 14 checks each) and the attack leg at 3000 (exit 0), diffed
`mut/m3.py` against the frozen `main.py` (exactly line 77 changed) and
explained the log line `M3 sed did not apply` as a false alarm of the
driver's own occurrence count (three matches, not two), ran a third route
(`spotcheck.py`: color-walk membership, floor-log by repeated halving, (c)
at every x <= 3000 against a directly enumerated left side, (e) as an
exact set equality of the 3-multiple residual with the landing preimage of
the unit residual, the one-step equivalence for every odd m including
m = 1, (b) by solving 3y +- 1 = x, (d) as the exit-step set identity; no
discrepancy on either map), confirmed the three code findings, ran the
earlier retained leg `evidence/verify/main.py` (exit 0; 335807 cousin
nonmembers <= 500000, the card's figure), read the live ledger for L12 and
L13, and graded the report **PASS**, verdict **refutation-failed**
confirmed, **Tier 1** asserted: the tier-1 acceptance of L55, applying to
the statement field, `_proof.md`, `evidence/_index.md` and
`evidence/main.py` as they stood on 2026-09-18T14:25:53Z. No tier 2: L55
has no Lean declaration, so no clean-checkout Lean gate condition applies.

**Independence.** The reviewer disclosed its read set exactly: the
extraction, the two law pages, the four `tools` modules (located by a name
listing of `tools` and `tools/core`), three git identity commands in the
review worktree (`git cat-file -t`, `git log -1`,
`git diff --stat -- tools/`) whose only content output was the frozen
commit's subject line, and five recent commit subjects seen in its
starting context; none concerns L55. The grader read the four modules
(shared utilities `v2`, `odd_part`, `Checker`, `evidence_parser`;
`grep L55 tools/` empty; required inputs of the evidence, inside the code
subject) and ruled the read set exactly disclosed and the git output
immaterial (the report says "two" plumbing calls and lists three, a
counting slip with no independence consequence). Content test: the grader
read the earlier retained leg `evidence/verify/main.py`, excluded from the
reviewer's subject, and compared it with `attacks.py`: different membership
oracle (Brent cycle detection against a memoized path walk), different ray
count (explicit doubling against a power-of-two loop), different (b) route
(brute force over y <= 2x against forward inversion), and legs the earlier
leg does not have (forward ancestry of every 3-multiple, the exit-step set
identity, the residual set equality, the equivalence's truth values,
planted controls); both sweep (c) at every x in [1, 5000], which the grader
ruled **no exposure** (a natural cap for a quadratic leg; no figure,
parameter or phrase from the earlier leg or the card's Standing text --
m <= 99, k <= 11, 5 * 10^5, 335,807, 10^6, "forward inversion" -- appears
in the report). Other independence facts: fresh context; the reviewer had
no part in constructing L55, L12 or L13, their proofs or their evidence;
no messages sent or received; no delegation; no tree search; nothing under
the review worktree or the repository created, edited or deleted; the
frozen commit resolves, the review worktree's HEAD was that commit with
`tools/` unchanged against it, and the extraction files are the bytes
reviewed. Interpreter: `python3` 3.13 with `PYTHONPATH` set to the frozen
worktree so `tools` resolved to the frozen copy, for reviewer and grader
alike; `attacks.py` and `spotcheck.py` import nothing from `tools`.

**Dependency rows.** `depends_on: [L12, L13]`; the proof cites L12 and L13
and nothing else, re-deriving the preimage facts ("Preimage facts") and the
backward-tree ray identity (in (b)) inline, so neither premise is
load-bearing; the statement field cites no claim; the Conventions paragraph
cites both. The reviewer checked the inline re-derivations against the
premises' frozen statement fields (L12's preimage set {2m} plus (m - 1)/3
iff m == 4 (mod 6); L13 (c)'s ray identity and count with
floor(log_2(x/m)) + 1 for x >= m, equal to floor(log_2(floor(x/m))) + 1)
and found the proof uses less than they state (L12 (B) and L13 (a), (b),
(d) unused); the grader confirmed the consumed-row list complete against
the frozen bytes. As read by the report (`standing_rows.md` as of
2026-09-18T14:25:53Z): L12 proved, tier 1, no `standing: stale` mark; L13
proved, tier 1, no stale mark. As read by the grader in the live ledger as
of 2026-09-18T14:25:53Z and in the main checkout as of 2026-09-18T19:46:23Z
when the grade was written: the same. As read at this filing, the live
ledger as of 2026-09-18T20:53:20Z: L12 proved, tier 1, and L13 proved, tier
1, both with an empty standing column, each on its own filed record,
`collatz/theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review/`
and
`collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/verify/refutation_review/`;
so the grade's first condition is met and a single reading applies. L13
consumes L12 and L12 consumes nothing (`depends_on: []`), so there is no
cycle. This filing sets L55's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L55
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no
tier of its own. The acceptance rests on L12 and L13 at tier 1 with no
stale mark. Under the standing rules, if either later falls to tier 0 for
want of a retained record the acceptance stays in force and the card
discloses the premise's live standing; a refutation of either would make
L55 stale.

**Reviewed bytes.** The `statement:` field, `_proof.md`, `evidence/_index.md`
and `evidence/main.py` are the reviewed bytes: before this filing the folder
`collatz/theory/g2_divergence/c1/L55_ancestry_first_decomposition` was
unchanged since 2026-09-18T14:25:53Z. This filing changes the card's `tier:`
line, `updated:` stamp and body (Standing and Roadmap), adds this folder, and
adds the record's row, a lane paragraph, a new `desc:` and a new `updated:`
stamp to `evidence/verify/_index.md` and the `verify/` row's new text with
a new `updated:` stamp to `evidence/_index.md`; no mathematical text
changed, and the statement field, `_proof.md` and `evidence/main.py` are
byte-identical to their text of 2026-09-18T14:25:53Z, and still so on
2026-10-03. The repairs Findings 1 and 3 suggest (remove
or implement docstring item 5; cap `is_cm_cycle`) are not made here; each
is an edit to a reviewed byte and, when made, is disclosed on the card's
standing line and in `evidence/_index.md` as a docstring- or bound-only
change with no mathematical check altered, as the grade's fourth condition
says; the acceptance stays in force while the statement and proof are
unchanged.

**Legs.** `attacks.py` is the reviewer's independent leg (standard library
only, no `tools` import): `python3 attacks.py X` runs every leg at X
including the quadratic ones, `python3 attacks.py X fast` the linear legs
only (the (b) brute force to 200 and the (c) every-x sweep to 300); exit 0
iff every attack fails to refute. `attacks_5000.log` and
`attacks_60000_fast.log` are the reviewer's recorded outputs of
`attacks.py 5000` (every leg) and `attacks.py 60000 fast`.
`planted_controls.sh` is the reviewer's planted-control driver: it writes
the seven mutated copies `mut/m1.py` to `mut/m7.py` of the committed
`evidence/main.py` two folders up (unchanged since 2026-09-18T14:25:53Z)
with `sed`, runs each in `--quick` mode with `tools` from the repository
root, and prints each exit code with its `FAIL` lines;
`planted_controls.log` is its recorded output. Its check that a `sed`
applied counts occurrences and for M3 expects two where the mutated file
has three, so the line `M3 sed did not apply` is a false alarm (the grader
diffed `mut/m3.py`: exactly line 77 changed); a rerun rewrites the seven
copies from the committed evidence, byte-identical to the filed ones while
`evidence/main.py` is unchanged.
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/mut/_index|The
mut/ page]] lists each control's edit and its quick-mode result.
`spotcheck.py` is the grader's third route (standard library only);
`spotcheck.out` is its output recorded at this filing. From the repository
root, with `W` this folder:

```sh
W=collatz/theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review
python3 $W/attacks.py 5000
python3 $W/attacks.py 60000 fast
sh $W/planted_controls.sh
python3 $W/spotcheck.py 3000
PYTHONPATH=. python3 $W/../../main.py --quick
PYTHONPATH=. python3 $W/../../main.py
```

`attacks.py 5000` prints the two map blocks and the cousin cycles and ends
`ALL ATTACKS SURVIVED`, exit 0 (about 2.5 s); `attacks.py 60000 fast` the
same, exit 0 (about 50 s); `planted_controls.sh` prints seven `exit 1`
lines with the failing legs `planted_controls.log` records (1, 2, 1, 2, 1
and 3 of 14 checks, and the `RuntimeError` for M7), its own exit 0 (about
3 s); `spotcheck.py 3000` prints the two member counts (charter: 3000 of
3000; cousin: 998 of 3000, |U| = 1341, |T| = 661) and `BAD: none`, exit 0
(about 1.5 s); the author evidence ends `ALL CHECKS PASS (14 checks)` in
both modes, exit 0 (0.3 s and 4.5 s). At this filing all of these ran from
the repository root with `python3` 3.13 and `tools` at `HEAD`: the two
attack outputs identical to their logs, the planted-controls output
identical to its log, the seven rewritten copies identical to the filed
ones, and `spotcheck.out` as recorded.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written on
2026-09-18T14:25:53Z, under the full report contract: restatement, a
checklist with every mode and pattern given a verdict, three re-derived
weakest steps (the floor step in (c), the one-step equivalence and residual
description in (e), the never-returns half of (d)), the strongest attack
((c) at every x on the cousin map by a route disjoint from the author's on
every primitive, and the backward-tree identity tested forward), the
dependency reading, ten attack legs, seven planted controls and reading
attacks on the statement, proof and mirror. The grade's PASS is the tier-1
acceptance of the whole statement. It reads no other card, no research page
and no `evidence/verify/` folder; the machine legs are finite (the ranges
above) and the all-n content rests on the proof, re-derived by hand in the
report's section (c) and the grade's section 3. The earlier leg
`evidence/verify/main.py` beside this folder is not part of this record:
it has no report or grade and confers no tier. Tier 2 is not in reach: no
Lean declaration exists for L55.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended and these path edits,
mechanical only. In the report's Subject block, the extraction folder is
described ("a frozen extraction folder in scratch, not filed") instead of
located, the review worktree is named neutrally ("a read-only worktree of
that revision"), and the code-location item names this folder in place of
the reviewer's scratch location, with the `work/` and `work/mut/` prefixes
dropped because the files sit flat here and under `mut/`; in its
Independence section, the sentence disclosing five recent commit subjects
seen in the reviewer's starting context keeps that exposure and drops its
mention of the tool harness (the grade's second condition); in its
Evidence rerun section, the worktree path in the `PYTHONPATH` setting is
replaced by `<worktree>` with the clone equivalent named; in its
Independence facts, the last bullet says the reviewer's output was written
to the review's scratch folder, whose files are filed here. In the grade,
the Report graded line names `report.md` in this folder, the Subject line
names the review worktree neutrally, the M3 diff sentence names
`mut/m3.py`, the spot-check sentence names `spotcheck.py` beside the grade
in place of a scratch location, and the dependency-standing bullet names
the main checkout by its revision without its path. In
`planted_controls.sh`, the two scratch paths and the worktree `PYTHONPATH`
are replaced by paths computed from the script's own location: the work
folder is the script's folder, the source is the committed
`evidence/main.py` two folders up (byte-identical to the extraction's copy
the reviewer mutated), and `PYTHONPATH` is the repository root eight
folders up; no `sed` pattern, mutant name or check changed. No mathematical
sentence, count, finding, verdict or condition changed. `attacks.py`, the
two attack logs, `planted_controls.log`, the seven copies under `mut/` and
`spotcheck.py` are filed unchanged; `spotcheck.out` was recorded at this
filing. Not retained: the extraction folder (the subject is the named paths
as they stood on 2026-09-18T14:25:53Z). Reviewer and grader are identified
by role and model only; the texts carried no name of a person, seat or
session, their machine-local paths (scratch and home) were replaced as
said, and the one mention of the tool harness was removed as said.
