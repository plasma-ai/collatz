---
name: theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/grade
title: 'Grade: L32 (class-A statistics), refutation-charge whole-claim review'
desc: |
  Grade of the L32 refutation-charge whole-claim review at subject revision
  01e88d5a0 by a separately spawned fresh-context session (Claude Fable 5.1):
  contract and independence checks with the content test, re-derivations of
  the heavy-word count bound, the covering claim and the part (ii)
  bookkeeping by the grader's own exact arithmetic, reruns of the author
  evidence, the reviewer's checks and the planted controls; grade PASS,
  verdict refutation-failed warranted, tier 1 asserted with conditions.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# Grade: L32 (class-A statistics), refutation-charge whole-claim review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this grading
  assignment; delegated nothing; received no messages.
- **Report graded:**
  `collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**), with its programs beside it (under `work/` at
  grading time; filed flat in that folder).
- **Subject:** revision `01e88d5a0` (`01e88d5a0095d98557da460abc3b43cf79eda510`),
  read from a read-only worktree of that revision
  (HEAD confirmed, working tree clean). Paths:
  `collatz/theory/g2_divergence/b2/L32_class_a_statistics/_index.md`
  (statement field), `.../_proof.md`, `.../evidence/_index.md`,
  `.../evidence/main.py`; L32's row of `collatz/standing.md`. No
  `evidence/verify/` exists at this revision. `depends_on: []`.
- **Grader read set:** `wiki/verification.md` (Independence and the
  assignment; Report contract; Grading and claim standing; Audit checklist;
  Collatz-specific), `wiki/anatomy.md` "Tiers", the four subject files above,
  the two ledger rows, the frozen extraction folder (scratch, not filed),
  the report and every file under its `work/`, and `tools/core/maps.py` and
  `tools/core/words.py` (the helpers the evidence imports).

## Grade

**PASS.**

## Tier

**Tier 1 asserted.** Under `wiki/verification.md` "Independence and the
assignment", a PASS grade on a refutation-charge whole-claim review whose
verdict is refutation-failed is the tier-1 acceptance; this grade is that
acceptance. The card records tier 1 citing this grade and asserts none of its
own. No tier 2 is asserted: L32 has no Lean declaration and this was not a
fidelity audit.

## (1) Contract check

Every required part is present and identifiable:

- Subject block (report lines 3-56): reviewer role and model, independence
  facts, frozen revision (short and full id), repository-relative paths of the
  statement, proof, evidence and standing row, the exact claim scope and
  convention (the whole statement field; no separate conventions paragraph,
  which I confirmed on the card), the read set and the not-read list, the
  location and rerun instructions of the independent code, and the verbatim
  author-evidence rerun with its result.
- Independence section (58-67).
- (a) Restatement (69-87): I compared it clause by clause with the statement
  field. All quantifiers survive: Ax1 "for every integer N >= 1"; Ax2 both
  branches; Ax3 "for every integer N >= 4, every integer k with
  1 <= k <= (1/2) log2 N, and every word w of length k"; sigma with the
  empty-set convention; dbar along {s <= N}; (i) "for every fixed integer
  k >= 1" plus the consequence sentence; (ii) with theta = 0.97 and the
  "for all k >= 1" inside E; the "from Ax1-Ax3 alone" pin; the charter-map
  bracket. Nothing is weakened or strengthened.
- (b) Checklist verdicts (89-166): all seven canonical failure modes, all
  twelve named patterns, the Collatz-specific 2-adic item, and the two
  neighboring disciplines each carry an explicit verdict; I matched the list
  against `wiki/verification.md` lines 352-449 and 449-end item by item. No
  silence.
- (c) Weakest steps (168-223): three, re-derived in the reviewer's own words.
- (d) Strongest attack (225-252): the Ax3 slack-allocation attack, with the
  reason it fails, plus a second attack on the thin margin of 1/200.
- (e) Dependencies (254-260) and the "Dependency standing read" section
  (338-342): `depends_on` empty, proof cites no claim; (e) is vacuous. I
  confirmed the proof cites no `L<n>` and consumes no claim.
- Attacks run (262-311): nine, each with an outcome.
- Numbered findings (313-336): three, each with severity and load-bearing
  status.
- Verdict (344-351): **refutation-failed**, written in full.
- Limitations (353-370). Independence facts (372-380). Reviewer identified
  by role and model only.

Not a batch, so the batch reproduction leg is not required; the reviewer
nonetheless used structurally different routes (Pascal-row recursion and a
rational lower bound on e^(-1/200), against the author's `math.comb` and a
rational upper bound on e^(1/200)).

## (2) Independence check

- The report's disclosures: fresh context; read only the extraction, `tools/`
  and the two law pages; not the card, other cards, research pages,
  `evidence/verify/`, reviews or grades; no tree search; no messages; no
  delegation. Its identification is by role and model only.
- Content test: I grepped the report for material that exists only in the
  excluded card text at `01e88d5a0` (Hoeffding, L33/L34/L49, Lemma M, the
  unretained earlier review's depth-600 and 13625-counterexample figures, the
  door names, the (1, 1, 3) constants). None appears. Everything the report
  uses is in the frozen proof, the evidence, the extraction's standing row,
  or `tools/`. The genuine-map constants the report gives, (1, 1, 1), are its
  own derivation (Terras bijection gives each word one residue class, so
  count(w, N) is within 1 of N 2^(-k)); they differ from the card's (1, 1, 3)
  only by taking a tighter valid C2, and neither figure is a claim surface.
- Subject integrity: I confirmed the extraction's `_proof.md`,
  `evidence/main.py` and `evidence/_index.md` are byte-identical to the blobs
  at `01e88d5a0` (`git show | diff -q`), and that the extraction's statement
  text equals the card's statement field.
- No exposure to rule on.

## (3) Mathematical check (not on trust)

Re-derived by hand, then confirmed by my own exact-arithmetic program run
inline (no file written):

1. **Fact 2 (heavy-word count), the load-bearing step.** For t > 0,
   1_heavy(w) <= exp(t(2a(w) - k - k/10)); summing over all 2^k words,
   sum_a C(k, a) u^(2a - k) = (u + 1/u)^k (checked exactly for k <= 14 with
   u = 3/2), so #heavy <= 2^k e^(-tk/10) cosh^k t; cosh t <= e^(t^2/2) because
   (2m)! >= 2^m m! (checked m <= 120); at t = 1/10 the per-step exponent is
   exactly -1/200. Valid for every k >= 1 with no probabilistic content. Own
   numeric route: #heavy(k) <= 2^k (199/200)^k, a stricter cap since
   1 - x <= e^(-x), holds for all 1 <= k <= 700 with at most 52.3 % of the
   cap used (k = 9). I also confirmed the author's certificate direction:
   10^8 e^(1/200) = 100501252.086 <= X = 100501253.
2. **Facts 1 and 3 and the covering claim of (i).** bit_length(3^200) = 317,
   so 3^200 < 2^317 and log2(lambda) < -513/4000 < -1/8. Unrolling Ax2 with
   positive multipliers gives s(T^k x) <= (3^a / 2^k) s(x) + C1 k (3/2)^k. For
   light V_k(x) and s(x) > R_k the dip s(T^k x) < s(x) is strict; the a =
   11k/20 overlap is harmless because no disjointness is used. Ax3 applies at
   depth k for N >= 4^k; heavy mass <= e^(-k/200) N + o(N); small mass is a
   constant. Sanity on the genuine shortcut map (a member with C1 = 1): for
   k <= 12 and n <= 2^16, every n with sigma(n) > k is heavy at depth k or
   n <= R'_k (R'_k >= R_k via lambda^k <= 0.9171^k); zero violations.
3. **Part (ii) bookkeeping.** 7/160 - 3/100 = 11/800; 73 * 11 = 803 > 800 >=
   792 (N1 = 2^73 least power of two); log2(3/2) < 117/200;
   (7/20)(117/200) = 819/4000; theta/2 = 1940/4000; slack 1121/4000;
   4 * 1121/4000 > 1 so t(N) = log2(2N) N^(-1121/4000) is decreasing for
   N >= 32 (numerically it is decreasing from N = 18); N2(C1 = 1) = 2^24 with
   j = 23 failing, exactly as proof and evidence state; the depth restriction
   k* = ceil(0.35 log2 N) <= (1/2) log2 N, checked exactly for every N in
   [4, 2^14), fails last at N = 63 and holds for all N >= 128; all four
   final exponents < 1, the largest 3993/4000.

Evidence and programs rerun:

- Author evidence, the verbatim rerun line from the extraction with
  `PYTHONPATH` at the worktree: `ALL CHECKS PASS (17 checks)`, exit 0, 0.29 s;
  `--quick`: 17 checks, exit 0; `tools` resolved to the worktree. Also rerun
  from the committed path in the worktree: 17/17, exit 0.
- Reviewer's `independent_checks.py`: 24 checks ok, exit 0, 0.68 s.
- Planted controls: `plant_a` (3^200 < 2^316), `plant_b` (N1 = 2^72),
  `plant_c` (rate 1/100), `plant_e` (N2 at j = 23), `plant_f` (charter map
  substituted) each exit 1; `plant_d` (rate 1/190) exits 0 and `plant_c
  --quick` exits 0, exactly as Finding 1 reports. The diffs are single-line
  mutations of the author's file, as described.

The reviewer's three findings are real observations and none is a defect in
the statement or a load-bearing step: Finding 1 (the k <= 400 sweep cannot
separate rate 1/200 from 1/190) is true and immaterial because Fact 2 is
proved analytically for every k; Finding 2 (dbar's denominator) is resolved
by Ax1; Finding 3 correctly classifies leg 5 as a non-vacuity check.

## (4) Verdict warrant

The report meets the contract, its independence record is clean, and its
verdict is warranted by what I checked: the proof of L32 is a complete,
self-contained argument from Ax1-Ax3 with three exact non-rational inputs,
and every load-bearing step I re-derived holds with the room the report
states (11/800 and 1121/4000 in part (ii); a factor of about 1.9 in Fact 2 at
every depth checked). **PASS.**

## Conditions for filing

1. Retain this record under
   `collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/`:
   the report, this grade, and the reviewer's programs from `work/`
   (`independent_checks.py`, `sweep_power.py`, `probe_genuine_t.py`,
   `plant_a.py` .. `plant_f.py`) with their rerun instructions. The record
   identifies its subject by revision `01e88d5a0` and the repository-relative
   paths above, per convention 9. The report and this grade already carry no
   names of people, seats, sessions or harnesses.
2. The card records tier 1 citing this grade and asserts no tier of its own;
   it names the reviewer and grader by role and model (fresh-context session,
   Claude Fable 5.1, each). Its Standing paragraph must be reconciled in the
   same change: the current paragraph describes an earlier review with no
   retained record (a verifier quotation the reviewer could not check), and
   must instead quote this record's verdict, **refutation-failed**, and grade,
   PASS; the roadmap item "Tier 1 needs a retained record under
   `evidence/verify/`" closes in the same change.
3. Verdict words appear in full wherever carried.
4. Regenerate the ledger and run the gates after the card changes
   (`collatz ledger`, wiki update and lint on all three roots,
   `collatz gate`). The Lean gate is not implicated: no Lean artifact is
   touched and no tier 2 is asserted.

No condition attaches to the mathematics. Finding 1 may be worth a sentence
on the evidence index page so the sweep is not read as the warrant for the
rate; that is the integrator's choice, not a requirement of this grade.
