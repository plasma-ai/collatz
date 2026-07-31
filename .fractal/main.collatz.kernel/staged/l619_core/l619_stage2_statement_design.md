# L619 stage-2 statement-design notes (for 70.8's plan) — RESOLVE 70.7

Tier-0 work product. Author: RESOLVE seat 70.7, Claude Fable 5
(`claude-fable-5`). These are the adjudicated design notes the 70.7 plan
charged RESOLVE to leave for stage 2 (the rigid `Collatz.L619` triple, the
pin, grant application #3 — all fenced to 70.8).

## Readiness verdict

**Stage 2 is proof-complete before it starts.** Every sentence of row 461 —
clauses (i) and (ii), the mechanism, the cap chain, the non-integrality
route, the literal `t0 = floor(T)` — has a named, kernel-checked declaration
in the ten stage-1 modules (seven attack + three CONVERGE-forward), attested
by three independent purged-clone gates (attack `purged_gate_03`, CONVERGE
`gate10b`, RESOLVE `rsv_gate_ten`: 8793 jobs, 4496 constants / 138 modules /
28 claims, 122-declaration sweep, every closure ⊆ the trio). Stage 2 is
statement assembly and packaging only: no new mathematics, no new tactic
risk beyond elaboration of `Prop`-level definitions.

## The triple, per the house pattern (read from L683/L582 at this seat)

New directory content at
`lean/Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/`:

- `Statement.lean` — namespace `Collatz.L619`; `def statement : Prop`
  assembled from named-part Props (below); imports the plain-namespace core
  (house-precedented: cross-namespace imports of plain content are fine; the
  rigid namespace must not enter another `Collatz.L<m>` namespace).
- `Proof.lean` — `theorem claim : statement`, discharging each named part by
  the existing plain declaration.
- `Fidelity.lean` — the statement-correspondence anchors (house pattern:
  definitional-unfolding `Iff.rfl` bridges where possible).
- Manifest claim entry (via `lake exe audit --emit`, never by hand):
  `{"id": "L619", "decls": [{"role": "statement", "name":
  "Collatz.L619.statement"}, {"role": "claim", "name":
  "Collatz.L619.claim"}], "axioms": [trio]}`. Claim count 28 → 29.

## Named parts (a)–(d), per the preflight (binding), and their dischargers

The preflight (`staged/l619_dossier/l619_preflight.md`) requires the main
theorem to carry named parts:

- **(a) the exact `Y_i`/budget identity** — discharge:
  `normalizedY_telescope` (`Y_k = x+1+B_k`) + `closure_budget_identity`
  (`B_A = (x+1)Δ/3^K`, closure-only hypotheses) +
  `prefixState_budget_spec` (the sum/state binding the preflight demands be
  pinned IN the statement surface: first component `= oddSteps x k`, budget
  `= b/3^f`).
- **(b) the corner cap for every `2 ≤ k ≤ 122`** — discharge:
  `row461_clause_i` (row's own hypothesis set; conjunction envelope ∧
  rational cap ∧ integer cap), which wraps
  `prefixBudget_le_corner_envelope`, `prefixBudget_lt_corner_cap`,
  `prefixState_integer_cap`.
- **(c) the shared-prefix class exclusion (closure only, not minimality),
  explicitly quantifying `y` with `SamePrefix x y k`** — discharge:
  `row461_class_exclusion` (already exactly this shape: representative +
  quantified `y`, `SamePrefix`, strict predicate, `False`). The preflight's
  warning ("merely proving the cap for one orbit does not faithfully render
  'the whole shared-prefix class'") is already satisfied.
- **(d) the general mod-4 minimum residue** — discharge:
  `row461_clause_ii` / `cycle_min_three_mod_four` (resident
  `Collatz.IsCycle collatzT` vocabulary from `L1_CycleBijection.Statement`;
  `1 < x` = the row's "nontrivial … x > 1").

## Statement-surface bindings (carry into 70.8's plan verbatim)

1. **Predicates**: reuse the landed `InCornerWindow`, `ClosesAtCorner`,
   `SamePrefix` (do not re-mint). Mint the preflight's `BudgetKilled x k :=
   (prefixState x k).2 * cornerT0 > (cornerD+1) * 3^((prefixState x k).1)`
   as a `def` in the Statement surface so the class predicate is a named
   object (it currently appears only inline as a hypothesis).
2. **Equality fence**: the predicate is strict `>` exactly as filed;
   the fence ("equality deliberately not excluded") is a Fidelity scope
   note, NEVER a formalized assertion that equality could close. (Preflight
   binding, honored by the core; keep it that way in the triple.)
3. **Representation trap (hard constraint, reproduced twice)**: no `def` for
   the natural `2^cornerA − 3^cornerK` — the kernel evaluates the generated
   `.eq_1` lemma and dies (`deep recursion detected`; attack log
   `corner_trunc*.log`, CONVERGE reproduction). `cornerDelta : ℚ` stays the
   carrier; `cornerDelta_eq_natCast` the only bridge.
4. **Naming**: `cornerThreshold : ℚ` (never overloading `T`); resident
   `collatzT`/`parityVec`/`oddSteps` only; no charter/Syracuse/twin
   substitution anywhere in the chain.
5. **Hypothesis honesty**: the statement quantifies with the ROW's
   hypothesis set (odd `x`, full window, `2 ≤ k ≤ 122`, closure); the core's
   smaller hypothesis sets are a strengthening recorded in docstrings — the
   rigid statement must state the row, not the strengthening.
6. **No** `native_decide`, no custom axiom, no trusting committed output;
   `set_option maxRecDepth` is elaboration-only and acceptable.

## Pricing sketch for 70.8 (stage-1 actuals)

Stage-1 own-thread actuals: ATTACK $22.70 (2h cap, 65 min wall), CONVERGE +
RESOLVE inside the $34 joint line. Stage 2 is assembly-only against a
proof-complete core: expect the L582-class mechanical band (~$45–60
own-thread end-to-end), well under the plan's pre-priced ≈$90. Grant
application #3 (pin app, from grant `51FAA0B7`) rides the stage-2 triple.

## Fidelity-audit handoff notes (for the eventual non-author auditor)

- Read `RowStatement.lean` first — one declaration per filed sentence.
- The three recorded variances that are NOT drifts: (1) tail-minimum proved
  by structural induction with the row's swap mechanism rendered as
  standalone declarations (the row's THEOREM is the inequality, and that is
  what is proved); (2) core cap theorems carry smaller-than-filed hypothesis
  sets (strengthening; row-verbatim wrappers restore the filed sets); (3)
  the demo script's printed bracket widths are ~2 orders tighter than the
  Lean route's (the demo divides its remainder by `(2n+1)`; Mathlib's
  majorant does not) — never cite the demo's widths as the kernel
  certificate's.
- The absence of a minimality hypothesis in `closure_budget_identity` and
  the class exclusion is load-bearing (it earns the row's "none is an
  ELEMENT" sentence), not an oversight.
