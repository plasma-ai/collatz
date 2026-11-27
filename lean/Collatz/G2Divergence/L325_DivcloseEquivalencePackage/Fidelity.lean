/-
Collatz/G2Divergence/L325_DivcloseEquivalencePackage/Fidelity.lean
-- statement-correspondence pins for L325.

The whole-statement example was independently transcribed from the live L325
claim page and ledger row, not copied from `Statement.lean`.  Connector pins
below expose the map, clocks, five analytic conditions, occupancy convention,
and tame inequality separately so that drift behind a short name becomes a
type error here or a visible fingerprint change.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.Proof

/-! # Fidelity: L325, DIV-CLOSE equivalence package -/

namespace Collatz.L325

open scoped BigOperators Topology

/-! ## Map, orbit, and odd-point vocabulary -/

/-- MAP PIN: the filed map is the positive shortcut map. -/
private theorem pin_1 (n : ℕ) :
    collatzT n = if n % 2 = 0 then n / 2 else (3 * n + 1) / 2 := rfl

/-- DIVERGENCE PIN: `x_k → ∞` is convergence along every actual shortcut
time, not merely along the extracted odd clock. -/
private theorem pin_2 (n : ℕ) :
    TOrbitDiverges n ↔
      Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop :=
  Iff.rfl

/-- EVENTUAL-PERIODICITY PIN: the period is positive and begins after one
finite preperiod. -/
private theorem pin_3 (n : ℕ) :
    divcloseTOrbitEventuallyPeriodic n ↔
      ∃ a p : ℕ, 1 ≤ p ∧
        ∀ k : ℕ, collatzT^[a + k + p] n = collatzT^[a + k] n :=
  Iff.rfl

/-- ODD-POINT PIN: index zero is the odd part of the positive start and the
following points iterate the odd-to-odd Syracuse map. -/
private theorem pin_4 (n j : ℕ) : oddPointNat n j = syracuse^[j] (oddPart n) := rfl

/-- VALUATION PIN: `v_j` is the exact 2-adic valuation in the Syracuse
step. -/
private theorem pin_5 (n j : ℕ) :
    oddPointValuation n j = padicValNat 2 (3 * oddPointNat n j + 1) := rfl

/-! ## Renormalization and occupancy coordinates -/

private theorem pin_6 (n p : ℕ) :
    divcloseExponent n p =
      ∑ j ∈ Finset.range p, oddPointValuation n j := rfl

private theorem pin_7 (n p : ℕ) :
    divcloseR n p = (3 : ℝ) ^ p / (2 : ℝ) ^ divcloseExponent n p := rfl

private theorem pin_8 (n p : ℕ) :
    divcloseP n p =
      ∏ j ∈ Finset.range p, (1 + 1 / (3 * oddPointValue n j)) := rfl

private theorem pin_9 (n p : ℕ) :
    divcloseY n p = oddPointValue n p / divcloseR n p := rfl

/-- BLOCK PIN: the `Nat.log` carrier is exactly the filed half-open dyadic
block on every positive orbit. -/
private theorem pin_10 {n : ℕ} (hn : 1 ≤ n) (p j : ℕ) :
    p ∈ divcloseBlockSet n j ↔
      2 ^ j ≤ oddPointNat n p ∧ oddPointNat n p < 2 ^ (j + 1) :=
  divclose_mem_block_iff hn p j

/-- OCCUPANCY PIN: `V_j` is total `Nat.card`; finiteness and the filed
cardinality are obtained under odd-point injectivity. -/
private theorem pin_11 (n j : ℕ) :
    divcloseOccupancy n j = Nat.card (divcloseBlockSet n j) := rfl

private theorem pin_12 (n j : ℕ) :
    divcloseOccupancyWeight n j =
      (divcloseOccupancy n j : ℝ) / (2 : ℝ) ^ j := rfl

/-! ## The five analytic conditions -/

private theorem pin_13 (n : ℕ) :
    divcloseOddReciprocalSummable n ↔
      Summable (fun j => (oddPointValue n j)⁻¹) := Iff.rfl

private theorem pin_14 (n : ℕ) :
    divcloseProductFinite n ↔
      ∃ C : ℝ, ∀ p : ℕ, divcloseP n p ≤ C := Iff.rfl

private theorem pin_15 (n : ℕ) :
    divcloseYFinite n ↔
      ∃ C : ℝ, ∀ p : ℕ, divcloseY n p ≤ C := Iff.rfl

private theorem pin_16 (n : ℕ) :
    divcloseRReciprocalSummable n ↔
      Summable (fun j => (divcloseR n j)⁻¹) := Iff.rfl

private theorem pin_17 (n : ℕ) :
    divcloseOccupancySummable n ↔
      Summable (fun j =>
        (divcloseOccupancy n j : ℝ) / (2 : ℝ) ^ j) := by
  rfl

/-- LIMIT-RENDERING PINS: the bounded increasing partials used for conditions
(2) and (3) are equivalent to ordinary finite real limits. -/
private theorem pin_18 {n : ℕ} (hn : 1 ≤ n) :
    divcloseProductFinite n ↔
      ∃ L : ℝ, Filter.Tendsto (divcloseP n) Filter.atTop (nhds L) :=
  divcloseProductFinite_iff_exists_tendsto hn

private theorem pin_19 {n : ℕ} (hn : 1 ≤ n) :
    divcloseYFinite n ↔
      ∃ L : ℝ, Filter.Tendsto (divcloseY n) Filter.atTop (nhds L) :=
  divcloseYFinite_iff_exists_tendsto hn

/-! ## T-clock and sign-site vocabulary -/

private theorem pin_20 (m N : ℕ) :
    tclockR m N = (3 : ℝ) ^ oddSteps m N / (2 : ℝ) ^ N := rfl

/-- PRODUCT PIN: only odd actual steps contribute a correction factor. -/
private theorem pin_21 (m N : ℕ) :
    tclockP m N =
      ∏ i ∈ Finset.range N,
        (if collatzT^[i] m % 2 = 1 then
          1 + 1 / (3 * (collatzT^[i] m : ℝ)) else 1) := rfl

/-- TAME PIN: this is exactly `3^{O_N} ≤ 2^{N+W}`. -/
private theorem pin_22 (m W N : ℕ) :
    TClockTame m W N ↔ 3 ^ oddSteps m N ≤ 2 ^ (N + W) := Iff.rfl

/-- SIGN-SITE PIN: the positive affine `+1` is the correction factor at an
odd actual step in the exact T-clock identity. -/
private theorem pin_23 {m : ℕ} (hm : 1 ≤ m) (N : ℕ) :
    ((collatzT^[N] m : ℕ) : ℝ) =
      (m : ℝ) * ((3 : ℝ) ^ oddSteps m N / (2 : ℝ) ^ N) *
        (∏ i ∈ Finset.range N,
          (if collatzT^[i] m % 2 = 1 then
            1 + 1 / (3 * (collatzT^[i] m : ℝ)) else 1)) := by
  simpa [tclockR, tclockP] using tclock_orbit_eq hm N

/-! ## Whole-statement transcription -/

/-- WHOLE-STATEMENT PIN, transcribed from the live row.  Conditions (2) and
(3) are written out as bounded partials; condition (5) is the total occupancy
weight.  `TOrbitDiverges`, `DivCloseReciprocalFloor`, and `TClockTame` are
unfolded to their primitive clock formulas. -/
private theorem pin_24 :
    ((∀ n : ℕ, 1 ≤ n →
        ((∀ B : ℕ, ∃ k : ℕ, B < collatzT^[k] n) ↔
          Filter.Tendsto (fun k => collatzT^[k] n)
            Filter.atTop Filter.atTop)) ∧
      ∀ n : ℕ, 1 ≤ n →
        (¬ ∃ a p : ℕ, 1 ≤ p ∧
          ∀ k : ℕ, collatzT^[a + k + p] n = collatzT^[a + k] n) →
        Function.Injective (fun k : ℕ => collatzT^[k] n)) ∧
    (∀ n : ℕ, 1 ≤ n →
      (∀ j : ℕ, 1 ≤ j →
        ((oddPointNat n j : ℕ) : ZMod 3) =
          (-1 : ZMod 3) ^ oddPointValuation n (j - 1)) ∧
      (∀ j : ℕ, 3 ∣ oddPointNat n j → j = 0) ∧
      ∀ a b j : ℕ, 1 ≤ a → j ∈ Finset.Ico a b →
        ¬ 3 ∣ oddPointNat n j) ∧
    (∀ n : ℕ, 1 ≤ n → Function.Injective (oddPointNat n) →
      (((Summable (fun j => (oddPointValue n j)⁻¹)) ↔
          ∃ C : ℝ, ∀ p : ℕ, divcloseP n p ≤ C) ∧
        ((∃ C : ℝ, ∀ p : ℕ, divcloseP n p ≤ C) ↔
          ∃ C : ℝ, ∀ p : ℕ, divcloseY n p ≤ C) ∧
        ((∃ C : ℝ, ∀ p : ℕ, divcloseY n p ≤ C) ↔
          Summable (fun j => (divcloseR n j)⁻¹)) ∧
        ((Summable (fun j => (divcloseR n j)⁻¹)) ↔
          Summable (divcloseOccupancyWeight n))) ∧
      (∀ p : ℕ,
        3 * Real.log (divcloseP n p) ≤
            ∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹ ∧
          (∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹) ≤
            (18 / 5 : ℝ) * Real.log (divcloseP n p)) ∧
      (∀ p : ℕ,
        divcloseY n p = oddPointValue n 0 * divcloseP n p) ∧
      (∀ p : ℕ,
        (∑ j ∈ Finset.range p, (divcloseR n j)⁻¹) =
          3 * (divcloseY n p - oddPointValue n 0)) ∧
      ((Summable (fun j => (oddPointValue n j)⁻¹)) →
        (∑' j, (divcloseOccupancy n j : ℝ) /
            (2 : ℝ) ^ (j + 1)) <
            ∑' p, (oddPointValue n p)⁻¹ ∧
          (∑' p, (oddPointValue n p)⁻¹) ≤
            ∑' j, (divcloseOccupancy n j : ℝ) / (2 : ℝ) ^ j)) ∧
    (((∀ n : ℕ, 1 ≤ n →
          Filter.Tendsto (fun k => collatzT^[k] n)
            Filter.atTop Filter.atTop →
          Summable (fun j => (oddPointValue n j)⁻¹)) →
      ∀ n : ℕ, 1 ≤ n →
        Filter.Tendsto (fun k => collatzT^[k] n)
          Filter.atTop Filter.atTop → ∀ s₀ W : ℕ,
        {k : ℕ |
          s₀ < k ∧
            3 ^ oddSteps (collatzT^[s₀] n) (k - s₀) ≤
              2 ^ ((k - s₀) + W)}.Finite ∧
        Function.Injective
          (fun k : {k : ℕ //
              s₀ < k ∧
                3 ^ oddSteps (collatzT^[s₀] n) (k - s₀) ≤
                  2 ^ ((k - s₀) + W)} =>
            collatzT^[k.1] n) ∧
        ∀ k : ℕ,
          s₀ < k →
          3 ^ oddSteps (collatzT^[s₀] n) (k - s₀) ≤
            2 ^ ((k - s₀) + W) →
            1 ≤ collatzT^[k] n ∧
            ((collatzT^[k] n : ℕ) : ℝ) ≤
              ((collatzT^[s₀] n : ℕ) : ℝ) *
                (2 : ℝ) ^ W * divclosePInf (collatzT^[s₀] n)) ∧
      ∀ m : ℕ, 1 ≤ m →
        Filter.Tendsto (fun k => collatzT^[k] m)
          Filter.atTop Filter.atTop → ∀ W : ℕ,
        {N : ℕ |
          3 ^ oddSteps m N ≤ 2 ^ (N + W)}.Infinite →
          ¬ Summable (fun j => (oddPointValue m j)⁻¹) ∧
            ¬ Summable (divcloseOccupancyWeight m)) := by
  simpa [statement, partA, partB, partC, partE,
    TOrbitDiverges, divcloseTOrbitEventuallyPeriodic,
    DivCloseReciprocalFloor, TClockTame,
    divcloseOddReciprocalSummable, divcloseProductFinite,
    divcloseYFinite, divcloseRReciprocalSummable,
    divcloseOccupancySummable, divcloseOccupancyWeight] using claim

/-! ## Named parts, consequences, and boundaries -/

private theorem pin_25 : statement = (partA ∧ partB ∧ partC ∧ partE) := rfl
private theorem pin_26 : partA := claim.1
private theorem pin_27 : partB := claim.2.1
private theorem pin_28 : partC := claim.2.2.1
private theorem pin_29 : partE := claim.2.2.2

/-- DIVERGENT-ORBIT SPECIALIZATION: the parenthetical phrase in clause (c)
is individually available. -/
private theorem pin_30 {n : ℕ} (hn : 1 ≤ n) (hdiv : TOrbitDiverges n) :
    (divcloseOddReciprocalSummable n ↔ divcloseProductFinite n) ∧
      (divcloseProductFinite n ↔ divcloseYFinite n) ∧
      (divcloseYFinite n ↔ divcloseRReciprocalSummable n) ∧
      (divcloseRReciprocalSummable n ↔ divcloseOccupancySummable n) :=
  divclose_five_way_equivalent_of_diverges hn hdiv

/-- CONSTANT PIN: the filed elementary estimate keeps `5/6` on the full
closed interval `[0,1/3]`. -/
private theorem pin_31 {t : ℝ} (ht0 : 0 ≤ t) (ht : t ≤ 1 / 3) :
    (5 / 6 : ℝ) * t ≤ t - t ^ 2 / 2 :=
  divclose_sub_sq_half_ge_five_sixths ht0 ht

/-- CONSTANT PIN: the finite comparison keeps `3` and `18/5`. -/
private theorem pin_32 {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    3 * Real.log (divcloseP n p) ≤
        ∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹ ∧
      (∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹) ≤
        (18 / 5 : ℝ) * Real.log (divcloseP n p) :=
  divclose_finite_log_bounds hn p

/-- EXACT PRODUCT PIN: `y_p = x_0 P_p`. -/
private theorem pin_33 {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    divcloseY n p = oddPointValue n 0 * divcloseP n p :=
  divcloseY_eq_initial_mul_P hn p

/-- EXACT ADDITIVE PIN: `sum 1/R = 3(y_p-x_0)`. -/
private theorem pin_34 {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    (∑ j ∈ Finset.range p, (divcloseR n j)⁻¹) =
      3 * (divcloseY n p - oddPointValue n 0) :=
  divclose_sum_inv_R hn p

/-- DYADIC PIN: strict lower and weak upper brackets, under condition (1). -/
private theorem pin_35 {n : ℕ} (hn : 1 ≤ n)
    (hinj : Function.Injective (oddPointNat n))
    (hsum : divcloseOddReciprocalSummable n) :
    (∑' j, (divcloseOccupancy n j : ℝ) /
        (2 : ℝ) ^ (j + 1)) <
        ∑' p, (oddPointValue n p)⁻¹ ∧
      (∑' p, (oddPointValue n p)⁻¹) ≤
        ∑' j, divcloseOccupancyWeight n j :=
  divclose_dyadic_tsum_bracket hn hinj hsum

/-- SHIFTED TAME CONSEQUENCE: every filed base time is packaged. -/
private theorem pin_36 (hfloor : DivCloseReciprocalFloor)
    {n : ℕ} (hn : 1 ≤ n) (hdiv : TOrbitDiverges n) (s₀ W : ℕ) :
    {k : ℕ |
      s₀ < k ∧
        TClockTame (collatzT^[s₀] n) W (k - s₀)}.Finite :=
  (partE_proof.1 hfloor n hn hdiv s₀ W).1

/-- CONTRAPOSITIVE PIN: both the reciprocal and occupancy conditions fail. -/
private theorem pin_37 {m : ℕ} (hm : 1 ≤ m) (hdiv : TOrbitDiverges m) {W : ℕ}
    (hinf : {N : ℕ | TClockTame m W N}.Infinite) :
    ¬ divcloseOddReciprocalSummable m ∧
      ¬ divcloseOccupancySummable m :=
  partE_proof.2 m hm hdiv W hinf

/-! ## Base cases and vocabulary non-degeneracy

The examples below pin base values of the vocabulary only; none establishes
non-vacuity of the clause-(c) or clause-(e) hypotheses, and no example can:
exhibiting a positive orbit with pairwise distinct odd points, or a divergent
positive orbit, would refute the Collatz conjecture. The filed row carries the
same conditional character. -/

private theorem pin_38 : collatzT 1 = 2 ∧ collatzT 2 = 1 := by decide
private theorem pin_39 : oddPointNat 1 0 = 1 := by
  norm_num [oddPointNat, oddPart]
private theorem pin_40 : divcloseP 1 0 = 1 := by simp
private theorem pin_41 : divcloseY 1 0 = 1 := by
  norm_num [divcloseY, oddPointValue, oddPointNat, oddPart, divcloseR]
private theorem pin_42 : TClockTame 1 0 0 := by norm_num [TClockTame, oddSteps]

/-- PACKAGED-SURFACE PIN. -/
private theorem pin_43 : L325.statement := claim

#print axioms Collatz.L325.claim

end Collatz.L325
