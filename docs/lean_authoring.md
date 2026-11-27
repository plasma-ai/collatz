---
name: lean_authoring
desc: |
  Mechanics of authoring Lean under lean/ on the pinned toolchain: build
  loop, exploratory sources and accepted claim surfaces, mathlib name
  drift, tactic patterns for kernel proofs, kernel-scale decide, and
  statement fidelity and data discipline. Complements anatomy.md
  (tiers/audit law); this page is the tooling how-to, with the
  Collatz-specific module names, in-tree shapes, and bare-namespace
  refactor rule in their own section.
tags: []
sources: []
created: 2026-07-24T06:42:50Z
updated: 2026-11-26T19:48:49Z
---

# lean_authoring

***

The audit law (rigid triple, axiom hygiene, manifest) lives in
[[anatomy|anatomy]]; this page is the practical layer a Lean author needs on the
pinned toolchain (lean4 v4.34.1, mathlib per `lean/lake-manifest.json`).

Lean is available during discovery when it helps expose an interface error,
construct an object, or prove a useful implication. It is not an admission
requirement for research. A dedicated formalization pass follows independent
verification under [[verification]]; exploratory Lean can proceed earlier with
its assumptions and gaps explicit. Proving a conditional implication in Lean
does not establish its premises or close the final target.

## Build loop

- `lake exe cache get` once per fresh checkout, then build. This Lake rejects
  `-j4` ("unknown short option"): omit the flag and set `LEAN_NUM_THREADS`
  instead, as `lean/README.md` "Building" describes.
- Bootstrap shortcut: APFS-clone a sibling worktree's `.lake` after
  byte-checking that its `lake-manifest.json` and `lean-toolchain` match —
  faster than a fresh `lake exe cache get`.
- Iterate with targeted builds: `lake build <module>`. A leaf builds in ~1-10 s
  once mathlib is cached.
- Regenerate `lean/Manifest.json` with `lake exe audit --emit` before committing
  a change to accepted modules; `--check` must be green at every commit.
  `--emit` needs a FULL `lake build` first, because it imports every globbed
  module's `.olean`; a targeted build of your own claim is not enough. Run that
  build with `LEAN_NUM_THREADS=4`, as `lean/README.md` states.
- The module docstring `/-! -/` comes AFTER the import block, never before it.
- Instance names must be unique library-wide: the audit imports every glob
  module into one environment, so duplicate instance names across files collide
  ("environment already contains ...") — suffix instance names per file.

## Exploratory sources and accepted claim surfaces

Anything under `lean/Collatz/` is globbed into the library, so a half-built
claim folder is a live subject of the audit and the reference linter: a
namespace without `statement` fails the audit, and a statement-only surface for
a `status: proved` card fails the reference linter the moment the manifest
surfaces it. Complete the claimed proof surface before landing it as part of the
accepted kernel corpus.

Transient drafts can stay in ignored scratch. A useful, reusable exploratory
`.lean` sketch may instead be retained with its research topic, for example in
`wiki/research/<topic>/evidence/assets/sketch.lean`, outside the accepted import
closure. Mark it exploratory and explain its target, unproved premises, and
unfinished steps. It may import the accepted library; no accepted kernel module
imports the sketch. Committing reusable incomplete mathematics does not assert a
proof or raise a tier.

Run such a sketch from `lean/` with the pinned environment, substituting its
actual path relative to that directory for the example path:

```sh
lake env lean -DautoImplicit=false ../wiki/research/topic/evidence/assets/sketch.lean
```

The explicit option matches the library's binder discipline. This is a source
check, not the accepted corpus's build and audit. A successful run with
assumptions or unfinished holes does not prove the unconditional target. Keep
`.olean` files and other generated output uncommitted; retain the source and any
mathematical inputs needed to reproduce its useful content.

## Mathlib name drift on this pin

- `Finset.range_succ` → `Finset.range_add_one`; to peel a range sum at zero
  instead of at the top, `Finset.sum_range_succ'` exists.
- `Finset.card_insert_of_not_mem` → `Finset.card_insert_of_notMem` (the `notMem`
  spelling is the pattern for several `not_mem` names)
- `Finset.lcm` needs `import Mathlib.Algebra.GCDMonoid.Finset` (and `.Nat` for ℕ
  instances); `Finset.lcm_eq_zero_iff` returns `∃ x ∈ s, f x = 0`, not the
  Set-image form.
- `Finset.mul_sum` needs `import Mathlib.Algebra.BigOperators.Ring.Finset` — the
  same import also lets `push_cast` move ℕ-casts through `Finset.sum` (without
  it the cast sits on the sum and `ring` fails on the cast mismatch).
- `sub_dvd_pow_sub_pow` (`x - y ∣ x^n - y^n`) lives in
  `Mathlib.Algebra.Ring.GeomSum`.
- `Nat.dvd_sub'` → `Nat.dvd_sub` (the unprimed name now carries the
  no-hypothesis truncated-subtraction statement).
- `le_or_lt` → `le_or_gt`.
- `pow_le_pow_left` → `pow_le_pow_left₀` (the bare name is gone; only the
  ordered-monoid `pow_le_pow_left'` remains for the hypothesis-free shape). The
  div/lt iffs are likewise the `₀` forms (`div_le_iff₀` etc.).
- `Nat.pos_pow_of_pos` → `Nat.pow_pos` (exponent implicit; prefer
  `Nat.two_pow_pos` for powers of two).
- `Int.even_iff_not_odd` → `Int.not_odd_iff_even`.
- `push_neg` → `push Not` (the tactic is deprecated on this pin and warns on
  every use); targeted `rw [not_le]` / `simp only [not_or]` work as
  alternatives.
- Names that DO exist and pay off: `pow_le_pow_right₀` (from `1 ≤ a`),
  `zpow_le_zpow_right₀`, `zpow_right_injective₀`; `Padic.norm_p` and
  `Padic.norm_eq_zpow_neg_valuation` + `Padic.valuation_intCast`;
  `ZMod.natCast_eq_zero_iff`; `Nat.dvd_prime_pow` (takes `Nat.Prime` directly);
  `List.getD_eq_getElem` (needs `import Mathlib.Data.List.GetD` — not transitive
  from analysis files); `Nat.mul_le_mul` (signature-roulette-free).
- `Int.dvd_gcd` elaborates its target against a coerced `Int.gcd` poorly
  (metavariable mismatch on the ℕ→ℤ cast); when the goal is
  `d.natAbs ∣ Int.gcd a b`, go through ℕ instead:
  `Nat.dvd_gcd (Int.natAbs_dvd_natAbs.mpr _) dvd_rfl` unifies since `Int.gcd`
  unfolds to the natAbs `Nat.gcd`.
- `Nat.lt_two_pow` → `Nat.lt_two_pow_self`; `Nat.le_mul_of_pos_left` is
  `a ≤ b * a` (mind the argument order); `Nat.pow_dvd_pow_iff_le_right` is the
  core-namespace spelling (the root name does not resolve).
- `Finset.sum_Ico_succ_top` needs
  `import Mathlib.Algebra.BigOperators.Intervals`;
  `Finset.sum_eq_sum_Ico_succ_bot` peels a sum at the bottom.
- `Int.prime_three` needs `import Mathlib.Data.Nat.Prime.Int`; ℕ lattice/`sInf`
  work wants `import Mathlib.Order.Lattice.Nat` (not `Data.Nat.Lattice`), and
  `sInf`-based defs need `noncomputable`.
- The ordered-field iff `mul_le_mul_right` is gone — use
  `le_of_mul_le_mul_right h hc`; `inv_le_inv_of_le` is gone but
  `one_div_le_one_div_of_le` survives; the squares iff is
  `pow_le_pow_iff_left₀ (0 ≤ a) (0 ≤ b) (n ≠ 0)`.
- `tendsto_atTop_add_const_left` is not on this pin — compose
  `tendsto_natCast_atTop_atTop` with `.const_mul_atTop` and close the affine
  comparison by `linarith` against a `ring`-proved expansion.
- `exists_pow_lt_of_lt_one` lives in `Mathlib.Algebra.Order.Archimedean.Basic`;
  `List.mem_map_of_mem` takes the membership alone (`f` implicit);
  `Finset.sup'`/`Finset.le_sup'` want the function explicit or instance search
  sticks on a metavariable (and `sup'` avoids the `DecidableEq` that
  `Finset.image` + `max'` demands).

## Tactic patterns that recur in kernel proofs

- **omega closes the arithmetic core** of orbit/carry lemmas: it handles `/ k`,
  `% k`, and `k ∣ _` for literal `k` natively (the literal-divisibility bridge
  derives and refutes through `%` facts). Its limit is nonlinearity — omega is
  LINEAR Presburger, so products and variable-exponent powers are opaque atoms,
  and it does not know `0 ≤ 2^m` for variable `m`. Pre-abstract every product of
  two non-literal terms into a single atom by stating the rebalanced identity
  yourself (`have h : x = 2 * (A * Q) + d := by ... ring`), then let omega work
  over the atoms. State identities so the SAME syntactic atom appears in
  hypothesis and goal. Give it parity explicitly — a `% 2` fact or an `Odd`
  destructured into `2*k+1` — rather than hoping it sees evenness through a
  product.
- **omega's big-coefficient cliff**: omega spins (whnf/isDefEq timeout)
  eliminating variables bound by ~10^11-scale coefficients, and it reads ALL
  hypotheses — one big-literal hypothesis poisons an otherwise trivial goal.
  Fix: repackage the big fact as a small-coefficient existential (via linarith),
  `clear` the big-literal hypothesis, `revert`+`generalize` def-terms to atoms,
  then omega. Raising `maxHeartbeats` does NOT fix it, and `set X := e with hX`
  does not shield — `hX` is still read.
- **omega drops division of a nonlinear atom SILENTLY**:
  `A + 1 = 2 * ((A + 1) / 2)` with `A` a product atom fails with no error about
  the division. Use division-free routes: destructure `Odd` to get the cofactor
  directly, or prove a `%` fact (omega-fine) and convert with
  `Int.dvd_of_emod_eq_zero`.
- **The eta trap**: a lambda passed where a function argument is expected
  unifies as `fun i => e i`, and omega (or any atom-matching tactic) then treats
  `f (fun i => e i)` and `f e` as DIFFERENT atoms. Pass the argument named
  (`(e := e)`) so it stays eta-reduced.
- **Pigeonhole on finite walks**: `Fintype.exists_ne_map_eq_of_card_lt` on
  `fun i : Fin (N+1) => step^[(i : ℕ)] s` gives the collision;
  `Function.iterate_add_apply` moves the collision along the orbit.
- **Words as `List`, runs as `foldl`**: `List.foldl_append` splits a run across
  `++`; a run on `List.replicate t a` is `(fun q => step q a)^[t]` by induction
  on `t` — this is the bridge from word runs to iterate lemmas.
- **Beta-redexes block `rw`/`exact_mod_cast`**: after
  `refine ⟨fun x => ..., ...⟩` or instantiating a lambda-valued def, `show` the
  beta-reduced form first, then rewrite.
- **Keep cast heads atomic** when a later lemma consumes them: a full
  `push_cast` destroys `((n : ℕ) : ZMod M)` heads and unfolds abbrevs into sums
  (atom mismatch). Rewrite one layer (`Nat.cast_mul`) or
  `rw [sub_le_iff_le_add]; exact_mod_cast h` instead of `zify at h`.
- **`rw [h]` rewrites ALL occurrences** including subterms: scope with
  `conv_lhs =>`, or order numeral rewrites last. `rw [← h]` with `h : -1 = 1`
  rewrites every `1` — use `linear_combination -h` for a one-occurrence sign
  flip.
- **`rw` auto-closes goals that become refl-true** (e.g. `1 + 4199 ≤ 4200` after
  a length rewrite — defeq numerals), so a trailing `norm_num` then errors "No
  goals". Expect trailing tactics to be sometimes unreached after `congr 1`/`rw`
  on defeq pow splits.
- **ℕ-subtraction defeq is quirky**: `p - (i+1) ≡ p - i - 1` is defeq (`rfl`
  works), but `0 + L = L` and `p - p = 0` are NOT for variables, and
  `2^m + 1 - 1` needs `Nat.add_sub_cancel` (explicit arguments on this pin).
- **Set-membership anonymous constructors** under a `⊆` application need the
  membership type annotated (`h (show p ∈ S from ⟨..⟩)`) or elaboration strands
  metavariables.
- **Tactics need their imports**: a file importing only `Collatz.Core` plus the
  common Data imports (`ZMod.Basic`, `List.Rotate`) has almost NO mathlib
  tactics — import
  `Mathlib.Tactic.{Linarith,LinearCombination,NormNum,Ring,FieldSimp}`
  explicitly as needed; "unknown tactic" means a missing import.
  `linear_combination` is the tool of choice for ℕ product identities: state the
  identity addition-only (no truncated subtraction), `zify`, then supply the
  mod-equation/Bezout combination as coefficients.

## Kernel-scale decide

`decide` is fine, sized right — and the size that is right depends on which
evaluator runs it. Finset-lcm values, small-machine verdicts, and short
`collatzT^[l]` orbits kernel-decide in milliseconds; the patterns below make far
larger inventories tractable. If a leg remains intractable, assess another
encoding, a sharper reduction, or a different use of the available effort. The
cost belongs to this evaluator and formulation, not to the mathematics itself;
the accumulator twin below illustrates a useful replacement. `native_decide` is
permitted in the accepted closure. Prefer kernel evaluation; use `native_decide`
where, in the author's judgment, it saves substantial time or effort — a
preference the card discloses, not a condition a grader applies. The universal
audit admits the axioms it mints as compiler axioms after re-evaluating each one
and records them in the manifest, and the claim card records `assumes: compiler`
with a clause naming what the evaluations decide and any kernel route set aside:
the proof is accepted with the compiler as a stated assumption, and the pass
that removes `native_decide` is owed only when a full problem is closed on it,
under [[compiler_trust]].

- **`decide +kernel` is the flag for big-data decides**: plain `by decide`
  pre-evaluates the Decidable instance in the ELABORATOR (maxRecDepth 512,
  heartbeat-limited whnf) and dies on 100+-item list literals, big-literal
  `Nat.decidableBallLT`, or exponents past the threshold; `+kernel` hands
  evaluation to the kernel — GMP-accelerated bignums, no depth or heartbeat
  limit. Comparisons of 10^90000-scale literals, several-thousand-cell Int
  ediv/emod tables, and multi-hundred-word witness tables all run in seconds
  there.

- **The kernel has no runtime limit, so quadratic definitions wall**: when a
  recursive def recomputes an O(n) subterm per constructor (e.g. a word cost
  re-folding `wordK v` at every letter), kernel evaluation is Θ(n²) PER CALL,
  and chunking the sweep does not save you — a thousand-rotation sweep can burn
  30+ minutes of kernel reduction without converging. The fix is the
  **accumulator twin**: define a one-pass twin carrying the recomputed quantity
  in its result (invariant `.2 = q ^ wordK w`, one-to-two GMP ops per letter),
  prove equivalence by structural induction
  (`simp [twin, ih, orig, pow_succ, mul_comm]` closes the letter cases), and
  decide through the twin. CRITICAL: bind the recursive result ONCE via
  `match wordCP q v, b with ...` — projecting `(wordCP q v).1` and `.2`
  separately duplicates the recursive call; match-binding lets the kernel's whnf
  cache share it and gives true linearity.

- **Split big decides across declarations**: even with a linear evaluator, one
  `decide +kernel` sweeping the whole inventory blows memory — the whnf cache
  grows superlinearly within a single kernel session (a full sweep dies at 6+ GB
  while eighth-size chunks run ~10 s each). A fresh kernel invocation per
  declaration means a bounded cache. Assemble with a spec lemma
  `∀ m, lo ≤ m → m < lo + n → P m` per chunk fact, a `by_cases (r % N < bound)`
  ladder, and omega.

- **The elaborator also evaluates during instance SYNTHESIS**:
  `∀ n < 17045, ...` can blow heartbeats before any decide runs. If the
  bounded-∀ is pure Presburger (ground moduli, literal bounds), skip decide
  entirely — `intro`s + `omega` is instant.

- **Never index into big list literals inside a decide**: `l.getD i`-style walks
  are quadratic in the elaborator and can blow 8M heartbeats at 4+ GB. Write an
  O(1)-per-step FOLD checker carrying the rotating/rest list in its state,
  decide the fold, and prove one spec lemma bridging fold-acceptance to the
  indexed statement (induction generalizing the offset; write match arms on the
  rest list, never `if r.isEmpty`, so `rfl` closes the arms).

- **Factor big powers in kernel certificates**: `(qd^64)^p * (qn^64)^(39-p)`
  keeps kernel pow exponents small; 10^4-digit-integer Finset-sum certificates
  then run ~1.5 s each.

- `set_option exponentiation.threshold 30000` at file top when `norm_num` must
  touch `3^306`-scale literals (the default 256 blocks them).

- **Heartbeats are cumulative PER DECLARATION**: several individually-fine
  expensive tactics tip a later trivial one over the limit with a MISLEADING
  error position. Split expensive legs into standalone lemmas (fresh budget
  each, isolates the pig); where several kernel decides must share one
  declaration, raise `set_option maxRecDepth 8192` + `maxHeartbeats 4000000` on
  it.

- `set_option ... in` goes BEFORE the docstring, never between docstring and
  declaration ("unexpected token 'set_option'").

- **Plain `def` Props don't synthesize Decidable**: use `abbrev`, or provide
  `instance : Decidable ... := inferInstanceAs _`. Data-carrying defs need
  nothing.

## Statement fidelity and data discipline

Audit-friendly statement shapes, and the discipline that keeps the literals
inside them honest.

- **Open-endpoint sup bounds** state `BddAbove S` as an EXPLICIT hypothesis —
  junk-sSup makes the unconditional form false, and the hypothesis IS the prose
  statement's openness. Two-sided certified brackets need nonempty + bounded
  proved, then state unconditionally.
- **Fidelity-kept unused hypotheses** bind as `_hodd : Odd q` — the binder stays
  in the signature for the statement audit while the underscore silences the
  unused-variable linter.
- **Hypothesis-only implicit arguments** (witness tables, bounds) can never be
  inferred from the goal: pass them explicitly (`(tbl := ...)`, `(B := 14)`) or
  decide elaborates against a metavariable.
- **Type EVERY binder in multi-binder existentials**: `∃ (x : ℤ) (e : ℕ), P` —
  untyped-before-typed fails to parse.
- **Enumerator-with-spec beats Fintype decide**: a structural generator `List`
  plus a membership spec lemma keeps kernel work linear in the actual inventory
  instead of the function space.
- **Generate large literals directly from their source**: copying a long word or
  integer by hand introduces avoidable transcription errors. Preserve the
  generating inputs and the property the kernel checks.
- **Precheck expensive numerical certificates when useful**: a small exact
  integer/`Fraction` computation using [[tools|tools]] can catch a bad constant
  before costly elaboration. A useful precheck would reject an identified wrong
  input. It is not necessary to duplicate every kernel inequality in Python or
  to build a precheck before trying a proof in Lean.
- **Process that works**: write the full file with all statements, compile once,
  fix the clustered mechanical errors (def-unfold, Fin literals, omega
  nonlinearity, pin renames); factor analytic cores into small `have`s with
  explicit positivity facts — those compile essentially first-try.
- **The plain `statement.sha256` is BLIND inside named parts**: it fingerprints
  `ppExpr` of the `statement` body without delta-unfolding, so for the
  named-parts shape (`statement := partA ∧ partB ∧ ...`) the digest renders only
  the part names and is invariant under ANY edit inside a part — a part-body
  edit ships a byte-identical `statement.sha256`. The `statement.sha256Unfolded`
  field closes this class: it delta-unfolds every constant in the claim's own
  `Collatz.L<id>` namespace before digesting (the `deltaExpand` step of
  `lean/Audit/Main.lean`). Never cite `statement.sha256` as statement-fidelity
  evidence for a named-parts claim; the Fidelity pins and hand-transcription
  probes remain the actual defense.
- **Statement digests and the bare shared namespace.** Constants in the bare
  `Collatz` namespace (shared coordinates, connector decls) are tracked by
  neither statement digest: `sha256Unfolded` unfolds the claim's own namespace
  only, so mutating a shared definition leaves both statement digests
  byte-identical. The row's `surface` fingerprint closes that gap by digesting
  the statement's whole definitional closure within the corpus, each
  bare-`Collatz` constant the statement reaches included, with the Mathlib
  boundary recorded by name and type, so that a change inside any reached
  definition moves the row and `audit --check` fails the gate until the manifest
  is re-emitted (re-grading after a change in meaning is a separate obligation
  the check does not enforce); `scripts/claim_carry_forward.py` reports the same
  comparison between two trees without Lean, in two legs when the bound tree's
  row predates the surface field ([[verification]] "Exact subjects and durable
  evidence", the carry-forward rule). A fresh build plus `audit --check`
  verifies the present tree; the digests concern change detection, not a
  substitute for that verification. The validated-tree receipt is a gate
  convenience and never an acceptance record; a tier-2 warrant is bound to the
  Lean tree that its dated non-author clean gate checked and carries forward
  over later changes to the Lean build inputs while the ordinary gate passes and
  the claim's statement is unchanged in meaning (`docs/verification.md`).
- **Temporal-custody hazards in staged correspondence prose** — the corpus
  timelessness law applied to statement-correspondence and verification packs,
  as a manual review checklist of four classes: `mutable_generated_digest` (a
  digest attached to a regenerating view — cite sources by path and date; cite
  generated views by name, never through a digest); `stale_negative` (an absence
  assertion without an authoring-time frame); `generated_line_anchor` (a
  generated view cited by line number); and
  `unretitled_procedure`/`mutable_expected_count` (an executed procedure or an
  absolute expected total still written as a live instruction). A hit is a
  review candidate, not a verdict — prose semantics still need a human.

## Collatz-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

- **Module names.** Claim modules are `Collatz.<Area>.<Claim>.<Leaf>`, so a
  targeted build reads `lake build Collatz.<Area>.<Claim>.<Leaf>`. The reference
  linter is `collatz reflint`.

- **Accepted closure.** Kernel evaluation and compiled evaluation are both
  permissible under the axiom policy; the accepted closure is `lean/Collatz/`,
  and a proof that uses `native_decide` records `assumes: compiler` on its card
  under [[compiler_trust]]. Here the Lean gate reads the sources before the
  build, with Lean's own parser, and refuses an `example`, which leaves no
  declaration for the audit or the kernel replay to check. So a Fidelity pin
  that the kernel checks is a named theorem, `private theorem pin_<n>` where
  nothing better names it (a `private def` when its type is data and not a
  proposition), and a pin that needs compiled evaluation is a `#guard`. The same
  pass refuses any command, option or attribute that is not on its list, and
  each listed form through which a proof or a term runs code written in the
  file, such as `run_tac`, a tactic setting given as a term (`(config := …)`),
  and `unsafe`. `lean/README.md` "Before the build" gives the lists and says
  what a new entry needs.

- **`open` inside a namespace.** Inside `namespace A`, Lean takes `open B` as
  `A.B` once the corpus declares any name under `A.B`, such as a lemma named
  `B.foo` stated inside `namespace A`, and as the library's `B` only otherwise.
  The gate reads the sources before a build and cannot tell which the compiler
  will take, so it refuses that `open` whenever the corpus declares such a name.
  Write `open _root_.B` for the library's namespace.

- **What a source may hold.** The gate refuses by kind, so it also refuses some
  things an author writes in good faith. What to write instead:

  - `notation`, `local notation`, `macro`, `syntax`, `elab`: for a term, a `def`
    or an `abbrev` for the thing, and its name where the notation stood; for a
    tactic, its tactics written out where it was used. The corpus declares no
    syntax, so that every file parses as the libraries alone make it parse.
  - `#print`, `#check`, `#synth`, `#eval`, `#guard_msgs`, `#exit`, `run_cmd`,
    `initialize`: remove them before committing. They check nothing that the
    gate keeps, and the last two run code as the file is compiled.
    `#print axioms` and `#guard` are allowed.
  - `@[reducible] def`: an `abbrev`.
  - `irreducible_def`: a `def` marked `@[irreducible]`, and its unfolding lemma
    stated by hand where a proof needs it.
  - `@[simps]`: the projection lemmas it would make, each stated as a
    `@[simp] theorem`.
  - `@[to_additive]`: the additive statement written out, with its own proof.
  - a tactic setting given as a term, such as `simp (maxSteps := n)`: the
    `+name` or `-name` form where the setting is a switch.
  - `example`: a named theorem, as "Accepted closure" says.
  - a syntax quotation, `` `(…) ``: the term itself. The corpus holds no
    metaprogramming, and a quotation that names a parser would have the compiler
    run it.
  - an erased attribute, `attribute [-simp] name`: leave the attribute where it
    is and leave the lemma out at the call, `simp [-name]`, or name what the
    call may use, `simp only […]`.
  - `mutual`, and any kind not named here: there is nothing to write in its
    place. It needs a change to a list, as the next paragraph says.

  A kind that the corpus comes to need goes on its list by a change to
  `lean/Audit/Sources.lean` with a fixture beside it; `lean/README.md` "Before
  the build" says what the lists are for.

- **Accumulator twin, in-tree shape.**
  `Collatz/Wall/L261_CfLadderFloors/Cells.lean` holds `wordCP`, `wordCP_spec`,
  and `chkRot1054`.

- **Bare-namespace constants.** The shared map `collatzT` is a constant of the
  bare `Collatz` namespace, of the kind the statement digests leave untracked
  and the `surface` digest covers.

- **Bare-namespace promotion is a dedicated refactor.** Claim folders declare
  shared vocabulary in the bare `Collatz` namespace — for example L325's
  `TOrbitDiverges_iterate` and `oddSteps_succ` in its `TameWindow.lean` leaf —
  and such names are promoted into `Collatz/Core` only in a dedicated core
  refactor, never as a side edit: Core is frozen (`Collatz/Core.lean`), and
  bare-namespace definitions that a claim statement reaches sit in the
  statement's `surface` digest, which the statement digests alone leave
  untracked.
