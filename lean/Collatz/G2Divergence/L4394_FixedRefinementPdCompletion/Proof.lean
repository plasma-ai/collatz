/-
Collatz/G2Divergence/L4394_FixedRefinementPdCompletion/Proof.lean -- proof of
claim L4394.

Wiki claim: wiki/theory/g2_divergence/L4394_fixed_refinement_pd_completion (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Orbit normalization: `z_t` and the weight `w_t` follow the same two steps
  (`w_step`), so `1 <= w_t <= 3^O(t)`, `w_t <= z_t <= z_0 w_t`, the ratio
  `R_t = z_t / w_t` decreases to a limit `R >= 1` (`tendsto_Rt`), and the
  drift `D_t = log_3 w_t - O(t) + t rho` (the proof's `Q_t`) has increments
  in `[0, 1/(w_t log 3)]` (`Dr_step`). Divergence makes `w_t -> infinity`,
  so the drift settles over every fixed horizon and the levels grow
  (`tendsto_Dr_shift`, `eventually_ell_ge`); the phase is
  `theta_t = log_3 w_t - ell_t = k_t - t rho + D_t`.
* pd windows: a run of depth `d` descends one by one and the score drops by
  at most five per step; scores are bounded above, so suffix maxima are
  attained at pd times (`exists_pd_max`). H2 gives a gap bound `G`: with
  bounded pd depths every time has a pd time within `2D` steps; with
  unbounded pd depths the last deep pd time before a shallow one starts a
  long consecutive pd block (`window`).
* Limiting phase interval: `rho` is irrational (`3^j = 2^k` is impossible),
  so Dirichlet's theorem gives uniform finite rotation nets
  (`rotation_net`). Inside a window, a net puts, for every phase `phi`, some
  shift `phi - j rho` (`j <= G`) among the limiting pd phases (`approx`,
  `cover`); the limiting pd phases form a closed set (`pdLimit_closed`), and
  Baire's theorem on the finite closed cover gives an interval `(alpha,
  beta)` whose open subintervals carry pd phases arbitrarily late
  (`occurrence`).
* The ideal model at scale `H = 3^h R`: the clock count `b_r(y)` equals `n`
  exactly on `[H 2^r/3^n, 3 H 2^r/3^n)` (`bI_eq_iff`); away from clock points
  every row is locally constant with left value `ceil(X) - 1` and right
  value `floor(X)` (`row_local`, `rows_local`). At a boundary
  `j 2^q / 3^b` with `j` prime to six the floor argument of row `r` is
  integral exactly for `r = q` and for `r < q` with equal clock count
  (`floorArg_above`, `floorArg_below`, `floorArg_same`).
* Integral interpolation: a third of the phase interval of length over 36
  avoids the clock points of rows `s` and `s - 1` (`exists_free_third`); it
  holds two candidates of which at most one is a clock point of any row
  (`not_both_cp`, `exists_candidate`); one or two signed boundary
  differences, scaled by `3/c_s`, give `3 e_s` on rows `0..M` with
  coefficient sum zero and l1 norm at most 12 (`ideal_combination`).
* Return to the orbit: at actual pd phases in a cell, the count increments
  equal `ceil(s rho - theta_t - (D_(t+s) - D_t))` (`k_shift`) and the
  refined quotients are the ideal floors at the ratio-corrected phase
  (`quot_shift`), so late pd starts realize every cell (`realize`).
* Transport and the pair: `gamma_0 = sum_s 3^K_s 2^(m-s) eta_s` has aligned
  values `3^(K_s+1) 2^(m-s)` and zero at `m+1`; a later repeat `e_T - e_j`
  of one cell adds odd source at the endpoint. Each start's pair evaluates
  to `2^T u_t` (`pair_term`) with weight below `4 * 3^h` (`pair_bound`); the
  source is odd and divisible by three, so the content is exactly three,
  and the stated norm, support and height bounds follow (`claim`).
-/
import Collatz.G2Divergence.L4394_FixedRefinementPdCompletion.Statement

namespace Collatz.L4394

open Filter Topology

/-! ## Orbit steps and the weight recursion -/

theorem orbit_succ (x0 t : ℕ) : orbit x0 (t + 1) = collatzT (orbit x0 t) := by
  simp [orbit, Function.iterate_succ_apply']

theorem oddCount_succ (x0 t : ℕ) : oddCount x0 (t + 1) = oddCount x0 t + eps x0 t := by
  simp [oddCount, Finset.sum_range_succ]

/-- An even step halves `z_t + 1`; an odd step multiplies `z_t` by `3/2`. -/
theorem step_cases (x0 t : ℕ) :
    (eps x0 t = 0 ∧ 2 * z x0 (t + 1) = z x0 t + 1) ∨
    (eps x0 t = 1 ∧ 2 * z x0 (t + 1) = 3 * z x0 t) := by
  unfold eps z
  rw [orbit_succ]
  rcases Nat.mod_two_eq_zero_or_one (orbit x0 t) with h | h
  · left; rw [collatzT_of_even h]; omega
  · right; rw [collatzT_of_odd h]; omega

theorem z_pos (x0 t : ℕ) : 0 < z x0 t := Nat.succ_pos _

theorem one_le_z0 (x0 : ℕ) : (1 : ℝ) ≤ z x0 0 := by
  have := z_pos x0 0
  exact_mod_cast this

theorem w_eq (x0 t : ℕ) :
    w x0 t = (z x0 t : ℝ) - (3 : ℝ) ^ oddCount x0 t * ((z x0 0 : ℝ) - 1) / 2 ^ t := by
  unfold w deposit
  push_cast
  field_simp
  ring

theorem w_zero (x0 : ℕ) : w x0 0 = 1 := by
  rw [w_eq]; simp [oddCount]

/-- The weight follows the same two steps as `z_t`. -/
theorem w_step (x0 t : ℕ) :
    (eps x0 t = 0 ∧ 2 * w x0 (t + 1) = w x0 t + 1 ∧
      2 * (z x0 (t + 1) : ℝ) = z x0 t + 1) ∨
    (eps x0 t = 1 ∧ 2 * w x0 (t + 1) = 3 * w x0 t ∧
      2 * (z x0 (t + 1) : ℝ) = 3 * z x0 t) := by
  rcases step_cases x0 t with ⟨he, hz⟩ | ⟨he, hz⟩
  · have hz' : (2 : ℝ) * z x0 (t + 1) = z x0 t + 1 := by exact_mod_cast hz
    left
    refine ⟨he, ?_, hz'⟩
    rw [w_eq, w_eq, oddCount_succ, he, add_zero, pow_succ]
    field_simp
    linear_combination (2 : ℝ) ^ t * hz'
  · have hz' : (2 : ℝ) * z x0 (t + 1) = 3 * z x0 t := by exact_mod_cast hz
    right
    refine ⟨he, ?_, hz'⟩
    rw [w_eq, w_eq, oddCount_succ, he, pow_succ, pow_succ]
    field_simp
    linear_combination (2 : ℝ) ^ t * hz'

/-- `1 ≤ w_t ≤ 3^O(t)`, `w_t ≤ z_t ≤ z_0 w_t`. -/
theorem w_bounds (x0 t : ℕ) :
    1 ≤ w x0 t ∧ w x0 t ≤ (3 : ℝ) ^ oddCount x0 t ∧ w x0 t ≤ z x0 t ∧
      (z x0 t : ℝ) ≤ z x0 0 * w x0 t := by
  induction t with
  | zero =>
    rw [w_zero]
    refine ⟨le_refl _, by simp [oddCount], ?_, by simp⟩
    exact_mod_cast z_pos x0 0
  | succ t ih =>
    obtain ⟨h1, h2, h3, h4⟩ := ih
    have hz0 := one_le_z0 x0
    have hp : (1 : ℝ) ≤ 3 ^ oddCount x0 t := one_le_pow₀ (by norm_num)
    rcases w_step x0 t with ⟨he, hw, hz⟩ | ⟨he, hw, hz⟩
    · rw [oddCount_succ, he, add_zero]
      refine ⟨by linarith, by linarith, by linarith, ?_⟩
      nlinarith
    · rw [oddCount_succ, he, pow_succ]
      refine ⟨by linarith, by linarith, by linarith, ?_⟩
      nlinarith

theorem w_pos (x0 t : ℕ) : 0 < w x0 t := lt_of_lt_of_le one_pos (w_bounds x0 t).1

/-! ## The ratio `R_t = z_t / w_t` and its limit -/

/-- `R_t = z_t / w_t`. -/
noncomputable def Rt (x0 t : ℕ) : ℝ := z x0 t / w x0 t

theorem one_le_Rt (x0 t : ℕ) : 1 ≤ Rt x0 t := by
  unfold Rt
  rw [le_div_iff₀ (w_pos x0 t)]
  linarith [(w_bounds x0 t).2.2.1]

theorem Rt_succ_le (x0 t : ℕ) : Rt x0 (t + 1) ≤ Rt x0 t := by
  unfold Rt
  have hw := w_pos x0 t
  have hw1 := w_pos x0 (t + 1)
  have hwz := (w_bounds x0 t).2.2.1
  rw [div_le_div_iff₀ hw1 hw]
  rcases w_step x0 t with ⟨_, hw', hz⟩ | ⟨_, hw', hz⟩ <;> nlinarith

theorem Rt_antitone (x0 : ℕ) : Antitone (Rt x0) :=
  antitone_nat_of_succ_le (Rt_succ_le x0)

/-- The limit `R = lim R_t`. -/
noncomputable def Rlim (x0 : ℕ) : ℝ := ⨅ t, Rt x0 t

theorem Rt_bdd (x0 : ℕ) : BddBelow (Set.range (Rt x0)) :=
  ⟨1, by rintro _ ⟨t, rfl⟩; exact one_le_Rt x0 t⟩

theorem tendsto_Rt (x0 : ℕ) : Tendsto (Rt x0) atTop (𝓝 (Rlim x0)) :=
  tendsto_atTop_ciInf (Rt_antitone x0) (Rt_bdd x0)

theorem one_le_Rlim (x0 : ℕ) : 1 ≤ Rlim x0 :=
  le_ciInf (fun t => one_le_Rt x0 t)

theorem Rlim_le (x0 t : ℕ) : Rlim x0 ≤ Rt x0 t := ciInf_le (Rt_bdd x0) t

/-! ## The phase `log_3 w_t`, its drift and its fractional part -/

theorem rho_pos : 0 < rho := by
  unfold rho
  exact Real.logb_pos (by norm_num) (by norm_num)

theorem rho_lt_one : rho < 1 := by
  unfold rho
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  norm_num

theorem two_rho_gt_one : 1 < 2 * rho := by
  unfold rho
  rw [← Real.logb_rpow_eq_mul_logb_of_pos (by norm_num : (0 : ℝ) < 2)]
  rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by positivity)]
  norm_num

theorem three_rpow_rho : (3 : ℝ) ^ rho = 2 := by
  unfold rho
  exact Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)

/-- `Lambda_t = log_3 w_t`. -/
noncomputable def Lam (x0 t : ℕ) : ℝ := Real.logb 3 (w x0 t)

/-- The drift `D_t = Lambda_t - O(t) + t rho` (the proof's `Q_t`). -/
noncomputable def Dr (x0 t : ℕ) : ℝ := Lam x0 t - oddCount x0 t + t * rho

/-- The phase `theta_t = Lambda_t - ell_t`. -/
noncomputable def theta (x0 t : ℕ) : ℝ := Lam x0 t - ell x0 t

theorem ell_eq_floor (x0 t : ℕ) : ell x0 t = ⌊Lam x0 t⌋ := rfl

theorem theta_nonneg (x0 t : ℕ) : 0 ≤ theta x0 t := by
  unfold theta; rw [ell_eq_floor]; linarith [Int.floor_le (Lam x0 t)]

theorem theta_lt_one (x0 t : ℕ) : theta x0 t < 1 := by
  unfold theta; rw [ell_eq_floor]; linarith [Int.lt_floor_add_one (Lam x0 t)]

theorem theta_eq (x0 t : ℕ) : theta x0 t = k x0 t - t * rho + Dr x0 t := by
  unfold theta k Dr; push_cast; ring

theorem Lam_le (x0 t : ℕ) : Lam x0 t ≤ oddCount x0 t := by
  unfold Lam
  have h := (w_bounds x0 t).2.1
  have := Real.logb_le_logb_of_le (b := 3) (by norm_num) (w_pos x0 t) h
  rwa [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at this

theorem Lam_nonneg (x0 t : ℕ) : 0 ≤ Lam x0 t := by
  unfold Lam
  exact Real.logb_nonneg (by norm_num) (w_bounds x0 t).1

theorem k_nonneg (x0 t : ℕ) : 0 ≤ k x0 t := by
  unfold k
  have : ell x0 t ≤ oddCount x0 t := by
    rw [ell_eq_floor]; exact Int.floor_le_iff.mpr (by push_cast; linarith [Lam_le x0 t])
  omega

theorem w_eq_rpow (x0 t : ℕ) : w x0 t = (3 : ℝ) ^ Lam x0 t := by
  unfold Lam; rw [Real.rpow_logb (by norm_num) (by norm_num) (w_pos x0 t)]

/-- The drift increment is zero on an odd step and `log_3(1 + 1/w_t)` on an
even one; in all cases `0 ≤ D_(t+1) - D_t ≤ 1/(w_t log 3)`. -/
theorem Dr_step (x0 t : ℕ) :
    0 ≤ Dr x0 (t + 1) - Dr x0 t ∧
      Dr x0 (t + 1) - Dr x0 t ≤ 1 / (w x0 t * Real.log 3) := by
  have hw := w_pos x0 t
  have hl3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hpos : 0 < 1 / (w x0 t * Real.log 3) := by positivity
  rcases w_step x0 t with ⟨he, hw', _⟩ | ⟨he, hw', _⟩
  · have hw1 : w x0 (t + 1) = (w x0 t + 1) / 2 := by linarith
    have hD : Dr x0 (t + 1) - Dr x0 t = Real.logb 3 ((w x0 t + 1) / w x0 t) := by
      unfold Dr Lam
      rw [oddCount_succ, he, hw1, Real.logb_div (by linarith) (by norm_num),
        Real.logb_div (by linarith) hw.ne']
      unfold rho; push_cast; ring
    rw [hD]
    constructor
    · apply Real.logb_nonneg (by norm_num)
      rw [le_div_iff₀ hw]; linarith
    · unfold Real.logb
      rw [div_le_iff₀ hl3]
      have := Real.log_le_sub_one_of_pos (x := (w x0 t + 1) / w x0 t) (by positivity)
      have he2 : (w x0 t + 1) / w x0 t - 1 = 1 / w x0 t := by field_simp; ring
      have he3 : 1 / (w x0 t * Real.log 3) * Real.log 3 = 1 / w x0 t := by
        field_simp
      linarith
  · have hw1 : w x0 (t + 1) = 3 * w x0 t / 2 := by linarith
    have hD : Dr x0 (t + 1) - Dr x0 t = 0 := by
      unfold Dr Lam
      rw [oddCount_succ, he, hw1, Real.logb_div (by positivity) (by norm_num),
        Real.logb_mul (by norm_num) hw.ne', Real.logb_self_eq_one (by norm_num)]
      unfold rho; push_cast; ring
    rw [hD]
    exact ⟨le_refl _, hpos.le⟩

theorem Dr_mono (x0 : ℕ) : Monotone (Dr x0) :=
  monotone_nat_of_le_succ (fun t => by linarith [(Dr_step x0 t).1])

/-- The phase transport: `Lambda_(t+s) = Lambda_t + (O(t+s) - O(t)) - s rho + (D_(t+s) - D_t)`. -/
theorem Lam_add (x0 t s : ℕ) :
    Lam x0 (t + s) = Lam x0 t + ((oddCount x0 (t + s) : ℝ) - oddCount x0 t) - s * rho +
      (Dr x0 (t + s) - Dr x0 t) := by
  unfold Dr; push_cast; ring

/-! ## Divergence: the weight grows, the drift settles, the levels grow -/

theorem tendsto_w (x0 : ℕ) (hdiv : Diverges x0) : Tendsto (w x0) atTop atTop := by
  have hz : Tendsto (fun t => (z x0 t : ℝ)) atTop atTop := by
    have : Tendsto (fun t => (orbit x0 t : ℝ)) atTop atTop :=
      tendsto_natCast_atTop_atTop.comp hdiv
    refine tendsto_atTop_mono (fun t => ?_) this
    unfold z; push_cast; linarith
  have hz0 : (0 : ℝ) < z x0 0 := by exact_mod_cast z_pos x0 0
  have h2 : Tendsto (fun t => (z x0 t : ℝ) / z x0 0) atTop atTop :=
    hz.atTop_div_const hz0
  refine tendsto_atTop_mono (fun t => ?_) h2
  rw [div_le_iff₀ hz0]
  linarith [(w_bounds x0 t).2.2.2]

theorem tendsto_Dr_step (x0 : ℕ) (hdiv : Diverges x0) :
    Tendsto (fun t => Dr x0 (t + 1) - Dr x0 t) atTop (𝓝 0) := by
  have hl3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have h1 : Tendsto (fun t => 1 / (w x0 t * Real.log 3)) atTop (𝓝 0) := by
    have := ((tendsto_w x0 hdiv).atTop_mul_const hl3).inv_tendsto_atTop
    refine this.congr (fun t => ?_)
    simp [one_div]
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds h1
    (fun t => (Dr_step x0 t).1) (fun t => (Dr_step x0 t).2)

theorem tendsto_Dr_shift (x0 : ℕ) (hdiv : Diverges x0) (s : ℕ) :
    Tendsto (fun t => Dr x0 (t + s) - Dr x0 t) atTop (𝓝 0) := by
  induction s with
  | zero => simp
  | succ s ih =>
    have h1 : Tendsto (fun t => Dr x0 (t + s + 1) - Dr x0 (t + s)) atTop (𝓝 0) :=
      (tendsto_Dr_step x0 hdiv).comp (tendsto_add_atTop_nat s)
    have := h1.add ih
    simp only [add_zero] at this
    refine this.congr (fun t => ?_)
    simp only [← add_assoc]
    ring

theorem tendsto_Lam (x0 : ℕ) (hdiv : Diverges x0) : Tendsto (Lam x0) atTop atTop :=
  (Real.tendsto_logb_atTop (by norm_num)).comp (tendsto_w x0 hdiv)

theorem eventually_ell_ge (x0 : ℕ) (hdiv : Diverges x0) (h M : ℕ) :
    ∀ᶠ t in atTop, ∀ s ≤ M, (h : ℤ) ≤ ell x0 (t + s) := by
  have h1 : ∀ᶠ t in atTop, (h : ℝ) ≤ Lam x0 t := (tendsto_Lam x0 hdiv).eventually_ge_atTop _
  obtain ⟨T0, hT0⟩ := eventually_atTop.mp h1
  refine eventually_atTop.mpr ⟨T0, fun t ht s _ => ?_⟩
  rw [ell_eq_floor]
  exact Int.le_floor.mpr (by exact_mod_cast hT0 (t + s) (by omega))

/-! ## Depths, scores and pd times -/

/-- An even step starts at depth zero; an odd step lowers the depth by one. -/
theorem dep_step (x0 t : ℕ) : dep x0 t = 0 ∨ dep x0 t = dep x0 (t + 1) + 1 := by
  rcases step_cases x0 t with ⟨h, _⟩ | ⟨_, hz⟩
  · left
    have hodd : ¬ 2 ∣ z x0 t := by
      simp only [eps] at h
      simp only [z]; omega
    exact padicValNat.eq_zero_of_not_dvd hodd
  · right
    have h1 : padicValNat 2 (2 * z x0 (t + 1)) = padicValNat 2 (3 * z x0 t) := by
      rw [hz]
    rw [padicValNat.mul (by norm_num) (z_pos x0 (t + 1)).ne',
      padicValNat.mul (by norm_num) (z_pos x0 t).ne', padicValNat.self (by norm_num),
      padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 2 ∣ 3)] at h1
    simp only [dep]; omega

/-- A run of depth `d` descends one by one. -/
theorem dep_run (x0 t : ℕ) : ∀ r ≤ dep x0 t, dep x0 (t + r) + r = dep x0 t := by
  intro r
  induction r with
  | zero => simp
  | succ r ih =>
    intro hr
    have h1 := ih (by omega)
    rcases dep_step x0 (t + r) with h2 | h2
    · omega
    · show dep x0 (t + r + 1) + (r + 1) = dep x0 t; omega

theorem score_succ_ge (x0 t : ℕ) : score x0 t - 5 ≤ score x0 (t + 1) := by
  have := dep_step x0 t
  simp only [score]; push_cast; omega

theorem two_pow_mul_z_le (x0 t : ℕ) : 2 ^ t * z x0 t ≤ 3 ^ t * z x0 0 := by
  induction t with
  | zero => simp
  | succ t ih =>
    have h2 : 2 * z x0 (t + 1) ≤ 3 * z x0 t := by
      have := z_pos x0 t
      rcases step_cases x0 t with ⟨_, h⟩ | ⟨_, h⟩ <;> omega
    calc 2 ^ (t + 1) * z x0 (t + 1) = 2 ^ t * (2 * z x0 (t + 1)) := by ring
      _ ≤ 2 ^ t * (3 * z x0 t) := Nat.mul_le_mul_left _ h2
      _ = 3 * (2 ^ t * z x0 t) := by ring
      _ ≤ 3 * (3 ^ t * z x0 0) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ (t + 1) * z x0 0 := by ring

/-- Scores are bounded above: `3 d_t - 2 t < 3 z_0`. -/
theorem score_lt (x0 t : ℕ) : score x0 t < 3 * (z x0 0 : ℤ) := by
  set d := dep x0 t with hd
  have hdvd : 2 ^ d ≤ z x0 t := Nat.le_of_dvd (z_pos x0 t) pow_padicValNat_dvd
  have h1 : 2 ^ (d + t) ≤ 3 ^ t * z x0 0 := by
    calc 2 ^ (d + t) = 2 ^ t * 2 ^ d := by rw [pow_add, mul_comm]
      _ ≤ 2 ^ t * z x0 t := Nat.mul_le_mul_left _ hdvd
      _ ≤ 3 ^ t * z x0 0 := two_pow_mul_z_le x0 t
  have h2 : 2 ^ (3 * d + 3 * t) < 2 ^ (5 * t + 3 * z x0 0) := by
    calc 2 ^ (3 * d + 3 * t) = (2 ^ (d + t)) ^ 3 := by rw [← pow_mul]; ring_nf
      _ ≤ (3 ^ t * z x0 0) ^ 3 := Nat.pow_le_pow_left h1 3
      _ = 27 ^ t * z x0 0 ^ 3 := by rw [mul_pow, ← pow_mul, mul_comm t 3, pow_mul]; norm_num
      _ ≤ 32 ^ t * z x0 0 ^ 3 := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) t)
      _ < 32 ^ t * (2 ^ z x0 0) ^ 3 :=
          Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left Nat.lt_two_pow_self (by norm_num))
            (by positivity)
      _ = 2 ^ (5 * t + 3 * z x0 0) := by
          rw [pow_add, ← pow_mul, show (32 : ℕ) = 2 ^ 5 by norm_num, ← pow_mul,
            mul_comm (z x0 0) 3]
  have h3 := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp h2
  simp only [score, ← hd]; omega

/-- From any time, the score attains its suffix maximum at a pd time. -/
theorem exists_pd_max (x0 t : ℕ) :
    ∃ u, t ≤ u ∧ IsPd x0 u ∧ ∀ v, t ≤ v → score x0 v ≤ score x0 u := by
  obtain ⟨M, ⟨u, hu, rfl⟩, hM⟩ := Int.exists_greatest_of_bdd
    (P := fun y => ∃ v, t ≤ v ∧ score x0 v = y)
    ⟨3 * (z x0 0 : ℤ), fun y ⟨v, _, hv⟩ => hv ▸ (score_lt x0 v).le⟩ ⟨_, t, le_refl t, rfl⟩
  refine ⟨u, hu, fun v hv => hM _ ⟨v, by omega, rfl⟩, fun v hv => hM _ ⟨v, hv, rfl⟩⟩

/-! ## Windows of bounded pd gaps -/

/-- Under H2 there is a gap bound `G` such that arbitrarily late, arbitrarily long
windows have a pd time within `G` steps after each of their times: with bounded pd
depths every time has one, and with unbounded pd depths long consecutive pd blocks
occur cofinally (`G = 0`). -/
theorem window (x0 : ℕ) (hH2 : ∃ V, H2 x0 V) :
    ∃ G : ℕ, ∀ N L : ℕ, ∃ a, N ≤ a ∧ ∀ i ≤ L, ∃ j ≤ G, IsPd x0 (a + i + j) := by
  classical
  by_cases hb : ∃ D, ∀ t, IsPd x0 t → dep x0 t ≤ D
  · obtain ⟨D, hD⟩ := hb
    refine ⟨2 * D, fun N L => ⟨N, le_refl N, fun i _ => ?_⟩⟩
    obtain ⟨u, hu, hpd, hmax⟩ := exists_pd_max x0 (N + i)
    have h1 := hmax (N + i) (le_refl _)
    have h2 := hD u hpd
    refine ⟨u - (N + i), ?_, by rwa [Nat.add_sub_cancel' hu]⟩
    simp only [score] at h1
    omega
  · push Not at hb
    obtain ⟨V, hV⟩ := hH2
    refine ⟨0, fun N L => ?_⟩
    set D0 := 5 * L + 5 * V + 10 + ∑ t ∈ Finset.range N, dep x0 t with hD0
    obtain ⟨p, hpp, hpd⟩ := hb D0
    have hpN : N ≤ p := by
      by_contra hlt
      have : dep x0 p ≤ ∑ t ∈ Finset.range N, dep x0 t :=
        Finset.single_le_sum (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr (by omega))
      omega
    obtain ⟨T, hTp, hTpd, hTV⟩ := hV (p + 1)
    set Sset := (Finset.Icc p T).filter (fun t => IsPd x0 t ∧ D0 < dep x0 t) with hS
    have hpS : p ∈ Sset := by
      rw [hS, Finset.mem_filter, Finset.mem_Icc]; exact ⟨⟨le_refl p, by omega⟩, hpp, hpd⟩
    obtain ⟨t, htS, htle⟩ : ∃ t ∈ Sset, ∀ v ∈ Sset, v ≤ t :=
      ⟨Sset.max' ⟨p, hpS⟩, Finset.max'_mem _ _, fun v hv => Finset.le_max' _ v hv⟩
    rw [hS, Finset.mem_filter, Finset.mem_Icc] at htS
    obtain ⟨⟨hpt, htT⟩, htpd, htD⟩ := htS
    have htmax : ∀ v, t < v → v ≤ T → IsPd x0 v → dep x0 v ≤ D0 := by
      intro v hv hvT hvpd
      by_contra hcon
      have hvS : v ∈ Sset := by
        rw [hS, Finset.mem_filter, Finset.mem_Icc]; exact ⟨⟨by omega, hvT⟩, hvpd, by omega⟩
      have := htle v hvS
      omega
    -- the consecutive block t, t+1, ..., t+L
    have hblock : ∀ i ≤ L, IsPd x0 (t + i) ∧ dep x0 (t + i) + i = dep x0 t := by
      intro i
      induction i with
      | zero => intro _; simp [htpd]
      | succ i ih =>
        intro hi
        obtain ⟨hipd, hidep⟩ := ih (by omega)
        -- the next pd time after t+i
        have hex : ∃ u, t + i < u ∧ IsPd x0 u := by
          obtain ⟨u, hu, hupd, _⟩ := exists_pd_max x0 (t + i + 1)
          exact ⟨u, by omega, hupd⟩
        obtain ⟨u, hu1, hu2⟩ : ∃ u, (t + i < u ∧ IsPd x0 u) ∧
            ∀ v, t + i < v → v < u → ¬ IsPd x0 v :=
          ⟨Nat.find hex, Nat.find_spec hex, fun v hv1 hv2 hvpd =>
            Nat.find_min hex hv2 ⟨hv1, hvpd⟩⟩
        have hscore : score x0 (t + i) - 5 ≤ score x0 u := by
          obtain ⟨u', hu', hu'pd, hu'max⟩ := exists_pd_max x0 (t + i + 1)
          have hle : u ≤ u' := by
            by_contra hlt
            exact hu2 u' (by omega) (by omega) hu'pd
          have := hu1.2 u' hle
          have := hu'max (t + i + 1) (le_refl _)
          have := score_succ_ge x0 (t + i)
          omega
        -- T lies beyond t+i
        have hTi : t + i < T := by
          by_contra hle
          have hr := dep_run x0 t (T - t) (by omega)
          rw [Nat.add_sub_cancel' htT] at hr
          omega
        have hun : u = t + i + 1 := by
          by_contra hne
          have hu3 : t + i + 2 ≤ u := by omega
          by_cases hr : u - (t + i) ≤ dep x0 (t + i)
          · have hrun := dep_run x0 (t + i) (u - (t + i)) hr
            rw [Nat.add_sub_cancel' hu1.1.le] at hrun
            simp only [score] at hscore
            omega
          · have huT : u ≤ T := by
              by_contra hlt
              exact hu2 T hTi (by omega) hTpd
            have := htmax u (by omega) huT hu1.2
            simp only [score] at hscore
            omega
        refine ⟨by rw [← add_assoc, ← hun]; exact hu1.2, ?_⟩
        have := dep_run x0 (t + i) 1 (by omega)
        show dep x0 (t + i + 1) + (i + 1) = dep x0 t
        omega
    exact ⟨t, by omega, fun i hi => ⟨0, le_refl 0, by simpa using (hblock i hi).1⟩⟩

/-! ## The rotation by `rho` and its finite nets -/

/-- `rho = log_3 2` is irrational: `k rho = j` with `k > 0` would give `3^j = 2^k`. -/
theorem rho_mul_ne_int (j k : ℤ) (hk : 0 < k) : (k : ℝ) * rho ≠ j := by
  intro h
  have h1 : (3 : ℝ) ^ ((k : ℝ) * rho) = (2 : ℝ) ^ (k : ℝ) := by
    rw [mul_comm, Real.rpow_mul (by norm_num), three_rpow_rho]
  rw [h, Real.rpow_intCast, Real.rpow_intCast] at h1
  obtain ⟨b, rfl⟩ : ∃ b : ℕ, k = b := ⟨k.toNat, (Int.toNat_of_nonneg hk.le).symm⟩
  have hb : 1 ≤ b := by exact_mod_cast hk
  have hj : 0 ≤ j := by
    by_contra hneg
    have h3 : (3 : ℝ) ^ j < 1 := zpow_lt_one_of_neg₀ (by norm_num) (by omega)
    have h4 : (1 : ℝ) < 2 ^ ((b : ℤ)) := by
      rw [zpow_natCast]; exact one_lt_pow₀ (by norm_num) (by omega)
    linarith
  obtain ⟨a, rfl⟩ : ∃ a : ℕ, j = a := ⟨j.toNat, (Int.toNat_of_nonneg hj).symm⟩
  rw [zpow_natCast, zpow_natCast] at h1
  have h2 : (3 : ℕ) ^ a = 2 ^ b := by exact_mod_cast h1
  have h5 : 2 ∣ 3 ^ a := h2 ▸ dvd_pow_self 2 (by omega)
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h5
  omega

/-- Finitely many rotation steps form a uniform `ε`-net of the circle. -/
theorem rotation_net {ε : ℝ} (hε : 0 < ε) :
    ∃ L : ℕ, ∀ ψ φ : ℝ, ∃ i ≤ L, ∃ n : ℤ, |ψ - i * rho + n - φ| < ε := by
  obtain ⟨n0, hn0⟩ := exists_nat_one_div_lt hε
  obtain ⟨j, k, hk, hkn, hjk⟩ := Real.exists_int_int_abs_mul_sub_le rho (n := n0 + 1) (by omega)
  set δ := (k : ℝ) * rho - j with hδ
  have hδ0 : δ ≠ 0 := sub_ne_zero.mpr (rho_mul_ne_int j k hk)
  have hδε : |δ| < ε := by
    calc |δ| ≤ 1 / ((n0 + 1 : ℕ) + 1 : ℝ) := hjk
      _ ≤ 1 / ((n0 : ℝ) + 1) := by
          apply one_div_le_one_div_of_le (by positivity); push_cast; linarith
      _ < ε := hn0
  have hδpos : 0 < |δ| := abs_pos.mpr hδ0
  obtain ⟨kn, rfl⟩ : ∃ kn : ℕ, k = kn := ⟨k.toNat, (Int.toNat_of_nonneg hk.le).symm⟩
  set P := ⌈1 / |δ|⌉₊ with hP
  refine ⟨kn * P, fun ψ φ => ?_⟩
  rcases lt_or_gt_of_ne hδ0 with hneg | hpos
  · -- δ < 0: step forward by |δ|
    set x := Int.fract (φ - ψ) with hx
    have hx0 := Int.fract_nonneg (φ - ψ)
    have hx1 := Int.fract_lt_one (φ - ψ)
    set i0 := ⌊x / |δ|⌋₊ with hi0
    have hi0le : (i0 : ℝ) ≤ x / |δ| := Nat.floor_le (by positivity)
    have hi0lt : x / |δ| < i0 + 1 := Nat.lt_floor_add_one _
    have hi0P : i0 ≤ P := by
      apply Nat.floor_le_of_le
      calc x / |δ| ≤ 1 / |δ| := div_le_div_of_nonneg_right hx1.le hδpos.le
        _ ≤ P := Nat.le_ceil _
    refine ⟨kn * i0, Nat.mul_le_mul_left _ hi0P, i0 * j + ⌊φ - ψ⌋, ?_⟩
    have habs : |δ| = -δ := abs_of_neg hneg
    have hfr : φ - ψ = ⌊φ - ψ⌋ + x := by rw [hx, Int.floor_add_fract]
    have e : ψ - ((kn * i0 : ℕ) : ℝ) * rho + ((i0 * j + ⌊φ - ψ⌋ : ℤ) : ℝ) - φ =
        i0 * |δ| - x := by
      rw [habs, hδ]; push_cast; linarith
    rw [e, abs_lt]
    rw [le_div_iff₀ hδpos] at hi0le
    rw [div_lt_iff₀ hδpos] at hi0lt
    constructor <;> nlinarith
  · -- δ > 0: step backward by δ
    set x := Int.fract (ψ - φ) with hx
    have hx0 := Int.fract_nonneg (ψ - φ)
    have hx1 := Int.fract_lt_one (ψ - φ)
    set i0 := ⌊x / |δ|⌋₊ with hi0
    have hi0le : (i0 : ℝ) ≤ x / |δ| := Nat.floor_le (by positivity)
    have hi0lt : x / |δ| < i0 + 1 := Nat.lt_floor_add_one _
    have hi0P : i0 ≤ P := by
      apply Nat.floor_le_of_le
      calc x / |δ| ≤ 1 / |δ| := div_le_div_of_nonneg_right hx1.le hδpos.le
        _ ≤ P := Nat.le_ceil _
    refine ⟨kn * i0, Nat.mul_le_mul_left _ hi0P, i0 * j - ⌊ψ - φ⌋, ?_⟩
    have habs : |δ| = δ := abs_of_pos hpos
    have hfr : ψ - φ = ⌊ψ - φ⌋ + x := by rw [hx, Int.floor_add_fract]
    have e : ψ - ((kn * i0 : ℕ) : ℝ) * rho + ((i0 * j - ⌊ψ - φ⌋ : ℤ) : ℝ) - φ =
        x - i0 * |δ| := by
      rw [habs, hδ]; push_cast; linarith
    rw [e, abs_lt]
    rw [le_div_iff₀ hδpos] at hi0le
    rw [div_lt_iff₀ hδpos] at hi0lt
    constructor <;> nlinarith

/-! ## Limiting pd phases and the Baire argument -/

/-- The drift over a fixed horizon is eventually uniformly small. -/
theorem eventually_Dr_small (x0 : ℕ) (hdiv : Diverges x0) (L : ℕ) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ t in atTop, ∀ s ≤ L, Dr x0 (t + s) - Dr x0 t < ε := by
  filter_upwards [(tendsto_Dr_shift x0 hdiv L).eventually (gt_mem_nhds hε)] with t ht s hs
  have := Dr_mono x0 (show t + s ≤ t + L by omega)
  linarith

/-- `φ` is a limiting pd phase: pd phases approach it modulo one arbitrarily late. -/
def PdLimit (x0 : ℕ) (φ : ℝ) : Prop :=
  ∀ ε > 0, ∀ N : ℕ, ∃ t, N ≤ t ∧ IsPd x0 t ∧ ∃ n : ℤ, |Lam x0 t + n - φ| < ε

theorem pdLimit_closed (x0 : ℕ) : IsClosed {φ | PdLimit x0 φ} := by
  apply isClosed_of_closure_subset
  intro φ hφ ε hε N
  obtain ⟨b, hb, hdist⟩ := Metric.mem_closure_iff.mp hφ (ε / 2) (by linarith)
  obtain ⟨t, ht, hpd, n, hn⟩ := hb (ε / 2) (by linarith) N
  refine ⟨t, ht, hpd, n, ?_⟩
  rw [Real.dist_eq] at hdist
  calc |Lam x0 t + n - φ| = |(Lam x0 t + n - b) + (b - φ)| := by ring_nf
    _ ≤ |Lam x0 t + n - b| + |b - φ| := abs_add_le _ _
    _ < ε / 2 + ε / 2 := by rw [abs_sub_comm] at hdist; linarith
    _ = ε := by ring

theorem pdLimit_add_int (x0 : ℕ) (φ : ℝ) (m : ℤ) (h : PdLimit x0 (φ + m)) : PdLimit x0 φ := by
  intro ε hε N
  obtain ⟨t, ht, hpd, n, hn⟩ := h ε hε N
  refine ⟨t, ht, hpd, n - m, ?_⟩
  push_cast
  calc |Lam x0 t + (n - m) - φ| = |Lam x0 t + n - (φ + m)| := by ring_nf
    _ < ε := hn

/-- Within a window of bounded pd gaps, a rotation net puts a pd phase near every
shifted target `φ - j rho`. -/
theorem approx (x0 : ℕ) (hdiv : Diverges x0) (G : ℕ)
    (hG : ∀ N L : ℕ, ∃ a, N ≤ a ∧ ∀ i ≤ L, ∃ j ≤ G, IsPd x0 (a + i + j))
    (φ : ℝ) {ε : ℝ} (hε : 0 < ε) (N : ℕ) :
    ∃ j ≤ G, ∃ t, N ≤ t ∧ IsPd x0 t ∧ ∃ n : ℤ, |Lam x0 t + n - (φ - j * rho)| < ε := by
  obtain ⟨L, hL⟩ := rotation_net (ε := ε / 2) (by linarith)
  obtain ⟨T0, hT0⟩ := eventually_atTop.mp (eventually_Dr_small x0 hdiv (L + G) (ε := ε / 2)
    (by linarith))
  obtain ⟨a, ha, hwin⟩ := hG (max N T0) L
  obtain ⟨i, hi, n, hn⟩ := hL (Lam x0 a) φ
  obtain ⟨j, hj, hpd⟩ := hwin i hi
  refine ⟨j, hj, a + i + j, by omega, hpd,
    n - ((oddCount x0 (a + (i + j)) : ℤ) - oddCount x0 a), ?_⟩
  have hD := hT0 a (by omega) (i + j) (by omega)
  have hD0 := Dr_mono x0 (show a ≤ a + (i + j) by omega)
  have hL' := Lam_add x0 a (i + j)
  rw [show a + i + j = a + (i + j) by ring, hL']
  push_cast
  calc |Lam x0 a + ((oddCount x0 (a + (i + j)) : ℝ) - oddCount x0 a) - ((i : ℝ) + j) * rho +
        (Dr x0 (a + (i + j)) - Dr x0 a) + (n - ((oddCount x0 (a + (i + j)) : ℝ) -
          oddCount x0 a)) - (φ - j * rho)|
      = |(Lam x0 a - i * rho + n - φ) + (Dr x0 (a + (i + j)) - Dr x0 a)| := by ring_nf
    _ ≤ |Lam x0 a - i * rho + n - φ| + |Dr x0 (a + (i + j)) - Dr x0 a| := abs_add_le _ _
    _ < ε / 2 + ε / 2 := by
        rw [abs_of_nonneg (show (0 : ℝ) ≤ Dr x0 (a + (i + j)) - Dr x0 a by linarith)]
        linarith
    _ = ε := by ring

/-- Every phase has a shift `φ - j rho`, `j ≤ G`, that is a limiting pd phase. -/
theorem cover (x0 : ℕ) (hdiv : Diverges x0) (G : ℕ)
    (hG : ∀ N L : ℕ, ∃ a, N ≤ a ∧ ∀ i ≤ L, ∃ j ≤ G, IsPd x0 (a + i + j)) (φ : ℝ) :
    ∃ j : Fin (G + 1), PdLimit x0 (φ - (j : ℕ) * rho) := by
  by_contra hcon
  push Not at hcon
  have hbad : ∀ j : Fin (G + 1), ∃ ε > 0, ∃ N : ℕ, ∀ t, N ≤ t → IsPd x0 t →
      ∀ n : ℤ, ε ≤ |Lam x0 t + n - (φ - (j : ℕ) * rho)| := by
    intro j
    have := hcon j
    unfold PdLimit at this
    push Not at this
    exact this
  choose εf hεf Nf hNf using hbad
  set ε := Finset.univ.inf' ⟨0, Finset.mem_univ _⟩ εf with hε
  have hεpos : 0 < ε := (Finset.lt_inf'_iff _).mpr (fun j _ => hεf j)
  obtain ⟨j, hj, t, ht, hpd, n, hn⟩ := approx x0 hdiv G hG φ hεpos (∑ i, Nf i)
  have h1 := hNf ⟨j, by omega⟩ t (le_trans (Finset.single_le_sum (fun _ _ => Nat.zero_le _)
    (Finset.mem_univ _)) ht) hpd n
  have h2 : ε ≤ εf ⟨j, by omega⟩ := Finset.inf'_le _ (Finset.mem_univ _)
  simp only at h1
  linarith

/-- The limiting pd phases contain an interval: some subinterval `(alpha, beta)` of
`[0, 1]` has pd phases in each of its open subintervals arbitrarily late. -/
theorem occurrence (x0 : ℕ) (hdiv : Diverges x0) (hH2 : ∃ V, H2 x0 V) :
    ∃ α β : ℝ, 0 ≤ α ∧ α < β ∧ β ≤ 1 ∧
      ∀ α' β' : ℝ, α ≤ α' → α' < β' → β' ≤ β → ∀ N : ℕ,
        ∃ t, N ≤ t ∧ IsPd x0 t ∧ α' < theta x0 t ∧ theta x0 t < β' := by
  obtain ⟨G, hG⟩ := window x0 hH2
  set F : Fin (G + 1) → Set ℝ := fun j => {φ | PdLimit x0 (φ - (j : ℕ) * rho)} with hF
  have hFc : ∀ j, IsClosed (F j) := fun j =>
    (pdLimit_closed x0).preimage (continuous_id.sub continuous_const)
  have hFu : ⋃ j, F j = Set.univ := by
    ext φ
    simp only [Set.mem_iUnion, Set.mem_univ, iff_true]
    exact cover x0 hdiv G hG φ
  obtain ⟨j, φ0, hφ0⟩ := nonempty_interior_of_iUnion_of_closed hFc hFu
  obtain ⟨r, hr, hball⟩ := Metric.mem_nhds_iff.mp (mem_interior_iff_mem_nhds.mp hφ0)
  set c := φ0 - (j : ℕ) * rho with hc
  have hPc : ∀ φ, |φ - c| < r → PdLimit x0 φ := by
    intro φ hφ
    have : φ + (j : ℕ) * rho ∈ F j := hball (by
      rw [Metric.mem_ball, Real.dist_eq]
      calc |φ + (j : ℕ) * rho - φ0| = |φ - c| := by rw [hc]; ring_nf
        _ < r := hφ)
    simpa [hF] using this
  set r' := min r (1 / 2) with hr'
  have hr'pos : 0 < r' := lt_min hr (by norm_num)
  have hr'r : r' ≤ r := min_le_left _ _
  set f := Int.fract (c - r') with hf
  have hf0 := Int.fract_nonneg (c - r')
  have hf1 := Int.fract_lt_one (c - r')
  have hfl : c - r' = ⌊c - r'⌋ + f := by rw [hf, Int.floor_add_fract]
  refine ⟨f, min (f + 2 * r') 1, hf0, lt_min (by linarith) hf1, min_le_right _ _, ?_⟩
  intro α' β' hα' hαβ hβ' N
  have hβ1 : β' ≤ f + 2 * r' := hβ'.trans (min_le_left _ _)
  have hβ2 : β' ≤ 1 := hβ'.trans (min_le_right _ _)
  set μ := (α' + β') / 2 with hμ
  have hPμ : PdLimit x0 μ := by
    apply pdLimit_add_int x0 μ ⌊c - r'⌋
    apply hPc
    rw [abs_lt]; constructor <;> linarith
  obtain ⟨t, ht, hpd, n, hn⟩ := hPμ ((β' - α') / 2) (by linarith) N
  rw [abs_lt] at hn
  have hfl' : ⌊Lam x0 t⌋ = -n := by
    rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  have hth : theta x0 t = Lam x0 t + n := by
    unfold theta; rw [ell_eq_floor, hfl']; push_cast; ring
  refine ⟨t, ht, hpd, ?_, ?_⟩ <;> rw [hth] <;> linarith

/-! ## The ideal phase model at scale `H` -/

/-- The ideal clock count `b_s(y) = ceil(s rho - log_3(y/H))`. -/
noncomputable def bI (H : ℝ) (s : ℕ) (y : ℝ) : ℤ := ⌈(s : ℝ) * rho - Real.logb 3 (y / H)⌉

/-- The ideal quotient `U_s(y) = floor(3^b_s(y) y / 2^s)`. -/
noncomputable def UI (H : ℝ) (s : ℕ) (y : ℝ) : ℤ := ⌊(3 : ℝ) ^ bI H s y * y / 2 ^ s⌋

/-- The clock points `H 2^r / 3^n` of row `r`. -/
noncomputable def cp (H : ℝ) (r : ℕ) (n : ℤ) : ℝ := H * 2 ^ r / (3 : ℝ) ^ n

theorem three_rpow_sub (r : ℕ) (n : ℤ) :
    (3 : ℝ) ^ ((r : ℝ) * rho - n) = 2 ^ r / (3 : ℝ) ^ n := by
  rw [Real.rpow_sub (by norm_num), mul_comm, Real.rpow_mul (by norm_num), three_rpow_rho,
    Real.rpow_natCast, Real.rpow_intCast]

theorem cp_pos {H : ℝ} (hH : 0 < H) (r : ℕ) (n : ℤ) : 0 < cp H r n := by
  unfold cp; positivity

/-- `b_r(y) = n` exactly on `[H 2^r / 3^n, 3 H 2^r / 3^n)`. -/
theorem bI_eq_iff {H y : ℝ} (hH : 0 < H) (hy : 0 < y) (r : ℕ) (n : ℤ) :
    bI H r y = n ↔ cp H r n ≤ y ∧ y < 3 * cp H r n := by
  unfold bI cp
  rw [Int.ceil_eq_iff]
  have h3n : (0 : ℝ) < 3 ^ n := zpow_pos (by norm_num) n
  have hyH : 0 < y / H := div_pos hy hH
  have key1 : (r : ℝ) * rho - n ≤ Real.logb 3 (y / H) ↔ H * 2 ^ r / 3 ^ n ≤ y := by
    rw [Real.le_logb_iff_rpow_le (by norm_num) hyH, three_rpow_sub,
      div_le_div_iff₀ h3n hH, div_le_iff₀ h3n]
    constructor <;> intro h <;> linarith
  have key2 : Real.logb 3 (y / H) < (r : ℝ) * rho - n + 1 ↔ y < 3 * (H * 2 ^ r / 3 ^ n) := by
    rw [Real.logb_lt_iff_lt_rpow (by norm_num) hyH, Real.rpow_add (by norm_num), three_rpow_sub,
      Real.rpow_one, div_lt_iff₀ hH]
    have : 2 ^ r / (3 : ℝ) ^ n * 3 * H = 3 * (H * 2 ^ r / 3 ^ n) := by ring
    rw [this]
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨key1.mp (by linarith), key2.mp (by linarith)⟩
  · rintro ⟨h1, h2⟩
    have := key1.mpr h1
    have := key2.mpr h2
    constructor <;> linarith

theorem bI_mono (H y : ℝ) {r q : ℕ} (h : r ≤ q) : bI H r y ≤ bI H q y := by
  apply Int.ceil_mono
  have : (r : ℝ) ≤ q := by exact_mod_cast h
  have := rho_pos
  nlinarith

theorem bI_lt (H y : ℝ) {r q : ℕ} (h : r + 2 ≤ q) : bI H r y < bI H q y := by
  have hq : (r : ℝ) + 2 ≤ q := by exact_mod_cast h
  have h2 := two_rho_gt_one
  have h1 := Int.ceil_lt_add_one ((r : ℝ) * rho - Real.logb 3 (y / H))
  have h3 := Int.le_ceil ((q : ℝ) * rho - Real.logb 3 (y / H))
  have := rho_pos
  have : ((bI H r y : ℤ) : ℝ) < bI H q y := by
    unfold bI; nlinarith
  exact_mod_cast this

/-- On `(H, 3H)` the clock count of row `r` is `K_r` or `K_r - 1`. -/
theorem bI_range {H y : ℝ} (hH : 0 < H) (h1 : H < y) (h3 : y < 3 * H) (r : ℕ) :
    Kc r - 1 ≤ bI H r y ∧ bI H r y ≤ Kc r := by
  have hyH : 1 < y / H := by rw [lt_div_iff₀ hH]; linarith
  have hl0 : 0 < Real.logb 3 (y / H) := Real.logb_pos (by norm_num) hyH
  have hl1 : Real.logb 3 (y / H) < 1 := by
    rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by linarith), Real.rpow_one,
      div_lt_iff₀ hH]; linarith
  unfold bI Kc
  constructor
  · rw [← Int.ceil_sub_one]; apply Int.ceil_mono; linarith
  · apply Int.ceil_mono; linarith

/-- Away from its clock points, a row is locally constant in its clock count; its
quotient takes the value `ceil(X) - 1` just left of the point and `floor(X)` from
the point on, with `X = 3^b y / 2^r`. -/
theorem row_local {H y0 : ℝ} (hH : 0 < H) (hy0 : 0 < y0) (r : ℕ)
    (hcp : ∀ n : ℤ, y0 ≠ cp H r n) :
    ∃ δ > 0, (∀ y, y0 - δ < y → y < y0 → bI H r y = bI H r y0 ∧
        UI H r y = ⌈(3 : ℝ) ^ bI H r y0 * y0 / 2 ^ r⌉ - 1) ∧
      (∀ y, y0 ≤ y → y < y0 + δ → bI H r y = bI H r y0 ∧ UI H r y = UI H r y0) := by
  set n := bI H r y0 with hn
  obtain ⟨hc1, hc2⟩ := (bI_eq_iff hH hy0 r n).mp rfl
  have hc1' : cp H r n < y0 := lt_of_le_of_ne hc1 (fun h => hcp n h.symm)
  have hcpos := cp_pos hH r n
  set c : ℝ := (3 : ℝ) ^ n / 2 ^ r with hc
  have hcpos' : 0 < c := by positivity
  set X0 := (3 : ℝ) ^ n * y0 / 2 ^ r with hX0
  have hXc : ∀ y, (3 : ℝ) ^ n * y / 2 ^ r = X0 + c * (y - y0) := by
    intro y; rw [hX0, hc]; ring
  have hg1 : 0 < X0 - (⌈X0⌉ - 1) := by linarith [Int.ceil_lt_add_one X0]
  have hg2 : 0 < (⌊X0⌋ + 1) - X0 := by linarith [Int.lt_floor_add_one X0]
  set δ := min (min (y0 - cp H r n) (3 * cp H r n - y0))
    (min (X0 - (⌈X0⌉ - 1)) ((⌊X0⌋ + 1) - X0) / c) with hδ
  have hδpos : 0 < δ := by
    apply lt_min (lt_min (by linarith) (by linarith)) (div_pos (lt_min hg1 hg2) hcpos')
  have hδ1 : δ ≤ y0 - cp H r n := (min_le_left _ _).trans (min_le_left _ _)
  have hδ2 : δ ≤ 3 * cp H r n - y0 := (min_le_left _ _).trans (min_le_right _ _)
  have hδ3 : c * δ ≤ X0 - (⌈X0⌉ - 1) := by
    have : δ ≤ min (X0 - (⌈X0⌉ - 1)) ((⌊X0⌋ + 1) - X0) / c := min_le_right _ _
    rw [le_div_iff₀ hcpos'] at this
    linarith [min_le_left (X0 - (⌈X0⌉ - 1)) ((⌊X0⌋ + 1) - X0)]
  have hδ4 : c * δ ≤ (⌊X0⌋ + 1) - X0 := by
    have : δ ≤ min (X0 - (⌈X0⌉ - 1)) ((⌊X0⌋ + 1) - X0) / c := min_le_right _ _
    rw [le_div_iff₀ hcpos'] at this
    linarith [min_le_right (X0 - (⌈X0⌉ - 1)) ((⌊X0⌋ + 1) - X0)]
  refine ⟨δ, hδpos, fun y hy1 hy2 => ?_, fun y hy1 hy2 => ?_⟩
  · have hb : bI H r y = n :=
      (bI_eq_iff hH (by linarith) r n).mpr ⟨by linarith, by linarith⟩
    refine ⟨hb, ?_⟩
    unfold UI
    rw [hb, Int.floor_eq_iff, hXc]
    push_cast
    constructor
    · nlinarith
    · nlinarith [Int.le_ceil X0]
  · have hb : bI H r y = n :=
      (bI_eq_iff hH (by linarith) r n).mpr ⟨by linarith, by linarith⟩
    refine ⟨hb, ?_⟩
    unfold UI
    rw [hb, ← hn, ← hX0, Int.floor_eq_iff, hXc]
    constructor
    · nlinarith [Int.floor_le X0]
    · nlinarith

/-- `rows_local` for all rows `r ≤ M` at once. -/
theorem rows_local {H y0 : ℝ} (hH : 0 < H) (hy0 : 0 < y0) (M : ℕ)
    (hcp : ∀ r ≤ M, ∀ n : ℤ, y0 ≠ cp H r n) :
    ∃ δ > 0, (∀ y, y0 - δ < y → y < y0 → ∀ r ≤ M, bI H r y = bI H r y0 ∧
        UI H r y = ⌈(3 : ℝ) ^ bI H r y0 * y0 / 2 ^ r⌉ - 1) ∧
      (∀ y, y0 ≤ y → y < y0 + δ → ∀ r ≤ M, bI H r y = bI H r y0 ∧ UI H r y = UI H r y0) := by
  induction M with
  | zero =>
    obtain ⟨δ, hδ, hl, hr⟩ := row_local hH hy0 0 (hcp 0 (le_refl 0))
    refine ⟨δ, hδ, fun y h1 h2 r hr' => ?_, fun y h1 h2 r hr' => ?_⟩
    · obtain rfl : r = 0 := by omega
      exact hl y h1 h2
    · obtain rfl : r = 0 := by omega
      exact hr y h1 h2
  | succ M ih =>
    obtain ⟨δ1, hδ1, hl1, hr1⟩ := ih (fun r hr => hcp r (by omega))
    obtain ⟨δ2, hδ2, hl2, hr2⟩ := row_local hH hy0 (M + 1) (hcp (M + 1) (le_refl _))
    refine ⟨min δ1 δ2, lt_min hδ1 hδ2, fun y h1 h2 r hr' => ?_, fun y h1 h2 r hr' => ?_⟩
    · rcases Nat.lt_or_ge r (M + 1) with hlt | hge
      · exact hl1 y (by linarith [min_le_left δ1 δ2]) h2 r (by omega)
      · obtain rfl : r = M + 1 := by omega
        exact hl2 y (by linarith [min_le_right δ1 δ2]) h2
    · rcases Nat.lt_or_ge r (M + 1) with hlt | hge
      · exact hr1 y h1 (by linarith [min_le_left δ1 δ2]) r (by omega)
      · obtain rfl : r = M + 1 := by omega
        exact hr2 y h1 (by linarith [min_le_right δ1 δ2])

/-! ## Integral jumps at odd, `3`-free boundaries -/

theorem jump_of_int {X : ℝ} {n : ℤ} (h : X = n) : ⌊X⌋ - ⌈X⌉ + 1 = 1 := by
  subst h; simp

theorem jump_of_not_int {X : ℝ} (h : ∀ n : ℤ, X ≠ n) : ⌊X⌋ - ⌈X⌉ + 1 = 0 := by
  have hlt : (⌊X⌋ : ℝ) < X := lt_of_le_of_ne (Int.floor_le X) (fun e => h _ e.symm)
  have : ⌈X⌉ = ⌊X⌋ + 1 := by
    rw [Int.ceil_eq_iff]; push_cast
    constructor <;> linarith [Int.lt_floor_add_one X]
  omega

/-- At the boundary `y0 = j 2^q / 3^b` (`j` prime to six), the floor argument of row
`r` with clock count `b'` is `j 3^(b'-b) 2^(q-r)`. -/
theorem floorArg_eq {j : ℤ} {q r : ℕ} {b b' : ℤ} :
    (3 : ℝ) ^ b' * ((j : ℝ) * 2 ^ q / (3 : ℝ) ^ b) / 2 ^ r =
      (j : ℝ) * (3 : ℝ) ^ (b' - b) * 2 ^ q / 2 ^ r := by
  rw [zpow_sub₀ (by norm_num)]
  field_simp

theorem floorArg_above {j : ℤ} (hj2 : ¬ (2 : ℤ) ∣ j) {q r : ℕ} (hqr : q < r) {b b' : ℤ}
    (hb : b ≤ b') : ∀ n : ℤ, (3 : ℝ) ^ b' * ((j : ℝ) * 2 ^ q / (3 : ℝ) ^ b) / 2 ^ r ≠ n := by
  intro n hn
  rw [floorArg_eq] at hn
  obtain ⟨e, he⟩ : ∃ e : ℕ, b' - b = e := ⟨(b' - b).toNat, (Int.toNat_of_nonneg (by omega)).symm⟩
  rw [he, zpow_natCast] at hn
  have h2 : (2 : ℝ) ^ r = 2 ^ q * 2 ^ (r - q) := by rw [← pow_add]; congr 1; omega
  rw [h2] at hn
  have hR : (j : ℝ) * 3 ^ e = n * 2 ^ (r - q) := by
    field_simp at hn; linarith
  have hZ : j * 3 ^ e = n * 2 ^ (r - q) := by exact_mod_cast hR
  have hd : (2 : ℤ) ∣ j * 3 ^ e := by
    rw [hZ]; exact Dvd.dvd.mul_left (dvd_pow_self 2 (by omega)) n
  rcases Int.prime_two.dvd_or_dvd hd with h | h
  · exact hj2 h
  · have := Int.prime_two.dvd_of_dvd_pow h; omega

theorem floorArg_below {j : ℤ} (hj3 : ¬ (3 : ℤ) ∣ j) {q r : ℕ} (hqr : r ≤ q) {b b' : ℤ}
    (hb : b' < b) : ∀ n : ℤ, (3 : ℝ) ^ b' * ((j : ℝ) * 2 ^ q / (3 : ℝ) ^ b) / 2 ^ r ≠ n := by
  intro n hn
  rw [floorArg_eq] at hn
  obtain ⟨e, he⟩ : ∃ e : ℕ, b - b' = e := ⟨(b - b').toNat, (Int.toNat_of_nonneg (by omega)).symm⟩
  have he1 : 1 ≤ e := by omega
  have h3 : (3 : ℝ) ^ (b' - b) = 1 / 3 ^ e := by
    rw [show b' - b = -((e : ℕ) : ℤ) by omega, zpow_neg, zpow_natCast, one_div]
  rw [h3] at hn
  have h2 : (2 : ℝ) ^ q = 2 ^ r * 2 ^ (q - r) := by rw [← pow_add]; congr 1; omega
  rw [h2] at hn
  have hR : (j : ℝ) * 2 ^ (q - r) = n * 3 ^ e := by
    field_simp at hn; linarith
  have hZ : j * 2 ^ (q - r) = n * 3 ^ e := by exact_mod_cast hR
  have hd : (3 : ℤ) ∣ j * 2 ^ (q - r) := by
    rw [hZ]; exact Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) n
  rcases Int.prime_three.dvd_or_dvd hd with h | h
  · exact hj3 h
  · have := Int.prime_three.dvd_of_dvd_pow h; omega

theorem floorArg_same {j : ℤ} {q r : ℕ} (hqr : r ≤ q) {b : ℤ} :
    (3 : ℝ) ^ b * ((j : ℝ) * 2 ^ q / (3 : ℝ) ^ b) / 2 ^ r = ((j * 2 ^ (q - r) : ℤ) : ℝ) := by
  rw [floorArg_eq, sub_self, zpow_zero]
  have h2 : (2 : ℝ) ^ q = 2 ^ r * 2 ^ (q - r) := by rw [← pow_add]; congr 1; omega
  rw [h2]; push_cast; field_simp

/-! ## Clock points on a phase interval -/

theorem cp_pred (H : ℝ) (r : ℕ) (n : ℤ) : cp H r (n - 1) = 3 * cp H r n := by
  unfold cp
  rw [zpow_sub₀ (by norm_num), zpow_one]
  field_simp

/-- A row has at most one clock point in an interval `(Y1, Y2)` with `H ≤ Y1`, `Y2 ≤ 3H`. -/
theorem cp_unique {H Y1 Y2 : ℝ} (hH : 0 < H) (hY1 : H ≤ Y1) (hY2 : Y2 ≤ 3 * H) (r : ℕ)
    {n1 n2 : ℤ} (h1 : Y1 < cp H r n1 ∧ cp H r n1 < Y2) (h2 : Y1 < cp H r n2 ∧ cp H r n2 < Y2) :
    n1 = n2 := by
  have key : ∀ a b : ℤ, a < b → Y1 < cp H r a → cp H r a < Y2 → Y1 < cp H r b → False := by
    intro a b hab ha1 ha2 hb1
    have e : cp H r a = (3 : ℝ) ^ (b - a) * cp H r b := by
      unfold cp; rw [zpow_sub₀ (by norm_num)]; field_simp
    have h3 : (3 : ℝ) ≤ 3 ^ (b - a) := by
      calc (3 : ℝ) = 3 ^ (1 : ℤ) := by norm_num
        _ ≤ 3 ^ (b - a) := zpow_le_zpow_right₀ (by norm_num) (by omega)
    have := cp_pos hH r b
    nlinarith
  rcases lt_trichotomy n1 n2 with h | h | h
  · exact (key n1 n2 h h1.1 h1.2 h2.1).elim
  · exact h
  · exact (key n2 n1 h h2.1 h2.2 h1.1).elim

/-- On an interval free of the clock points of row `r`, its clock count is constant. -/
theorem bI_const {H p q : ℝ} (hH : 0 < H) (hp : 0 < p) (r : ℕ)
    (hfree : ∀ n : ℤ, ¬ (p < cp H r n ∧ cp H r n < q)) {y y' : ℝ} (hy : p < y ∧ y < q)
    (hy' : p < y' ∧ y' < q) : bI H r y = bI H r y' := by
  have key : ∀ y y', p < y → y ≤ y' → y' < q → bI H r y' = bI H r y := by
    intro y y' h1 h2 h3
    obtain ⟨c1, c2⟩ := (bI_eq_iff hH (by linarith) r (bI H r y)).mp rfl
    apply (bI_eq_iff hH (by linarith) r (bI H r y)).mpr
    refine ⟨by linarith, ?_⟩
    by_contra hcon
    rw [← cp_pred] at c2 hcon
    exact hfree _ ⟨by linarith, by linarith⟩
  rcases le_total y y' with h | h
  · exact (key y y' hy.1 h hy'.2).symm
  · exact key y' y hy'.1 h hy.2

/-- Some third of `(Y1, Y2)` is free of the clock points of the rows `s` and `s - 1`. -/
theorem exists_free_third {H Y1 Y2 : ℝ} (hH : 0 < H) (hY1 : H ≤ Y1) (hY2 : Y2 ≤ 3 * H)
    (hY : Y1 < Y2) (s : ℕ) :
    ∃ p, Y1 ≤ p ∧ p + (Y2 - Y1) / 3 ≤ Y2 ∧
      (∀ n : ℤ, ¬ (p < cp H s n ∧ cp H s n < p + (Y2 - Y1) / 3)) ∧
      (∀ n : ℤ, ¬ (p < cp H (s - 1) n ∧ cp H (s - 1) n < p + (Y2 - Y1) / 3)) := by
  set ℓ := (Y2 - Y1) / 3 with hℓ
  have hℓpos : 0 < ℓ := by rw [hℓ]; linarith
  have clash : ∀ (r : ℕ) (na nb : ℤ) (a b : ℕ), a < b → b ≤ 2 →
      (Y1 + a * ℓ < cp H r na ∧ cp H r na < Y1 + a * ℓ + ℓ) →
      (Y1 + b * ℓ < cp H r nb ∧ cp H r nb < Y1 + b * ℓ + ℓ) → False := by
    intro r na nb a b hab hb ha hb'
    have hab' : (a : ℝ) + 1 ≤ b := by exact_mod_cast hab
    have hb2 : (b : ℝ) ≤ 2 := by exact_mod_cast hb
    have ha0 : (0 : ℝ) ≤ a := Nat.cast_nonneg a
    have e := cp_unique hH hY1 hY2 r (n1 := na) (n2 := nb)
      ⟨by nlinarith, by nlinarith⟩ ⟨by nlinarith, by nlinarith⟩
    subst e
    nlinarith
  by_contra hcon
  have hbad : ∀ p, Y1 ≤ p → p + ℓ ≤ Y2 →
      (∃ n : ℤ, p < cp H s n ∧ cp H s n < p + ℓ) ∨
        (∃ n : ℤ, p < cp H (s - 1) n ∧ cp H (s - 1) n < p + ℓ) := by
    intro p h1 h2
    by_contra h
    exact hcon ⟨p, h1, h2, fun n hn => h (Or.inl ⟨n, hn⟩), fun n hn => h (Or.inr ⟨n, hn⟩)⟩
  have h0 := hbad (Y1 + (0 : ℕ) * ℓ) (by simp) (by push_cast; linarith)
  have h1 := hbad (Y1 + (1 : ℕ) * ℓ) (by push_cast; linarith) (by push_cast; linarith)
  have h2 := hbad (Y1 + (2 : ℕ) * ℓ) (by push_cast; linarith) (by push_cast; linarith)
  rcases h0 with ⟨n0, h0⟩ | ⟨n0, h0⟩ <;> rcases h1 with ⟨n1, h1⟩ | ⟨n1, h1⟩ <;>
    rcases h2 with ⟨n2, h2⟩ | ⟨n2, h2⟩ <;>
    first
    | exact clash _ _ _ 0 1 (by norm_num) (by norm_num) h0 h1
    | exact clash _ _ _ 0 2 (by norm_num) (by norm_num) h0 h2
    | exact clash _ _ _ 1 2 (by norm_num) (by norm_num) h1 h2

/-! ## Odd, `3`-free boundary candidates -/

theorem eq_of_two_three {j1 j2 : ℤ} (h21 : ¬ (2 : ℤ) ∣ j1) (h22 : ¬ (2 : ℤ) ∣ j2)
    (h31 : ¬ (3 : ℤ) ∣ j1) (h32 : ¬ (3 : ℤ) ∣ j2) {a b c d : ℕ}
    (h : j1 * 2 ^ a * 3 ^ c = j2 * 2 ^ b * 3 ^ d) : j1 = j2 := by
  have two : ∀ {i1 i2 : ℤ} {a b c d : ℕ}, ¬ (2 : ℤ) ∣ i1 → a < b →
      i1 * 2 ^ a * 3 ^ c = i2 * 2 ^ b * 3 ^ d → False := by
    intro i1 i2 a b c d hi hab h
    have e : (2 : ℤ) ^ b = 2 ^ a * 2 ^ (b - a) := by rw [← pow_add]; congr 1; omega
    rw [e] at h
    have h' : i1 * 3 ^ c = i2 * 2 ^ (b - a) * 3 ^ d := by
      have h2a : (2 : ℤ) ^ a ≠ 0 := pow_ne_zero _ (by norm_num)
      apply mul_right_cancel₀ h2a; linear_combination h
    have hd : (2 : ℤ) ∣ i1 * 3 ^ c := by
      rw [h']; exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_pow_self 2 (by omega)) _) _
    rcases Int.prime_two.dvd_or_dvd hd with h1 | h1
    · exact hi h1
    · have := Int.prime_two.dvd_of_dvd_pow h1; omega
  have three : ∀ {i1 i2 : ℤ} {c d : ℕ}, ¬ (3 : ℤ) ∣ i1 → c < d →
      i1 * 3 ^ c = i2 * 3 ^ d → False := by
    intro i1 i2 c d hi hcd h
    have e : (3 : ℤ) ^ d = 3 ^ c * 3 ^ (d - c) := by rw [← pow_add]; congr 1; omega
    rw [e] at h
    have h' : i1 = i2 * 3 ^ (d - c) := by
      have h3c : (3 : ℤ) ^ c ≠ 0 := pow_ne_zero _ (by norm_num)
      apply mul_right_cancel₀ h3c; linear_combination h
    exact hi (h' ▸ Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) _)
  rcases lt_trichotomy a b with hab | rfl | hab
  · exact (two h21 hab h).elim
  · have h2a : (2 : ℤ) ^ a ≠ 0 := pow_ne_zero _ (by norm_num)
    have h' : j1 * 3 ^ c = j2 * 3 ^ d := by
      apply mul_right_cancel₀ h2a; linear_combination h
    rcases lt_trichotomy c d with hcd | rfl | hcd
    · exact (three h31 hcd h').elim
    · have h3c : (3 : ℤ) ^ c ≠ 0 := pow_ne_zero _ (by norm_num)
      exact mul_right_cancel₀ h3c h'
    · exact (three h32 hcd h'.symm).elim
  · exact (two h22 hab h.symm).elim

theorem cp_exp_nonneg {H : ℝ} (hH : 0 < H) {r : ℕ} {n : ℤ} (h : cp H r n < 3 * H) : 0 ≤ n := by
  by_contra hn
  have h3 : (3 : ℝ) ^ n ≤ 3 ^ (-1 : ℤ) := zpow_le_zpow_right₀ (by norm_num) (by omega)
  have h3pos : (0 : ℝ) < 3 ^ n := zpow_pos (by norm_num) n
  have h2 : (1 : ℝ) ≤ 2 ^ r := one_le_pow₀ (by norm_num)
  unfold cp at h
  rw [div_lt_iff₀ h3pos] at h
  norm_num at h3
  nlinarith

/-- Two distinct boundary candidates `j 2^q / 3^b` in `(H, 3H)` cannot both be clock points. -/
theorem not_both_cp {H : ℝ} (hH : 0 < H) {σ : ℝ} (hσ : 0 < σ) {j1 j2 : ℤ}
    (h21 : ¬ (2 : ℤ) ∣ j1) (h22 : ¬ (2 : ℤ) ∣ j2) (h31 : ¬ (3 : ℤ) ∣ j1)
    (h32 : ¬ (3 : ℤ) ∣ j2) (hne : j1 ≠ j2) {r1 r2 : ℕ} {n1 n2 : ℤ}
    (e1 : (j1 : ℝ) * σ = cp H r1 n1) (e2 : (j2 : ℝ) * σ = cp H r2 n2)
    (b1 : cp H r1 n1 < 3 * H) (b2 : cp H r2 n2 < 3 * H) : False := by
  obtain ⟨m1, rfl⟩ : ∃ m : ℕ, n1 = m :=
    ⟨n1.toNat, (Int.toNat_of_nonneg (cp_exp_nonneg hH b1)).symm⟩
  obtain ⟨m2, rfl⟩ : ∃ m : ℕ, n2 = m :=
    ⟨n2.toNat, (Int.toNat_of_nonneg (cp_exp_nonneg hH b2)).symm⟩
  unfold cp at e1 e2
  rw [zpow_natCast] at e1 e2
  have key : (j1 : ℝ) * 2 ^ r2 * 3 ^ m1 = j2 * 2 ^ r1 * 3 ^ m2 := by
    have h3 : (0 : ℝ) < 3 ^ m1 := by positivity
    have h3' : (0 : ℝ) < 3 ^ m2 := by positivity
    have e1' : (j1 : ℝ) * σ * 3 ^ m1 = H * 2 ^ r1 := by rw [e1]; field_simp
    have e2' : (j2 : ℝ) * σ * 3 ^ m2 = H * 2 ^ r2 := by rw [e2]; field_simp
    have : ((j1 : ℝ) * 2 ^ r2 * 3 ^ m1) * (σ * H) = (j2 * 2 ^ r1 * 3 ^ m2) * (σ * H) := by
      linear_combination (H * 2 ^ r2) * e1' - (H * 2 ^ r1) * e2'
    exact mul_right_cancel₀ (by positivity) this
  have keyZ : j1 * 2 ^ r2 * 3 ^ m1 = j2 * 2 ^ r1 * 3 ^ m2 := by exact_mod_cast key
  exact hne (eq_of_two_three h21 h22 h31 h32 keyZ)

/-- In a long interval on which row `q` has constant clock count `b`, there is a boundary
`j 2^q / 3^b`, `j` prime to six, that is no clock point of any row. -/
theorem exists_candidate {H p ℓ : ℝ} (hH : 0 < H) (hp : H ≤ p) (hpl : p + ℓ ≤ 3 * H)
    (hl : 36 < ℓ) (q : ℕ) (b : ℤ) (hb : ∀ y, p < y → y < p + ℓ → bI H q y = b) :
    ∃ y0 : ℝ, ∃ j : ℤ, p < y0 ∧ y0 < p + ℓ ∧ ¬ (2 : ℤ) ∣ j ∧ ¬ (3 : ℤ) ∣ j ∧
      y0 = (j : ℝ) * 2 ^ q / (3 : ℝ) ^ b ∧ ∀ (r : ℕ) (n : ℤ), y0 ≠ cp H r n := by
  set σ : ℝ := 2 ^ q / (3 : ℝ) ^ b with hσ
  have hσpos : 0 < σ := by positivity
  have hσ3 : σ < 3 := by
    have hm := hb (p + ℓ / 2) (by linarith) (by linarith)
    obtain ⟨c1, _⟩ := (bI_eq_iff hH (by linarith) q b).mp hm
    have : cp H q b = H * σ := by unfold cp; rw [hσ]; ring
    rw [this] at c1
    nlinarith
  set n0 : ℤ := ⌊p / σ⌋ + 1 with hn0
  set j1 : ℤ := n0 + (1 - n0) % 6 with hj1
  have hm0 : 0 ≤ (1 - n0) % 6 := Int.emod_nonneg _ (by norm_num)
  have hm6 : (1 - n0) % 6 < 6 := Int.emod_lt_of_pos _ (by norm_num)
  have hj1m : j1 % 6 = 1 := by omega
  have hlo : p / σ < n0 := by rw [hn0]; push_cast; exact Int.lt_floor_add_one _
  have hhi : (n0 : ℝ) ≤ p / σ + 1 := by rw [hn0]; push_cast; linarith [Int.floor_le (p / σ)]
  have pos_ok : ∀ j : ℤ, n0 ≤ j → j ≤ n0 + 9 → p < (j : ℝ) * σ ∧ (j : ℝ) * σ < p + ℓ := by
    intro j hj1 hj2
    have hj1' : (n0 : ℝ) ≤ j := by exact_mod_cast hj1
    have hj2' : (j : ℝ) ≤ n0 + 9 := by exact_mod_cast hj2
    have e : p / σ * σ = p := by field_simp
    constructor <;> nlinarith
  have candidate : ∀ j : ℤ, n0 ≤ j → j ≤ n0 + 9 → ¬ (2 : ℤ) ∣ j → ¬ (3 : ℤ) ∣ j →
      (∀ (r : ℕ) (n : ℤ), (j : ℝ) * σ ≠ cp H r n) →
      ∃ y0 : ℝ, ∃ j : ℤ, p < y0 ∧ y0 < p + ℓ ∧ ¬ (2 : ℤ) ∣ j ∧ ¬ (3 : ℤ) ∣ j ∧
        y0 = (j : ℝ) * 2 ^ q / (3 : ℝ) ^ b ∧ ∀ (r : ℕ) (n : ℤ), y0 ≠ cp H r n := by
    intro j hj1 hj2 h2 h3 hfree
    obtain ⟨c1, c2⟩ := pos_ok j hj1 hj2
    exact ⟨(j : ℝ) * σ, j, c1, c2, h2, h3, by rw [hσ]; ring, hfree⟩
  by_cases hfree1 : ∀ (r : ℕ) (n : ℤ), (j1 : ℝ) * σ ≠ cp H r n
  · exact candidate j1 (by omega) (by omega) (by omega) (by omega) hfree1
  · apply candidate (j1 + 4) (by omega) (by omega) (by omega) (by omega)
    intro r2 n2 e2
    push Not at hfree1
    obtain ⟨r1, n1, e1⟩ := hfree1
    have b1 := pos_ok j1 (by omega) (by omega)
    have b2 := pos_ok (j1 + 4) (by omega) (by omega)
    exact not_both_cp hH hσpos (j1 := j1) (j2 := j1 + 4) (by omega) (by omega) (by omega)
      (by omega) (by omega) e1 e2 (by rw [← e1]; linarith) (by rw [← e2]; push_cast at b2 ⊢; linarith)

/-! ## Cells and the unit combination `3 e_s` -/

/-- A cell: an open interval `(p, q)` of ideal phases with clock counts `β` and quotients
`μ` on its rows. -/
structure Cell where
  p : ℝ
  q : ℝ
  β : ℕ → ℤ
  μ : ℕ → ℤ

/-- The cell lies in `[Y1, Y2]` and its rows `0..M` are constant on it. -/
def Cell.Good (H : ℝ) (M : ℕ) (Y1 Y2 : ℝ) (C : Cell) : Prop :=
  Y1 ≤ C.p ∧ C.p < C.q ∧ C.q ≤ Y2 ∧
    ∀ y, C.p < y → y < C.q → ∀ r ≤ M, bI H r y = C.β r ∧ UI H r y = C.μ r

/-- The aligned ideal value `3^(K_r - β_r) μ_r` of a cell. -/
noncomputable def Cell.V (C : Cell) (r : ℕ) : ℝ := (3 : ℝ) ^ (Kc r - C.β r) * C.μ r

theorem Cell.Good.mono {H : ℝ} {M : ℕ} {Y1 Y2 Z1 Z2 : ℝ} {C : Cell} (h : C.Good H M Y1 Y2)
    (h1 : Z1 ≤ Y1) (h2 : Y2 ≤ Z2) : C.Good H M Z1 Z2 :=
  ⟨h1.trans h.1, h.2.1, h.2.2.1.trans h2, h.2.2.2⟩

/-- The jump `floor(X) - ceil(X) + 1` of row `r` at `y0`, `X = 3^b_r(y0) y0 / 2^r`. -/
noncomputable def jumpAt (H y0 : ℝ) (r : ℕ) : ℤ :=
  ⌊(3 : ℝ) ^ bI H r y0 * y0 / 2 ^ r⌋ - ⌈(3 : ℝ) ^ bI H r y0 * y0 / 2 ^ r⌉ + 1

/-- The two one-sided cells at a boundary that is no clock point. -/
theorem boundary_cells {H y0 p' q' : ℝ} (hH : 0 < H) (hp' : 0 < p') (h1 : p' < y0)
    (h2 : y0 < q') (M : ℕ) (hcp : ∀ (r : ℕ) (n : ℤ), y0 ≠ cp H r n) :
    ∃ L R : Cell, L.Good H M p' q' ∧ R.Good H M p' q' ∧
      ∀ r ≤ M, R.V r - L.V r = (3 : ℝ) ^ (Kc r - bI H r y0) * jumpAt H y0 r := by
  obtain ⟨δ, hδ, hl, hr⟩ := rows_local hH (by linarith) M (fun r _ n => hcp r n)
  refine ⟨⟨max (y0 - δ) p', y0, fun r => bI H r y0,
      fun r => ⌈(3 : ℝ) ^ bI H r y0 * y0 / 2 ^ r⌉ - 1⟩,
    ⟨y0, min (y0 + δ) q', fun r => bI H r y0, fun r => UI H r y0⟩, ?_, ?_, ?_⟩
  · refine ⟨le_max_right _ _, max_lt (by linarith) h1, h2.le, fun y hy1 hy2 r hr' => ?_⟩
    exact hl y (lt_of_le_of_lt (le_max_left _ _) hy1) hy2 r hr'
  · refine ⟨h1.le, lt_min (by linarith) h2, min_le_right _ _, fun y hy1 hy2 r hr' => ?_⟩
    exact hr y hy1.le (lt_of_lt_of_le hy2 (min_le_left _ _)) r hr'
  · intro r _
    simp only [Cell.V, jumpAt, UI]
    push_cast
    ring

theorem jumpAt_self {H : ℝ} {j : ℤ} {q : ℕ} {b : ℤ} {y0 : ℝ}
    (hy0 : y0 = (j : ℝ) * 2 ^ q / (3 : ℝ) ^ b) (hb : bI H q y0 = b) : jumpAt H y0 q = 1 := by
  unfold jumpAt
  rw [hb]; subst hy0
  rw [floorArg_same (le_refl q)]
  exact jump_of_int rfl

theorem jumpAt_level {H : ℝ} {j : ℤ} {q r : ℕ} (hrq : r ≤ q) {b : ℤ} {y0 : ℝ}
    (hy0 : y0 = (j : ℝ) * 2 ^ q / (3 : ℝ) ^ b) (hb : bI H r y0 = b) : jumpAt H y0 r = 1 := by
  unfold jumpAt
  rw [hb]; subst hy0
  rw [floorArg_same hrq]
  exact jump_of_int rfl

theorem jumpAt_above {H : ℝ} {j : ℤ} (hj2 : ¬ (2 : ℤ) ∣ j) {q r : ℕ} (hqr : q < r) {b : ℤ}
    {y0 : ℝ} (hy0 : y0 = (j : ℝ) * 2 ^ q / (3 : ℝ) ^ b) (hb : b ≤ bI H r y0) :
    jumpAt H y0 r = 0 := by
  unfold jumpAt
  subst hy0
  exact jump_of_not_int (floorArg_above hj2 hqr hb)

theorem jumpAt_below {H : ℝ} {j : ℤ} (hj3 : ¬ (3 : ℤ) ∣ j) {q r : ℕ} (hrq : r ≤ q) {b : ℤ}
    {y0 : ℝ} (hy0 : y0 = (j : ℝ) * 2 ^ q / (3 : ℝ) ^ b) (hb : bI H r y0 < b) :
    jumpAt H y0 r = 0 := by
  unfold jumpAt
  subst hy0
  exact jump_of_not_int (floorArg_below hj3 hrq hb)

/-- **Integral interpolation.** In a phase interval `(Y1, Y2) ⊆ [H, 3H]` of length more
than `108`, for every `M` and `s`, four cells with integer coefficients of sum zero and
l1 norm at most `12` give the vector `3 e_s` on rows `0..M` (zero when `s > M`). -/
theorem ideal_combination {H Y1 Y2 : ℝ} (hH : 0 < H) (hY1 : H ≤ Y1) (hY2 : Y2 ≤ 3 * H)
    (hYl : 108 < Y2 - Y1) (M s : ℕ) :
    ∃ (C : Fin 4 → Cell) (a : Fin 4 → ℤ), (∀ k, (C k).Good H M Y1 Y2) ∧ ∑ k, a k = 0 ∧
      ∑ k, |a k| ≤ 12 ∧ ∀ r ≤ M, ∑ k, (a k : ℝ) * (C k).V r = if r = s then 3 else 0 := by
  obtain ⟨p, hp1, hp2, hfs, hfs1⟩ := exists_free_third hH hY1 hY2 (by linarith) s
  set ℓ := (Y2 - Y1) / 3 with hℓ
  have hℓ36 : 36 < ℓ := by rw [hℓ]; linarith
  have hHp : H ≤ p := le_trans hY1 hp1
  have hp0 : 0 < p := by linarith
  have hpl : p + ℓ ≤ 3 * H := le_trans hp2 hY2
  set mid := p + ℓ / 2 with hmid
  set b := bI H s mid with hbdef
  set b' := bI H (s - 1) mid with hb'def
  have hbJ : ∀ y, p < y → y < p + ℓ → bI H s y = b := fun y h1 h2 =>
    bI_const hH hp0 s hfs ⟨h1, h2⟩ ⟨by linarith, by linarith⟩
  have hb'J : ∀ y, p < y → y < p + ℓ → bI H (s - 1) y = b' := fun y h1 h2 =>
    bI_const hH hp0 (s - 1) hfs1 ⟨h1, h2⟩ ⟨by linarith, by linarith⟩
  obtain ⟨y1, j1, hy1a, hy1b, h21, h31, hy1, hfree1⟩ :=
    exists_candidate hH hHp hpl hℓ36 s b hbJ
  have hb1 : bI H s y1 = b := hbJ y1 hy1a hy1b
  have hb1' : bI H (s - 1) y1 = b' := hb'J y1 hy1a hy1b
  obtain ⟨L1, R1, hL1, hR1, hV1⟩ := boundary_cells hH hp0 hy1a hy1b M hfree1
  have hrange := bI_range hH (y := y1) (by linarith) (by linarith) s
  rw [hb1] at hrange
  obtain ⟨e, he⟩ : ∃ e : ℕ, 1 + b - Kc s = e :=
    ⟨(1 + b - Kc s).toNat, (Int.toNat_of_nonneg (by omega)).symm⟩
  have he1 : e ≤ 1 := by omega
  have hE3 : ((3 ^ e : ℤ) : ℝ) * (3 : ℝ) ^ (Kc s - b) = 3 := by
    push_cast
    rw [← zpow_natCast, ← he, ← zpow_add₀ (by norm_num)]
    ring_nf; norm_num
  have hEle : (3 : ℤ) ^ e ≤ 3 := by
    calc (3 : ℤ) ^ e ≤ 3 ^ 1 := pow_le_pow_right₀ (by norm_num) he1
      _ = 3 := by norm_num
  have hEpos : (0 : ℤ) < 3 ^ e := by positivity
  set E : ℤ := 3 ^ e with hEdef
  -- jumps at the row-s boundary
  have j1s : jumpAt H y1 s = 1 := jumpAt_self hy1 hb1
  have j1above : ∀ r, s < r → jumpAt H y1 r = 0 := fun r hr =>
    jumpAt_above h21 hr hy1 (hb1 ▸ bI_mono H y1 hr.le)
  have j1low : ∀ r, r + 2 ≤ s → jumpAt H y1 r = 0 := fun r hr =>
    jumpAt_below h31 (by omega) hy1 (hb1 ▸ bI_lt H y1 hr)
  have hb'le : b' ≤ b := hb1 ▸ hb1' ▸ bI_mono H y1 (Nat.sub_le s 1)
  by_cases hcase : s = 0 ∨ b' < b
  · -- the row-s jump is alone
    refine ⟨![L1, R1, L1, R1], ![-E, E, 0, 0], ?_, ?_, ?_, ?_⟩
    · intro k
      fin_cases k <;> simp <;>
        first | exact hL1.mono hp1 hp2 | exact hR1.mono hp1 hp2
    · simp [Fin.sum_univ_four]
    · simp [Fin.sum_univ_four, abs_of_pos hEpos]; omega
    · intro r hr
      have key : ∑ k, ((![-E, E, 0, 0] : Fin 4 → ℤ) k : ℝ) * (![L1, R1, L1, R1] k).V r =
          (E : ℝ) * (R1.V r - L1.V r) := by
        simp [Fin.sum_univ_four]; ring
      rw [key, hV1 r hr]
      by_cases hrs : r = s
      · subst hrs; simp only [↓reduceIte]; rw [hb1, j1s]; push_cast; linarith [hE3]
      · simp only [hrs, ↓reduceIte]
        have hj : jumpAt H y1 r = 0 := by
          rcases lt_or_gt_of_ne hrs with hlt | hgt
          · by_cases hr2 : r + 2 ≤ s
            · exact j1low r hr2
            · have hr1 : r = s - 1 := by omega
              have hs0 : s ≠ 0 := by omega
              subst hr1
              exact jumpAt_below h31 (Nat.sub_le s 1) hy1 (by rw [hb1']; omega)
          · exact j1above r hgt
        rw [hj]; simp
  · -- the row-(s-1) jump is removed by a second boundary of row s-1
    push Not at hcase
    obtain ⟨hs0, hbb⟩ := hcase
    have hbeq : b' = b := le_antisymm hb'le hbb
    have hb'J2 : ∀ y, p < y → y < p + ℓ → bI H (s - 1) y = b := fun y h1 h2 =>
      (hb'J y h1 h2).trans hbeq
    obtain ⟨y2, j2, hy2a, hy2b, h22, h32, hy2, hfree2⟩ :=
      exists_candidate hH hHp hpl hℓ36 (s - 1) b hb'J2
    obtain ⟨L2, R2, hL2, hR2, hV2⟩ := boundary_cells hH hp0 hy2a hy2b M hfree2
    have hb2 : bI H s y2 = b := hbJ y2 hy2a hy2b
    have hb2' : bI H (s - 1) y2 = b := hb'J2 y2 hy2a hy2b
    refine ⟨![L1, R1, L2, R2], ![-E, E, E, -E], ?_, ?_, ?_, ?_⟩
    · intro k
      fin_cases k <;> simp <;>
        first | exact hL1.mono hp1 hp2 | exact hR1.mono hp1 hp2 |
          exact hL2.mono hp1 hp2 | exact hR2.mono hp1 hp2
    · simp [Fin.sum_univ_four]
    · simp [Fin.sum_univ_four, abs_of_pos hEpos]; omega
    · intro r hr
      have key : ∑ k, ((![-E, E, E, -E] : Fin 4 → ℤ) k : ℝ) *
          (![L1, R1, L2, R2] k).V r =
          (E : ℝ) * ((R1.V r - L1.V r) - (R2.V r - L2.V r)) := by
        simp [Fin.sum_univ_four]; ring
      rw [key, hV1 r hr, hV2 r hr]
      by_cases hrs : r = s
      · subst hrs
        simp only [↓reduceIte]
        rw [hb1, j1s, jumpAt_above h22 (by omega : r - 1 < r) hy2 (by rw [hb2])]
        push_cast; linarith [hE3]
      · simp only [hrs, ↓reduceIte]
        rcases lt_or_gt_of_ne hrs with hlt | hgt
        · by_cases hr2 : r + 2 ≤ s
          · rw [j1low r hr2, jumpAt_below h32 (by omega) hy2
              (by rw [← hb2]; exact bI_lt H y2 hr2)]
            simp
          · have hr1 : r = s - 1 := by omega
            subst hr1
            rw [jumpAt_level (Nat.sub_le s 1) hy1 (hb1'.trans hbeq),
              jumpAt_self hy2 hb2', hb1', hbeq, hb2']
            ring
        · rw [j1above r hgt, jumpAt_above h22 (by omega) hy2
            (by rw [← hb2']; exact bI_mono H y2 (by omega))]
          simp

/-! ## Returning the cells to the same integer orbit -/

theorem Rlim_pos (x0 : ℕ) : 0 < Rlim x0 := lt_of_lt_of_le one_pos (one_le_Rlim x0)

theorem z_eq_Rt_mul (x0 t : ℕ) : (z x0 t : ℝ) = Rt x0 t * (3 : ℝ) ^ Lam x0 t := by
  rw [← w_eq_rpow]; unfold Rt; field_simp [(w_pos x0 t).ne']

/-- The actual count increment is the ideal clock count at the drifted phase:
`k_(t+s) - k_t = ceil(s rho - theta_t - (D_(t+s) - D_t))`. -/
theorem k_shift (x0 t s : ℕ) :
    k x0 (t + s) - k x0 t = ⌈(s : ℝ) * rho - (theta x0 t + (Dr x0 (t + s) - Dr x0 t))⌉ := by
  have e1 := theta_eq x0 t
  have e2 := theta_eq x0 (t + s)
  have h0 := theta_nonneg x0 (t + s)
  have h1 := theta_lt_one x0 (t + s)
  push_cast at e2
  symm
  rw [Int.ceil_eq_iff]
  push_cast
  constructor <;> linarith

/-- The refined quotient at a shifted time:
`z_(t+s) / 3^(ell_(t+s) - h) = 3^(k_(t+s) - k_t) (3^h R_(t+s) 3^(theta_t + D_(t+s) - D_t)) / 2^s`. -/
theorem quot_shift (x0 h t s : ℕ) :
    (z x0 (t + s) : ℝ) / (3 : ℝ) ^ (ell x0 (t + s) - h) =
      (3 : ℝ) ^ (k x0 (t + s) - k x0 t) *
        ((3 : ℝ) ^ h * Rt x0 (t + s) * (3 : ℝ) ^ (theta x0 t + (Dr x0 (t + s) - Dr x0 t))) /
          2 ^ s := by
  have e1 := theta_eq x0 t
  have e2 := theta_eq x0 (t + s)
  have hth : theta x0 (t + s) = Lam x0 (t + s) - ell x0 (t + s) := rfl
  have h2s : (2 : ℝ) ^ s = (3 : ℝ) ^ ((s : ℝ) * rho) := by
    have := three_rpow_sub s 0; simpa using this.symm
  rw [z_eq_Rt_mul, h2s, ← Real.rpow_intCast, ← Real.rpow_intCast, ← Real.rpow_natCast]
  have h3 : (0 : ℝ) < 3 := by norm_num
  have hL : Rt x0 (t + s) * (3 : ℝ) ^ Lam x0 (t + s) / (3 : ℝ) ^ (((ell x0 (t + s) - h : ℤ) : ℝ)) =
      Rt x0 (t + s) * (3 : ℝ) ^ (Lam x0 (t + s) - ((ell x0 (t + s) - h : ℤ) : ℝ)) := by
    rw [Real.rpow_sub h3]; ring
  have hR : (3 : ℝ) ^ (((k x0 (t + s) - k x0 t : ℤ) : ℝ)) *
      ((3 : ℝ) ^ (h : ℝ) * Rt x0 (t + s) * (3 : ℝ) ^ (theta x0 t + (Dr x0 (t + s) - Dr x0 t))) /
        (3 : ℝ) ^ ((s : ℝ) * rho) =
      Rt x0 (t + s) * (3 : ℝ) ^ (((k x0 (t + s) - k x0 t : ℤ) : ℝ) + (h : ℝ) +
        (theta x0 t + (Dr x0 (t + s) - Dr x0 t)) - (s : ℝ) * rho) := by
    simp only [Real.rpow_add h3, Real.rpow_sub h3]; ring
  rw [hL, hR]
  congr 2
  push_cast at e2 ⊢
  linarith

/-- **Realization.** Every cell inside the occurrence window is realized, arbitrarily late,
by an actual pd start: its first `M + 1` count increments and refined quotients are the
cell's, and all its levels reach the refinement `h`. -/
theorem realize (x0 : ℕ) (hdiv : Diverges x0) (h : ℕ) {α β : ℝ}
    (hocc : ∀ α' β' : ℝ, α ≤ α' → α' < β' → β' ≤ β → ∀ N : ℕ,
      ∃ t, N ≤ t ∧ IsPd x0 t ∧ α' < theta x0 t ∧ theta x0 t < β')
    (M : ℕ) (C : Cell)
    (hC : C.Good ((3 : ℝ) ^ h * Rlim x0) M ((3 : ℝ) ^ h * Rlim x0 * (3 : ℝ) ^ α)
      ((3 : ℝ) ^ h * Rlim x0 * (3 : ℝ) ^ β)) (N : ℕ) :
    ∃ t, N ≤ t ∧ IsPd x0 t ∧ ∀ r ≤ M, (h : ℤ) ≤ ell x0 (t + r) ∧
      k x0 (t + r) - k x0 t = C.β r ∧ uq x0 h (t + r) = C.μ r := by
  obtain ⟨hp, hpq, hq, hcell⟩ := hC
  set R := Rlim x0 with hR
  have hRpos : 0 < R := Rlim_pos x0
  set H := (3 : ℝ) ^ h * R with hH
  have hHpos : 0 < H := by positivity
  have h3 : (0 : ℝ) < 3 := by norm_num
  have h3a : 0 < (3 : ℝ) ^ α := Real.rpow_pos_of_pos h3 α
  have hp0 : 0 < C.p := lt_of_lt_of_le (by positivity) hp
  set q' := (C.p + C.q) / 2 with hq'
  have hq'pos : 0 < q' := by linarith
  have hρq : 1 < C.q / q' := by rw [one_lt_div hq'pos]; linarith
  -- the eventual conditions: levels reach h, and the drift and ratio factor stay below q/q'
  have hev1 := eventually_ell_ge x0 hdiv h M
  have hev2 : ∀ᶠ t in atTop, ∀ s ∈ Finset.range (M + 1),
      Rt x0 (t + s) * (3 : ℝ) ^ (Dr x0 (t + s) - Dr x0 t) < R * (C.q / q') := by
    refine (Filter.eventually_all_finset _).mpr (fun s _ => ?_)
    have ht : Tendsto (fun t => Rt x0 (t + s) * (3 : ℝ) ^ (Dr x0 (t + s) - Dr x0 t)) atTop
        (𝓝 (R * (3 : ℝ) ^ (0 : ℝ))) :=
      ((tendsto_Rt x0).comp (tendsto_add_atTop_nat s)).mul
        (tendsto_const_nhds.rpow (tendsto_Dr_shift x0 hdiv s) (Or.inl (by norm_num)))
    rw [Real.rpow_zero, mul_one] at ht
    exact ht.eventually (gt_mem_nhds (by nlinarith))
  obtain ⟨T0, hT0⟩ := eventually_atTop.mp (hev1.and hev2)
  -- an actual pd phase in (p, q')
  have hpH : 0 < C.p / H := by positivity
  have hqH : 0 < q' / H := by positivity
  have hw1 : α ≤ Real.logb 3 (C.p / H) := by
    rw [Real.le_logb_iff_rpow_le (by norm_num) hpH, le_div_iff₀ hHpos]; linarith
  have hw2 : Real.logb 3 (C.p / H) < Real.logb 3 (q' / H) := by
    rw [Real.logb_lt_logb_iff (by norm_num) hpH hqH]
    exact div_lt_div_of_pos_right (by linarith) hHpos
  have hw3 : Real.logb 3 (q' / H) ≤ β := by
    rw [Real.logb_le_iff_le_rpow (by norm_num) hqH, div_le_iff₀ hHpos]; linarith
  obtain ⟨t, ht, hpd, hth1, hth2⟩ := hocc _ _ hw1 hw2 hw3 (max N T0)
  obtain ⟨hT1, hT2⟩ := hT0 t (le_of_max_le_right ht)
  refine ⟨t, le_of_max_le_left ht, hpd, fun s hs => ⟨hT1 s hs, ?_⟩⟩
  -- the phase y_t = H 3^theta_t lies in (p, q')
  have hy1 : C.p < H * (3 : ℝ) ^ theta x0 t := by
    have := (Real.logb_lt_iff_lt_rpow (by norm_num) hpH).mp hth1
    rw [div_lt_iff₀ hHpos] at this; linarith
  have hy2 : H * (3 : ℝ) ^ theta x0 t < q' := by
    have := (Real.lt_logb_iff_rpow_lt (by norm_num) hqH).mp hth2
    rw [lt_div_iff₀ hHpos] at this; linarith
  set ΔD := Dr x0 (t + s) - Dr x0 t with hΔD
  have hΔD0 : 0 ≤ ΔD := by rw [hΔD]; linarith [Dr_mono x0 (Nat.le_add_right t s)]
  have hfac := hT2 s (Finset.mem_range.mpr (by omega))
  have h3D : 1 ≤ (3 : ℝ) ^ ΔD := Real.one_le_rpow (by norm_num) hΔD0
  have hRt : R ≤ Rt x0 (t + s) := Rlim_le x0 (t + s)
  have h3th : 0 < (3 : ℝ) ^ theta x0 t := Real.rpow_pos_of_pos h3 _
  have h3h : (0 : ℝ) < 3 ^ h := by positivity
  have hsplit : (3 : ℝ) ^ (theta x0 t + ΔD) = (3 : ℝ) ^ theta x0 t * (3 : ℝ) ^ ΔD :=
    Real.rpow_add h3 _ _
  -- the drifted ideal phase and its ratio-corrected companion both lie in the cell
  set ys := H * (3 : ℝ) ^ (theta x0 t + ΔD) with hys
  set ys' := (3 : ℝ) ^ h * Rt x0 (t + s) * (3 : ℝ) ^ (theta x0 t + ΔD) with hys'
  have hys1 : C.p < ys := by
    rw [hys, hsplit]
    calc C.p < H * (3 : ℝ) ^ theta x0 t := hy1
      _ ≤ H * ((3 : ℝ) ^ theta x0 t * (3 : ℝ) ^ ΔD) := by
          apply mul_le_mul_of_nonneg_left _ hHpos.le
          nlinarith
  have hyy : ys ≤ ys' := by
    rw [hys, hys', hH]
    apply mul_le_mul_of_nonneg_right _ (Real.rpow_pos_of_pos h3 _).le
    exact mul_le_mul_of_nonneg_left hRt h3h.le
  have hys2 : ys' < C.q := by
    rw [hys', hsplit]
    have e : (3 : ℝ) ^ h * Rt x0 (t + s) * ((3 : ℝ) ^ theta x0 t * (3 : ℝ) ^ ΔD) =
        ((3 : ℝ) ^ h * (3 : ℝ) ^ theta x0 t) * (Rt x0 (t + s) * (3 : ℝ) ^ ΔD) := by ring
    rw [e]
    have hpos : 0 < (3 : ℝ) ^ h * (3 : ℝ) ^ theta x0 t := by positivity
    calc ((3 : ℝ) ^ h * (3 : ℝ) ^ theta x0 t) * (Rt x0 (t + s) * (3 : ℝ) ^ ΔD)
        < ((3 : ℝ) ^ h * (3 : ℝ) ^ theta x0 t) * (R * (C.q / q')) :=
          mul_lt_mul_of_pos_left hfac hpos
      _ = (H * (3 : ℝ) ^ theta x0 t) * (C.q / q') := by rw [hH]; ring
      _ < q' * (C.q / q') := mul_lt_mul_of_pos_right hy2 (by linarith)
      _ = C.q := by field_simp
  have hys0 : 0 < ys := by linarith
  -- the count increment is the cell's clock count
  have hb1 : bI H s ys = k x0 (t + s) - k x0 t := by
    rw [k_shift]
    unfold bI
    congr 2
    rw [mul_div_cancel_left₀ _ hHpos.ne', Real.logb_rpow h3 (by norm_num)]
  have hc1 := hcell ys hys1 (by linarith) s hs
  have hc2 := hcell ys' (by linarith) hys2 s hs
  refine ⟨by rw [← hb1]; exact hc1.1, ?_⟩
  -- the refined quotient is the cell's
  rw [← hc2.2]
  unfold uq UI
  rw [hc2.1, ← hc1.1, hb1, quot_shift x0 h t s]

/-! ## The complete original prefix pair, term by term -/

theorem deposit_nonneg (x0 t : ℕ) : 0 ≤ deposit x0 t := by
  have key : ∀ t, 0 ≤ (2 : ℝ) ^ t * w x0 t - 3 ^ oddCount x0 t := by
    intro t
    induction t with
    | zero => simp [w_zero, oddCount]
    | succ t ih =>
      rcases w_step x0 t with ⟨he, hw, _⟩ | ⟨he, hw, _⟩
      · rw [oddCount_succ, he, add_zero, pow_succ]
        have : (2 : ℝ) ^ t * 2 * w x0 (t + 1) = 2 ^ t * (w x0 t + 1) := by rw [← hw]; ring
        rw [this]; have := pow_pos (by norm_num : (0 : ℝ) < 2) t; nlinarith
      · rw [oddCount_succ, he, pow_succ, pow_succ]
        have : (2 : ℝ) ^ t * 2 * w x0 (t + 1) = 3 * (2 ^ t * w x0 t) := by
          linear_combination (2 : ℝ) ^ t * hw
        rw [this]; nlinarith
  have h := key t
  have hw : (2 : ℝ) ^ t * w x0 t - 3 ^ oddCount x0 t = deposit x0 t := by
    unfold w; field_simp; ring
  rw [hw] at h
  exact_mod_cast h

theorem w_lt_three_pow (x0 t : ℕ) : w x0 t < (3 : ℝ) ^ (ell x0 t + 1) := by
  rw [w_eq_rpow, ← Real.rpow_intCast]
  apply Real.rpow_lt_rpow_of_exponent_lt (by norm_num)
  rw [ell_eq_floor]; push_cast; exact Int.lt_floor_add_one _

/-- Exponents of a refined term: `ell_t - h = d`, `h + k_t = e`, `O(t) = e + d`. -/
theorem term_exps (x0 h t : ℕ) (hl : (h : ℤ) ≤ ell x0 t) :
    ∃ d e : ℕ, ell x0 t - h = d ∧ (h : ℤ) + k x0 t = e ∧ oddCount x0 t = e + d := by
  obtain ⟨d, hd⟩ : ∃ d : ℕ, ell x0 t - h = d :=
    ⟨(ell x0 t - h).toNat, (Int.toNat_of_nonneg (by omega)).symm⟩
  obtain ⟨e, he⟩ : ∃ e : ℕ, (h : ℤ) + k x0 t = e :=
    ⟨((h : ℤ) + k x0 t).toNat, (Int.toNat_of_nonneg (by have := k_nonneg x0 t; omega)).symm⟩
  refine ⟨d, e, hd, he, ?_⟩
  unfold k at he
  omega

/-- The refined quotient is the integer quotient by `3^(ell_t - h)`, and the residue its
remainder. -/
theorem uq_resid (x0 h t : ℕ) {d : ℕ} (hd : ell x0 t - h = d) :
    (z x0 t : ℤ) = 3 ^ d * uq x0 h t + resid x0 h t ∧ 0 ≤ resid x0 h t ∧
      resid x0 h t < 3 ^ d := by
  have hr : resid x0 h t = (z x0 t : ℤ) % 3 ^ d := by unfold resid; rw [hd]; simp
  have h3 : (0 : ℤ) < 3 ^ d := by positivity
  have hq : uq x0 h t = (z x0 t : ℤ) / 3 ^ d := by
    unfold uq
    rw [hd, zpow_natCast, Int.floor_eq_iff]
    have e := Int.mul_ediv_add_emod (z x0 t : ℤ) (3 ^ d)
    have r0 := Int.emod_nonneg (z x0 t : ℤ) h3.ne'
    have r1 := Int.emod_lt_of_pos (z x0 t : ℤ) h3
    have e' : (z x0 t : ℝ) = (3 : ℝ) ^ d * (((z x0 t : ℤ) / 3 ^ d : ℤ) : ℝ) +
        (((z x0 t : ℤ) % 3 ^ d : ℤ) : ℝ) := by
      have := congrArg (fun x : ℤ => (x : ℝ)) e
      push_cast at this ⊢
      linarith
    have r0' : (0 : ℝ) ≤ (((z x0 t : ℤ) % 3 ^ d : ℤ) : ℝ) := by exact_mod_cast r0
    have r1' : (((z x0 t : ℤ) % 3 ^ d : ℤ) : ℝ) < 3 ^ d := by exact_mod_cast r1
    have h3' : (0 : ℝ) < 3 ^ d := by positivity
    rw [le_div_iff₀ h3', div_lt_iff₀ h3']
    constructor <;> nlinarith
  rw [hr, hq]
  exact ⟨(Int.mul_ediv_add_emod _ _).symm, Int.emod_nonneg _ h3.ne', Int.emod_lt_of_pos _ h3⟩

/-- Each start's complete pair evaluates to `2^T u_t` at `z_0`. -/
theorem pair_term (x0 h t T : ℕ) (htT : t ≤ T) (hl : (h : ℤ) ≤ ell x0 t) :
    (2 : ℝ) ^ (T - t) * (3 : ℝ) ^ ((h : ℤ) + k x0 t) * (z x0 0 : ℝ) +
      (2 : ℝ) ^ (T - t) * (((deposit x0 t : ℝ) - 2 ^ t * resid x0 h t) /
        (3 : ℝ) ^ (ell x0 t - h)) = 2 ^ T * uq x0 h t := by
  obtain ⟨d, e, hd, he, hO⟩ := term_exps x0 h t hl
  obtain ⟨hz, _, _⟩ := uq_resid x0 h t hd
  have hzR : (z x0 t : ℝ) = 3 ^ d * (uq x0 h t : ℝ) + resid x0 h t := by exact_mod_cast hz
  have h2 : (2 : ℝ) ^ T = 2 ^ (T - t) * 2 ^ t := by rw [← pow_add]; congr 1; omega
  rw [hd, he, zpow_natCast, zpow_natCast, h2]
  unfold deposit
  push_cast
  rw [hO, hzR, pow_add]
  field_simp
  ring

/-- Each start's complete pair has weight below `4 * 3^h` at scale `2^T`. -/
theorem pair_bound (x0 h t T : ℕ) (htT : t ≤ T) (hl : (h : ℤ) ≤ ell x0 t) :
    (2 : ℝ) ^ (T - t) * (3 : ℝ) ^ ((h : ℤ) + k x0 t) +
      (2 : ℝ) ^ (T - t) * (|(deposit x0 t : ℝ) - 2 ^ t * resid x0 h t| /
        (3 : ℝ) ^ (ell x0 t - h)) ≤ 4 * 3 ^ h * 2 ^ T := by
  obtain ⟨d, e, hd, he, hO⟩ := term_exps x0 h t hl
  obtain ⟨_, hr0, hr1⟩ := uq_resid x0 h t hd
  have hE := deposit_nonneg x0 t
  have hER : (0 : ℝ) ≤ deposit x0 t := by exact_mod_cast hE
  have hr0' : (0 : ℝ) ≤ resid x0 h t := by exact_mod_cast hr0
  have hr1' : (resid x0 h t : ℝ) < 3 ^ d := by exact_mod_cast hr1
  have hwl := w_lt_three_pow x0 t
  have hell : ell x0 t + 1 = ((d + h + 1 : ℕ) : ℤ) := by push_cast; omega
  rw [hell, zpow_natCast] at hwl
  have hw : (2 : ℝ) ^ t * w x0 t = 3 ^ oddCount x0 t + deposit x0 t := by
    unfold w; field_simp
  have h2 : (2 : ℝ) ^ T = 2 ^ (T - t) * 2 ^ t := by rw [← pow_add]; congr 1; omega
  have habs : |(deposit x0 t : ℝ) - 2 ^ t * resid x0 h t| ≤ deposit x0 t + 2 ^ t * resid x0 h t := by
    rw [abs_le]; constructor <;> nlinarith [pow_pos (by norm_num : (0 : ℝ) < 2) t]
  rw [hd, he, zpow_natCast, zpow_natCast, h2]
  rw [hO, pow_add] at hw
  have h3d : (0 : ℝ) < 3 ^ d := by positivity
  have h2t : (0 : ℝ) < 2 ^ t := by positivity
  have h2T : (0 : ℝ) < 2 ^ (T - t) := by positivity
  have key : (3 : ℝ) ^ e + |(deposit x0 t : ℝ) - 2 ^ t * resid x0 h t| / 3 ^ d ≤
      2 ^ t * ((w x0 t + resid x0 h t) / 3 ^ d) := by
    rw [show (3 : ℝ) ^ e + |(deposit x0 t : ℝ) - 2 ^ t * resid x0 h t| / 3 ^ d =
        (3 ^ e * 3 ^ d + |(deposit x0 t : ℝ) - 2 ^ t * resid x0 h t|) / 3 ^ d by field_simp,
      show (2 : ℝ) ^ t * ((w x0 t + resid x0 h t) / 3 ^ d) =
        (2 ^ t * w x0 t + 2 ^ t * resid x0 h t) / 3 ^ d by ring]
    apply div_le_div_of_nonneg_right _ h3d.le
    linarith
  have key2 : (w x0 t + resid x0 h t) / 3 ^ d ≤ 4 * 3 ^ h := by
    rw [div_le_iff₀ h3d]
    have : (3 : ℝ) ^ (d + h + 1) = 3 ^ d * 3 ^ h * 3 := by ring
    rw [this] at hwl
    have : (1 : ℝ) ≤ 3 ^ h := one_le_pow₀ (by norm_num)
    nlinarith
  calc (2 : ℝ) ^ (T - t) * 3 ^ e + 2 ^ (T - t) *
        (|(deposit x0 t : ℝ) - 2 ^ t * resid x0 h t| / 3 ^ d)
      = 2 ^ (T - t) * (3 ^ e + |(deposit x0 t : ℝ) - 2 ^ t * resid x0 h t| / 3 ^ d) := by ring
    _ ≤ 2 ^ (T - t) * (2 ^ t * (4 * 3 ^ h)) := by
        apply mul_le_mul_of_nonneg_left _ h2T.le
        exact key.trans (mul_le_mul_of_nonneg_left key2 h2t.le)
    _ = 4 * 3 ^ h * (2 ^ (T - t) * 2 ^ t) := by ring

/-! ## Integer coefficient vectors and their linear functionals -/

/-- The real functional `gamma ↦ sum_t gamma_t f(t)`. -/
noncomputable def lin (f : ℕ → ℝ) : (ℕ →₀ ℤ) →ₗ[ℤ] ℝ := Finsupp.linearCombination ℤ f

theorem lin_apply (f : ℕ → ℝ) (γ : ℕ →₀ ℤ) :
    lin f γ = ∑ t ∈ γ.support, (γ t : ℝ) * f t := by
  rw [lin, Finsupp.linearCombination_apply, Finsupp.sum]
  simp [zsmul_eq_mul]

theorem lin_single (f : ℕ → ℝ) (t : ℕ) (c : ℤ) : lin f (Finsupp.single t c) = c * f t := by
  rw [lin, Finsupp.linearCombination_single, zsmul_eq_mul]

theorem sum_superset (γ : ℕ →₀ ℤ) (F : ℕ → ℝ) {S : Finset ℕ} (h : γ.support ⊆ S) :
    ∑ t ∈ S, (γ t : ℝ) * F t = lin F γ := by
  rw [lin_apply]
  symm
  apply Finset.sum_subset h
  intro t _ ht
  simp [Finsupp.notMem_support_iff.mp ht]

/-- The l1 norm of a coefficient vector. -/
def l1 (γ : ℕ →₀ ℤ) : ℤ := ∑ t ∈ γ.support, |γ t|

theorem l1_superset (γ : ℕ →₀ ℤ) {S : Finset ℕ} (h : γ.support ⊆ S) :
    ∑ t ∈ S, |γ t| = l1 γ := by
  unfold l1
  symm
  apply Finset.sum_subset h
  intro t _ ht
  simp [Finsupp.notMem_support_iff.mp ht]

theorem l1_add (f g : ℕ →₀ ℤ) : l1 (f + g) ≤ l1 f + l1 g := by
  classical
  rw [← l1_superset (f + g) Finsupp.support_add,
    ← l1_superset f (Finset.subset_union_left (s₂ := g.support)),
    ← l1_superset g (Finset.subset_union_right (s₁ := f.support)), ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro t _
  simp only [Finsupp.coe_add, Pi.add_apply]
  exact abs_add_le _ _

theorem l1_single (t : ℕ) (c : ℤ) : l1 (Finsupp.single t c) = |c| := by
  by_cases hc : c = 0
  · subst hc; simp [l1]
  · unfold l1; rw [Finsupp.support_single t hc]; simp

theorem l1_sum {ι : Type} (s : Finset ι) (g : ι → ℕ →₀ ℤ) :
    l1 (∑ i ∈ s, g i) ≤ ∑ i ∈ s, l1 (g i) :=
  Finset.le_sum_of_subadditive l1 (by simp [l1]) l1_add s g

/-- `3^K_s ≤ 3 * 2^s`, since `K_s < s rho + 1`. -/
theorem three_pow_Kc_le (s : ℕ) : (3 : ℝ) ^ Kc s ≤ 3 * 2 ^ s := by
  rw [← Real.rpow_intCast]
  have h1 : ((Kc s : ℤ) : ℝ) ≤ (s : ℝ) * rho + 1 := by
    unfold Kc; linarith [Int.ceil_lt_add_one ((s : ℝ) * rho)]
  calc (3 : ℝ) ^ ((Kc s : ℤ) : ℝ) ≤ 3 ^ ((s : ℝ) * rho + 1) :=
        Real.rpow_le_rpow_of_exponent_le (by norm_num) h1
    _ = 3 * 2 ^ s := by
        rw [Real.rpow_add (by norm_num), Real.rpow_one]
        have := three_rpow_sub s 0
        simp only [Int.cast_zero, sub_zero, zpow_zero, div_one] at this
        rw [this]; ring

theorem Kc_nonneg (s : ℕ) : 0 ≤ Kc s := by
  unfold Kc; exact Int.ceil_nonneg (mul_nonneg (Nat.cast_nonneg s) rho_pos.le)

/-! ## Transport, the companion repeat and the complete pair -/

/-- The aligned column of start `t` at row `r`: `3^(K_r - k_(t+r) + k_t) u_(t+r)`. -/
noncomputable def col (x0 h r t : ℕ) : ℝ :=
  (3 : ℝ) ^ (Kc r - k x0 (t + r) + k x0 t) * uq x0 h (t + r)

theorem Nrow_eq (x0 h : ℕ) (γ : ℕ →₀ ℤ) {S : Finset ℕ} (hS : γ.support ⊆ S) (s : ℕ) :
    Nrow x0 h S γ s = lin (col x0 h s) γ := by
  rw [← sum_superset γ _ hS]
  unfold Nrow col
  exact Finset.sum_congr rfl (fun t _ => by ring)

theorem col_of_cell {x0 h M t : ℕ} {C : Cell}
    (hr : ∀ r ≤ M, (h : ℤ) ≤ ell x0 (t + r) ∧ k x0 (t + r) - k x0 t = C.β r ∧
      uq x0 h (t + r) = C.μ r) {r : ℕ} (hrM : r ≤ M) : col x0 h r t = C.V r := by
  obtain ⟨_, h1, h2⟩ := hr r hrM
  unfold col Cell.V
  rw [h2, show Kc r - k x0 (t + r) + k x0 t = Kc r - C.β r by omega]

theorem Kc_zero : Kc 0 = 0 := by simp [Kc]

theorem three_zpow_Kc (s : ℕ) : (3 : ℝ) ^ (Kc s) = ((3 ^ (Kc s).toNat : ℤ) : ℝ) := by
  push_cast
  rw [← zpow_natCast, Int.toNat_of_nonneg (Kc_nonneg s)]

/-- The claim: the limiting phase interval (`occurrence`) fixes the refinement `h`; for each
order, the unit combinations (`ideal_combination`) are realized on late pd starts
(`realize`), transported with weights `3^K_s 2^(m-s)` and completed by a later repeat, and
the complete pair is evaluated and bounded term by term (`pair_term`, `pair_bound`). -/
theorem claim : statement := by
  intro x0 _ hdiv hH2
  classical
  obtain ⟨α, β, hα0, hαβ, hβ1, hocc⟩ := occurrence x0 hdiv hH2
  have h3α : (1 : ℝ) ≤ 3 ^ α := Real.one_le_rpow (by norm_num) hα0
  have h3β : (3 : ℝ) ^ β ≤ 3 := by
    calc (3 : ℝ) ^ β ≤ 3 ^ (1 : ℝ) := Real.rpow_le_rpow_of_exponent_le (by norm_num) hβ1
      _ = 3 := Real.rpow_one 3
  have hgap : 0 < (3 : ℝ) ^ β - 3 ^ α :=
    sub_pos.mpr (Real.rpow_lt_rpow_of_exponent_lt (by norm_num) hαβ)
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (108 / ((3 : ℝ) ^ β - 3 ^ α)) (by norm_num : (1 : ℝ) < 3)
  -- the fixed refinement
  refine ⟨n + 1, fun m N => ?_⟩
  set h := n + 1 with hhdef
  have hbig : 108 < (3 : ℝ) ^ h * ((3 : ℝ) ^ β - 3 ^ α) := by
    rw [div_lt_iff₀ hgap] at hn
    have : (3 : ℝ) ^ n ≤ 3 ^ h := pow_le_pow_right₀ (by norm_num) (by omega)
    nlinarith
  have hRpos := Rlim_pos x0
  have hR1 := one_le_Rlim x0
  have h3h : (0 : ℝ) < 3 ^ h := by positivity
  have hHpos : 0 < (3 : ℝ) ^ h * Rlim x0 := by positivity
  have hY1 : (3 : ℝ) ^ h * Rlim x0 ≤ (3 : ℝ) ^ h * Rlim x0 * 3 ^ α := by nlinarith
  have hY2 : (3 : ℝ) ^ h * Rlim x0 * 3 ^ β ≤ 3 * ((3 : ℝ) ^ h * Rlim x0) := by nlinarith
  have hYl : 108 < (3 : ℝ) ^ h * Rlim x0 * 3 ^ β - (3 : ℝ) ^ h * Rlim x0 * 3 ^ α := by
    have : (3 : ℝ) ^ h * Rlim x0 * 3 ^ β - (3 : ℝ) ^ h * Rlim x0 * 3 ^ α =
        Rlim x0 * ((3 : ℝ) ^ h * (3 ^ β - 3 ^ α)) := by ring
    rw [this]; nlinarith
  set M := m + 1 with hM
  -- the cells of `3 e_s` and their actual pd starts
  choose C a hCg hasum hal1 hrow using
    fun s => ideal_combination hHpos hY1 hY2 hYl M s
  choose τ hτN hτpd hτ using fun s (κ : Fin 4) => realize x0 hdiv h hocc M (C s κ) (hCg s κ) N
  set P := Finset.range (m + 1) ×ˢ (Finset.univ : Finset (Fin 4)) with hP
  set coef : ℕ → ℤ := fun s => 3 ^ (Kc s).toNat * 2 ^ (m - s) with hcoef
  set γ0 : ℕ →₀ ℤ := ∑ p ∈ P, Finsupp.single (τ p.1 p.2) (coef p.1 * a p.1 p.2) with hγ0
  set N1 := N + 1 + ∑ p ∈ P, τ p.1 p.2 with hN1
  have hτlt : ∀ p ∈ P, τ p.1 p.2 < N1 := fun p hp => by
    have := Finset.single_le_sum (f := fun p : ℕ × Fin 4 => τ p.1 p.2)
      (fun _ _ => Nat.zero_le _) hp
    omega
  have hsupp0 : ∀ t ∈ γ0.support, ∃ p ∈ P, t = τ p.1 p.2 := by
    intro t ht
    have := Finsupp.support_finsetSum ht
    rw [Finset.mem_biUnion] at this
    obtain ⟨p, hp, ht'⟩ := this
    have := Finsupp.support_single_subset ht'
    rw [Finset.mem_singleton] at this
    exact ⟨p, hp, this⟩
  -- the companion: a later repeat of one cell at two pd starts j0 < T
  obtain ⟨j0, hj0N, hj0pd, hj0⟩ := realize x0 hdiv h hocc M (C 0 0) (hCg 0 0) N1
  obtain ⟨T, hTN, hTpd, hT⟩ := realize x0 hdiv h hocc M (C 0 0) (hCg 0 0) (j0 + 1)
  set γ : ℕ →₀ ℤ := γ0 + Finsupp.single T 1 + Finsupp.single j0 (-1) with hγ
  have hγ0out : ∀ t, N1 ≤ t → γ0 t = 0 := by
    intro t ht
    rw [← Finsupp.notMem_support_iff]
    intro hm
    obtain ⟨p, hp, e⟩ := hsupp0 t hm
    have := hτlt p hp; omega
  have hjT : j0 ≠ T := by omega
  have hγT : γ T = 1 := by
    simp [hγ, hγ0out T (by omega), hjT]
  have hsupp : ∀ t ∈ γ.support, (∃ p ∈ P, t = τ p.1 p.2) ∨ t = T ∨ t = j0 := by
    intro t ht
    by_contra hcon
    simp only [not_or, not_exists, not_and] at hcon
    have h0 : γ0 t = 0 := by
      rw [← Finsupp.notMem_support_iff]
      intro hm
      obtain ⟨p, hp, e⟩ := hsupp0 t hm
      exact hcon.1 p hp e
    apply Finsupp.mem_support_iff.mp ht
    simp [hγ, h0, Ne.symm hcon.2.1, Ne.symm hcon.2.2]
  set S := γ.support with hS
  have hTS : T ∈ S := Finsupp.mem_support_iff.mpr (by rw [hγT]; norm_num)
  -- every start of the bank: late, before T, pd, with levels through M
  have hgood : ∀ t ∈ S, N ≤ t ∧ t ≤ T ∧ IsPd x0 t ∧ ∀ r ≤ M, (h : ℤ) ≤ ell x0 (t + r) := by
    intro t ht
    rcases hsupp t ht with ⟨p, hp, rfl⟩ | rfl | rfl
    · exact ⟨hτN _ _, by have := hτlt p hp; omega, hτpd _ _, fun r hr => (hτ _ _ r hr).1⟩
    · exact ⟨by omega, le_refl _, hTpd, fun r hr => (hT r hr).1⟩
    · exact ⟨by omega, by omega, hj0pd, fun r hr => (hj0 r hr).1⟩
  -- the aligned values
  have hlin0 : ∀ r ≤ M, lin (col x0 h r) γ0 =
      ∑ s ∈ Finset.range (m + 1), (coef s : ℝ) * (if r = s then 3 else 0) := by
    intro r hr
    rw [hγ0, map_sum, hP, Finset.sum_product]
    refine Finset.sum_congr rfl (fun s _ => ?_)
    rw [← hrow s r hr, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun κ _ => ?_)
    rw [lin_single, col_of_cell (hτ s κ) hr]
    push_cast; ring
  have hlin : ∀ r ≤ M, lin (col x0 h r) γ = if r ≤ m then (coef r : ℝ) * 3 else 0 := by
    intro r hr
    rw [hγ, map_add, map_add, lin_single, lin_single, col_of_cell hT hr, col_of_cell hj0 hr,
      hlin0 r hr]
    simp only [mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_range]
    by_cases hrm : r ≤ m
    · have h1 : r < m + 1 := by omega
      simp only [h1, hrm, ↓reduceIte]; push_cast; ring
    · have h1 : ¬ r < m + 1 := by omega
      simp only [h1, hrm, ↓reduceIte]; push_cast; ring
  have hN : ∀ s ≤ m, Nrow x0 h S γ s = (3 : ℝ) ^ (Kc s + 1) * 2 ^ (m - s) := by
    intro s hs
    rw [Nrow_eq x0 h γ (le_refl _), hlin s (by omega), hcoef]
    simp only [hs, ↓reduceIte]
    push_cast
    rw [zpow_add_one₀ (by norm_num), ← zpow_natCast, Int.toNat_of_nonneg (Kc_nonneg s)]
    ring
  have hNm : Nrow x0 h S γ (m + 1) = 0 := by
    rw [Nrow_eq x0 h γ (le_refl _), hlin (m + 1) (le_refl _)]
    simp
  have hN0 : Nrow x0 h S γ 0 = 3 * 2 ^ m := by
    rw [hN 0 (Nat.zero_le m), Kc_zero]; simp
  -- coefficient sum, l1 norm, support
  have hsum : ∑ t ∈ S, γ t = 0 := by
    have h1 : ((∑ t ∈ S, γ t : ℤ) : ℝ) = lin (fun _ => 1) γ := by
      rw [lin_apply, hS]; push_cast; simp
    have h2 : lin (fun _ => (1 : ℝ)) γ = 0 := by
      rw [hγ, map_add, map_add, lin_single, lin_single, hγ0, map_sum, hP, Finset.sum_product]
      have hz : ∀ s, ∑ κ : Fin 4, lin (fun _ => (1 : ℝ))
          (Finsupp.single (τ s κ) (coef s * a s κ)) = 0 := by
        intro s
        simp only [lin_single, mul_one]
        have := congrArg (fun x : ℤ => (x : ℝ)) (hasum s)
        push_cast at this ⊢
        rw [← Finset.mul_sum, this, mul_zero]
      rw [Finset.sum_eq_zero (fun s _ => hz s)]
      push_cast; ring
    exact_mod_cast h1.trans h2
  have hcoef_le : ∀ s ≤ m, coef s ≤ 3 * 2 ^ m := by
    intro s hs
    have h1 := three_pow_Kc_le s
    rw [three_zpow_Kc] at h1
    have h1' : (3 : ℤ) ^ (Kc s).toNat ≤ 3 * 2 ^ s := by exact_mod_cast h1
    have h2 : (2 : ℤ) ^ m = 2 ^ s * 2 ^ (m - s) := by rw [← pow_add]; congr 1; omega
    rw [hcoef]; simp only
    rw [h2]
    have : (0 : ℤ) ≤ 2 ^ (m - s) := by positivity
    nlinarith
  have hcoef_nn : ∀ s, 0 ≤ coef s := fun s => by rw [hcoef]; positivity
  have hl1 : ∑ t ∈ S, |γ t| ≤ 36 * (m + 1) * 2 ^ m + 2 := by
    rw [l1_superset γ (le_refl _)]
    calc l1 γ ≤ l1 γ0 + l1 (Finsupp.single T 1) + l1 (Finsupp.single j0 (-1)) :=
          (l1_add _ _).trans (by linarith [l1_add γ0 (Finsupp.single T 1)])
      _ = l1 γ0 + 2 := by rw [l1_single, l1_single]; norm_num; ring
      _ ≤ ∑ p ∈ P, |coef p.1 * a p.1 p.2| + 2 := by
          have := l1_sum P (fun p => Finsupp.single (τ p.1 p.2) (coef p.1 * a p.1 p.2))
          simp only [l1_single] at this
          linarith
      _ = ∑ s ∈ Finset.range (m + 1), coef s * ∑ κ, |a s κ| + 2 := by
          rw [hP, Finset.sum_product]
          congr 1
          refine Finset.sum_congr rfl (fun s _ => ?_)
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl (fun κ _ => ?_)
          rw [abs_mul, abs_of_nonneg (hcoef_nn s)]
      _ ≤ ∑ s ∈ Finset.range (m + 1), (3 * 2 ^ m) * 12 + 2 := by
          gcongr with s hs
          · exact hcoef_le s (by rw [Finset.mem_range] at hs; omega)
          · exact hal1 s
      _ = 36 * (m + 1) * 2 ^ m + 2 := by
          rw [Finset.sum_const, Finset.card_range]; simp; ring
  have hcard : S.card ≤ 4 * (m + 1) + 2 := by
    have hsub : S ⊆ (P.image (fun p => τ p.1 p.2)) ∪ {T, j0} := by
      intro t ht
      rcases hsupp t ht with ⟨p, hp, rfl⟩ | rfl | rfl
      · exact Finset.mem_union_left _ (Finset.mem_image_of_mem _ hp)
      · simp
      · simp
    calc S.card ≤ ((P.image (fun p => τ p.1 p.2)) ∪ {T, j0}).card := Finset.card_le_card hsub
      _ ≤ (P.image (fun p => τ p.1 p.2)).card + ({T, j0} : Finset ℕ).card :=
          Finset.card_union_le _ _
      _ ≤ P.card + 2 := by
          gcongr
          · exact Finset.card_image_le
          · exact Finset.card_le_two
      _ = 4 * (m + 1) + 2 := by rw [hP, Finset.card_product]; simp; ring
  -- the complete pair
  set A : ℤ := ∑ t ∈ S, γ t * 2 ^ (T - t) * 3 ^ ((h : ℤ) + k x0 t).toNat with hAdef
  have hA : (A : ℝ) = Apair x0 h S γ T := by
    rw [hAdef]; unfold Apair; push_cast
    refine Finset.sum_congr rfl (fun t _ => ?_)
    rw [← zpow_natCast (3 : ℝ) ((h : ℤ) + k x0 t).toNat,
      Int.toNat_of_nonneg (by have := k_nonneg x0 t; omega)]
  have hpairsum : Apair x0 h S γ T * (z x0 0 : ℝ) + Bpair x0 h S γ T = 3 * 2 ^ (T + m) := by
    unfold Apair Bpair
    rw [Finset.sum_mul, ← Finset.sum_add_distrib]
    have e : ∀ t ∈ S, (γ t : ℝ) * 2 ^ (T - t) * (3 : ℝ) ^ ((h : ℤ) + k x0 t) * (z x0 0 : ℝ) +
        (γ t : ℝ) * 2 ^ (T - t) * (((deposit x0 t : ℝ) - 2 ^ t * resid x0 h t) /
          (3 : ℝ) ^ (ell x0 t - h)) = 2 ^ T * ((γ t : ℝ) * uq x0 h t) := by
      intro t ht
      obtain ⟨_, htT, _, hlev⟩ := hgood t ht
      have := pair_term x0 h t T htT (by simpa using hlev 0 (Nat.zero_le _))
      linear_combination (γ t : ℝ) * this
    rw [Finset.sum_congr rfl e, ← Finset.mul_sum]
    have hN0' := hN0
    unfold Nrow at hN0'
    simp only [add_zero, Kc_zero, zero_sub, neg_add_cancel, zpow_zero, mul_one] at hN0'
    rw [hN0', pow_add]; ring
  set B : ℤ := 3 * 2 ^ (T + m) - A * (z x0 0 : ℤ) with hBdef
  have hB : (B : ℝ) = Bpair x0 h S γ T := by
    rw [hBdef]; push_cast; rw [hA]; linarith
  have hAB : A * (z x0 0 : ℤ) + B = 3 * 2 ^ (T + m) := by rw [hBdef]; ring
  have hAodd : Odd A := by
    rw [hAdef, ← Finset.add_sum_erase S _ hTS]
    apply Odd.add_even
    · rw [hγT, Nat.sub_self, pow_zero, one_mul, one_mul]
      exact Odd.pow (by decide)
    · apply Finset.even_sum
      intro t ht
      have htT := (hgood t (Finset.mem_of_mem_erase ht)).2.1
      have hne := Finset.ne_of_mem_erase ht
      apply Even.mul_right
      apply Even.mul_left
      exact (Int.even_pow.mpr ⟨even_two, by omega⟩)
  have h3A : (3 : ℤ) ∣ A := by
    rw [hAdef]
    apply Finset.dvd_sum
    intro t _
    apply Dvd.dvd.mul_left
    exact dvd_pow_self 3 (by have := k_nonneg x0 t; omega)
  have h3B : (3 : ℤ) ∣ B := by
    rw [hBdef]
    exact dvd_sub (Dvd.dvd.mul_right (dvd_refl 3) _) (Dvd.dvd.mul_right h3A _)
  have hgcd : Int.gcd A B = 3 := by
    have hg3 : 3 ∣ Int.gcd A B :=
      Nat.dvd_gcd (Int.natAbs_dvd_natAbs.mpr h3A) (Int.natAbs_dvd_natAbs.mpr h3B)
    have hgA : (Int.gcd A B : ℤ) ∣ A := Int.gcd_dvd_left A B
    have hgB : (Int.gcd A B : ℤ) ∣ B := Int.gcd_dvd_right A B
    have hgE : (Int.gcd A B : ℤ) ∣ 3 * 2 ^ (T + m) := by
      rw [← hAB]; exact dvd_add (Dvd.dvd.mul_right hgA _) hgB
    have hgodd : Odd (Int.gcd A B) :=
      Odd.of_dvd_nat (Int.natAbs_odd.mpr hAodd) (Nat.gcd_dvd_left _ _)
    have hgE' : Int.gcd A B ∣ 3 * 2 ^ (T + m) := by exact_mod_cast hgE
    have hcop : Nat.Coprime (Int.gcd A B) (2 ^ (T + m)) :=
      Nat.Coprime.pow_right _ (Nat.coprime_two_right.mpr hgodd)
    exact Nat.dvd_antisymm (hcop.dvd_of_dvd_mul_right hgE') hg3
  obtain ⟨a', ha'⟩ := h3A
  obtain ⟨b', hb'⟩ := h3B
  refine ⟨S, T, γ, hTS, fun t ht => ⟨(hgood t ht).1, (hgood t ht).2.1, (hgood t ht).2.2.1⟩,
    fun t ht => Finsupp.notMem_support_iff.mp ht, hsum, hl1,
    fun t ht s hs => (hgood t ht).2.2.2 s hs, hN, hNm, ?_, ?_, hN0,
    ⟨A, B, hA, hB, hAB, hAodd, hgcd, a', b', ha', hb', ?_, ?_, ?_⟩, hcard, ?_⟩
  · -- the innovations before m vanish
    intro s hs
    unfold innov
    rw [hN (s + 1) (by omega), hN s (by omega)]
    have e2 : (2 : ℝ) ^ (m - s) = 2 * 2 ^ (m - (s + 1)) := by
      rw [← pow_succ']; congr 1; omega
    rw [e2, show Kc (s + 1) + 1 = (Kc (s + 1) - Kc s) + (Kc s + 1) by ring,
      zpow_add₀ (by norm_num)]
    ring
  · -- the m-th innovation is odd
    refine ⟨-(3 ^ (Kc (m + 1) + 1).toNat), ?_, ?_⟩
    · exact (Odd.pow (by decide)).neg
    · unfold innov
      rw [hNm, hN m (le_refl m), Nat.sub_self, pow_zero, mul_one, mul_zero, zero_sub,
        ← zpow_add₀ (by norm_num), show Kc (m + 1) - Kc m + (Kc m + 1) = Kc (m + 1) + 1 by ring]
      push_cast
      rw [← zpow_natCast, Int.toNat_of_nonneg (by have := Kc_nonneg (m + 1); omega)]
  · -- the primitive pair is coprime
    have := hgcd
    rw [ha', hb', Int.gcd_mul_left] at this
    simpa using this
  · -- its evaluation
    have : 3 * (a' * (z x0 0 : ℤ) + b') = 3 * 2 ^ (T + m) := by rw [← hAB, ha', hb']; ring
    linarith
  · -- its height
    have hAabs : |(A : ℝ)| ≤ ∑ t ∈ S, |(γ t : ℝ)| * (2 ^ (T - t) * (3 : ℝ) ^ ((h : ℤ) + k x0 t)) := by
      rw [hA]; unfold Apair
      refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq (Finset.sum_congr rfl
        (fun t _ => ?_)))
      rw [mul_assoc, abs_mul, abs_of_pos (mul_pos (by positivity) (zpow_pos (by norm_num : (0 : ℝ) < 3) _))]
    have hBabs : |(B : ℝ)| ≤ ∑ t ∈ S, |(γ t : ℝ)| * (2 ^ (T - t) *
        (|(deposit x0 t : ℝ) - 2 ^ t * resid x0 h t| / (3 : ℝ) ^ (ell x0 t - h))) := by
      rw [hB]; unfold Bpair
      refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq (Finset.sum_congr rfl
        (fun t _ => ?_)))
      rw [mul_assoc, abs_mul, abs_mul, abs_div, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ (T - t)),
        abs_of_pos (zpow_pos (by norm_num : (0 : ℝ) < 3) _)]
    have hsumb : |(A : ℝ)| + |(B : ℝ)| ≤ 4 * 3 ^ h * 2 ^ T * (∑ t ∈ S, |(γ t : ℝ)|) := by
      rw [Finset.mul_sum]
      refine (add_le_add hAabs hBabs).trans ?_
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_le_sum
      intro t ht
      obtain ⟨_, htT, _, hlev⟩ := hgood t ht
      have := pair_bound x0 h t T htT (by simpa using hlev 0 (Nat.zero_le _))
      have hg : (0 : ℝ) ≤ |(γ t : ℝ)| := abs_nonneg _
      nlinarith
    have hl1R : (∑ t ∈ S, |(γ t : ℝ)|) ≤ 36 * (m + 1) * 2 ^ m + 2 := by
      have : ((∑ t ∈ S, |γ t| : ℤ) : ℝ) ≤ ((36 * (m + 1) * 2 ^ m + 2 : ℤ) : ℝ) := by
        exact_mod_cast hl1
      push_cast at this; exact this
    have e : ((|a'| + |b'| : ℤ) : ℝ) = (|(A : ℝ)| + |(B : ℝ)|) / 3 := by
      rw [ha', hb']; push_cast; rw [abs_mul, abs_mul]; norm_num; ring
    rw [e, div_le_iff₀ (by norm_num : (0 : ℝ) < 3)]
    have h4 : (0 : ℝ) ≤ 4 * 3 ^ h * 2 ^ T := by positivity
    calc |(A : ℝ)| + |(B : ℝ)| ≤ 4 * 3 ^ h * 2 ^ T * (∑ t ∈ S, |(γ t : ℝ)|) := hsumb
      _ ≤ 4 * 3 ^ h * 2 ^ T * (36 * (m + 1) * 2 ^ m + 2) :=
          mul_le_mul_of_nonneg_left hl1R h4
      _ = 4 * 3 ^ h / 3 * 2 ^ T * (36 * (m + 1) * 2 ^ m + 2) * 3 := by ring
  · -- the embedding into the full pd mask
    intro lo hlo
    have hsub : S ⊆ pdMask x0 lo T := by
      intro t ht
      unfold pdMask
      rw [Finset.mem_filter, Finset.mem_Icc]
      exact ⟨⟨hlo t ht, (hgood t ht).2.1⟩, (hgood t ht).2.2.1⟩
    have hz : ∀ t ∈ pdMask x0 lo T, t ∉ S → γ t = 0 :=
      fun t _ ht => Finsupp.notMem_support_iff.mp ht
    refine ⟨hsub, fun s => ?_, ?_, ?_⟩
    · unfold Nrow
      exact (Finset.sum_subset hsub (fun t ht hn => by simp [hz t ht hn])).symm
    · unfold Apair
      exact (Finset.sum_subset hsub (fun t ht hn => by simp [hz t ht hn])).symm
    · unfold Bpair
      exact (Finset.sum_subset hsub (fun t ht hn => by simp [hz t ht hn])).symm

end Collatz.L4394
