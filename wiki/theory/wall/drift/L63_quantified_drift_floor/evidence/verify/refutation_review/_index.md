---
name: theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L63 as of
  2026-09-18: the reviewer's report (verdict refutation-failed on
  the whole statement; four findings, none load-bearing) and the separate
  grader's grade (PASS; the tier-1 acceptance), both by fresh-context
  sessions identified by role and model, with the reviewer's two programs
  and two planted controls, the grader's spot-check, and the outputs
  captured at filing; it warranted the statement as it stood before the
  repair of 2026-10-07, not the repaired statement.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-10-31T21:20:00Z
---

# theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/_index|..]]

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/grade|grade]]: Grade of the L63 refutation-charge whole-claim review as of 2026-09-18 by
a separately spawned fresh-context session (Claude Fable
5.1): contract and independence checks with the content test, extraction
fidelity against the frozen revision, the grader's own exact-arithmetic
spot-check, reruns of the author evidence, the reviewer's code and the
planted controls; grade PASS, verdict refutation-failed warranted, tier 1
asserted with filing conditions.

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/grader_spot.py|grader_spot.py]]: ...

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/grader_spot.py.log|grader_spot.py.log]]: ...

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/independent.py|independent.py]]: ...

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/independent.py.log|independent.py.log]]: ...

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/planted_a.py|planted_a.py]]: ...

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/planted_a.py.log|planted_a.py.log]]: ...

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/planted_b.py|planted_b.py]]: ...

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/planted_b.py.log|planted_b.py.log]]: ...

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L63 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): all five clauses re-derived --
the identity by the additive integer route, the packing cap and its
headline constant in their own units for every k and every start
n_0 <= 200000, the (iii) and (iv) displays, the 3n-1 mirror -- the author
evidence rerun with two planted controls; verdict refutation-failed, four
findings, none load-bearing.

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/residue_fix.py|residue_fix.py]]: ...

[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/residue_fix.py.log|residue_fix.py.log]]: ...

***

**Subject.** L63 as of 2026-09-18, read from a frozen extraction
of these paths: the `statement:` field of
`wiki/theory/wall/drift/L63_quantified_drift_floor/_index.md` with the
card's Conventions and Scope paragraphs (the reviewer read nothing else of
the card), `_proof.md`, `evidence/_index.md` and `evidence/main.py`; the L63
row of `wiki/standing.md` as of 2026-09-18; no premise file, `depends_on`
being empty. Also read, in a read-only worktree at that revision:
`docs/verification.md`, the Tiers section of `docs/anatomy.md`, and, of the
shared package, `tools/__init__.py`, `tools/core/harness.py` and
`tools/core/maps.py`. The grader diffed the extraction's `_proof.md`,
`evidence/_index.md` and `evidence/main.py` against the committed files of
2026-09-18 (identical) and the extracted statement field against the frozen
front matter (identical), and checked the Conventions and Scope paragraphs
against the card body as of 2026-09-18. The extraction is not retained; the
subject is the named paths as they stood on 2026-09-18. No
`evidence/verify/` existed on that date.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran ten attacks and returned **refutation-failed** on the
whole statement. The identity (i) was recomputed by the classical additive
integer form n_p 2^{e_p} = 3^{k_p} n_0 + sum_r 3^{k_p - 1 - r} 2^{e(j_r)}
and matched against the product P_p for every start n_0 <= 3000 over 150
cuts and on the 63728127 ride over 400 cuts, and M_p = 6^{D_p} re-derived;
the packing majorization m_i >= 2i - 1 was re-derived with its equality case
and swept exactly over every start n_0 <= 20000 at every cut before the
first repeated odd value (maximum P_p / C(k_p) exactly 1; the equality set
exactly the windows with odd values {1} or {1, 3, 5}, 84 (n_0, p) pairs,
k in {1, 3}; the orbit of 3 attaining C(3) = 128/81 at k = 3, not k = 4 as
the assignment text said); the headline constant was attacked in its own
units (C(k)^6 <= LB(e^3) k exactly for k <= 1500 with a rational lower
bound of e^3; the float margin 1/2 + (1/6) log k - log C(k) at least 0.21
for k <= 10^6, minimum at k = 1; the S-chain margin exactly 1/6 at k = 1
and increasing; H_m <= 1 + log m re-derived by integral comparison and
checked for m <= 10^6 including m = 1, 2); the (iii) display, the (iv)
floors and the headline shape were swept over every distinct-window cut of
every start n_0 <= 200000 (minimum (iii) slack 0.1185; the k_p = 0 floor
attained at powers of two); the O-notation of (iii) was checked as a claim
surface; the (iv) exclusion was shown to use nothing beyond (i), (ii),
k_p <= p and the no-repeat property of a divergent orbit, the log floor
crossing the (100)^inf line for n_0 = 2^25 + 1 from p = 196 on; the germ
sentences were checked (the orbit of 1 rides (100)^inf with
P_{3m} = (4/3)^m; the length-3m prefix is realized exactly by
n_0 = 1 (mod 4^m); 2^{2m+1} + 1 rides (100)^m and not (100)^{m+1} for
m <= 40; 2^25 + 1 rides (100)^12 exactly with twelve distinct odd values
and n_36 = 2 * 3^12 + 1; the only positive orbit with full itinerary
(100)^inf is n_0 = 1); the mirror (v) was checked exactly on every 3n-1
orbit n_0 <= 10000 over 300 cuts with the boundary's full equality set
{(2^a, a)}; the (v) gloss was read literally against the orbit of 1; and
the author evidence was read leg by leg against its index, rerun in both
modes (30 and 41 checks, exit 0) and mutated by two planted controls. Four
findings, none a defect of the frozen statement or of a load-bearing step:
the last sentence of (v), "The +1 system may dip below 1/n_0 by at most the
logarithmic budget of (ii)", carries (ii)'s distinctness hypothesis only
through the words "of (ii)" and fails read free-standing on the orbit of 1
(p = 6: M_6 = 9/16 below 1/(n_0 C(2)) = 27/40; M_{3m} = (3/4)^m dips
without bound), the proof's own wording and the Scope paragraph giving the
intended reading (Finding 1, low); the evidence legs "(ii) headline shape
P_p^6 <= e^3 k_p on data" and "(iii) density-edge certificate" run only on
rides with large odd values, so a planted copy with the constant weakened
to 1/4 passes all 41 checks and those legs do not test the constant 1/2,
which the proof warrants with margin at least 0.21; a one-line exact check
C(k)^6 <= LB(e^3) k for k <= 10^4 would discriminate, failing at k = 1
under the plant since (4/3)^6 exceeds e^{3/2} (Finding 2, low); the
Conventions sentence "every inequality a claim depends on carries a
rational or integer certificate form" overreaches, the proof depending on
H_m <= 1 + log m without a certificate form, and the evidence index and
`main.py` docstring call 3^{6k} n_0^6 k e^3 >= 2^{6e} an "exact integer
certificate" though it contains e^3 and is decided with a rational lower
bound (Finding 3, low, wording only); the proof's (iv) closing display
gives the slope constant as c = 1/(6 log 6) + o(1) where the display yields
exactly c = 1/(6 log 6) (Finding 4, trivial, proof text only). The grader
(separately spawned fresh-context session, Claude Fable 5.1, distinct from
author and reviewer; `grade.md`) found every contract part present under an
identifiable heading, ran the content test for independence (searching the
report for material that exists only in the excluded card body and for the
ids of the cards that cite L63; none appears; every number and id traces to
the extraction or to the reviewer's own computation), confirmed the
extraction against the frozen revision, reran the author evidence in both
modes, the reviewer's `independent.py` (the report's numbers reproduced;
exit 1 on exactly the one line the report's Limitation 7 names) and
`residue_fix.py`, diffed both planted controls against the frozen `main.py`
and reran them with the outcomes the report states, re-derived the cap and
its headline constant and the log chain with the (iv) exclusion by hand and
by its own exact-arithmetic program (`grader_spot.py`: C(k)^6 <= LB(e^3) k
for k <= 3000, minimum margin at k = 1; the orbit of 3 at k = 3 and k = 4;
the identity and cap for n_0 <= 6000 with the equality set {1, 3}; the
Finding 1 witness; H_m <= 1 + log m for m <= 200000 and the S-chain margin
1/6; the (iii) integer certificate on the rides of 27, 703 and 871; the
mirror on n_0 <= 3000 with the orbit of 8), confirmed the witnesses of
Findings 1 and 2, resolved the reviewer's Limitations 1-3 from the L44,
L29, L31 and L10 rows (L31's clause (iii)(c) is the liminf edge for C that
(iii) refines and derives; the "k_p = 4" in the assignment text was an
assignment defect, the frozen proof and evidence saying k_p = 3), made the
verifier-quotation check on the card's Standing and Adversarial standing
text, and graded the report **PASS**, the verdict **refutation-failed**
warranted: the tier-1 acceptance of the whole statement, applying to the
statement field with its Conventions and Scope paragraphs, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` as they stood on 2026-09-18,
under the five filing conditions listed in the grade (record filed with the
named files and this statement about `independent.py`'s exit code; the
machine-local `sys.path` insertion replaced as visible mechanical path
maintenance; the card citing the grade by role and model and asserting no
tier of its own with Standing and Roadmap reconciled; the live `depends_on`
confirmed empty; disclosure on the card if Finding 1's wording repair is
ever adopted). No tier 2: L63 has no Lean declaration and this was not a
fidelity audit.

**Independence.** The reviewer disclosed a fresh context with only the
assignment text; no authorship of or collaboration on L63; no messages
received or sent; no delegation; no tree search; the read set above and
nothing else (the card body, every other card, every research page, every
`evidence/verify/` folder and every review or grade not read); the frozen
subject unchanged for the duration. No excluded communication or search
exposure was disclosed, the grader found none evident, and no materiality
ruling was needed. The grader disclosed reading, as the non-blind grader,
the L63 card body as of 2026-09-18 (Standing, Adversarial standing,
Roadmap) and the L31, L29, L44 and L10 ledger rows, for the
verifier-quotation check and to resolve the reviewer's limitations.
Reviewer and grader are identified by role and model only.

**Dependency rows.** The report read the L63 row of `wiki/standing.md`
as of 2026-09-18: proved, tier 0, no stale mark (the subject's own row).
`depends_on` is empty and no ledger row is consumed as a premise: from the
frozen bytes the four mentions are L44 (the identity M_p = 6^{D_p},
checked in one line; terminology), L29 (a positive orbit that repeats a
value is eventually periodic; re-derived in place), L31 (the liminf density
edge; a derivation target) and L10 (the value floor; informative, nothing
consumes it), so contract part (e) is satisfied vacuously; the grader
confirmed the classification. The live ledger before this filing read the
same row, and the live `depends_on` is still empty; this filing sets L63's
row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L63
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no
tier of its own, and this filing supplies none. The proof consumes no claim
as a premise, so no premise's later standing can make this acceptance stale
under the standing rules. On 2026-10-07 the last sentence of the
statement's (v) was repaired (this record's Finding 1), which made a new
frozen subject; this record warrants the statement as it stood before that
repair and not the repaired statement, whose tier 1 rests on the record in
`evidence/verify/refutation_review_2/`.

**Reviewed bytes.** The `statement:` field with the card's Conventions and
Scope paragraphs, `_proof.md`, `evidence/_index.md` and `evidence/main.py`
are the reviewed bytes: before this filing the folder was unchanged since
2026-09-18, the filing building on that day's tree. This filing changes the
card's `tier:` line, `updated:` stamp and body (Standing and Roadmap), adds
the `evidence/verify/` pages and this folder, and adds the generated
`verify/` index row and a new `updated:` stamp to `evidence/_index.md`; no
mathematical text changed, and the statement field, the Conventions and
Scope paragraphs, `_proof.md`, the prose of `evidence/_index.md` and
`evidence/main.py` are byte-identical to their text of 2026-09-18, and
still so on 2026-10-03. None of the four findings' wording or harness
suggestions is applied here; each is an edit to a reviewed byte and, when
made, is disclosed on the card's standing line, the acceptance being of the
frozen text (the grade's fifth condition).

**Legs.** `independent.py` is the reviewer's exact-arithmetic leg (it
imports `collatz_c` and `c_step` from the shared `tools` package, placing
the repository root, resolved from its own location, on `sys.path`): the
additive identity route, the exact sweep to n_0 <= 20000 and the float
sweep to n_0 <= 200000 with the equality census, the headline constant in
its own units to k = 1500 exactly and k <= 10^6 in floats with the S-chain
margin, H_m <= 1 + log m to m <= 10^6, the (iv) certificate and realizer
sentences with the p = 196 crossing, the mirror on n_0 <= 10000 with its
equality set, the (v)-gloss witness, and M_p = 6^{D_p}; 31 checks. It
exits 1 as run: one line encodes the reviewer's own mis-stated residue
conjecture, that n rides (100)^m iff n = 1 (mod 2^{2m+1}), which is the
class of the length-3m+1 prefix (100)^m 1, not of (100)^m; every other
check, and every check of a sentence of the claim, passes (30 `[ok]` lines,
one `[FAIL]` line), and the file is filed as run, not edited to exit 0.
`residue_fix.py` is the reviewer's correction: the length-3m prefix (100)^m
is realized iff n = 1 (mod 4^m), checked for m <= 7, and the first 42
symbols of the orbit of 2^25 + 1 are (100)^12 101 000, so it rides (100)^12
and not (100)^13; it prints three lines and exits 0. `planted_a.py` and
`planted_b.py` are the two planted controls, each a copy of the author's
`evidence/main.py` as of 2026-09-18 with the constant of one leg changed:
`planted_a.py` weakens the headline constant from 1/2 to 1/4 (lines 128 and
131: the headline check becomes P_p^12 <= e^3 k_p^2 and the (iii)
certificate 3^{12k} n_0^{12} k^2 e^3 >= 2^{12e}) and is the control the
harness does not catch (Finding 2); `planted_b.py` replaces the cap's
2i - 1 by 2i + 1 (line 81) and is caught by the tightness leg alone. Their
difference from the frozen evidence is reconstructed by
`diff <this folder>/planted_a.py wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/assets/frozen_subject/collatz/theory/wall/drift/L63_quantified_drift_floor/evidence/main.py`
and likewise for `planted_b.py`; that retained copy is `evidence/main.py` as it
stood on 2026-09-18, from which the live file differs as the card's Standing
lists. `grader_spot.py` is the grader's own spot-check (standard library only,
`math` and `fractions`; no path, no `tools` import), written from the statement
and proof; it prints its results and exits 0 whenever it runs to completion, so
its content is the printed lines, not the exit code. From the repository root,
with `W` this folder:

```sh
W=wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review
uv run --no-sync python $W/independent.py; echo "independent exit $?"
uv run --no-sync python $W/residue_fix.py
python3 $W/grader_spot.py
uv run --no-sync python $W/planted_a.py; echo "planted_a exit $?"
uv run --no-sync python $W/planted_b.py; echo "planted_b exit $?"
uv run --no-sync python wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/main.py --quick
uv run --no-sync python wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/main.py
```

`independent.py` prints 30 `[ok]` lines, the one `[FAIL]` line
`(iv) n rides (100)^m iff n = 1 (mod 2^{2m+1}), m <= 6 sampled` and ends
`REVIEWER CHECKS: FAILURES: [...]` naming that line, exit 1, about 22 s
(the report says about 29 s). `residue_fix.py` prints
`prefix (100)^m (length 3m) realized iff n = 1 mod 4^m, m<=7: True`, the
42-symbol itinerary and `prefix (100)^12 = True ; (100)^13 prefix = False`,
exit 0, under 1 s. `grader_spot.py` prints sixteen result lines (every
`True` or `OK`, the headline margin minimum at k = 1, P = 512/243 against
C(4) = 2816/1701 at k = 4 on the orbit of 3, M_6 = 9/16 against 27/40), exit
0, about 42 s. `planted_a.py` ends `ALL CHECKS PASS (41 checks)`, exit 0;
`planted_b.py` ends `FAILURES (1 of 41 checks): (ii) tightness: orbit of 3
attains P = C(3) = 128/81 exactly`, exit 1, the `[FAIL]` line carrying
`P=128/81, odd values (3, 5, 1)`; each under 2 s. The author evidence ends
`ALL CHECKS PASS (30 checks)` in `--quick` mode and
`ALL CHECKS PASS (41 checks)` in full mode, exit 0. At this filing every
line above ran as written, the `tools`-importing legs through
`uv run --no-sync python` (Python 3.12 from the repository `.venv`) and
`grader_spot.py` under `python3` (Python 3.13), and gave these results.
`planted_a.py.log` and `planted_b.py.log` are the reviewer's own
transcripts, byte-identical to the outputs of the reruns at this filing;
`independent.py.log`, `residue_fix.py.log` and `grader_spot.py.log` are the
outputs captured at this filing from those runs (the reviewer and grader
recorded no output files for them), and the captures show what the legs
print and carry no weight of their own. Nothing else of the grader's is
filed beyond `grade.md` and `grader_spot.py`.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement with its Conventions and Scope paragraphs, the
proof and the author evidence as written on 2026-09-18, under the full
report contract: restatement of all five clauses, a checklist with every
mode and pattern given a verdict, three re-derived weakest steps (the cap,
the log chain, the linear-decay exclusion), the strongest attack (the
headline constant in the claim's own units, failing with uniform slack),
the dependency reading (vacuous), and ten attacks with runnable legs and
planted controls. The grade's PASS is the tier-1 acceptance of the whole
statement. All machine legs are finite (starts to n_0 <= 200000, the cap to
k = 1500 exactly and 10^6 in floats, the mirror to n_0 <= 10000); the
all-k, all-orbit content rests on the proof, re-derived by hand in the
report's part (c) and the grade's section 3. The classical bound
H_m <= 1 + log m was re-derived by integral comparison and checked in
floats; no exact machine certificate for it exists on the page or in the
legs, as the report's Limitation 5 says. The review does not assess the
card's Standing, Adversarial standing or Roadmap text, the research
collection or its doors, or the earlier unretained review the card
described; the harness leg Finding 2 suggests is not added. Tier 2 is not
in reach: no Lean declaration exists for L63.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended, each `title` its own
heading. Inside the report's Subject block, the frozen-subject item names
the review worktree neutrally instead of by a path outside the repository;
the extraction folder is described ("a frozen extraction folder in scratch
outside the repository, not filed") instead of located; the code-location
item names this folder in place of the reviewer's scratch `work/` folder,
drops the `work/` prefixes (the files sit flat here under the same names),
and describes the filed import (the repository root resolved from the
file's own location) where the reviewer's text said the file inserted the
worktree on `sys.path`; the author-evidence rerun item writes the review
worktree as `<worktree>` in the rerun line and adds one line glossing
`<worktree>` as the read-only worktree of the repository as it stood on
2026-09-18; and the last Independence-facts bullet names the review
worktree, the repository's main checkout and the reviewer's scratch folder
neutrally. In the report's attack 6, one line break that split the
hyphenated word "non-eventually-periodic" (read by the wiki lint as a
dangling hyphen) moved so the word sits on one line, whitespace only. Inside
the grade, the Report graded item names `report.md` in this folder and
places the `work/` location at grading time; the Subject item names the
review worktree neutrally; the Grader's own checks item names
`grader_spot.py` as filed here in place of its scratch path; the Author
evidence rerun item writes `PYTHONPATH=<worktree>` with the same gloss; and
the second filing condition says "the machine-local path of the review
worktree" in place of that path. In `independent.py` and `residue_fix.py`
the one `sys.path` insertion of the review worktree's machine-local path is
replaced by the repository root resolved from the file's own location with
`pathlib` (each file gains `import pathlib`); no other line changed, no
mathematical check changed, and `independent.py` still exits 1 on its
residue line (the grade's first and second conditions). `grader_spot.py` is
filed unchanged. The machine-local paths removed carried a home-directory
user name and a scratch prefix; no other name of a person, seat, session or
harness was present to remove. These edits were made at filing by an
integrator who is neither the reviewer nor the grader, after the grade was
written. Path maintenance after filing: the planted controls' reconstruction
line diffs against the retained copy of `evidence/main.py` as it stood on
2026-09-18, under `evidence/assets/frozen_subject/`, in place of the committed
`evidence/main.py`; no control, check or verdict changed. The report's counts,
findings, verdict and the grade's conditions are unchanged. Reviewer and grader
are identified by role and model only.
