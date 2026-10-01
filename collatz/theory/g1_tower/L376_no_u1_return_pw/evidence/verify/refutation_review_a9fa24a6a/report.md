---
name: theory/g1_tower/L376_no_u1_return_pw/evidence/verify/refutation_review_a9fa24a6a/report
title: L376 refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L376 at revision a9fa24a6a by a
  fresh-context session (Claude Fable 5.1): LEMMA PW, LEMMA D and the
  theorem chain re-derived, the fenced measure confirmed on the whole fence
  q < q_217 by a convergents-plus-Legendre route, a counterexample search
  over 30,425 mantissa-return pairs, every constant, bracket and table
  value reproduced, planted controls on the author harness; verdict
  refutation-failed, with clause (b) found load-bearing on L328 at tier 0.
tags: []
sources: []
created: 2026-09-18T04:00:00Z
updated: 2026-09-18T04:00:00Z
---

# L376 refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context with no prior contact with this claim, its authors, or any
  consumer of it; given only the assignment text; no messages received or sent
  during the review; no delegation; no other review, grade, or research page
  read.
- **Frozen subject revision:** `a9fa24a6a` (full
  `a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`), checked out read-only at a
  separate worktree. At verdict filing `git diff a9fa24a6a HEAD -- <paths>` is
  empty and the worktree is clean on every path below, so the paths read are
  the frozen bytes.
- **Repository-relative paths read (the read set):**
  - `collatz/theory/g1_tower/L376_no_u1_return_pw/_index.md` — the `statement:`
    field and its conventions (see the isolation note under Independence: the
    whole file was displayed, so the Current standing prose was exposed).
  - `collatz/theory/g1_tower/L376_no_u1_return_pw/_proof.md` (whole).
  - `collatz/theory/g1_tower/L376_no_u1_return_pw/coverage.md` (whole; proof
    material per the assignment).
  - `collatz/theory/g1_tower/L376_no_u1_return_pw/evidence/_index.md` and
    `evidence/main.py` (whole; run in both modes).
  - `collatz/theory/g1_tower/L328_rhin87_effective_measure/_index.md` — the
    `statement:` field only, plus its `status`, `tier`, `depends_on` lines.
  - `collatz/standing.md` — header and the rows `| L328 |` and `| L376 |`.
  - `wiki/verification.md` (whole) and `wiki/anatomy.md` lines 280–323
    ("Tiers").
- **Not read:** research pages, roadmaps, other reviews or grades, any other
  claim's `evidence/verify/`, `collatz/lemmas.md`, the `tools/` package source
  (its `log2_enclosure` was executed as a black box, not read), L328's proof or
  evidence, any file of L377 or L381. No broad tree search was made; every
  path was addressed directly from the assignment.
- **Exact claim scope and convention:** the `statement:` field of L376 on the
  shortcut map T (`[map: T]`), reproduced in restatement (a) below, including
  its consequence sentences (E >= 1, the kappa-optimality sentence, the
  Coverage sentence, the Benchmark sentence).
- **Independent reasoning and code:** the mathematical re-derivations are in
  sections (c) and (d) and under Attacks. The independent computational leg is
  `independent_check.py` beside this report (its full text is in Appendix A);
  it uses only the Python standard library. Rerun:
  `<repo>/.venv/bin/python independent_check.py` from any directory (Python
  3.12; about 40 s; exit 0 iff all 26 checks pass). Its output is in
  `independent_check_output.txt` beside this report. The author evidence rerun
  is recorded under Attack 4.

## Independence

- Separated from authorship: a fresh-context session given only the assignment
  text and the allowed read set above. I did not construct, edit, or previously
  review any part of L376, L328, or the g1_tower chapter.
- Allowed and actually read: exactly the paths listed under Subject. Excluded
  material actually read: none by intent; one exposure is disclosed next.
- **Isolation note (exposure disclosed).** I displayed `_index.md` whole with
  `cat` to reach the `statement:` field, which also exposed the page body
  including the "Current standing" prose. That prose recounts that earlier
  independent reviews were passed and that no record of them is retained. It
  contains no mathematical content beyond `_proof.md` and `coverage.md`, and I
  used none of it: every check here is my own re-derivation or computation. I
  flag it because the contract requires disclosure; the grader decides whether
  it contaminates. No message, sibling verdict, grade, or research page reached
  me.
- Frozen subject unchanged: the commit resolves, and `git diff a9fa24a6a HEAD`
  on all read paths is empty at filing.
- No excluded communication or search exposure beyond the note above.

## (a) Restatement

Work on the shortcut map T(x) = (3x+1)/2 for odd x and x/2 for even x on the
positive integers. Every odd x is an anchor with depth d = v_2(x+1) and odd
mantissa m = (x+1)/2^d. A u = 1 (mantissa-return) anchor pair is a T-segment
x_0 -> x_1 -> ... -> x_N with N >= 1, x_0 and x_N odd, m(x_N) = m(x_0), O odd
steps (steps leaving an odd x_i), E = N - O even steps, and a real X_f with
1 <= X_f <= x_i for every i in 0..N. Let L3 = log2(3) with convergents
p_k/q_k, and Q_57 = q_217 - 1 (a 107-digit integer exceeding 10^100).

Claim, for every such pair:

1. E >= 1.
2. (a) If O <= Q_57 then
   log2 X_f < log2 O + log2 57 + log2 E + 53/100
   <= log2 O + log2 57 + log2(N+2) + 53/100. No premise outside the page.
3. (b) For every O, assuming L328's measure |L3 - p/q| > 1/(360 q^{143/10})
   for all integers p and all q >= 1:
   log2 X_f < (133/10) log2 O + log2 360 + log2(N+2) + 53/100.
4. kappa = 57 is the least integer kappa such that |L3 - p/q| > 1/(kappa q^2)
   for all p and all 1 <= q < q_217; kappa = 56 fails at q = q_13 = 190537.
5. Coverage: if every value of an orbit exceeds 2^F, then no u = 1 return with
   O <= Q_57 and O(N+2) < 2^{F - 53/100}/57 exists; the region
   O E < 2^F ln2/57 is strictly larger and also excluded.
6. Benchmark: at N = O = 10^6 the clause-(a) right side lies in
   (46.2259, 46.2261), so X_f >= 2^47 excludes such a pair; the clause-(b)
   right side lies in (294.03, 294.05), so 2^295 excludes it under (b) alone.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not applicable** — no density or
  almost-all statement anywhere in statement or proof.
- Induction presupposing termination: **not applicable** — no induction.
- Probabilistic or averaging heuristics as proofs: **pass** — none used; the
  only heuristic sentence ("the collapse ratio tends to 7.15", coverage.md
  sec 3) is an asymptotic remark, not load-bearing and not in the statement.
- Circular use of a statement equivalent to the claim: **pass** — L328's
  statement carries a "Consumption" remark restating clause (b)'s formula, but
  L376's proof uses only L328's measure; L328 does not depend on L376.
- Exceptional sets dropped: **pass** — LEMMA PW is proved for every
  1 <= q < q_217 with no exception; L328 is stated with no exceptional q.
- Finite verification cited as more than base-case coverage: **pass** — the
  exhaustive sweep below q_14 is cited only for that range; the fence facts are
  finite facts about one number, certified by a two-sided enclosure; the
  800-window harvest is presented as validation of an exact identity, not as
  proof. The 2^71 sweep floor is explicitly not consumed (coverage.md sec 3).
- Convergence of a relaxed system standing in for the actual objects: **not
  applicable** — the argument works directly on integer T-segments.
- Collatz-specific, 2-adic conjugacy misuse: **pass** — no shift-space or
  conjugacy argument; all statements are about integer orbits.

Named patterns:

- Model-class transport instead of entailment: **not applicable** (no
  axiom-system classification).
- Uniformity over an infinite family from finitely many instances: **pass** —
  kappa = 57 is claimed only for q < q_217 and proved there by LEMMA PW (whose
  hypothesis a_j <= 55 for j <= 217 is a finite certified fact); the all-O
  clause (b) is explicitly routed through L328. Constant dependence on O is
  stated in both clauses.
- Extremal claims audited in the claim's own units: **pass** — the
  integer-optimality sentence was checked in its own coordinates:
  c_13 = 1/(q_13^2 |L3 - p_13/q_13|) lies in (56.3943, 56.3944) by my
  independent bracket, so 56 fails and 57 is least; the whole-fence supremum of
  c over convergents is c_13 (next c_45 = 55.7533).
- Consequence sentences are claim surfaces: **pass** — E >= 1, the coverage
  sentence (both forms and the "strictly wider" inclusion), and the benchmark
  sentence were each attacked separately (Attacks 1c, 3a–3d).
- Carry hypotheses actually used: **pass** — N >= 1, X_f >= 1, O <= Q_57 for
  (a), and the L328 measure for (b) are all stated in the statement.
- A composition inherits its unproved premises: **finding** — clause (b)
  consumes L328, which stands at tier 0. The statement exposes this ("consuming
  the L328 depth law"), so no conditional conclusion is presented as
  unconditional, but under part (e) the citation is load-bearing for (b) and
  tier 0. See Finding 1 and section (e).
- Reproducibility notes are claims: **pass** — "exit 0 iff all checks pass"
  (exit 0 observed on both modes; exit 1 observed on three planted failures),
  "~7 s full" (7.0 s observed), "under a second --quick" (0.33 s), "certified
  through index 530" (558 achieved, >= 530 checked), "14 checks" (14 printed).
  Every number the card's "How to verify" paragraph quotes is a check in
  `main.py` and reproduced independently here.
- Verifier quotations are claims: the `statement:` field contains none —
  **pass** for the statement. The Current standing prose (outside my read set;
  exposure disclosed) characterizes earlier reviews while saying no record is
  retained; I did not evaluate it and flag it for the grader.
- Verdict words spelled in full: **pass** — this report writes
  refutation-failed and refuted-as-stated in full.
- Certified-bracket functions fail loudly: **pass** — `ceil_l3` asserts when
  the bracket cannot decide the floor; `eim_kill` raises when the log2 bracket
  cannot decide; the CF prefix drops the last agreeing digit; `slot_constant`
  returns two-sided brackets; `killed`/`pw_kill` are exact integer power
  comparisons.
- A harness leg with no failing input is decoration: **finding (minor)** — leg
  9's clause-(a) inequality on harvested windows passes with the constant 57
  replaced by 1 (planted controls P4, P5), so it cannot detect a wrong kappa;
  its only failing input would be an actual counterexample to the theorem,
  which the harvest population is about 80x away from. The side-law sub-check
  is implied by the identity sub-check. The negative control (leg 10) tests
  only that an exact Fraction comparison notices a factor 3/2. None of these
  legs carries the warrant; see Finding 3.
- A gate that reads caches instead of re-running: **pass** — `main.py` reads
  no files and recomputes everything on each run.

Neighboring disciplines: no statistical inference is made (correlated samples
not applicable); each computational check's coverage matches how the proof
cites it (evidence contract), with the one over-read noted in Finding 2 (a
list presented as complete that is not).

## (c) Weakest steps, re-derived

**Step 1 — LEMMA PW (the fenced measure).** Let alpha be irrational, K >= 1,
kappa = 2 + max_{1<=j<=K} a_j, and 1 <= q < q_K, p any integer. Put
k = max{j : q_j <= q}; then q_k <= q < q_{k+1} and k <= K-1 (since
q_K > q). For L3, q_0 = q_1 = 1 (a_1 = 1), so k >= 1 always and the classical
exception at k = 0 never arises; I also checked the k = 0 case directly for
general alpha: for 1 <= q < a_1, the fractional part of q·alpha is
q/alpha_1 in [1/alpha_1, 1 - 1/alpha_1], so ||q alpha|| >= 1/alpha_1 =
|alpha - a_0|. Lagrange's best-approximation law (every best approximation of
the second kind is a convergent; the minimizer of |q' alpha - p| over
1 <= q' <= q exists and is one) gives |q alpha - p| >= |q_k alpha - p_k|. The
identity |q_k alpha - p_k| = 1/(alpha_{k+1} q_k + q_{k-1}) with
alpha_{k+1} < a_{k+1} + 1 (strict, alpha irrational) and q_{k-1} <= q_k gives
|q_k alpha - p_k| > 1/((a_{k+1} + 2) q_k) >= 1/(kappa q_k) since k+1 <= K.
Hence |alpha - p/q| > 1/(kappa q_k q) >= 1/(kappa q^2). Correct and strict.
Independent numerical confirmation: for every k <= 216, my bracket of
c_k = 1/(q_k^2 |L3 - p_k/q_k|) satisfies a_{k+1} + q_{k-1}/q_k < c_k <
a_{k+1} + 2 (both sides of the sandwich), and max c_k = c_13 < 57.

**Step 2 — LEMMA D, the exact identity and the side/smallness laws.** With
y = x + 1: odd step y' = (3x+1)/2 + 1 = 3(x+1)/2 = (3/2)y, exact; even step
y' = x/2 + 1 = (y+1)/2 = (y/2)(1 + 1/y). Telescoping,
y_N = y_0 3^O 2^{-N} P with P = prod over even-step points of (1 + 1/y_i).
Mantissa return gives y_N/y_0 = 2^{d_B - d_A}, so 2^{N'} = 3^O P with
N' = N + d_B - d_A. x_0 odd forces O >= 1. If E = 0 then P = 1 and
2^{N'} = 3^O, impossible; so E >= 1 (claim 1). Then P > 1 gives
Lambda := N' ln2 - O ln3 = ln P > 0. Each even-step y_i >= X_f + 1 gives
Lambda <= E ln(1 + 1/(X_f+1)) < E/(X_f+1). And
Lambda = O ln2 (N'/O - L3) = O ln2 |N'/O - L3|. All exact; confirmed on 30,425
harvested pairs by my own walker (Attack 1d) with zero identity failures.

**Step 3 — the chain and constants.** From a measure at (p,q) = (N', O):
ln2/(kappa O^{mu-1}) < Lambda < E/(X_f+1), so X_f < X_f + 1 <
kappa O^{mu-1} E/ln2, and taking log2, log2 X_f < (mu-1) log2 O + log2 kappa +
log2 E + log2(1/ln2). log2(1/ln2) = 0.528766 < 0.53 (margin 0.0012;
independently 2^53 ln2^100 > 1 was confirmed by the author harness from a
lower bound on ln2, the correct direction). Clause (a): (mu, kappa) = (2, 57)
by LEMMA PW with K = 217, needing exactly 1 <= O < q_217, i.e. O <= Q_57.
Clause (b): (mu, kappa) = (14.3, 360) from L328 exactly as stated, at
(p, q) = (N', O) with O >= 1. E < N + 2 gives the charter forms. The
benchmark brackets and the coverage contrapositive follow by arithmetic
(independently reproduced, Attack 3).

## (d) Strongest attack

The strongest attack was on **the fence between q_14 and q_217**, where the
author's computation stops and the theorem rides on LEMMA PW alone: the
exhaustive sweep covers only q < q_14 = 10,590,737, while clause (a) claims the
measure up to q_217 - 1 (107 digits). If LEMMA PW misapplied the
best-approximation law (for example at a slot where a_{k+1} = 1 and
q_{k+1} is barely above q_k) the theorem would be false on most of its
range while every author check passed. I attacked this two ways. (i) I
re-derived LEMMA PW (Step 1) including the k = 0 corner and the strictness of
every inequality. (ii) I built a structurally different computational route:
Legendre's theorem says any p/q with q^2 |L3 - p/q| < 1/2 is a convergent in
lowest terms, and a non-reduced (dp_j, dq_j) only increases q^2|L3 - p/q|; so
the whole-fence claim reduces to c_k < 57 for k = 0..216. Using a
correctly-rounded `decimal` value of log2(3) at 1400 digits, widened by 8 ulp
each side and converted to exact Fractions, I bracketed every c_k for
k <= 216: all < 57, maximum c_13 in (56.3943, 56.3944), second c_45 in
(55.7533, 55.7534). This confirms the fenced measure on the entire fence by a
route that shares no primitive with the author's (no `exactlog`, no sweep, no
LEMMA PW). The attack failed: the claim holds on the whole fence with margin
57/c_13 = 1.0107, exactly as stated. As an exact-integer anchor for the
decimal bracket I also verified 2^301994 > 3^190537 (p_13/q_13 above L3) and
2^p_14 < 3^q_14 (below), so the bracket sits on the correct side of the
binding convergent.

The secondary strong attack was a **counterexample search against clause (a)
itself** with my own orbit walker harvesting every equal-mantissa anchor pair
(not only consecutive ones) in windows of up to 1500 T-steps from all odd seeds
below 20,001: 30,425 pairs, zero violations of the identity, zero with E = 0,
zero violating (X_f+1) ln2 < 57 O E; the tightest ratio observed was 0.0122
(seed 39, steps 0..9, O = 5, E = 4, X_f = 19). The attack failed and shows the
statement is far from tight on small real orbits.

## (e) Dependencies

Consumed rows derived from the frozen statement and proof: **L328 only**.
L377 and L381 are named on the card and in `_proof.md` sec 4 as successors and
downstream consumers, not as premises. `coverage.md` cites no external row.

| Row | Standing at a9fa24a6a (`collatz/standing.md`) | Use in L376 | Load-bearing? |
|---|---|---|---|
| L328 | status proved, tier **0**, no stale mark, `depends_on: []` | Clause (b): the measure |L3 - p/q| > 1/(360 q^{143/10}) for all p and all q >= 1, applied at (N', O) with O >= 1. Also the clause-(b) half of the benchmark sentence ("2^295 under clause (b) alone") and coverage.md sec 3's depth-law N* column. | Yes for clause (b) and its benchmark half. No for E >= 1, clause (a), kappa-optimality, the Coverage sentence, or the clause-(a) benchmark bracket, none of which cite any row. |

The proof uses **no more than L328 states**: it takes the two-sided strict
measure at one integer pair (N', O) with O >= 1, exactly the quantifiers L328
gives, and nothing about L328's derivation from Rhin. I read L328's statement
field only and treated it as an unverified premise at tier 0, as the
assignment instructs.

Part (e) reading: a tier-0 load-bearing citation fails the audit for the part
that rides on it. **Clause (b) fails (e) at current standing.** The
statement exposes the consumption in the clause label, so the conditional
character is visible; the implication "L328's measure implies clause (b)" is
warranted by this review, its antecedent is not. Clause (a) and the other four
claim sentences have no premise row and pass (e). No dependency is pending, so
no prospective reading is needed. The dependency reading used is the frozen
ledger at a9fa24a6a, which is also HEAD at filing.

## Attacks run

1. **Load-bearing steps.**
   - 1a LEMMA PW re-derivation (Step 1): held, including the k = 0 corner and
     strictness. Numerical sandwich a_{k+1} + q_{k-1}/q_k < c_k < a_{k+1} + 2
     confirmed for k = 0..216. Outcome: no defect.
   - 1b Whole-fence measure by convergents plus Legendre (independent route;
     section d): all c_k < 57, k <= 216. Outcome: no defect.
   - 1c LEMMA D re-derivation (Step 2) and the E >= 1, side, smallness and
     hook consequences, including the trivial cycle 1 -> 2 -> 1 (N = 2, O = E
     = 1, X_f = 1, identity 2^2 = 3 · 4/3). Outcome: no defect.
   - 1d Counterexample search, own walker, all equal-mantissa pairs, 30,425
     pairs: no violation; tightest ratio 0.0122. Outcome: no defect.
   - 1e Chain and constant 53/100 (Step 3): log2(1/ln2) = 0.528766 < 0.53.
     Outcome: no defect.
2. **Premises at recorded standing.** L328 read as tier 0; the proof consumes
   exactly its stated quantifiers. Outcome: clause (b) rides a tier-0 premise
   (Finding 1); nothing consumed beyond the statement.
3. **Statement edge cases and conventions.**
   - 3a Definitions: every positive odd x is an anchor; m odd, d >= 1;
     segments may contain intermediate anchors (the proof never needs
     consecutiveness); X_f real >= 1 is a lower bound, not the minimum, and the
     proof uses only x_i >= X_f. Outcome: well-defined, no gap.
   - 3b Degenerate cases: N >= 1 excludes the one-point pair; x_0 odd forces
     O >= 1; E = 0 impossible; segments through the trivial cycle and
     x_0 = x_N (a hypothetical cycle) are covered without contradiction.
     Outcome: no defect.
   - 3c Coverage sentence: from X_f + 1 < 57 O E/ln2 and X_f + 1 > 2^F, a
     return needs O E > 2^F ln2/57; the (N+2)-form region is strictly inside
     the E-form region because E < N+2 and 2^{-0.53} = 0.6926 < ln2 = 0.6931.
     Both inequalities in the statement are the (weaker, correct) strict forms.
     Outcome: no defect.
   - 3d Benchmark sentence: independent decimal evaluation gives 46.226030 and
     294.0433, inside the stated brackets; the O = 10^12 minimal-N threshold
     86.0892 inside (86.08, 86.10). Note the benchmark point N = O has E = 0
     and is itself excluded by claim 1 (Finding 5, informational).
   - 3e Fence facts: q_13 = 190537, q_14 = 10590737, q_217 with 107 digits
     > 10^100 (Q_57 also 107 digits), max a_1..a_217 = 55 exactly at {14, 46},
     a_218 = 100, a_230 = 964, a_243 = 88, a_330 = 2436, a_528 = 3308, first
     index exceeding 964 is 330 and exceeding 2436 is 528. Outcome: all hold.
     The list of exceedances of 55 through index 330 is (218, 100),
     (230, 964), (243, 88), **(267, 75)**, (330, 2436): the proof and
     coverage.md omit a_267 = 75 (Finding 2).
   - 3f coverage.md claim surfaces: all 18 table boundaries, the E-form reach
     7,006,096,833 and E = 1 reach 28,713,114,150,630,524,990, the
     scaling-free 5,356,171,437, the kappa staircase decades
     4, 7, 25, 25, 3, 57, 57, 5, 17, 11, 4, 9, the O = 10^5/N = 10^6 pair
     (42.904 / 38.656), the gain ratios 1.65x and 2.1x, and N* =
     2941/220/24 and 21482/1615/174 (boundary plus 200 monotone spots) all
     reproduced. Outcome: no defect; one wording inconsistency (Finding 4).
4. **Evidence program.**
   - Rerun verbatim from the frozen bytes with the repository `.venv`:
     `python evidence/main.py` → exit 0, "ALL CHECKS PASS (14 checks)", 7.0 s
     wall; `--quick` → exit 0, 14 checks, 0.33 s. Both match the notes.
   - What it checks: (1) CF of L3 through index 558 by two-sided enclosure
     agreement with the last agreeing digit dropped (sound: two numbers inside
     the same cylinder interval bracket every number between them); (2) slot
     bounds a_{k+1} <= 55 for k <= 216; (3) exhaustive 57 q^2|L3 - p/q| > 1 for
     q < q_14 (quick: 3·10^5) with both bracket ends on one side of the nearest
     integer; (4) c_13, c_45 brackets and 56 failing at q_13; (5) the 53/100
     constant from a lower bound of ln2; (6) benchmark brackets; (7) coverage
     table boundaries by exact integer powers; (8) collapse N*; (9) LEMMA D on
     800 harvested windows; (10) a negative control.
   - Could it pass while the claim is false? Yes, in exactly one way: if LEMMA
     PW were mathematically wrong on the range q_14 <= q < q_217, since no
     computation there is performed. Attack 1b closes that gap independently.
     It cannot pass with a wrong CF digit below index 558, a wrong table
     value, a wrong fence constant below q_14, or a wrong LEMMA D dictionary
     (planted controls P1–P3 below).
   - Planted controls on scratch copies (never touching the repository):
     P1 fence constant 57 → 56 in the sweep: check 3 fails at q_13, exit 1.
     P2 table entry 111 → 112 at 2^20: check 7 fails, exit 1.
     P3 even-step factor 1 + 1/(x+1) → 1 + 1/(x+2): check 9 identity fails,
     exit 1.
     P4 leg-9 clause constant 57 → 56: all 14 pass (no sensitivity).
     P5 leg-9 clause constant 57 → 1: all 14 pass (no sensitivity; Finding 3).
   - `checker.finish()` returns nonzero on any failure (observed exit 1 in
     P1–P3), so "exit 0 iff every check passes" holds.

## Findings

1. **Clause (b) rests on a tier-0 premise.** Severity: standing (audit part
   (e)); **load-bearing for clause (b) and the clause-(b) half of the benchmark
   sentence; not load-bearing for anything else on the card.** L328 is proved
   at tier 0 with no independent record. The implication "L328 measure ⇒
   clause (b)" is valid and uses no more than L328 states; the statement label
   exposes the consumption. Under part (e) clause (b) cannot be warranted at
   tier 1 while L328 stands at tier 0. This is not a mathematical defect and
   does not refute the statement.
2. **Incomplete exceedance list in proof material.** Severity: low; **not
   load-bearing**; not in the statement field. `_proof.md` sec 1 ("the first
   partial quotient exceeding 55 is a_218 = 100 ..., then a_230 = 964, then
   a_243 = 88") and `coverage.md` sec 4 ("exceedances (218, 100), (230, 964),
   (243, 88)") read as the ordered list of exceedances of 55 below index 330,
   but a_267 = 75 > 55 is omitted (confirmed by both my decimal route and the
   author's `log2_enclosure` route). The ladder constants are unaffected
   (max a_1..a_329 = 964, so "966 to q_329" stands; 100 is the max through
   a_229, so "102 beyond q_217" stands). The evidence checks the listed digits
   but not the completeness of the list, so it cannot catch this.
3. **Harness leg 9's clause-(a) sub-check has no sensitivity to kappa.**
   Severity: low; **not load-bearing** (the warrant is the proof; the leg is a
   counterexample search whose failing input would be an actual
   counterexample). Replacing 57 by 1 in the check still passes on every
   harvested window (P5), and my larger harvest shows the tightest real-orbit
   ratio is 0.0122. The side-law sub-check is implied by the identity
   sub-check. The negative control exercises only exact-comparison plumbing.
   The harness's real teeth are checks 1–8 (P1–P3 confirmed).
4. **Wording inconsistency in coverage.md.** Severity: low; **not
   load-bearing**; not in the statement. Sec 1 uses "at natural E" for the
   E-form reach 7,006,096,833 at 2^71, while sec 3 says composing against a
   ~2^71 floor "buys O to ~4.25e9 at natural E"; 4,254,465,179 is the
   (N+2)-form return-natural slice, not the E-form natural-E reach.
5. **Benchmark point is itself excluded.** Severity: informational; **not
   load-bearing**. At N = O = 10^6, E = 0, which claim 1 rules out, so "kill
   at X_f >= 2^47" there is vacuously true; the brackets are correct
   evaluations of the right-hand-side formula and the sentence is true as
   written. A reader may prefer a benchmark with E >= 1.
6. **Isolation disclosure.** The Current standing prose was exposed by a
   whole-file display (see Independence). It characterizes earlier
   verifications without a retained record, which the card itself states. Not
   evaluated; flagged for the grader.

No finding is a counterexample, a disproof, or an unproved load-bearing step of
the argument for clause (a) or claims 1, 4, 5, and the clause-(a) part of 6.

## Verdict

**refutation-failed.** The frozen statement survived every commissioned
attack: LEMMA PW and LEMMA D were re-derived without gap; the fenced measure
was confirmed on the entire fence by an independent route; an independent
counterexample search found none; every quoted constant, bracket, table value,
and reproducibility note was reproduced; planted defects in the harness are
caught. The one audit-part failure is dependency standing: clause (b) is
load-bearing on L328 at tier 0, so under part (e) the tier-1 warrant this
report can support covers claims 1, 2(a), 4, 5 and the clause-(a) half of 6,
while clause (b) and its benchmark half remain conditional on L328's standing.
The grader applies that reading; this report asserts no tier.

## Limitations

- I did not read L328's proof or evidence; clause (b) is assessed only as an
  implication from L328's statement field.
- I did not read `tools/core/exactlog.py` or `tools.Checker`; my independent
  leg avoids them entirely, and I executed `log2_enclosure` once as a black box
  only to cross-check a_267.
- My independent bracket of log2(3) relies on the Python `decimal` module's
  documented correctly-rounded `ln` at 1400 digits, widened by 8 ulp each
  side; the exact-integer checks 2^301994 > 3^190537 and 2^p_14 < 3^q_14 anchor
  it at the binding convergent but do not certify all 700 digits by integer
  arithmetic.
- The counterexample search covers seeds below 20,001 and windows up to 1500
  steps; it is a search, not a proof, and the proof carries the claim.
- Classical continued-fraction theorems (Lagrange's best-approximation law,
  Legendre's theorem, the complete-quotient identity) are used as textbook
  facts; I checked their hypotheses, not their proofs.
- I could not write to `evidence/verify/`; the independent code lives beside
  this report (and in Appendix A) for the integrator to file.

## Independence facts

Fresh context; read only the allowed set (with the one exposure disclosed);
no messages sent or received; no delegation; no other review, grade, or
research page read; frozen subject a9fa24a6a unchanged at filing. Reviewer:
fresh-context session, Claude Fable 5.1.

## Appendix A — independent code

The full script is `independent_check.py` beside this report (stdlib only;
run with `<repo>/.venv/bin/python independent_check.py`, Python 3.12, ~40 s,
exit 0 iff all 26 checks pass). Output at a9fa24a6a is in
`independent_check_output.txt` beside this report: 26 `[ok]` lines and
`ALL CHECKS PASS`. Its structure: (1) bracket log2(3) with `decimal` at 1400
digits ± 8 ulp, take the common CF prefix of both ends minus one digit
(index 698 reached), build convergents, and anchor the bracket with the exact
integer comparisons 2^301994 > 3^190537 and 2^p_14 < 3^q_14; (2) bracket every
c_k for k <= 216 and check c_k < 57, the sandwich
a_{k+1} + q_{k-1}/q_k < c_k < a_{k+1} + 2, the worst/second slots 13 and 45,
56 failing at q_13, plus a direct sweep to 3·10^5 by nearest-integer rounding;
(3) constants and benchmark brackets in 60-digit decimal; (4) the 18 coverage
boundaries, the E-form and E = 1 reaches, the scaling-free column; (5) the
kappa staircase at decades; (6) the collapse N* values with 200 monotone
spots; (7) the counterexample search described in section (d).

## Appendix B — planted-control recipe

Scratch copies of `evidence/main.py` (repository untouched), each run with
`--quick` under the repository `.venv`:

- P1 `sed 's/^min_num = 57 \* ONE/min_num = 56 * ONE/; s/    num = 57 \* q \* min/    num = 56 * q * min/'` → check 3 fails, exit 1.
- P2 `sed 's/    20: (111, 88, 69),/    20: (112, 88, 69),/'` → check 7 fails, exit 1.
- P3 `sed 's|prod \*= 1 + Fraction(1, x + 1)|prod *= 1 + Fraction(1, x + 2)|'` → check 9 fails, exit 1.
- P4 leg-9 constant `57 * o_w * e_w` → `56 * o_w * e_w` → all 14 pass (no sensitivity).
- P5 leg-9 constant → `1 * o_w * e_w` → all 14 pass (no sensitivity).
