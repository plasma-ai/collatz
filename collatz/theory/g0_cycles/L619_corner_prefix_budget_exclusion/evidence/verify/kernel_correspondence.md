---
name: theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/kernel_correspondence
title: L619 kernel-triple statement-correspondence record
desc: |
  Statement-correspondence record for the future non-author fidelity
  auditor of the landed L619 kernel triple: the four-part statement
  shape partA-partD, the stage-1 row-to-declaration map with the
  unique +1 sign-site, the recorded omissions (hypotheses bound but
  not consumed, strengthening disclosed), the repaired
  chain-middle conjunct, the BudgetKilled equality fence, and the
  vacuity posture. Not a tier assertion; the non-author
  whole-statement audit is the open gate.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# L619 kernel-triple statement-correspondence record

***

**Ladder label: author-recorded correspondence instrument (tier 0 as a
record).** This page carries the recorded correspondence content a
non-author whole-statement fidelity auditor needs; it is not a tier
assertion and moves no tier cell — the ledger row stays
`proved | 0 | Collatz.L619.claim`, and the open act is the non-author
whole-statement fidelity audit against the landed kernel modules. The
statement authority is the `statement:` block of this claim's card and
the named `| L619 |` row of `collatz/lemmas.md` (cited by name, never by a
line coordinate of the generated view) — always the row, never module
text or this record.

**Auditor entry note: read `RowStatement.lean` first, then
`Statement.lean`.** `RowStatement.lean` states the row's own sentences
with the row's own hypothesis sets; `Statement.lean` assembles them
into the named-parts claim surface the manifest carries. The kernel
modules live at `lean/Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/`
(`Statement.lean`, `Proof.lean`, `Fidelity.lean` beside the ten content
modules).

## Shape

`Collatz.L619.statement : Prop` is `partA ∧ partB ∧ partC ∧ partD` —
four named part-Props in the filed order (mechanism identities, clause
(i), class exclusion, clause (ii));
`Collatz.L619.claim : Collatz.L619.statement` discharges them from the
plain core alone. The one `def` beyond the parts is `BudgetKilled`, the
row's strict integer predicate `b·t0 > (D+1)·3^f` as a named object;
every other name is core vocabulary reused. The manifest row records
`depends: []` (no other `Collatz.L<m>` constants in any closure) on
axioms exactly `[propext, Classical.choice, Quot.sound]`, lawful under
the page's `depends_on: [L2, L230, L370, L371]` (prose-level
dependencies, not kernel imports).

## Vocabulary and representation

- The map is the natural-number shortcut map `collatzT`, odd branch
  `(3*n+1)/2` — no charter-map, Syracuse-map, or twin-map substitution.
- `cornerK`, `cornerA`, `cornerT0`, `cornerXstar`, `cornerD` are the
  exact row literals (`Constants.lean`); `cornerD_eq_sub` proves the
  filed width equality.
- To avoid reducing an astronomical natural subtraction, `cornerDelta`
  is stored as the rational difference; this changes no statement:
  `corner_three_pow_lt_two_pow` proves the natural comparison and
  `cornerDelta_eq_natCast` proves the rational value is exactly the
  cast of the filed natural `2^A - 3^K`, and the
  `cornerNatDelta_mod_*` theorems state the residues on the finite-ring
  image of that very natural subtraction. No astronomic natural-valued
  Delta is minted anywhere in the packet.
- `cornerThreshold` is the row's `3^K/Delta`, renamed to avoid
  overloading the map symbol `T`.

## Row-to-declaration map (stage-1 core)

| Filed sentence or mechanism | Declarations | Correspondence |
|---|---|---|
| `Delta > 0`; CERT-HI; CERT-LO | `corner_three_pow_lt_two_pow`, `cornerDelta_pos`, `corner_cert_hi`, `corner_cert_lo` | Exact natural power inequalities; neither huge power materialized as a numeral. |
| `t0 = floor(T)` and strictness | `cornerT0_lt_threshold`, `threshold_lt_cornerT0_add_one`, `cornerT0_le_threshold`, `cornerThreshold_floor_eq` | The strict sandwich `t0 < T < t0 + 1` plus the row's literal floor equality `⌊cornerThreshold⌋ = t0`. |
| `Delta == 2 mod 3`, so `gcd(Delta, 3) = 1` | `cornerNatDelta_mod_three`, `cornerNatDelta_mod_three_eq`, `three_not_dvd_cornerNatDelta` | Computation-safe `ZMod` form carried to `(2^A - 3^K) % 3 = 2` and `¬(3 ∣ Δ)` on the natural delta. |
| `Delta == 7 mod 8`, so `Delta > 1` | `cornerNatDelta_mod_eight`, `cornerNatDelta_mod_eight_eq`, `one_lt_cornerNatDelta` | Same shape, giving the row's `Δ > 1`. |
| hence `Delta` does not divide `3^K` | `cornerNatDelta_not_dvd_three_pow` | Coprimality to 3 lifts to `3^K`; `Δ > 1` closes it. |
| `T` is not an integer | `cornerThreshold_ne_natCast` | Via `cornerDelta_eq_natCast` back to the filed natural divisibility; agrees with (never competes with) the direct strict sandwich. |
| Filed sum `B_k` | `prefixBudget` | Summand exactly `2^i/3^(oddSteps x i)` iff `parityVec x i = 0`. |
| Integer update `(f, b)` | `prefixState` | Odd: `(f+1, 3*b)`; even at explicit time `k`: `(f, b + 2^k)`. |
| `B_k = b/3^f`, `f = f_k` | `prefixState_budget_spec` | Binds both components of the recursive integer state to `oddSteps` and the filed sum on the theorem surface. |
| Shared-prefix transfer | `SamePrefix`, `prefixState_eq_of_samePrefix`, `oddSteps_eq_of_samePrefix`, `prefixBudget_eq_of_samePrefix` | Quantifies both starts and every time `< k`; the whole `(f, b)` state and budget transfer. |
| Odd sign-site `x_{i+1} + 1 = 3(x_i + 1)/2` | `two_mul_collatzT_add_one_of_odd`, `normalizedY_succ_of_odd` | The unique load-bearing `+1` site; no twin analog stated. |
| Even increment `2^i/3^{f_i}` | `normalizedY_succ_of_even` | Exact rational increment. |
| `Y_k = x + 1 + B_k` | `normalizedY_telescope` | Induction over shortcut time with the filed budget. |
| Closure `B_A = (x+1)Delta/3^K` | `closure_budget_identity` | Hypotheses exactly `T^[A] x = x` and `oddSteps x A = K`; no minimality. |
| Local `EO -> OE` swap | `tailExitState_swap`, `tailBudget_swap_exact`, `tailBudget_swap_lt_under_prefix` | Same exit time/count and later suffix; the moved even contribution is multiplied by `2/3`. |
| Termination of swaps | `tailInversions`, `tailInversions_swap` | Each adjacent swap lowers a natural inversion count by exactly one. |
| Sorted tail minimizes | `minimumWeight_le_tailWeight`, `tailBudget_sortedTail_le` | Independent structural induction audits the global conclusion of repeated swaps. |
| `R_min = (2^A - 2^{k+K-f})/3^K` | `corner_sorted_tail_formula`, `corner_tail_minimum` | Every natural subtraction carries explicit `f <= K` and `k + (K - f) <= A` side conditions. |
| Actual orbit completion has the required counts | `orbitTail`, `prefixBudget_add_eq_tailBudget`, `corner_orbitTail_counts` | Bridges the abstract Boolean tail back to the filed orbit sum and `(A, K)` closure. |
| First envelope inequality | `prefixBudget_le_corner_envelope` | Exactly `B_k <= x/T - 1 + 2^{k-f}(2/3)^K` with `f = oddSteps x k`. |
| Safe decay for `k <= 122` | `corner_decay_lt_inv_t0` | Uses `K >= 592`, `592 = 3*197 + 1`, `(2/3)^3 < 1/2`, and the exact `t0 < 2^74` certificate; no floating point. |
| `x/T - 1 < D/t0` | `corner_value_term_lt_D_div_t0` | Only strict `t0 < T` and `x <= Xstar`. |
| `B_k < (D+1)/t0` | `prefixBudget_lt_corner_cap` | See the recorded omissions below. |
| The row's "equivalently" | `prefixBudget_lt_cap_iff_integer_cap` | The actual unconditional `↔`, from the state/sum binding. |
| Integer predicate | `prefixState_integer_cap` | Exact strict natural inequality `b*t0 < (D+1)*3^f`. |
| Whole shared-prefix class exclusion | `strict_prefix_predicate_excludes_corner_closure`, `row461_class_exclusion` | A strict `>` predicate on one representative contradicts the `<` cap for any sharing member closing at `(A, K)`. Minimality absent — the row's stronger element form. |
| Clause (i) as one sentence with the row's own hypotheses | `row461_clause_i` | Binds `hodd`, the full window, `2 <= k`, `k <= 122`, and closure; concludes envelope, rational cap, and integer cap as a conjunction. |
| Clause (ii) descent identity | `four_mul_collatzT_two_of_one_mod_four`, `collatzT_two_lt_of_one_mod_four` | The two-step value stated division-free as `4·T²(x) = 3x + 1`; descent by `omega`. |
| Clause (ii) minimum residue | `orbit_min_three_mod_four` (primitive), `cycle_min_three_mod_four` (resident `IsCycle` vocabulary), `row461_clause_ii`, `not_cycle_min_of_one_mod_four` | The primitive form consumes only orbit minimality; the `IsCycle` form uses the resident T-cycle notion (trivial cycle `{1, 2}`, the row's "nontrivial ... x > 1" as `1 < x`); the contrapositive packaging is the form the class enumeration consumes. |

## Sign-site audit

The `+1` appears in `BudgetIdentity.lean` as
`2 * (collatzT n + 1) = 3 * (n + 1)` on an odd natural shortcut step;
`normalizedY_succ_of_odd` consumes it directly, and the even branch
consumes its distinct identity `2*(collatzT n + 1) = n + 2` (the
positive carry). Every later envelope and class theorem depends on
`normalizedY_telescope` through `closure_budget_identity`, so the
dependency path is sign-aware.

## Recorded omissions (hypotheses bound but not consumed)

`row461_clause_i` does not consume `hodd`, the window's lower bound
`cornerThreshold < x`, or `2 <= k`; `row461_class_exclusion` does not
consume `hyodd`, the window's lower bound, or `2 <= k`. Both bind them
anyway (with the unused-variable linter disabled at the declaration and
the omission stated in the docstring): dropping them would silently
restate the row, while binding them keeps each declaration comparable
to the filed sentence and records that the proof is STRONGER than
filed. `prefixBudget_lt_corner_cap` likewise proves the cap without the
row's lower bound, oddness, and minimality — omitting them strengthens
rather than weakens the subtheorem.

## Clause walk (filed content → triple carrier)

| Filed content | Carrier | Correspondence |
| --- | --- | --- |
| Positive shortcut map and exact corner constants | `Fidelity.lean` constant pins | `collatzT`, `K`, `A`, `t0`, `X*`, `D`, rational Delta/threshold, `Delta > 0`, the strict certified bracket `t0 < T < t0+1`, non-integrality, and `⌊T⌋ = t0`. |
| Positive budget sum and `(f, b)` recurrence | `Fidelity.lean` definitional pins | Both recurrence branches are `rfl` pins; the even increment is exactly `2^k` at time `k`. |
| `Y_i` mechanism and the `+1` sign-site | `partA`; Fidelity pin | `partA` states the telescope, both closure denominator forms `B_A = (x+1)Δ/3^K = (x+1)/T`, and the `(f, b)` state/sum binding; the `+1` occurs literally in `normalizedY` (pinned `rfl`). |
| Clause (i) hypotheses | `partB` | Every row hypothesis bound: odd `x`, `InCornerWindow x` (strict lower `T < x`, weak upper `x <= X*`), `2 <= k`, `k <= 122`, `ClosesAtCorner x`. The three the core does not consume are bound, not dropped. |
| **Clause (i) conclusion — the full displayed chain** | `partB` | The row asserts three relations plus the equivalent integer form; `partB` carries all four as conjuncts in row order: envelope (`<=`), **the chain's middle-to-right strict relation** `E < (D+1)/t_0` (absent from the original candidate, added by the correspondence repair, discharged by `corner_envelope_lt_cap`), rational cap (`<`), integer cap (`<`). The middle relation is separately pinned in Fidelity (CHAIN PIN). |
| The row's "equivalently" | Fidelity EQUIVALENCE PIN | Conjuncts in `partB` plus the actual unconditional `↔` pinned — the house treatment for a row's connective claims. |
| Named class predicate, equality fence | `BudgetKilled`; Fidelity pin | `BudgetKilled` is exactly `b·t0 > (D+1)·3^f`, pinned `Iff.rfl` to the `<` form. Equality is NOT in the predicate; the row's "equality deliberately not excluded" is a scope note, never a formalized assertion, and an executed control confirmed a `>=` variant does not typecheck against `partC`. |
| Whole shared-prefix class exclusion | `partC` | A `BudgetKilled` representative, then an explicit universal `y` with `SamePrefix`, the row's window/oddness/horizon hypotheses on `y`, and `ClosesAtCorner y → False`. No minimality — the row's stronger element form; `ClosesAtCorner y` admits any period dividing `A`, looser-therefore-stronger as an exclusion. |
| Clause (ii), mod-four minimum residue | `partD` | Resident `IsCycle collatzT` vocabulary; minimum via `∀ y ∈ Γ, x <= y`; `1 < x`; concludes oddness ∧ `x % 4 = 3`. The row's trailing enumeration remark is a consequence sentence, not an extra conjunct — unpackaged. |
| Mechanism paragraph facts not packaged | — | The odd-step invariance / even-step gain of `Y_i` and `R_min` with the adjacent-swap argument are proof mechanism (core declarations above). `statement` being a conjunct-superset of the filed theorem (partA's identities) is fidelity-safe: proving more implies the row. |
| NOT-claimed fence | Fidelity scope notes | Equality, other windows/cells, horizon `k > 122`, the word-descent branch and its L588 extension, and demo-width boundaries recorded as scope notes without becoming conjuncts. No verification tier asserted anywhere in the packet. |

One reason clause of the row is deliberately not pinned: "Since `B_k`
depends only on the parity word" is proof mechanism, not an asserted
relation; its kernel carrier is `prefixState_eq_of_samePrefix`,
consumed inside `strict_prefix_predicate_excludes_corner_closure`.

Deliberately not manufactured: a bridge from `IsCycle collatzT Γ` to
`ClosesAtCorner y` for members of a cycle "at the corner cell". The row
DEFINES closure at the cell as `T^A(x) = x` with exactly `K` odd steps,
so `ClosesAtCorner` is already the row's own rendering; a
period-divides-`A` bridge would add a claim the row does not make.

## Proof dependency chain

1. `partA_proof`: `normalizedY_telescope`, `closure_budget_identity`,
   `prefixState_budget_spec`, plus field algebra for the threshold
   denominator form.
2. `partB_proof`: destructures `row461_clause_i` and inserts
   `corner_envelope_lt_cap` as the chain-middle conjunct.
3. `partC_proof`: unfolds only `BudgetKilled` (`>` → `<`) and applies
   `row461_class_exclusion`.
4. `partD_proof`: exactly `row461_clause_ii`.
5. `claim`: the four named proofs in filed order.

No proof step names a declaration in another `Collatz.L<m>` namespace.

## Vacuity posture (so nobody overreads)

`partA` is unconditionally inhabited. `partB`/`partC` hypothesize
`ClosesAtCorner` (no corner-cell closure is known to exist) and `partD`
hypothesizes a nontrivial cycle — three of four parts are conditionally
vacuous as far as anything proved here knows, which is the shape of an
exclusion theorem and exactly what the row's NOT-claimed fence says.
The Fidelity non-vacuity probes (window membership `cornerT0 + 2`,
`BudgetKilled 4 2`, reflexive `SamePrefix` at horizon 122) witness the
predicates, never the closure hypothesis.

## Recorded variances (not drifts)

- The tail minimum is proved by structural induction with the row's
  swap mechanism rendered as standalone declarations — the row's
  THEOREM is the inequality, and that is what is proved.
- Core cap theorems carry smaller-than-filed hypothesis sets
  (strengthening; the row-verbatim wrappers of `RowStatement.lean`
  restore the filed sets — see the recorded omissions above).
- Any demo script's printed bracket widths are ~2 orders tighter than
  the Lean route's (a demo may divide its remainder by `(2n+1)`;
  Mathlib's majorant does not) — never cite demo widths as the kernel
  certificate's.
- The absence of a minimality hypothesis in `closure_budget_identity`
  and the class exclusion is load-bearing (it earns the row's "none is
  an ELEMENT" sentence), not an oversight.

## Manifest blind spot (binding reading for the auditor)

For named-parts claims the manifest statement fingerprint is blind to
part-BODY edits: the pre-repair and post-repair packets emit
byte-identical manifests, so manifest identity is NOT statement-fidelity
evidence — the Fidelity pins and transcription against the claim row
are. Re-run `lake build` and `lake exe audit --check` to check the kernel
build and manifest; these checks do not replace the non-author
whole-statement correspondence audit.

## Standing of this record

The kernel triple is one half of tier 2; the non-author whole-statement
fidelity audit is the other and has not run. "Kernel triple landed" is
the whole assertion — never "tier 2"; L619's tier cell is untouched by
this record.
