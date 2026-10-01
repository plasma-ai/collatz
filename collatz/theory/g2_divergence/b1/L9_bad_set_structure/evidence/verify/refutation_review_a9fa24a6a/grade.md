---
name: theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a/grade
title: Grade — L9 (bad set structure) refutation-charge whole-claim review
desc: |
  Grade of the L9 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks (the whole-card exposure weighed, not disqualifying), the
  grader's own re-derivation of (0)(iii), (a) to (d), F3 and F4, reruns
  of the author evidence, attack.py and three mutants; grade PASS, tier 1
  asserted for L9 at a9fa24a6a, with filing conditions (the record's
  home, the floor hypothesis exposed in Standing, optional F1 to F4
  repairs).
tags: []
sources: []
created: 2026-09-18T04:30:00Z
updated: 2026-09-18T04:30:00Z
---

# Grade — L9 (bad set structure) refutation-charge whole-claim review

***

**Grader:** separately spawned fresh-context session, Claude Fable 5.1.
Role: grader under the verification contract (`wiki/verification.md`,
"Grading and claim standing"); distinct from the author and from the
reviewer; given only this grading assignment. No message was sent or
received besides it; nothing was delegated.

**Report graded:**
`collatz/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a/report.md`
(reviewer: fresh-context session, Claude Fable 5.1; verdict
**refutation-failed**).

**Subject:** revision `a9fa24a6a` (full
`a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`); repository-relative paths
`collatz/theory/g2_divergence/b1/L9_bad_set_structure/_index.md` (the
whole `statement:` field, parts (0), (a), (b), (c), (d), convention
`[map: C, with the T and Syr bridges of part (0) in-statement]`),
`.../_proof.md`, `.../evidence/_index.md`, `.../evidence/main.py`, the
`| L9 |` rows of `collatz/lemmas.md` and `collatz/standing.md`, and
`collatz/library/barina_2020_convergence_verification/_index.md`. I
confirmed the read-only checkout at that revision resolves to `a9fa24a6a`
with an empty `git status --short` before and after my reruns (only
git-ignored `__pycache__/` directories exist under `tools/`, as the
report disclosed). I confirmed the card's `statement:` field and the
`| L9 |` ledger cell are identical after whitespace normalization.

## Grade: PASS

## 1. Contract check — every required part present

| part | present | note |
| --- | --- | --- |
| Subject block: role, independence facts, revision, paths, scope and convention, reasoning/code location, rerun line | yes | commit given in short and full form; paths repository-relative with line ranges where partial; rerun command stated |
| Independence section | yes | allowed vs actually read, two disclosed deviations, subject unchanged, no communication, side effects named |
| (a) Restatement | yes | quantifiers, k >= 0 orbit convention, sigma definition, floor as hypothesis all preserved; matches the frozen statement |
| (b) Checklist verdicts | yes | all 7 canonical modes, all 12 named patterns, the Collatz-specific 2-adic item, and both neighboring disciplines have an explicit verdict; inapplicable modes marked |
| (c) Weakest steps (up to three) | yes | three, re-derived in the reviewer's own words |
| (d) Strongest attack | yes | (d)'s union identity and S_V inclusion; why it failed is stated concretely |
| (e) Dependencies | yes | consumed rows derived from the frozen bytes: none; L25, Terras/Everett classified as non-(e); floor classified as explicit hypothesis, assumed not certified; standing read at a9fa24a6a as live head |
| Attacks | yes | A1–A13, tabulated with outcomes |
| Numbered findings | yes | F1–F4 with severity and load-bearing status |
| Verdict spelled in full | yes | refutation-failed |
| Limitations | yes | source PDF unread; finite searches; cousin-only structural checks; scratch code; exposure |
| Independence facts | yes | closing section restates them |

No part is missing; the report is not void.

## 2. Independence check

- The reviewer identifies by role and model only, states fresh context,
  no messages besides the assignment, no delegation. Nothing in the
  report contradicts this.
- **Disclosed deviation 1 (whole-card read).** The reviewer printed the
  whole `_index.md`, which exposed the Significance, Honesty, How to
  verify, Area frame, Standing and Roadmap prose beyond the commissioned
  statement and Conventions. The Standing paragraph summarizes an
  unretained earlier review (attack list; two evidence-precision findings
  described as repaired; "failed to refute"). I judge this exposure
  **not disqualifying**, on the test the assignment sets (whether the
  report's content could only have come from excluded material):
  1. The exposed text is part of the frozen claim card — the subject
     page itself — not the author's private plans, memory, motivating
     narrative, a message, or a sibling verdict. The contract's
     exclusion list does not name a card's own standing prose, and the
     checklist ("Verifier quotations are claims") makes that prose an
     auditable surface of a whole-claim review.
  2. Every attack and finding traces to allowed material. The off-floor
     prefix attack (A7) extends the evidence's own `prefix_dip_bridge`
     leg and its seed list (2^68 - 1, 2^68, 2^68 + 1, 2^71). Mutation
     testing (A11) is the direct discharge of the checklist item "a
     harness leg with no failing input is decoration". F3 and F4 are
     demonstrable from the current code alone (I re-derived both; see
     section 3), and F3 concerns the current prefix-form code that the
     exposed Standing text describes as already repaired — the exposure
     cut against finding it, not toward it.
  3. The exposed verdict belongs to an unretained review that the card
     itself says confers no tier; as encouragement it adds nothing beyond
     the card's own `status: proved`.
  A stricter reading would treat any description of prior attacks as
  excluded unless deliberately supplied for a second cycle and require a
  fresh reviewer. I do not adopt it here, because no report content is
  traceable only to the exposed text and the reviewer disclosed the
  exposure immediately with its exact scope. Integrators may weigh this
  when deciding whether a later second cycle needs structurally distinct
  attacks from A7 and A11.
- **Disclosed deviation 2 (library card, lines 1–60).** Within the
  assignment's "cards of the premises the proof cites"; the Barina card
  is the proof's only external premise. Not a deviation in substance.
- The Honesty prose the reviewer saw repeats `_proof.md` Remark 3; the
  Significance and Roadmap prose are research context, not verification
  content about the claim's truth.

## 3. Mathematical check — spot-checks I performed

**Re-derivations (independent of the report):**

1. **(0)(iii), dip bridge, direction C => T.** A C-value v <= x is a
   T-value (done) or v = 3m + 1 with m odd, a T-value, immediately
   preceding it; m < 3m + 1 = v <= x, so the T-orbit dips <= x at m.
   The T => C direction is containment (0)(i). Sound; the k = 0 case is
   covered because orbits include their start.
2. **(d), S_V subset of B.** m in S_V gives m > V >= 2. If m not in B,
   the C-orbit of m contains 1, so by (0)(ii) the T-orbit of m contains
   1 at some index k; k >= 1 since m != 1, and T^k(m) = 1 < m gives
   sigma_T(m) <= k, contradicting m in S_V. Sound.
3. **(d), PredTree converse.** C^j(n) = m in S_V. From index j the orbit
   is that of m in B. If C^i(n) = 1 with i < j then m = C^{j-i}(1) lies
   in {1, 4, 2}, so m <= 4 <= V, contradicting m > V. So n in B. Sound.
4. **(b).** Conditional on the in-statement hypothesis (every n <= V
   reaches 1 under C), an orbit value m <= V of n in B puts 1 in a tail
   of the orbit of n — contradiction. Sound as an implication. The
   library scope page (`historical_verification_scope.md`, "The upper
   endpoint is strict"; "Conditional-consumer boundary") independently
   records the strict-endpoint gap F1 names, so F1 is warranted and its
   two bridging steps (finite-range strong induction from descent to
   reaching 1; C^68(2^68) = 1) are elementary. Non-load-bearing, as the
   report says.
5. **(a), (c).** Tail inspection; determinism dichotomy; pairwise
   distinct positive integers visit {1, ..., M} at most M times. Sound.

**Evidence reruns (frozen `tools/` on `PYTHONPATH`, bytecode writing
disabled):** `main.py --quick`: exit 0, 10/10 checks, 0.13 s.
`main.py`: exit 0, 10/10 checks, 0.87 s. The reproducibility note
("exit 0 = green; ~0.2 s / ~1.5 s") holds.

**Reviewer's appendix script** (`attack.py`, run as retained in scratch,
identical to the appendix text): all ten checks `[ok]`, `ALL OK`,
exit 0, 2.1 s.

**Mutant spot-check** (diffed each mutant against the frozen `main.py`;
each differs by exactly the single replacement the report lists):
M2 caught (`(0)(iii)` leg fails, 1 of 10); M3, M5, M7 pass 10/10
unchanged. Matches the report.

**F3 and F4 re-derived from the code:** in `prefix_dip_bridge`,
`expected` is `t_values` with inserted values `3m + 1 > m`, so
`min(expected) == min(t_values)` holds for every input and never
consults `c_values`; `resolve_orbit` returns `'one'` before testing
repeats, so `1 in cycle` is never true; `tail_from_min` starts at
`m = min(values)`, so `any(v < m ...)` is never true; cycle members and
the minimum are tails of a cycling orbit, so they are always in `bad`.
Both findings are correct, low severity, not load-bearing.

**Verdict warranted.** The statement is correct as written, with the
floor V = 2^68 an explicit in-statement literature hypothesis (assumed,
not certified, as the contract allows for a conditional statement); every
load-bearing step re-derives; the evidence reruns green; the four findings
are precision items and none is a defect in the statement or a
load-bearing step. The refutation-failed verdict stands.

## 4. Tier assertion

Under the tier law (`wiki/anatomy.md`, Tiers) and the grading rule
(`wiki/verification.md`, "Grading and claim standing"), this PASS grade
on a refutation-charge whole-claim review whose verdict is
refutation-failed **is the tier-1 acceptance for L9 at revision
a9fa24a6a**. The card records tier 1 citing this grade and asserts none
of its own. No Lean declaration exists for L9; tier 2 is not in scope and
the clean-checkout Lean gate condition does not apply.

## 5. Conditions for filing

1. Retain the report and this grade under
   `collatz/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/`
   (the claim's durable home), and retain the appendix `attack.py` there
   as a runnable file so the A7/A8 rerun lines are reruns from committed
   bytes. Replace the report's local paths (`worktrees/collatz-review`,
   the reviewer's scratch folder) with repository-relative citations; the
   git identity (a9fa24a6a plus paths) is the citation. No person, seat,
   session or harness names appear in either document; keep it so.
2. Card update: `tier: 1`; Standing prose reconciled to cite the frozen
   subject a9fa24a6a, the report, this grade, and the reviewer and grader
   by role and model (both fresh-context sessions, Claude Fable 5.1);
   the Roadmap item "Tier 1 needs a retained record under
   `evidence/verify/`" resolved; the description of the earlier
   unretained review must not be presented as the tier-bearing review.
   Then `collatz ledger`, wiki update and lint on all three roots, and
   the repository gate.
3. Standing must keep exposing that (b), and hence the `> V` clauses of
   (c) and (d), are conditional on the in-statement literature hypothesis
   "every n <= 2^68 reaches 1 under C" (Barina 2020), which this review
   assumed and did not certify. (e) consumed rows: none.
4. F1 and F2 clarifications (one sentence on the strict endpoint and
   descent semantics with the two bridging steps; a `min B > V` reading
   for B empty) are optional. If `_proof.md` or `_index.md` is edited,
   the standing line must say the reviewed text is a9fa24a6a and the
   edits are post-review clarifications visible by
   `git diff a9fa24a6a HEAD -- <paths>`.
5. F3 and F4 evidence-label repairs are optional; if `main.py` changes,
   the same reviewed-text note applies to the evidence.
