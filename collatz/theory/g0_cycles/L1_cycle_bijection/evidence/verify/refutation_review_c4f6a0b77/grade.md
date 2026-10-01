---
name: theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_c4f6a0b77/grade
title: 'Grade of the L1 (cycle bijection) refutation-charge review'
desc: |
  Grade of the L1 refutation-charge whole-claim review at subject
  revision c4f6a0b77 by a separately spawned fresh-context session
  (Claude Fable 5.1): contract and independence checks with the content
  test, the grader's own re-derivation of both constructions and the
  round trips, reruns of the author evidence, the reviewer's leg and the
  six planted controls, and a ruling on the consequence-sentence finding;
  grade PASS, tier 1 asserted with filing conditions; tier 2 not asserted.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T13:45:00Z
---

# Grade of the L1 (cycle bijection) refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Role:
grader under the Collatz corpus verification contract, distinct from the author
and from the reviewer; spawned separately with only this assignment.

- **Report graded:**
  `collatz/theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_c4f6a0b77/report.md`
  (the reviewer's report as filed beside this grade; reviewer:
  fresh-context session, Claude Fable 5.1; verdict **refutation-failed**).
- **Subject:** L1 (cycle bijection) frozen at revision `c4f6a0b77`
  (`c4f6a0b771395d71e2b878808c0170387a44842f`), read from a read-only
  worktree of that revision (HEAD resolves to that commit; clean status).
  Repository-relative paths:
  `collatz/theory/g0_cycles/L1_cycle_bijection/_index.md` (the `statement:`
  field), `collatz/theory/g0_cycles/L1_cycle_bijection/_proof.md`,
  `collatz/theory/g0_cycles/L1_cycle_bijection/evidence/_index.md`,
  `collatz/theory/g0_cycles/L1_cycle_bijection/evidence/main.py`, and the L1
  row of `collatz/standing.md`.
- **Review kind:** refutation-charge whole-claim review of the statement,
  proof and evidence. It is not a fidelity audit of the Lean declaration
  `Collatz.L1.claim`, which the reviewer did not read.
- **Law read by the grader:** `wiki/verification.md` (Independence and the
  assignment; Report contract; Grading and claim standing; Audit checklist;
  Collatz-specific) and `wiki/anatomy.md` 'Tiers', both at `c4f6a0b77`.

## Grade

**PASS.**

## Tier asserted

**Tier 1.** The review is a refutation-charge whole-claim review under the full
contract, its verdict is refutation-failed, and this grade is PASS; under
`wiki/verification.md` (Independence and the assignment; Grading and claim
standing) this PASS is the tier-1 acceptance of L1 at `c4f6a0b77`. The card
records tier 1 citing this grade and asserts none of its own.

**Tier 2 is not asserted.** The reviewer did not examine the Lean declaration
`Collatz.L1.claim`; no whole-statement fidelity audit of the kernel form exists
in this review, so the kernel proof stays a populated `lean` field without an
independent fidelity audit, and the card's tier-2 roadmap item stays open.

## (1) Contract check

Every required part is present and identifiable:

- **Subject block:** reviewer role and model, frozen revision (short and full
  hash, worktree location, clean status), the extraction folder and its five
  files, the repository-relative paths for each (with the `collatz/` prefix
  disclosed as inferred; I confirmed each path exists at `c4f6a0b77` and
  carries the bytes the extraction holds), exact claim scope and convention,
  and reviewer code location with rerun instructions.
- **Independence section and Independence facts:** both present; see (2).
- **(a) Restatement:** present, in the reviewer's words, with all seven
  assertions of the statement separated and the Z+ convention and the
  set-based definition of a cycle preserved.
- **Attacks:** A1–A15, each named with an outcome.
- **(b) Checklist verdicts:** every one of the seven canonical failure modes,
  every one of the twelve named patterns, and the Collatz-specific 2-adic
  conjugacy item receives an explicit verdict; the two neighbouring
  disciplines are addressed. No item is silent.
- **(c) Weakest steps:** three, re-derived.
- **(d) Strongest attack:** the length-relative bound attack on consequence
  sentence 2, with why it fails on Z+.
- **Numbered findings:** four, each with severity and load-bearing status.
- **(e) Dependencies and dependency standing:** none cited; frozen ledger
  reading recorded; nothing pending.
- **Verdict:** refutation-failed, spelled in full.
- **Limitations:** present.

## (2) Independence check

- The report discloses its allowed material (the extraction folder,
  `wiki/verification.md`, `wiki/anatomy.md` 'Tiers', `tools/` in the frozen
  worktree) and its actually-read material (the five extraction files, the two
  law pages, and `tools/__init__.py`, `tools/core/__init__.py`,
  `tools/core/maps.py`, `tools/core/harness.py`). The only search was a `grep`
  for four imported definition names restricted to `tools/`. Reading the shared
  package the evidence imports is necessary to run the evidence and exposes no
  author narrative about L1. I did not receive the reviewer's assignment text
  and rely on the report's own statement of its allowed set.
- No delegation, no subagents, no messages sent or received, nothing edited in
  either tree.
- Content test: nothing in the report could only have come from excluded
  material. The card's Significance, Kernel note, Standing and Roadmap text
  (mentions of L2, L4, `Fidelity.lean`, the encoding-bridge item) appears
  nowhere in the report. The Lean name `Collatz.L1.claim` comes from the
  standing row in the extraction. The reviewer's statement that the `collatz/`
  prefix was inferred rather than confirmed is consistent with a blind read.
  The direction of the attacks follows the statement's own sentences, not any
  author advocacy.
- Frozen subject unchanged: I confirmed the worktree HEAD is
  `c4f6a0b771395d71e2b878808c0170387a44842f` with a clean status, and that the
  extraction's `_proof.md`, `evidence/_index.md` and `evidence/main.py` are
  byte-identical to the subject files and the extraction's statement text is
  identical to the card's `statement:` field.

Independence is established on the report's disclosures.

## (3) Mathematical check by the grader

I did not take the verdict on trust. I re-derived the two most load-bearing
steps from the frozen proof, reran the author's evidence, and reran the
reviewer's code.

**Step 1 (Phi(Gamma_C) is a T-cycle of size p − w), re-derived.** Let Gamma_C be
a C-cycle with w odd elements and D = {3u+1 : u ∈ Gamma_C odd}. Because
C|Gamma_C is a bijection, D = C(odd elements) ⊂ Gamma_C, every element of D is
even, and |D| = w since u ↦ 3u+1 is injective. Put Gamma' = Gamma_C \ D. For
even x ∈ Gamma': T(x) = x/2 = C(x) ∈ Gamma_C; if x/2 = C(u) with u odd in
Gamma_C, injectivity of C|Gamma_C gives u = x, impossible by parity; so
T(x) ∈ Gamma'. For odd x ∈ Gamma': 3x+1 = C(x) ∈ Gamma_C is even and
T(x) = C(3x+1) ∈ Gamma_C; if T(x) = C(u) with u odd, injectivity gives
u = 3x+1, impossible by parity; so T(x) ∈ Gamma'. Order Gamma_C as
x_0, …, x_{p−1} with x_{i+1} = C(x_i); by unique preimage x_j ∈ D iff x_{j−1}
is odd, so the survivors are the x_j with x_{j−1} even. If a survivor x_j is
even, T(x_j) = x_{j+1} and x_{j+1} survives; if x_j is odd, x_{j+1} ∈ D and
T(x_j) = x_{j+2} survives (x_{j+1} is even). T therefore sends each survivor to
the next survivor in cyclic order, and one loop visits all p − w survivors.
Gamma' is nonempty: some element is odd (an all-even cycle would give
x_0 = x_0/2^p with x_0 ≠ 0, forcing p = 0), and its C-image is an even element
whose successor survives. Only even elements were removed, so the odd elements
are unchanged. Sound; agrees with the proof and with the reviewer's A1–A3 and
(c)1, (c)3.

**Step 2 (Psi(Gamma_T) is a C-cycle of size p' + w'), re-derived.** Let Gamma_T
be a T-cycle with w' odd elements and E = {3u+1 : u ∈ Gamma_T odd}, |E| = w'.
If 3u+1 ∈ Gamma_T for an odd u ∈ Gamma_T, then T(3u+1) = (3u+1)/2 = T(u) with
u ≠ 3u+1, contradicting injectivity of T|Gamma_T; so E ∩ Gamma_T = ∅. Order
Gamma_T as y_0, …, y_{p'−1}. For even y_i, C(y_i) = T(y_i) = y_{i+1}; for odd
y_i, C(y_i) = 3y_i+1 ∈ E and C(3y_i+1) = T(y_i) = y_{i+1}. The C-orbit of y_0
visits y_0, then each y_i with 3y_i+1 interposed after every odd y_i, and
returns to y_0 after p' + w' steps, having visited each element of
Gamma_T ∪ E exactly once (the y_i are distinct, the elements of E are distinct,
and E is disjoint from Gamma_T). Sound; agrees with the proof and with the
reviewer's A4 and (c)2.

**Round trips.** Both maps preserve the odd elements, so Psi(Phi(Gamma_C))
re-adds exactly D and (Gamma_C \ D) ∪ D = Gamma_C since D ⊂ Gamma_C;
Phi(Psi(Gamma_T)) removes exactly E and (Gamma_T ∪ E) \ E = Gamma_T since
E ∩ Gamma_T = ∅. Both composites are the identity, so Phi and Psi are mutually
inverse bijections; Phi({1,4,2}) = {1,2} and Psi({1,2}) = {1,4,2} (checked by
hand and by code), and injectivity carries nontrivial to nontrivial, giving
consequence sentence 1.

**Author evidence rerun.** `main.py --quick` and `main.py` (R = 20000), from
the extraction and from the frozen tree, with the frozen worktree's `tools/`
on `PYTHONPATH`, Python 3.13.12: exit 0, "ALL CHECKS PASS (23 checks)", 0.17 s
and 0.54 s wall. `Checker.finish` returns 0 iff no check failed
(`tools/core/harness.py`). My own independent count over [−20000, 20000] \ {0}
gives a maximum of 187 steps to first repeat under T and 297 under C with zero
starts unclosed at the 1000-step cap, matching the report's A11 exactly, so
both censuses are exhaustive over their ranges.

**Reviewer code rerun.** `work/independent_leg.py`: exit 0, "ALL PASS", 13
families, 79 C-cycles and 79 T-cycles as the report states, 33.9 s. I read the
code: cycles are tested at set level (maps into, injective, one orbit covers),
Phi and Psi are computed as set difference and union exactly as the statement
defines them, and both censuses are discovered independently and checked to map
onto one another with both composites the identity. This is a structurally
different route from the author's traversal-order harness. All six planted
copies (`plant_A_phi_half.py`, `plant_B_psi_before.py`, `plant_D_psi_every.py`,
`plant_G_phi_evens.py`, `plant_H_len.py`, `plant_I_census.py`) exit 1 with
`--quick`; I diffed each against the frozen `main.py` and each is exactly the
one-line mutation the report describes.

**Grader's own set-level check.** Statement-literal Phi and Psi on the four
census pairs ({1,4,2}↔{1,2}, {−1,−2}↔{−1}, the cycles through −20 and −10,
the cycles through −272 and −136): every image is a set-level cycle of the
other map, every round trip is the identity, odd sets agree and |Phi(S)| =
|S| − w. Passed.

**Finding 1 (consequence sentence 2) ruled on.** The reviewer's arithmetic is
correct: multiplying T(y)/y around a T-cycle gives 2^{p'} = ∏_{u odd}(3 + 1/u)
(I verified the identity exactly on all four known T-cycles), so on Z+ every
T-cycle has w ≥ p'/2 with equality only for {1,2}, while every C-cycle has
w ≤ p/2 because C(odd) is even and distinct odds have distinct images. So a
lower bound whose threshold is a fraction of the cycle length is true for all
nontrivial T-cycles on Z+ and would be false for any nontrivial C-cycle; since
none is known, no witness exists on the statement's domain, and the reviewer's
concrete instance (w ≥ 0.6 × length) lives on the negative integers, outside
the statement. I rule the natural reading operative: the sentence sits directly
after the statement's own length arithmetic (p versus p − w) and after "exactly
the same odd elements", so "a lower bound on the number of odd elements" means a
bound on that count by data the correspondence preserves — a constant, or the
odd elements themselves — not a relation between the count and the
map-dependent length. Under that reading the sentence is proved (identical odd
sets), and the proof's Remark 1 says in so many words that length-counted
statements must name their map. The finding is a wording tightening
recommendation, not a defect in the frozen statement; it does not make the
verdict unwarranted. The bijection, the odd-set identity, the length count, the
trivial correspondence and consequence sentence 1 are untouched by it.

**Findings 2–4.** Finding 2: the frozen `evidence/_index.md` does list
`main.py]]: ...` literally; a display placeholder, not mathematics. Finding 3
(Phi-side falsifiability rests on the negative census members) and Finding 4
(Remark 2 needs x_0 ≠ 0) are informational and correct; neither touches the
statement's Z+ domain or a load-bearing step.

**Dependencies.** `depends_on: []` in the frozen card; the statement field
names no claim and `_proof.md` names none besides L1 itself in its title. The
argument uses only the definition of a cycle and parity arithmetic. No
dependency standing can affect this acceptance.

**Verifier quotations (grader's non-blind check).** The card's Standing at
`c4f6a0b77` says no independent verification record is retained under
`evidence/verify/`; no such folder exists at that revision. Consistent.

## (4) Why PASS

The report meets the contract in every part, its independence facts qualify it,
and its verdict is warranted by what I checked: the two load-bearing steps and
the round trips re-derive cleanly, the author evidence and every reviewer leg
rerun green with the numbers the report states, the planted controls behave as
described, and the one surviving finding is a wording matter that the natural
reading and the proof's own remark already resolve. No real defect in the claim
and no gap in the review's coverage was found.

## Conditions

1. **Retention at filing.** The filed record under
   `collatz/theory/g0_cycles/L1_cycle_bijection/evidence/verify/` retains this
   report, this grade, the reviewer's `independent_leg.py` and the six planted
   copies, with rerun instructions rewritten to repository-relative paths (the
   report's rerun lines currently point at scratch folders and a worktree
   `PYTHONPATH`). A scratch-only copy does not satisfy the recomputation
   requirement. Records identify the subject by revision `c4f6a0b77` and paths,
   with no names of people, seats, sessions or harnesses.
2. **Card reconciliation.** The card records tier 1 citing this grade, names
   reviewer and grader by role and model (fresh-context reviewer, Claude Fable
   5.1; separately spawned fresh-context grader, Claude Fable 5.1), asserts no
   tier of its own, and reconciles its Standing prose and Roadmap in the same
   change; the tier-2 roadmap item stays open because no fidelity audit of
   `Collatz.L1.claim` was performed.
3. **Reading recorded.** The acceptance covers the frozen statement under the
   natural reading of consequence sentence 2 recorded above (a lower bound on
   the odd-element count whose threshold does not reference the map-dependent
   cycle length). A wording tightening along the lines the reviewer suggests is
   recommended as a separate statement edit; it is not a condition of this
   grade, and any such edit is handled under the corpus's rules for changing a
   statement after acceptance, keeping this record's subject revision.
4. **Informational.** The literal `...` description in `evidence/_index.md` is
   flagged for the integrator; it is not mathematical and does not bear on the
   grade.
