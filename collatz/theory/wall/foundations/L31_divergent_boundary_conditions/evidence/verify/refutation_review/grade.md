---
name: theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/grade
title: 'L31 grade'
desc: |
  Grade of the L31 refutation-charge whole-claim review as of
  2026-09-18T14:25:53Z by a separately spawned fresh-context session (Claude
  Fable 5.1): contract and independence checks with the content test, the
  grader's own re-derivation of the floor, the window and the
  empirical-measure packaging, reruns of the author evidence and the
  reviewer's leg, its own reproduction of Findings 1 and 2; grade PASS, tier
  1 asserted conditional on L29 and L30 at tier at least 1 at filing.
tags: []
sources: []
created: 2026-09-18T21:10:00Z
updated: 2026-09-18T21:10:00Z
---

# L31 grade

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.
Distinct from the author and from the reviewer; given only this
assignment. Independence facts: fresh context, no message from any other
agent received, nothing delegated, no excluded material read (the L31
card's Standing, Status, History and Roadmap text was read by the grader
only for the non-blind checks the contract assigns to the grader; no
other review or grade was opened).

## Subject and report

- Subject: the paths below as of 2026-09-18T14:25:53Z, read in a read-only
  worktree that held the repository as it stood on that date, with a clean
  status before and after grading. Repository-relative paths of the frozen
  subject:
  `collatz/theory/wall/foundations/L31_divergent_boundary_conditions/_index.md`
  (statement field, Conventions and Scope paragraphs only),
  `.../L31_divergent_boundary_conditions/_proof.md`,
  `.../L31_divergent_boundary_conditions/evidence/_index.md`,
  `.../L31_divergent_boundary_conditions/evidence/main.py`; premise
  statement fields of
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md`
  and
  `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md`;
  the L29 and L30 rows of `collatz/standing.md` as of 2026-09-18T14:25:53Z.
- Report graded:
  `collatz/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review/report.md`
  (the reviewer's report as filed beside this grade; refutation-charge
  whole-claim review; reviewer: fresh-context
  session, Claude Fable 5.1; verdict refutation-failed).
- Extraction integrity: the extraction's `statement.md` statement
  section, Conventions paragraph and Scope paragraph, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, and both premise statement
  files are byte-identical to the corresponding fields and files as of
  2026-09-18T14:25:53Z (checked with `diff` against the committed
  files of that date). The reviewer read the frozen bytes.

## Grade

**PASS.**

## (1) Contract check

Every required part is present under an identifiable heading:

- Subject block: reviewer role and model, independence facts, frozen
  revision (short and full hash, verified against the worktree),
  extraction contents, repository-relative paths, exact claim scope and
  convention (clauses (i)-(vi) with the Conventions and Scope
  paragraphs), reviewer code location and rerun line. Present.
- (a) Restatement: all six clauses restated with quantifiers, scope
  conditions and the "divergent" convention preserved; checked against
  the frozen statement field, no clause dropped or strengthened.
  Present.
- (b) Checklist verdicts: all seven canonical failure modes, all twelve
  named patterns, and the Collatz-specific 2-adic conjugacy item each
  carry an explicit verdict (the one inapplicable pattern is marked
  inapplicable). Present and complete.
- (c) Weakest steps: three re-derived ((iii)(b) substitution, (iii)(c)
  graded refinement, (iv) connectedness). Present.
- (d) Strongest attack: the (iii)(b) tight-point attack and its
  failure, plus the evidence-side attack that succeeded in the limited
  sense of Finding 1, with witness. Present.
- (e) Dependencies: L29 and L30 with role, status, tier and stale mark
  from the frozen rows; the reviewer confirmed no other claim is cited
  and that definitional material is well defined without tier-0 input;
  the 2^71 clause is identified as an explicit hypothesis. Present.
- Attacks run (eleven, including author-program mutants and planted
  map defects), numbered findings (five), verdict spelled in full,
  limitations, independence section. Present.

Dependency list defect check (assignment item 2): the grader re-read
the frozen statement and proof; the only claim citations are L29 and
L30, matching `depends_on` and the extraction. No omitted consumed row.

## (2) Independence check

- Read set disclosed: the seven extraction files, `wiki/verification.md`,
  the Tiers section of `wiki/anatomy.md`, and the shared package files
  `tools/__init__.py`, `tools/core/maps.py`, `tools/core/harness.py`
  with a listing of `tools/`. The `tools` files are incorporated into
  the subject by the statement's own convention ("the shared tools
  package fixes the definitions") and are not excluded material.
- Disclosed exposure: a `grep -n -i tier` over `wiki/anatomy.md`
  printed twenty one-line fragments from outside the Tiers section. The
  grader rules this immaterial by the content test: those fragments are
  corpus-law text with no mathematics and nothing about L31; nothing in
  the report could only have come from them and no attack direction
  followed them.
- Content test against excluded card text: the card's Standing
  paragraph (outside the reviewer's subject, read only by the grader)
  describes an earlier unrecorded review. The present report's content
  that overlaps it (three positive 3n-1 cycles through 1, 5, 17; the
  8-to-7 constant mutation) is derived in the reviewer's own retained
  code (`work/independent_leg.py`, `work/mutants/`), and on the
  8-to-7 mutation the report reaches a different, more specific result
  than the card text (the author harness does not catch it; the
  reviewer's leg does). Nothing in the report could only have come from
  excluded material.
- No delegation, no messages received, worktree unchanged, extraction
  unchanged: disclosed and consistent with the grader's own
  observations (clean status as of 2026-09-18T14:25:53Z; no bytecode
  written).

Independence is satisfied.

## (3) Mathematical check by the grader

Re-derived, not taken on trust:

1. Floor and window from the log accounting ((ii) to (iii)(b),(c)).
   From 2^{e} n_k = 3^{a} n_0 + rho_k with rho_k >= 0 and n_k >= 1:
   log n_k - log n_0 = a log 3 - (k - a) log 2 + E_k, with each error
   term in (0, log(4/3)] because n_j >= 1 at odd steps. Using
   n_k >= 1 and E_k <= a log(4/3): a (log 3 + log 2 + log 4/3) =
   a log 8 >= k log 2 - log n_0, so alpha_k >= 1/3 - log_2(n_0)/(3k)
   and liminf alpha_k >= 1/3; de-logarithmed, n_0 8^{a(k)} >= 2^k.
   Rearranged, alpha_k log 6 = log 2 + (log n_k - log n_0 - E_k)/k;
   on a divergent orbit n_j -> infinity so E_k/k -> 0 (Cesaro mean of
   terms tending to 0), log n_k >= 0, hence liminf alpha_k >=
   log2/log6. Graded form: along a subsequence realizing the liminf,
   pass to a further subsequence where (log n_k)/k -> L >= c
   (bounded by the envelope), giving (liminf alpha) log 6 = log 2 + L
   >= log 2 + c. All steps sound; the constant collapse
   3 * 2 * (4/3) = 8 is exact.
2. Empirical-measure packaging (iv). mu[1] = lim alpha_{k_i} along
   the realizing subsequence because [1] is clopen, so the window
   transfers from (iii)(c),(a). Upper edge for any sigma-invariant mu
   on Sigma_GM: mu[1] = mu(sigma^{-1}[1]) = mu[01] + mu[11] = mu[01]
   <= mu[0] = 1 - mu[1], so mu[1] <= 1/2. Support: each delta^{(k)}
   is carried by {sigma^j s} inside the closed set X_s = pi(K) (pi a
   homeomorphism with pi o C = sigma o pi, L30(iii)); weak-* limits
   keep a closed support. Connectedness: successive empirical measures
   differ by (1/(k+1))(point mass - delta^{(k)}), so steps vanish in
   any compatible metric; in a compact metric space the limit set of a
   vanishing-step sequence is connected (a split A, B at distance
   3 eps would put infinitely many terms at distance in [eps, 2 eps)
   from A and > eps from B, whose limit point lies outside A union B).
   Rigidity room: log2/log6 > 23/60 iff 2^60 > 6^23; recomputed
   2^60 = 1152921504606846976 > 789730223053602816 = 6^23 and
   23/60 - 1/3 = 1/20 exactly.
3. Also re-derived and found sound: (i) by induction on the step type;
   (iii)(a) from the absence of the factor 11; (iii)(d) cycle
   inequalities including the equality analysis (delta = 1/3 iff all
   odd cycle values are 1), the 20/3 collapse, and the 2^{-72} chain
   (uses a/p < 1/2 and ln 6 > 1); (iii)(e) k(m) = m + b(m) and the
   threshold identity u/(1+u) at u = log2/log3; (v)(a) 0-run length
   = v_2(n_k); (v)(b) via L29(iv), stated there for any positive orbit;
   (vi) the 5n+1 floor 8 < 10 and the 3n-1 sign reversal.

Reruns by the grader (all from committed bytes of
2026-09-18T14:25:53Z, with
`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree>`):

- Author evidence `evidence/main.py --quick`: exit 0, 7 checks, 0.6 s
  user; full mode: exit 0, 7 checks, 3.4 s user. Consistent with the
  index's stated timings and with the report.
- Reviewer's `work/independent_leg.py`: exit 0, ten checks, about
  10.5 s user.
- Finding 1 reproduced: the author program with `pow8a *= 7` or
  `pow8a *= 6` passes all 7 checks in full mode; `pow8a *= 5` and the
  envelope `k+3 -> k+2` mutant fail. Grader's own instrumentation
  confirms `sweep_orbit` checks n_0 = 1 and n_0 = 8 at k = 0, 1, 2
  only and n_0 = 3 at k <= 6, so the arrival step is never checked;
  the grader's own sweep including arrival and six steps beyond finds
  the 8-chain holds for all n_0 <= 5000 and the 7-chain fails for 79
  of them (first at n_0 = 1, k = 3). The tightness leg
  `all((2**m) * 8**0 == 2**m ...)` reads no orbit.
- Finding 2 reproduced: enumeration of positive 3n-1 cycles with
  minimum element <= 2 x 10^5 finds exactly three (through 1: p = 2,
  a = 1; through 5: p = 5, a = 2; through 17: p = 18, a = 7), each
  with 3^a > 2^e and 6^a > 2^p.

## Assessment of the findings and the verdict

- Finding 1 (evidence contract): real, reproduced. It concerns the
  evidence program's coverage, not the statement or proof; the chain
  itself holds at and beyond arrival with the sharp constant 8.
- Finding 2 (wording): real. "The two known positive 3n-1 cycles"
  miscounts; the trivial cycle (1, 2) is a third known positive cycle
  and also complies (delta = 1/2 > log2/log6). The sentence's
  mathematical assertions (the inequality reverses; the two named
  cycles satisfy 6^a > 2^p) are true. This is a descriptor error, not
  a false mathematical clause, and does not make the statement
  refuted-as-stated.
- Findings 3-5 (quantifier restatement, Conventions overreach, harness
  step cap): presentation; agreed, none load-bearing.

No clause of the frozen statement is false and no load-bearing step of
the proof is missing or unsupported. The verdict refutation-failed is
warranted by the report's attacks and by the grader's own re-derivation
and reruns.

## Dependency standing at grading

L29: status proved, tier 1, no stale mark. L30: status proved, tier 1,
no stale mark. Both readings hold in the frozen ledger and standing
table as of 2026-09-18T14:25:53Z and in the live `collatz/lemmas.md`
and `collatz/standing.md` of the main checkout as it stood on
2026-09-18T19:46:23Z at the time of grading. The integrator
re-confirms at filing.

## Tier assertion

Under the tier law and the verification contract, a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed
is the tier-1 acceptance. **This PASS is the tier-1 acceptance for L31
as of 2026-09-18T14:25:53Z.** The card records tier 1 citing this grade
and the report by role; it asserts no tier of its own. Tier 2 is not in
question (no Lean declaration is involved).

## Conditions

1. Dependency standing: L29 and L30 must still stand at tier >= 1 with
   no stale mark in the live ledger at filing (they did in the main
   checkout as it stood on 2026-09-18T19:46:23Z).
2. Durable record: file the report and the reviewer's independent leg
   (`work/independent_leg.py`) under the claim's `evidence/verify/`,
   identifying the subject by date (2026-09-18T14:25:53Z) and
   repository-relative paths. The filed copies must replace the
   machine-local scratch and worktree paths in the report with
   repository-relative paths (corpus convention 8), and keep the reviewer
   and grader identified by role and model only.
3. Finding 2: reconcile the descriptor "the two known positive 3n-1
   cycles" on the card's Standing text. Either leave the frozen
   statement and disclose the miscount there, or repair the wording (for
   example "the two known nontrivial positive 3n-1 cycles", or name all
   three) with the standing line stating that the current text differs
   from the reviewed text only in that descriptor. The proof's matching
   sentence and the Scope paragraph's "both known positive cycles" carry
   the same miscount.
4. Finding 1: disclose on the card that the evidence sweep does not
   check the arrival step at 1 and that its floor-chain tightness leg
   reads no orbit; the evidence index's "at every C-step" is overstated
   by that step. A repair of `evidence/main.py` (check at and past
   arrival; run the orbit of 2^m in the tightness leg; cap
   `check_convergent_tail`) is recommended and does not change the
   reviewed statement or proof.
5. Findings 3-5 are recommended edits, not conditions of the tier.
