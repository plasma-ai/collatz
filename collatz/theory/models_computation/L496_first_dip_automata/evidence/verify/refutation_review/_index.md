---
name: theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review
desc: |
  Refutation-charge whole-claim review of L496 as of 2026-09-18T14:25:53Z:
  the reviewer's report (verdict refutation-failed; seven low-severity
  findings, none load-bearing) with five runnable legs and seven planted
  controls, and the separate grader's grade (PASS; the tier-1 acceptance,
  conditional on L21, L497 and L498 standing at tier 1 at filing) with the
  grader's own derivations, both by fresh-context sessions identified by
  role and model; the record L496's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-10-03T02:19:59Z
---

# theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review

[[theory/models_computation/L496_first_dip_automata/evidence/verify/_index|..]]

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/author_full.log|author_full.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/author_quick.log|author_quick.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/c11_mechanism.log|c11_mechanism.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/c11_mechanism.py|c11_mechanism.py]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/c9_route2.log|c9_route2.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/c9_route2.py|c9_route2.py]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/compare_mutant.py|compare_mutant.py]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/grade|grade]]: Grade of the L496 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence checks,
reruns of the author evidence, the reviewer's legs and the M10b and M1
controls, and the grader's own derivations and code (the threshold algebra,
the C13 identity and N_m from L497's definition, Myhill-Nerode lower bounds
for the size tables); grade PASS, tier 1 for L496 as of 2026-09-18 under
five conditions, none on the statement's truth; no tier 2.

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/indep_dfa.log|indep_dfa.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/indep_dfa.py|indep_dfa.py]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/planted/_index|planted/]]: The seven planted controls of the L496 review as unified diffs against the
frozen evidence util/first_dip.py as of 2026-09-18, each with its recorded
full-mode output and liveness comparison: one-place edits to the ray
threshold, the high-part lower bound, the piece bound, the merge-to-all
test, the "v' must be 0" state and two level-18 ray thresholds -- three
caught (exit 1), four uncaught (exit 0) and dead in range.

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L496 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): eleven attacks, five runnable
exact-arithmetic legs (survivor tables from L497's definition, an
independent construction of all 48 minimal automata, the route-2 comparison,
C11's integer-level content, a liveness test for planted controls) and seven
planted controls; verdict refutation-failed, seven low-severity findings,
none load-bearing; premises L21, L497 and L498 then at tier 1.

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/survivors.log|survivors.log]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/survivors.py|survivors.py]]: ...

***

**Subject.** L496 as of 2026-09-18T14:25:53Z, read from a frozen extraction of
these paths: the `statement:` field of
`collatz/theory/models_computation/L496_first_dip_automata/_index.md` with
the card's Conventions paragraph and scope sentences (`statement.md`; the card
itself was not opened); `_proof.md`; `evidence/_index.md`; `evidence/main.py`;
`evidence/util/dfa.py`; `evidence/util/first_dip.py`; the `statement:` fields
of `collatz/theory/models_computation/L21_fixed_level_obstruction/_index.md`,
`collatz/theory/models_computation/L497_m3_survival_growth_floor/_index.md`
and `collatz/theory/models_computation/L498_m3_survival_upper_bound/_index.md`,
the three declared premises (`premises/L21_statement.md`,
`premises/L497_statement.md`, `premises/L498_statement.md`); and the L21, L497
and L498 rows of `collatz/standing.md` as of 2026-09-18T14:25:53Z
(`standing_rows.md`); with, as required input, `tools/__init__.py` and
`tools/core/harness.py` at the same revision (`Checker` and `evidence_parser`,
the definitions the evidence imports) and `wiki/verification.md` and the Tiers
section of `wiki/anatomy.md` as the contract. The grader confirmed the
extraction's `_proof.md`, `evidence/main.py`, `evidence/util/dfa.py` and
`evidence/util/first_dip.py` byte-identical to the worktree copies as of
2026-09-18T14:25:53Z, and its `evidence/_index.md` the worktree file with the
`verify/` link row removed, the cut the contract requires. The extraction is
not retained, the subject being the named paths as they stood on
2026-09-18T14:25:53Z (no copy of that date is retained); that removed row is
the one redaction inside a supplied file, and neither the report nor the grade
records a preparer note. `evidence/verify/` (the second-route checker of an
earlier pass) and the card's Scope and standing, Roadmap, Next and Research
text were outside the subject.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) returned **refutation-failed** after eleven attacks. It restated
the claim with its three rigs, the horizons K = 18/18/12, the LSB-first
canonical encoding, the per-j machine-fact framing of C9-C13, the b = -1 piece
convention, the exclusion of n = 1 and the no-uniform-in-j scope; ran the
author evidence verbatim (quick 25 checks, full 26 checks, exit 0);
recomputed N_3(1..20) and N_5(1..18) from L497's survival definition by a DP
over parity words, which agrees with the evidence literals `PUBLISHED_N3` and
`PUBLISHED_N5` and with L21's N3(20) = 27,328, and by a second route
(enumeration of the classes mod 2^k with orbit simulation), which agrees with
the DP to k = 18 for m = 3, both signs, and k = 14 for m = 5 (attack 2);
re-derived the dip algebra with both threshold formulas and their boundary
cases and audited every threshold against direct orbit simulation (all
classes at levels <= 14, 8,000 sampled classes per level above; 0 mismatches
on the three rigs; attack 3); re-derived the high-part comparator and its two
hand-seeded self-loop states (attack 4); rebuilt all 48 minimal automata by a
structurally different route -- class data read off orbit simulation rather
than the parity-lift recurrence, thresholds on the full integer, a bitwise
three-way comparison register in place of high-part division, the level
predicate as a boolean formula over comparators with no threshold folding,
interior acceptance by direct sigma simulation, Hopcroft minimization in place
of Moore refinement -- which reproduced the statement's three size tables
exactly, is language-equal and isomorphic to the author's route-1 automata at
all 48 levels and (`c9_route2.py`) to the route-2 automata at all 48 levels,
gave the emptiness pattern exactly off the Beatty staircase, all 153 + 153 +
66 pairs disjoint by product, |B_18|min = 645 at (3,+1), the stated g and h
vectors, the size-difference levels {7, 10, 12, 13, 16, 18}, and 0 mismatches
on an exhaustive oracle below 65,536 (m = 3) and 4,096 (m = 5) plus 242,850
targeted boundary and large-integer probes and 0 canonicity violations
(attack 5); derived C10's disjointness and running union from C10a by set
algebra (attack 6); measured the integer-level content of C11 beyond L21 (ii)
(`c11_mechanism.py`: at the non-Beatty levels 1, 3, 11, 31, 210 and 1,788
classes at (3,+1) and 1, 9, 53, 171, 1,310 and 10,026 classes at (3,-1)
carry a level-j ray threshold below the parent's fold, widest gaps 23 and 50,
with no class member in any gap, and at (3,-1) the single fresh piece at each
such level is memberless; attack 7); recomputed DC1 and h under both readings
of a vacuous bound (attack 8); examined C12's coverage with seven planted
controls on copies of the author's evidence (attack 9); and checked the
statement's edge cases and the reproducibility notes (attacks 10 and 11).
Seven findings, all low severity, none load-bearing: the exhaustive oracle
never reaches the suffix automata at j >= 17 for (3,+1) and j >= 15 for
(3,-1), the planted M10b control (a live single-class error at level 18)
passes C9-C13 and is caught only by the size table produced by the same code,
and the proof's sentence that the oracle "certifies the semantics of exactly
the object whose state count the statement records" overstates C12 (F1);
C13's N3/N5 values are evidence literals, not premise content, and the
evidence never recomputes N_m from the definition -- the reviewer did, and
they are correct (F2); the proof's C11 mechanism paragraph explains the class
layer only, the integer-level emptiness at non-Beatty levels being the
machine decision the statement labels it (F3); h's treatment of a vacuous
bound is implicit -- the evidence counts a piece as content only when
U >= 1, the natural reading under the proof's own classification and the
Conventions paragraph, under which "h ... is 1 at every level j <= 18 for
(3,-1)" is true, while counting the bound n <= 0 of the class of n = 1 would
give (2, 0, ..., 0) (F4, load-bearing for that one sentence and resolved by
the reading); the C10c spot-pair description "i < j <= min(K, 10) and
(j, K)" is imprecise, the code checking (i, K) for i in {1, ..., 10, K - 1}
only, while disjointness follows by set algebra and all pairs were checked
(F5); the third mutation leg (`set(beatty) ^ {kb} != set(beatty)`) can never
fail and the second cannot fail once C13 has passed, so the evidence index's
"three mutation-falsifiability legs" counts one real sensitivity check (F6);
C9's two routes share the sweep, `build_level_dfa`, `HighPartStates` and the
minimizer, so C9 cross-checks the fold algebra rather than "the whole
pipeline" as the proof says, the isomorphism itself confirmed against the
external reconstruction (F7). The grader (separately spawned fresh-context
session, Claude Fable 5.1; `grade.md`) found every contract part present and
independence met, reran the author evidence (25 and 26 checks, exit 0) and
the reviewer's legs (`survivors.py` exit 0; `indep_dfa.py` exit 0 with output
identical to the saved log apart from elapsed times; `c9_route2.py` exit 0;
`c11_mechanism.py` as quoted), and did not take the verdict on trust: with
its own derivation and code it recomputed (a, rho) from the recurrence,
checked the affine formula on members and the dip predicate against
simulation at the members nearest each threshold (20,306 + 22,379 + 7,789
tests, 0 failures), derived the C13 identity and computed N_3(1..20) and
N_5(1..12) by its own DP from L497's definition and g by parity simulation of
every class, counted Myhill-Nerode residual signatures from orbit-simulation
membership alone to pin the size tables from below at (3,+1) j in {1, ...,
11, 14, 17}, (3,-1) j in {1, ..., 11, 14, 17} and (5,+1) j in {1, ..., 9, 11}
with no level above the table, checked the Beatty set by brute force below
2^17, the recorded witnesses, sigma(1) and the size-difference levels,
verified findings 1, 2, 4, 5 and 6 against the code and the premise
statements, and reran the M10b and M1 controls (M10b also perturbs (3,-1),
where the C12 oracle catches it, which does not change finding 1's point). It
graded the report **PASS**: the verdict refutation-failed is warranted. The
grade asserts **tier 1 for L496 as of 2026-09-18T14:25:53Z** under five
conditions, none concerning the truth of the statement (L21, L497 and L498 at
tier 1 without a stale mark at filing, the tier assertion governed by that
condition; the durable record with the import paths repointed and no
machine-local paths or per-file hashes; the card's standing citing the grade
and asserting no tier of its own; the seven findings disclosed as
non-load-bearing, their suggested repairs separate changes; scope); no tier 2,
L496 having no Lean declaration.

**Rulings on the findings.** The grade classes findings 1, 2 and 6 as
evidence coverage, 3 and 7 as exposition and 4 and 5 as wording precision;
none defeats a clause, and the report's checklist verdicts are accurate item
by item. On finding 4 the grader concurs with the reviewer's reading: the
proof's own classification ("otherwise it holds for no n >= 1 in the class")
and the Conventions paragraph's "finite-piece members (n <= U(c) ...)" make a
bound no positive integer can satisfy not dip content, and the proof's DC1
narrative only makes sense under that reading; the clause is true under it,
and the parenthetical should nonetheless say "a piece with U >= 1". The
assignment defect check resolved the card's mention of "the L68/L21
pinned-table precedent" as a convention precedent, not a consumed premise.
None of the suggested repairs is a condition of the grade; each is a separate
change to a reviewed byte (see Reviewed bytes).

**Independence.** Fresh context on both sides: the reviewer was given only
the assignment, the extraction, the two law pages and the two `tools/` files
with directory listings; is not the author of any subject file and had no
prior context on L496; ran no tree search, received no messages, delegated
nothing, and wrote nothing under the worktree (the author's evidence was
mutated only in scratch copies). The grader was spawned separately with only
its assignment; it read the report, the extraction, the worktree of the
repository as it stood on 2026-09-18T14:25:53Z including the card's Scope and
standing paragraph for the content test (the grader is not blind), the
reviewer's scripts and mutated copies, and wrote only the grade; its own
derivation code is not retained, the grade recording what it computed. The
preparer's removals from the reviewer's subject are the card body beyond the
statement field, its Conventions paragraph and scope sentences (Significance,
Area frame, How to verify, the standing part of Scope and standing, Roadmap,
Next and Research), the front-matter tier, the `verify/` link row of
`evidence/_index.md`, and the `evidence/verify/` folder. Exposure: none
disclosed, none found by the grader's content test -- the earlier pass's
three construction routes, Myhill-Nerode certificates, horizon push to j = 20
and j = 14, 80-bit randoms and three planted mutations appear nowhere in the
report, and the report's external facts (N3(20) = 27,328; L21's (3,+1) scope;
L497/L498's definition of N_m) are all in the supplied premise statements. No
materiality ruling was needed.

**Dependency rows.** `depends_on: [L21, L497, L498]`. As read: the report
read `standing_rows.md` as of 2026-09-18T14:25:53Z, where L21, L497 and L498
are `proved`, tier 1, with no `standing: stale` mark, and L496 `proved`, tier
0; the grader read the live ledger as of 2026-09-18T14:25:53Z and as of
2026-09-18T19:46:23Z, which read the same. As live at this filing:
`collatz/standing.md` as of 2026-09-18T20:53:20Z, the tip this filing builds
on, reads
`| L21 | fixed level obstruction | models_computation | proved | 1 |  |`,
`| L497 | m3 survival growth floor | models_computation | proved | 1 |  |` and
`| L498 | m3 survival upper bound | models_computation | proved | 1 |  |`, so
the grade's first condition is met. Order: each premise stood at tier 1
before this filing -- L497 and L498 on their records at
`evidence/verify/refutation_review/`, L21 on its record at
`evidence/verify/refutation_review/` filed on 2026-09-18T14:25:53Z -- so no
acceptance filed together with this one is behind them. Classification: L21
is consumed as attribution of the class-level Beatty mechanism only ("cited,
not re-proved"; its (i) and (iii) not consumed; not load-bearing for any
decided clause); L497 and L498 as the definition of N_m (survivor words, or
never-dipped classes by the Terras bijection), well-defined without their
bounds, which are not consumed; the table values themselves are evidence
literals (F2) verified by the reviewer and the grader from that definition.
Undeclared proof-cited claims: none. This filing sets L496's row to tier 1 on
this record.

**Standing.** The grade's acceptance is in force from this landing: L496
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no tier
of its own, and this filing supplies none. The grade's tier assertion was
written conditional on the premises' standing (its first condition), so under
the standing rules it is governed by that condition: should L21, L497 or L498
later fall to tier 0 for want of a retained record rather than by refutation,
the acceptance stays in force, the card discloses the premise's live standing,
and the tier the card records follows the grade's condition.

**Reviewed bytes.** The acceptance covers the `statement:` field, the
Conventions paragraph and the scope sentences of `_index.md`, `_proof.md`,
`evidence/_index.md` (less its `verify/` row), `evidence/main.py`,
`evidence/util/dfa.py` and `evidence/util/first_dip.py` of L496 exactly as
they stood on 2026-09-18T14:25:53Z: the L496 folder was byte-identical to that
text before this filing. This filing changes no reviewed byte: it changes
the card's `tier:` line, `updated:` stamp and body (the standing part of the
Scope and standing paragraph and the Roadmap), rewrites the `verify/` page's
description and adds its standing paragraph, and adds this folder (whose link
rows, and the `verify/` row and new `updated:` stamp of `evidence/_index.md`,
the wiki tool writes). The six repairs the review suggests (boundary probes
per class or an exhaustive bound above 2^K in C12; N_m computed inside the
evidence from L497's definition; "a piece with U >= 1" in the statement's h
parenthetical; an exact description of the C10c pair set; a mutation leg that
can fail; softer "whole pipeline" and "certify the semantics" wording in the
proof) are not made; each is an edit to a reviewed byte, and when one is made
the card's standing line must say that the current text differs from the
reviewed text of 2026-09-18T14:25:53Z and by exactly what.

**Legs.** `survivors.py` is the reviewer's recomputation of N_3(1..20) and
N_5(1..18) from L497's survival definition by a parity-word DP, compared with
the evidence literals and L21's N3(20), and by class enumeration with orbit
simulation to k = 18 for m = 3 (both signs) and k = 14 for m = 5, compared
with the DP; `indep_dfa.py` the independent construction of all 48
minimal automata described above, with the statement-table comparison,
language equality and isomorphism against the author's route-1 automata,
all-pairs disjointness, the running union, g and h, the exhaustive and
targeted oracles and the canonicity probes; `c9_route2.py` the same
comparison against the author's route-2 automata; `c11_mechanism.py` the
integer-level content of C11 at the non-Beatty levels and h under the U = 0
reading; `compare_mutant.py` the per-level language comparison of a mutated
copy of the author's modules against the pristine ones. `indep_dfa.py` and
`compare_mutant.py` import the author's modules from the card's `evidence/`
folder; `c9_route2.py` and `c11_mechanism.py` import them through
`indep_dfa.py`. All are standard library only. The author evidence imports
`tools` from the repository root, which `PYTHONPATH` supplies; the
repository's `.venv` has what `tools` needs. From the repository root:

```sh
E=collatz/theory/models_computation/L496_first_dip_automata/evidence
W=$E/verify/refutation_review
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py --quick
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py
PYTHONDONTWRITEBYTECODE=1 python3 $W/survivors.py
PYTHONDONTWRITEBYTECODE=1 python3 $W/indep_dfa.py
PYTHONDONTWRITEBYTECODE=1 python3 $W/c9_route2.py
PYTHONDONTWRITEBYTECODE=1 python3 $W/c11_mechanism.py
```

The author evidence ends `ALL CHECKS PASS (25 checks)` in quick mode and
`ALL CHECKS PASS (26 checks)` in full mode, exit 0. `survivors.py` ends
`SURVIVORS OK`, exit 0 (exit 1 on any mismatch); `indep_dfa.py` prints twenty
lines per rig and six summary lines, every boolean `True` and every mismatch
count 0, and exits 0 (it carries its verdicts in the printed values, not in
the exit code); `c9_route2.py` prints one `True` line per rig;
`c11_mechanism.py` prints the per-level gap counts, the fresh pieces and the
alternative h vector. At this filing all ran from the repository root with the
repository's `.venv` (Python 3.12), exit 0: the author evidence in both modes;
`survivors.py`; `indep_dfa.py` in about 21 s, its output identical to the
reviewer's saved `indep_dfa.log` apart from the three elapsed-time lines and
that log's trailing `EXIT=0` line; `c9_route2.py`; `c11_mechanism.py`.
`indep_dfa.log` is the reviewer's own saved output; `author_quick.log`,
`author_full.log`, `survivors.log`, `c9_route2.log` and `c11_mechanism.log`
were recorded at this filing from the filed copies (the reviewer's and the
grader's other runs were not captured to files). Every value the report and
the grade quote from these legs appears in these outputs: the three size
tables, the empty and Beatty levels, 645, 647 and 109, the g and h vectors,
the 242,850 = 100,950 + 100,950 + 40,950 probes, N_3(20) = 27,328, the gap
counts and widest gaps of attack 7, the six memberless fresh pieces and
h = (2, 0, ..., 0) under the U = 0 reading.

**Planted controls.** The seven controls of attack 9 are filed as unified
diffs on
[[theory/models_computation/L496_first_dip_automata/evidence/verify/refutation_review/planted/_index|the
planted/ page]], each with its full-mode output and its liveness comparison
on the three rigs recorded at this filing and the reconstruction line
(the frozen `main.py` and the two `util/` modules, as they stood on
2026-09-18T14:25:53Z, copied into an empty folder, `patch -p1`, then
`PYTHONPATH=<repository root> python3 main.py` and `compare_mutant.py` on the
folder). At this filing every control, reconstructed by that line, was
byte-identical to the reviewer's mutated copy and gave the outcome the report
states: M1 and M3 caught (5 of 26 checks each), M2, M5, M8 and M10 uncaught
(26 checks pass) and dead in range on all three rigs, and M10b live at level
18 (F_18 at (3,+1) differs at n = 131,311 and its minimal size becomes 573)
and caught by 3 of 26 checks -- the (3,+1) size table, the `|B_18|min = 645`
line, and the (3,-1) C12 oracle the grade's section 3 names.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as of 2026-09-18T14:25:53Z
under the full report contract: restatement, a checklist with every mode and
pattern (the Collatz-specific 2-adic item included) given a verdict, three
re-derived weakest steps (the threshold boundaries, the high-part comparator,
the C13 identity), the strongest attack (the full independent reconstruction
of all 48 automata combined with the M10b control), the dependency reading,
and eleven attacks with runnable legs and planted controls. The grade's PASS
is the tier-1 acceptance of the whole statement field as of
2026-09-18T14:25:53Z under the listed paths, with the horizons K = 18/18/12
as the statement boundary and nothing uniform in j. Its finite checks stop
where the report's Limitations say: the exhaustive oracle at 65,536 (m = 3)
and 4,096 (m = 5), targeted probes over 2,000 sampled classes per level above
level 12, the boundary audit over 8,000 sampled classes per level at levels
15-18; the recorded witness integers were not reviewed beyond the evidence's
own bit-length and sigma checks (the scope sentence excludes them from the
statement); L21 (ii)'s truth was not re-examined (not load-bearing here).
`evidence/verify/` and the earlier ungraded pass whose checker it retains
were outside the subject and confer nothing. Timing figures are one
machine's. It asserts no tier 2.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's Subject
block, the review worktree is named neutrally ("the read-only worktree of
that revision"), the extraction folder is described ("a frozen extraction
folder in scratch, not filed") with its ten files instead of located, the
code-location item names this folder in place of the reviewer's scratch
location, describes the repointed import and the planted controls in their
filed form, and the author rerun line reads `PYTHONPATH=<repository root>` in
place of the worktree path. Inside the grade, the Report graded line names
`report.md` in this folder and the Subject line names the worktree neutrally.
No mathematical sentence, count, finding, verdict or condition changed; the
grade cites no line numbers of the report. In `indep_dfa.py` and
`compare_mutant.py` the relative import path to the reviewer's frozen
extraction (a relative scratch extraction path) is replaced by the card's
`evidence/` folder (`../..` from this folder), with a comment saying so; no
check changed. `survivors.py`, `c9_route2.py` and `c11_mechanism.py` are
filed unchanged. The reviewer's mutated copies `planted/M1 ... M10b` -- as
staged for filing, each the extraction's `evidence/` folder without
`main.py`: its cut `evidence/_index.md`, `util/dfa.py` unchanged and
`util/first_dip.py` mutated -- are filed as the seven unified diffs of
`util/first_dip.py` under `planted/`, each checked at this filing to
reconstruct the copy byte for byte from the frozen files as they stood on
2026-09-18T14:25:53Z; the copies are not retained. The logs beside the legs
and the controls were recorded at this filing as described above. Not
retained: the extraction folder, the mutated copies and the grader's
derivation code. Reviewer and grader are identified by role and model only.
