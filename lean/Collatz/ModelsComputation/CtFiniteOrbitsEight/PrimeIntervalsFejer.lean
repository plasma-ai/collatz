import Collatz.ModelsComputation.CtFiniteOrbitsEight.PrimeIntervalsFourier

/-!
# Prime intervals: the Fejér kernel

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface; one of the modules proving `PrimeIntervals` from Mathlib in
place of the source page's Dusart premise.

The triangle weight `triW l y = max 0 (1 - |y| / l)` has Fourier transform
`kerK (triW l) u = fejer l u = 2 (1 - cos (l u)) / (l u ^ 2)` (for `u ≠ 0`), a
nonnegative integrable kernel with `fejer l u = l * fejer 1 (l u)`. Its total
mass does not depend on `l`, and for large `l` almost all of it lies in any
fixed window `[-δ, δ]`; these are the kernels the Tauberian step uses.
-/

namespace Collatz.CtFiniteOrbits

open Real MeasureTheory Set Filter Complex
open scoped Topology

/-- The triangle weight of half-width `l`. -/
noncomputable def triW (l y : ℝ) : ℝ := max 0 (1 - |y| / l)

/-- The Fejér kernel, the Fourier transform of `triW l`. -/
noncomputable def fejer (l u : ℝ) : ℝ :=
  if u = 0 then l else 2 * (1 - Real.cos (l * u)) / (l * u ^ 2)

theorem continuous_triW (l : ℝ) : Continuous (triW l) :=
  continuous_const.max (continuous_const.sub (continuous_abs.div_const l))

theorem triW_eq_zero {l y : ℝ} (hl : 0 < l) (hy : y ∉ Ioo (-l) l) : triW l y = 0 := by
  have h : l ≤ |y| := by
    rw [mem_Ioo, not_and_or, not_lt, not_lt] at hy
    rcases hy with hy | hy
    · rw [abs_of_neg (by linarith)]; linarith
    · rw [abs_of_pos (by linarith)]; linarith
  have : 1 ≤ |y| / l := (one_le_div hl).mpr h
  exact max_eq_left (by linarith)

theorem hasCompactSupport_triW {l : ℝ} (hl : 0 < l) : HasCompactSupport (triW l) :=
  HasCompactSupport.intro isCompact_Icc fun _ hy =>
    triW_eq_zero hl fun h => hy (Ioo_subset_Icc_self h)

/-- The antiderivative of an affine function times an exponential. -/
theorem hasDerivAt_affine_exp (a b c : ℂ) (hc : c ≠ 0) (y : ℝ) :
    HasDerivAt (fun x : ℝ => ((a + b * x) / c - b / c ^ 2) * cexp (c * x))
      ((a + b * y) * cexp (c * y)) y := by
  have h1 : HasDerivAt (fun x : ℝ => (x : ℂ)) 1 y := by
    simpa using (hasDerivAt_id y).ofReal_comp
  have h2 := (((h1.const_mul b).const_add a).div_const c).sub_const (b / c ^ 2)
  have h3 := (h1.const_mul c).cexp
  convert h2.mul h3 using 1
  field_simp
  ring

theorem integral_affine_exp (a b c : ℂ) (hc : c ≠ 0) (x z : ℝ) :
    ∫ y in x..z, (a + b * y) * cexp (c * y) =
      ((a + b * z) / c - b / c ^ 2) * cexp (c * z) -
        ((a + b * x) / c - b / c ^ 2) * cexp (c * x) := by
  have h : Continuous fun y : ℝ => (a + b * y) * cexp (c * y) := by fun_prop
  exact intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun y _ => hasDerivAt_affine_exp a b c hc y) (h.intervalIntegrable x z)

/-- The Fourier transform of the triangle weight. -/
theorem kerK_triW {l u : ℝ} (hl : 0 < l) (hu : u ≠ 0) : kerK (triW l) u = fejer l u := by
  have hc : (u : ℂ) * I ≠ 0 := mul_ne_zero (by exact_mod_cast hu) I_ne_zero
  have hcont : Continuous fun y : ℝ => (triW l y : ℂ) * cexp (y * u * I) := by
    have := continuous_triW l
    fun_prop
  have hfull : kerK (triW l) u = ∫ y in (-l)..l, (triW l y : ℂ) * cexp (y * u * I) := by
    rw [intervalIntegral.integral_of_le (by linarith), kerK]
    refine (setIntegral_eq_integral_of_forall_compl_eq_zero fun y hy => ?_).symm
    rw [triW_eq_zero hl fun h => hy (Ioo_subset_Ioc_self h), Complex.ofReal_zero, zero_mul]
  have hleft : ∫ y in (-l)..0, (triW l y : ℂ) * cexp (y * u * I) =
      ∫ y in (-l)..0, (1 + (1 / l : ℂ) * y) * cexp ((u * I) * y) := by
    refine intervalIntegral.integral_congr fun y hy => ?_
    rw [uIcc_of_le (by linarith)] at hy
    have : triW l y = 1 + 1 / l * y := by
      rw [triW, abs_of_nonpos hy.2, max_eq_right]
      · ring
      · have : -y / l ≤ 1 := (div_le_one hl).mpr (by linarith [hy.1])
        linarith
    simp only [this]
    push_cast
    ring_nf
  have hright : ∫ y in (0 : ℝ)..l, (triW l y : ℂ) * cexp (y * u * I) =
      ∫ y in (0 : ℝ)..l, (1 + (-1 / l : ℂ) * y) * cexp ((u * I) * y) := by
    refine intervalIntegral.integral_congr fun y hy => ?_
    rw [uIcc_of_le hl.le] at hy
    have : triW l y = 1 + -1 / l * y := by
      rw [triW, abs_of_nonneg hy.1, max_eq_right]
      · ring
      · have : y / l ≤ 1 := (div_le_one hl).mpr hy.2
        linarith
    simp only [this]
    push_cast
    ring_nf
  rw [hfull, ← intervalIntegral.integral_add_adjacent_intervals (b := 0)
    (hcont.intervalIntegrable _ _) (hcont.intervalIntegrable _ _), hleft, hright,
    integral_affine_exp _ _ _ hc, integral_affine_exp _ _ _ hc, fejer]
  simp only [hu, ↓reduceIte]
  have hl' : (l : ℂ) ≠ 0 := by exact_mod_cast hl.ne'
  have hu' : (u : ℂ) ≠ 0 := by exact_mod_cast hu
  have e1 : cexp (u * I * l) = cexp (((l * u : ℝ) : ℂ) * I) := by
    push_cast
    ring_nf
  have e2 : cexp (u * I * ((-l : ℝ) : ℂ)) = cexp (-((l * u : ℝ) : ℂ) * I) := by
    push_cast
    ring_nf
  rw [e1, e2]
  push_cast
  rw [Complex.cos]
  simp only [mul_zero, Complex.exp_zero]
  field_simp
  ring_nf
  rw [I_sq]
  ring

theorem fejer_nonneg {l : ℝ} (hl : 0 < l) (u : ℝ) : 0 ≤ fejer l u := by
  unfold fejer
  split_ifs with hu
  · exact hl.le
  · have := Real.cos_le_one (l * u)
    have : 0 < u ^ 2 := by positivity
    positivity

theorem fejer_le {l : ℝ} (hl : 0 < l) (u : ℝ) : fejer l u ≤ (l + 4 / l) / (1 + u ^ 2) := by
  rw [le_div_iff₀ (by positivity)]
  unfold fejer
  split_ifs with hu
  · subst hu
    have : 0 ≤ 4 / l := by positivity
    nlinarith
  · have hu2 : 0 < u ^ 2 := by positivity
    have h1 := Real.one_sub_sq_div_two_le_cos (x := l * u)
    have h2 := Real.neg_one_le_cos (l * u)
    rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    have : (l + 4 / l) * (l * u ^ 2) = l ^ 2 * u ^ 2 + 4 * u ^ 2 := by
      field_simp
    rw [this]
    nlinarith

theorem measurable_fejer (l : ℝ) : Measurable (fejer l) :=
  Measurable.ite (measurableSet_singleton 0) measurable_const (by fun_prop)

theorem integrable_fejer {l : ℝ} (hl : 0 < l) : Integrable (fejer l) := by
  refine Integrable.mono' (integrable_inv_one_add_sq.const_mul (l + 4 / l))
    (measurable_fejer l).aestronglyMeasurable (Eventually.of_forall fun u => ?_)
  rw [Real.norm_eq_abs, abs_of_nonneg (fejer_nonneg hl u), ← div_eq_mul_inv]
  exact fejer_le hl u

theorem kerK_triW_ae {l : ℝ} (hl : 0 < l) :
    (fun u => (fejer l u : ℂ)) =ᵐ[volume] kerK (triW l) := by
  have h : ∀ᵐ u ∂(volume : Measure ℝ), u ≠ 0 := by
    simp [ae_iff, measure_singleton]
  filter_upwards [h] with u hu
  exact (kerK_triW hl hu).symm

theorem integrable_kerK_triW {l : ℝ} (hl : 0 < l) : Integrable (kerK (triW l)) :=
  ((integrable_fejer hl).ofReal (𝕜 := ℂ)).congr (kerK_triW_ae hl)

/-- Scaling of the Fejér kernel. -/
theorem fejer_scale {l : ℝ} (hl : 0 < l) (u : ℝ) : fejer l u = l * fejer 1 (l * u) := by
  unfold fejer
  by_cases hu : u = 0
  · simp [hu]
  · have : l * u ≠ 0 := mul_ne_zero hl.ne' hu
    simp only [hu, this, ↓reduceIte, one_mul]
    field_simp

theorem integral_fejer {l : ℝ} (hl : 0 < l) : ∫ u, fejer l u = ∫ u, fejer 1 u := by
  simp_rw [fejer_scale hl]
  rw [integral_const_mul, Measure.integral_comp_mul_left, smul_eq_mul, abs_inv,
    abs_of_pos hl, ← mul_assoc, mul_inv_cancel₀ hl.ne', one_mul]

theorem intervalIntegral_fejer {l : ℝ} (hl : 0 < l) (δ : ℝ) :
    ∫ u in (-δ)..δ, fejer l u = ∫ u in (-(l * δ))..(l * δ), fejer 1 u := by
  simp_rw [fejer_scale hl]
  rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_comp_mul_left _ hl.ne',
    smul_eq_mul, ← mul_assoc, mul_inv_cancel₀ hl.ne', one_mul, mul_neg]

theorem integral_fejer_one_pos : 0 < ∫ u, fejer 1 u := by
  have hlow : ∀ u ∈ Icc (-1 : ℝ) 1, (1 / 2 : ℝ) ≤ fejer 1 u := by
    intro u hu
    unfold fejer
    split_ifs with h0
    · norm_num
    · have hu1 : |u| ≤ 1 := abs_le.mpr hu
      have hb := Real.cos_bound hu1
      rw [one_mul, one_mul]
      have hu2 : 0 < u ^ 2 := by positivity
      rw [le_div_iff₀ hu2]
      have h4 : |u| ^ 4 = u ^ 2 * u ^ 2 := by
        rw [show (4 : ℕ) = 2 * 2 from rfl, pow_mul, sq_abs]
        ring
      have hsq : u ^ 2 ≤ 1 := by nlinarith [abs_nonneg u, sq_abs u]
      have := (abs_le.mp hb).2
      rw [h4] at this
      nlinarith
  have hint := integrable_fejer one_pos
  calc (0 : ℝ) < ∫ u in (-1 : ℝ)..1, (1 / 2 : ℝ) := by norm_num
    _ ≤ ∫ u in (-1 : ℝ)..1, fejer 1 u :=
        intervalIntegral.integral_mono_on (by norm_num) intervalIntegrable_const
          hint.intervalIntegrable hlow
    _ = ∫ u in Ioc (-1 : ℝ) 1, fejer 1 u := intervalIntegral.integral_of_le (by norm_num)
    _ ≤ ∫ u, fejer 1 u :=
        setIntegral_le_integral hint (Eventually.of_forall (fejer_nonneg one_pos))

/-- For every window `[-δ, δ]` and every `η > 0`, some Fejér kernel has all but
a fraction `η` of its mass in the window. -/
theorem exists_fejer_concentrated {δ η : ℝ} (hδ : 0 < δ) (hη : 0 < η) :
    ∃ l, 0 < l ∧ (1 - η) * ∫ u, fejer 1 u ≤ ∫ u in (-(l * δ))..(l * δ), fejer 1 u := by
  have hlim := intervalIntegral_tendsto_integral (integrable_fejer one_pos)
    (tendsto_neg_atTop_atBot.comp (tendsto_id.atTop_mul_const hδ))
    (tendsto_id.atTop_mul_const hδ)
  have hc := integral_fejer_one_pos
  have hlt : (1 - η) * ∫ u, fejer 1 u < ∫ u, fejer 1 u := by nlinarith
  obtain ⟨l, hl⟩ :=
    ((hlim.eventually (eventually_gt_nhds hlt)).and (eventually_gt_atTop 0)).exists
  exact ⟨l, hl.2, hl.1.le⟩

end Collatz.CtFiniteOrbits
