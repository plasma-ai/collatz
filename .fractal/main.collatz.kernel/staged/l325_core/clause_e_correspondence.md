# L325 clause (e) statement correspondence (stage-1 core)

Tier 0 (author-recorded). This note is a DRAFT staged by the CONVERGE seat
for the seat that holds the filing pen; it is not a tier claim and asserts no
verification tier. It supplements the clause (a)–(c) correspondence with the
clause-(e) module, so that the stage-1 core covers every clause the filed
L325 row states.

Compared against the statement block of
`math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`, read
live, which matches the `| L325 |` row of `math/lemmas.md`. At authoring time
there was no `Collatz.L325` claim surface; these stage-1 modules have a
claim-count delta of zero.

## Shared setup (inherited from the clause (a)–(c) note)

- Filed `T` is resident `Collatz.collatzT`. Positivity is `1 ≤ n`.
- The odd points `x_0, x_1, …` are `oddPointNat n j = syracuse^[j] (oddPart n)`.
  That these are the SUCCESSIVE odd values of the actual positive `T`-orbit is
  certified by the resident enumeration: `oddPointTime_orbit`,
  `oddPointTime_is_odd`, `oddPointTime_strictMono`, `oddPointTime_injective`
  and `oddPointTime_surjective`, packaged as the order-preserving bijection
  `oddPointTimeEquiv : ℕ ≃ OddTOrbitTime n`.

## The T-clock vocabulary the clause introduces

Filed clause (e) runs on the `T`-clock, not the odd-point clock.

| filed | declaration |
| --- | --- |
| `N = k − s_0` | the module's `N`, indexing steps from the base point `m = collatzT^[s_0] n` |
| `O_k = #odd steps in [s_0, k)` | resident `oddSteps m N = ∑ i ∈ range N, parityVec m i` |
| the homogeneous factor `3^{O_k}/2^N` | `tclockR m N` |
| the correction product on the `T`-clock | `tclockP m N`, one factor `1 + 1/(3 x_i)` per ODD step and `1` at an even step |
| `k` is `W`-tame iff `3^{O_k} ≤ 2^{N+W}` | `TClockTame m W N : Prop` |
| `P_inf` | `divclosePInf m = ⨆ p, divcloseP m p` |

## The clock dictionary

- `nextOddIndex_eq_oddSteps`: at any time `N`, the index of the first odd
  point at or after `N` equals the number of odd steps before `N`.
- `oddPointNat_oddSteps`: at an ODD time `N`, the orbit value IS the odd point
  at index `O_N`.
- `tclockP_eq_divcloseP`: `tclockP m N = divcloseP m (oddSteps m N)`. This is
  what makes the filed `P_inf` — an odd-point object — control a `T`-clock
  quantity, and it is the load-bearing step of the whole clause.

## The clause proper

- `tclock_orbit_eq` is the exact renormalization identity
  `x_N = x_0 · (3^{O_N}/2^N) · P^{clock}_N`.
  **Sign-site:** the affine `+1` enters as the odd-step factor
  `1 + 1/(3 x_N)`; erase it and the identity fails at `m = 1, N = 1`
  (`2 ≠ 3/2`).
- `tclockR_le_of_tame`: tameness gives `3^{O_N}/2^N ≤ 2^W`.
- `tame_value_le` / `tame_value_le_PInf` are the filed parenthetical, "tame
  values are … below `x_{s_0} 2^W P_inf`".
- `finite_tame_times_of_productFinite` is the filed conclusion at the base
  point: tame values are distinct positive integers under one fixed bound
  (distinctness from the resident
  `orbit_injective_of_tendsto_atTop_plain`), hence finitely many tame times.
- `DivCloseReciprocalFloor` is the filed hypothesis verbatim — the floor on
  EVERY divergent positive `T`-orbit — and `TOrbitDiverges_iterate` is what
  licenses applying it at the shifted base point.
- `divclose_finite_tame_times` is the filed implication in the filed shape:
  `{k | s₀ < k ∧ TClockTame (collatzT^[s₀] n) W (k − s₀)}.Finite`.
- `divclose_infinite_tame_forces_divergence` is the filed contrapositive with
  BOTH conjuncts: non-summable odd-point reciprocals AND non-summable dyadic
  occupancy, the second routed through clause (c)'s `(1) ⇔ (5)`.

## Disclosed variance and non-claims

- **Base-point core, filed-shape corollary.** The quantitative core is proved
  in `N` from the base point `m`; the filed `s_0 < k` shape is the corollary
  `divclose_finite_tame_times`. Both are present; neither is a weakening.
- **`below` rendered as `≤`.** The filed parenthetical says tame values lie
  "below `x_{s_0} 2^W P_inf`"; the module proves `≤`. `≤` is what the
  telescope yields and is what the finiteness argument consumes.
- **The hypothesis stays universally quantified.** Weakening
  `DivCloseReciprocalFloor` to the single orbit `n` would NOT support the
  filed conclusion at a general base `s_0`; the universal form is used
  exactly once, at the shifted base point.
- The contrapositive is stated at the base point, itself a divergent positive
  orbit.
- Nothing here claims the full L325 row, a kernel triple, or any tier.

## Runnable checks beside this draft

- Kernel: install the seven modules into a clean `git archive HEAD` clone,
  then `lake exe cache get`, `lake build`, `lake exe audit --emit`,
  `lake exe audit --check`. The invariant is a claim-count delta of zero.
- Axioms: `#print axioms` over the twelve public clause-(e) declarations;
  all read `[propext, Classical.choice, Quot.sound]`.
- Numeric: `cv_l325_clause_e.py` re-derives the renormalization identity, the
  clock dictionary and the tame bound in exact rational arithmetic on six
  bases; exit 0 with all lines reading HOLDS.
- Negative controls: `CvControls139e.lean` must BUILD — it derives `False`
  from each mutation rather than merely failing to elaborate.
