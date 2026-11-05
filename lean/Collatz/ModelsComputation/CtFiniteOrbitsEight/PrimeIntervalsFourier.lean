import Collatz.ModelsComputation.CtFiniteOrbitsEight.PrimeIntervalsLaplace
import Mathlib.Analysis.Fourier.RiemannLebesgueLemma
import Mathlib.MeasureTheory.Integral.Prod

/-!
# Prime intervals: the Fourier step of the Wiener–Ikehara argument

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface; one of the modules proving `PrimeIntervals` from Mathlib in
place of the source page's Dusart premise.

For a continuous compactly supported weight `φ` with Fourier transform
`kerK φ u = ∫ φ y e ^ (i y u) dy`, Fubini and the Laplace transform of
`chebE - 1` give, for `σ > 1`,
`∫_{t > 0} (chebE t - 1) e ^ (-(σ - 1) t) K (v - t) dt`
`= ∫ φ y e ^ (i y v) chebH (σ + i y) dy`.
Letting `σ → 1` (dominated convergence on both sides, the right using the
continuity of `chebH` on `re s ≥ 1`) removes the damping, and the
Riemann–Lebesgue lemma then sends the right side to `0` as `v → ∞`
(`tendsto_chebE_conv`).
-/

namespace Collatz.CtFiniteOrbits

open Real MeasureTheory Set Filter Complex
open scoped Topology

/-- The Fourier transform of a weight `φ`, with the kernel `e ^ (i y u)`. -/
noncomputable def kerK (φ : ℝ → ℝ) (u : ℝ) : ℂ := ∫ y, (φ y : ℂ) * cexp (y * u * I)

/-- The damped function whose Laplace transform is `chebH`. -/
noncomputable def chebD (σ t : ℝ) : ℂ := ((chebE t : ℂ) - 1) * cexp (-(σ - 1) * t)

theorem norm_chebE_sub_one_le (t : ℝ) : ‖(chebE t : ℂ) - 1‖ ≤ chebB + 1 :=
  (norm_sub_le _ _).trans (by
    rw [Complex.norm_real, Real.norm_eq_abs, norm_one]
    linarith [abs_chebE_le t])

theorem measurable_chebE_sub_one : Measurable fun t => (chebE t : ℂ) - 1 :=
  (Complex.measurable_ofReal.comp measurable_chebE).sub_const 1

theorem integrableOn_chebD {σ : ℝ} (hσ : 1 < σ) : IntegrableOn (chebD σ) (Ioi 0) := by
  have h := integrableOn_cexp (s := σ) (by simpa using hσ)
  refine Integrable.mono' (h.norm.const_mul (chebB + 1)) ?_ ?_
  · exact measurable_chebE_sub_one.aestronglyMeasurable.mul h.aestronglyMeasurable
  · refine Eventually.of_forall fun t => ?_
    rw [chebD, norm_mul]
    exact mul_le_mul_of_nonneg_right (norm_chebE_sub_one_le t) (norm_nonneg _)

theorem integrable_of_weight {φ : ℝ → ℝ} (hφ : Continuous φ)
    (hφc : HasCompactSupport φ) :
    Integrable fun y => (φ y : ℂ) :=
  (Complex.continuous_ofReal.comp hφ).integrable_of_hasCompactSupport (hφc.comp_left
    Complex.ofReal_zero)

/-- The damped spectral identity. -/
theorem damped_identity {φ : ℝ → ℝ} (hφ : Continuous φ) (hφc : HasCompactSupport φ)
    {σ : ℝ} (hσ : 1 < σ) (v : ℝ) :
    ∫ t in Ioi 0, chebD σ t * kerK φ (v - t) =
      ∫ y, (φ y : ℂ) * cexp (y * v * I) * chebH (σ + y * I) := by
  have hint : Integrable (Function.uncurry fun (t : ℝ) (y : ℝ) =>
      chebD σ t * ((φ y : ℂ) * cexp (y * ((v - t : ℝ) : ℂ) * I)))
        ((volume.restrict (Ioi 0)).prod volume) := by
    refine Integrable.mono'
      ((integrableOn_chebD hσ).norm.mul_prod (integrable_of_weight hφ hφc).norm) ?_ ?_
    · refine Measurable.aestronglyMeasurable ?_
      have h1 : Measurable fun p : ℝ × ℝ => (chebE p.1 : ℂ) - 1 :=
        measurable_chebE_sub_one.comp measurable_fst
      have h2 : Measurable fun p : ℝ × ℝ =>
          cexp (-(σ - 1) * p.1) * ((φ p.2 : ℂ) * cexp (p.2 * ((v - p.1 : ℝ) : ℂ) * I)) := by
        fun_prop
      convert h1.mul h2 using 1
      funext p
      simp only [Function.uncurry, chebD, Pi.mul_apply]
      ring
    · refine Eventually.of_forall fun p => ?_
      simp only [Function.uncurry, norm_mul]
      rw [← Complex.ofReal_mul, Complex.norm_exp_ofReal_mul_I, mul_one]
  simp_rw [kerK, ← integral_const_mul]
  rw [integral_integral_swap hint]
  refine integral_congr_ae (Eventually.of_forall fun y => ?_)
  simp only
  have hs : 1 < ((σ : ℂ) + y * I).re := by simpa using hσ
  rw [← laplace_chebH hs, ← integral_const_mul]
  refine setIntegral_congr_fun measurableSet_Ioi fun t _ => ?_
  simp only [chebD]
  push_cast
  have e : cexp (-(σ - 1) * t) * cexp (y * (v - t) * I) =
      cexp (y * v * I) * cexp (-((σ : ℂ) + y * I - 1) * t) := by
    rw [← Complex.exp_add, ← Complex.exp_add]
    ring_nf
  linear_combination ((chebE t : ℂ) - 1) * (φ y : ℂ) * e

theorem continuous_chebH_line {σ : ℝ} (hσ : 1 ≤ σ) :
    Continuous fun y : ℝ => chebH (σ + y * I) :=
  continuousOn_chebH.comp_continuous (by fun_prop) fun y => by simpa using hσ

/-- The right side of the damped identity converges as `σ → 1`. -/
theorem tendsto_spectral_side {φ : ℝ → ℝ} (hφ : Continuous φ) (hφc : HasCompactSupport φ)
    (v : ℝ) :
    Tendsto (fun σ : ℝ => ∫ y, (φ y : ℂ) * cexp (y * v * I) * chebH (σ + y * I))
      (𝓝[>] 1)
      (𝓝 (∫ y, (φ y : ℂ) * cexp (y * v * I) * chebH (1 + y * I))) := by
  set S := (fun p : ℝ × ℝ => (p.1 : ℂ) + p.2 * I) '' (Icc 1 2 ×ˢ tsupport φ) with hS
  have hSc : IsCompact S := (isCompact_Icc.prod hφc).image (by fun_prop)
  have hSH : ContinuousOn chebH S := by
    refine continuousOn_chebH.mono ?_
    rintro _ ⟨p, hp, rfl⟩
    simpa using hp.1.1
  obtain ⟨C, hC⟩ := hSc.exists_bound_of_continuousOn hSH
  refine tendsto_integral_filter_of_dominated_convergence (fun y => C * ‖(φ y : ℂ)‖)
    ?_ ?_ ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with σ hσ
    exact (((Complex.continuous_ofReal.comp hφ).mul (by fun_prop)).mul
      (continuous_chebH_line (le_of_lt hσ))).aestronglyMeasurable
  · filter_upwards [Ioc_mem_nhdsGT one_lt_two] with σ hσ
    refine Eventually.of_forall fun y => ?_
    rw [norm_mul, norm_mul, ← Complex.ofReal_mul, Complex.norm_exp_ofReal_mul_I, mul_one,
      mul_comm C]
    by_cases hy : y ∈ tsupport φ
    · exact mul_le_mul_of_nonneg_left (hC _ ⟨(σ, y), ⟨⟨hσ.1.le, hσ.2⟩, hy⟩, rfl⟩)
        (norm_nonneg _)
    · rw [image_eq_zero_of_notMem_tsupport hy, Complex.ofReal_zero, norm_zero, zero_mul, zero_mul]
  · exact (integrable_of_weight hφ hφc).norm.const_mul C
  · refine Eventually.of_forall fun y => Tendsto.const_mul _ ?_
    have h1 : ContinuousWithinAt (fun σ : ℝ => (σ : ℂ) + y * I) (Ioi 1) 1 := by
      fun_prop
    have h2 := ContinuousWithinAt.comp (g := chebH) (f := fun σ : ℝ => (σ : ℂ) + y * I)
      (t := {s : ℂ | 1 ≤ s.re}) (continuousOn_chebH _ (by simp)) h1
      (fun σ (hσ : σ ∈ Ioi 1) => by simpa using (mem_Ioi.mp hσ).le)
    have h3 := h2.tendsto
    simp only [Function.comp_def, Complex.ofReal_one] at h3
    exact h3

/-- The undamped spectral identity. -/
theorem undamped_identity {φ : ℝ → ℝ} (hφ : Continuous φ) (hφc : HasCompactSupport φ)
    (hK : Integrable (kerK φ)) (v : ℝ) :
    ∫ t in Ioi 0, ((chebE t : ℂ) - 1) * kerK φ (v - t) =
      ∫ y, (φ y : ℂ) * cexp (y * v * I) * chebH (1 + y * I) := by
  have hKv := hK.comp_sub_left v
  have hl : Tendsto (fun σ : ℝ => ∫ t in Ioi 0, chebD σ t * kerK φ (v - t)) (𝓝[>] 1)
      (𝓝 (∫ t in Ioi 0, ((chebE t : ℂ) - 1) * kerK φ (v - t))) := by
    refine tendsto_integral_filter_of_dominated_convergence
      (fun t => (chebB + 1) * ‖kerK φ (v - t)‖) ?_ ?_ ?_ ?_
    · refine Eventually.of_forall fun σ => ?_
      exact ((measurable_chebE_sub_one.mul (by fun_prop)).aestronglyMeasurable).mul
        hKv.aestronglyMeasurable.restrict
    · filter_upwards [self_mem_nhdsWithin] with σ hσ
      refine ae_restrict_of_forall_mem measurableSet_Ioi fun t ht => ?_
      rw [chebD, norm_mul, norm_mul]
      refine mul_le_mul_of_nonneg_right ?_ (norm_nonneg _)
      have he : ‖cexp (-(σ - 1) * t)‖ ≤ 1 := by
        rw [Complex.norm_exp]
        refine exp_le_one_iff.mpr ?_
        have h1 := mem_Ioi.mp hσ
        have h2 := mem_Ioi.mp ht
        simp only [neg_mul, neg_re, mul_re, sub_re, ofReal_re, one_re, sub_im, ofReal_im, one_im,
          sub_self, zero_mul, sub_zero, Left.neg_nonpos_iff]
        nlinarith
      calc ‖(chebE t : ℂ) - 1‖ * ‖cexp (-(σ - 1) * t)‖ ≤ (chebB + 1) * 1 :=
            mul_le_mul (norm_chebE_sub_one_le t) he (norm_nonneg _)
              (by linarith [chebB_pos])
        _ = chebB + 1 := mul_one _
    · exact (hKv.norm.const_mul _).integrableOn
    · refine Eventually.of_forall fun t => ?_
      have h : Tendsto (fun σ : ℝ => cexp (-(σ - 1) * t)) (𝓝[>] 1)
          (𝓝 (cexp (-((1 : ℝ) - 1) * t))) :=
        ((by fun_prop : Continuous fun σ : ℝ => cexp (-(σ - 1) * t)).tendsto 1).mono_left
          nhdsWithin_le_nhds
      have h' := (h.const_mul ((chebE t : ℂ) - 1)).mul_const (kerK φ (v - t))
      simpa [chebD] using h'
  refine tendsto_nhds_unique (hl.congr' ?_) (tendsto_spectral_side hφ hφc v)
  filter_upwards [self_mem_nhdsWithin] with σ hσ
  exact damped_identity hφ hφc hσ v

/-- The Riemann–Lebesgue step: the convolution of `chebE - 1` with the kernel
tends to `0`. -/
theorem tendsto_chebE_conv {φ : ℝ → ℝ} (hφ : Continuous φ) (hφc : HasCompactSupport φ)
    (hK : Integrable (kerK φ)) :
    Tendsto (fun v => ∫ t in Ioi 0, ((chebE t : ℂ) - 1) * kerK φ (v - t)) atTop (𝓝 0) := by
  simp_rw [undamped_identity hφ hφc hK]
  have hRL := Real.tendsto_integral_exp_smul_cocompact
    (fun y : ℝ => (φ y : ℂ) * chebH (1 + y * I))
  have hw : Tendsto (fun v : ℝ => -(v / (2 * π))) atTop (cocompact ℝ) := by
    rw [cocompact_eq_atBot_atTop]
    exact (tendsto_neg_atTop_atBot.comp (tendsto_id.atTop_div_const (by positivity))).mono_right
      le_sup_left
  refine (hRL.comp hw).congr fun v => ?_
  simp only [Function.comp]
  refine integral_congr_ae (Eventually.of_forall fun y => ?_)
  simp only
  rw [Circle.smul_def, Real.fourierChar_apply, smul_eq_mul]
  have : (2 * π * -(y * -(v / (2 * π))) : ℝ) = y * v := by
    field_simp
  rw [this, Complex.ofReal_mul]
  ring

end Collatz.CtFiniteOrbits
