---
name: theory/spine_potential/L27_schema_v1_impossibility
desc: |
  L27 (schema v1 impossibility): for every alpha > 0 the potential
  n^alpha * gamma(n mod 2^tau) strictly increases over every L-block
  window from odd n with t(n) >= L + max(tau, 1), and no schema-v1
  certificate (the alpha = 1 member) exists -- the trailing-ones
  chains (integer shadows of the 2-adic fixed point -1 of T) defeat
  every finite partition, every window choice, and every
  bounded-depth gauge. Proved; map: Syr.
tags: []
sources: []
id: L27
statement: |
  For the potential family Phi(n) = n^alpha * gamma(n mod 2^tau) --
  exponent alpha > 0, gauge depth tau >= 0, gamma a table of
  positive rationals on the odd residues mod 2^tau (constantly 1
  when tau = 0), margin 0 < q < 1 -- with t(n) the trailing-ones
  count of odd n: (i) pointwise, for EVERY alpha > 0, every window
  length L >= 1, and every odd n with t(n) >= L + max(tau, 1), the
  L-block window strictly increases Phi: Phi(Syr^L(n)) > Phi(n);
  such n inhabit every class -1 mod 2^d beyond every threshold.
  (ii) NO schema-v1 certificate (conditions (C1)-(C4) of L26, whose
  potential form is the alpha = 1 member) exists -- trailing-ones
  chains defeat every finite adaptive partition, every choice of
  per-class window lengths, every bounded-DEPTH gauge, and every
  margin. [map: Syr]
status: proved
tier: 1
lean: Collatz.L27.claim
depends_on: [L26]
created: 2026-07-23T12:35:00Z
updated: 2026-11-29T03:56:33Z
---

# theory/spine_potential/L27_schema_v1_impossibility

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L27_schema_v1_impossibility/_proof|_proof]]: Proof of L27 (schema v1 impossibility): the trailing-ones
mechanism (D1)-(D3), the two-part theorem (pointwise increase for
every alpha, emptiness at alpha = 1), the real-alpha addendum, and
the scope remarks (calibration, 2-adic reading, search redirect,
mirror refutation).

[[theory/spine_potential/L27_schema_v1_impossibility/evidence/_index|evidence/]]: Machine evidence for L27: exhaustive (D1)/(D2) cross-checks,
symbolic (D3) chains, part (i) at five rational alphas with
canceled gauges, part (ii) by forced negativity and an
adaptive-refinement certificate search, the mirror refutation,
the search-redirect legs, and mutation falsifiability.

***

**Significance.** This is the emptiness theorem for the certificate space
that [[theory/spine_potential/L26_schema_v1_reduction/_index|L26]] makes precise:
the finite-obligation framework built on the gauged size potential
Phi(n) = n^alpha * gamma(n mod 2^tau) admits no instance. The obstruction
is a single uniform witness family, the trailing-ones classes -1 mod 2^d:
their window valuations are forced, their gauge factors cancel, and their
size ratio grows like (3/2)^L, so the obligation coefficient of the
class a certificate must use for them turns negative. The kill is structural -- the
obligation set is infeasible -- not a report that a search found nothing.
Part (ii)'s emptiness also follows from (C1) and (C2) alone, with no gauge,
window or margin entering, as the graded review of
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]] records
([[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/_index|its evidence/verify/refutation_review_2/]]);
part (i), and the failure of (C4) on the trailing-ones classes, do not
follow that way.

**What is killed, exactly.** Every potential of the form "size times a
bounded-depth 2-adic local correction", under every finite adaptive-class
certificate with per-class amortization windows of any lengths: pure size
Phi = n (tau = 0), all weightings n^alpha, and all corrections reading only
finitely many low bits of n. Part (i) is pointwise for every real alpha > 0 (see
the addendum on the proof page); part (ii) is the schema emptiness at alpha = 1,
the potential form pinned by L26's definition. The theorem does NOT kill gauges
pricing unbounded statistics (e.g. theta^{t(n)}), lexicographic potentials
beyond discretized size, non-size-anchored potentials, or history-dependent
window selection -- that scope line is load-bearing and the open front lives
behind
[[research/spine_potential/schema_v1_impossibility_l27/doors/unbounded_statistic_gauges/_index|the
unbounded-statistic door]].

**How to verify.** [_proof.md](_proof.md) is self-contained given the block
algebra (B1)/(B2) on
[[theory/spine_potential/L26_schema_v1_reduction/_proof|L26's proof page]]: the
trailing-ones mechanism (D1)-(D3) is three elementary 2-adic digit
computations, and both parts of the theorem follow in a page.
`evidence/main.py` cross-checks (D1)/(D2) exhaustively, (D3) symbolically,
part (i) with cross-multiplied integer powers at several rational alphas
including alpha < 1, and part (ii) both by the forced-negativity
computation on adversarial gauges and by an adaptive-refinement
certificate search that the all-ones lineage survives at every depth;
mutation legs prove the harness falsifiable.

**Standing.** Proved at tier 1 by the self-contained argument in
[_proof.md](_proof.md). The whole statement field, with its scope paragraph,
survived an independent fresh-context refutation-charge review of the statement
field, [_proof.md](_proof.md), `evidence/_index.md` and `evidence/main.py` as
they stood on 2026-09-18T14:25:53Z (reviewer: fresh-context session, Claude
Fable 5.1; verdict **refutation-failed**: no real defect survives, every
load-bearing step of (i) and (ii) re-derives, the statement's edge cases hold,
the author evidence reruns green in both modes with teeth demonstrated by
planted controls, and the cited premise L26 stands at tier 1), graded **PASS**
by a separately spawned fresh-context grader (Claude Fable 5.1), distinct from
author and reviewer, who asserted tier 1 for the whole statement field; the
record is retained under
[[theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, and the dependency reading. The reviewer read the
frozen extraction (the statement field with the scope paragraph,
[_proof.md](_proof.md), `evidence/_index.md`, `evidence/main.py`, the statement
fields of L26, L25 and L28 and their three standing rows),
`docs/verification.md`, the Tiers section of `docs/anatomy.md` and the five
`tools/` modules the evidence imports, and nothing else; L26's proof page was
outside the read set, so the reviewer re-derived (B1)/(B2) blind and the grader
compared the re-derivation with L26's wording, which agrees. The review
re-derived (D1)-(D3) and the part (ii) forcing chain, checked (D1)/(D2)
exhaustively below 2^18 with a different trailing-ones primitive, checked part
(i) exhaustively for odd n < 2^16 at six rational alphas and five gauges and
found the threshold t(n) >= L + max(tau, 1) sharp, searched for an evading
certificate over 400 random partitions and an adaptive avoidance strategy with
bribed gauges, confirmed the alpha = 1 reading of L26's (C4), reran the evidence
and planted seven controls on copies of the harness (retained as `attacks.py`
and `planted_controls.py`, the controls as diffs under `controls/`); the grader
re-derived (D2)/(D3), the forced class of part (ii) and the threshold of part
(i), reran the evidence, the attacks and the controls, and added
exact-arithmetic checks of its own (`grader_checks.py`). Five findings, none
load-bearing, recorded on the record page and not applied: the part (ii)
parenthetical on [_proof.md](_proof.md) cites
[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]] (tier 0,
whose `depends_on` lists this claim) in a non-kill disclaimer that is not a
proof step, its arithmetic checking independently;
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] is cited for
conventions only and is absent from `depends_on`, terminology use not being an
(e) citation; the scope paragraph's first sentence says "all weightings n^alpha"
are killed under every finite adaptive-class certificate although the frozen
subject defines no certificate notion for alpha != 1, the next sentence
supplying the qualifier (part (i) pointwise, part (ii) at alpha = 1) under which
it is supported; `evidence/_index.md` describes `main.py` with the generated
placeholder "..."; and `determined_window` in `evidence/main.py` relies on its
`v >= d` guard for termination. So L25 and L28 are proof-cited but undeclared,
and neither bears load: L25 supplies the definitions of Syr, v, C and T only
(and stands at tier 1 in any case), and L28 is cited only in the remark that
history-dependent window selection survives, which no step of (i) or (ii) uses.
The grade's PASS is the tier-1 acceptance under `docs/verification.md`: this
card cites the grade (`grade.md`) and the report (`report.md`) and asserts no
tier of its own. The acceptance is in force only while
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]] stands at tier at
least 1 with no stale mark in the live ledger, which under L26's filed
acceptance requires
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] and
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] to do so; all
three do as of 2026-09-18T14:25:53Z, at the grader's live reading and at this
filing, and the four rows moved to tier 1 in the order L24 and L25 (subject
2026-09-18T09:03:29Z), L26 (subject 2026-09-18T12:20:51Z), then L27 (subject
2026-09-18T14:25:53Z), recorded here and on the record. An accepted review is
read at its filing, and a grade written conditional on a premise's tier is
governed by its condition: should L26 later read tier 0 or carry a stale mark
for any reason, the same condition takes this acceptance out of force and this
card says so; should L26 be refuted or return to open, this claim also becomes
stale under the standing rules. One read-set exposure is disclosed in the report
-- an automated notice about the reviewer's own background control process (the
non-terminating control C5) reached the reviewer -- and the grader ruled it
immaterial by the content test: it carried no mathematical content, nothing in
the report could have come from it, and the attack directions were those of the
reviewer's own script, written before the controls ran. The acceptance applies
to the statement field with its scope paragraph, [_proof.md](_proof.md),
`evidence/_index.md` and `evidence/main.py` as they stood on
2026-09-18T14:25:53Z, which are the current text but for one bullet added to
[_proof.md](_proof.md) under "Scope, novelty, and consequences", on the
shorter route to (ii) by (C1) and (C2) alone, which touches no statement,
proof step, code or input: since that date
this folder has otherwise changed only in this card's `tier:` and `lean:`
lines, `desc:`, `updated:`
stamp and body, the `verify/` row and `updated:` stamp in `evidence/_index.md` and the
added `evidence/verify/` pages; the non-blocking repairs the grade leaves to the
author (Findings 1-4) are open Roadmap items, each an edit to reviewed text
disclosed here when made. An earlier fresh-context refutation review described
on this card as of 2026-09-18T14:25:53Z left no record here and is distinct from
the filed review; nothing above is attributed to it. The declaration named in the `lean:` field, `Collatz.L27.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean
formalization of [[theory/spine_potential/L26_schema_v1_reduction/_index|L26]]
for the certificate conditions and the block algebra. No `Fidelity.lean` pins
and no independent whole-statement fidelity audit of that declaration are
retained, and the tier stays as recorded.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the certificate stratum's first emptiness
theorem: the trailing-ones kill of schema v1, whose scope line marks
where the surviving gauge families begin]].

## Roadmap

- [x] Both parts proved in [_proof.md](_proof.md) -- pointwise increase
  for every alpha > 0, schema emptiness at alpha = 1 -- by the
  trailing-ones mechanism (D1)-(D3).
- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject date and paths, the fresh-context reviewer's report with
  its restatement, attacks and verdict refutation-failed, the reviewer's
  independent attacks and planted controls, the grader's own checks, and
  the grade PASS by a grader distinct from author and reviewer, asserting
  tier 1 in force while L26 stands at tier at least 1 with no stale mark.
- [ ] The review's non-blocking repairs, each an edit to reviewed text to
  be disclosed on the standing line when made: the part (ii) parenthetical
  on [_proof.md](_proof.md) citing L28 for the survival of
  history-dependent selection (Finding 1); the convention citation of L25
  without a `depends_on` row (Finding 2); the scope paragraph's first
  sentence, "all weightings n^alpha" under every finite adaptive-class
  certificate, which the next sentence qualifies (Finding 3); and the
  generated "..." row for `main.py` in `evidence/_index.md`, a placeholder
  the wiki writes for a file with no page of its own (Finding 4).
- [x] Evidence green: exhaustive (D1)/(D2), symbolic (D3), part (i) at
  five rational alphas, part (ii) by forced negativity and the
  adaptive-refinement certificate search, mutation falsifiability.
- [x] Walled doors:
  [[research/spine_potential/schema_v1_impossibility_l27/doors/evading_certificate/_index|evading_certificate]],
  [[research/spine_potential/schema_v1_impossibility_l27/doors/statement_scope/_index|statement_scope]].
- [ ] The open front:
  [[research/spine_potential/schema_v1_impossibility_l27/doors/unbounded_statistic_gauges/_index|unbounded_statistic_gauges]]
  -- everything the scope line leaves alive: gauges pricing unbounded statistics
  (theta^{t(n)}), parametric obligation families, history-dependent windows,
  non-size-anchored potentials.

**Next:**

1. Price the v >= 2 recharge for the theta-gauge survivor: which
   classes feed large-t targets, at what density of occurrence along a
   single orbit -- the t-indexed parametric obligation family the open
   door names (by part (ii), no flat finite schema can work).
2. Take the history-dependent survivors through the straddle remark of
   [[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]]: window
   rules schema v1 cannot express are where the door says the positive
   program resumes.

## Research

Approaches and exploratory work concerning L27 are collected in
[[research/spine_potential/schema_v1_impossibility_l27/_index|its research collection]].
