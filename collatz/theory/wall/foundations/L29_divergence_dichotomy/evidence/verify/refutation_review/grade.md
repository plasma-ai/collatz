---
name: theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/refutation_review/grade
title: L29 (divergence dichotomy) — grade of the refutation-charge whole-claim review
desc: |
  Grade of the L29 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks, the grader's own re-derivation of the (iii) and (iv) steps,
  reruns of the author evidence and both reviewer legs with a grader
  spot-check; grade PASS, tier 1 asserted for L29 on 2026-09-18, with
  five integration conditions (record retention and path maintenance,
  the card's tier line, the Finding 3 trim, disclosure if Findings 1 or
  2 change, no Lean gate).
tags: []
sources: []
created: 2026-09-18T04:15:00Z
updated: 2026-09-18T04:15:00Z
---

# L29 (divergence dichotomy) — grade of the refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct from
the author and from the reviewer; given only this grading assignment; read the
law pages (`wiki/verification.md`: Independence and the assignment, Report
contract, Grading and claim standing; `wiki/anatomy.md`: Tiers), the report, the
extraction folder, and the subject files as they stood on 2026-09-18T02:57:59Z
in the read-only worktree; ran the author's evidence, the reviewer's code and my
own spot-checks; sent and received nothing; delegated nothing.

- **Report graded:**
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/refutation_review/report.md`
- **Subject:** as of 2026-09-18T02:57:59Z, paths
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md`
  (statement field and body paragraphs), `.../_proof.md`,
  `.../evidence/_index.md`, `.../evidence/main.py`, and the L29 row of
  `collatz/standing.md`.
- **Reviewer's verdict:** refutation-failed.

## Grade: PASS

## Tier asserted: 1

Under `wiki/verification.md` (Independence and the assignment), a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed is the
tier-1 acceptance. This grade is that acceptance for the statement of L29 as
of 2026-09-18T02:57:59Z. The card records tier 1 citing this grade and asserts
none of its own. No Lean declaration is involved; tier 2 is not in question.

## (1) Contract check — every required part present

- Subject block: reviewer role and model, independence facts, the frozen
  revision of 2026-09-18T02:57:59Z, extraction folder and the
  repository-relative paths it came from, exact claim scope and convention
  (clauses (i)–(iv), charter map on Z+ and Z_2, archimedean boundedness, 2-adic
  closure), code location and rerun instructions. Present.
- Independence section. Present.
- (a) Restatement preserving quantifiers, scope conditions (divergent for
  (ii)/(iii), any positive orbit for (iv)) and convention. Present; I checked it
  against the statement field clause by clause and found no drift. The reviewer's
  fixed reading of "accumulate 2-adically at -1/3" as "-1/3 is an accumulation
  point of the set of odd orbit terms" is the reading the frozen proof uses.
- (b) Checklist verdicts: all seven canonical failure modes, all twelve named
  patterns, the Collatz-specific 2-adic conjugacy item, and the two neighboring
  disciplines each carry an explicit verdict (absent / inapplicable / pass /
  flagged). No silence.
- (c) Weakest steps: three re-derived in the reviewer's own words. Present.
- (d) Strongest attack: the (iv) header "divergence not needed" against the
  proof's appeal to (i)'s distinctness, plus the derived-set identification in
  (iii). Present, with the reason each failed.
- Attacks run: seven legs A1–A7, including the author evidence rerun and a
  planted-control attack with eight mutants. Present.
- Numbered findings: three, each with severity and load-bearing status. Present.
- (e) Dependencies: `depends_on: []`, proof cites no corpus claim; the frozen
  standing row recorded; the reviewer says which reading was used. Present.
- Verdict written in full. Limitations. Independence facts. Present.

Nothing is missing; the contract is met.

## (2) Independence check

From the report's own disclosures: fresh context, no prior exposure; allowed
material was the extraction, six `tools/` modules, `wiki/verification.md` and
the Tiers section of `wiki/anatomy.md`, and that is what was read; the claim
card `_index.md`, other cards, research pages, reviews, grades, `lemmas.md` and
any `evidence/verify/` were not opened; no messages, no delegation, no tree
search; the git operations listed (`rev-parse`, `merge-base`, `diff --stat` on
the law pages and `tools/`, `cat-file`, `ls-tree` on the evidence folder, `show`
on the extracted files and `wiki/anatomy.md`) expose no excluded content.

From the report's content: everything it cites resolves to allowed material —
`MATH_DIR` and `c_step(n, b=-1)` to `tools/`, the `lambda_meets_z_plus` door and
the Standing narrative to the conventions paragraphs in `statement.md`, "named on
the claim page" to the `main.py` docstring. Nothing in the report could only
have come from excluded material. I verified the reviewer's independence facts
that are checkable: the worktree held the repository as it stood on
2026-09-18T02:48:12Z, the parent of the subject's state of 2026-09-18T02:57:59Z,
and the two trees are identical on the subject folder, `collatz/standing.md`,
`wiki/verification.md`, `wiki/anatomy.md` and `tools/`.

The reviewer's Limitation that the card `_index.md` was not opened is closed by
this grade: I compared the extraction's `statement.md` to the card `_index.md`
as it stood on 2026-09-18T02:57:59Z and the statement field and every body
paragraph from **Conventions** onward are byte-identical; `_proof.md`,
`evidence/_index.md` and `evidence/main.py` in the extraction are byte-identical
to the git objects.

Independence is established.

## (3) Mathematical core — spot-checked, not taken on trust

Two load-bearing steps re-derived by the grader:

1. **(iii): Λ equals the derived set of O = {n_k}, and Λ ⊆ C(Λ).** In the
   metrizable space Z_2, y ∈ ∩_m cl{n_k : k ≥ m} iff y = lim n_{k_j} along some
   k_j → ∞ (for any sequence). Under pairwise distinctness (given by (i) for a
   divergent orbit), infinitely many distinct indices give infinitely many
   distinct values and conversely, so y ∈ Λ iff every neighborhood of y meets O
   in infinitely many points iff y ∈ O′ (Z_2 is Hausdorff). Hence
   K = cl O = O ∪ O′ = O ∪ Λ. Nonemptiness and compactness: decreasing chain of
   nonempty compact sets. Reverse inclusion: for y = lim n_{k_j}, k_j ≥ 1,
   k_j → ∞, the predecessors n_{k_j − 1} have a convergent subsequence with
   limit z; its indices still tend to infinity, so z ∈ Λ, and continuity of C
   (odd branch an isometry, even branch 2-Lipschitz, branches on clopen classes)
   gives C(z) = y. Matches the frozen proof and the reviewer's (c)1–2.
2. **(iv): the chain of equivalences and -1/3 ∈ Λ.** 0 ∈ Λ iff some n_{k_j} → 0
   with k_j → ∞ iff v_2(n_{k_j}) → ∞; the converse from sup_k v_2(n_k) = ∞ uses
   that max_{k ≤ K_0} v_2(n_k) is finite, forcing the witnesses' indices to
   escape. Bookkeeping: every even term is either in the initial halving run of
   n_0 (valuations v_2(n_0), …, 1) or equals (3u + 1)/2^i, 0 ≤ i < v_2(3u + 1),
   for its most recent odd predecessor u, and 3u + 1 is itself an orbit term;
   hence sup_k v_2(n_k) = max(v_2(n_0), sup_u v_2(3u + 1)). Bridge: 3 is a unit
   of Z_2, so 3x + 1 = 0 has the unique root -1/3 and, for every j,
   2^j | 3u + 1 iff u ≡ -1/3 (mod 2^j); since -1/3 is not a positive integer,
   closure point and accumulation point coincide for the set of odd terms.
   Finally, when v_2(3u + 1) is unbounded over odd terms, a fixed term serves
   for only finitely many j, so infinitely many distinct odd terms approach
   -1/3; infinitely many distinct values occupy infinitely many distinct
   indices, so a subsequence with indices → ∞ converges to -1/3, i.e.
   -1/3 ∈ Λ, and -1/3 ≡ 1 (mod 2) gives C(-1/3) = 0. I confirm the reviewer's
   Finding 1: the frozen proof's "by (i)'s distinctness" is one sentence short
   (the orbit is not eventually periodic, hence unbounded, hence distinct; or
   distinct values have distinct indices without (i)), and the step is correct.

Computations (all exit 0 today):

- Author evidence from the extraction with the worktree root on `PYTHONPATH`:
  `--quick` 7 checks pass (0.18 s wall); full 7 checks pass (0.22 s wall) —
  the `~0.1 s` / `~0.3 s` note holds to its stated approximation.
- Reviewer `independent.py`: 11 checks pass, including the sum-4^k bridge to
  j ≤ 20 and the sup identity on 3006 orbits, matching the report's A4.
- Reviewer `mutants.py` (run from a grader folder against the extraction copy):
  M1–M5, M7, M8 caught; M6 (a weakening) passes; all outcomes as the report
  states in A7.
- Grader spot-check (own primitives,
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/refutation_review/grader_spot.py`):
  the sup identity max_k v_2(n_k) = max(v_2(n_0), max_u v_2(3u + 1)) on 4005
  orbits through 2^300 + 27 with the trivial cycle carried; bridge uniqueness
  and equivalence exhaustive for j ≤ 16; -1/3 odd and C(0) = 0; on 600
  eventually periodic 2-adic orbits (positive and negative seeds) the cycle is
  fully invariant, 0 is never in it for positive seeds, and no odd term exceeds
  the orbit's maximal valuation — all four (iv) predicates false together, as
  the statement requires.

Verdict warranted: no counterexample, no unproved load-bearing step, no
checklist failure; the three findings are presentational and do not touch the
statement's truth or the proof's validity.

## (e) Dependency reading applied

None consumed. At filing, the live ledger as of 2026-09-18T02:57:59Z (main
checkout HEAD) shows `| L29 | divergence dichotomy | wall | proved | 0 | |`
with no `stale` mark; the frozen and live readings agree. Part (e) is
satisfied vacuously.

## Conditions on integration

1. Retain under
   `collatz/theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/`
   the report, this grade, and the reviewer's `independent.py` and `mutants.py`
   (with `mutants.py` re-pointed at the committed `evidence/main.py` by a
   visible mechanical path edit; its substitutions and expected outcomes stay
   unchanged). Replace the scratch paths in both records with the retained
   repository-relative paths; keep subject revision, scope, dates and verdict.
   Neither record names a person, seat, session or harness; keep it so.
2. The card records tier 1 citing this grade and the report, names reviewer and
   grader by role and model only, and asserts no tier of its own. Reconcile the
   Standing prose and the Roadmap tier-1 item in the same change.
3. Finding 3: the Standing paragraph's narrative of an earlier, unrecorded
   review is unverifiable under "verifier quotations are claims". Trim it to
   what a retained record supports (or retain a record); the tier-1 standing
   rests on this graded review alone.
4. Findings 1 and 2 are presentational. If the proof's index-escape sentence or
   evidence check 6 is edited, the standing line must say whether the current
   text is the reviewed text; the tier attaches to the bytes of
   2026-09-18T02:57:59Z.
5. No Lean gate condition applies (no kernel proof; tier 2 not asserted).
