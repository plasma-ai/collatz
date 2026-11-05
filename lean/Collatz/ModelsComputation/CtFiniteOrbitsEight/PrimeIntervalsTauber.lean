import Collatz.ModelsComputation.CtFiniteOrbitsEight.PrimeIntervalsFejer

/-!
# Prime intervals: the Tauberian step

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface; one of the modules proving `PrimeIntervals` from Mathlib in
place of the source page's Dusart premise.

The Fourier step gives, for each Fejér kernel `K = fejer l`,
`∫ chebE t K (v - t) dt → ∫ K` as `v → ∞`. Since `chebE t * e ^ t = ψ (e ^ t)`
is nondecreasing, `chebE` varies by at most a factor `e ^ (2 δ)` across a
window of width `2 δ`; a kernel with all but a fraction `η` of its mass in
`[-δ, δ]` then squeezes `chebE` to within `O(δ + η)` of `1`
(`tendsto_chebE`), which is `ψ x ~ x`.
-/

namespace Collatz.CtFiniteOrbits

open Real MeasureTheory Set Filter
open scoped Topology

/-- Within a window, `chebE` drops by at most the window's exponential. -/
theorem chebE_window_lower {a t d : ℝ} (h : a ≤ t) (ht : t ≤ a + d) :
    chebE a * exp (-d) ≤ chebE t := by
  have h1 := chebE_mul_exp_mono h
  have e : exp (-d) ≤ exp a * exp (-t) := by
    rw [← exp_add]
    exact exp_le_exp.mpr (by linarith)
  calc chebE a * exp (-d) ≤ chebE a * (exp a * exp (-t)) :=
        mul_le_mul_of_nonneg_left e (chebE_nonneg a)
    _ = chebE a * exp a * exp (-t) := by ring
    _ ≤ chebE t * exp t * exp (-t) := mul_le_mul_of_nonneg_right h1 (exp_pos _).le
    _ = chebE t := by rw [mul_assoc, ← exp_add, add_neg_cancel, exp_zero, mul_one]

/-- Within a window, `chebE` rises by at most the window's exponential. -/
theorem chebE_window_upper {t b d : ℝ} (h : t ≤ b) (ht : b - d ≤ t) :
    chebE t ≤ chebE b * exp d := by
  have h1 := chebE_mul_exp_mono h
  have e : exp b * exp (-t) ≤ exp d := by
    rw [← exp_add]
    exact exp_le_exp.mpr (by linarith)
  calc chebE t = chebE t * exp t * exp (-t) := by
        rw [mul_assoc, ← exp_add, add_neg_cancel, exp_zero, mul_one]
    _ ≤ chebE b * exp b * exp (-t) := mul_le_mul_of_nonneg_right h1 (exp_pos _).le
    _ = chebE b * (exp b * exp (-t)) := by ring
    _ ≤ chebE b * exp d := mul_le_mul_of_nonneg_left e (chebE_nonneg b)

section Kernel

variable {K : ℝ → ℝ}

theorem integral_window (K : ℝ → ℝ) (v δ : ℝ) (hδ : 0 ≤ δ) :
    ∫ t in Icc (v - δ) (v + δ), K (v - t) = ∫ u in (-δ)..δ, K u := by
  rw [integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le (by linarith),
    intervalIntegral.integral_comp_sub_left]
  congr 1 <;> ring

theorem integrable_conv (hK : Integrable K) (v : ℝ) :
    Integrable fun t => chebE t * K (v - t) :=
  (hK.comp_sub_left v).bdd_mul (c := chebB) measurable_chebE.aestronglyMeasurable
    (Eventually.of_forall fun t => by rw [Real.norm_eq_abs]; exact abs_chebE_le t)

theorem conv_lower (hK0 : ∀ u, 0 ≤ K u) (hK : Integrable K) (v : ℝ) {δ : ℝ}
    (hδ : 0 ≤ δ) :
    chebE (v - δ) * exp (-(2 * δ)) * ∫ u in (-δ)..δ, K u ≤ ∫ t, chebE t * K (v - t) := by
  have hKv := hK.comp_sub_left v
  rw [← integral_window K v δ hδ, ← integral_const_mul]
  refine (setIntegral_mono_on (hKv.const_mul _).integrableOn (integrable_conv hK v).integrableOn
    measurableSet_Icc fun t ht => ?_).trans
    (setIntegral_le_integral (integrable_conv hK v)
      (Eventually.of_forall fun t => mul_nonneg (chebE_nonneg t) (hK0 _)))
  exact mul_le_mul_of_nonneg_right (chebE_window_lower ht.1 (by linarith [ht.2])) (hK0 _)

theorem conv_upper (hK0 : ∀ u, 0 ≤ K u) (hK : Integrable K) (v : ℝ) {δ : ℝ}
    (hδ : 0 ≤ δ) :
    ∫ t, chebE t * K (v - t) ≤
      chebE (v + δ) * exp (2 * δ) * (∫ u in (-δ)..δ, K u) +
        chebB * ((∫ u, K u) - ∫ u in (-δ)..δ, K u) := by
  have hKv := hK.comp_sub_left v
  have hsplit := integral_add_compl (measurableSet_Icc (a := v - δ) (b := v + δ)) hKv
  rw [integral_sub_left_eq_self K volume v, integral_window K v δ hδ] at hsplit
  rw [← integral_add_compl (measurableSet_Icc (a := v - δ) (b := v + δ)) (integrable_conv hK v),
    ← hsplit, add_sub_cancel_left, ← integral_window K v δ hδ, ← integral_const_mul,
    ← integral_const_mul]
  refine add_le_add ?_ ?_
  · refine setIntegral_mono_on (integrable_conv hK v).integrableOn (hKv.const_mul _).integrableOn
      measurableSet_Icc fun t ht => ?_
    exact mul_le_mul_of_nonneg_right (chebE_window_upper ht.2 (by linarith [ht.1])) (hK0 _)
  · refine setIntegral_mono_on (integrable_conv hK v).integrableOn (hKv.const_mul _).integrableOn
      measurableSet_Icc.compl fun t _ => ?_
    exact mul_le_mul_of_nonneg_right (chebE_le t) (hK0 _)

/-- The mass of `K (v - ·)` on `t > 0` tends to the total mass. -/
theorem tendsto_integral_Ioi_sub (hK : Integrable K) :
    Tendsto (fun v => ∫ t in Ioi 0, K (v - t)) atTop (𝓝 (∫ u, K u)) := by
  have e : ∀ v, ∫ t in Ioi 0, K (v - t) = ∫ u, (Iio v).indicator K u := by
    intro v
    rw [← integral_indicator measurableSet_Ioi,
      ← integral_sub_left_eq_self (fun u => (Iio v).indicator K u) volume v]
    congr 1
    funext t
    by_cases ht : t ∈ Ioi 0
    · rw [indicator_of_mem ht, indicator_of_mem (by simpa using ht)]
    · rw [indicator_of_notMem ht, indicator_of_notMem (by simpa using ht)]
  simp_rw [e]
  refine tendsto_integral_filter_of_dominated_convergence (fun u => ‖K u‖)
    (Eventually.of_forall fun v => hK.aestronglyMeasurable.indicator measurableSet_Iio)
    (Eventually.of_forall fun v => Eventually.of_forall fun u => ?_) hK.norm
    (Eventually.of_forall fun u => ?_)
  · exact norm_indicator_le_norm_self _ _
  · refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_gt_atTop u] with v hv
    exact (indicator_of_mem (mem_Iio.mpr hv) K).symm

/-- A nonnegative integrable kernel whose undamped convolution against
`chebE - 1` tends to `0` makes the convolution against `chebE` tend to the
kernel's mass. -/
theorem tendsto_conv_of_tendsto_sub (hK : Integrable K)
    (h : Tendsto (fun v => ∫ t in Ioi 0, (chebE t - 1) * K (v - t)) atTop (𝓝 0)) :
    Tendsto (fun v => ∫ t, chebE t * K (v - t)) atTop (𝓝 (∫ u, K u)) := by
  have e : ∀ v, ∫ t, chebE t * K (v - t) =
      (∫ t in Ioi 0, (chebE t - 1) * K (v - t)) + ∫ t in Ioi 0, K (v - t) := by
    intro v
    simp_rw [sub_mul, one_mul]
    rw [integral_sub (integrable_conv hK v).integrableOn (hK.comp_sub_left v).integrableOn,
      sub_add_cancel]
    refine (setIntegral_eq_integral_of_forall_compl_eq_zero fun t ht => ?_).symm
    rw [chebE_eq_zero (not_lt.mp ht), zero_mul]
  simp_rw [e]
  simpa using h.add (tendsto_integral_Ioi_sub hK)

end Kernel

/-- The convolution of `chebE` with a Fejér kernel tends to the kernel's mass. -/
theorem tendsto_conv_fejer {l : ℝ} (hl : 0 < l) :
    Tendsto (fun v => ∫ t, chebE t * fejer l (v - t)) atTop (𝓝 (∫ u, fejer l u)) := by
  refine tendsto_conv_of_tendsto_sub (integrable_fejer hl) ?_
  have hC := tendsto_chebE_conv (continuous_triW l) (hasCompactSupport_triW hl)
    (integrable_kerK_triW hl)
  have e : ∀ v, ∫ t in Ioi 0, ((chebE t : ℂ) - 1) * kerK (triW l) (v - t) =
      ((∫ t in Ioi 0, (chebE t - 1) * fejer l (v - t) : ℝ) : ℂ) := by
    intro v
    rw [← integral_complex_ofReal]
    refine integral_congr_ae (ae_restrict_of_ae ?_)
    have h : ∀ᵐ t ∂(volume : Measure ℝ), t ≠ v := by
      simp [ae_iff, measure_singleton]
    filter_upwards [h] with t ht
    rw [kerK_triW hl (sub_ne_zero.mpr (Ne.symm ht))]
    push_cast
    rfl
  simp_rw [e] at hC
  have h := (Complex.continuous_re.tendsto 0).comp hC
  rw [Complex.zero_re] at h
  exact h.congr fun v => by simp

/-- **`ψ x ~ x`** on the logarithmic scale: `ψ (e ^ t) e ^ (-t) → 1`. -/
theorem tendsto_chebE : Tendsto chebE atTop (𝓝 1) := by
  rw [Metric.tendsto_atTop]
  intro ε hε
  set B := chebB
  have hB := chebB_pos
  set η := min (1 / 3) (ε / (2 * (B + 7))) with hη_def
  have hη : 0 < η := lt_min (by norm_num) (by positivity)
  have hη3 : η ≤ 1 / 3 := min_le_left _ _
  have hηε : η * (2 * (B + 7)) ≤ ε := by
    have := min_le_right (1 / 3 : ℝ) (ε / (2 * (B + 7)))
    rw [← hη_def] at this
    rwa [le_div_iff₀ (by positivity)] at this
  set δ := log (1 + η) / 2 with hδ_def
  have hδ : 0 < δ := by
    have := log_pos (by linarith : (1 : ℝ) < 1 + η)
    positivity
  have hexp : exp (2 * δ) = 1 + η := by
    rw [hδ_def, mul_div_cancel₀ _ two_ne_zero, exp_log (by linarith)]
  have hexp' : exp (-(2 * δ)) = (1 + η)⁻¹ := by rw [exp_neg, hexp]
  obtain ⟨l, hl, hconc⟩ := exists_fejer_concentrated hδ hη
  set c := ∫ u, fejer 1 u
  have hc : 0 < c := integral_fejer_one_pos
  set m := ∫ u in (-δ)..δ, fejer l u with hm_def
  have hm : m = ∫ u in (-(l * δ))..(l * δ), fejer 1 u := intervalIntegral_fejer hl δ
  have hmc : (1 - η) * c ≤ m := hm ▸ hconc
  have hmle : m ≤ c := by
    have hc' : c = ∫ u, fejer l u := (integral_fejer hl).symm
    rw [hm_def, intervalIntegral.integral_of_le (by linarith), hc']
    exact setIntegral_le_integral (integrable_fejer hl)
      (Eventually.of_forall (fejer_nonneg hl))
  have hlim := tendsto_conv_fejer hl
  rw [integral_fejer hl] at hlim
  have hev : ∀ᶠ v in atTop, (1 - η) * c < ∫ t, chebE t * fejer l (v - t) ∧
      ∫ t, chebE t * fejer l (v - t) < (1 + η) * c := by
    refine (hlim.eventually (lt_mem_nhds ?_)).and (hlim.eventually (gt_mem_nhds ?_)) <;> nlinarith
  obtain ⟨N, hN⟩ := eventually_atTop.mp hev
  refine ⟨N + δ, fun w hw => ?_⟩
  have hup := conv_lower (fejer_nonneg hl) (integrable_fejer hl) (w + δ) hδ.le
  have hlo := conv_upper (fejer_nonneg hl) (integrable_fejer hl) (w - δ) hδ.le
  rw [add_sub_cancel_right, hexp'] at hup
  rw [sub_add_cancel, hexp, integral_fejer hl] at hlo
  have h1 := hN (w + δ) (by linarith)
  have h2 := hN (w - δ) (by linarith)
  rw [← hm_def] at hup hlo
  have hE := chebE_nonneg w
  rw [Real.dist_eq, abs_lt]
  constructor
  · -- `chebE w (1 + η) c + B η c > (1 - η) c`
    have : (1 - η) * c < chebE w * (1 + η) * c + B * (η * c) := by
      have k1 : chebE w * (1 + η) * m ≤ chebE w * (1 + η) * c :=
        mul_le_mul_of_nonneg_left hmle (by positivity)
      have k2 : B * (c - m) ≤ B * (η * c) := mul_le_mul_of_nonneg_left (by linarith) hB.le
      linarith [h2.1]
    have : 1 - η < chebE w * (1 + η) + B * η := by
      have := (mul_lt_mul_iff_left₀ hc).mp (by linarith : (1 - η) * c <
        (chebE w * (1 + η) + B * η) * c)
      exact this
    nlinarith
  · -- `chebE w (1 - η) c ≤ (1 + η) ^ 2 c`
    have k1 : chebE w * (1 + η)⁻¹ * ((1 - η) * c) ≤ chebE w * (1 + η)⁻¹ * m :=
      mul_le_mul_of_nonneg_left hmc (by positivity)
    have k2 : chebE w * (1 - η) * c ≤ (1 + η) * (1 + η) * c := by
      have := lt_of_le_of_lt (k1.trans hup) h1.2
      have e : chebE w * (1 + η)⁻¹ * ((1 - η) * c) * (1 + η) = chebE w * (1 - η) * c := by
        field_simp
      nlinarith
    have k3 : chebE w * (1 - η) ≤ (1 + η) * (1 + η) := le_of_mul_le_mul_right k2 hc
    nlinarith

end Collatz.CtFiniteOrbits
