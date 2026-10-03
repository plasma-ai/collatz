---
name: theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/grade
title: Grade of the L27 refutation-charge review
desc: |
  Grade of the L27 refutation-charge review by a separately spawned
  fresh-context session (Claude Fable 5.1): contract and independence
  checks, a materiality ruling (immaterial) on the reviewer's one
  disclosed automated notice, re-derivation of (D2)/(D3), the forced class
  and the (i) threshold, reruns of the evidence, attacks and controls, and
  the grader's own checks; grade PASS; tier 1 asserted as of 2026-09-18,
  in force while L26 stands at tier at least 1 with no stale mark; tier 2
  declined.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# Grade of the L27 refutation-charge review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this grading
  assignment; delegated nothing; received no messages.
- **Report graded:** `report.md` beside this grade
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**).
- **Subject:** L27 (schema v1 impossibility) frozen on
  2026-09-18T14:25:53Z, read at a read-only worktree of the repository as
  it stood on that date, with a clean status. Repository-relative subject
  paths:
  `collatz/theory/spine_potential/L27_schema_v1_impossibility/_index.md`
  (the `statement:` field and the scope paragraph "What is killed,
  exactly"), `.../_proof.md`, `.../evidence/_index.md`,
  `.../evidence/main.py`; premise statement fields of L26 (declared), L25
  and L28 (undeclared proof-cited rows) and their `collatz/standing.md`
  rows as of 2026-09-18T14:25:53Z.
- **Grader's own materials:** `grader_checks.py` beside this grade
  (exact-arithmetic spot checks with primitives different from both the
  author's and the reviewer's; `python3 grader_checks.py`, exit 0, ~2 s).

## Grade

**PASS.** The report meets the whole contract, its independence record
holds under the content test, and its verdict refutation-failed is
warranted by what I re-derived and reran myself.

## Tier asserted

**Tier 1.** This is a refutation-charge whole-claim review with verdict
refutation-failed and grade PASS, so under `wiki/verification.md`
("Grading and claim standing") this PASS is the tier-1 acceptance of the
whole statement field of L27 as it stood on 2026-09-18T14:25:53Z. The card
records the tier citing this grade and asserts none of its own.

**Tier 2 declined.** No Lean declaration for L27 exists in the tree as
of 2026-09-18T14:25:53Z (the standing row's `lean` column is empty),
so no kernel proof and no fidelity audit are in question.

## (1) Contract check -- every required part present

| Part | Present | Where in the report |
| --- | --- | --- |
| Subject block: reviewer role and independence facts | yes | "Subject", first bullet |
| Frozen revision and repository-relative paths | yes | "Subject": full hash, worktree, eight extraction files mapped to repo paths |
| Read set and not-read list | yes | "Subject": "Read set" and "Not read" bullets |
| Claim scope and convention | yes | "Subject": "Claim scope and convention" |
| Independent reasoning, code location, rerun instructions | yes | "Subject": `attacks.py`, `planted_controls.py`, rerun lines; author rerun line verbatim with exit code, check count, timings |
| Independence section | yes | "Independence" |
| (a) Restatement preserving quantifiers, scope, convention | yes | "(a) Restatement": every real alpha > 0, every L >= 1, t(n) >= L + max(tau, 1), inhabitation clause, universal emptiness of (C1)-(C4) at alpha = 1, scope paragraph |
| Attacks, each named with outcome | yes | "Attacks run and outcomes", 13 attacks |
| Numbered findings with severity | yes | "Findings", 5 findings, none blocking or major |
| (b) Checklist verdicts, item by item | yes | 20 bullets: the seven canonical modes, the twelve named patterns, and the Collatz-specific 2-adic conjugacy item; inapplicable modes marked explicitly |
| (c) Weakest steps re-derived | yes | three steps: (D2), the (ii) forced class, the (i) threshold |
| (d) Strongest attack and why it failed | yes | random-partition and avoidance certificate search |
| (e) Dependency standing with the reading used | yes | table of L26, L25, L28 as of 2026-09-18T14:25:53Z, frozen reading plus prospective reading, grader asked to apply the live reading |
| Verdict spelled in full | yes | "**refutation-failed.**" |
| Limitations | yes | six items |
| Independence facts | yes | closing section and subject block |

Structurally different reproduction route (required when verification
relies on computation): present. `attacks.py` uses t(n) = v2(n+1) instead
of a shift loop, direct integer verification of the affine form instead of
the (B1)/(B2) recursion, random refinement-tree partitions instead of the
author's greedy split, and an inline Syracuse step with no `tools` import.
I reran it: exit 0, all 16 checks pass.

## (2) Independence check

- **Read set.** The report lists exactly what was read: the eight
  extraction files, `wiki/verification.md`, the Tiers section of
  `wiki/anatomy.md`, and the five `tools/` modules that `main.py` imports
  (`tools/__init__.py`, `tools/core/__init__.py`, `tools/core/harness.py`,
  `tools/core/maps.py`, `tools/core/dyadic.py`). The `tools/` modules are
  the code the frozen evidence needs to run; reading them is within the
  contract's "code, and required inputs". I tested them for L27-specific
  content (`grep -i 'L27|schema.v1|trailing|impossib'`): the only hit is a
  comment in `v2` about counting trailing zero bits. Nothing there could
  have steered the review.
- **Delegation and messages.** None, by the report's own statement. One
  automated harness notice about the reviewer's own killed control process
  (the C5 non-termination) reached the reviewer. **Materiality ruling:
  immaterial.** Content test: it carried no mathematical content; nothing
  in the report could have come from it; the attack directions are those
  of the reviewer's own script, written before the controls ran.
- **Content test on the whole report.** Every statement in the report
  traces to the extraction or to the reviewer's own derivations. The card
  path is inferred from the proof page's parent wiki-link, which is in the
  extraction. "L28 lists L27 as a premise" is stated in the preparer's
  header of `premises/L28_statement.md`. The (B1)/(B2) block algebra is
  re-derived, not quoted, and the report says the wording was unknown to
  the reviewer; I compared the re-derivation against L26's proof page
  (below) and it agrees. No content could only have come from excluded
  material.
- **Subject unchanged.** I diffed the extraction's `_proof.md`,
  `evidence/main.py` and `evidence/_index.md` against the worktree of
  the repository as it stood on 2026-09-18T14:25:53Z: identical. The
  extraction's `statement.md` reproduces the card's `statement:` field,
  `depends_on`, and the scope paragraph verbatim.
- **Assignment defect check (consumed rows).** The proof page cites L25
  (conventions), L26 ((B1)/(B2), (C1)-(C5)) and L28 (a scope remark). All
  three rows were supplied. L24 is not cited. No omitted consumed row.
  Resolution: L26 is the sole (e) citation; L25 is terminology (its
  definitions of Syr, v and C/T are consumed as conventions, and L25
  stands at tier 1 in any case); L28 is cited only in a non-kill remark
  inside part (ii)'s parenthetical, is not a step of (i) or (ii), and
  bears no load. A tier-0 citation that bears no load does not fail the
  audit.

## (3) Mathematical core -- checked by the grader, not taken on trust

**Re-derivation 1: (D2)/(D3), the trailing-ones chain.** For odd n with
t(n) = m >= 2 write n = 2^m - 1 + 2^{m+1} u. Then
3n + 1 = 2 (3 2^{m-1} - 1 + 3 2^m u); for m >= 2 the bracket is odd, so
v(n) = 1 and Syr(n) = (2^{m-1} - 1) + 2^m (1 + 3u), whose bits 0..m-2 are
ones and bit m-1 is zero: t(Syr(n)) = m - 1 exactly. Applying this m - 1
times (each step needs t >= 2, which holds while i <= m - 1) gives m - 1
valuation-1 blocks and t(Syr^i(n)) = m - i. With all v_i = 1, (B2)'s
rho_L = sum 3^{L-i} 2^{i-1} = 3^L - 2^L (the recursion rho_{i+1} =
3 rho_i + 2^i preserves 3^i - 2^i), so 2^L Syr^L(n) = 3^L n + 3^L - 2^L and
Syr^L(n)/n > (3/2)^L. Block d of the class -1 mod 2^d is not
class-determined: Syr^{d-1}(n) shifts by 2 3^{d-1} k across members
n = 2^d - 1 + 2^d k, so it takes both odd residues mod 4 and its valuation
varies. Hence the maximal determined window is exactly d - 1 blocks. My
`grader_checks.py` confirms (D2) for every odd n < 2^20 with a
string-based trailing-ones primitive and the affine identity for L <= 15.

**Re-derivation 2: part (ii), the forced class.** Let a finite class list
satisfy (C1)-(C3) with maximal depth d*. n0 = 2^{d*+1} - 1 is odd, so (C1)
puts it in one class (r, d) with d <= d*, and n0 = -1 mod 2^{d*+1} forces
r = -1 mod 2^d. Every member has t >= d, so by (D3) blocks 1..d-1 have
valuation 1 and block d is undetermined; (C2) with L >= 1 forces
1 <= L <= d - 1 and s = L (if d = 1 the lone class (1, 1) has no
determined block and (C2) already fails). (C3) gives d - L >= tau; the
start residue is -1 mod 2^tau, and the endpoint has t = t(n) - L >= d - L
>= tau, so it is -1 mod 2^tau too. Thus g_start = g_end =
gamma(-1 mod 2^tau) and K = gamma(-1) (q 2^L - 3^L) < 0 because
q < 1 < (3/2)^L, so (C4) fails. Since L26's certificate needs (C1)-(C5),
none exists. `grader_checks.py` confirms this on 300 random prefix-code
partitions (2336 classes) with the determined window computed by member
sampling rather than by the (B1) iterator, random gauges and margins:
the holder is always -1 mod 2^d, its window is d - 1 ones, and every
admissible K is negative with equal gauge factors.

**Part (i), the threshold.** m = t(n) >= L + max(tau, 1) gives L <= m - 1
so (D3) applies, and t(Syr^L(n)) = m - L >= tau so both endpoints are
-1 mod 2^tau (tau >= 1) and the gauge factors cancel exactly; for tau = 0
the gauge is 1. Then Phi(Syr^L(n))/Phi(n) = (Syr^L(n)/n)^alpha > 1 for
every real alpha > 0, since x^alpha > 1 for x > 1. The inhabitation
clause: for m = max(d, L + max(tau, 1)), n = 2^m - 1 + 2^{m+1} u is
-1 mod 2^d, has t(n) = m, and is unbounded in u.

**The "alpha = 1 member" reading of (C4).** For Phi = n gamma(n mod 2^tau)
on a class with K > 0, Phi(Syr^L n) <= q Phi(n) iff
g_end (3^L n + rho) <= q g_start 2^s n iff n >= rho g_end / K, so L26's
N_c = max(1, ceil(rho_c g_end / K_c)) is exactly the alpha = 1 decrease
threshold. `grader_checks.py` confirms this member by member on 171 good
(class, L) pairs.

**(B1)/(B2) wording.** The reviewer could not read L26's proof page. I
did: (B1) determines a block when v2(3r+1) < d and consumes v bits of
depth; (B2) reads Syr^L(n) = (3^L n + rho)/2^s with
rho = sum_{i=1..L} 3^{L-i} 2^{s_{i-1}}. L27's proof uses both exactly as
stated, and the reviewer's blind re-derivation (Attack 2, section (c))
agrees with the wording.

**Reruns.** From the frozen worktree with `PYTHONDONTWRITEBYTECODE=1` and
`PYTHONPATH` set to that worktree's root:
`python3 main.py --quick` exit 0, `ALL CHECKS PASS (13 checks)`;
`python3 main.py` exit 0, 13 checks, 5.1 s user (the docstring's ~3.6 s
and the reviewer's 3.9 s are consistent; my wall time was inflated by
parallel jobs). Python 3.13.12. The reviewer's `attacks.py`: exit 0, 16
checks pass. The reviewer's `planted_controls.py`: C0 passes; C1, C2, C3,
C4, C6, C7 each make the named legs fail with nonzero exit; C5 does not
terminate within 60 s. All exactly as the report states.

**The findings.** I agree with each severity. Finding 1 (L28 cited in a
parenthetical of part (ii)): the sentence "the straddle remark of L28
shows it genuinely survives" is a non-kill disclaimer; deleting it leaves
(i) and (ii) intact, and the arithmetic 105 -> 79 -> 119 -> 179 -> 269
-> 101 with valuations (2, 1, 1, 1, 3) checks directly. Finding 2 (L25 for
conventions): terminology. Finding 3 (the scope paragraph's "all
weightings n^alpha ... under every finite adaptive-class certificate"):
the sentence is loose because no certificate notion is defined for
alpha != 1, but the paragraph's next sentence supplies the precise
qualifier, and the reviewer's argument that any per-class
eventual-decrease obligation with a (C3)-like depth condition is violated
on the all-ones class by (i) is correct (members of -1 mod 2^d with
L <= d - 1 and d - L >= tau satisfy t >= L + max(tau, 1)). Finding 4 (the
"..." placeholder in `evidence/_index.md`): cosmetic; I confirmed it is
present as of 2026-09-18T14:25:53Z. Finding 5 (termination of
`determined_window` rests on its `v >= d` guard): an observation about the
harness, not the claim. None affects the truth of the statement or the
validity of the proof.

**Nothing missed that I could find.** I looked for a real defect the
review did not cover: the tau = 0 and tau = 1 cases of (i), the depth-1
partition, the definition of the end residue mod 2^tau (well-defined by
(C3) since (B1) determines it mod 2^{d-s}), the parity of the endpoint
residue (odd, so gamma is defined), and whether L26's own emptiness
argument (its filed Finding 1, via the class holding -3^{-1} mod
2^{d_max}) conflicts with L27's route (it does not; it defeats a different
class at (C2) and is consistent with L27's kill at (C4)). All hold.

## (e) Dependency reading applied at filing

The live ledger at the main checkout as it stood on
2026-09-18T19:46:23Z (`collatz/standing.md`): L24 proved, tier 1,
`Collatz.L24.claim`; L25 proved, tier 1, `Collatz.L25.claim`; L26
proved, tier 1, `Collatz.L26.claim`; no `stale` mark on any of their
cards. L26's own acceptance is conditioned on L24 and L25 standing at
tier at least 1 with no stale mark; both do. So the sole load-bearing
premise L26 satisfies (e) at filing, and the reviewer's frozen and
prospective readings coincide with the live one. L25 (tier 1) and L28
(tier 0) are not (e) citations. The L27 folder and `tools/` were
unchanged between the trees as they stood on 2026-09-18T14:25:53Z and
on 2026-09-18T19:46:23Z: the accepted bytes are the current text.

## Conditions

1. **Scope of the acceptance.** It covers the `statement:` field of L27
   with its scope paragraph, `_proof.md`, `evidence/_index.md` and
   `evidence/main.py` as they stood on 2026-09-18T14:25:53Z. Any later
   edit to a reviewed byte is disclosed on the card's standing line;
   the four non-blocking repairs the review leaves to the author
   (Findings 1-4) are such edits if made.
2. **In force while** L26 stands at tier at least 1 with no `stale` mark
   in the live ledger (which in turn requires L24 and L25 to do so, per
   L26's filed acceptance). Should L26 later read tier 0 or carry a stale
   mark, this acceptance goes out of force and the card says so; should
   L26 be refuted or return to open, L27 becomes stale under the standing
   rules.
3. **Filing.** The record under
   `collatz/theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/`
   retains this grade, the report, the reviewer's `attacks.py`,
   `planted_controls.py` and the controls, and my `grader_checks.py`,
   identified by date (2026-09-18T14:25:53Z) and repository-relative paths, with
   no per-file hashes. The scripts carry absolute scratch and worktree
   paths in their rerun lines and constants; mechanical path maintenance
   that makes them runnable from the repository is permitted provided
   the checks are unchanged and the transformation is visible in version
   control. Names of seats, sessions and harnesses are not filed; the
   reviewer and grader appear by role and model only.
4. **Card reconciliation.** In the same change, the card's Standing
   paragraph cites this grade and the report, records tier 1 as the
   grade's acceptance without asserting a tier of its own, names the
   reviewer and grader by role and model, states the one disclosed
   exposure (an automated notice about the reviewer's own background
   process) and this ruling (immaterial), discloses that L25 and L28 are
   proof-cited but undeclared and why neither bears load, and the Roadmap's
   "Tier 1" item is closed. The card's current sentence describing an
   earlier unretained review remains accurate about that review and is
   not attributed to this record.
5. **No tier 2.** No Lean declaration exists; nothing on kernel grounds is
   asserted or conditioned.
