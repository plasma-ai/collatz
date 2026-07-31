# L619 stage-2 statement correspondence (the rigid triple)

Stage-2 addendum to this directory's stage-1 `correspondence.md` /
`correspondence_addendum.md`. Covers the landed
`Statement.lean` / `Proof.lean` / `Fidelity.lean` under
`lean/Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/` (namespace
`Collatz.L619`). **Tier-0 work product; no tier asserted.** The kernel
triple is one half of tier 2; the non-author whole-statement fidelity
audit is the other and has not run.

**Fidelity-auditor entry note: read `RowStatement.lean` first, then
`Statement.lean`.** `RowStatement.lean` (stage 1) states row 461's own
sentences with the row's own hypothesis sets; `Statement.lean` (this
stage) assembles them into the named-parts claim surface the manifest
carries. The live source of truth is the `| L619 |` row of
`math/lemmas.md` — always the row, never module text or these notes.

## Shape

`Collatz.L619.statement : Prop` is `partA ∧ partB ∧ partC ∧ partD` —
four named part-Props in the filed order (mechanism identities, clause
(i), class exclusion, clause (ii)); `Collatz.L619.claim : statement`
discharges them from the stage-1 core alone. The one new `def` beyond
the parts is `BudgetKilled` (`Statement.lean:21-23`), the row's strict
integer predicate `b·t0 > (D+1)·3^f` as a named object; every other
name is stage-1 vocabulary reused.

## Clause walk (filed content → carrier)

| Filed content | Carrier | Correspondence |
| --- | --- | --- |
| Positive shortcut map and exact corner constants | `Fidelity.lean:22-49` | Pins `collatzT`, `K`, `A`, `t0`, `X*`, `D`, rational `Delta`, rational threshold, `Delta > 0`, the strict certified bracket `t0 < T < t0+1`, non-integrality `T ≠ t0`, and `⌊T⌋ = t0`. No astronomic natural-valued `Delta` is minted (`cornerDelta : ℚ` stays the carrier). |
| Positive budget sum and `(f,b)` recurrence | `Fidelity.lean:53-69` | The even-time sum and both recurrence branches are definitional (`rfl`) pins; the even increment is exactly `2^k` at time `k`. |
| `Y_i` mechanism and the `+1` sign-site | `Statement.lean:28-40` (partA); `Fidelity.lean:71-76` | `partA` states the telescope `Y_k = x + 1 + B_k`, both closure denominator forms `B_A = (x+1)Δ/3^K = (x+1)/T`, and the `(f,b)` state/sum binding (first component `= oddSteps x k`, budget `= b/3^f`). The `+1` occurs literally in `normalizedY` (pinned `rfl`). |
| Clause (i) hypotheses | `Statement.lean:49-53` (partB) | Every row hypothesis bound: odd `x`, `InCornerWindow x` (strict lower `T < x`, weak upper `x ≤ X*`), `2 ≤ k`, `k ≤ 122`, `ClosesAtCorner x` (`T^[A] x = x ∧ oddSteps x A = K`). The three hypotheses the stage-1 core does not consume (oddness, window lower bound, `2 ≤ k`) are bound, not dropped — the strengthening is recorded in stage-1 docstrings only. |
| **Clause (i) conclusion — the full displayed chain** | `Statement.lean:54-64` (partB) | The row's `B_k <= x/T - 1 + 2^{k-f}(2/3)^K < (D+1)/t_0, equivalently b t_0 < (D+1) 3^f` asserts three relations plus the equivalent integer form. `partB` carries all four as conjuncts in row order: envelope (`≤`), **the chain's middle-to-right strict relation** (`E < (D+1)/t_0` — absent from the original ATTACK candidate, added by the CONVERGE repair, discharged by stage-1 `corner_envelope_lt_cap`), rational cap (`<`), integer cap (`<`). The middle relation is separately pinned as CHAIN PIN (`Fidelity.lean:193-202`). |
| The row's "equivalently" | `Fidelity.lean:204-210` (EQUIVALENCE PIN) | Carried as conjuncts in `partB` plus the actual unconditional `↔` (`prefixBudget_lt_cap_iff_integer_cap`, stage-1 `RowStatement.lean`) pinned in Fidelity — the house treatment for a row's connective claims. |
| Named class predicate, equality fence | `Statement.lean:21-23`; `Fidelity.lean:93-97` | `BudgetKilled` is exactly `b·t0 > (D+1)·3^f`, pinned `Iff.rfl` to the `<` form. Equality is NOT in the predicate; the fence "equality deliberately not excluded" is a scope note (`Fidelity.lean:258-269`), never a formalized assertion. Executed control: a `≥` variant does not typecheck against `partC` (CONVERGE `ConvNegEqualityFence`). |
| Whole shared-prefix class exclusion | `Statement.lean:69-77` (partC) | A representative satisfying `BudgetKilled` is followed by an explicit universal `y` with `SamePrefix representative y k`, the row's window/oddness/horizon hypotheses on `y`, and `ClosesAtCorner y → False`. No minimality hypothesis — the row's stronger "none is an ELEMENT of any T-cycle at the cell" form. `ClosesAtCorner y` admits any period dividing `A`, which is looser-therefore-stronger as an exclusion. |
| Clause (ii), mod-four minimum residue | `Statement.lean:81-85` (partD) | Resident `IsCycle collatzT` vocabulary; minimum via `∀ y ∈ Γ, x ≤ y`; the row's "nontrivial … x > 1" as `1 < x`; concludes oddness ∧ `x % 4 = 3`. The row's trailing enumeration remark is a consequence sentence, not an extra conjunct — unpackaged. |
| Mechanism paragraph facts not packaged | — | The odd-step invariance / even-step gain of `Y_i` stated separately, and `R_min = (2^A - 2^{k+K-f})/3^K` with the adjacent-swap argument, are proof mechanism (rendered as stage-1 declarations; see stage-1 notes). `statement` being a conjunct-superset of the filed theorem elsewhere (partA's identities) is fidelity-safe: proving more implies the row. |
| The cap's certificate chain | `Fidelity.lean:42-49` | The row's load-bearing "`T > t_0` STRICTLY" is pinned via `cornerT0_lt_threshold` + `threshold_lt_cornerT0_add_one` + non-integrality — the strictness the cap consumes, present as explicit pins. |
| NOT-claimed fence | `Fidelity.lean:258-269` | Equality, window/cell, horizon `k > 122`, word-descent branch + L588 extension, and demo-width boundaries recorded as scope notes without becoming conjuncts. No verification tier is asserted anywhere in the packet. |

One reason clause of the row is deliberately not pinned: "Since `B_k`
depends only on the parity word" is proof mechanism, not an asserted
relation; its kernel carrier is the tracked
`prefixState_eq_of_samePrefix` (`PrefixState.lean:102`), consumed
inside `strict_prefix_predicate_excludes_corner_closure` (`Cap.lean`).
The RESOLVE 70.8 record drafts the one-line pin should the fidelity
audit want it.

## Proof dependency chain

1. `partA_proof` (`Proof.lean:15-23`): `normalizedY_telescope`,
   `closure_budget_identity`, `prefixState_budget_spec`, plus field
   algebra for the threshold denominator form.
2. `partB_proof` (`Proof.lean:25-29`): destructures
   `row461_clause_i` and inserts `corner_envelope_lt_cap hwin.2 hk122`
   as the chain-middle conjunct.
3. `partC_proof` (`Proof.lean:31-34`): unfolds only `BudgetKilled`
   (`>` → `<`) and applies `row461_class_exclusion`.
4. `partD_proof` (`Proof.lean:36-38`): exactly `row461_clause_ii`.
5. `claim` (`Proof.lean:40-42`): the four named proofs in filed order.

No proof step names a declaration in another `Collatz.L<m>` namespace
(Seam B); the manifest row is `depends: []` on axioms exactly
`[propext, Classical.choice, Quot.sound]`, lawful under the page's
`depends_on: [L2, L230, L370, L371]` (prose-level deps, not kernel
imports).

## Vacuity posture (so nobody overreads)

`partA` is unconditionally inhabited. `partB`/`partC` hypothesize
`ClosesAtCorner` (no corner-cell closure is known to exist) and `partD`
hypothesizes a nontrivial cycle — three of four parts are conditionally
vacuous as far as anything proved here knows, which is the shape of an
exclusion theorem and exactly what the row's NOT-claimed fence says.
The Fidelity non-vacuity probes (window membership `cornerT0 + 2`,
`BudgetKilled 4 2`, reflexive `SamePrefix` at horizon 122) witness the
*predicates*, never the closure hypothesis.

## Executed verification record (evidence, not weight — re-run to rely)

- ATTACK gate (original candidate, superseded by the repair):
  `tmp/attack/verify_l619_stage2_01.log` — clean-clone build 8796 jobs,
  AUDIT PASS 4508/141/29, must-fail control at the telescope `+1`.
- CONVERGE re-gate of ATTACK's bytes + full statement walk + five
  further must-fail controls + independent reshaped row transcription
  (`conv_row461`, explicit projections): `tmp/converge/CONVERGENCE.md`.
- CONVERGE gate of the repaired byte-set:
  `tmp/converge/scratch/regate_repaired2.log`, exit 0, must-fail
  control at the repaired chain-middle site.
- RESOLVE gate of the repaired byte-set (independent second run, same
  driver, digests pinned):
  `tmp/resolve/scratch/regate_70_8_resolve.log`, exit 0.
- All emitted manifests byte-identical
  (`6ee7e0bf97fe85088265124a63d8353b94eb2b986422501a59d206a7d5c3ed60`),
  including ATTACK's pre-repair manifest — which is the manifest
  statement-fingerprint blind spot for named-parts claims (root radio
  `236D3B62`), so manifest identity is NOT statement-fidelity evidence;
  the Fidelity pins and the transcription probes are.

## Limitations

- Packaging of the landed stage-1 core; no novelty claim, no exclusion
  beyond the filed corner window, no L588 extension, no form of the
  Collatz conjecture.
- The non-author whole-statement fidelity audit is a separate later
  gate; the kernel triple alone warrants no tier ("kernel triple
  landed", never "tier 2").
