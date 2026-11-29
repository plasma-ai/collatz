/-
Collatz/SpinePotential/L12945_BoundedAnalyticCostConsumer/Proof.lean --
proof of claim L12945.

Wiki claim: wiki/theory/spine_potential/paid_excursion/L12945_bounded_analytic_cost_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit estimates: `sigma(m) = ∞` gives `16^n ≤ 3^(O_n)`
  (`pow_le_three`), and the carry of a four-step word is at most 65
  (`carry_le`), so `0 ≤ g_n ≤ 65 / 16^(n+1)` (`seriesG_bounds`) and
  `Y_n 16^n ≤ m + 5 n` (`seriesY_bounds`).
* Normalization: an admissible relation `c` with cost at most `C` gives
  the vector `a_j = c_j 3^(O_j) / S` with `|a_j| r^j ≤ C`,
  `sum_j a_j g_(i+j) = 0` for `i < h` and `sum_j a_j Y_j = 1`
  (`normVec_data`).
* Compactness: bounded cost at unbounded heights gives, by Tychonoff
  on the boxes `|a_j| ≤ C r^(-j)` and dominated convergence (the tail
  estimates of the prose), a limit vector with the relations at every
  height and source pairing 1 (`limit_vector`).
* Analytic annihilator (`analytic_annihilator`): the series
  `F(z) = sum a_j z^j` is analytic on `|z| < r` and nonzero; Mathlib's
  zero extraction on the closed disc of radius `R`, `1/16 < R < r`, gives
  `F = P H` with a polynomial `P` and a zero-free analytic `H`
  (`factor_zeros`). The Taylor coefficients of `1/H` decay beyond
  `1/16` (`tc_bound`), and the coefficient algebra gives
  `P = F * (1/H)` as power series (`tc_mul`). Pairing against `g` is
  killed on truncations of `1/H` (`ann_mul_trunc`) and the tails are
  small in the weighted norm (`pair_mul_eq_zero`), so the polynomial
  `P` annihilates `g`: `sum_k P_k g_(i+k) = 0`.
* Rationality: a complex recurrence for the rational sequence `g`
  descends to a rational one (`rational_descent`, a `ℚ`-basis of the
  span of the coefficients), and a rational recurrence gives
  `Q G = P` (`rational_of_recurrence`).
* `claim`: the first conjunct is `rational_of_bounded`; for the second,
  unbounded bounded-cost heights would make `G` rational, contradicting
  `Collatz.L11424.claim`, so the cost at every large height exceeds any
  constant, and the `ℝ≥0∞` infimum tends to `⊤`.
-/
import Mathlib
import Collatz.SpinePotential.L12945_BoundedAnalyticCostConsumer.Statement
import Collatz.SpinePotential.L11424_NonrationalNormalizedSurvivor.Proof

namespace Collatz.L12945

open Filter Topology

open Collatz.L11424 (sigma blockX blockO blockB seriesY seriesG IsRationalSeries carry Word
  sigma_top_bound blockB_eq seriesY_succ)

theorem carry_le (w : Word) : carry w ≤ 65 := by
  revert w
  decide +kernel

theorem pow_le_three (m : ℕ) (hs : sigma m = ⊤) (n : ℕ) : 16 ^ n ≤ 3 ^ blockO m n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [blockO, oddSteps]
  · have := sigma_top_bound m hs (4 * n) (by omega)
    have h16 : (2 : ℕ) ^ (4 * n) = 16 ^ n := by
      rw [pow_mul]; norm_num
    rw [h16] at this
    exact this

theorem blockB_bounds (m n : ℕ) : 0 ≤ blockB m n ∧ blockB m n ≤ 65 := by
  rw [blockB_eq]
  exact ⟨by positivity, by exact_mod_cast carry_le _⟩

theorem seriesG_bounds (m : ℕ) (hs : sigma m = ⊤) (n : ℕ) :
    0 ≤ seriesG m n ∧ seriesG m n ≤ 65 * (1 / 16 : ℚ) ^ (n + 1) := by
  have h1 := blockB_bounds m n
  have h2 : (16 : ℚ) ^ (n + 1) ≤ 3 ^ blockO m (n + 1) := by exact_mod_cast pow_le_three m hs (n + 1)
  have h3 : (0 : ℚ) < 16 ^ (n + 1) := by positivity
  have hb0 : (0 : ℚ) ≤ blockB m n := by exact_mod_cast h1.1
  have hb1 : (blockB m n : ℚ) ≤ 65 := by exact_mod_cast h1.2
  unfold seriesG
  refine ⟨by positivity, ?_⟩
  rw [div_le_iff₀ (by positivity), one_div, inv_pow]
  calc (blockB m n : ℚ) ≤ 65 := hb1
    _ = 65 * (16 ^ (n + 1))⁻¹ * 16 ^ (n + 1) := by field_simp
    _ ≤ 65 * (16 ^ (n + 1))⁻¹ * 3 ^ blockO m (n + 1) :=
        mul_le_mul_of_nonneg_left h2 (by positivity)

theorem seriesY_bounds (m : ℕ) (hs : sigma m = ⊤) (n : ℕ) :
    0 ≤ seriesY m n ∧ seriesY m n * 16 ^ n ≤ m + 5 * n := by
  induction n with
  | zero => simp [seriesY, blockX, blockO, oddSteps]
  | succ n ih =>
    have hY := seriesY_succ m n
    obtain ⟨hg0, hg1⟩ := seriesG_bounds m hs n
    have hY0 : 0 ≤ seriesY m (n + 1) := by
      unfold seriesY; positivity
    refine ⟨hY0, ?_⟩
    have h16 : (0 : ℚ) < 16 ^ n := by positivity
    have hg2 : seriesG m n * 16 ^ n ≤ 65 / 16 := by
      calc seriesG m n * 16 ^ n ≤ 65 * (1 / 16 : ℚ) ^ (n + 1) * 16 ^ n :=
            mul_le_mul_of_nonneg_right hg1 h16.le
        _ = 65 / 16 := by
            rw [pow_succ, one_div, inv_pow]; field_simp
    have : seriesY m (n + 1) * 16 ^ (n + 1) = seriesY m n * 16 ^ n + seriesG m n * 16 ^ n := by
      rw [pow_succ]
      linear_combination (16 : ℚ) ^ n * hY
    rw [this]
    push_cast
    linarith [ih.2]

theorem seriesG_real_bound (m : ℕ) (hs : sigma m = ⊤) (n : ℕ) :
    |((seriesG m n : ℚ) : ℝ)| ≤ (65 / 16 : ℝ) * (1 / 16 : ℝ) ^ n := by
  obtain ⟨h0, h1⟩ := seriesG_bounds m hs n
  have h0' : (0 : ℝ) ≤ ((seriesG m n : ℚ) : ℝ) := by exact_mod_cast h0
  have h1' : ((seriesG m n : ℚ) : ℝ) ≤ 65 * (1 / 16 : ℝ) ^ (n + 1) := by
    have := (Rat.cast_le (K := ℝ)).2 h1
    push_cast at this
    exact this
  rw [abs_of_nonneg h0']
  calc _ ≤ 65 * (1 / 16 : ℝ) ^ (n + 1) := h1'
    _ = _ := by rw [pow_succ]; ring

theorem seriesY_real_bound (m : ℕ) (hs : sigma m = ⊤) (n : ℕ) :
    |((seriesY m n : ℚ) : ℝ)| ≤ ((m : ℝ) + 5) * ((n : ℝ) + 1) * (1 / 16 : ℝ) ^ n := by
  obtain ⟨h0, h1⟩ := seriesY_bounds m hs n
  have h0' : (0 : ℝ) ≤ ((seriesY m n : ℚ) : ℝ) := by exact_mod_cast h0
  have h1' : ((seriesY m n : ℚ) : ℝ) * 16 ^ n ≤ m + 5 * n := by exact_mod_cast h1
  rw [abs_of_nonneg h0']
  have h16 : (0 : ℝ) < 16 ^ n := by positivity
  have hm : (0 : ℝ) ≤ m := Nat.cast_nonneg m
  have hn : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  rw [one_div, inv_pow, ← div_eq_mul_inv, le_div_iff₀ h16]
  nlinarith [mul_nonneg hm hn]


/-- Taylor coefficients at `0`. -/
noncomputable def tc (f : ℂ → ℂ) (n : ℕ) : ℂ :=
  iteratedDeriv n f 0 / n.factorial

theorem tc_mul {f g : ℂ → ℂ} (hf : AnalyticAt ℂ f 0) (hg : AnalyticAt ℂ g 0) :
    PowerSeries.mk (tc (fun z => f z * g z)) =
      PowerSeries.mk (tc f) * PowerSeries.mk (tc g) := by
  ext n
  simp only [tc, PowerSeries.coeff_mk, PowerSeries.coeff_mul]
  rw [show (fun z => f z * g z) = f * g from rfl,
    iteratedDeriv_mul hf.contDiffAt hg.contDiffAt, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk,
    Finset.sum_div]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [Nat.cast_choose _ (by grind)]
  field_simp [Nat.factorial_ne_zero]

theorem tc_congr {f g : ℂ → ℂ} (h : f =ᶠ[𝓝 0] g) : tc f = tc g := by
  funext n
  simp only [tc, h.iteratedDeriv_eq]

theorem tc_one : PowerSeries.mk (tc (fun _ => (1:ℂ))) = 1 := by
  ext n
  simp [tc, iteratedDeriv_const]
  rcases n with _ | n <;> simp


theorem tc_bound {f : ℂ → ℂ} {R ρ : ℝ} (hf : DifferentiableOn ℂ f (Metric.ball 0 R))
    (hρ0 : 0 ≤ ρ) (hρ : ρ < R) : ∃ M : ℝ, ∀ n, ‖tc f n‖ * ρ ^ n ≤ M := by
  have hz : (ρ : ℂ) ∈ Metric.ball (0 : ℂ) R := by
    simpa [abs_of_nonneg hρ0] using hρ
  have h := Complex.hasSum_taylorSeries_on_ball hf hz
  have h0 := h.summable.tendsto_atTop_zero
  have hb := h0.norm.bddAbove_range
  obtain ⟨M, hM⟩ := hb
  refine ⟨M, fun n => ?_⟩
  have := hM ⟨n, rfl⟩
  convert this using 1
  simp [tc, norm_pow, abs_of_nonneg hρ0, div_eq_inv_mul, smul_eq_mul]
  ring

theorem ofScalars_analytic {a : ℕ → ℂ} {r C : ℝ} (hr : 0 < r) (ha : ∀ j, ‖a j‖ * r ^ j ≤ C) :
    DifferentiableOn ℂ (FormalMultilinearSeries.ofScalars ℂ a).sum (Metric.ball 0 r) ∧
      tc (FormalMultilinearSeries.ofScalars ℂ a).sum = a := by
  set p := FormalMultilinearSeries.ofScalars ℂ a with hp
  have hrad : (r.toNNReal : ENNReal) ≤ p.radius := by
    apply p.le_radius_of_bound C
    intro n
    simpa [hp, FormalMultilinearSeries.ofScalars_norm, Real.coe_toNNReal r hr.le] using ha n
  have hpos : 0 < p.radius := lt_of_lt_of_le (by simpa using hr) hrad
  have hball := p.hasFPowerSeriesOnBall hpos
  have han : AnalyticOnNhd ℂ p.sum (Metric.eball 0 p.radius) := by
    simpa using p.analyticOnNhd
  have hsub : Metric.ball (0:ℂ) r ⊆ Metric.eball 0 p.radius := by
    intro z hz
    rw [Metric.mem_eball]
    have : edist z 0 < ENNReal.ofReal r := by
      rw [edist_dist, ENNReal.ofReal_lt_ofReal_iff hr]; simpa using hz
    refine lt_of_lt_of_le this ?_
    exact hrad
  refine ⟨(han.mono hsub).differentiableOn, ?_⟩
  have h1 : HasFPowerSeriesAt p.sum p 0 := hball.hasFPowerSeriesAt
  have h2 := (han 0 (by simpa using hpos)).hasFPowerSeriesAt
  have h3 := h1.eq_formalMultilinearSeries h2
  funext n
  have := congrArg (fun q : FormalMultilinearSeries ℂ ℂ ℂ => q.coeff n) h3
  simpa [tc, hp] using this.symm


theorem iteratedDeriv_polyEval (p : Polynomial ℂ) (n : ℕ) :
    iteratedDeriv n (fun z => p.eval z) = fun z => (Polynomial.derivative^[n] p).eval z := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [iteratedDeriv_succ, ih]
    funext z
    rw [Function.iterate_succ_apply', Polynomial.deriv]

theorem tc_polyEval (p : Polynomial ℂ) :
    PowerSeries.mk (tc (fun z => p.eval z)) = (p : PowerSeries ℂ) := by
  ext n
  simp only [tc, PowerSeries.coeff_mk, Polynomial.coeff_coe, iteratedDeriv_polyEval]
  rw [← Polynomial.coeff_zero_eq_eval_zero, Polynomial.coeff_iterate_derivative]
  simp [Nat.descFactorial_self, nsmul_eq_mul]
  rw [mul_div_cancel_left₀ _ (by exact_mod_cast Nat.factorial_ne_zero n)]

theorem tc_zero : tc (fun _ => (0 : ℂ)) = 0 := by
  funext n
  simp [tc]



theorem factor_zeros {F : ℂ → ℂ} {r R : ℝ} (hR0 : 0 < R) (hR : R < r)
    (hF : AnalyticOnNhd ℂ F (Metric.ball 0 r)) (hne : analyticOrderAt F 0 ≠ ⊤) :
    ∃ (p : Polynomial ℂ) (H : ℂ → ℂ), p ≠ 0 ∧ DifferentiableOn ℂ H (Metric.ball 0 R) ∧
      (∀ z ∈ Metric.ball (0 : ℂ) R, H z ≠ 0) ∧ AnalyticAt ℂ H 0 ∧
      ∀ᶠ z in 𝓝 (0 : ℂ), F z = p.eval z * H z := by
  classical
  set U : Set ℂ := Metric.closedBall 0 R with hU
  have hUc : IsCompact U := isCompact_closedBall 0 R
  have hsub : U ⊆ Metric.ball 0 r := Metric.closedBall_subset_ball hR
  have hFU : AnalyticOnNhd ℂ F U := hF.mono hsub
  have h0ball : (0 : ℂ) ∈ Metric.ball (0 : ℂ) r := by simpa using hR0.trans hR
  have hord : ∀ u : U, meromorphicOrderAt F u ≠ ⊤ := by
    intro u
    rw [(hFU u u.2).meromorphicOrderAt_eq]
    have := hF.analyticOrderAt_ne_top_of_isPreconnected (Metric.isConnected_ball (hR0.trans hR)).isPreconnected
      h0ball (hsub u.2) hne
    simpa using this
  have hfin : (MeromorphicOn.divisor F U).support.Finite :=
    (MeromorphicOn.divisor F U).finiteSupport hUc
  obtain ⟨H, hHan, hHne, hEq⟩ := hFU.meromorphicOn.extract_zeros_poles hord hfin
  set D := MeromorphicOn.divisor F U with hD
  have hDnn : ∀ u, 0 ≤ D u := fun u => MeromorphicOn.AnalyticOnNhd.divisor_nonneg hFU u
  refine ⟨∏ u ∈ hfin.toFinset, (Polynomial.X - Polynomial.C u) ^ (D u).toNat, H, ?_, ?_, ?_, ?_, ?_⟩
  · exact Finset.prod_ne_zero_iff.2 fun u _ => pow_ne_zero _ (Polynomial.X_sub_C_ne_zero u)
  · exact (hHan.differentiableOn).mono Metric.ball_subset_closedBall
  · intro z hz
    exact hHne ⟨z, Metric.ball_subset_closedBall hz⟩
  · exact hHan 0 (by simpa [hU] using hR0.le)
  · have h0U : (0 : ℂ) ∈ U := by simpa [hU] using hR0.le
    have hAcc : AccPt (0 : ℂ) (Filter.principal U) := by
      rw [accPt_iff_frequently_nhdsNE]
      exact (Filter.Eventually.filter_mono nhdsWithin_le_nhds (Metric.closedBall_mem_nhds (0 : ℂ) hR0)).frequently
    have hP : ∀ z : ℂ, (∏ᶠ u, (· - u) ^ D u) z =
        (∏ u ∈ hfin.toFinset, (Polynomial.X - Polynomial.C u) ^ (D u).toNat).eval z := by
      intro z
      rw [Function.FactorizedRational.finprod_eq_fun hfin]
      have hsup : (fun u => (z - u) ^ D u).mulSupport ⊆ hfin.toFinset := by
        intro u hu
        by_contra hu'
        apply hu
        have : D u = 0 := by simpa using hu'
        simp [this]
      show ∏ᶠ u, (z - u) ^ D u = _
      rw [finprod_eq_prod_of_mulSupport_subset _ hsup, Polynomial.eval_prod]
      refine Finset.prod_congr rfl fun u _ => ?_
      rw [Polynomial.eval_pow, Polynomial.eval_sub, Polynomial.eval_X, Polynomial.eval_C,
        ← zpow_natCast, Int.toNat_of_nonneg (hDnn u)]
    have hmP : MeromorphicAt (∏ᶠ u, (· - u) ^ D u) 0 :=
      (Function.FactorizedRational.meromorphicNFOn D U).meromorphicOn 0 h0U
    have hev : F =ᶠ[𝓝[≠] (0 : ℂ)] (∏ᶠ u, (· - u) ^ D u) • H :=
      (hFU.meromorphicOn 0 h0U).eventuallyEq_nhdsNE_of_eventuallyEq_codiscreteWithin
        (hmP.smul (hHan 0 h0U).meromorphicAt) h0U hAcc hEq
    set p := ∏ u ∈ hfin.toFinset, (Polynomial.X - Polynomial.C u) ^ (D u).toNat with hp
    have hev' : ∀ᶠ z in 𝓝[≠] (0 : ℂ), F z = p.eval z * H z := by
      filter_upwards [hev] with z hz
      rw [hz]
      simp [hP z]
    have hFc : ContinuousAt F 0 := (hFU 0 h0U).continuousAt
    have hGc : ContinuousAt (fun z => p.eval z * H z) 0 :=
      (p.continuous.continuousAt).mul (hHan 0 h0U).continuousAt
    have h00 : F 0 = p.eval 0 * H 0 :=
      tendsto_nhds_unique_of_eventuallyEq (hFc.tendsto.mono_left nhdsWithin_le_nhds)
        (hGc.tendsto.mono_left nhdsWithin_le_nhds) hev'
    have := eventually_nhdsWithin_iff.1 hev'
    filter_upwards [this] with z hz
    by_cases hz0 : z = 0
    · rw [hz0]; exact h00
    · exact hz hz0



/-- Weighted summability of a coefficient sequence against `(1/16)^n`. -/
def WS (ψ : PowerSeries ℂ) : Prop :=
  Summable (fun n => ‖PowerSeries.coeff n ψ‖ * (1 / 16 : ℝ) ^ n)

/-- The weighted norm. -/
noncomputable def Wn (ψ : PowerSeries ℂ) : ℝ :=
  ∑' n, ‖PowerSeries.coeff n ψ‖ * (1 / 16 : ℝ) ^ n

/-- The pairing of a power series against the shifted sequence `g`. -/
noncomputable def pair (g : ℕ → ℂ) (ψ : PowerSeries ℂ) (i : ℕ) : ℂ :=
  ∑' n, PowerSeries.coeff n ψ * g (i + n)

theorem ws_of_bound (c : ℕ → ℂ) {s M : ℝ} (hs : 1 / 16 < s) (h : ∀ n, ‖c n‖ * s ^ n ≤ M) :
    Summable (fun n => ‖c n‖ * (1 / 16 : ℝ) ^ n) := by
  have hs0 : 0 < s := lt_trans (by norm_num) hs
  have hq : (1 / 16 : ℝ) / s < 1 := by
    rw [div_lt_one hs0]; exact hs
  refine Summable.of_nonneg_of_le (fun n => by positivity) (fun n => ?_)
    ((summable_geometric_of_lt_one (by positivity) hq).mul_left M)
  have h1 : (1 / 16 : ℝ) ^ n = ((1 / 16) / s) ^ n * s ^ n := by
    rw [← mul_pow, div_mul_cancel₀ _ hs0.ne']
  rw [h1, ← mul_assoc, mul_comm ‖c n‖, mul_assoc, mul_comm M]
  calc ((1 / 16) / s) ^ n * (‖c n‖ * s ^ n) ≤ ((1 / 16) / s) ^ n * M :=
        mul_le_mul_of_nonneg_left (h n) (by positivity)
    _ = _ := by ring

theorem summable_pair {g : ℕ → ℂ} {D : ℝ} (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    {ψ : PowerSeries ℂ} (hψ : WS ψ) (i : ℕ) :
    Summable (fun n => PowerSeries.coeff n ψ * g (i + n)) := by
  refine Summable.of_norm_bounded ((hψ.mul_left (D * (1 / 16 : ℝ) ^ i))) (fun n => ?_)
  rw [norm_mul]
  calc ‖PowerSeries.coeff n ψ‖ * ‖g (i + n)‖
      ≤ ‖PowerSeries.coeff n ψ‖ * (D * (1 / 16 : ℝ) ^ (i + n)) :=
        mul_le_mul_of_nonneg_left (hg _) (norm_nonneg _)
    _ = D * (1 / 16 : ℝ) ^ i * (‖PowerSeries.coeff n ψ‖ * (1 / 16 : ℝ) ^ n) := by
        rw [pow_add]; ring

theorem norm_pair_le {g : ℕ → ℂ} {D : ℝ} (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    {ψ : PowerSeries ℂ} (hψ : WS ψ) (i : ℕ) :
    ‖pair g ψ i‖ ≤ D * (1 / 16 : ℝ) ^ i * Wn ψ := by
  unfold pair Wn
  rw [← tsum_mul_left]
  refine (norm_tsum_le_tsum_norm (summable_pair hg hψ i).norm).trans ?_
  refine Summable.tsum_le_tsum (fun n => ?_) (summable_pair hg hψ i).norm (hψ.mul_left _)
  rw [norm_mul]
  calc ‖PowerSeries.coeff n ψ‖ * ‖g (i + n)‖
      ≤ ‖PowerSeries.coeff n ψ‖ * (D * (1 / 16 : ℝ) ^ (i + n)) :=
        mul_le_mul_of_nonneg_left (hg _) (norm_nonneg _)
    _ = D * (1 / 16 : ℝ) ^ i * (‖PowerSeries.coeff n ψ‖ * (1 / 16 : ℝ) ^ n) := by
        rw [pow_add]; ring

theorem ws_mul {ψ φ : PowerSeries ℂ} (hψ : WS ψ) (hφ : WS φ) :
    WS (ψ * φ) ∧ Wn (ψ * φ) ≤ Wn ψ * Wn φ := by
  set u : ℕ → ℝ := fun n => ‖PowerSeries.coeff n ψ‖ * (1 / 16 : ℝ) ^ n with hu
  set v : ℕ → ℝ := fun n => ‖PowerSeries.coeff n φ‖ * (1 / 16 : ℝ) ^ n with hv
  have hu0 : ∀ n, 0 ≤ u n := fun n => by positivity
  have hv0 : ∀ n, 0 ≤ v n := fun n => by positivity
  have hψ' : Summable u := hψ
  have hφ' : Summable v := hφ
  have hu' : Summable (fun n => ‖u n‖) := by simpa [Real.norm_eq_abs] using hψ'.abs
  have hv' : Summable (fun n => ‖v n‖) := by simpa [Real.norm_eq_abs] using hφ'.abs
  have hcp := tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hu' hv'
  have hsum := summable_norm_sum_mul_antidiagonal_of_summable_norm hu' hv'
  have hle : ∀ n, ‖PowerSeries.coeff n (ψ * φ)‖ * (1 / 16 : ℝ) ^ n ≤
      ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n, u kl.1 * v kl.2 := by
    intro n
    rw [PowerSeries.coeff_mul]
    calc ‖∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n,
          PowerSeries.coeff kl.1 ψ * PowerSeries.coeff kl.2 φ‖ * (1 / 16 : ℝ) ^ n
        ≤ (∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n,
          ‖PowerSeries.coeff kl.1 ψ * PowerSeries.coeff kl.2 φ‖) * (1 / 16 : ℝ) ^ n :=
          mul_le_mul_of_nonneg_right (norm_sum_le _ _) (by positivity)
      _ = ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n, u kl.1 * v kl.2 := by
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun kl hkl => ?_
          have := Finset.HasAntidiagonal.mem_antidiagonal.1 hkl
          simp only [hu, hv, norm_mul]
          rw [← this, pow_add]; ring
  have hsum' : Summable (fun n => ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n, u kl.1 * v kl.2) := by
    refine Summable.of_nonneg_of_le (fun n => ?_) (fun n => le_abs_self _) (by simpa [Real.norm_eq_abs] using hsum.abs)
    exact Finset.sum_nonneg fun kl _ => mul_nonneg (hu0 _) (hv0 _)
  have hws : WS (ψ * φ) :=
    Summable.of_nonneg_of_le (fun n => by positivity) hle hsum'
  refine ⟨hws, ?_⟩
  calc Wn (ψ * φ) ≤ ∑' n, ∑ kl ∈ Finset.HasAntidiagonal.antidiagonal n, u kl.1 * v kl.2 :=
        hws.tsum_le_tsum hle hsum'
    _ = Wn ψ * Wn φ := by
        rw [← hcp]
        simp [Wn, hu, hv]

theorem ws_add {ψ φ : PowerSeries ℂ} (hψ : WS ψ) (hφ : WS φ) : WS (ψ + φ) := by
  refine Summable.of_nonneg_of_le (fun n => by positivity) (fun n => ?_) (hψ.add hφ)
  rw [map_add, ← add_mul]
  exact mul_le_mul_of_nonneg_right (norm_add_le _ _) (by positivity)

theorem ws_C_mul (c : ℂ) {ψ : PowerSeries ℂ} (hψ : WS ψ) : WS (PowerSeries.C c * ψ) := by
  refine Summable.of_nonneg_of_le (fun n => by positivity) (fun n => ?_) (hψ.mul_left ‖c‖)
  rw [PowerSeries.coeff_C_mul, norm_mul, mul_assoc]

theorem ws_X_mul {ψ : PowerSeries ℂ} (hψ : WS ψ) : WS (PowerSeries.X * ψ) := by
  unfold WS
  rw [← summable_nat_add_iff 1]
  simp only [PowerSeries.coeff_succ_X_mul]
  have := hψ.mul_left (1 / 16 : ℝ)
  refine this.congr fun n => ?_
  rw [pow_succ]; ring

theorem ws_zero : WS (0 : PowerSeries ℂ) := by
  simp [WS, summable_zero]

theorem pair_add {g : ℕ → ℂ} {D : ℝ} (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    {ψ φ : PowerSeries ℂ} (hψ : WS ψ) (hφ : WS φ) (i : ℕ) :
    pair g (ψ + φ) i = pair g ψ i + pair g φ i := by
  unfold pair
  rw [← Summable.tsum_add (summable_pair hg hψ i) (summable_pair hg hφ i)]
  simp [add_mul]

theorem pair_C_mul (g : ℕ → ℂ) (c : ℂ) (ψ : PowerSeries ℂ) (i : ℕ) :
    pair g (PowerSeries.C c * ψ) i = c * pair g ψ i := by
  unfold pair
  rw [← tsum_mul_left]
  simp [mul_assoc]

theorem pair_X_mul {g : ℕ → ℂ} {D : ℝ} (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    {ψ : PowerSeries ℂ} (hψ : WS ψ) (i : ℕ) :
    pair g (PowerSeries.X * ψ) i = pair g ψ (i + 1) := by
  unfold pair
  rw [Summable.tsum_eq_zero_add (summable_pair hg (ws_X_mul hψ) i)]
  simp only [PowerSeries.coeff_succ_X_mul, PowerSeries.coeff_zero_X_mul, zero_mul, zero_add]
  refine tsum_congr fun n => ?_
  rw [show i + (n + 1) = i + 1 + n by ring]

/-- `ψ` is weighted summable and annihilated by every shifted pairing. -/
def Ann (g : ℕ → ℂ) (ψ : PowerSeries ℂ) : Prop :=
  WS ψ ∧ ∀ i, pair g ψ i = 0

theorem Ann.add {g : ℕ → ℂ} {D : ℝ} (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    {ψ φ : PowerSeries ℂ} (hψ : Ann g ψ) (hφ : Ann g φ) : Ann g (ψ + φ) :=
  ⟨ws_add hψ.1 hφ.1, fun i => by rw [pair_add hg hψ.1 hφ.1, hψ.2, hφ.2, add_zero]⟩

theorem Ann.C_mul {g : ℕ → ℂ} (c : ℂ) {ψ : PowerSeries ℂ} (hψ : Ann g ψ) :
    Ann g (PowerSeries.C c * ψ) :=
  ⟨ws_C_mul c hψ.1, fun i => by rw [pair_C_mul, hψ.2, mul_zero]⟩

theorem Ann.X_mul {g : ℕ → ℂ} {D : ℝ} (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    {ψ : PowerSeries ℂ} (hψ : Ann g ψ) : Ann g (PowerSeries.X * ψ) :=
  ⟨ws_X_mul hψ.1, fun i => by rw [pair_X_mul hg hψ.1, hψ.2]⟩

theorem Ann.X_pow_mul {g : ℕ → ℂ} {D : ℝ} (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    {ψ : PowerSeries ℂ} (hψ : Ann g ψ) (l : ℕ) : Ann g (PowerSeries.X ^ l * ψ) := by
  induction l with
  | zero => simpa using hψ
  | succ l ih =>
    rw [pow_succ, mul_comm (PowerSeries.X ^ l) PowerSeries.X, mul_assoc]
    exact ih.X_mul hg

theorem ann_mul_trunc {g : ℕ → ℂ} {D : ℝ} (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    {a : PowerSeries ℂ} (ha : Ann g a) (e : PowerSeries ℂ) (N : ℕ) :
    Ann g (a * ∑ l ∈ Finset.range N, PowerSeries.C (PowerSeries.coeff l e) * PowerSeries.X ^ l) := by
  induction N with
  | zero => exact ⟨by simpa using ws_zero, fun i => by simp [pair]⟩
  | succ N ih =>
    rw [Finset.sum_range_succ, mul_add]
    refine ih.add hg ?_
    have := (ha.X_pow_mul hg N).C_mul (PowerSeries.coeff N e)
    convert this using 1
    ring

theorem tail_ws_tendsto {e : PowerSeries ℂ} (he : WS e) :
    (∀ N, WS (PowerSeries.mk fun n => if n < N then (0 : ℂ) else PowerSeries.coeff n e)) ∧
      Tendsto (fun N => Wn (PowerSeries.mk fun n => if n < N then (0 : ℂ) else
        PowerSeries.coeff n e)) atTop (𝓝 0) := by
  set u : ℕ → ℝ := fun n => ‖PowerSeries.coeff n e‖ * (1 / 16 : ℝ) ^ n with hu
  have hu' : Summable u := he
  have key : ∀ N, (fun n => ‖PowerSeries.coeff n (PowerSeries.mk fun n => if n < N then (0 : ℂ)
      else PowerSeries.coeff n e)‖ * (1 / 16 : ℝ) ^ n) = fun n => if n < N then 0 else u n := by
    intro N
    funext n
    by_cases h : n < N <;> simp [h, hu]
  refine ⟨fun N => ?_, ?_⟩
  · unfold WS
    rw [key N]
    refine Summable.of_nonneg_of_le (fun n => ?_) (fun n => ?_) hu'
    · split_ifs <;> [exact le_rfl; positivity]
    · split_ifs
      · positivity
      · exact le_rfl
  · have h1 : ∀ N, Wn (PowerSeries.mk fun n => if n < N then (0 : ℂ) else PowerSeries.coeff n e) =
        ∑' k, u (k + N) := by
      intro N
      unfold Wn
      rw [key N]
      rw [← Summable.sum_add_tsum_nat_add N (by
        refine Summable.of_nonneg_of_le (fun n => ?_) (fun n => ?_) hu'
        · split_ifs <;> [exact le_rfl; positivity]
        · split_ifs
          · positivity
          · exact le_rfl)]
      have : ∑ i ∈ Finset.range N, (if i < N then (0:ℝ) else u i) = 0 :=
        Finset.sum_eq_zero fun i hi => by simp [Finset.mem_range.1 hi]
      rw [this, zero_add]
      refine tsum_congr fun k => ?_
      simp
    simp_rw [h1]
    exact tendsto_sum_nat_add u

theorem ws_X_pow (N : ℕ) : WS (PowerSeries.X ^ N : PowerSeries ℂ) := by
  induction N with
  | zero =>
    unfold WS
    refine summable_of_ne_finset_zero (s := {0}) fun n hn => ?_
    simp at hn
    simp [hn]
  | succ M ihM =>
    rw [pow_succ, mul_comm]
    exact ws_X_mul ihM

theorem ws_eN (e : PowerSeries ℂ) (N : ℕ) :
    WS (∑ l ∈ Finset.range N, PowerSeries.C (PowerSeries.coeff l e) * PowerSeries.X ^ l) := by
  induction N with
  | zero => simpa using ws_zero
  | succ N ih =>
    rw [Finset.sum_range_succ]
    refine ws_add ih ?_
    have this := ws_X_pow N
    exact ws_C_mul _ this

theorem pair_mul_eq_zero {g : ℕ → ℂ} {D : ℝ} (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    {a e : PowerSeries ℂ} (ha : Ann g a) (he : WS e) (i : ℕ) : pair g (a * e) i = 0 := by
  have hD : 0 ≤ D := by
    have := hg 0
    simp at this
    exact (norm_nonneg _).trans this
  obtain ⟨htlws, htlt⟩ := tail_ws_tendsto he
  have hsplit : ∀ N, e = (∑ l ∈ Finset.range N,
      PowerSeries.C (PowerSeries.coeff l e) * PowerSeries.X ^ l) +
      PowerSeries.mk (fun n => if n < N then (0 : ℂ) else PowerSeries.coeff n e) := by
    intro N
    ext n
    simp only [map_add, PowerSeries.coeff_mk, map_sum, PowerSeries.coeff_C_mul,
      PowerSeries.coeff_X_pow]
    by_cases h : n < N
    · simp [h, Finset.sum_ite_eq, Finset.mem_range]
    · simp [h, Finset.sum_ite_eq, Finset.mem_range]
  have hbound : ∀ N, ‖pair g (a * e) i‖ ≤ (D * (1 / 16 : ℝ) ^ i * Wn a) *
      Wn (PowerSeries.mk fun n => if n < N then (0 : ℂ) else PowerSeries.coeff n e) := by
    intro N
    have hA := ann_mul_trunc hg ha e N
    have hT := ws_mul ha.1 (htlws N)
    have h1 : a * e = a * (∑ l ∈ Finset.range N,
        PowerSeries.C (PowerSeries.coeff l e) * PowerSeries.X ^ l) +
        a * PowerSeries.mk (fun n => if n < N then (0 : ℂ) else PowerSeries.coeff n e) := by
      rw [← mul_add, ← hsplit N]
    rw [h1, pair_add hg hA.1 hT.1, hA.2, zero_add]
    calc ‖pair g (a * PowerSeries.mk fun n => if n < N then (0 : ℂ) else PowerSeries.coeff n e) i‖
        ≤ D * (1 / 16 : ℝ) ^ i * Wn (a * PowerSeries.mk fun n => if n < N then (0 : ℂ)
          else PowerSeries.coeff n e) := norm_pair_le hg hT.1 i
      _ ≤ D * (1 / 16 : ℝ) ^ i * (Wn a * Wn (PowerSeries.mk fun n => if n < N then (0 : ℂ)
          else PowerSeries.coeff n e)) :=
        mul_le_mul_of_nonneg_left hT.2 (by positivity)
      _ = _ := by ring
  have hlim : Tendsto (fun N => (D * (1 / 16 : ℝ) ^ i * Wn a) *
      Wn (PowerSeries.mk fun n => if n < N then (0 : ℂ) else PowerSeries.coeff n e))
      atTop (𝓝 0) := by
    simpa using htlt.const_mul (D * (1 / 16 : ℝ) ^ i * Wn a)
  have : ‖pair g (a * e) i‖ ≤ 0 := ge_of_tendsto' hlim hbound
  exact norm_le_zero_iff.1 this


theorem analytic_annihilator (a g : ℕ → ℂ) {r C D : ℝ} (hr : 1 / 16 < r)
    (ha : ∀ j, ‖a j‖ * r ^ j ≤ C) (hg : ∀ n, ‖g n‖ ≤ D * (1 / 16 : ℝ) ^ n)
    (hnz : ∃ j, a j ≠ 0) (hann : ∀ i, ∑' j, a j * g (i + j) = 0) :
    ∃ p : Polynomial ℂ, p ≠ 0 ∧
      ∀ i, ∑ k ∈ Finset.range (p.natDegree + 1), p.coeff k * g (i + k) = 0 := by
  have hr0 : 0 < r := lt_trans (by norm_num) hr
  obtain ⟨hdiff, htc⟩ := ofScalars_analytic hr0 ha
  set F := (FormalMultilinearSeries.ofScalars ℂ a).sum with hFdef
  have hF : AnalyticOnNhd ℂ F (Metric.ball 0 r) := hdiff.analyticOnNhd Metric.isOpen_ball
  have h0ball : (0 : ℂ) ∈ Metric.ball (0 : ℂ) r := by simpa using hr0
  have hne : analyticOrderAt F 0 ≠ ⊤ := by
    intro htop
    rw [analyticOrderAt_eq_top] at htop
    have h1 : tc F = tc (fun _ => (0 : ℂ)) :=
      tc_congr (htop.mono fun z hz => by simpa using hz)
    rw [htc, tc_zero] at h1
    obtain ⟨j, hj⟩ := hnz
    exact hj (congrFun h1 j)
  set R : ℝ := (1 / 16 + r) / 2 with hRdef
  have hR0 : 0 < R := by rw [hRdef]; linarith
  have hRr : R < r := by rw [hRdef]; linarith
  set ρ : ℝ := (1 / 16 + R) / 2 with hρdef
  have hρ1 : 1 / 16 < ρ := by rw [hρdef, hRdef]; linarith
  have hρR : ρ < R := by rw [hρdef, hRdef]; linarith
  obtain ⟨p, H, hp0, hHd, hHne, hHan, hFH⟩ := factor_zeros hR0 hRr hF hne
  set f1 : ℂ → ℂ := fun z => (H z)⁻¹ with hf1
  have hf1d : DifferentiableOn ℂ f1 (Metric.ball 0 R) := hHd.inv hHne
  obtain ⟨M1, hM1⟩ := tc_bound hf1d (by linarith) hρR
  have h00 : (0 : ℂ) ∈ Metric.ball (0 : ℂ) R := by simpa using hR0
  have hf1an : AnalyticAt ℂ f1 0 := hHan.inv (hHne 0 h00)
  have hPan : AnalyticAt ℂ (fun z => p.eval z) 0 := (p.differentiable.analyticAt 0)
  -- the coefficient identities
  have h1 : PowerSeries.mk a = (p : PowerSeries ℂ) * PowerSeries.mk (tc H) := by
    have : PowerSeries.mk (tc F) = PowerSeries.mk (tc (fun z => p.eval z * H z)) := by
      rw [tc_congr hFH]
    rw [htc] at this
    rw [this, tc_mul hPan hHan, tc_polyEval]
  have h2 : PowerSeries.mk (tc H) * PowerSeries.mk (tc f1) = 1 := by
    rw [← tc_mul hHan hf1an, ← tc_one]
    congr 1
    refine tc_congr ?_
    filter_upwards [Metric.isOpen_ball.mem_nhds h00] with z hz
    simp [hf1, hHne z hz]
  have h3 : (p : PowerSeries ℂ) = PowerSeries.mk a * PowerSeries.mk (tc f1) := by
    rw [h1, mul_assoc, h2, mul_one]
  have hWa : WS (PowerSeries.mk a) := by
    unfold WS
    simpa using ws_of_bound a hr ha
  have hWe : WS (PowerSeries.mk (tc f1)) := by
    unfold WS
    simpa using ws_of_bound (tc f1) hρ1 hM1
  have hAnn : Ann g (PowerSeries.mk a) :=
    ⟨hWa, fun i => by simpa [pair] using hann i⟩
  refine ⟨p, hp0, fun i => ?_⟩
  have := pair_mul_eq_zero hg hAnn hWe i
  rw [← h3] at this
  unfold pair at this
  rw [tsum_eq_sum (s := Finset.range (p.natDegree + 1))] at this
  · simpa using this
  · intro n hn
    have : p.natDegree < n := by simpa using hn
    simp [Polynomial.coeff_eq_zero_of_natDegree_lt this]


theorem summable_geom_poly {q : ℝ} (hq0 : 0 ≤ q) (hq : q < 1) (K : ℝ) :
    Summable (fun j : ℕ => K * (((j : ℝ) + 1) * q ^ j)) := by
  refine Summable.mul_left K ?_
  have h1 := summable_pow_mul_geometric_of_norm_lt_one 1 (r := q) (by rwa [Real.norm_eq_abs, abs_of_nonneg hq0])
  have h0 := summable_geometric_of_lt_one hq0 hq
  refine (h1.add h0).congr fun j => ?_
  simp; ring

theorem limit_vector (g Y : ℕ → ℝ) {r C D B : ℝ} (hr : 1 / 16 < r)
    (hg : ∀ n, |g n| ≤ D * (1 / 16 : ℝ) ^ n)
    (hY : ∀ n, |Y n| ≤ B * ((n : ℝ) + 1) * (1 / 16 : ℝ) ^ n)
    (hseq : ∀ k : ℕ, ∃ a : ℕ → ℝ, (∀ j, |a j| * r ^ j ≤ C) ∧
      (∀ i < k, ∑' j, a j * g (i + j) = 0) ∧ ∑' j, a j * Y j = 1) :
    ∃ a : ℕ → ℝ, (∀ j, |a j| * r ^ j ≤ C) ∧ (∀ i, ∑' j, a j * g (i + j) = 0) ∧
      ∑' j, a j * Y j = 1 := by
  have hr0 : 0 < r := lt_trans (by norm_num) hr
  choose A hA1 hA2 hA3 using hseq
  have hC : 0 ≤ C := by
    have := hA1 0 0
    simp at this
    exact (abs_nonneg _).trans this
  set P : Set (ℕ → ℝ) := Set.pi Set.univ (fun j => Set.Icc (-(C / r ^ j)) (C / r ^ j)) with hP
  have hPc : IsCompact P := isCompact_univ_pi fun j => isCompact_Icc
  have hAP : ∀ k, A k ∈ P := by
    intro k j _
    have := hA1 k j
    have hrj : 0 < r ^ j := pow_pos hr0 j
    rw [Set.mem_Icc, ← abs_le, le_div_iff₀ hrj]
    exact this
  obtain ⟨a, haP, φ, hφ, hlim⟩ := hPc.tendsto_subseq hAP
  have hpt : ∀ j, Tendsto (fun k => A (φ k) j) atTop (𝓝 (a j)) :=
    fun j => tendsto_pi_nhds.1 hlim j
  have hq : (1 / 16 : ℝ) / r < 1 := by rw [div_lt_one hr0]; exact hr
  have hq0 : (0:ℝ) ≤ (1 / 16 : ℝ) / r := by positivity
  have habound : ∀ j, |a j| * r ^ j ≤ C := by
    intro j
    have h1 : Tendsto (fun k => |A (φ k) j| * r ^ j) atTop (𝓝 (|a j| * r ^ j)) :=
      ((hpt j).abs).mul_const _
    exact le_of_tendsto' h1 (fun k => hA1 _ j)
  refine ⟨a, habound, fun i => ?_, ?_⟩
  · -- the relations
    have hdom : Tendsto (fun k => ∑' j, A (φ k) j * g (i + j)) atTop
        (𝓝 (∑' j, a j * g (i + j))) := by
      refine tendsto_tsum_of_dominated_convergence
        (bound := fun j => (C * D * (1 / 16 : ℝ) ^ i) * (((1 / 16 : ℝ) / r) ^ j)) ?_ ?_ ?_
      · exact (summable_geometric_of_lt_one hq0 hq).mul_left _
      · intro j
        exact (hpt j).mul_const _
      · refine Eventually.of_forall fun k j => ?_
        rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs]
        have h1 : |A (φ k) j| ≤ C / r ^ j := by
          have := hA1 (φ k) j
          rw [le_div_iff₀ (pow_pos hr0 j)]; exact this
        calc |A (φ k) j| * |g (i + j)| ≤ (C / r ^ j) * (D * (1 / 16 : ℝ) ^ (i + j)) :=
              mul_le_mul h1 (hg _) (abs_nonneg _) (by positivity)
          _ = _ := by
              rw [pow_add, div_pow]
              ring
    have hz : (fun k => ∑' j, A (φ k) j * g (i + j)) =ᶠ[atTop] fun _ => (0 : ℝ) := by
      filter_upwards [eventually_gt_atTop i] with k hk
      exact hA2 _ _ (lt_of_lt_of_le hk (hφ.id_le k))
    exact tendsto_nhds_unique hdom (tendsto_const_nhds.congr' hz.symm)
  · have hdom : Tendsto (fun k => ∑' j, A (φ k) j * Y j) atTop (𝓝 (∑' j, a j * Y j)) := by
      refine tendsto_tsum_of_dominated_convergence
        (bound := fun j => (C / r ^ j) * (B * ((j : ℝ) + 1) * (1 / 16 : ℝ) ^ j)) ?_ ?_ ?_
      · refine (summable_geom_poly hq0 hq (C * B)).congr fun j => ?_
        rw [div_pow]
        field_simp
      · intro j
        exact (hpt j).mul_const _
      · refine Eventually.of_forall fun k j => ?_
        rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs]
        have h1 : |A (φ k) j| ≤ C / r ^ j := by
          have := hA1 (φ k) j
          rw [le_div_iff₀ (pow_pos hr0 j)]; exact this
        exact mul_le_mul h1 (hY _) (abs_nonneg _) (by positivity)
    have hz : (fun k => ∑' j, A (φ k) j * Y j) =ᶠ[atTop] fun _ => (1 : ℝ) :=
      Eventually.of_forall fun k => hA3 _
    exact tendsto_nhds_unique hdom (tendsto_const_nhds.congr' hz.symm)



theorem rational_descent (g : ℕ → ℚ) (p : Polynomial ℂ) (hp : p ≠ 0)
    (h : ∀ i, ∑ k ∈ Finset.range (p.natDegree + 1), p.coeff k * (g (i + k) : ℂ) = 0) :
    ∃ (d k0 : ℕ) (c : ℕ → ℚ), k0 ≤ d ∧ c k0 ≠ 0 ∧
      ∀ i, ∑ k ∈ Finset.range (d + 1), c k * g (i + k) = 0 := by
  set d := p.natDegree with hd
  set V : Submodule ℚ ℂ := Submodule.span ℚ (Set.range fun k : Fin (d + 1) => p.coeff k) with hV
  have : FiniteDimensional ℚ V := FiniteDimensional.span_of_finite ℚ (Set.finite_range _)
  set b := Module.finBasis ℚ V with hb
  have hmem : ∀ k : ℕ, k ≤ d → p.coeff k ∈ V := fun k hk =>
    Submodule.subset_span ⟨⟨k, by omega⟩, rfl⟩
  set q : ℕ → Fin (Module.finrank ℚ V) → ℚ := fun k s =>
    if hk : k ≤ d then b.repr ⟨p.coeff k, hmem k hk⟩ s else 0 with hq
  have hexp : ∀ k ≤ d, p.coeff k = ∑ s, (q k s : ℂ) * (b s : ℂ) := by
    intro k hk
    have := b.sum_repr ⟨p.coeff k, hmem k hk⟩
    simp only [hq, hk, ↓reduceDIte]
    calc p.coeff k = ((⟨p.coeff k, hmem k hk⟩ : V) : ℂ) := rfl
      _ = ((∑ i, b.repr ⟨p.coeff k, hmem k hk⟩ i • b i : V) : ℂ) := by rw [this]
      _ = _ := by
        rw [Submodule.coe_sum]
        refine Finset.sum_congr rfl fun s _ => ?_
        rw [Submodule.coe_smul, Rat.smul_def]
  have hli : LinearIndependent ℚ (fun s => (b s : ℂ)) := by
    have := b.linearIndependent
    exact this.map' V.subtype (Submodule.ker_subtype V)
  have hrel : ∀ i s, ∑ k ∈ Finset.range (d + 1), q k s * g (i + k) = 0 := by
    intro i
    have h1 : ∑ s, (∑ k ∈ Finset.range (d + 1), q k s * g (i + k) : ℚ) • (b s : ℂ) = 0 := by
      have := h i
      rw [← this]
      simp only [Rat.smul_def]
      calc ∑ s, ((∑ k ∈ Finset.range (d + 1), q k s * g (i + k) : ℚ) : ℂ) * (b s : ℂ)
          = ∑ s, ∑ k ∈ Finset.range (d + 1), (q k s : ℂ) * (g (i + k) : ℂ) * (b s : ℂ) := by
            refine Finset.sum_congr rfl fun s _ => ?_
            push_cast
            rw [Finset.sum_mul]
        _ = ∑ k ∈ Finset.range (d + 1), ∑ s, (q k s : ℂ) * (g (i + k) : ℂ) * (b s : ℂ) :=
            Finset.sum_comm
        _ = _ := by
            refine Finset.sum_congr rfl fun k hk => ?_
            rw [hexp k (by simpa [Nat.lt_succ_iff] using hk), Finset.sum_mul]
            refine Finset.sum_congr rfl fun s _ => ?_
            ring
    exact fun s => (Fintype.linearIndependent_iff.1 hli _ h1) s
  have hd0 : p.coeff d ≠ 0 := by
    have : p.leadingCoeff ≠ 0 := Polynomial.leadingCoeff_ne_zero.2 hp
    exact this
  have hs : ∃ s, q d s ≠ 0 := by
    by_contra hcon
    push Not at hcon
    apply hd0
    rw [hexp d le_rfl]
    simp [hcon]
  obtain ⟨s, hs⟩ := hs
  exact ⟨d, d, fun k => q k s, le_rfl, hs, fun i => hrel i s⟩


theorem rational_of_recurrence (g : ℕ → ℚ) (d : ℕ) (c : ℕ → ℚ) (k0 : ℕ) (hk0 : k0 ≤ d)
    (hc : c k0 ≠ 0) (h : ∀ i, ∑ k ∈ Finset.range (d + 1), c k * g (i + k) = 0) :
    Collatz.L11424.IsRationalSeries (PowerSeries.mk g) := by
  set Q : Polynomial ℚ := ∑ k ∈ Finset.range (d + 1), Polynomial.C (c k) * Polynomial.X ^ (d - k)
    with hQ
  have hQc : ∀ s, Q.coeff s = if s ≤ d then c (d - s) else 0 := by
    intro s
    simp only [hQ, Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow]
    by_cases hs : s ≤ d
    · simp only [hs, ↓reduceIte]
      rw [Finset.sum_eq_single (d - s)]
      · simp [Nat.sub_sub_self hs]
      · intro k hk hne
        have : ¬ (s = d - k) := by
          intro hsk
          apply hne
          have := Finset.mem_range.1 hk
          omega
        simp [this]
      · intro hk
        exact absurd (Finset.mem_range.2 (by omega)) hk
    · simp only [hs, ↓reduceIte]
      refine Finset.sum_eq_zero fun k hk => ?_
      have : ¬ (s = d - k) := by omega
      simp [this]
  have hQne : Q ≠ 0 := by
    intro h0
    have := hQc (d - k0)
    rw [h0, Polynomial.coeff_zero] at this
    simp only [Nat.sub_le, ↓reduceIte, Nat.sub_sub_self hk0] at this
    exact hc this.symm
  refine ⟨∑ m ∈ Finset.range d, Polynomial.C (PowerSeries.coeff m ((Q : PowerSeries ℚ) * PowerSeries.mk g)) *
    Polynomial.X ^ m, Q, hQne, ?_⟩
  ext m
  simp only [Polynomial.coeff_coe, Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_pow]
  by_cases hm : m < d
  · rw [Finset.sum_eq_single m]
    · simp
    · intro b _ hb; simp [Ne.symm hb]
    · intro hm'; exact absurd (Finset.mem_range.2 hm) hm'
  · rw [Finset.sum_eq_zero]
    · rw [PowerSeries.coeff_mul]
      rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
      simp only [Polynomial.coeff_coe, PowerSeries.coeff_mk]
      have hz : ∀ k ∈ Finset.range (m + 1), k ∉ Finset.range (d + 1) → Q.coeff k * g (m - k) = 0 := by
        intro k _ hk
        rw [hQc]
        have : ¬ k ≤ d := by simpa using hk
        simp [this]
      rw [← Finset.sum_subset (Finset.range_subset_range.2 (by omega)) hz]
      have hr : ∀ k ∈ Finset.range (d + 1), Q.coeff k * g (m - k) = (fun j => c j * g ((m - d) + j)) (d - k) := by
        intro k hk
        have hkd : k ≤ d := by simpa [Nat.lt_succ_iff] using hk
        rw [hQc]
        simp only [hkd, ↓reduceIte]
        congr 2
        omega
      rw [Finset.sum_congr rfl hr, show d + 1 = d + 1 from rfl]
      have := Finset.sum_range_reflect (fun j => c j * g ((m - d) + j)) (d + 1)
      simp only [Nat.add_sub_cancel] at this
      rw [this]
      exact h _
    · intro b hb
      have := Finset.mem_range.1 hb
      have : m ≠ b := by omega
      simp [this]


/-! ## From an admissible relation to a normalized vector -/

/-- The normalized weight vector `a_j = c_j 3^(O_j) / S` (zero beyond the width). -/
noncomputable def normVec (m K : ℕ) (c : ℕ → ℤ) (j : ℕ) : ℝ :=
  if j ≤ K then (c j : ℝ) * 3 ^ blockO m j / ((actualSource m K c : ℚ) : ℝ) else 0

theorem normVec_data (m h K : ℕ) (c : ℕ → ℤ) (r : ℝ) (hr : 0 < r) (C : ℝ)
    (hadm : IsAdmissible m h K c) (hcost : analyticCost m r K c ≤ C) :
    (∀ j, |normVec m K c j| * r ^ j ≤ C) ∧
    (∀ i < h, ∑' j, normVec m K c j * ((seriesG m (i + j) : ℚ) : ℝ) = 0) ∧
    ∑' j, normVec m K c j * ((seriesY m j : ℚ) : ℝ) = 1 := by
  obtain ⟨hrel, hS⟩ := hadm
  set S : ℝ := ((actualSource m K c : ℚ) : ℝ) with hSdef
  have hS' : S ≠ 0 := by simpa [hSdef] using hS
  have hSabs : 0 < |S| := abs_pos.2 hS'
  have hsupp : ∀ j ∉ Finset.range (K + 1), normVec m K c j = 0 := by
    intro j hj
    have : ¬ j ≤ K := by simpa [Nat.lt_succ_iff] using hj
    simp [normVec, this]
  have hsum : ∀ f : ℕ → ℝ, ∑' j, normVec m K c j * f j =
      ∑ j ∈ Finset.range (K + 1), normVec m K c j * f j := by
    intro f
    refine tsum_eq_sum fun j hj => ?_
    rw [hsupp j hj, zero_mul]
  refine ⟨?_, ?_, ?_⟩
  · have hC0 : 0 ≤ C := by
      refine le_trans ?_ hcost
      unfold analyticCost
      refine div_nonneg (Finset.sum_nonneg fun j _ => ?_) (abs_nonneg _)
      have := hr.le
      positivity
    intro j
    by_cases hj : j ≤ K
    · have hj' : j ∈ Finset.range (K + 1) := by simpa [Nat.lt_succ_iff] using hj
      have h1 : |normVec m K c j| * r ^ j =
          (|(c j : ℝ)| * 3 ^ blockO m j * r ^ j) / |S| := by
        have h3 : |(3 : ℝ)| = 3 := abs_of_pos (by norm_num)
        simp only [normVec, hj, ↓reduceIte, abs_div, abs_mul, abs_pow, h3, ← hSdef]
        ring
      rw [h1]
      refine le_trans ?_ hcost
      unfold analyticCost
      refine div_le_div_of_nonneg_right ?_ hSabs.le
      exact Finset.single_le_sum (f := fun j => |(c j : ℝ)| * 3 ^ blockO m j * r ^ j)
        (fun j _ => by have := hr.le; positivity) hj'
    · simp [normVec, hj, hC0]
  · intro i hi
    rw [hsum]
    have h1 := hrel i hi
    have h2 : ∑ j ∈ Finset.range (K + 1),
        (c j : ℝ) * 3 ^ blockO m j * ((seriesG m (i + j) : ℚ) : ℝ) = 0 := by
      have := congrArg (fun q : ℚ => (q : ℝ)) h1
      simpa using this
    calc ∑ j ∈ Finset.range (K + 1), normVec m K c j * ((seriesG m (i + j) : ℚ) : ℝ)
        = (∑ j ∈ Finset.range (K + 1),
            (c j : ℝ) * 3 ^ blockO m j * ((seriesG m (i + j) : ℚ) : ℝ)) / S := by
          rw [Finset.sum_div]
          refine Finset.sum_congr rfl fun j hj => ?_
          have : j ≤ K := by simpa [Nat.lt_succ_iff] using hj
          simp only [normVec, this, ↓reduceIte, ← hSdef]
          ring
      _ = 0 := by rw [h2, zero_div]
  · rw [hsum]
    have hSsum : S = ∑ j ∈ Finset.range (K + 1), (c j : ℝ) * (blockX m j : ℝ) := by
      simp [hSdef, actualSource]
    calc ∑ j ∈ Finset.range (K + 1), normVec m K c j * ((seriesY m j : ℚ) : ℝ)
        = (∑ j ∈ Finset.range (K + 1), (c j : ℝ) * (blockX m j : ℝ)) / S := by
          rw [Finset.sum_div]
          refine Finset.sum_congr rfl fun j hj => ?_
          have : j ≤ K := by simpa [Nat.lt_succ_iff] using hj
          simp only [normVec, this, ↓reduceIte, seriesY, ← hSdef]
          push_cast
          field_simp
      _ = 1 := by rw [← hSsum, div_self hS']

/-! ## Bounded cost forces rationality -/

theorem rational_of_bounded (m : ℕ) (hs : sigma m = ⊤) (r : ℝ) (hr : 1 / 16 < r) (C : ℝ)
    (hinf : {h : ℕ | ∃ (K : ℕ) (c : ℕ → ℤ),
        IsAdmissible m h K c ∧ analyticCost m r K c ≤ C}.Infinite) :
    IsRationalSeries (PowerSeries.mk (seriesG m)) := by
  have hr0 : 0 < r := lt_trans (by norm_num) hr
  have hseq : ∀ k : ℕ, ∃ a : ℕ → ℝ, (∀ j, |a j| * r ^ j ≤ C) ∧
      (∀ i < k, ∑' j, a j * ((seriesG m (i + j) : ℚ) : ℝ) = 0) ∧
      ∑' j, a j * ((seriesY m j : ℚ) : ℝ) = 1 := by
    intro k
    obtain ⟨h, ⟨K, c, hadm, hcost⟩, hkh⟩ := hinf.exists_gt k
    obtain ⟨h1, h2, h3⟩ := normVec_data m h K c r hr0 C hadm hcost
    exact ⟨normVec m K c, h1, fun i hi => h2 i (lt_trans hi hkh), h3⟩
  obtain ⟨a, ha1, ha2, ha3⟩ := limit_vector (fun n => ((seriesG m n : ℚ) : ℝ))
    (fun n => ((seriesY m n : ℚ) : ℝ)) (D := 65 / 16) (B := (m : ℝ) + 5) hr
    (seriesG_real_bound m hs) (seriesY_real_bound m hs) hseq
  have hnz : ∃ j, (a j : ℂ) ≠ 0 := by
    by_contra hcon
    push Not at hcon
    have : ∀ j, a j = 0 := fun j => by exact_mod_cast hcon j
    simp [this] at ha3
  have hg : ∀ n, ‖((seriesG m n : ℚ) : ℂ)‖ ≤ (65 / 16 : ℝ) * (1 / 16 : ℝ) ^ n := by
    intro n
    rw [← Complex.ofReal_ratCast, Complex.norm_real, Real.norm_eq_abs]
    exact seriesG_real_bound m hs n
  have hann : ∀ i, ∑' j, (a j : ℂ) * ((seriesG m (i + j) : ℚ) : ℂ) = 0 := by
    intro i
    have := congrArg (fun x : ℝ => (x : ℂ)) (ha2 i)
    simp only [Complex.ofReal_tsum, Complex.ofReal_mul, Complex.ofReal_ratCast,
      Complex.ofReal_zero] at this
    exact this
  obtain ⟨p, hp0, hrec⟩ := analytic_annihilator (fun j => (a j : ℂ))
    (fun n => ((seriesG m n : ℚ) : ℂ)) hr
    (fun j => by rw [Complex.norm_real, Real.norm_eq_abs]; exact ha1 j) hg hnz hann
  obtain ⟨d, k0, c, hk0, hc, hrc⟩ := rational_descent (seriesG m) p hp0 hrec
  exact rational_of_recurrence (seriesG m) d c k0 hk0 hc hrc

/-! ## The claim -/

theorem claim : statement := by
  intro m hm hs r hr
  refine ⟨fun ⟨C, hC⟩ => rational_of_bounded m hs r hr C hC, ?_⟩
  have hnot : ∀ C : ℝ, ∃ H : ℕ, ∀ h ≥ H, ∀ (K : ℕ) (c : ℕ → ℤ),
      IsAdmissible m h K c → C < analyticCost m r K c := by
    intro C
    by_contra hcon
    push Not at hcon
    have hinf : {h : ℕ | ∃ (K : ℕ) (c : ℕ → ℤ),
        IsAdmissible m h K c ∧ analyticCost m r K c ≤ C}.Infinite := by
      refine Set.infinite_of_forall_exists_gt fun H => ?_
      obtain ⟨h, hh, K, c, hadm, hcost⟩ := hcon (H + 1)
      exact ⟨h, ⟨K, c, hadm, hcost⟩, by omega⟩
    exact (Collatz.L11424.claim m hm hs).2 (rational_of_bounded m hs r hr C hinf)
  rw [ENNReal.tendsto_nhds_top_iff_nnreal]
  intro x
  obtain ⟨H, hH⟩ := hnot ((x : ℝ) + 1)
  filter_upwards [eventually_ge_atTop H] with h hh
  have hle : ((x : ENNReal) + 1) ≤ costInfimum m r h := by
    refine le_iInf fun K => le_iInf fun c => le_iInf fun hadm => ?_
    have := (hH h hh K c hadm).le
    calc ((x : ENNReal) + 1) = ENNReal.ofReal ((x : ℝ) + 1) := by
          rw [ENNReal.ofReal_add x.coe_nonneg zero_le_one]
          simp
      _ ≤ _ := ENNReal.ofReal_le_ofReal this
  exact lt_of_lt_of_le (ENNReal.lt_add_right ENNReal.coe_ne_top one_ne_zero) hle

end Collatz.L12945
