---
name: theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7
desc: |
  Independent refutation-charge whole-claim review of L521 at subject
  revision 4b32b39b7: the reviewer's report (verdict refuted-as-stated on
  clause [d1] alone, witness the T-orbit of 3 with s* = 0 and k = 5; every
  other clause survived) and the separate grader's grade (PASS; no tier
  asserted), both by fresh-context sessions named by role and model, with
  the reviewer's programs, three planted controls, the grader's check and
  the outputs captured at filing; the record the card's Standing cites.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-19T01:30:00Z
---

# theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/_index|..]]

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/attacks.py|attacks.py]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/attacks.py.log|attacks.py.log]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/grade|grade]]: Grade of the L521 refutation-charge whole-claim review at subject revision
4b32b39b7 by a separately spawned fresh-context session (Claude Fable 5.1):
contract and independence checks with the content test, extraction fidelity
against the frozen revision, the [d1] witness re-derived by hand and by the
grader's own program with a second witness, reruns of the author evidence,
the reviewer's code and the planted controls; grade PASS, verdict
refuted-as-stated on [d1] accepted, no tier asserted.

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/grader_check.py|grader_check.py]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/grader_check.py.log|grader_check.py.log]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/mut_lp5_14.py|mut_lp5_14.py]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/mut_lp5_14.py.log|mut_lp5_14.py.log]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/mut_lp5_firstpd.py|mut_lp5_firstpd.py]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/mut_lp5_firstpd.py.log|mut_lp5_firstpd.py.log]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/mut_lp6_nofactor2.py|mut_lp6_nofactor2.py]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/mut_lp6_nofactor2.py.log|mut_lp6_nofactor2.py.log]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/report|report]]: Refutation-charge whole-claim review of L521 at revision 4b32b39b7 by a
fresh-context session (Claude Fable 5.1): every clause restated and attacked
-- the necessity witness re-simulated, the LP5 triple reproduced by a
forward exact pd computation, (a) and (e) on random windows, the L63(ii)
transfer made explicit, three planted controls -- with the exact witness
that clause [d1] as frozen is false (orbit of 3, s* = 0, k = 5); verdict
refuted-as-stated on [d1] alone, eleven findings.

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/route2_shift.py|route2_shift.py]]: ...

[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7/route2_shift.py.log|route2_shift.py.log]]: ...

***

**Subject.** L521 at revision `4b32b39b7`
(`4b32b39b725ee42af9a3d2dfdacdfcc00bab1495`), read from a frozen extraction
of these paths: the `statement:` field of
`collatz/theory/g1_tower/L521_lock_pinch_package/_index.md` (the card has no
Conventions or Scope paragraph; the statement carries its own Setting
sentence and map bracket, and the reviewer read nothing else of the card),
`_proof.md`, `evidence/_index.md` and `evidence/main.py`; the statement
fields of the two premises,
`collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md` and
`collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`; and the
L29 and L63 rows of `collatz/standing.md` at `4b32b39b7`. Also read, in a
read-only worktree at that revision: `wiki/verification.md`, the Tiers
section of `wiki/anatomy.md`, and, of the shared package,
`tools/__init__.py` and `tools/core/harness.py`. The grader confirmed that
the worktree resolves to that commit, that the extraction's `_proof.md`,
`evidence/_index.md` and `evidence/main.py` are identical to the files at
that revision, and that the extracted statement equals the card's
`statement:` field line for line. The extraction is not retained, the
subject being `git show 4b32b39b7:<path>`. No `evidence/verify/` existed at
that revision.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran fourteen attacks and returned **refuted-as-stated** on
clause [d1] exactly. The frozen sentence "[d1] At a fixed anchor s*, every
pd time k > s* satisfies the floor -- post-anchor checkpoint values are
floored at the anchor's R_M, uniformly" defines s* nowhere and carries no
hypothesis on it; the proof proves it only for s* of minimal Phi_pd among
the pd times, and the evidence's anchored leg encodes that hypothesis
(`s_star = min(pds, key=Phi_pd)`). Witness: on the T-orbit of 3
(3, 5, 8, 4, 2, 1, ...), index 0 (x = 3, D3 = 6 = 3 v(3)) and index 5
(x = 1, D3 = 3 = 3 v(1)) are pd times, and the floor
x_k^24 (x_k + 1)^15 >= x_s^24 2^{15 v(x_s)} reads 2^15 = 32768 against
3^24 2^30 = 303256405652583481344, false; the window is not Phi-funded. On
the author's own battery 331,049 pairs (pd anchor, later pd time) violate
the literal sentence, the first being this one. Every other clause
survived: the LOCK and IDENTITY; (a) and (e) exact on 3,000 random windows
with starts up to 2^70 and lengths up to 119, on the 505-window battery and
on all its 30,000 prefixes; (b) with Route 1's constants made explicit from
L63(ii) (eta~_N <= 1/(2 ln 2) + (1/6) log2 N on a divergent orbit, so
eps L3 N - (1/6) log2 N <= log2 x_s + 0.7214 has finitely many solutions)
and the necessity witness re-simulated (2^20 - 1: O = 128 of 250, the first
twenty steps odd, 1 reached at step 117, minimum odd point 1, exact
eps = 1/10 certificate 3^1530 <= 2^2500); (c) in its auditable reading
(liminf O/N >= 1/L3 from any anchor on a divergent orbit); (d)'s floor and
uniform drop bound, re-derived with no pd hypothesis used and verified on
30,871 funded windows with arbitrary endpoints; [d2]; and the LP5 triple
45,514 / 17,362 / 6,458 reproduced by a structurally different forward
exact pd computation bounded by the reviewer's own tail bound
3 v(x_{j+k}) - 2k <= 3 log2(x_j + 1) + (3 L3 - 5) k (certificate
3^15 < 2^24), which also proves D3 attained on every positive orbit. Three
planted controls on the author program each exit 1. The grader (separately
spawned fresh-context session, Claude Fable 5.1, distinct from author and
reviewer; `grade.md`) found every contract part present under an
identifiable heading, ran the content test for independence (nothing in the
report could only have come from excluded material; the report says
nothing of the card's own account of an earlier draft's refutation, which
lives in the Standing prose the reviewer did not read), confirmed the
extraction against the frozen revision, re-derived the witness by hand and
by its own program (`grader_check.py`, written without reading the
reviewer's code first), added a second witness of its own choosing (orbit
of 7, pd anchor at index 0, later pd time at index 11 where x = 1: floor
false), re-derived D3 attainment, the (d) floor and drop bound, the C-to-T
transfer of L63(ii) and the Route 2 transfer defect, reran the author
evidence in full mode, the reviewer's `attacks.py` and the three mutants
with the outcomes the report states, and graded the report **PASS**, with
the verdict **refuted-as-stated** on [d1] accepted and **no tier
asserted**: a refuted-as-stated verdict warrants no tier, and the grade
says in its own words that this PASS is not a tier-1 acceptance and that
L521 remains author-recorded (tier 0) for its surviving clauses. The
reviewer's prospective sentence that the repaired text would read
refutation-failed under these attacks is advisory only and accepts no
statement.

**Standing at this filing.** The frozen statement at `4b32b39b7` is
refuted-as-stated on [d1]; the card stays `proved` at tier 0
(author-recorded) for the surviving clauses, as the grade's first condition
directs, and carries no tier-1 wording from this grade. The grade's second
condition specifies the repair exactly (s* is a pd time of minimal Phi_pd
among the orbit's pd times), and it is made at this filing in the statement
and the proof, together with the frozen-text repairs of the grade's third
condition whose words are exact (findings 8, 4 and 9, and in the proof
finding 3), as the paragraph on the reviewed bytes lists; the repaired
statement is a new frozen subject that this record does not warrant at any
tier, and the card owes it a fresh refutation-charge review and grade, its
Roadmap's first open item. The (e) forcing sentence (finding 7) and the LP0
certificate label in `evidence/main.py` (finding 11) are as reviewed: the
first needs the author's choice of liminf wording beyond the grade's words,
and the second is an edit to the evidence program; both stand on the
Roadmap with the grade's sketch. The grade's sixth condition is met in fact:
the live `collatz/standing.md` at this filing reads L29 proved, tier 1, and
L63 proved, tier 1, neither with a stale mark, as at `4b32b39b7` and as the
grader read them at `13fd3be16`. The fresh refutation-charge review of the
repaired statement is filed beside this folder under
[[theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_715492558/_index|refutation_review_715492558/]]
(subject revision `715492558`; verdict refutation-failed; grade PASS, tier 1
asserted), the record the card's tier 1 cites.

**Findings.** Eleven, as the report numbers them. (1) Major for the clause,
load-bearing for the frozen text of [d1] only: the missing hypothesis
above; no other clause depends on [d1]; repaired here. (2) Minor, not
load-bearing: D3 attainment is asserted in the map bracket without proof;
the reviewer proved it (3 v(x_k) - 2k <= 3 log2(x_0 + 1) + (3 L3 - 5) k with
3 L3 - 5 < 0), so pd is well defined; left as reviewed. (3) Minor, not
load-bearing: the proof's Route 2 transfer sentence "adding the finitely
many windows crossing the shift" was wrong as written (every window from s
longer than the shift crosses it); the honest transfer is an eps shift,
illustrated by `route2_shift.py` (from x_s = 2^10 27 with the anchor
shifted by 10, 72 of 110 windows are eps = 1/10 dips from s and not from
the shifted anchor); Route 1 proves (b) from the original anchor
regardless; repaired in the proof here. (4) Minor, not load-bearing:
"ADDITIVE to the unconditional 3 Delta v <= 2N" fails on 14 -> 7 (v(14) = 0,
v(7) = 3); the cap holds from pd anchors by the definition of pd; repaired
to "pd-anchored" here. (5) Cosmetic: the author's `d3_profile` upper seed
3 bit_length(x_L + 1) is a valid bound for D3(x_L), by the tail bound
above; the evidence does not say why; left as reviewed. (6) Informational:
LP4 is data, not verification, for (b), and the harness says so; (b) rests
on the proof and the two tier-1 premises. (7) Minor, not load-bearing:
(e)'s "rate <= L3 - 1 + o(1)" needs eta~_N = o(N), true on divergent
orbits by L63(ii) and moot on bounded ones, and "linear depth growth at
rate rho forces sustained density >= (1 + rho)/L3" is true as a liminf
statement and false per window (14 -> 7: rho = 3, density 0); the proof
writes the o(1); left as reviewed, on the Roadmap. (8) Cosmetic: the
setting sentence's eta~_N > 0 fails for a window with no odd step (2^10,
N = 5); repaired to >= 0 here. (9) Cosmetic: the clause label L29(1) should
read L29(i); repaired here. (10) Minor, not load-bearing: (c) uses the
undefined terms "linear-rate tower" and "density-deficient anchored
subsequences"; its auditable content is (b) plus liminf O/N >= 1/L3, which
holds; left as reviewed. (11) Cosmetic, evidence only: LP0's certificate
372^24 < 2^39 123^24 certifies delta*_41 > 8/13, not delta*_41 < 1/L3
(which is 124 > 123); the certificate is true and its label wrong; left as
reviewed, on the Roadmap.

**Independence.** The reviewer disclosed a fresh context with only the
assignment text (which named attack surfaces but supplied no verdicts or
author advocacy); no prior contact with L521, its author, its history or
any review of it; no messages received or sent; no delegation; no tree
search; the read set above and nothing else (the card body, every other
card, every research page, every `evidence/verify/` folder, every review or
grade, the rest of `wiki/` and the rest of `anatomy.md` not read); the
frozen subject unchanged for the duration. No excluded communication or
search exposure was disclosed, the grader found none evident, and no
materiality ruling was needed. The grader disclosed reading, as the
non-blind grader, the L521 card body at `4b32b39b7` (for the consumer
reassessment of its fourth condition) and the live ledger rows and card
front matter of L29 and L63 at `13fd3be16`. Reviewer and grader are
identified by role and model only.

**Dependency rows.** As read at `4b32b39b7` from the extraction's standing
rows: L29 proved, tier 1, no stale mark; L63 proved, tier 1, no stale mark.
The proof cites exactly these two, both declared in `depends_on`: L29(i)
(unbounded implies tends to infinity, with pairwise distinct values),
load-bearing in (b) for both routes, and L63(ii) (the unconditional packing
cap, eta~_N = O(log N) on divergent orbits), load-bearing in (b) Route 1;
both are stated for the map C while the claim is about T, and the reviewer
re-derived the elementary transfer (the odd T-values are exactly the
odd-step values of the C-orbit). L63(i) is context only; L29(ii)-(iv) and
L63(iii)-(v) are not consumed; no undeclared claim is cited. The grader
confirmed both rows unchanged in the live ledger at `13fd3be16`, and the
live `collatz/standing.md` at this filing reads the same; the live
`depends_on` is `[L29, L63]` as reviewed.

**Reviewed bytes and the repairs.** The L521 folder was byte-identical to
`4b32b39b7` before this filing
(`git diff 4b32b39b7 HEAD -- collatz/theory/g1_tower/L521_lock_pinch_package`
was empty). At this filing the `statement:` field differs from the reviewed
text by exactly four edits, each named by the grade: clause [d1] reads "At a
fixed anchor s* that is a pd time of minimal Phi_pd among the orbit's pd
times, every pd time k > s* satisfies the floor" where it read "At a fixed
anchor s*, every pd time k > s* satisfies the floor" (the grade's second
condition; finding 1); the setting sentence's "eta~_N = sum over window odd
steps of log2(1 + 1/(3 x_j)) > 0" reads ">= 0" (finding 8); clause (e)'s
"ADDITIVE to the unconditional 3 Delta v <= 2N" reads "ADDITIVE to the
pd-anchored 3 Delta v <= 2N" (finding 4); and clause (b)'s consumed-clause
label "L29(1)" reads "L29(i)" (finding 9). `_proof.md` differs from the
reviewed text by exactly four edits: the [d1] paragraph's hypothesis reads
"a pd time of minimal Phi_pd among the orbit's pd times", the statement's
words, where it read "chosen with Phi_pd minimal among the pd times of the
inventory"; Route 2's closing sentence, which read "Finitely many dips from
the shifted anchor, hence (adding the finitely many windows crossing the
shift) finitely many from the original", now transfers by the eps shift the
report's finding 3 and the grade describe (a dip from s of length m + N'
has at most (1/L3 - eps)(m + N') odd steps, so its tail from the shifted
anchor is an eps'-dip for any eps' < eps once
N' >= (1/L3 - eps) m/(eps - eps'); choosing eps' with eps_B < eps' < eps
and applying the bound at eps' leaves finitely many); the (e) comparison
sentence's "the unconditional combinatorial cap" reads "the pd-anchored
combinatorial cap" (finding 4); and "L29(1)" reads "L29(i)" (finding 9).
The reviewed mathematics is otherwise unchanged; no display, constant or
count changed. The (e) forcing sentence (finding 7) is as reviewed;
`evidence/_index.md` and `evidence/main.py` are the reviewed bytes, so the
LP0 label of finding 11 is as reviewed. This filing also changes the card's
Significance paragraph (the labels [d1] and [d2] now attached to the
sentences they name, the grade's fourth condition), its Standing and its
Roadmap, adds the `evidence/verify/` pages and this folder, and leaves the
card's `tier:` line at 0 and its `status:` at `proved`.

**Legs.** `attacks.py` is the reviewer's independent program (standard
library only; no path, no `tools` import): A1 the necessity witness
re-simulated; A2 the forward exact D3 with its tail-bound certificate; A3
the [d1] witness; A4 the 14 -> 7 window against the "unconditional" cap and
under (e); A5 the battery recount by forward pd (the LP5 triple), the
[d1]-literal violation census and the cap from pd anchors; A6 the L63(ii)
constant to k = 10^5 in both log readings; A7 the identity, (a) and (e) on
3,000 random windows with the Route 1 bound on every eps = 1/10 dip; A8 the
eta~_N = 0 window; A9 the (d) floor on funded windows with arbitrary
endpoints; A10 the tail bound on the three climbers. It prints its results
and exits 0 whenever it runs to completion, so its content is the printed
lines. `route2_shift.py` is the reviewer's anchor-shift illustration
(standard library only), exit 0. `mut_lp5_14.py`, `mut_lp5_firstpd.py` and
`mut_lp6_nofactor2.py` are the three planted controls, each a copy of the
author's `evidence/main.py` at `4b32b39b7` with one leg changed: the first
weakens the LP5 floor's exponent 15 to 14 in both the paired and the
anchored check (lines 316 and 326); the second replaces the anchored leg's
Phi-minimal anchor `min(pds, key=Phi_pd)` by the first pd time `pds[0]`
(line 319), the direct machine form of the [d1] defect; the third drops the
factor 2 from the LP6 ceiling (line 352). Their difference from the frozen
evidence is reconstructed by
`diff <this folder>/mut_lp5_14.py collatz/theory/g1_tower/L521_lock_pinch_package/evidence/main.py`
and likewise for the other two; they import the repository's `tools`
package as the evidence they copy does. `grader_check.py` is the grader's
own check (standard library only), written from the statement and proof
without reading the reviewer's code: the orbit of 3 with its pd times at
indices 0 and 5 and the failed floor in integers and logs, the second
witness on the orbit of 7, the funded ladder 121 -> 91 against the drop
bound, the certificates 3^3 < 2^5 and 3^15 < 2^24, the 14 -> 7 window, and
the eta~_N = 0 window; it prints its results and exits 0. From the
repository root, with `W` this folder:

```sh
W=collatz/theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_4b32b39b7
python3 $W/attacks.py
python3 $W/route2_shift.py
python3 $W/grader_check.py
uv run --no-sync python $W/mut_lp5_14.py --quick; echo "mut_lp5_14 exit $?"
uv run --no-sync python $W/mut_lp5_firstpd.py --quick; echo "mut_lp5_firstpd exit $?"
uv run --no-sync python $W/mut_lp6_nofactor2.py --quick; echo "mut_lp6_nofactor2 exit $?"
uv run --no-sync python collatz/theory/g1_tower/L521_lock_pinch_package/evidence/main.py --quick
uv run --no-sync python collatz/theory/g1_tower/L521_lock_pinch_package/evidence/main.py
```

`attacks.py` prints twenty lines: A3
`floor holds? False lhs = 32768 rhs = 303256405652583481344 ; window funded? False`,
A5 `pairs = 45514 (frozen 45514) funded = 17362 (frozen 17362) anchored =
6458 (frozen 6458); floor holds on all: True` and
`[d1]-literal violations on battery (pd anchor, later pd time, floor fails): 331049 first: ('odd 3 N=50', 0, 3, 5, 1)`,
A7 `identity True floor (a) True ceiling (e) True Route-1 bound on 2117
dips: True`, and every other verdict `True` where truth is claimed and
`False` where the report exhibits a failure (A2 `pd(14): False`, A4
`cap holds? False`); exit 0, about fifteen seconds here (the report says
about six). `route2_shift.py` prints
`windows that are dips from s but not from s': 72 first (N', O) = (1, 1)`
and `dips from both: 0 ; dips from s' only: 0`, exit 0, under a second.
`grader_check.py` prints thirteen lines (the [d1] floor
`False 32768 303256405652583481344`, `log2(x_k+1) = 1.0` against
`(8/13) R_M(x_s) = 1.7445...`, `floor from anchor 7 to 1: False`,
`121->91 funded: True`), exit 0, under a second. Each mutant in `--quick`
mode ends `FAILURES (1 of 9 checks)` naming its leg -- LP5 for the first
two (the second reporting 16013 anchored pd times in place of 6458, every
pd time after the first being anchored under the plant), LP6 for the
third -- exit 1, about ten seconds each. The author evidence ends
`ALL CHECKS PASS (9 checks)` in both modes, exit 0, full mode printing the
frozen counts 20,325 (LP3), 17,362 funded of 45,514 pd pairs and 6,458
anchored (LP5), 30,000 (LP6) and 420 (LP7), about ten seconds each here.
At this filing every line above ran as written, the `tools`-importing legs
through `uv run --no-sync python` (Python 3.12 from the repository `.venv`)
and the standalone legs under `python3` (Python 3.13), and gave these
results. `attacks.py.log`, `route2_shift.py.log`, `grader_check.py.log` and
the three `mut_*.py.log` files are the outputs captured at this filing
from those runs (the reviewer and grader recorded no output files); they
show what the legs print and carry no weight of their own. Nothing else of
the grader's is filed beyond `grade.md` and `grader_check.py`.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement field (with its Setting sentence and map bracket),
the proof and the author evidence as written at `4b32b39b7`, under the full
report contract: restatement of every clause, a checklist with every mode
and pattern given a verdict, three re-derived weakest steps (the C-to-T
transfer of L29(i) and L63(ii), the (d) drop bound, the (e) ceiling), the
strongest attack (the [d1] witness, which succeeded), the dependency
reading, and fourteen attacks with runnable legs and planted controls. The
verdict is a disproof of one clause of the frozen statement, not a defect
confined to its proof: the grade rules the literal reading fair (reading
"the floor" as carrying (d)'s funded hypothesis would make [d1] an empty
restatement of (d), while the sentence's second half asserts an
unconditional floor). The grade asserts no tier; the record warrants the
refutation and nothing more, and the repaired statement is outside it. The
reviewer's prospective reading that the repaired text would survive these
attacks is advisory. All machine legs are finite (the battery of 505
windows, random windows with starts up to 2^70, the L63(ii) constant to
k = 10^5); the all-orbit content of (a), (b), (d) and (e) rests on the
proof, re-derived in the report's part (c) and the grade's section 3, and
(b)'s finiteness on the two tier-1 premises, no divergent orbit existing to
sample. The review does not assess the card's Standing or Roadmap text, the
research collections that read the package, or the consumers L308, L309 and
L305, which the grade's fourth condition reassesses by what they read (the
(e) ceiling and [d2]; none reads [d1]). Tier 2 is not in reach: no Lean
declaration exists for L521.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended, each `title` its own
heading. Inside the report's Subject block, the frozen-revision item names
the review worktree neutrally instead of by a path outside the repository;
the extraction folder is described ("a frozen extraction folder in scratch
outside the repository, not filed") instead of located; the code-location
item names this folder in place of the reviewer's scratch `work/` folder
(the files sit flat here under the same names); the mutant and
author-evidence rerun lines write the review worktree as `<worktree>` with
a gloss naming it the read-only worktree at `4b32b39b7`, the
author-evidence item reflowed around the gloss; and the last Independence
bullet names the reviewer's scratch folder neutrally. Inside the grade, the
Report graded item names `report.md` in this folder and places the
reviewer's scratch location at grading time, and the Subject item names the
review worktree neutrally; the grade's contract table and fifth condition
keep the `work/` names the grader wrote for the reviewer's code as it stood
at grading time. `attacks.py`, `route2_shift.py`, the three mutants and
`grader_check.py` are filed unchanged; none carried a path. The
machine-local paths removed carried a home-directory user name and a
scratch prefix; no other name of a person, seat, session or harness was
present to remove. These edits were made at filing by an integrator who is
neither the reviewer nor the grader, after the grade was written. The
report's counts, findings, verdict and the grade's conditions are
unchanged. Reviewer and grader are identified by role and model only.
