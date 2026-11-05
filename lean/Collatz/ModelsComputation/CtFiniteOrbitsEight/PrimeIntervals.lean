import Collatz.ModelsComputation.CtFiniteOrbitsEight.Defs
import Collatz.ModelsComputation.CtFiniteOrbitsEight.PrimeIntervalsTauber

/-!
# Prime intervals

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. This module proves `primeIntervals : PrimeIntervals` from
Mathlib, replacing the source page's premise on primes in short intervals
(Dusart's Proposition 6.8) by the prime number theorem in the form
`θ x ~ x`.

`tendsto_chebE` (the Wiener–Ikehara argument of the `PrimeIntervals*`
modules) gives `ψ x / x → 1`; Mathlib's estimate `ψ x - θ x = O(√x)` turns it
into `θ x / x → 1`, and then `θ ((1 + ε) x) > θ x` for all large `x`, so the
interval `(x, (1 + ε) x]` contains a prime.
-/

namespace Collatz.CtFiniteOrbits

open Real Chebyshev Filter
open scoped Topology

/-- **The prime number theorem** for `ψ`: `ψ x / x → 1`. -/
theorem tendsto_psi_div : Tendsto (fun x => ψ x / x) atTop (𝓝 1) := by
  refine (tendsto_chebE.comp tendsto_log_atTop).congr' ?_
  filter_upwards [eventually_gt_atTop 0] with x hx
  simp only [Function.comp, chebE, exp_log hx, exp_neg, div_eq_mul_inv]

/-- **The prime number theorem** for `θ`: `θ x / x → 1`. -/
theorem tendsto_theta_div : Tendsto (fun x => θ x / x) atTop (𝓝 1) := by
  obtain ⟨C, hC⟩ := psi_sub_theta_le_mul_sqrt
  have hsmall : Tendsto (fun x => (ψ x - θ x) / x) atTop (𝓝 0) := by
    have hup : Tendsto (fun x : ℝ => C * (√x)⁻¹) atTop (𝓝 0) := by
      simpa using (tendsto_inv_atTop_zero.comp tendsto_sqrt_atTop).const_mul C
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hup ?_ ?_
    · filter_upwards [eventually_gt_atTop 0] with x hx
      exact div_nonneg (sub_nonneg.mpr (theta_le_psi x)) hx.le
    · filter_upwards [eventually_gt_atTop 0] with x hx
      calc (ψ x - θ x) / x ≤ C * √x / x := div_le_div_of_nonneg_right (hC x) hx.le
        _ = C * (√x)⁻¹ := by rw [mul_div_assoc, sqrt_div_self', one_div]
  have h := tendsto_psi_div.sub hsmall
  rw [sub_zero] at h
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with x hx
  field_simp
  ring

/-- If `θ` grows between `x` and `y`, a prime lies in `(x, y]`. -/
theorem exists_prime_of_theta_lt {x : ℕ} {y : ℝ} (h : θ x < θ y) :
    ∃ p : ℕ, p.Prime ∧ x < p ∧ (p : ℝ) ≤ y := by
  by_contra hne
  have hy : 0 ≤ y := by
    by_contra hy
    rw [theta_eq_zero_of_lt_two (x := y) (by linarith [not_le.mp hy])] at h
    linarith [theta_nonneg (x : ℝ)]
  refine (not_le.mpr h) ?_
  unfold theta
  rw [Nat.floor_natCast]
  refine Finset.sum_le_sum_of_subset_of_nonneg ?_ fun p hp _ => ?_
  · intro p hp
    simp only [Finset.mem_filter, Finset.mem_Ioc] at hp ⊢
    refine ⟨⟨hp.1.1, ?_⟩, hp.2⟩
    by_contra hpx
    exact hne ⟨p, hp.2, not_le.mp hpx, (Nat.le_floor_iff hy).mp hp.1.2⟩
  · simp only [Finset.mem_filter] at hp
    exact log_nonneg (by exact_mod_cast hp.2.one_lt.le)

/-- Every relative interval `(x, (1 + ε) x]` contains a prime once `x` is
large. -/
theorem primeIntervals : PrimeIntervals := by
  intro ε hε
  have he : (0 : ℝ) < ε := by exact_mod_cast hε
  set e : ℝ := (ε : ℝ)
  set η := e / (2 * (2 + e)) with hη_def
  have hη : 0 < η := by positivity
  have hηe : η * (2 + e) < e := by
    rw [hη_def, div_mul_eq_mul_div, div_lt_iff₀ (by positivity)]
    nlinarith
  obtain ⟨Y, hY⟩ := eventually_atTop.mp
    (tendsto_theta_div.eventually (Metric.ball_mem_nhds 1 hη))
  refine ⟨⌈max Y 1⌉₊, fun x hx => ?_⟩
  have hxY : max Y 1 ≤ x := (Nat.ceil_le.mp hx)
  have hx1 : (1 : ℝ) ≤ x := le_trans (le_max_right _ _) hxY
  have hx0 : (0 : ℝ) < x := by linarith
  have h1 := hY x (le_trans (le_max_left _ _) hxY)
  have h2 := hY ((1 + e) * x) (by nlinarith [le_max_left Y 1])
  rw [Real.dist_eq, abs_lt] at h1 h2
  have hy0 : 0 < (1 + e) * (x : ℝ) := by positivity
  have k1 : θ x < (1 + η) * x := by
    have := h1.2
    rw [sub_lt_iff_lt_add, div_lt_iff₀ hx0] at this
    linarith
  have k2 : (1 - η) * ((1 + e) * x) < θ ((1 + e) * x) := by
    have hq : θ ((1 + e) * x) = θ ((1 + e) * x) / ((1 + e) * x) * ((1 + e) * x) :=
      (div_mul_cancel₀ _ hy0.ne').symm
    rw [hq]
    nlinarith [h2.1]
  have k3 : (1 + η) * (x : ℝ) ≤ (1 - η) * ((1 + e) * x) := by nlinarith
  obtain ⟨p, hp, hxp, hpy⟩ := exists_prime_of_theta_lt (x := x) (y := (1 + e) * x) (by linarith)
  refine ⟨p, hp, hxp, ?_⟩
  have : ((p : ℚ) : ℝ) ≤ (((1 + ε) * x : ℚ) : ℝ) := by push_cast; exact hpy
  exact_mod_cast this

end Collatz.CtFiniteOrbits
