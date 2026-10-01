---
name: theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_c4f6a0b77/grade
title: Grade of the L26 refutation-charge review
desc: |
  Grade of the L26 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks, hand re-derivation of the descent step, the two-way threshold
  and Finding 1, reruns of the author evidence, the reviewer's leg and the
  planted controls, and the grader's own exact-arithmetic checks; grade
  PASS; tier 1 asserted at c4f6a0b77, in force only while L24 and L25
  stand at tier at least 1 with no stale mark; tier 2 declined.
tags: []
sources: []
created: 2026-09-18T13:40:00Z
updated: 2026-09-18T13:40:00Z
---

# Grade of the L26 refutation-charge review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this
  assignment.
- **Report graded:** `report.md` beside this grade
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**).
- **Subject:** L26 (schema v1 reduction) at revision `c4f6a0b77`
  (`c4f6a0b771395d71e2b878808c0170387a44842f`; a read-only worktree of
  that revision resolves `HEAD` to it,
  clean). Paths under `collatz/`: the statement field of
  `theory/spine_potential/L26_schema_v1_reduction/_index.md`,
  `theory/spine_potential/L26_schema_v1_reduction/_proof.md`,
  `theory/spine_potential/L26_schema_v1_reduction/evidence/_index.md`,
  `theory/spine_potential/L26_schema_v1_reduction/evidence/main.py`, the
  statement fields of
  `theory/spine_potential/L24_windowed_descent_schema/_index.md` and
  `theory/spine_potential/L25_reaching_one_equivalence/_index.md`, and rows
  L24, L25, L26 of `collatz/standing.md`.
- **Law read:** `wiki/verification.md` (Independence and the assignment;
  Report contract; Grading and claim standing; Audit checklist;
  Collatz-specific) and `wiki/anatomy.md` "Tiers", both at `c4f6a0b77`.
- **Grader code:** `grader_checks.py` beside this grade
  (`python3 grader_checks.py`; prints `grader checks: PASS`, exit 0;
  standard library, exact arithmetic, seeded 1926). The evidence rerun used a
  copy of the frozen `main.py` in the grader's scratch folder, not filed.

## Grade

**PASS.**

## Tier

**Tier 1 asserted** for the whole statement field of L26 at `c4f6a0b77`.
This is a refutation-charge whole-claim review with verdict
refutation-failed and grade PASS, so under `wiki/verification.md`
("Independence and the assignment", paragraph 2) this PASS is the tier-1
acceptance: the card records tier 1 citing this grade and the report, and
asserts no tier of its own.

**Tier 2 declined.** The review was a refutation review of the prose
statement and proof, not a fidelity audit of `Collatz.L26.claim`; no Lean
file was in the reviewer's read set. The kernel proof does not raise the
tier until an independent whole-statement fidelity audit is reviewed,
graded and filed with the non-author clean-checkout Lean gate.

## 1. Contract check

Every required part is present and identifiable.

- **Subject block:** reviewer role and model; frozen revision `c4f6a0b77`
  with the worktree resolution; the extraction folder's exact contents and
  the repository-relative paths they stand for; the exact claim scope
  (whole statement field, (C1)–(C5), the conditional conclusion) and the
  convention `[map: Syr -> C]`; reviewer code location and rerun lines.
  Present.
- **Attacks:** seventeen attacks (A1–A17) with outcomes, including the
  verbatim evidence rerun (A14), planted controls (A15), a search for an
  actual certificate (A13), circularity (A11) and edge cases (A10).
  Present and serious.
- **Numbered findings:** five, each with severity and load-bearing status.
  Present.
- **(a) Restatement:** in the reviewer's words, preserving the conditional
  shape, every certificate condition, the quantifier "for every n >= 1",
  and the convention. Present and faithful (checked against the frozen
  statement field).
- **(b) Checklist verdicts:** all seven canonical failure modes and all
  thirteen named patterns (twelve shared plus the Collatz-specific 2-adic
  conjugacy item) carry explicit verdicts; inapplicable items are marked
  as such. "Verifier quotations" is correctly left to the grader (the
  card's standing text is outside the reviewer's subject); I made that
  check below. Present and complete.
- **(c) Weakest steps:** three re-derived (legibility via (B1)+(C2)+(C3);
  the two-way (C4) threshold; strict Psi descent above N**). Present.
- **(d) Strongest attack:** constructing a real certificate and driving it
  through the pipeline; failed for a structural reason (Finding 1), with
  the boundary attack on the descent step also recorded. Present.
- **(e) Dependencies:** L24 and L25 load-bearing, both tier 1, proved, no
  stale mark, read from the frozen standing rows with the reading source
  disclosed; L27 identified as pointer-only and correctly absent from
  `depends_on`. Present.
- **Verdict:** `refutation-failed`, spelled in full. Present.
- **Limitations:** present, including that L24/L25 proof pages and L27 were
  outside the read set and that the live ledger was not opened.
- **Independence facts:** present (see 2).

The reproduction-leg rule for batches does not bind a single-claim review,
but the reviewer's checks nonetheless take structurally different routes
from `main.py` (Horner recursion for rho, member scanning for
determination, brute-force scan for the threshold, exhaustive partition
enumeration for emptiness).

## 2. Independence check

The reviewer discloses reading only the frozen extraction folder,
`wiki/verification.md` and `wiki/anatomy.md` "Tiers"; `tools/` was allowed
but not read because `main.py` imports only `sys` and `fractions.Fraction`
(I confirmed lines 38–39). No card, research page, `evidence/verify/`
folder, review, grade or ledger was opened; the only repository commands
were `git rev-parse HEAD`, `git status --short`, `wc`, a heading `grep` on
`wiki/anatomy.md`, and `sed`/`awk` prints of the two law pages. No
messages, no delegation, no interactive commands; nothing written outside
a scratch folder outside the repository and the grader's own output file.

Content test: nothing in the report could only have come from excluded
material. The name "schema v1 impossibility" for L27 and the phrase
"template" both come from the proof page's link text and Remark 2; the
names of the excluded card sections come from the law page's assignment
item 3. No attack direction depends on anything outside the read set;
Finding 1 is derived from (C1)+(C2) alone.

I confirmed the extraction is the frozen subject: `_proof.md`,
`evidence/_index.md` and `evidence/main.py` in the extraction are
byte-identical to the worktree files at `c4f6a0b77`; the extracted
statement field matches the card's `statement:` field; the premise
statement fields match the L24 and L25 cards; the standing rows match
`collatz/standing.md`. The reviewer was not the author and no
reconciliation reached the review before its verdict. Independence is met.

## 3. Mathematical check

I did not take the verdict on trust.

**Evidence rerun.** From a copy of the frozen `main.py`: `python3 main.py
--quick` and `python3 main.py` both print `L26 evidence: PASS`, exit 0
(Python 3.13.12), with 34 and 225 threshold combos and 3 mutations bitten
in each mode, as the report states (A14).

**Reviewer legs rerun.** `independent_checks.py` prints
`independent checks: PASS`, exit 0, with the report's figures (459,041
dyadic partitions with d_max <= 6 all containing an undetermined class;
597 random passing combos, 65 with members below N_c; the Psi = 0 wedge
seen 6 times). The seven planted mutants, run under a 20-second timeout,
behave exactly as A15 and Finding 3 say: `coeff_sign`, `drop_c3_end`,
`floor_threshold`, `leg_guard_no_plus1` and `rho_offbyone` exit 1;
`window_boundary` hangs (exit 124); `checker_guard_no_plus1` passes. One
precision note that changes nothing: `rho_offbyone` is caught by the B2 leg
(`B2 FAIL ab=(3, 1) n=1 L=1`) and the harness then crashes with a
`KeyError` in the threshold grid before printing its verdict line, so the
exit 1 comes from the crash rather than from the final `FAIL` line.

**Load-bearing step 1, re-derived: the L24 case-(b) descent above N**.**
For n >= N** in class c, (C3) gives d_c >= tau, so n mod 2^tau = r_c mod
2^tau and Phi(n) = n g_start; iterating (B1) L_c times lands the whole
class in a class of depth d_c - s_c >= tau, so n' = Syr^{L_c}(n) mod
2^tau is class-constant and Phi(n') = n' g_end. By (B2),
n' g_end <= q n g_start is equivalent (multiply by 2^{s_c} > 0) to
(3^{L_c} n + rho_c) g_end <= q n g_start 2^{s_c}, i.e. n K_c >= rho_c
g_end, i.e. n >= rho_c g_end / K_c since K_c > 0, i.e. n >= N_c for
integer n (the `max(1, .)` is redundant since rho_c >= 3^{L_c - 1} >= 1).
n >= N** >= N_c gives Phi(n') <= q Phi(n). n >= N** >= floor(gmax/gmin) + 1
> gmax/gmin gives Phi(n) >= n gmin > gmax, so Psi(n) = t >= 1, and then
Phi(n') <= q gmax q^{-t} = gmax q^{-(t-1)} gives Psi(n') <= t - 1 <
Psi(n). With n' != 1 this is L24's case (b); the instantiation (S, F, t) =
(odd Z_{>=1}, Syr, 1), W = N, uses nothing beyond L24's frozen statement,
and L25's corollary is quoted with the same triple. Machine cross-check
(`grader_checks.py` G2): on 1,206 random single classes passing
(C2)–(C4), 36,096 members above N** whose window misses 1 all descend
strictly in Psi, start and end gauge residues are class-constant, and
every member in [N_c, N**) with Psi = 0 lies at or below gmax/gmin.

**Load-bearing step 2, re-derived: the (C4) equivalence in both
directions and the (C2) reading.** The chain above is a chain of
equivalences, so members below the exact rational bound violate the
obligation and members at or above it satisfy it. Machine cross-check by
direct orbit iteration rather than the formula (`grader_checks.py` G3):
on 861 classes with deliberately inflated thresholds (K_c = 3^{L_c} eps
with eps tiny), all 1,025,094 class members below N_c violate and the
first members at or above satisfy. On the (C2) wording: constancy of the
first valuation on class (r, d) forces v2(3r+1) < d (otherwise r and
r + 2^d have different first valuations), and the image of the class under
Syr is r' + 2^{d-v} 3s, on which the same argument repeats with the odd
multiplier 3; so the statement's "class-determined" and the proof's
"iterating (B1) determines" define the same certificates (reviewer A3;
checked by me for d <= 12, G1).

**Finding 1, re-derived.** With d_max the largest class depth (d_c = 0 is
excluded by s_c <= d_c - 1), the odd residue r* = -3^{-1} mod 2^{d_max}
lies in some class (r_c, d_c) by (C1), so 3 r_c + 1 = 0 mod 2^{d_c} and
w = v2(3 r_c + 1) >= d_c; then r_c and r_c + 2^{d_c} have first valuations
that differ (exactly d_c against more than d_c, in one order or the
other), so (C2) fails for that class at L_c >= 1. Hence no schema-v1
certificate exists and L26 holds vacuously. Checked numerically for
d <= 30 (G1). This is correct, is not load-bearing for the verdict, and is
already disclosed on the card's Honesty paragraph (via L27); the reviewer
is right that (C1)+(C2) alone force it.

**Other findings.** Finding 2 (rho_c undefined in the statement field,
defined only by (B2) on the proof page and implemented identically in
`affine_data`): confirmed; the proof page is part of the frozen subject and
fixes the only sensible meaning, so the claim is well-defined as reviewed.
Finding 3 (the accepted-certificate path of `check_certificate` has no
failing input): confirmed by the passing mutant. Finding 4 (Remark 4's
probe unshipped; its summary true under max_c (s_c - (d_c - 1)) = 0 and
false under "every class has slack 0"): confirmed by the reviewer's F leg;
the report's "511 of the 1013 classes" agrees with the leg's "512
attaining" once the depth-1 class (1 mod 2), which has no determined block
and attains s = 0 = d - 1 trivially, is set aside. Finding 5 (docstring
mode wording; `class_window` has no depth cap): confirmed and immaterial.

**Grader-only checks (not blind).** Verifier quotations: the card's
Standing paragraph describes an earlier review "as having failed to refute
the claim" and states in the same sentence that no report, grade or record
of it is retained and that it warrants no tier; the card is tier 0 and
asserts none. No card sentence claims a ruling that does not exist.
Conditional shape: the desc, Significance, Honesty paragraph and Roadmap
all present the conclusion as conditional on a certificate and disclose
that the instance space is empty. Dependency standing at `c4f6a0b77` in the
live ledger (`collatz/lemmas.md`, `collatz/standing.md`, the L24 and L25
cards): L24 proved, tier 1, `depends_on` empty, acceptance in force; L25
proved, tier 1, its acceptance conditioned on L24 standing at tier >= 1
with no stale mark, which is met; no `stale` mark on either. L27 is tier 0
in the live ledger and is cited only in Remarks 2 and 4 as a pointer; the
proof does not consume it, so no tier-0 load-bearing citation exists.

No defect in the claim or in the review's coverage was found. The verdict
refutation-failed is warranted.

## Conditions

1. **Premise standing.** This acceptance is in force only while L24 and
   L25 stand at tier >= 1 with no `stale` mark in the live ledger. Both do
   at `c4f6a0b77`; L25's own acceptance is conditioned on L24. Should
   either later read tier 0 or carry a stale mark, this condition takes
   the acceptance out of force and the card says so; should either be
   refuted or return to open, L26 becomes stale under the standing rules.
2. **Filing.** File the record under
   `collatz/theory/spine_potential/L26_schema_v1_reduction/evidence/verify/`
   with the report, this grade, the reviewer's independent code
   (`independent_checks.py`, `planted_controls.sh`) and the grader's
   `grader_checks.py`, identified by revision `c4f6a0b77` and the paths
   above; scratch-only code does not satisfy the retention requirement.
   Name reviewer and grader by role and model only. Record on the card that
   the reviewer read the frozen extraction and the two law pages and
   nothing else.
3. **Reviewed bytes.** The acceptance applies to the statement field,
   `_proof.md`, `evidence/_index.md` and `evidence/main.py` as they stand
   at `c4f6a0b77`. Finding 2 invites naming rho_c inline in the statement
   field; that is an edit to a reviewed byte and, if made, must reproduce
   (B2)'s definition exactly and be disclosed on the card as an edit made
   after review. Findings 3–5 are non-blocking repairs left to the author,
   each disclosed on the card when made. Adding a `verify/` row to
   `evidence/_index.md` is the ordinary filing change.
4. **Card reconciliation.** In the same change, the Standing paragraph
   cites this grade and the report, records tier 1 citing the grade, keeps
   the conclusion conditional, and states Finding 1 (the antecedent is
   unsatisfiable by (C1)+(C2) alone, so the theorem is vacuous; the
   card's existing emptiness disclosure via L27 stays). Mark the Roadmap's
   tier-1 item done and leave the tier-2 item open.
5. **Tier 2.** Declined here; requires a separate fidelity audit of
   `Collatz.L26.claim`, its own grade, and the non-author clean-checkout
   Lean gate at promotion.
