---
name: theory/models_computation/L68_congruence_covering_partition/evidence/verify/refutation_review/grade
title: Grade of the L68 refutation-charge whole-claim review
desc: |
  Grade of the L68 refutation-charge review of 2026-09-18T14:25:53Z by a
  separately spawned fresh-context session: contract and independence
  checks, the extraction byte-compared with the frozen revision, reruns
  of the author evidence, the grader's own recount of the piece inventory
  by direct orbit simulation with the witness confirmed, spot checks of
  the surviving clauses.
tags: []
sources: []
created: 2026-09-18T21:10:00Z
updated: 2026-09-18T21:10:00Z
---

# Grade of the L68 refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this
assignment. Read set: the report below, the frozen extraction folder (in
scratch, not filed), the reviewer's scripts and saved outputs (filed flat
in this record folder), `wiki/verification.md` (Independence and the
assignment; Report contract; Grading and claim standing; Audit checklist)
and `wiki/anatomy.md` "Tiers" in the read-only worktree, the frozen L68
card and its tree as of 2026-09-18T14:25:53Z, read from the history (to
confirm the extraction and to identify consumers), and the live
`collatz/standing.md` at the main checkout (as of 2026-09-18T19:46:23Z).
Nothing under either checkout was edited.

- Report graded: `report.md` in this record folder,
  `evidence/verify/refutation_review/` (the reviewer's scratch
  copy at grading time).
- Subject: L68 (congruence covering partition), frozen on
  2026-09-18T14:25:53Z, paths
  `collatz/theory/models_computation/L68_congruence_covering_partition/`
  `_index.md` (statement field and Conventions paragraph), `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `evidence/util/dfa.py`,
  `evidence/util/ndk.py`; premises L20 and L21 statement fields and their
  `collatz/standing.md` rows at that revision.
- Reviewer's verdict: **refuted-as-stated** (one clause: the (3, -1)
  piece inventory).

## Grade: PASS

Tier asserted: **none**. A PASS on a refuted-as-stated verdict is not a
tier-1 acceptance; the frozen statement as of 2026-09-18T14:25:53Z does
not survive. The claim keeps tier 0 and its standing should record the
exact defect below. A repaired statement is a new frozen subject and
needs its own review before any tier.

## 1. Contract check

Every required part is present and identifiable.

- Subject block: reviewer role and independence facts (fresh-context
  session, model disclosed, no delegation, no messages), frozen revision
  (short and full hash, worktree resolved), repository-relative paths of
  every file read, exact claim scope and convention, reviewer code
  location with per-script rerun commands, and the author evidence rerun
  line verbatim with exit codes and check counts. Present.
- Independence section: separation from authorship, allowed material and
  what was actually read, frozen subject unchanged, no excluded
  communication or search. Present.
- (a) Restatement preserving quantifiers, horizons and the fixed-length
  LSB-first residue-word convention. Present.
- (b) Checklist verdicts: all seven canonical failure modes, the
  Collatz-specific 2-adic conjugacy item, and all twelve named patterns
  (model-class transport through gate-reads-caches) each get an explicit
  verdict or an explicit "not applicable". Present and complete.
- (c) Three weakest steps re-derived in the reviewer's own words.
  Present.
- (d) Strongest attack with the exact witness (level 3, class 5 mod 8,
  U = 4). Present.
- (e) Dependencies: L20 and L21 read from the frozen standing rows, both
  tier 1 and unmarked; the reading used is recorded; the live ledger was
  outside the read set and is disclosed as a limitation. Present.
- Attacks (twelve, each named with outcome), numbered findings (seven,
  each with severity and load-bearing flag), verdict spelled in full,
  limitations, independence facts. Present.
- Batch reproduction leg structurally disjoint from the author's route:
  per-residue direct orbit simulation (`brute.py`) against the author's
  trie expansion with affine bookkeeping and hash-consed minimization;
  the report names both routes and why the suspected bug class cannot
  hit both. Present.

## 2. Independence check

The report discloses a read set of exactly the extraction folder, four
`tools/` modules the evidence imports, and the two law pages; no card,
`evidence/verify/`, review, grade or ledger, and no tree search. Nothing
in the report could only have come from excluded material: every fact it
cites traces to the frozen statement, the proof (the 80 mod 128 example,
the 5x+1 cycles, the DC1/DC2 framing), the evidence code, the L20/L21
statement fields, the Conventions paragraph (the L67 contrast), or the
reviewer's own scripts, whose saved outputs I read and whose numbers I
reproduced. The `verify/` folder as of 2026-09-18T14:25:53Z contains
neither 48 nor 1,767 anywhere. No delegation, no messages. The extraction
is byte-identical to the frozen revision for the proof and all four
evidence files; `evidence/_index.md` differs only by the removed
`verify/` paragraph, which the cut requires. Independence is established.

## 3. Mathematical check (not taken on trust)

Evidence rerun, from a copy of the frozen evidence in grader scratch with
`PYTHONPATH` set to the read-only worktree: `--quick` exit 0,
`ALL CHECKS PASS (38 checks)`; full exit 0, `ALL CHECKS PASS (39 checks)`
(0.13 s / 0.53 s user). No cache is read.

Load-bearing step 1, the piece-inventory count structure. My own script
(`recount.py`, filed in this record folder; direct orbit simulation of a
positive representative, no affine recurrence, no expansion trie) over all
(level j <= 12, class c mod 2^j) under (3, -1):

- pairs with d = 2^j - 3^{a_j} < 0 and rho_j < 0: **1,767**, first
  (1, 1 mod 2);
- of those with U = ceil(rho_j/d) - 1 >= 1: **1,755** (401 at j <= 10),
  first (3, 2 mod 8, U = 9);
- of those whose class has a positive member in [1, U] (least positive
  member c, or 2^j when c = 0): **48**, per level
  {3:1, 4:1, 5:1, 6:3, 7:3, 8:3, 9:5, 10:5, 11:18, 12:8}.

A member-side brute force over all n < 2^16 with no U formula (pairs
(j, n mod 2^j) where T^j(n) < n at a level the class does not drift-dip)
gives exactly **48** pairs with the same per-level split; 0 of them lie
in a class never-dipped through j; every such n also dips at a drift-dip
level <= 12. All numbers match the report's Finding 1 and Attack 8.

Load-bearing step 2, the dip inequality and the witness. For d < 0 and
rho_j < 0: T^j(n) < n iff 3^{a_j} n + rho_j < 2^j n iff n d > rho_j iff
n < rho_j/d (positive quotient) iff n <= ceil(rho_j/d) - 1 = U for
integers n >= 1. So the positive dipping members are exactly the class
members in [1, U], which is empty whenever the least positive member
exceeds U. Witness (3, 5 mod 8): orbit 5 -> 7 -> 10 -> 5, parities 1 1 0,
a_3 = 2, d = 8 - 9 = -1, rho_3 = 8*5 - 9*5 = -5, U = 4 >= 1, so the pair
is among the 1,755; members 5, 13, 21, 29, 37 have T^3 = 5, 14, 23, 32,
41, none below itself. Confirmed. First witness (3, 2 mod 8): T^3(2) = 1
dips, T^3(10) = 10, T^3(18) = 19, T^3(26) = 28 do not; U = 9. Confirmed.

Spot checks of the surviving clauses: N3(k) for k <= 12 equal under both
signs (1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226); the per-residue
classification differs on exactly 2 / 4 / 2048 residues at
k = 2 / 3 / 12; under (3, -1) at k = 12, 798 of the 1,024 residues
congruent to 1 mod 4 first-dip at some level <= 12 (9 at level 5, 13 at
level 4, 21 at level 5) while residue 1 is never-dipped and the class
1 mod 4 at k = 2 is never-dipped through 2 (Finding 3 confirmed as a
statement imprecision). The reviewer's saved outputs (`brute_out.txt`,
`dp40_out.txt`, `layer2_out.txt`, `pieces_*_out.txt`, `mutations_out.txt`,
`full_run.txt`) agree with the report's figures where I compared them.

## 4. Why the verdict is warranted

The frozen clause reads: "For (3, -1) ray covering FAILS on finite pieces
(levels j with 2^j < m^{a_j} and rho_j < 0, where exactly the members
1 <= n <= U dip): the inventory is exactly 1,755 level-(j <= 12) piece
entries". Under its literal parenthetical the count is 1,767. Under what
its words describe, places where a finite set of class members dips and
so escapes the drift-dip rays, the count is 48. The number 1,755 matches
only the predicate U >= 1, which the statement does not state and which
the proof mislabels as nonemptiness ("Nonempty pieces (U >= 1) are exactly
the ray-covering failures"): the interval [1, U] being nonempty does not
put a member of c mod 2^j in it. At 1,707 of the counted entries no
member dips at that level and ray covering does not fail there. The
exact witness (3, 5 mod 8, U = 4) is a counterexample to the proof
sentence and to the statement's description of what it counts, so this is
a disproof of the clause, not merely a defective proof of a true
statement; under the grading law that is refuted-as-stated. The report
correctly confines the refutation to this clause, shows that every other
clause survived serious attacks (twelve attacks, a disjoint reproduction
to k = 22, a DP to k = 40, nine evidence mutations), and separates the
repair from the frozen subject. The verdict is warranted by what I
checked.

Findings 2, 3, 4 and 7 are correctly graded minor and non-load-bearing:
Finding 2 (class 2 mod 8 is even and already first-dips at level 1, so
"survives layer 1" is wrong) and Finding 3 (the 1 mod 4 witness is
ill-typed and false under the set reading, true for residue 1) are
confirmed above; Finding 4's injectivity argument for the parity-word
bijection is sound; Finding 6's conjugacy T_{3,-1}(n) = -T_{3,+1}(-n) is a
correct strengthening.

## 5. Dependency reading

Frozen rows as of 2026-09-18T14:25:53Z and live rows at the main
checkout HEAD as of 2026-09-18T19:46:23Z agree: L20 proved, tier 1; L21
proved, tier 1; neither marked stale. (e) is satisfied under both
readings, and the live reading is the one applied here.

## 6. Standing to record and conditions

- Standing: the frozen statement as of 2026-09-18T14:25:53Z is
  **refuted-as-stated** on the (3, -1) piece-inventory clause; the proof
  sentence "Nonempty pieces (U >= 1) are exactly the ray-covering
  failures" is false. Tier stays 0. The other clauses survived this
  review but that survival confers no tier on the frozen statement; a
  repaired statement is a new subject.
- Repair (for the author, outside this grade): define a piece entry as a
  pair with d < 0, rho_j < 0 and a class member in [1, U] and report 48
  (optionally 1,755 for U >= 1 and 1,767 for the bare sign conditions);
  record that none of the 48 lies in a never-dipped class and that every
  dipping member is ray-covered at some level <= 12 (verified for
  n < 2^16); fix the wording of Findings 2, 3 and 7; the card `desc` and
  the generated chapter index line "ray covering failing on 1,755 finite
  pieces" must change with it.
- Filing: this refutation rests on computation, so the reviewer's scripts
  and saved outputs (the reviewer's scratch work folder at grading time,
  filed flat in this record folder) must be filed with the report under
  `evidence/verify/`, identified by date (2026-09-18T14:25:53Z) and
  paths, not hashes; `recount.py` beside this grade is the grader's
  independent rerunnable certificate and may be filed with it.
- Consumers: as of 2026-09-18T19:46:23Z no claim declares L68 in
  `depends_on`. Cards L21, L67, L70 and L496 mention L68 in prose; the
  integrator should confirm none of them consumes the piece count
  (L496 line 50 already notes that "a fresh piece can be a memberless
  bound"). The `models_computation` chapter index carries the 1,755
  figure only as L68's generated description.
- Names: this grade, like the report, identifies reviewer and grader by
  role and model only.
