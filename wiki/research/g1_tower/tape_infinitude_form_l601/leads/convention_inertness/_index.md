---
name: research/g1_tower/tape_infinitude_form_l601/leads/convention_inertness
desc: |
  The companion to pdfree_vacuity_stratum. The pd-free stratum is
  material but HARMLESS: no eventually-pd-free word is realized, so
  TIF*'s conclusion holds on the whole vacuity boundary, and the
  implication-form reading defines the SAME TIF* as the
  recurrence-presupposing one. Kernel-pinned in VacuityHarmless.lean,
  with by-products: the anchor rate ceiling, vacuity-boundary
  rigidity, and the run law / backward pd propagation (the
  word-coordinate form of L577's anchor-only-record ruling).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T00:00:00Z
updated: 2026-12-05T03:44:34Z
---

# research/g1_tower/tape_infinitude_form_l601/leads/convention_inertness

[[research/g1_tower/tape_infinitude_form_l601/leads/_index|..]]

[[research/g1_tower/tape_infinitude_form_l601/leads/convention_inertness/evidence/_index|evidence/]]: Exact-integer finite checks for convention inertness: pd recurrence on
real T-orbits, antitonicity of the potential 3d(k)-2k along pd
positions, the anchor supply bound from every pd anchor, pd-freeness of
the stratum's words, the run law d(k)=d(k+1)+1 at one-letters, and pd's
backward propagation through a run. Three mutations, all of which must
fail.

***

**Candidate proof awaiting adversarial audit, tier 0 (author-recorded).** No
non-author pass. Nothing here proves L527. The proofs are short compositions
of existing kernel rows — the value is that a load-bearing PROSE assurance on
L601's whole-statement surface becomes a kernel theorem stated on the exact
class it is about.

## What this closes

`pdfree_vacuity_stratum` shows the pd-free class inside `DivStar ∧ WordH1` is
material: it contains an injective copy of `{0,1}^ℕ`. That raises the question
the card's convention note addresses — *can the implication-form convention
move TIF\*'s truth value on that stratum?* The answer is no, as a kernel
theorem rather than a prose assurance; the convention note cites it.

## THEOREM (vacuity is harmless)

*Let `w` be a word with `∀ k ≥ K₀, ¬ WordIsPd w k` for some `K₀`. Then `w` is
not realized by any natural number, and `¬ HasFiniteBinarySupport (ν w)`.*

*Proof.* Suppose `Realizes n w`. L527's `exists_isPd_iterate_ge` gives a
`k ≥ K₀` with `IsPd (T^k n)`; `wordIsPd_iff_isPd` carries it to
`WordIsPd w k`, contradicting the hypothesis. For the second claim, if
`HasFiniteBinarySupport (ν w)` then `realized_of_hasFiniteBinarySupport`
produces a realizer, which the first claim forbids. ∎

Every dependency is a cited kernel row: `Collatz.L527.exists_isPd_iterate_ge`,
`Collatz.L601.wordIsPd_iff_isPd`,
`Collatz.L601.realized_of_hasFiniteBinarySupport`. Nothing is re-proved.

**Consequence on the stratum.** Every `w_b` of `pdfree_vacuity_stratum` is
unrealized and has `¬ HasFiniteBinarySupport (ν (w_b))`. So the same
continuum-sized family is simultaneously

- inside TIF\*'s hypothesis class (`DivStar ∧ WordH1`), and
- inside TIF\*'s conclusion, for free.

Materiality and harmlessness are not in tension: the stratum is large, and it
is exactly the part of the hypothesis class where TIF\* asserts nothing.

## THEOREM (the two readings are the same statement)

Write the recurrence-presupposing reading as

    WordH1Recurrent(w) : (∀ K, ∃ k ≥ K, WordIsPd w k) ∧ WordH1(w),

and `TIFStarRecurrent`, `TIFStarMinimalRecurrent` for TIF\* and its minimal
form posed with it. Then

    TIFStar ⟺ TIFStarRecurrent,
    TIFStarMinimal ⟺ TIFStarMinimalRecurrent,
    L527 ⟺ TIFStarRecurrent ⟺ TIFStarMinimalRecurrent.

*Proof.* Forward is hypothesis-strengthening. Backward: a word violating the
literal form has finite binary support, hence a realizer, hence recurrent pd
positions by the theorem above's first step — so it violates the recurrent
form too. ∎

This is the exact content of the `Statement.lean` header's assurance ("the
choice cannot change `TIFStar`'s truth"), which the header cites to this
file. The do-not-weaken warning on L527's shell is untouched: the TENDING
horn is preserved on both sides of every equivalence, and no unbounded form
appears anywhere.

## THEOREM (the anchor rate ceiling)

`WordIsPd w k` says exactly that the integer potential

    φ(m) = 3·runDepth(w, m) − 2m

attains its forward supremum at `k`. Two immediate consequences, stated in
the anchor-stream coordinates in which the `break_ledger_rate` door states
its demand law:

- **Antitonicity.** For pd `k₁ ≤ k₂` (only `k₁` need be pd),
  `φ(k₂) ≤ φ(k₁)`, i.e. `3d(k₂) + 2k₁ ≤ 3d(k₁) + 2k₂`.
- **Supply bound.** From a pd anchor `k₁` of depth `D`, any later position
  `k₂` of depth at least `V` satisfies `3V ≤ 3D + 2(k₂ − k₁)`. Reaching depth
  `V` costs at least `⌈3(V − D)/2⌉` steps.

Both are unconditional: no divergence, no realization, no H1. Under H1 the
supply bound is the statement that the anchor stream must spread at least
linearly in the depth threshold — the ceiling half of a rate law.

**Fence — what this is NOT.** This is the CEILING, and the ceiling alone is
already recorded as walled ground on `break_ledger_rate` (its fixed-look-ahead
ceiling wall record). Nothing here supplies the missing FLOOR, and nothing
here prices the saturation demand, which the same wall records as
digit-correlation or Lang-quality shaped and never L328-shaped. The value of
pinning the ceiling is that the door's demand law can be stated against a
kernel-certified ceiling instead of a prose one.

## THEOREM (the vacuity boundary is rigid)

*If `w` has no pd position at or beyond some `K₀`, it has none at all.*
Equivalently `(∃ K₀, ∀ k ≥ K₀, ¬ WordIsPd w k) ⟺ (∀ k, ¬ WordIsPd w k)`.

*Proof.* Suppose `WordIsPd w k` for some `k < K₀`. If `runDepth w k = ⊤` the
word has an all-ones tail from `k`, so every later position has depth `⊤` and
is pd outright; take `K₀` itself. Otherwise `runDepth w k = D` is finite, and
the ceiling above forces every `m ≥ k` to have finite depth with
`3d(m) + 2k ≤ 3D + 2m`, i.e. `φ(m) ≤ φ(k)`. So the ℕ-valued deficit
`φ(k) − φ(m)` is defined on the whole tail `m ≥ K₀`; minimize it. The
minimizer `m₀` satisfies `φ(m) ≤ φ(m₀)` for every `m ≥ m₀`, so `m₀` is pd and
`m₀ ≥ K₀`. ∎

The content is that a bounded-above set of integers attains its maximum. The
consequence is that the `∃ K₀` in `Fidelity.lean`'s boundary `example` adds
nothing: **the class on which `WordH1` is vacuous is exactly the pd-free
class**, and it is exactly the words whose run depths are all finite and
whose `φ_w` is unbounded above (a position of depth `⊤` is pd). That is a clean
characterization of the boundary the whole convention question is about.

## THEOREM (pd is an anchor-only record, in word coordinates)

L577 (tier 0, prose) rules on the orbit side that pd is an ANCHOR-ONLY record.
The tape-coordinate mechanism is the one-step **run law**

    w k = true  ⟹  runDepth(w, k) = runDepth(w, k+1) + 1

(the `⊤` case included: both sides are `⊤`), which makes `φ` drop by exactly 5
per step inside an odd run. Hence:

- **pd propagates backward through a run.** If `w k = true` and `k+1` is pd,
  then `k` is pd.
- **pd propagates back to the run start.** If `[r, r+t)` is all ones and `r+t`
  is pd, then `r` is pd.

Consequence: the anchor rate ceiling's supply bound may be read **along the
anchor stream** — every pd position lies in a block whose start is itself pd
— which is the coordinate in which the `break_ledger_rate` demand law must
be stated.

**Fence.** This is a word-coordinate companion to L577, *not* a kernel lift of
it. L577's kernel lift remains an open formalization target; nothing here
reproduces its block tiling, its initial-segment fence, or its hop autonomy,
and L577's row (tier 0) is neither consumed as a premise nor re-proved. The run
law and backward propagation are offered as reusable machinery for that lift.

## Sign-site

Lens declared INAPPLICABLE with reason, per `docs/approach_vetting.md`: this
is a localization-and-inertness result. It asserts no exclusion, prices no
completion pair, and consumes no transfer identity — the `+1` does not enter
because no instrument is priced against the enemy class. The odd-step `+1`
lives, as always, in `carry`; every statement here is invariant under it
because none of them touches the archimedean scale.

## Kernel pins

`lean/Collatz/G1Tower/L601_TapeInfinitudeForm/VacuityHarmless.lean`
(additive; imports `Minimal.lean` and `PdFreeStratum.lean` only; changes no
existing declaration):

    exists_wordIsPd_ge
    not_realizes_of_eventually_not_pd
    not_hasFiniteBinarySupport_of_eventually_not_pd
    not_hasFiniteBinarySupport_of_not_pd
    wB_not_hasFiniteBinarySupport
    wB_not_realizes
    WordH1Recurrent / TIFStarRecurrent / TIFStarMinimalRecurrent
    tifStar_iff_recurrent
    tifStarMinimal_iff_recurrent
    l527_iff_tifStarRecurrent
    l527_iff_tifStarMinimalRecurrent
    three_mul_runDepth_le_of_wordIsPd
    pd_potential_antitone
    anchor_supply_bound
    not_wordIsPd_of_eventually
    eventually_not_wordIsPd_iff
    runDepth_of_true
    wordIsPd_of_true_of_succ
    wordIsPd_of_run

All on `propext`, `Classical.choice`, `Quot.sound`; no `sorry`, no new axiom.

## Open

- The pd-recurrence transport is one-directional: a non-realized word may
  still have recurrent pd positions. The stratum result therefore narrows the
  enemy class but does not characterize it.
- `anchor_supply_bound` is a ceiling. The floor — the divergent-side rate law
  `break_ledger_rate` demands — is untouched.
- The reduction content of the first two theorems is SUBSUMED by the existing
  `tifStar_iff_canonical` (`Minimal.lean`), which localizes TIF\* to canonical
  realizer words outright — a strictly stronger narrowing. What is new here is
  pointwise and definitional: statements about *individual* words
  (`wB_not_realizes`, `not_hasFiniteBinarySupport_of_not_pd`) and about the
  *convention* (`tifStar_iff_recurrent`), neither of which the canonical
  localization gives. Read as enemy-class narrowing, this lead adds nothing;
  read as whole-statement fidelity, it supplies kernel forms of the convention
  surface that L601's owed non-author fidelity audit must read, and it
  establishes no fidelity by itself (L601's roadmap).
