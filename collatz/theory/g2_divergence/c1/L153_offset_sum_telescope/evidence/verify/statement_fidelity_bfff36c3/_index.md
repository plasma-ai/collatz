---
name: theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/statement_fidelity_bfff36c3
desc: |
  Independent whole-statement fidelity audit of `Collatz.L153.claim` at
  subject revision bfff36c3: the reviewer's report (verdict
  refutation-failed, three non-conjunct sentences filed as findings)
  and the separate grader's grade (PASS, tier 2 asserted conditional
  on the clean gate), both by fresh-context sessions identified by
  role and model, with the gate recorded at filing.
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/statement_fidelity_bfff36c3

[[theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/_index|..]]

[[theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/statement_fidelity_bfff36c3/grade|grade]]: Grade of the L153 whole-statement fidelity audit by a separately spawned fresh-context session (Claude Fable 5.1): contract, independence and the grader's own mathematical check; grade PASS, tier 2 asserted conditional on the non-author clean gate, naming the three statement sentences outside the named declaration and the filing conditions.

[[theory/g2_divergence/c1/L153_offset_sum_telescope/evidence/verify/statement_fidelity_bfff36c3/report|report]]: Whole-statement fidelity audit of `Collatz.L153.claim` against the L153 statement field at revision bfff36c3, by a fresh-context session (Claude Fable 5.1): clause-by-clause mapping both ways, convention and off-by-one attacks, axioms, shared-vocabulary narrowing, two Lean probes and harness mutants; verdict refutation-failed, with three non-conjunct sentences filed as findings.

***

**Subject.** L153 at revision `bfff36c3`
(`bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`), read at a clean read-only
checkout of that revision. Paths audited: the `statement:` field of
`collatz/theory/g2_divergence/c1/L153_offset_sum_telescope/_index.md` with
its in-statement conventions;
`lean/Collatz/G2Divergence/L153_OffsetSumTelescope/Statement.lean` and
`Fidelity.lean` whole, `Proof.lean` at declaration-type depth;
`lean/Collatz/Core.lean` and `Core/Maps.lean`; the L153 entries of
`lean/Manifest.json`; `lean/lean-toolchain`; the L25, L133, L152 and L153
rows of `collatz/standing.md`; and the retained reviewer harness
`evidence/verify/main.py` with its index. Lean identity at that commit:
`lean/` subtree `d700c72a23bd29d940896ca10852f6a16a55ec95`, folder tree
`84dcfdc265dc228e561494c54324a340e1786958`, toolchain
`leanprover/lean4:v4.32.0-rc1`; declarations `Collatz.L153.statement` and
`Collatz.L153.claim`, manifest `depends: [L25]`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1)
returned **refutation-failed**: the declaration renders clauses (a), (b)
(dichotomy, fertile case, tail case, sterile termination), (c) (all five
displayed relations with their exact value pins), (d) (the equivalence
only, against the core `syracuse`) and the closing both-signs tails
sentence faithfully, with matching conventions and no strengthened
hypothesis or weakened conclusion; axioms exactly `propext`,
`Classical.choice`, `Quot.sound`. Three parenthetical or convention-level
sentences the named declaration omits are filed as findings 1-3. The grader
(separately spawned fresh-context session, Claude Fable 5.1) graded the
report **PASS** and asserted **tier 2** for L153 at `bfff36c3`, conditional
on the non-author clean gate (met below), judging the three omitted
sentences no claim clauses: sentence 1 identifies the existential witness of
a rendered clause and is kernel-checked in the same module folder, sentence
2 glosses a defined term, sentence 3 identifies the defined objects with
the dynamics. The grade records the alternative reading (a partial kernel
warrant) so a maintainer can apply it instead.

**Scope of the named declaration.** Not conjuncts of
`Collatz.L153.statement`: (1) the (b) annotation
"(necessarily a = v3(u_{L+1}))", delivered by the sibling kernel theorem
`Collatz.IsBackwardChain.tail_exponent_eq_padicValNat` with
`three_not_dvd_head`, their combination under `1 ≤ L` pinned in
`Fidelity.lean`; (2) the gloss "equivalently the chain is extendable" on
"fertile" -- only extendable ⇒ fertile is rendered (`sterileEndpoint`); the
converse holds by the four residue cases in the report's Appendix B,
rechecked by the grader; (3) the convention sentences before "Claim:"
("m_i is determined", "chains are exactly the orbits of f_eps", "closed
chains are exactly the cycles of f_eps"), not rendered. Adding them as
conjuncts would be a new subject not covered by this record.

**What the record covers and does not.** Statement fidelity, not proof
correctness: proof bodies were not read. `evidence/main.py` and `_proof.md`
were not read or run. The reviewer's two Lean probes ran against the main
checkout's compiled oleans at the same commit; ProbeA's key output is the
report's Appendix A and ProbeB is reproduced in full in Appendix B, runnable
from the repository with the frozen `lean/` built at `bfff36c3` and
`LEAN_PATH` set as the report's Subject block says. The reviewer disclosed
two read-set overruns (the card body printed with the statement; one
name-restricted grep to classify a competing `syracuse` declaration); the
grader ruled them non-contaminating.

**Clean-checkout gate.** Run by a non-author at filing from the repository
root:

```sh
(cd lean && bash scripts/gate.sh --clean 5155ab64)
```

Exit code 0. Last output line: `self-test stamp fresh`, preceded by
`audited 11323 constants in 556 modules, 32 claims: AUDIT PASS` and
`Build completed successfully (9211 jobs).` The filing revision `5155ab64`
has the same `lean/` subtree object as `bfff36c3`
(`d700c72a23bd29d940896ca10852f6a16a55ec95`), so
`git diff bfff36c3 5155ab64 -- lean/Collatz/G2Divergence/L153_OffsetSumTelescope lean/Collatz/Core lean/Collatz/Core.lean`
is empty, as the grade's first condition requires; on the card the diff
touches only the `tier:` line, the standing prose and the roadmap, not the statement
field.

**Dependency reading at filing** (`collatz/standing.md` at `5155ab64`).
L25: proved, tier 0, no stale mark -- lowered from tier 2 by `5155ab64`
because no fidelity record of its own is retained. The grade's fourth
condition asked for L25 at tier 2; the reading recorded here is tier 0. L25
is consumed by the kernel closure only (`L25.syracuse_odd`, imported by
`Proof.lean`), not by the Lean statement, and the same clean gate
kernel-checks that declaration, so the tier-2 tree for L153 (kernel proof,
fidelity audit, clean gate) is met on the record while the L25 card's own
tier awaits its own fidelity record. L133, L152: proved, tier 1, scoping
the reading only. Stale marks in the table: L302 and L303 only.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended; the edits inside the text
are the grade's citation of the report (a scratch location, now
`report.md` in this folder) and one phrase in each naming the read-only
review worktree by a path outside the repository, now "a read-only checkout
at that commit"; in the report one wrapped line of the restatement ("...
2^{m_i} u_i - eps exactly ...") is rejoined so its leading "- eps" does not
render as a list item (whitespace only). Reviewer and grader are identified
by role and model only.

**Decision on the grade's fourth condition.** The grade asked that L25 still
read proved at tier 2 in the live ledger; since `5155ab64` L25 reads tier 0,
for want of a retained record and not for any defect. The integrating
session, a non-author distinct from the author, the reviewer and the grader,
decides that the condition does not bind this record: the tier law's tier-2
warrant is the kernel proof, its axiom audit, the independent whole-statement
fidelity audit and the clean-checkout gate, and names no dependency-standing
leg; L25 enters only through the kernel closure (`Collatz.L25.claim`), which
the clean gate recorded above checks. The tier stands on the grade and this
decision, both retained here.
