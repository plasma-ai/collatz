---
name: theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/statement_fidelity_bfff36c3
desc: |
  Independent whole-statement fidelity audit of `Collatz.L260.claim` at
  subject revision bfff36c3: the reviewer's report (verdict
  refuted-as-stated for the whole-statement rendering; every rendered
  conjunct holds at equal or greater strength) and the separate
  grader's grade (PASS on the review, tier 2 declined, no tier
  asserted), both by fresh-context sessions identified by role and
  model; the partial-kernel-warrant standing it prescribes.
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/statement_fidelity_bfff36c3

[[theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/_index|..]]

[[theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/statement_fidelity_bfff36c3/grade|grade]]: Grade of the L260 whole-statement fidelity audit by a separately spawned fresh-context session (Claude Fable 5.1): contract, independence and the grader's own re-map and recomputation; grade PASS on the review, tier 2 declined at bfff36c3 and no tier asserted, with the partial-kernel-warrant standing form and two routes to a future tier 2 prescribed.

[[theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/statement_fidelity_bfff36c3/report|report]]: Whole-statement fidelity audit of `Collatz.L260.claim` against the L260 statement field at revision bfff36c3, by a fresh-context session (Claude Fable 5.1); verdict refuted-as-stated for the fidelity assertion: the 23 rendered conjuncts hold at equal or greater strength with conventions intact, but the per-window corollary, the window exhibit and the three rational-sign sentences are not conjuncts of the named declaration.

***

**Subject.** L260 at revision `bfff36c3`
(`bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`), read at a clean read-only
checkout of that revision. Paths audited: the `statement:` field of
`collatz/theory/wall/wallb/d1/L260_schedule_rigidity/_index.md` (the map
convention line through the closing `[map: T; q = 3 committed domain, sign
law q-uniform]`) and the convention passages of `_proof.md`;
`lean/Collatz/Wall/L260_ScheduleRigidity/{Statement,Fidelity,Words,Tables,Census}.lean`
whole and `Proof.lean` at declaration-type depth; `lean/Collatz/Core.lean`,
`Core/Maps.lean`, `Wall/Common.lean` (declaration names); the L260 record
of `lean/Manifest.json`; `lean/lakefile.toml`, `lean/lean-toolchain`; the
L260 row of `collatz/standing.md`. Lean identity at that commit: `lean/`
subtree `d700c72a23bd29d940896ca10852f6a16a55ec95`, toolchain
`leanprover/lean4:v4.32.0-rc1`; declarations `Collatz.L260.statement` (the
conjunction of 23 named part defs) and `Collatz.L260.claim`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1)
returned **refuted-as-stated** for the fidelity assertion "the declaration
`Collatz.L260.claim` renders the card's whole statement faithfully", as a
whole-statement rendering: every clause the Lean does render is rendered at
equal or greater strength with the card's conventions intact, and no false
conjunct, added hypothesis, map, index or fence discrepancy or namespace
narrowing was found; but the per-window corollary and window exhibit
(Finding 1) and the three rational-sign sentences (Finding 2) are not
conjuncts of the named declaration, and the negation-conjugacy identity
(Finding 4) is not rendered; Finding 3 is a conjunct-level weakening closed
by another conjunct. The verdict refutes the fidelity assertion, not the
mathematics. The grader (separately spawned fresh-context session, Claude
Fable 5.1) graded the review **PASS** -- the contract met, the disclosed
read-set overreach ruled non-contaminating, the clause map and pinned
numerics confirmed by the grader's own recomputation (the script is the
grade's appendix) -- declined tier 2 at `bfff36c3`, and asserted no tier:
this was a fidelity audit, so a PASS is not a tier-1 acceptance.

**Standing this record warrants.** A partial kernel warrant under the tier
law: the 23 conjuncts the Lean statement renders (T1 realizer, bijection
legs, residue tower, rigidity; T2 kill and fenced censuses; T2-sigma kill
on both signs and the involution; T3 unreduced floor, tight family, phase
floor, odd step, growth ledger; T4 fenced censuses; the S5 cell datum) are
kernel-proved at equal or greater strength with conventions intact; the
per-window corollary clauses, the window exhibit, the rational-sign
sentences and the negation-conjugacy identity of the card statement are
not conjuncts of the Lean statement, so the whole statement is
author-recorded and the card's `tier:` stays 0. A future tier 2 needs those
clauses packaged as conjuncts or the statement re-scoped (the grade names
both routes), then a fresh fidelity audit at its own revision.

**What the record covers and does not.** Statement types only; proof bodies
were not read and the kernel is the warrant there. Neither reviewer nor
grader ran a Lean build (read-only checkout); the axiom set is read from
the generated manifest and cross-read against the source. The evidence
harness, `evidence/verify/main.py` and the ledger row were outside the read
set. The reviewer's Python spot-check is scratch and carries no weight; the
grader's recomputation script in the grade's appendix is a translation
check, not claim evidence. The non-author clean-checkout gate that a future
promotion requires was run at filing for the sibling tier-2 filings
(`(cd lean && bash scripts/gate.sh --clean 5155ab64)`, exit 0, `lean/`
subtree identical to `bfff36c3`'s); no tier motion for L260 follows from
it.

**Dependency reading.** `depends_on: []`; (e) is vacuous. The statement
field is byte-identical to the reviewed text; `5155ab64` changed only the
card's `tier:` line and standing prose.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended; the edits inside the text
are the grade's citation of the report (a scratch location, now `report.md`
in this folder) and one phrase in each naming the review worktree by a path
outside the repository, now "at that commit". Reviewer and grader are
identified by role and model only.
