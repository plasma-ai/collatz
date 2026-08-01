# L325 stage-1 statement correspondence

This note compares the scratch candidate with the live `| L325 |` ledger row
and `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`.
It is a **stage-1 core only**: this note covers clauses (a)--(c); clause
(e), rendered at the CONVERGE seat as `TameWindow.lean`, is covered by the
companion note `clause_e_correspondence.md` beside this one. At authoring time
there was no `Collatz.L325` claim surface; these stage-1 modules have a
claim-count delta of zero.

## Shared setup

- Filed `T` is exactly resident `Collatz.collatzT` (`Core/Maps.lean`).
- Positivity is `1 ≤ n`.  The extracted values are
  `oddPointNat n j = syracuse^[j] (oddPart n)`.  Resident
  `oddPointTime_orbit` and the odd-time bijection in
  `OddPointExtraction.lean` identify these with the successive odd values of
  the actual positive `T`-orbit.
- `Coordinates.lean` defines
  `divcloseExponent`, `divcloseR`, `divcloseP`, and `divcloseY` as the filed
  \(e_p,R_p,P_p,y_p\), with the same ranges `j < p` and real coercions.

## Clause (a)

- `divclose_unbounded_iff_tendsto` is the ledger's unbounded iff
  \(x_k\to\infty\), with convergence rendered as `TOrbitDiverges n`, i.e.
  `Tendsto (fun k => collatzT^[k] n) atTop atTop`.
- `divcloseTOrbitEventuallyPeriodic` exposes exactly an initial index and a
  strictly positive period.  `divclose_injective_of_not_eventually_periodic`
  proves the filed pairwise-distinct conclusion for all shortcut-clock
  values.

## Clause (b)

- `oddPoint_mod_three_exact_of_pos` has the filed quantifiers and indexing:
  for `1 ≤ j`, the cast of \(x_j\) to `ZMod 3` equals
  \((-1)^{v_{j-1}}\).  `oddPoint_mod_three_exact` is its zero-based step
  form.
- `oddPoint_dvd_three_only_at_zero` is the at-most-first consequence.
  `oddPoint_positive_window_not_dvd_three` is the half-open forward-window
  form with lower endpoint at least one.
- **Sign-site:** casting `2^v x_{j+1}=3x_j+1` to `ZMod 3` kills `3x_j` and
  leaves the affine `+1`; it is this surviving `1` that yields the residue
  law.

## Clause (c)

- The filed hypothesis “positive orbit with pairwise distinct odd points” is
  exactly `hn : 1 ≤ n` plus
  `hinj : Function.Injective (oddPointNat n)` in
  `divclose_five_way_equivalent`.  The separate theorem
  `divclose_five_way_equivalent_of_diverges` discharges `hinj` from resident
  `oddPointNat_injective`, matching the parenthetical “in particular any
  divergent orbit.”
- Conditions (1), (4), and (5) are literal `Summable` predicates for the
  nonnegative real terms \(x_j^{-1}\), \(R_j^{-1}\), and \(V_j/2^j\).
- Conditions (2) and (3) are common finite upper bounds for the partial
  sequences.  This is the filed meaning of \(P_\infty<\infty\) and
  \(y_\infty<\infty\): `divcloseP_strictMono` and
  `divcloseY_strictMono` prove both sequences strictly increasing, so their
  finite limits are equivalent to boundedness.
  `divcloseProductFinite_iff_exists_tendsto` and
  `divcloseYFinite_iff_exists_tendsto` certify those two equivalences in the
  kernel rather than leaving the monotone-convergence bridge implicit.
- `divclose_mem_block_iff` proves that the canonical `Nat.log 2` fiber is
  exactly \([2^j,2^{j+1})\).  `divcloseOccupancy` is `Nat.card` of that
  fiber, and `divcloseBlockSet_finite` proves finiteness from `hinj`; hence it
  is precisely the filed count \(V_j\), not an infinite-cardinality
  convention.  `divcloseOccupancy` itself is total: off the distinctness
  hypothesis, `Nat.card` of an infinite block reads `0`.  Every theorem
  consuming it carries `hinj`; the hypothesis is load-bearing, and `n = 1`
  witnesses that dropping it makes `(1)↔(5)` false (runnable witness:
  control NC5 in `CvControls139b.lean`).
- `divclose_finite_log_bounds` states exactly
  \[
    3\log P_p\le \sum_{j<p}x_j^{-1}
      \le (18/5)\log P_p.
    \]
  The proof exposes the filed named estimate
  `divclose_sub_sq_half_ge_five_sixths` and the standard lower logarithmic
  bracket `divclose_sub_sq_half_le_log_one_add`.
- `divcloseY_eq_initial_mul_P` is exactly \(y_p=x_0P_p\).
  `divclose_sum_inv_R` is exactly
  \(\sum_{j<p}R_j^{-1}=3(y_p-x_0)\).
- `divclose_dyadic_tsum_bracket` is exactly
  \[
    \sum_j V_j2^{-(j+1)} < \sum_p x_p^{-1}
      \le \sum_j V_j2^{-j}.
    \]
  Strictness is certified at the occupied block containing `p = 0`, rather
  than inferred from a potentially empty block.  Its real-`tsum` statement
  carries condition (1), the convergent case in which a strict real-valued
  global inequality is meaningful; the unconditional ingredients used for
  `(1)↔(5)` are the per-block comparisons and `summable_partition`.  (An
  `ENNReal`-valued `tsum` rendering would carry the filed bracket
  unconditionally, at the cost of coercions throughout; the ℝ-valued
  conditional form is deliberate — the other four conditions are `Summable`
  predicates.)
- `divclose_five_way_equivalent` displays the five filed conditions as the
  four adjacent equivalences `(1)↔(2)`, `(2)↔(3)`, `(3)↔(4)`, `(4)↔(5)`.

## Deliberate variance and non-claims

- The source proof describes the lower logarithmic bracket via an
  alternating-series remainder.  The candidate proves the identical bracket
  from Mathlib's sharper rational bound
  `2*t/(t+2) ≤ log (1+t)`, and then uses the filed
  `t - t^2/2 ≥ (5/6)t` estimate.  No constant or hypothesis changes.
- Clause (e), the `W`-tame DIV-CLOSE implication, is rendered separately
  (`TameWindow.lean`; see `clause_e_correspondence.md`).  Nothing here claims
  the full L325 row or a kernel triple.
