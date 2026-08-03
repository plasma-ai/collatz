/-
The first four analytic conditions in the filed L325 five-way package.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.LogBounds
import Mathlib.Topology.Algebra.InfiniteSum.Real

namespace Collatz

open scoped BigOperators Topology

/-! ## The four exact condition predicates -/

/-- (1) The reciprocal odd-point series is summable. -/
def divcloseOddReciprocalSummable (n : ℕ) : Prop :=
  Summable (fun j => (oddPointValue n j)⁻¹)

/-- (2) `P_∞ < ∞`, rendered as a common finite upper bound for the monotone
finite correction products. -/
def divcloseProductFinite (n : ℕ) : Prop :=
  ∃ C : ℝ, ∀ p : ℕ, divcloseP n p ≤ C

/-- (3) `y_∞ < ∞`, rendered as a common finite upper bound for the
renormalized odd points. -/
def divcloseYFinite (n : ℕ) : Prop :=
  ∃ C : ℝ, ∀ p : ℕ, divcloseY n p ≤ C

/-- (4) The reciprocal homogeneous-factor series is summable. -/
def divcloseRReciprocalSummable (n : ℕ) : Prop :=
  Summable (fun j => (divcloseR n j)⁻¹)

private theorem exists_upper_bound_of_tendsto {f : ℕ → ℝ} {L : ℝ}
    (hL : Filter.Tendsto f Filter.atTop (nhds L)) :
    ∃ C : ℝ, ∀ p : ℕ, f p ≤ C := by
  obtain ⟨R, hR0, hR⟩ := cauchySeq_bdd hL.cauchySeq
  refine ⟨f 0 + R, fun p => ?_⟩
  have hp := hR p 0
  rw [Real.dist_eq] at hp
  have hle : f p - f 0 ≤ |f p - f 0| := le_abs_self _
  linarith

/-- The bounded-partial-product rendering of `P_∞ < ∞` is equivalent to
existence of an ordinary finite real limit. -/
theorem divcloseProductFinite_iff_exists_tendsto {n : ℕ} (hn : 1 ≤ n) :
    divcloseProductFinite n ↔
      ∃ L : ℝ, Filter.Tendsto (divcloseP n) Filter.atTop (nhds L) := by
  constructor
  · rintro ⟨C, hC⟩
    have hbdd : BddAbove (Set.range (divcloseP n)) :=
      ⟨C, fun _ hp => by rcases hp with ⟨p, rfl⟩; exact hC p⟩
    exact ⟨⨆ p, divcloseP n p,
      tendsto_atTop_ciSup (divcloseP_strictMono hn).monotone hbdd⟩
  · rintro ⟨L, hL⟩
    exact exists_upper_bound_of_tendsto hL

/-- The bounded-renormalized-coordinate rendering of `y_∞ < ∞` is
equivalent to existence of an ordinary finite real limit. -/
theorem divcloseYFinite_iff_exists_tendsto {n : ℕ} (hn : 1 ≤ n) :
    divcloseYFinite n ↔
      ∃ L : ℝ, Filter.Tendsto (divcloseY n) Filter.atTop (nhds L) := by
  constructor
  · rintro ⟨C, hC⟩
    have hbdd : BddAbove (Set.range (divcloseY n)) :=
      ⟨C, fun _ hp => by rcases hp with ⟨p, rfl⟩; exact hC p⟩
    exact ⟨⨆ p, divcloseY n p,
      tendsto_atTop_ciSup (divcloseY_strictMono hn).monotone hbdd⟩
  · rintro ⟨L, hL⟩
    exact exists_upper_bound_of_tendsto hL

private theorem odd_recip_nonneg {n : ℕ} (hn : 1 ≤ n) (j : ℕ) :
    0 ≤ (oddPointValue n j)⁻¹ :=
  inv_nonneg.mpr (oddPointValue_pos hn j).le

private theorem R_recip_nonneg (n j : ℕ) :
    0 ≤ (divcloseR n j)⁻¹ :=
  inv_nonneg.mpr (divcloseR_pos n j).le

/-! ## (1) iff (2) via the exact finite logarithmic comparison -/

theorem divclose_odd_reciprocal_iff_product_finite {n : ℕ} (hn : 1 ≤ n) :
    divcloseOddReciprocalSummable n ↔ divcloseProductFinite n := by
  constructor
  · intro hsum
    refine ⟨Real.exp ((∑' j, (oddPointValue n j)⁻¹) / 3), fun p => ?_⟩
    have hpartial :
        (∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹) ≤
          ∑' j, (oddPointValue n j)⁻¹ :=
      hsum.sum_le_tsum (Finset.range p) (fun j _ => odd_recip_nonneg hn j)
    have hlog := (divclose_finite_log_bounds hn p).1
    rw [← Real.exp_log (divcloseP_pos hn p)]
    apply Real.exp_le_exp.mpr
    nlinarith
  · rintro ⟨C, hC⟩
    have hC1 : 1 ≤ C := by simpa using hC 0
    have hC0 : 0 < C := zero_lt_one.trans_le hC1
    apply summable_of_sum_range_le (odd_recip_nonneg hn)
    intro p
    have hlog : Real.log (divcloseP n p) ≤ Real.log C :=
      Real.log_le_log (divcloseP_pos hn p) (hC p)
    have hfinite := (divclose_finite_log_bounds hn p).2
    exact hfinite.trans (mul_le_mul_of_nonneg_left hlog (by norm_num))

/-! ## (2) iff (3) via `y_p = x_0 P_p` -/

theorem divclose_product_finite_iff_Y_finite {n : ℕ} (hn : 1 ≤ n) :
    divcloseProductFinite n ↔ divcloseYFinite n := by
  have hx0 : 0 < oddPointValue n 0 := oddPointValue_pos hn 0
  constructor
  · rintro ⟨C, hC⟩
    refine ⟨oddPointValue n 0 * C, fun p => ?_⟩
    rw [divcloseY_eq_initial_mul_P hn p]
    exact mul_le_mul_of_nonneg_left (hC p) hx0.le
  · rintro ⟨C, hC⟩
    refine ⟨C / oddPointValue n 0, fun p => ?_⟩
    apply (le_div_iff₀ hx0).2
    rw [mul_comm]
    rw [← divcloseY_eq_initial_mul_P hn p]
    exact hC p

/-! ## (3) iff (4) via the exact additive transfer identity -/

theorem divclose_Y_finite_iff_R_reciprocal {n : ℕ} (hn : 1 ≤ n) :
    divcloseYFinite n ↔ divcloseRReciprocalSummable n := by
  constructor
  · rintro ⟨C, hC⟩
    apply summable_of_sum_range_le (c := 3 * (C - oddPointValue n 0))
      (R_recip_nonneg n)
    intro p
    rw [divclose_sum_inv_R hn p]
    nlinarith [hC p]
  · intro hsum
    refine ⟨oddPointValue n 0 + (∑' j, (divcloseR n j)⁻¹) / 3,
      fun p => ?_⟩
    have hpartial :
        (∑ j ∈ Finset.range p, (divcloseR n j)⁻¹) ≤
          ∑' j, (divcloseR n j)⁻¹ :=
      hsum.sum_le_tsum (Finset.range p) (fun j _ => R_recip_nonneg n j)
    rw [divclose_sum_inv_R hn p] at hpartial
    nlinarith

/-- The adjacent-equivalence form of conditions (1)--(4). -/
theorem divclose_first_four_equivalent {n : ℕ} (hn : 1 ≤ n) :
    (divcloseOddReciprocalSummable n ↔ divcloseProductFinite n) ∧
      (divcloseProductFinite n ↔ divcloseYFinite n) ∧
      (divcloseYFinite n ↔ divcloseRReciprocalSummable n) :=
  ⟨divclose_odd_reciprocal_iff_product_finite hn,
    divclose_product_finite_iff_Y_finite hn,
    divclose_Y_finite_iff_R_reciprocal hn⟩

end Collatz
