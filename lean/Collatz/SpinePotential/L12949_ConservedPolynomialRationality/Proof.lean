/-
Collatz/SpinePotential/L12949_ConservedPolynomialRationality/Proof.lean -- proof of
claim L12949.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L12949_conserved_polynomial_rationality
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Linearization (card section 1): the marginal weights `marg c l0` of the
  symmetric tensor, the second-order expansion of a product of `Γ - x_i`
  (`prod_expand`), the mass identity `Γ^d A = 1` by dominated convergence
  (`tensor_mass`), and the linear relation `∑ B_j ε_(n+j) = O(ε_n²)`
  (`tensor_linear`).
* Fixed-window contraction (section 2): `ε_(n+K) ≤ (1-δ) ε_n` eventually
  (`contraction`), hence geometric decay of `ε` along every shift
  (`geom_decay`).
* Finite recurrence with a quadratically small error (section 3): the
  analytic series `F(z) = ∑ B_j z^j` is factored through its finitely many
  zeros in a disc (`exists_poly_factor`, via `MeromorphicOn.extract_zeros_poles`),
  and the Taylor coefficients of the inverse unit give a polynomial `P` with
  `P(L) ε = O(ε²)` (`exists_poly_series`, `poly_apply`, `poly_bound`).
* Literal arithmetic (section 4): the ratios `h_(n+j)/s_n` over a window of
  blocks range over a finite set (`winSum_finite`), the window `ε_n - ε_(n+K)`
  forces `s_n ≥ c ε_n` and the error `P(L) h_n / s_n` tends to zero, so it
  vanishes eventually (`eventually_zero`).
* Rationality: a nonzero complex recurrence of a rational sequence gives a
  nonzero rational one (`rat_rec_of_complex`), which makes `G` a quotient of
  polynomials over ℚ (`rational_of_rec`).
-/
import Collatz.SpinePotential.L12949_ConservedPolynomialRationality.Statement
import Mathlib

open Filter Topology Metric Set

namespace Collatz.L12949

/-- tails of a summable nonnegative sequence vanish -/
theorem tail_small {f : ℕ → ℝ} (hf : Summable f) (hf0 : ∀ j, 0 ≤ f j) {η : ℝ} (hη : 0 < η) :
    ∃ K : ℕ, 1 ≤ K ∧ ∑' j, (if K < j then f j else 0) < η := by
  have hlim : Tendsto (fun K : ℕ => ∑' j, (if K < j then f j else 0)) atTop (𝓝 0) := by
    have := tendsto_tsum_of_dominated_convergence (𝓕 := atTop)
      (f := fun (K : ℕ) (j : ℕ) => if K < j then f j else 0)
      (g := fun _ => (0:ℝ)) (bound := f) hf ?_ ?_
    · simpa using this
    · intro j
      refine tendsto_const_nhds.congr' ?_
      filter_upwards [eventually_ge_atTop j] with K hK
      simp [not_lt.mpr hK]
    · filter_upwards with K j
      by_cases h : K < j
      · simp [h, abs_of_nonneg (hf0 j)]
      · simp [h, hf0 j]
  have := (hlim.eventually (gt_mem_nhds hη)).and (eventually_ge_atTop 1)
  obtain ⟨K, hK, hK1⟩ := this.exists
  exact ⟨K, hK1, hK⟩

theorem mono_shift {ε : ℕ → ℝ} (hanti : ∀ n, ε (n + 1) ≤ ε n) (n k : ℕ) : ε (n + k) ≤ ε n := by
  induction k with
  | zero => simp
  | succ k ih => exact (hanti (n + k)).trans ih

/-- the contraction of a window -/
theorem contraction {ε B : ℕ → ℝ} (hpos : ∀ n, 0 < ε n) (hanti : ∀ n, ε (n + 1) ≤ ε n)
    (hlim : Tendsto ε atTop (𝓝 0)) (hB : Summable fun j => |B j|)
    {A : ℝ} (hAdef : A = ∑' j, B j) (hA : 0 < A) {C : ℝ}
    (hbd : ∀ n, |∑' j, B j * ε (n + j)| ≤ C * ε n ^ 2) :
    ∃ K : ℕ, ∃ δ : ℝ, ∃ N : ℕ, 1 ≤ K ∧ 0 < δ ∧ δ < 1 ∧
      ∀ n ≥ N, ε (n + K) ≤ (1 - δ) * ε n := by
  have hBn : Summable fun j => ‖B j‖ := by simpa [Real.norm_eq_abs] using hB
  obtain ⟨M, hMdef⟩ : ∃ M, M = ∑' j, |B j| := ⟨_, rfl⟩
  have hAM : A ≤ M := by
    rw [hAdef, hMdef]
    refine (le_abs_self _).trans ?_
    have := norm_tsum_le_tsum_norm hBn
    simpa [Real.norm_eq_abs] using this
  have hM : 0 < M := lt_of_lt_of_le hA hAM
  obtain ⟨K, hK1, hK⟩ := tail_small hB (fun j => abs_nonneg _) (η := A / 8) (by linarith)
  have hmono := mono_shift hanti
  have hmono2 : ∀ n j k, j ≤ k → ε (n + k) ≤ ε (n + j) := by
    intro n j k hjk
    obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le hjk
    have := mono_shift hanti (n + j) t
    rwa [add_assoc] at this
  have hsumm : ∀ n, Summable fun j => B j * ε (n + j) := by
    intro n
    refine Summable.of_norm_bounded (hB.mul_right (ε n)) ?_
    intro j
    simp only [norm_mul, Real.norm_eq_abs, abs_of_pos (hpos (n + j))]
    exact mul_le_mul_of_nonneg_left (hmono n j) (abs_nonneg _)
  have hδ : A / (8 * M) < 1 := by
    rw [div_lt_one (by positivity)]; linarith
  have hε0 : ∀ᶠ n in atTop, C * ε n < 3 * A / 4 := by
    have h1 := hlim.const_mul C
    rw [mul_zero] at h1
    exact h1.eventually (gt_mem_nhds (by linarith : (0:ℝ) < 3 * A / 4))
  obtain ⟨N, hN⟩ := eventually_atTop.mp hε0
  refine ⟨K, A / (8 * M), N, hK1, by positivity, hδ, ?_⟩
  intro n hn
  by_contra hcon
  push Not at hcon
  -- pointwise estimate
  have hpt : ∀ j, |B j| * (ε n - ε (n + j)) ≤
      |B j| * (A / (8 * M) * ε n) + (if K < j then |B j| * ε n else 0) := by
    intro j
    by_cases hj : K < j
    · simp only [hj, ite_true]
      have : ε n - ε (n + j) ≤ ε n := by linarith [hpos (n + j)]
      have h2 : 0 ≤ A / (8 * M) * ε n := by have := hpos n; positivity
      nlinarith [abs_nonneg (B j)]
    · simp only [hj, ite_false, add_zero]
      have hjK : j ≤ K := not_lt.mp hj
      have : ε n - ε (n + j) ≤ A / (8 * M) * ε n := by
        have := hmono2 n j K hjK
        nlinarith
      exact mul_le_mul_of_nonneg_left this (abs_nonneg _)
  have hs1 : Summable fun j => |B j| * (A / (8 * M) * ε n) := hB.mul_right _
  have hs2 : Summable fun j => (if K < j then |B j| * ε n else 0) := by
    refine Summable.of_nonneg_of_le (fun j => ?_) (fun j => ?_) (hB.mul_right (ε n))
    · split_ifs
      · exact mul_nonneg (abs_nonneg _) (hpos n).le
      · exact le_rfl
    · split_ifs
      · exact le_rfl
      · exact mul_nonneg (abs_nonneg _) (hpos n).le
  have hs3 : Summable fun j => |B j| * (ε n - ε (n + j)) := by
    refine Summable.of_nonneg_of_le (fun j => ?_) hpt (hs1.add hs2)
    exact mul_nonneg (abs_nonneg _) (by linarith [hmono n j])
  have hbound1 : ∑' j, |B j| * (ε n - ε (n + j)) ≤
      M * (A / (8 * M) * ε n) + (∑' j, (if K < j then |B j| else 0)) * ε n := by
    refine (hs3.tsum_le_tsum hpt (hs1.add hs2)).trans ?_
    rw [Summable.tsum_add hs1 hs2, tsum_mul_right, ← hMdef]
    have : (∑' j, (if K < j then |B j| * ε n else 0)) =
        (∑' j, (if K < j then |B j| else 0)) * ε n := by
      rw [← tsum_mul_right]
      refine tsum_congr fun j => ?_
      split_ifs <;> simp
    rw [this]
  -- the difference
  have hdiff : ∑' j, B j * ε (n + j) - A * ε n = ∑' j, B j * (ε (n + j) - ε n) := by
    have hBs : Summable B := hB.of_abs
    have : ∑' j, B j * (ε (n + j) - ε n) = ∑' j, B j * ε (n + j) - ∑' j, B j * ε n := by
      rw [← Summable.tsum_sub (hsumm n) (hBs.mul_right _)]
      refine tsum_congr fun j => ?_
      ring
    rw [this, tsum_mul_right, ← hAdef]
  have hd2 : |∑' j, B j * (ε (n + j) - ε n)| ≤ ∑' j, |B j| * (ε n - ε (n + j)) := by
    have hh : Summable fun j => ‖B j * (ε (n + j) - ε n)‖ := by
      refine Summable.of_nonneg_of_le (fun j => norm_nonneg _) (fun j => ?_) hs3
      simp only [norm_mul, Real.norm_eq_abs]
      rw [abs_sub_comm (ε (n + j)) (ε n), abs_of_nonneg (a := ε n - ε (n + j)) (by linarith [hmono n j])]
    have := norm_tsum_le_tsum_norm hh
    refine this.trans ?_
    refine le_of_eq (tsum_congr fun j => ?_)
    simp only [norm_mul, Real.norm_eq_abs]
    rw [abs_sub_comm (ε (n + j)) (ε n), abs_of_nonneg (a := ε n - ε (n + j)) (by linarith [hmono n j])]
  have hAK : A / 8 ≤ A / 8 := le_rfl
  have hMa : M * (A / (8 * M) * ε n) = A / 8 * ε n := by field_simp
  have hTe : (∑' j, (if K < j then |B j| else 0)) * ε n ≤ A / 8 * ε n :=
    mul_le_mul_of_nonneg_right hK.le (hpos n).le
  have hlow : 3 * A / 4 * ε n ≤ ∑' j, B j * ε (n + j) := by
    have hbig : |∑' j, B j * (ε (n + j) - ε n)| ≤ A / 4 * ε n := by
      refine hd2.trans (hbound1.trans ?_)
      linarith
    have h1 := (abs_le.mp hbig).1
    -- A ε_n - (A/4) ε_n ≤ sum
    nlinarith [hpos n]
  have hup := (abs_le.mp (hbd n)).2
  have : 3 * A / 4 * ε n ≤ C * ε n ^ 2 := hlow.trans (le_trans (le_abs_self _) (hbd n))
  have h3 := hN n hn
  have := hpos n
  nlinarith


/-- a power series with summable weighted coefficients has the sum as its function. -/
theorem hasFPowerSeriesAt_ofScalars {a : ℕ → ℂ} {ρ : NNReal} (hρ : 0 < ρ)
    (ha : Summable fun n => ‖a n‖ * (ρ : ℝ) ^ n) :
    HasFPowerSeriesAt (fun z : ℂ => ∑' n, a n * z ^ n)
      (FormalMultilinearSeries.ofScalars ℂ a) 0 := by
  refine ⟨ρ, ?_⟩
  have hrad : (ρ : ENNReal) ≤ (FormalMultilinearSeries.ofScalars ℂ a).radius := by
    refine FormalMultilinearSeries.le_radius_of_summable_norm _ ?_
    simpa using ha
  refine ⟨hrad, by exact_mod_cast hρ, ?_⟩
  intro y hy
  have hy' : ‖y‖ < ρ := by simpa using hy
  have hs : Summable fun n => ‖a n * y ^ n‖ := by
    refine Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (fun n => ?_) ha
    rw [norm_mul, norm_pow]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) hy'.le n) (norm_nonneg _)
  have := hs.of_norm.hasSum
  simpa [FormalMultilinearSeries.ofScalars_apply_eq, zero_add, mul_comm] using this

theorem unique_coeff {a a' : ℕ → ℂ} {ρ : NNReal} (hρ : 0 < ρ)
    (ha : Summable fun n => ‖a n‖ * (ρ : ℝ) ^ n) (ha' : Summable fun n => ‖a' n‖ * (ρ : ℝ) ^ n)
    (h : ∀ z : ℂ, ‖z‖ < ρ → ∑' n, a n * z ^ n = ∑' n, a' n * z ^ n) : a = a' := by
  have h1 := hasFPowerSeriesAt_ofScalars hρ ha
  have h2 := hasFPowerSeriesAt_ofScalars hρ ha'
  have h3 : HasFPowerSeriesAt (fun z : ℂ => ∑' n, a n * z ^ n)
      (FormalMultilinearSeries.ofScalars ℂ a') 0 := by
    refine (h2.congr ?_)
    have : ∀ᶠ z in 𝓝 (0:ℂ), ‖z‖ < ρ := by
      have := Metric.ball_mem_nhds (0:ℂ) (show (0:ℝ) < ρ from hρ)
      filter_upwards [this] with z hz
      simpa using hz
    filter_upwards [this] with z hz
    exact (h z hz).symm
  have := h1.eq_formalMultilinearSeries h3
  exact (FormalMultilinearSeries.ofScalars_series_injective (E := ℂ) (𝕜 := ℂ)) this


/-- the analytic function with coefficients `B` -/
noncomputable def Fz (B : ℕ → ℝ) (z : ℂ) : ℂ := ∑' j, (B j : ℂ) * z ^ j

theorem Fz_differentiableOn {B : ℕ → ℝ} (hB : Summable fun j => |B j|) :
    DifferentiableOn ℂ (Fz B) (ball (0:ℂ) 1) := by
  have := Complex.differentiableOn_tsum_of_summable_norm (F := fun (j : ℕ) (z : ℂ) => (B j : ℂ) * z ^ j)
    (U := ball (0:ℂ) 1) (u := fun j => |B j|) hB (fun j => by fun_prop) isOpen_ball (fun j w hw => ?_)
  · exact this
  · rw [norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs]
    have : ‖w‖ ≤ 1 := by simpa using (mem_ball_zero_iff.mp hw).le
    calc |B j| * ‖w‖ ^ j ≤ |B j| * 1 := mul_le_mul_of_nonneg_left (pow_le_one₀ (norm_nonneg _) this) (abs_nonneg _)
      _ = |B j| := mul_one _

theorem Fz_continuousOn {B : ℕ → ℝ} (hB : Summable fun j => |B j|) :
    ContinuousOn (Fz B) (closedBall (0:ℂ) 1) := by
  refine continuousOn_tsum (u := fun j => |B j|) (fun j => by fun_prop) hB (fun j w hw => ?_)
  rw [norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs]
  have : ‖w‖ ≤ 1 := by simpa using hw
  calc |B j| * ‖w‖ ^ j ≤ |B j| * 1 := mul_le_mul_of_nonneg_left (pow_le_one₀ (norm_nonneg _) this) (abs_nonneg _)
    _ = |B j| := mul_one _

theorem Fz_one (B : ℕ → ℝ) : Fz B 1 = ((∑' j, B j : ℝ) : ℂ) := by
  simp [Fz, Complex.ofReal_tsum]

theorem Fz_exists_ne {B : ℕ → ℝ} (hB : Summable fun j => |B j|) (hA : ∑' j, B j ≠ 0) :
    ∃ z ∈ ball (0:ℂ) 1, Fz B z ≠ 0 := by
  by_contra hcon
  push Not at hcon
  have h0 : EqOn (Fz B) (fun _ => (0:ℂ)) (closedBall (0:ℂ) 1) :=
    Set.EqOn.of_subset_closure (s := ball (0:ℂ) 1) (fun z hz => hcon z hz) (Fz_continuousOn hB)
      continuousOn_const ball_subset_closedBall (by rw [closure_ball _ (by norm_num)])
  have := h0 (show (1:ℂ) ∈ closedBall (0:ℂ) 1 by simp)
  rw [Fz_one] at this
  exact hA (by simpa using this)


theorem exists_poly_factor {B : ℕ → ℝ} (hB : Summable fun j => |B j|) (hA : ∑' j, B j ≠ 0)
    {s : ℝ} (_hs0 : 0 < s) (hs1 : s < 1) :
    ∃ (P : Polynomial ℂ) (g : ℂ → ℂ), P ≠ 0 ∧ AnalyticOnNhd ℂ g (closedBall (0:ℂ) s) ∧
      (∀ z ∈ closedBall (0:ℂ) s, g z ≠ 0) ∧ ∀ z ∈ ball (0:ℂ) s, Fz B z = P.eval z * g z := by
  have hsub : closedBall (0:ℂ) s ⊆ ball (0:ℂ) 1 := closedBall_subset_ball hs1
  have hFan : AnalyticOnNhd ℂ (Fz B) (ball (0:ℂ) 1) :=
    (Fz_differentiableOn hB).analyticOnNhd isOpen_ball
  have hFU : AnalyticOnNhd ℂ (Fz B) (closedBall (0:ℂ) s) := hFan.mono hsub
  have hmer : MeromorphicOn (Fz B) (closedBall (0:ℂ) s) := hFU.meromorphicOn
  have hord : ∀ u : closedBall (0:ℂ) s, meromorphicOrderAt (Fz B) u ≠ ⊤ := by
    obtain ⟨z, hz, hFz⟩ := Fz_exists_ne hB hA
    have h1 : ∃ u ∈ ball (0:ℂ) 1, meromorphicOrderAt (Fz B) u ≠ ⊤ := by
      refine ⟨z, hz, ?_⟩
      rw [(hFan z hz).meromorphicOrderAt_eq]
      have : analyticOrderAt (Fz B) z = 0 := (hFan z hz).analyticOrderAt_eq_zero.mpr hFz
      simp [this]
    have h2 := (hFan.meromorphicOn.exists_meromorphicOrderAt_ne_top_iff_forall_mem
      (isConnected_ball (by norm_num))).mp h1
    intro u
    exact h2 u (hsub u.2)
  have hfin : (MeromorphicOn.divisor (Fz B) (closedBall (0:ℂ) s)).support.Finite :=
    (MeromorphicOn.divisor (Fz B) (closedBall (0:ℂ) s)).finiteSupport (isCompact_closedBall _ _)
  obtain ⟨g, hg1, hg2, hg3⟩ := hmer.extract_zeros_poles hord hfin
  obtain ⟨D, hD⟩ : ∃ D : Function.locallyFinsuppWithin (closedBall (0:ℂ) s) ℤ,
      D = MeromorphicOn.divisor (Fz B) (closedBall (0:ℂ) s) := ⟨_, rfl⟩
  rw [← hD] at hfin hg3
  have hDnn : ∀ u, 0 ≤ D u := by
    intro u
    rw [hD]
    exact MeromorphicOn.AnalyticOnNhd.divisor_nonneg hFU u
  have hfun := Function.FactorizedRational.finprod_eq_fun (d := ⇑D) hfin
  refine ⟨∏ u ∈ hfin.toFinset, (Polynomial.X - Polynomial.C u) ^ (D u).toNat, g,
    ?_, hg1, fun z hz => hg2 ⟨z, hz⟩, ?_⟩
  · refine Finset.prod_ne_zero_iff.mpr fun u _ => pow_ne_zero _ (Polynomial.X_sub_C_ne_zero u)
  · intro x hx
    have hxU : x ∈ closedBall (0:ℂ) s := ball_subset_closedBall hx
    have hev := mem_codiscreteWithin_iff_forall_mem_nhdsNE.mp hg3 x hxU
    have hpoly : ∀ y : ℂ, ((∏ᶠ u, (· - u) ^ D u) • g) y =
        (∏ u ∈ hfin.toFinset, (Polynomial.X - Polynomial.C u) ^ (D u).toNat).eval y * g y := by
      intro y
      rw [Pi.smul_apply', hfun, smul_eq_mul]
      congr 1
      show ∏ᶠ u, (y - u) ^ D u = _
      rw [finprod_eq_prod_of_mulSupport_subset (s := hfin.toFinset), Polynomial.eval_prod]
      · refine Finset.prod_congr rfl fun u _ => ?_
        rw [Polynomial.eval_pow, Polynomial.eval_sub, Polynomial.eval_X, Polynomial.eval_C,
          ← zpow_natCast, Int.toNat_of_nonneg (hDnn u)]
      · intro u hu
        simp only [Function.mem_mulSupport] at hu
        simp only [Set.Finite.coe_toFinset, Function.mem_support]
        intro h0
        exact hu (by simp [h0])
    -- continuity of both sides at `x`
    have hcont1 : ContinuousAt (Fz B) x := (hFU x hxU).continuousAt
    have hcont2 : ContinuousAt (fun y : ℂ =>
        (∏ u ∈ hfin.toFinset, (Polynomial.X - Polynomial.C u) ^ (D u).toNat).eval y * g y) x :=
      ((Polynomial.continuous _).continuousAt).mul (hg1 x hxU).continuousAt
    have hEq : ∀ᶠ y in 𝓝[≠] x, Fz B y =
        (∏ u ∈ hfin.toFinset, (Polynomial.X - Polynomial.C u) ^ (D u).toNat).eval y * g y := by
      have hT : closedBall (0:ℂ) s ∈ 𝓝[≠] x := mem_nhdsWithin_of_mem_nhds (closedBall_mem_nhds_of_mem hx)
      filter_upwards [hev, hT] with y hy hyT
      rcases hy with hy | hy
      · rw [← hpoly y]; exact hy
      · exact absurd hyT hy
    exact tendsto_nhds_unique_of_eventuallyEq (hcont1.tendsto.mono_left nhdsWithin_le_nhds)
      (hcont2.tendsto.mono_left nhdsWithin_le_nhds) hEq


theorem cauchy_scale {c : ℕ → ℂ} {B : ℕ → ℝ} (z : ℂ) (n : ℕ) :
    ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n, (c kl.1 * z ^ kl.1) * ((B kl.2 : ℂ) * z ^ kl.2) =
      (∑ ij ∈ Finset.HasAntidiagonal.antidiagonal n, c ij.1 * (B ij.2 : ℂ)) * z ^ n := by
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun kl hkl => ?_
  have := Finset.HasAntidiagonal.mem_antidiagonal.mp hkl
  rw [← this, pow_add]
  ring

theorem exists_poly_series {B : ℕ → ℝ} (hB : Summable fun j => |B j|) (hA : ∑' j, B j ≠ 0)
    {ρ : NNReal} (hρ0 : 0 < ρ) (hρ1 : (ρ : ℝ) < 1) :
    ∃ (P : Polynomial ℂ) (c : ℕ → ℂ), P ≠ 0 ∧ (Summable fun k => ‖c k‖ * (ρ : ℝ) ^ k) ∧
      ∀ m, ∑ ij ∈ Finset.HasAntidiagonal.antidiagonal m, c ij.1 * (B ij.2 : ℂ) = P.coeff m := by
  obtain ⟨s, hs⟩ : ∃ s : NNReal, (ρ : ℝ) < s ∧ (s : ℝ) < 1 :=
    ⟨Real.toNNReal (((ρ : ℝ) + 1) / 2), by
      rw [Real.coe_toNNReal _ (by positivity)]; linarith,
      by rw [Real.coe_toNNReal _ (by positivity)]; linarith⟩
  have hs0 : 0 < (s : ℝ) := lt_trans (by exact_mod_cast hρ0) hs.1
  obtain ⟨P, g, hP, hg1, hg2, hg3⟩ := exists_poly_factor hB hA hs0 hs.2
  refine ⟨P, ?_⟩
  have hC : DifferentiableOn ℂ (fun z => (g z)⁻¹) (closedBall (0:ℂ) s) :=
    fun z hz => ((hg1 z hz).inv (hg2 z hz)).differentiableAt.differentiableWithinAt
  have hpow := hC.hasFPowerSeriesOnBall (R := s) (c := 0) (by exact_mod_cast hs0)
  obtain ⟨q, hq⟩ : ∃ q : FormalMultilinearSeries ℂ ℂ ℂ,
      q = cauchyPowerSeries (fun z => (g z)⁻¹) 0 s := ⟨_, rfl⟩
  rw [← hq] at hpow
  have hrad : (ρ : ENNReal) < q.radius :=
    lt_of_lt_of_le (by exact_mod_cast hs.1) hpow.r_le
  have hsumc : Summable fun k => ‖q.coeff k‖ * (ρ : ℝ) ^ k := by
    have := q.summable_norm_mul_pow hrad
    simpa using this
  refine ⟨fun k => q.coeff k, hP, hsumc, ?_⟩
  -- the Cauchy product
  have hBn : Summable fun j => ‖(B j : ℂ)‖ * (ρ : ℝ) ^ j := by
    refine Summable.of_nonneg_of_le (fun j => by positivity) (fun j => ?_) hB
    rw [Complex.norm_real, Real.norm_eq_abs]
    exact mul_le_of_le_one_right (abs_nonneg _) (pow_le_one₀ (by positivity) hρ1.le)
  have hsa : Summable fun m => ‖∑ ij ∈ Finset.HasAntidiagonal.antidiagonal m,
      q.coeff ij.1 * (B ij.2 : ℂ)‖ * (ρ : ℝ) ^ m := by
    have := summable_norm_sum_mul_antidiagonal_of_summable_norm
      (f := fun k => q.coeff k * ((ρ : ℝ) : ℂ) ^ k) (g := fun j => (B j : ℂ) * ((ρ : ℝ) : ℂ) ^ j)
      (by simpa [norm_mul] using hsumc) (by simpa [norm_mul] using hBn)
    refine this.congr fun m => ?_
    rw [cauchy_scale, norm_mul, norm_pow]
    simp
  have hsP : Summable fun m => ‖P.coeff m‖ * (ρ : ℝ) ^ m :=
    summable_of_ne_finset_zero (s := Finset.range (P.natDegree + 1)) fun m hm => by
      have : P.coeff m = 0 := Polynomial.coeff_eq_zero_of_natDegree_lt (by simpa using hm)
      simp [this]
  refine congrFun (unique_coeff hρ0 hsa hsP ?_)
  intro z hz
  have hzρ : ‖z‖ ≤ ρ := hz.le
  have hzs : z ∈ ball (0:ℂ) s := by
    rw [mem_ball_zero_iff]; exact lt_trans hz (by exact_mod_cast hs.1)
  have hzq : Summable fun k => ‖q.coeff k * z ^ k‖ := by
    refine Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (fun k => ?_) hsumc
    rw [norm_mul, norm_pow]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) hzρ k) (norm_nonneg _)
  have hzB : Summable fun j => ‖(B j : ℂ) * z ^ j‖ := by
    refine Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (fun j => ?_) hBn
    rw [norm_mul, norm_pow]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) hzρ j) (norm_nonneg _)
  have h1 := tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hzq hzB
  have hC : ∑' k, q.coeff k * z ^ k = (g z)⁻¹ := by
    have := hpow.hasSum (y := z) (by simpa using hzs)
    simp only [FormalMultilinearSeries.apply_eq_pow_smul_coeff, zero_add, smul_eq_mul] at this
    simpa [mul_comm] using this.tsum_eq
  have hF : ∑' j, (B j : ℂ) * z ^ j = P.eval z * g z := hg3 z hzs
  have hgz : g z ≠ 0 := hg2 z (ball_subset_closedBall hzs)
  have hPz : ∑' m, P.coeff m * z ^ m = P.eval z := by
    rw [tsum_eq_sum (s := Finset.range (P.natDegree + 1)), ← Polynomial.eval_eq_sum_range]
    intro m hm
    have : P.coeff m = 0 := Polynomial.coeff_eq_zero_of_natDegree_lt (by simpa using hm)
    simp [this]
  rw [hPz]
  have h2 : ∀ n, ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n,
      (q.coeff kl.1 * z ^ kl.1) * ((B kl.2 : ℂ) * z ^ kl.2) =
      (∑ ij ∈ Finset.HasAntidiagonal.antidiagonal n, q.coeff ij.1 * (B ij.2 : ℂ)) * z ^ n := by
    intro n
    exact cauchy_scale z n
  simp only [h2] at h1
  rw [← h1, hC, hF]
  field_simp



theorem tsum_prod_eq_antidiag {u : ℕ × ℕ → ℂ} (hu : Summable u) :
    ∑' p, u p = ∑' n, ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n, u kl := by
  rw [← Finset.HasAntidiagonal.sigmaAntidiagonalEquivProd.tsum_eq u]
  have hs : Summable fun x : (Σ n : ℕ, Finset.HasAntidiagonal.antidiagonal n) =>
      u (Finset.HasAntidiagonal.sigmaAntidiagonalEquivProd x) :=
    Finset.HasAntidiagonal.sigmaAntidiagonalEquivProd.summable_iff.mpr hu
  rw [hs.tsum_sigma' (fun n => (hasSum_fintype _).summable)]
  refine tsum_congr fun n => ?_
  rw [← Finset.sum_finset_coe, tsum_fintype]
  rfl

/-- `P(L) ε = ∑ c_k e_{n+k}` as sequences. -/
theorem poly_apply {ε B : ℕ → ℝ} (hpos : ∀ n, 0 < ε n)
    (hB : Summable fun j => |B j|) {ρ : NNReal} (hρ0 : 0 < ρ) (hρ1 : (ρ : ℝ) < 1)
    {Cρ : ℝ} {N : ℕ} (hdec : ∀ n ≥ N, ∀ k, ε (n + k) ≤ Cρ * (ρ : ℝ) ^ k * ε n)
    {P : Polynomial ℂ} {c : ℕ → ℂ} (hc : Summable fun k => ‖c k‖ * (ρ : ℝ) ^ k)
    (hco : ∀ m, ∑ ij ∈ Finset.HasAntidiagonal.antidiagonal m, c ij.1 * (B ij.2 : ℂ) = P.coeff m)
    {n : ℕ} (hn : N ≤ n) :
    ∑ m ∈ Finset.range (P.natDegree + 1), P.coeff m * (ε (n + m) : ℂ) =
      ∑' i, c i * ((∑' j, B j * ε (n + i + j) : ℝ) : ℂ) := by
  have hCρ : 0 ≤ Cρ := by
    have := hdec n hn 0
    simp at this
    nlinarith [hpos n]
  -- summability of the double family
  have hBn : Summable fun j => |B j| * (ρ : ℝ) ^ j := by
    refine Summable.of_nonneg_of_le (fun j => by positivity) (fun j => ?_) hB
    exact mul_le_of_le_one_right (abs_nonneg _) (pow_le_one₀ (by positivity) hρ1.le)
  have hu : Summable fun p : ℕ × ℕ => c p.1 * (B p.2 : ℂ) * (ε (n + p.1 + p.2) : ℂ) := by
    refine Summable.of_norm_bounded
      (g := fun p : ℕ × ℕ => (‖c p.1‖ * (ρ : ℝ) ^ p.1) * (|B p.2| * (ρ : ℝ) ^ p.2) * (Cρ * ε n))
      ((summable_mul_of_summable_norm (f := fun k => ‖c k‖ * (ρ : ℝ) ^ k)
        (g := fun j => |B j| * (ρ : ℝ) ^ j) (by simpa using hc) (by simpa using hBn)).mul_right _) ?_
    rintro ⟨i, j⟩
    have h1 := hdec n hn (i + j)
    rw [← add_assoc] at h1
    simp only [norm_mul, Complex.norm_real, Real.norm_eq_abs]
    rw [abs_of_pos (hpos _)]
    calc ‖c i‖ * |B j| * ε (n + i + j) ≤ ‖c i‖ * |B j| * (Cρ * (ρ : ℝ) ^ (i + j) * ε n) :=
          mul_le_mul_of_nonneg_left h1 (by positivity)
      _ = _ := by rw [pow_add]; ring
  -- rewrite the right side as an iterated sum
  have hrow : ∀ i, c i * ((∑' j, B j * ε (n + i + j) : ℝ) : ℂ) =
      ∑' j, c i * (B j : ℂ) * (ε (n + i + j) : ℂ) := by
    intro i
    rw [Complex.ofReal_tsum, ← tsum_mul_left]
    refine tsum_congr fun j => ?_
    push_cast
    ring
  simp only [hrow]
  rw [← hu.tsum_prod (f := fun p : ℕ × ℕ => c p.1 * (B p.2 : ℂ) * (ε (n + p.1 + p.2) : ℂ))]
  rw [tsum_prod_eq_antidiag hu]
  have hterm : ∀ m, ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal m,
      c kl.1 * (B kl.2 : ℂ) * (ε (n + kl.1 + kl.2) : ℂ) = P.coeff m * (ε (n + m) : ℂ) := by
    intro m
    rw [← hco m, Finset.sum_mul]
    refine Finset.sum_congr rfl fun kl hkl => ?_
    have := Finset.HasAntidiagonal.mem_antidiagonal.mp hkl
    rw [add_assoc, this]
  simp only [hterm]
  rw [tsum_eq_sum (s := Finset.range (P.natDegree + 1))]
  intro m hm
  have : P.coeff m = 0 := Polynomial.coeff_eq_zero_of_natDegree_lt (by simpa using hm)
  simp [this]


/-- the forced polynomial combination of `ε` is quadratically small. -/
theorem poly_bound {ε B : ℕ → ℝ} (hpos : ∀ n, 0 < ε n)
    (hB : Summable fun j => |B j|) {ρ : NNReal} (hρ0 : 0 < ρ) (hρ1 : (ρ : ℝ) < 1)
    {Cρ : ℝ} {N : ℕ} (hdec : ∀ n ≥ N, ∀ k, ε (n + k) ≤ Cρ * (ρ : ℝ) ^ k * ε n)
    {P : Polynomial ℂ} {c : ℕ → ℂ} (hc : Summable fun k => ‖c k‖ * (ρ : ℝ) ^ k)
    (hco : ∀ m, ∑ ij ∈ Finset.HasAntidiagonal.antidiagonal m, c ij.1 * (B ij.2 : ℂ) = P.coeff m)
    {C : ℝ} (hbd : ∀ n, |∑' j, B j * ε (n + j)| ≤ C * ε n ^ 2) :
    ∃ K : ℝ, ∀ n ≥ N, ‖∑ m ∈ Finset.range (P.natDegree + 1), P.coeff m * (ε (n + m) : ℂ)‖ ≤
      K * ε n ^ 2 := by
  have hC : 0 ≤ C := by
    have := (abs_nonneg _).trans (hbd 0)
    have h2 : 0 < ε 0 ^ 2 := by have := hpos 0; positivity
    by_contra h
    push Not at h
    nlinarith
  have hCρ : 0 ≤ Cρ := by
    have := hdec N le_rfl 0
    simp at this
    nlinarith [hpos N]
  refine ⟨C * Cρ ^ 2 * ∑' k, ‖c k‖ * (ρ : ℝ) ^ k, ?_⟩
  intro n hn
  rw [poly_apply hpos hB hρ0 hρ1 hdec hc hco hn]
  have hterm : ∀ i, ‖c i * ((∑' j, B j * ε (n + i + j) : ℝ) : ℂ)‖ ≤
      (C * Cρ ^ 2 * ε n ^ 2) * (‖c i‖ * (ρ : ℝ) ^ i) := by
    intro i
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]
    have h1 := hbd (n + i)
    have h2 := hdec n hn i
    have h3 : ε (n + i) ^ 2 ≤ (Cρ * (ρ : ℝ) ^ i * ε n) ^ 2 :=
      pow_le_pow_left₀ (hpos _).le h2 2
    have h4 : (ρ : ℝ) ^ i * (ρ : ℝ) ^ i ≤ (ρ : ℝ) ^ i := by
      have : (ρ : ℝ) ^ i ≤ 1 := pow_le_one₀ (by positivity) hρ1.le
      nlinarith [pow_nonneg (show (0:ℝ) ≤ ρ by positivity) i]
    calc ‖c i‖ * |∑' j, B j * ε (n + i + j)| ≤ ‖c i‖ * (C * ε (n + i) ^ 2) :=
          mul_le_mul_of_nonneg_left h1 (norm_nonneg _)
      _ ≤ ‖c i‖ * (C * (Cρ * (ρ : ℝ) ^ i * ε n) ^ 2) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h3 hC) (norm_nonneg _)
      _ = (C * Cρ ^ 2 * ε n ^ 2) * (‖c i‖ * ((ρ : ℝ) ^ i * (ρ : ℝ) ^ i)) := by ring
      _ ≤ (C * Cρ ^ 2 * ε n ^ 2) * (‖c i‖ * (ρ : ℝ) ^ i) := by
          refine mul_le_mul_of_nonneg_left ?_ (by positivity)
          exact mul_le_mul_of_nonneg_left h4 (norm_nonneg _)
  have hs : Summable fun i => ‖c i * ((∑' j, B j * ε (n + i + j) : ℝ) : ℂ)‖ :=
    Summable.of_nonneg_of_le (fun _ => norm_nonneg _) hterm (hc.mul_left _)
  calc ‖∑' i, c i * ((∑' j, B j * ε (n + i + j) : ℝ) : ℂ)‖
      ≤ ∑' i, ‖c i * ((∑' j, B j * ε (n + i + j) : ℝ) : ℂ)‖ := norm_tsum_le_tsum_norm hs
    _ ≤ ∑' i, (C * Cρ ^ 2 * ε n ^ 2) * (‖c i‖ * (ρ : ℝ) ^ i) := hs.tsum_le_tsum hterm (hc.mul_left _)
    _ = _ := by rw [tsum_mul_left]; ring



/-- geometric decay of `ε` from the window contraction -/
theorem geom_decay {ε : ℕ → ℝ} (hpos : ∀ n, 0 < ε n) (hanti : ∀ n, ε (n + 1) ≤ ε n)
    {K : ℕ} {δ : ℝ} {N : ℕ} (hK : 1 ≤ K) (hδ0 : 0 < δ) (hδ1 : δ < 1)
    (hc : ∀ n ≥ N, ε (n + K) ≤ (1 - δ) * ε n) :
    ∃ ρ : NNReal, 0 < ρ ∧ (ρ : ℝ) < 1 ∧ ∃ Cρ : ℝ, 0 < Cρ ∧
      ∀ n ≥ N, ∀ k, ε (n + k) ≤ Cρ * (ρ : ℝ) ^ k * ε n := by
  obtain ⟨r, hr⟩ : ∃ r : ℝ, r = (1 - δ) ^ ((1 : ℝ) / K) := ⟨_, rfl⟩
  have h1δ : 0 < 1 - δ := by linarith
  have hr0 : 0 < r := by rw [hr]; positivity
  have hrK : r ^ K = 1 - δ := by
    rw [hr, ← Real.rpow_natCast, ← Real.rpow_mul h1δ.le]
    have : ((1 : ℝ) / K) * K = 1 := by
      have : (K : ℝ) ≠ 0 := by positivity
      field_simp
    rw [this, Real.rpow_one]
  have hr1 : r < 1 := by
    by_contra h
    push Not at h
    have : 1 ≤ r ^ K := one_le_pow₀ h
    linarith
  refine ⟨r.toNNReal, ?_, ?_, (1 - δ)⁻¹, by positivity, ?_⟩
  · rw [Real.toNNReal_pos]; exact hr0
  · rw [Real.coe_toNNReal _ hr0.le]; exact hr1
  · intro n hn k
    rw [Real.coe_toNNReal _ hr0.le]
    -- iterate the contraction
    have hit : ∀ i, ε (n + i * K) ≤ (1 - δ) ^ i * ε n := by
      intro i
      induction i with
      | zero => simp
      | succ i ih =>
        have h2 := hc (n + i * K) (le_trans hn (Nat.le_add_right _ _))
        have : n + (i + 1) * K = n + i * K + K := by ring
        rw [this, pow_succ]
        calc ε (n + i * K + K) ≤ (1 - δ) * ε (n + i * K) := h2
          _ ≤ (1 - δ) * ((1 - δ) ^ i * ε n) := mul_le_mul_of_nonneg_left ih h1δ.le
          _ = _ := by ring
    obtain ⟨i, t, ht, rfl⟩ : ∃ i t, t < K ∧ k = i * K + t :=
      ⟨k / K, k % K, Nat.mod_lt _ (by omega), by rw [mul_comm]; exact (Nat.div_add_mod k K).symm⟩
    have h3 : ε (n + (i * K + t)) ≤ ε (n + i * K) := by
      have := mono_shift hanti (n + i * K) t
      rwa [← add_assoc]
    have h4 : r ^ K ≤ r ^ t := pow_le_pow_of_le_one hr0.le hr1.le ht.le
    calc ε (n + (i * K + t)) ≤ (1 - δ) ^ i * ε n := h3.trans (hit i)
      _ ≤ (1 - δ)⁻¹ * r ^ (i * K + t) * ε n := by
          refine mul_le_mul_of_nonneg_right ?_ (hpos n).le
          rw [pow_add, pow_mul', hrK]
          rw [inv_mul_eq_div, le_div_iff₀ h1δ]
          calc (1 - δ) ^ i * (1 - δ) = (1 - δ) ^ i * r ^ K := by rw [hrK]
            _ ≤ (1 - δ) ^ i * r ^ t := mul_le_mul_of_nonneg_left h4 (by positivity)
            _ = _ := by ring
      _ = _ := by ring



/-- a nonzero complex relation among shifts of a rational sequence gives a nonzero rational one -/
theorem rat_rec_of_complex (h : ℕ → ℚ) (D N : ℕ) (p : Fin (D + 1) → ℂ) (hp : p ≠ 0)
    (hrec : ∀ n ≥ N, ∑ m : Fin (D + 1), p m * (h (n + m) : ℂ) = 0) :
    ∃ w : Fin (D + 1) → ℚ, w ≠ 0 ∧ ∀ n ≥ N, ∑ m : Fin (D + 1), w m * h (n + m) = 0 := by
  obtain ⟨U, hU⟩ : ∃ U : Submodule ℚ (Fin (D + 1) → ℚ),
      U = Submodule.span ℚ (Set.range fun n : ℕ => fun m : Fin (D + 1) => h (N + n + m)) :=
    ⟨_, rfl⟩
  have hann : ∀ x ∈ U, ∑ m : Fin (D + 1), p m * (x m : ℂ) = 0 := by
    intro x hx
    rw [hU] at hx
    induction hx using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨n, rfl⟩ := hx
      have := hrec (N + n) (by omega)
      simpa using this
    | zero => simp
    | add x y _ _ hx hy =>
      simp only [Pi.add_apply, Rat.cast_add, mul_add, Finset.sum_add_distrib, hx, hy, add_zero]
    | smul a x _ hx =>
      simp only [Pi.smul_apply, smul_eq_mul, Rat.cast_mul]
      have : ∑ m : Fin (D + 1), p m * ((a : ℂ) * (x m : ℂ)) =
          (a : ℂ) * ∑ m : Fin (D + 1), p m * (x m : ℂ) := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun m _ => by ring
      rw [this, hx, mul_zero]
  obtain ⟨i, hi⟩ : ∃ i : Fin (D + 1), (Pi.single i (1 : ℚ) : Fin (D + 1) → ℚ) ∉ U := by
    by_contra hcon
    push Not at hcon
    apply hp
    funext i
    have := hann _ (hcon i)
    rw [Finset.sum_eq_single i (fun b _ hb => by simp [hb]) (by simp)] at this
    simpa using this
  obtain ⟨f, hf, hmap⟩ := U.exists_dual_map_eq_bot_of_notMem hi inferInstance
  refine ⟨fun m => f (Pi.single m (1 : ℚ)), ?_, ?_⟩
  · intro h0
    apply hf
    have := congrFun h0 i
    simpa using this
  · intro n hn
    have hmem : (fun m : Fin (D + 1) => h (n + m)) ∈ U := by
      rw [hU]
      refine Submodule.subset_span ⟨n - N, ?_⟩
      funext m
      simp only
      rw [show N + (n - N) = n by omega]
    have h0 : f (fun m : Fin (D + 1) => h (n + m)) = 0 := by
      have : f (fun m : Fin (D + 1) => h (n + m)) ∈ U.map f := Submodule.mem_map_of_mem hmem
      rw [hmap] at this
      simpa using this
    rw [LinearMap.pi_apply_eq_sum_univ f] at h0
    rw [← h0]
    refine Finset.sum_congr rfl fun m _ => ?_
    have hs : (fun j : Fin (D + 1) => if m = j then (1 : ℚ) else 0) = Pi.single m 1 := by
      funext j
      simp [Pi.single_apply, eq_comm]
    rw [hs, smul_eq_mul, mul_comm]


/-- a nonzero rational recurrence makes the scaled series rational -/
theorem rational_of_rec (h : ℕ → ℚ) (D N : ℕ) (w : Fin (D + 1) → ℚ) (hw : w ≠ 0)
    (hrec : ∀ n ≥ N, ∑ m : Fin (D + 1), w m * h (n + m) = 0) :
    IsRationalSeries (PowerSeries.mk fun n => (16 : ℚ)⁻¹ ^ n * h n) := by
  obtain ⟨G, hG⟩ : ∃ G : PowerSeries ℚ, G = PowerSeries.mk fun n => (16 : ℚ)⁻¹ ^ n * h n :=
    ⟨_, rfl⟩
  rw [← hG]
  -- the reversed polynomial
  obtain ⟨Q, hQ⟩ : ∃ Q : Polynomial ℚ, Q = ∑ m : Fin (D + 1),
      Polynomial.C (w m * 16 ^ (m : ℕ)) * Polynomial.X ^ (D - (m : ℕ)) := ⟨_, rfl⟩
  have hQc : ∀ m : Fin (D + 1), Q.coeff (D - (m : ℕ)) = w m * 16 ^ (m : ℕ) := by
    intro m
    rw [hQ, Polynomial.finsetSum_coeff]
    rw [Finset.sum_eq_single m]
    · rw [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow]
      simp
    · intro b _ hb
      rw [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow]
      have : ¬ (D - (m : ℕ) = D - (b : ℕ)) := by
        intro h2
        apply hb
        ext
        have := m.2
        have := b.2
        omega
      simp [this]
    · simp
  have hQD : ∀ k, D < k → Q.coeff k = 0 := by
    intro k hk
    rw [hQ, Polynomial.finsetSum_coeff]
    refine Finset.sum_eq_zero fun m _ => ?_
    rw [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow]
    have : k ≠ D - (m : ℕ) := by omega
    simp [this]
  have hQne : Q ≠ 0 := by
    obtain ⟨m, hm⟩ : ∃ m, w m ≠ 0 := by
      by_contra hcon
      push Not at hcon
      exact hw (funext hcon)
    intro hQ0
    have := hQc m
    rw [hQ0, Polynomial.coeff_zero] at this
    rcases mul_eq_zero.mp this.symm with h1 | h1
    · exact hm h1
    · exact absurd h1 (by positivity)
  refine ⟨(PowerSeries.trunc (N + D + 1) (↑Q * G)), Q, hQne, ?_⟩
  ext k
  rw [Polynomial.coeff_coe, PowerSeries.coeff_trunc]
  split_ifs with hk
  · rfl
  · push Not at hk
    rw [PowerSeries.coeff_mul]
    have hDk : D < k := by omega
    rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
    rw [← Finset.sum_subset (Finset.range_subset_range.2 (show D + 1 ≤ k + 1 by omega))
      (fun i hi hni => by
        simp only [Finset.mem_range] at hi hni
        rw [Polynomial.coeff_coe, hQD i (by omega), zero_mul])]
    rw [← Finset.sum_range_reflect]
    simp only [Polynomial.coeff_coe, hG, PowerSeries.coeff_mk]
    rw [Finset.sum_range]
    have key : ∀ m : Fin (D + 1), Q.coeff (D + 1 - 1 - (m : ℕ)) *
        ((16 : ℚ)⁻¹ ^ (k - (D + 1 - 1 - (m : ℕ))) * h (k - (D + 1 - 1 - (m : ℕ)))) =
        (16 : ℚ)⁻¹ ^ (k - D) * (w m * h (k - D + (m : ℕ))) := by
      intro m
      have hm := m.2
      have e1 : D + 1 - 1 - (m : ℕ) = D - (m : ℕ) := by omega
      have e2 : k - (D - (m : ℕ)) = k - D + (m : ℕ) := by omega
      rw [e1, e2, hQc m, pow_add]
      have : (16 : ℚ)⁻¹ ^ (m : ℕ) * 16 ^ (m : ℕ) = 1 := by
        rw [← mul_pow]; simp
      calc w m * 16 ^ (m : ℕ) * ((16 : ℚ)⁻¹ ^ (k - D) * (16 : ℚ)⁻¹ ^ (m : ℕ) * h (k - D + m))
          = (16 : ℚ)⁻¹ ^ (k - D) * (w m * h (k - D + m)) *
              ((16 : ℚ)⁻¹ ^ (m : ℕ) * 16 ^ (m : ℕ)) := by ring
        _ = _ := by rw [this, mul_one]
    rw [Finset.sum_congr rfl fun m _ => key m, ← Finset.mul_sum, hrec (k - D) (by omega), mul_zero]



/-- the fibre sums of a summable family over the value of coordinate `l` -/
theorem fiber_hasSum {d : ℕ} (l : Fin d) {g : (Fin d → ℕ) → ℝ} (hg : Summable g) :
    HasSum (fun j : ℕ => ∑' J : {J : Fin d → ℕ // J l = j}, g J) (∑' J, g J) := by
  have hs := (Equiv.sigmaFiberEquiv (fun J : Fin d → ℕ => J l)).hasSum_iff.mpr hg.hasSum
  refine hs.sigma fun j => ?_
  exact (hg.comp_injective Subtype.val_injective).hasSum

/-- the marginal weight of coordinate `l` at `j` -/
noncomputable def marg {d : ℕ} (c : (Fin d → ℕ) → ℝ) (l : Fin d) (j : ℕ) : ℝ :=
  ∑' J : {J : Fin d → ℕ // J l = j}, c J

/-- pushing a bounded test function through the marginal -/
theorem marg_hasSum {d : ℕ} (l : Fin d) {c : (Fin d → ℕ) → ℝ} (hc : Summable c) {φ : ℕ → ℝ}
    {M : ℝ} (hφ : ∀ j, |φ j| ≤ M) :
    HasSum (fun j => marg c l j * φ j) (∑' J, c J * φ (J l)) := by
  have hs : Summable fun J => c J * φ (J l) := by
    refine Summable.of_norm_bounded (hc.norm.mul_right M) fun J => ?_
    rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs]
    exact mul_le_mul_of_nonneg_left (hφ _) (abs_nonneg _)
  have := fiber_hasSum l hs
  convert this using 2 with j
  unfold marg
  rw [← tsum_mul_right]
  refine tsum_congr fun J => ?_
  rw [J.2]

/-- the marginal is the same for every coordinate of a symmetric tensor -/
theorem marg_symm {d : ℕ} {c : (Fin d → ℕ) → ℝ}
    (hsymm : ∀ (σ : Equiv.Perm (Fin d)) (J : Fin d → ℕ), c (J ∘ σ) = c J) (l l' : Fin d) (j : ℕ) :
    marg c l j = marg c l' j := by
  unfold marg
  classical
  let e : {J : Fin d → ℕ // J l' = j} ≃ {J : Fin d → ℕ // J l = j} :=
    { toFun := fun J => ⟨J.1 ∘ Equiv.swap l l', by simpa using J.2⟩
      invFun := fun J => ⟨J.1 ∘ Equiv.swap l l', by simpa using J.2⟩
      left_inv := fun J => by
        apply Subtype.ext
        funext i
        simp
      right_inv := fun J => by
        apply Subtype.ext
        funext i
        simp }
  rw [← e.tsum_eq]
  refine tsum_congr fun J => ?_
  exact hsymm (Equiv.swap l l') J.1


/-- the second-order expansion of a product of shifted `Γ - x_i` -/
theorem prod_expand {Γ e0 : ℝ} (hΓ : 0 < Γ) (he0 : 0 ≤ e0) :
    ∀ k : ℕ, ∃ K : ℝ, 0 ≤ K ∧ ∀ (x : Fin k → ℝ) (e : ℝ), 0 ≤ e → e ≤ e0 →
      (∀ i, 0 ≤ x i ∧ x i ≤ e) →
      |∏ i, (Γ - x i) - (Γ ^ k - Γ ^ (k - 1) * ∑ i, x i)| ≤ K * e ^ 2 := by
  intro k
  induction k with
  | zero => exact ⟨0, le_rfl, fun x e _ _ _ => by simp⟩
  | succ k ih =>
    obtain ⟨K, hK, hbd⟩ := ih
    refine ⟨(Γ + e0) * K + Γ ^ (k - 1) * k, by positivity, ?_⟩
    intro x e he0' hee hx
    rw [Fin.prod_univ_succ, Fin.sum_univ_succ]
    obtain ⟨hx0, hx1⟩ := hx 0
    have hR := hbd (fun i => x i.succ) e he0' hee (fun i => hx i.succ)
    -- remainder of the shorter product
    obtain ⟨R, hRdef⟩ : ∃ R, R = ∏ i : Fin k, (Γ - x i.succ) -
        (Γ ^ k - Γ ^ (k - 1) * ∑ i : Fin k, x i.succ) := ⟨_, rfl⟩
    rw [← hRdef] at hR
    have hS : 0 ≤ ∑ i : Fin k, x i.succ := Finset.sum_nonneg fun i _ => (hx i.succ).1
    have hS2 : ∑ i : Fin k, x i.succ ≤ k * e := by
      calc ∑ i : Fin k, x i.succ ≤ ∑ _i : Fin k, e := Finset.sum_le_sum fun i _ => (hx i.succ).2
        _ = k * e := by simp
    have hid : (Γ - x 0) * ∏ i : Fin k, (Γ - x i.succ) -
        (Γ ^ (k + 1) - Γ ^ (k + 1 - 1) * (x 0 + ∑ i : Fin k, x i.succ)) =
        (Γ - x 0) * R + x 0 * Γ ^ (k - 1) * ∑ i : Fin k, x i.succ := by
      rcases k with _ | k
      · simp [hRdef]
      · have hp : Γ * Γ ^ (k + 1 - 1) = Γ ^ (k + 1) := by
          rw [Nat.add_sub_cancel, pow_succ']
        have hq : ∏ i : Fin (k + 1), (Γ - x i.succ) = R + (Γ ^ (k + 1) -
            Γ ^ (k + 1 - 1) * ∑ i : Fin (k + 1), x i.succ) := by rw [hRdef]; ring
        rw [hq]
        simp only [Nat.add_sub_cancel] at hp ⊢
        have e3 : Γ ^ (k + 1 + 1) = Γ * Γ ^ (k + 1) := by ring
        rw [e3]
        have e4 : Γ ^ (k + 1) = Γ * Γ ^ k := by ring
        rw [e4]
        ring
    rw [hid]
    have hΓx : |Γ - x 0| ≤ Γ + e0 := by
      rw [abs_le]; constructor <;> linarith
    calc |(Γ - x 0) * R + x 0 * Γ ^ (k - 1) * ∑ i : Fin k, x i.succ|
        ≤ |(Γ - x 0) * R| + |x 0 * Γ ^ (k - 1) * ∑ i : Fin k, x i.succ| := abs_add_le _ _
      _ ≤ (Γ + e0) * (K * e ^ 2) + Γ ^ (k - 1) * k * e ^ 2 := by
          refine add_le_add ?_ ?_
          · rw [abs_mul]
            exact mul_le_mul hΓx hR (abs_nonneg _) (by positivity)
          · rw [abs_of_nonneg (by have := pow_pos hΓ (k - 1); positivity)]
            calc x 0 * Γ ^ (k - 1) * ∑ i : Fin k, x i.succ ≤ e * Γ ^ (k - 1) * (k * e) := by
                  have := pow_pos hΓ (k - 1)
                  gcongr
              _ = _ := by ring
      _ = _ := by ring


/-- the Γ-limit identity `Γ^d A = 1` -/
theorem tensor_mass {γ : ℕ → ℝ} {Γ : ℝ} (hmono : Monotone γ) (hlim : Tendsto γ atTop (𝓝 Γ))
    (hlt : ∀ n, γ n < Γ) {d : ℕ} {c : (Fin d → ℕ) → ℝ} (hsum : Summable fun J => |c J|)
    (hcp : ∀ n, ∑' J, c J * ∏ l, γ (n + J l) = 1) : Γ ^ d * ∑' J, c J = 1 := by
  obtain ⟨Mb, hMb⟩ : ∃ Mb : ℝ, ∀ m, |γ m| ≤ Mb :=
    ⟨|γ 0| + |Γ|, fun m => by
      have h1 := hmono (Nat.zero_le m)
      have h2 := hlt m
      rw [abs_le]; constructor
      · have := neg_abs_le (γ 0); have := abs_nonneg Γ; linarith
      · have := le_abs_self Γ; have := abs_nonneg (γ 0); linarith⟩
  have hlimJ : ∀ J : Fin d → ℕ, Tendsto (fun n => ∏ l, γ (n + J l)) atTop (𝓝 (Γ ^ d)) := by
    intro J
    have : Tendsto (fun n => ∏ l : Fin d, γ (n + J l)) atTop (𝓝 (∏ _l : Fin d, Γ)) :=
      tendsto_finsetProd _ fun l _ => (tendsto_add_atTop_iff_nat (J l)).mpr hlim
    simpa using this
  have hT := tendsto_tsum_of_dominated_convergence (𝓕 := atTop)
    (f := fun (n : ℕ) (J : Fin d → ℕ) => c J * ∏ l, γ (n + J l))
    (g := fun J => c J * Γ ^ d) (bound := fun J => |c J| * Mb ^ d)
    (hsum.mul_right _) (fun J => (hlimJ J).const_mul _) ?_
  · have h1 : Tendsto (fun n : ℕ => ∑' J, c J * ∏ l, γ (n + J l)) atTop (𝓝 1) := by
      simp only [hcp]; exact tendsto_const_nhds
    have := tendsto_nhds_unique h1 hT
    rw [tsum_mul_right] at this
    rw [mul_comm]; exact this.symm
  · filter_upwards with n J
    rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs, Finset.abs_prod]
    refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
    calc ∏ l, |γ (n + J l)| ≤ ∏ _l : Fin d, Mb :=
          Finset.prod_le_prod₀ (fun _ _ => abs_nonneg _) fun l _ => hMb _
      _ = Mb ^ d := by simp


/-- from the conserved tensor to the linear relation with quadratic error -/
theorem tensor_linear {γ : ℕ → ℝ} {Γ : ℝ} (hmono : Monotone γ) (hlim : Tendsto γ atTop (𝓝 Γ))
    (hΓ : 0 < Γ) (hlt : ∀ n, γ n < Γ) {d : ℕ} (hd : 1 ≤ d) {c : (Fin d → ℕ) → ℝ}
    (hsymm : ∀ (σ : Equiv.Perm (Fin d)) (J : Fin d → ℕ), c (J ∘ σ) = c J)
    (hsum : Summable fun J => |c J|) (hcp : ∀ n, ∑' J, c J * ∏ l, γ (n + J l) = 1) :
    ∃ (B : ℕ → ℝ) (C : ℝ), Summable (fun j => |B j|) ∧ 0 < ∑' j, B j ∧
      ∀ n, |∑' j, B j * (Γ - γ (n + j))| ≤ C * (Γ - γ n) ^ 2 := by
  have hc : Summable c := hsum.of_abs
  obtain ⟨l0, hl0⟩ : ∃ l0 : Fin d, l0 = ⟨0, hd⟩ := ⟨_, rfl⟩
  refine ⟨marg c l0, ?_⟩
  have hmass := tensor_mass hmono hlim hlt hsum hcp
  -- summability of the marginal
  have hBs : Summable fun j => |marg c l0 j| := by
    have h1 := (fiber_hasSum l0 hsum).summable
    refine Summable.of_nonneg_of_le (fun _ => abs_nonneg _) (fun j => ?_) h1
    unfold marg
    have hnorm : Summable fun J : {J : Fin d → ℕ // J l0 = j} => ‖c J.1‖ :=
      (hsum.comp_injective Subtype.val_injective).congr fun J => (Real.norm_eq_abs _).symm
    have := norm_tsum_le_tsum_norm hnorm
    simpa using this
  -- total mass
  have hA : ∑' j, marg c l0 j = ∑' J, c J := by
    have := marg_hasSum l0 hc (φ := fun _ => (1 : ℝ)) (M := 1) (fun _ => by simp)
    simpa using this.tsum_eq
  have hApos : 0 < ∑' j, marg c l0 j := by
    rw [hA]
    have h1 : 0 < Γ ^ d := by positivity
    by_contra hcon
    push Not at hcon
    nlinarith
  have he0 : 0 ≤ Γ - γ 0 := by linarith [hlt 0]
  obtain ⟨K, hK0, hK⟩ := prod_expand hΓ he0 d
  have hdpos : (0 : ℝ) < d := by exact_mod_cast hd
  have hden : 0 < Γ ^ (d - 1) * d := by positivity
  refine ⟨(∑' J, |c J|) * K / (Γ ^ (d - 1) * d), hBs, hApos, ?_⟩
  intro n
  obtain ⟨e, he⟩ : ∃ e, e = Γ - γ n := ⟨_, rfl⟩
  rw [← he]
  have he1 : 0 ≤ e := by rw [he]; linarith [hlt n]
  have he2 : e ≤ Γ - γ 0 := by rw [he]; linarith [hmono (Nat.zero_le n)]
  have hx : ∀ (J : Fin d → ℕ) (l : Fin d), 0 ≤ Γ - γ (n + J l) ∧ Γ - γ (n + J l) ≤ e := by
    intro J l
    refine ⟨by linarith [hlt (n + J l)], ?_⟩
    rw [he]; linarith [hmono (Nat.le_add_right n (J l))]
  have hpt : ∀ J : Fin d → ℕ, |∏ l, γ (n + J l) -
      (Γ ^ d - Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l)))| ≤ K * e ^ 2 := by
    intro J
    have := hK (fun l => Γ - γ (n + J l)) e he1 he2 (hx J)
    simpa [sub_sub_cancel] using this
  have hφ : ∀ j : ℕ, |Γ - γ (n + j)| ≤ Γ - γ 0 := by
    intro j
    rw [abs_of_nonneg (by linarith [hlt (n + j)])]
    linarith [hmono (Nat.zero_le (n + j))]
  have hS_bd : ∀ J : Fin d → ℕ, |∑ l, (Γ - γ (n + J l))| ≤ d * (Γ - γ 0) := by
    intro J
    rw [abs_of_nonneg (Finset.sum_nonneg fun l _ => (hx J l).1)]
    calc ∑ l, (Γ - γ (n + J l)) ≤ ∑ _l : Fin d, (Γ - γ 0) :=
          Finset.sum_le_sum fun l _ => (hφ (J l)).trans' (le_abs_self _)
      _ = d * (Γ - γ 0) := by
          rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hs1 : Summable fun J => c J * ∏ l, γ (n + J l) := by
    by_contra h
    have := hcp n
    rw [tsum_eq_zero_of_not_summable h] at this
    norm_num at this
  have hs2 : Summable fun J => c J * Γ ^ d := hc.mul_right _
  have hs3 : Summable fun J => c J * (Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l))) := by
    refine Summable.of_norm_bounded (hsum.mul_right (Γ ^ (d - 1) * (d * (Γ - γ 0)))) fun J => ?_
    rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs, abs_mul, abs_of_pos (pow_pos hΓ _)]
    exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (hS_bd J) (pow_pos hΓ _).le)
      (abs_nonneg _)
  -- the residual
  have hr : ∀ J : Fin d → ℕ, ‖c J * ∏ l, γ (n + J l) - (c J * Γ ^ d -
      c J * (Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l))))‖ ≤ |c J| * (K * e ^ 2) := by
    intro J
    have : c J * ∏ l, γ (n + J l) - (c J * Γ ^ d - c J * (Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l)))) =
        c J * (∏ l, γ (n + J l) - (Γ ^ d - Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l)))) := by ring
    rw [this, norm_mul, Real.norm_eq_abs, Real.norm_eq_abs]
    exact mul_le_mul_of_nonneg_left (hpt J) (abs_nonneg _)
  have hsr := hs1.sub (hs2.sub hs3)
  have hsr' : Summable fun J : Fin d → ℕ => ‖c J * ∏ l, γ (n + J l) - (c J * Γ ^ d -
      c J * (Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l))))‖ :=
    Summable.of_nonneg_of_le (fun _ => norm_nonneg _) hr (hsum.mul_right _)
  have hbound := (norm_tsum_le_tsum_norm hsr').trans (hsr'.tsum_le_tsum hr (hsum.mul_right _))
  have hrhs : ∑' J : Fin d → ℕ, |c J| * (K * e ^ 2) = (∑' J, |c J|) * (K * e ^ 2) :=
    tsum_mul_right
  have hlhs : ∑' J : Fin d → ℕ, (c J * ∏ l, γ (n + J l) - (c J * Γ ^ d -
      c J * (Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l))))) =
      ∑' J : Fin d → ℕ, c J * (Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l))) := by
    rw [Summable.tsum_sub hs1 (hs2.sub hs3), Summable.tsum_sub hs2 hs3, hcp n,
      tsum_mul_right, mul_comm, hmass]
    ring
  rw [hrhs, hlhs] at hbound
  -- evaluate the linear term
  have hlin : ∑' J : Fin d → ℕ, c J * (Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l))) =
      Γ ^ (d - 1) * (d * ∑' j, marg c l0 j * (Γ - γ (n + j))) := by
    have e1 : ∀ J : Fin d → ℕ, c J * (Γ ^ (d - 1) * ∑ l, (Γ - γ (n + J l))) =
        Γ ^ (d - 1) * ∑ l, c J * (Γ - γ (n + J l)) := by
      intro J
      rw [← Finset.mul_sum, mul_left_comm]
    have hsl : ∀ l : Fin d, Summable fun J : Fin d → ℕ => c J * (Γ - γ (n + J l)) := by
      intro l
      refine Summable.of_norm_bounded (hsum.mul_right (Γ - γ 0)) fun J => ?_
      rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs]
      exact mul_le_mul_of_nonneg_left (hφ _) (abs_nonneg _)
    simp only [e1]
    rw [tsum_mul_left, Summable.tsum_finsetSum (fun l _ => hsl l)]
    congr 1
    have e2 : ∀ l : Fin d, ∑' J : Fin d → ℕ, c J * (Γ - γ (n + J l)) =
        ∑' j, marg c l0 j * (Γ - γ (n + j)) := by
      intro l
      rw [← (marg_hasSum l hc hφ).tsum_eq]
      exact tsum_congr fun j => by rw [marg_symm hsymm l l0 j]
    simp only [e2, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [hlin] at hbound
  rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_of_pos (pow_pos hΓ _), abs_of_pos hdpos] at hbound
  rw [show (∑' J, |c J|) * K / (Γ ^ (d - 1) * d) * e ^ 2 =
      ((∑' J, |c J|) * (K * e ^ 2)) / (Γ ^ (d - 1) * d) by ring, le_div_iff₀ hden]
  nlinarith [abs_nonneg (∑' j, marg c l0 j * (Γ - γ (n + j)))]


theorem oddCount_succ (w : ℕ → Bool) (n : ℕ) :
    oddCount w (n + 1) = oddCount w n + (blockBits w n).count true := by
  unfold oddCount blockBits
  rw [show 4 * (n + 1) = 4 * n + 4 by ring, List.range_add, List.map_append, List.count_append]
  simp [List.map_map, Function.comp_def]

theorem carry_le : ∀ l : List Bool, carry l ≤ 6 ^ l.length := by
  intro l
  induction l with
  | nil => simp [carry]
  | cons x t ih =>
    simp only [carry, List.length_cons]
    have h3 : 3 ^ t.count true ≤ 6 ^ t.length := by
      calc 3 ^ t.count true ≤ 3 ^ t.length := Nat.pow_le_pow_right (by norm_num) (List.count_le_length)
        _ ≤ 6 ^ t.length := Nat.pow_le_pow_left (by norm_num) _
    split_ifs
    · rw [pow_succ]; omega
    · rw [pow_succ]; omega

theorem blockBits_length (w : ℕ → Bool) (n : ℕ) : (blockBits w n).length = 4 := by
  simp [blockBits]

theorem seriesH_nonneg (w : ℕ → Bool) (n : ℕ) : 0 ≤ seriesH w n := by
  unfold seriesH
  positivity


/-- the window combination whose finitely many values determine the recurrence -/
noncomputable def winSum (D : ℕ) (P : Polynomial ℂ) (W : ℕ → List Bool) : ℂ :=
  ∑ m ∈ Finset.range (D + 1), P.coeff m * 16 ^ m * (carry (W m) : ℂ) /
    3 ^ (∑ i ∈ Finset.range (m + 1), (W i).count true)

theorem oddCount_window (w : ℕ → Bool) (n m : ℕ) :
    oddCount w (n + m + 1) =
      oddCount w n + ∑ i ∈ Finset.range (m + 1), (blockBits w (n + i)).count true := by
  induction m with
  | zero => simp [oddCount_succ]
  | succ m ih =>
    rw [show n + (m + 1) + 1 = (n + m + 1) + 1 by ring, oddCount_succ, ih,
      Finset.sum_range_succ _ (m + 1)]
    rw [show n + (m + 1) = n + m + 1 by ring]
    ring

theorem window_identity (w : ℕ → Bool) (D : ℕ) (P : Polynomial ℂ) (n : ℕ) :
    ∑ m ∈ Finset.range (D + 1), P.coeff m * ((seriesH w (n + m) : ℝ) : ℂ) =
      ((16 : ℂ) ^ n / 3 ^ oddCount w n) * winSum D P (fun i => blockBits w (n + i)) := by
  unfold winSum
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun m _ => ?_
  have h1 : ((seriesH w (n + m) : ℝ) : ℂ) = (16 : ℂ) ^ n / 3 ^ oddCount w n *
      (16 ^ m * (blockCarry w (n + m) : ℂ) /
        3 ^ (∑ i ∈ Finset.range (m + 1), (blockBits w (n + i)).count true)) := by
    unfold seriesH
    push_cast
    rw [oddCount_window, pow_add, pow_add (3 : ℂ)]
    have : (3 : ℂ) ^ oddCount w n ≠ 0 := pow_ne_zero _ (by norm_num)
    have : (3 : ℂ) ^ (∑ i ∈ Finset.range (m + 1), (blockBits w (n + i)).count true) ≠ 0 :=
      pow_ne_zero _ (by norm_num)
    field_simp
  rw [h1]
  unfold blockCarry
  ring

theorem winSum_congr {D : ℕ} {P : Polynomial ℂ} {W W' : ℕ → List Bool}
    (h : ∀ i ≤ D, W i = W' i) : winSum D P W = winSum D P W' := by
  unfold winSum
  refine Finset.sum_congr rfl fun m hm => ?_
  have hm' : m ≤ D := by simpa [Nat.lt_succ_iff] using hm
  rw [h m hm']
  congr 2
  refine Finset.sum_congr rfl fun i hi => ?_
  have : i ≤ m := by simpa [Nat.lt_succ_iff] using hi
  rw [h i (this.trans hm')]

theorem winSum_finite (w : ℕ → Bool) (D : ℕ) (P : Polynomial ℂ) :
    {z : ℂ | ∃ n, z = winSum D P (fun i => blockBits w (n + i))}.Finite := by
  refine ((Set.Finite.pi (t := fun _ : Fin (D + 1) => {l : List Bool | l.length = 4})
    (fun _ => List.finite_length_eq Bool 4)).image
    (fun f => winSum D P (fun i => if h : i < D + 1 then f ⟨i, h⟩ else []))).subset ?_
  rintro z ⟨n, rfl⟩
  refine ⟨fun i : Fin (D + 1) => blockBits w (n + i), ?_, ?_⟩
  · intro i _
    exact blockBits_length w _
  · refine winSum_congr fun i hi => ?_
    simp [Nat.lt_succ_of_le hi]


/-- the scale `s_n = 16^n / 3^(O_n)` -/
noncomputable def scaleS (w : ℕ → Bool) (n : ℕ) : ℝ := (16 : ℝ) ^ n / 3 ^ oddCount w n

theorem scaleS_pos (w : ℕ → Bool) (n : ℕ) : 0 < scaleS w n := by
  unfold scaleS; positivity

theorem seriesH_window (w : ℕ → Bool) (n i : ℕ) :
    (seriesH w (n + i) : ℝ) = scaleS w n * (16 ^ i * (blockCarry w (n + i) : ℝ) /
      3 ^ (∑ j ∈ Finset.range (i + 1), (blockBits w (n + j)).count true)) := by
  unfold seriesH scaleS
  push_cast
  rw [oddCount_window, pow_add, pow_add (3 : ℝ)]
  field_simp

theorem seriesH_le_scale (w : ℕ → Bool) (n i : ℕ) :
    (seriesH w (n + i) : ℝ) ≤ scaleS w n * (16 ^ i * 1296) := by
  rw [seriesH_window]
  refine mul_le_mul_of_nonneg_left ?_ (scaleS_pos w n).le
  have h1 : (blockCarry w (n + i) : ℝ) ≤ 1296 := by
    have := carry_le (blockBits w (n + i))
    rw [blockBits_length] at this
    unfold blockCarry
    exact_mod_cast this.trans (by norm_num)
  have h3 : (1 : ℝ) ≤ 3 ^ (∑ j ∈ Finset.range (i + 1), (blockBits w (n + j)).count true) :=
    one_le_pow₀ (by norm_num)
  calc (16 : ℝ) ^ i * (blockCarry w (n + i) : ℝ) / 3 ^ (∑ j ∈ Finset.range (i + 1),
        (blockBits w (n + j)).count true)
      ≤ 16 ^ i * (blockCarry w (n + i) : ℝ) := div_le_self (by positivity) h3
    _ ≤ 16 ^ i * 1296 := mul_le_mul_of_nonneg_left h1 (by positivity)

theorem exists_min_norm (S : Set ℂ) (hS : S.Finite) :
    ∃ μ : ℝ, 0 < μ ∧ ∀ z ∈ S, z ≠ 0 → μ ≤ ‖z‖ := by
  by_cases hne : (hS.toFinset.filter (· ≠ 0)).Nonempty
  · obtain ⟨z0, hz0, hmin⟩ := Finset.exists_min_image _ (fun z : ℂ => ‖z‖) hne
    simp only [Finset.mem_filter, Set.Finite.mem_toFinset] at hz0 hmin
    refine ⟨‖z0‖, norm_pos_iff.mpr hz0.2, fun z hz hz0' => hmin z ⟨hz, hz0'⟩⟩
  · refine ⟨1, one_pos, fun z hz hz0 => ?_⟩
    exact absurd ⟨z, by simpa using ⟨hz, hz0⟩⟩ hne


/-- the finite alphabet forces the quadratically small recurrence to vanish -/
theorem eventually_zero (w : ℕ → Bool) (P : Polynomial ℂ) {ε : ℕ → ℝ} (hpos : ∀ n, 0 < ε n)
    (hlim : Tendsto ε atTop (𝓝 0)) (hh : ∀ n, (seriesH w n : ℝ) = ε n - ε (n + 1))
    {K0 : ℕ} {δ : ℝ} {N0 : ℕ} (hK0 : 1 ≤ K0) (hδ : 0 < δ)
    (hcon : ∀ n ≥ N0, ε (n + K0) ≤ (1 - δ) * ε n) {Kb : ℝ}
    (hPb : ∀ n ≥ N0, ‖∑ m ∈ Finset.range (P.natDegree + 1), P.coeff m * (ε (n + m) : ℂ)‖ ≤
      Kb * ε n ^ 2) :
    ∃ N', ∀ n ≥ N', ∑ m ∈ Finset.range (P.natDegree + 1),
      P.coeff m * ((seriesH w (n + m) : ℝ) : ℂ) = 0 := by
  have hKb : 0 ≤ Kb := by
    have := (norm_nonneg _).trans (hPb N0 le_rfl)
    have h2 : 0 < ε N0 ^ 2 := by have := hpos N0; positivity
    by_contra h
    push Not at h
    nlinarith
  have hanti : ∀ n, ε (n + 1) ≤ ε n := by
    intro n
    have := seriesH_nonneg w n
    have h2 : (0 : ℝ) ≤ (seriesH w n : ℝ) := by exact_mod_cast this
    rw [hh n] at h2
    linarith
  -- the lower bound `s_n ≥ cc ε_n`
  obtain ⟨cc, hcc, hscale⟩ : ∃ cc : ℝ, 0 < cc ∧ ∀ n ≥ N0, cc * ε n ≤ scaleS w n := by
    refine ⟨δ / (K0 * (16 ^ K0 * 1296)), by positivity, fun n hn => ?_⟩
    have hsum : δ * ε n ≤ ∑ i ∈ Finset.range K0, (seriesH w (n + i) : ℝ) := by
      have : ∑ i ∈ Finset.range K0, (seriesH w (n + i) : ℝ) = ε n - ε (n + K0) := by
        simp only [hh]
        simpa [add_assoc] using Finset.sum_range_sub' (fun i => ε (n + i)) K0
      rw [this]
      have := hcon n hn
      linarith
    obtain ⟨i, hi, hile⟩ := Finset.exists_le_of_sum_le (s := Finset.range K0)
      (f := fun _ => δ / K0 * ε n) (g := fun i => (seriesH w (n + i) : ℝ))
      (Finset.nonempty_range_iff.mpr (by omega)) (by
        rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
        have : (K0 : ℝ) ≠ 0 := by positivity
        calc (K0 : ℝ) * (δ / K0 * ε n) = δ * ε n := by field_simp
          _ ≤ _ := hsum)
    have h1 := seriesH_le_scale w n i
    have h2 : (16 : ℝ) ^ i ≤ 16 ^ K0 := pow_le_pow_right₀ (by norm_num) (Finset.mem_range.mp hi).le
    have h3 : δ / K0 * ε n ≤ scaleS w n * (16 ^ K0 * 1296) :=
      hile.trans (h1.trans (mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_right h2 (by norm_num)) (scaleS_pos w n).le))
    rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)] at h3
    have hK : (0 : ℝ) < K0 := by exact_mod_cast hK0
    rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    nlinarith [hpos n, scaleS_pos w n]
  -- the finite set of values
  obtain ⟨μ, hμ, hμmin⟩ := exists_min_norm _ (winSum_finite w P.natDegree P)
  have hev : ∀ᶠ n in atTop, 2 * Kb / cc * ε n < μ := by
    have h1 := hlim.const_mul (2 * Kb / cc)
    rw [mul_zero] at h1
    exact h1.eventually (gt_mem_nhds hμ)
  obtain ⟨N1, hN1⟩ := eventually_atTop.mp hev
  refine ⟨max N0 N1, fun n hn => ?_⟩
  have hn0 : N0 ≤ n := (le_max_left _ _).trans hn
  have hn1 : N1 ≤ n := (le_max_right _ _).trans hn
  rw [window_identity]
  -- the polynomial combination of the `h`'s is quadratically small
  have hval : ‖∑ m ∈ Finset.range (P.natDegree + 1), P.coeff m * ((seriesH w (n + m) : ℝ) : ℂ)‖ ≤
      2 * Kb * ε n ^ 2 := by
    have e1 : ∑ m ∈ Finset.range (P.natDegree + 1), P.coeff m * ((seriesH w (n + m) : ℝ) : ℂ) =
        ∑ m ∈ Finset.range (P.natDegree + 1), P.coeff m * (ε (n + m) : ℂ) -
        ∑ m ∈ Finset.range (P.natDegree + 1), P.coeff m * (ε (n + 1 + m) : ℂ) := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun m _ => ?_
      rw [hh, show n + 1 + m = n + m + 1 by ring]
      push_cast
      ring
    rw [e1]
    have b1 := hPb n hn0
    have b2 := hPb (n + 1) (by omega)
    have h3 : ε (n + 1) ^ 2 ≤ ε n ^ 2 := pow_le_pow_left₀ (hpos _).le (hanti n) 2
    calc _ ≤ ‖∑ m ∈ Finset.range (P.natDegree + 1), P.coeff m * (ε (n + m) : ℂ)‖ +
          ‖∑ m ∈ Finset.range (P.natDegree + 1), P.coeff m * (ε (n + 1 + m) : ℂ)‖ := norm_sub_le _ _
      _ ≤ Kb * ε n ^ 2 + Kb * ε (n + 1) ^ 2 := add_le_add b1 b2
      _ ≤ 2 * Kb * ε n ^ 2 := by nlinarith
  by_contra hne
  have hV : winSum P.natDegree P (fun i => blockBits w (n + i)) ≠ 0 := by
    intro h0; apply hne; rw [h0, mul_zero]
  have hmu := hμmin _ ⟨n, rfl⟩ hV
  rw [window_identity, norm_mul] at hval
  have hs : ‖((16 : ℂ) ^ n / 3 ^ oddCount w n)‖ = scaleS w n := by
    unfold scaleS
    rw [norm_div, norm_pow, norm_pow]
    simp
  rw [hs] at hval
  have h4 := hN1 n hn1
  have h5 := hscale n hn0
  have hεn := hpos n
  obtain ⟨V, hVdef⟩ : ∃ V, V = ‖winSum P.natDegree P fun i => blockBits w (n + i)‖ := ⟨_, rfl⟩
  rw [← hVdef] at hval hmu
  have hV0 : 0 ≤ V := by rw [hVdef]; exact norm_nonneg _
  have h6 : μ * (cc * ε n) ≤ 2 * Kb * ε n ^ 2 := by
    calc μ * (cc * ε n) ≤ V * (cc * ε n) := mul_le_mul_of_nonneg_right hmu (by positivity)
      _ ≤ V * scaleS w n := mul_le_mul_of_nonneg_left h5 hV0
      _ = scaleS w n * V := by ring
      _ ≤ _ := hval
  have h7 : 2 * Kb * ε n < μ * cc := by
    have e : 2 * Kb / cc * ε n * cc = 2 * Kb * ε n := by field_simp
    calc 2 * Kb * ε n = 2 * Kb / cc * ε n * cc := e.symm
      _ < μ * cc := mul_lt_mul_of_pos_right h4 hcc
  nlinarith


theorem claim : statement := by
  intro w m Γ hinf hlim hΓ d hd c hsymm hsum hcp
  have hh0 : ∀ n, 0 ≤ (seriesH w n : ℝ) := fun n => by exact_mod_cast seriesH_nonneg w n
  have hγs : ∀ n, gammaSeq w m (n + 1) = gammaSeq w m n + (seriesH w n : ℝ) := by
    intro n
    unfold gammaSeq
    rw [Finset.sum_range_succ]
    ring
  have hmono : Monotone (gammaSeq w m) :=
    monotone_nat_of_le_succ fun n => by rw [hγs]; linarith [hh0 n]
  have hle : ∀ n, gammaSeq w m n ≤ Γ := fun n => hmono.ge_of_tendsto hlim n
  have hhpos : ∀ n, ∃ k, n ≤ k ∧ 0 < (seriesH w k : ℝ) := by
    intro n
    obtain ⟨k, hk, hkn⟩ := hinf.exists_gt n
    refine ⟨k, hkn.le, ?_⟩
    have h1 : 0 < seriesH w k := lt_of_le_of_ne (seriesH_nonneg w k) (Ne.symm hk)
    exact_mod_cast h1
  have hlt : ∀ n, gammaSeq w m n < Γ := by
    intro n
    obtain ⟨k, hk, hkpos⟩ := hhpos n
    calc gammaSeq w m n ≤ gammaSeq w m k := hmono hk
      _ < gammaSeq w m (k + 1) := by rw [hγs]; linarith
      _ ≤ Γ := hle _
  obtain ⟨ε, hε⟩ : ∃ ε : ℕ → ℝ, ε = fun n => Γ - gammaSeq w m n := ⟨_, rfl⟩
  have hεpos : ∀ n, 0 < ε n := fun n => by rw [hε]; simp [hlt n]
  have hh : ∀ n, (seriesH w n : ℝ) = ε n - ε (n + 1) := by
    intro n; rw [hε]; simp only; rw [hγs]; ring
  have hεanti : ∀ n, ε (n + 1) ≤ ε n := fun n => by linarith [hh n, hh0 n]
  have hεlim : Tendsto ε atTop (𝓝 0) := by
    rw [hε]
    have := (tendsto_const_nhds (x := Γ)).sub hlim
    simpa using this
  obtain ⟨B, C, hB, hA, hbd⟩ := tensor_linear hmono hlim hΓ hlt hd hsymm hsum hcp
  have hbd' : ∀ n, |∑' j, B j * ε (n + j)| ≤ C * ε n ^ 2 := by
    intro n; rw [hε]; exact hbd n
  obtain ⟨K0, δ, N0, hK0, hδ0, hδ1, hcon⟩ :=
    contraction hεpos hεanti hεlim hB (A := ∑' j, B j) rfl hA hbd'
  obtain ⟨ρ, hρ0, hρ1, Cρ, hCρ, hdec⟩ := geom_decay hεpos hεanti hK0 hδ0 hδ1 hcon
  obtain ⟨P, cs, hP, hcs, hco⟩ := exists_poly_series hB hA.ne' hρ0 hρ1
  obtain ⟨Kb, hKb⟩ := poly_bound hεpos hB hρ0 hρ1 hdec hcs hco hbd'
  obtain ⟨N', hN'⟩ := eventually_zero w P hεpos hεlim hh hK0 hδ0 hcon hKb
  -- a rational recurrence
  have hp : (fun m : Fin (P.natDegree + 1) => P.coeff m) ≠ 0 := by
    intro h0
    apply hP
    ext k
    by_cases hk : k ≤ P.natDegree
    · simpa using congrFun h0 ⟨k, Nat.lt_succ_of_le hk⟩
    · simp [Polynomial.coeff_eq_zero_of_natDegree_lt (not_le.mp hk)]
  have hrec : ∀ n ≥ N', ∑ m : Fin (P.natDegree + 1), P.coeff m * ((seriesH w (n + m) : ℚ) : ℂ) = 0 := by
    intro n hn
    have := hN' n hn
    rw [← Fin.sum_univ_eq_sum_range (fun m => P.coeff m * ((seriesH w (n + m) : ℝ) : ℂ))] at this
    simpa using this
  obtain ⟨w', hw', hrec'⟩ := rat_rec_of_complex (fun n => seriesH w n) P.natDegree N'
    (fun m => P.coeff m) hp hrec
  exact rational_of_rec (fun n => seriesH w n) P.natDegree N' w' hw' hrec'

end Collatz.L12949
