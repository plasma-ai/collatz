/-
Collatz/G2Divergence/L4361_FiniteDepositShadowAlignment/Proof.lean -- proof of
claim L4361.

Wiki claim: wiki/theory/g2_divergence/L4361_finite_deposit_shadow_alignment (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Orbit identities: the two branches of `2 z_(t+1) = 3^epsilon_t z_t +
  1 - epsilon_t` (`step_cases`), the deposit increments (`c_succ_of_even`,
  `c_succ_of_odd`), so `c_t` is nondecreasing from 0 with `1 + c_t <= 2^t`,
  and the weight `w_t = 3^O(t)(1 + c_t)/2^t >= 1` with
  `log_3 w_t = O(t) - t rho + Q_t`, giving `0 <= a_t <= O(t)` and
  `O'_t = ceil(t rho - Q_t)` (`O'_eq`).
* L4358's integer normalization, re-proved: `e_t` is 0 or 1
  (`e_cases`), `r_t = z_t mod M_t` (`r_eq`), `u_t = floor(z_t / M_t)`
  (`u_eq`, `u_floor`), and `-1 <= d_t <= 3` from the residue identity
  `M_(t+1) d_t = 3^epsilon_t r_t + 1 - epsilon_t - 2 r_(t+1)` on the four
  branches (`d_bounds`).
* The shadow: `ybar_t = R 3^theta_t` with `theta_t = Obar_t - (t rho - beta)`
  in `[0, 1)` (`ybar_eq`), hence `R <= ybar_t < 3R` and `R > 1`; the shadow
  identity is algebra (`shadow_identity`), and `3^a_t > w_t / 3` bounds
  `f_t / 3^a_t <= 3 (c_infinity - c_t) -> 0` (`g_le`, `g_tendsto`).
* All late starts, all lengths: four ceiling errors and
  `0 <= Q_(t+s) - Q_t <= beta - Q_K` give the window (`window`); the counts
  telescope to `O'_(t+s) - O'_t` (`count_eq`), so a bank's counts lie in an
  open interval of width below 3 (`bank_spread`), the alignment factors are
  1, 3 or 9 (`bank_factor`), and with `|d_j| <= 3` the aligned defect entries
  are at most 27 (`bank_defect`).
* Density zero: `rho` is irrational (`rho_irrational`); reduced
  approximations `|rho - p/q| < 1/q^2` with large `q`
  (`exists_good_approx`) put each block of `q` rotation points within `1/q`
  of the grid `(1/q)Z`, so a block meets an interval of length `eta` at most
  `q eta + 3` times (`block_count`), giving visit frequency at most
  `eta + epsilon` (`visits_le`). A late event (`delta_t, f_t/3^a_t < eta`)
  puts the phase `{t rho - beta}` on one of `ceil(3R) + 2` arcs of length
  `eta`: near the clock wrap, or below an integer level of the shadow
  (`event_arc`); letting `eta -> 0` gives density zero (`density_zero`).
* `claim` assembles the parts.
-/
import Collatz.G2Divergence.L4361_FiniteDepositShadowAlignment.Statement

namespace Collatz.L4361

open Filter Topology

/-! ## Orbit identities -/

theorem orbit_succ (x0 t : ℕ) : orbit x0 (t + 1) = collatzT (orbit x0 t) := by
  simp only [orbit, Function.iterate_succ_apply']

/-- The two branches of `2 z_(t+1) = 3^epsilon_t z_t + 1 - epsilon_t`. -/
theorem step_cases (x0 t : ℕ) :
    (eps x0 t = 0 ∧ 2 * z x0 (t + 1) = z x0 t + 1) ∨
      (eps x0 t = 1 ∧ 2 * z x0 (t + 1) = 3 * z x0 t) := by
  simp only [z, eps, orbit_succ]
  rcases Nat.mod_two_eq_zero_or_one (orbit x0 t) with h | h
  · left; rw [collatzT_of_even h]; omega
  · right; rw [collatzT_of_odd h]; omega

theorem oddCount_succ (x0 t : ℕ) : oddCount x0 (t + 1) = oddCount x0 t + eps x0 t := by
  simp [oddCount, Finset.sum_range_succ]

theorem deposit_real (x0 t : ℕ) :
    (deposit x0 t : ℝ) = 2 ^ t * (z x0 t : ℝ) - 3 ^ oddCount x0 t * (z x0 0 : ℝ) := by
  simp [deposit]

theorem c_succ_of_even {x0 t : ℕ} (h : eps x0 t = 0) (hz : 2 * z x0 (t + 1) = z x0 t + 1) :
    c x0 (t + 1) = c x0 t + 2 ^ t / 3 ^ oddCount x0 t := by
  have hz' : (2 : ℝ) * z x0 (t + 1) = z x0 t + 1 := by exact_mod_cast hz
  simp only [c, deposit_real, oddCount_succ, h, add_zero]
  rw [← add_div, pow_succ]
  congr 1
  linear_combination (2 : ℝ) ^ t * hz'

theorem c_succ_of_odd {x0 t : ℕ} (h : eps x0 t = 1) (hz : 2 * z x0 (t + 1) = 3 * z x0 t) :
    c x0 (t + 1) = c x0 t := by
  have hz' : (2 : ℝ) * z x0 (t + 1) = 3 * z x0 t := by exact_mod_cast hz
  simp only [c, deposit_real, oddCount_succ, h]
  rw [pow_succ, pow_succ, div_eq_div_iff (by positivity) (by positivity)]
  linear_combination (2 : ℝ) ^ t * (3 : ℝ) ^ oddCount x0 t * hz'

theorem c_zero (x0 : ℕ) : c x0 0 = 0 := by
  simp [c, deposit_real, oddCount]

theorem c_le_succ (x0 t : ℕ) : c x0 t ≤ c x0 (t + 1) := by
  rcases step_cases x0 t with ⟨h, hz⟩ | ⟨h, hz⟩
  · rw [c_succ_of_even h hz]; have : (0 : ℝ) ≤ 2 ^ t / 3 ^ oddCount x0 t := by positivity
    linarith
  · rw [c_succ_of_odd h hz]

theorem c_mono (x0 : ℕ) : Monotone (c x0) := monotone_nat_of_le_succ (c_le_succ x0)

theorem c_nonneg (x0 t : ℕ) : 0 ≤ c x0 t := by
  rw [← c_zero x0]; exact c_mono x0 (Nat.zero_le t)

theorem one_add_c_le (x0 t : ℕ) : 1 + c x0 t ≤ 2 ^ t := by
  induction t with
  | zero => simp [c_zero]
  | succ t ih =>
    rcases step_cases x0 t with ⟨h, hz⟩ | ⟨h, hz⟩
    · rw [c_succ_of_even h hz, pow_succ]
      have h1 : (1 : ℝ) ≤ 3 ^ oddCount x0 t := one_le_pow₀ (by norm_num)
      have h2 : (2 : ℝ) ^ t / 3 ^ oddCount x0 t ≤ 2 ^ t := div_le_self (by positivity) h1
      linarith
    · rw [c_succ_of_odd h hz, pow_succ]
      have : (0 : ℝ) ≤ 2 ^ t := by positivity
      linarith

theorem w_eq (x0 t : ℕ) : w x0 t = 3 ^ oddCount x0 t * (1 + c x0 t) / 2 ^ t := by
  simp only [w, c]
  have h3 : (3 : ℝ) ^ oddCount x0 t ≠ 0 := by positivity
  field_simp

theorem w_succ_of_even {x0 t : ℕ} (h : eps x0 t = 0) (hz : 2 * z x0 (t + 1) = z x0 t + 1) :
    w x0 (t + 1) = (w x0 t + 1) / 2 := by
  rw [w_eq, w_eq, c_succ_of_even h hz, oddCount_succ, h, add_zero, pow_succ]
  have h3 : (3 : ℝ) ^ oddCount x0 t ≠ 0 := by positivity
  field_simp
  ring

theorem w_succ_of_odd {x0 t : ℕ} (h : eps x0 t = 1) (hz : 2 * z x0 (t + 1) = 3 * z x0 t) :
    w x0 (t + 1) = 3 * w x0 t / 2 := by
  rw [w_eq, w_eq, c_succ_of_odd h hz, oddCount_succ, h, pow_succ, pow_succ]
  ring

theorem one_le_w (x0 t : ℕ) : 1 ≤ w x0 t := by
  induction t with
  | zero => simp [w_eq, c_zero, oddCount]
  | succ t ih =>
    rcases step_cases x0 t with ⟨h, hz⟩ | ⟨h, hz⟩
    · rw [w_succ_of_even h hz]; linarith
    · rw [w_succ_of_odd h hz]; linarith

theorem w_pos (x0 t : ℕ) : 0 < w x0 t := lt_of_lt_of_le one_pos (one_le_w x0 t)

theorem w_le (x0 t : ℕ) : w x0 t ≤ 3 ^ oddCount x0 t := by
  rw [w_eq, div_le_iff₀ (by positivity)]
  have := one_add_c_le x0 t
  have h3 : (0 : ℝ) ≤ 3 ^ oddCount x0 t := by positivity
  nlinarith

theorem rho_eq_log : rho = Real.log 2 / Real.log 3 := rfl

theorem logb_w (x0 t : ℕ) :
    Real.logb 3 (w x0 t) = (oddCount x0 t : ℝ) - t * rho + Q x0 t := by
  have hc := c_nonneg x0 t
  rw [w_eq, Real.logb_div (by positivity) (by positivity),
    Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)]
  simp only [Q, rho]
  ring

theorem a_nonneg (x0 t : ℕ) : 0 ≤ a x0 t :=
  Int.floor_nonneg.mpr (Real.logb_nonneg (by norm_num) (one_le_w x0 t))

theorem a_le (x0 t : ℕ) : a x0 t ≤ oddCount x0 t := by
  have h : Real.logb 3 (w x0 t) ≤ oddCount x0 t := by
    have := Real.logb_le_logb_of_le (b := 3) (by norm_num) (w_pos x0 t) (w_le x0 t)
    rwa [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at this
  exact Int.floor_le_iff.mpr (by push_cast; linarith)

theorem O'_eq (x0 t : ℕ) : O' x0 t = ⌈(t : ℝ) * rho - Q x0 t⌉ := by
  have h : (t : ℝ) * rho - Q x0 t = -(Real.logb 3 (w x0 t) - oddCount x0 t) := by
    rw [logb_w]; ring
  rw [h, Int.ceil_neg, O', a, Int.floor_sub_natCast]
  ring

/-! ## L4358's integer normalization -/

theorem rho_pos : 0 < rho := Real.logb_pos (by norm_num) (by norm_num)

theorem rho_lt_one : rho < 1 := by
  have h := Real.logb_lt_logb (b := 3) (by norm_num) (by norm_num : (0 : ℝ) < 2)
    (by norm_num : (2 : ℝ) < 3)
  rwa [Real.logb_self_eq_one (by norm_num)] at h

theorem floor_step_down {L L' : ℝ} (h1 : L - 1 < L') (h2 : L' ≤ L) :
    ⌊L'⌋ = ⌊L⌋ ∨ ⌊L'⌋ = ⌊L⌋ - 1 := by
  have a1 : ⌊L'⌋ ≤ ⌊L⌋ := Int.floor_mono h2
  have a2 : ⌊L⌋ - 1 ≤ ⌊L'⌋ := Int.le_floor.mpr (by push_cast; linarith [Int.floor_le L])
  omega

theorem floor_step_up {L L' : ℝ} (h1 : L ≤ L') (h2 : L' < L + 1) :
    ⌊L'⌋ = ⌊L⌋ ∨ ⌊L'⌋ = ⌊L⌋ + 1 := by
  have a1 : ⌊L⌋ ≤ ⌊L'⌋ := Int.floor_mono h1
  have a2 : ⌊L'⌋ < ⌊L⌋ + 2 :=
    Int.floor_lt.mpr (by push_cast; linarith [Int.lt_floor_add_one L])
  omega

/-- `e_t` is a binary digit, on both branches. -/
theorem e_cases (x0 t : ℕ) : e x0 t = 0 ∨ e x0 t = 1 := by
  have hL := logb_w x0 t
  rcases step_cases x0 t with ⟨h, hz⟩ | ⟨h, hz⟩
  · have hw := w_succ_of_even h hz
    have h1 := one_le_w x0 t
    have hle : Real.logb 3 (w x0 (t + 1)) ≤ Real.logb 3 (w x0 t) :=
      Real.logb_le_logb_of_le (by norm_num) (w_pos x0 (t + 1)) (by rw [hw]; linarith)
    have hgt : Real.logb 3 (w x0 t) - 1 < Real.logb 3 (w x0 (t + 1)) := by
      have h3 : Real.logb 3 (w x0 t / 3) < Real.logb 3 (w x0 (t + 1)) :=
        Real.logb_lt_logb (by norm_num) (div_pos (w_pos x0 t) (by norm_num)) (by rw [hw]; linarith)
      rwa [Real.logb_div (by positivity) (by norm_num),
        Real.logb_self_eq_one (by norm_num)] at h3
    rcases floor_step_down hgt hle with h' | h'
    · left; simp only [e, a, h, h']; ring
    · right; simp only [e, a, h, h']; ring
  · have hw := w_succ_of_odd h hz
    have heq : Real.logb 3 (w x0 (t + 1)) = Real.logb 3 (w x0 t) + 1 - rho := by
      rw [hw, Real.logb_div (by have := w_pos x0 t; positivity) (by norm_num),
        Real.logb_mul (by norm_num) (w_pos x0 t).ne', Real.logb_self_eq_one (by norm_num)]
      simp only [rho]; ring
    have h1 : Real.logb 3 (w x0 t) ≤ Real.logb 3 (w x0 (t + 1)) := by
      rw [heq]; linarith [rho_lt_one]
    have h2 : Real.logb 3 (w x0 (t + 1)) < Real.logb 3 (w x0 t) + 1 := by
      rw [heq]; linarith [rho_pos]
    rcases floor_step_up h1 h2 with h' | h'
    · right; simp only [e, a, h, h']; push_cast; ring
    · left; simp only [e, a, h, h']; push_cast; ring

theorem a_toNat (x0 t : ℕ) : ((a x0 t).toNat : ℤ) = a x0 t :=
  Int.toNat_of_nonneg (a_nonneg x0 t)

theorem M_real (x0 t : ℕ) : (M x0 t : ℝ) = (3 : ℝ) ^ a x0 t := by
  rw [M, Nat.cast_pow, Nat.cast_ofNat, ← zpow_natCast, a_toNat]

theorem M_pos (x0 t : ℕ) : 0 < M x0 t := by
  unfold M; positivity

theorem M_dvd (x0 t : ℕ) : M x0 t ∣ 3 ^ oddCount x0 t := by
  apply Nat.pow_dvd_pow
  have := a_le x0 t
  have := a_toNat x0 t
  omega

/-- L4358's residue is the ordinary residue of `z_t`. -/
theorem r_eq (x0 t : ℕ) : r x0 t = z x0 t % M x0 t := by
  have h0 : ((3 ^ oddCount x0 t : ℕ) : ZMod (M x0 t)) = 0 :=
    (ZMod.natCast_eq_zero_iff _ _).mpr (M_dvd x0 t)
  have hcop : Nat.Coprime (2 ^ t) (M x0 t) := by
    unfold M; exact Nat.Coprime.pow _ _ (by norm_num)
  have hinv := ZMod.coe_mul_inv_eq_one (2 ^ t) hcop
  push_cast at h0 hinv
  have hdep : ((deposit x0 t : ℤ) : ZMod (M x0 t)) =
      (2 : ZMod (M x0 t)) ^ t * (z x0 t : ZMod (M x0 t)) := by
    simp only [deposit]; push_cast; rw [h0]; ring
  rw [r, hdep, mul_comm ((2 : ZMod (M x0 t)) ^ t) _, mul_assoc, hinv, mul_one,
    ZMod.val_natCast]

/-- L4358's quotient is the ordinary quotient `floor(z_t / M_t)`. -/
theorem u_eq (x0 t : ℕ) : u x0 t = ((z x0 t / M x0 t : ℕ) : ℝ) := by
  have hz := Nat.div_add_mod (z x0 t) (M x0 t)
  have hM : (0 : ℝ) < M x0 t := by exact_mod_cast M_pos x0 t
  rw [u, r_eq, div_eq_iff hM.ne']
  have hz' : ((M x0 t : ℕ) : ℝ) * ((z x0 t / M x0 t : ℕ) : ℝ) +
      ((z x0 t % M x0 t : ℕ) : ℝ) = z x0 t := by exact_mod_cast hz
  linarith

theorem digit_bound {Mp D X : ℤ} (hM : 0 < Mp) (h : Mp * D = X) (h1 : X ≤ 3 * Mp)
    (h2 : -2 * Mp < X) : -1 ≤ D ∧ D ≤ 3 := by
  constructor <;> nlinarith

/-- L4358's digit bound `d_t ∈ [-1, 3]`. -/
theorem d_bounds (x0 t : ℕ) : -1 ≤ d x0 t ∧ d x0 t ≤ 3 := by
  have hz := Nat.div_add_mod (z x0 t) (M x0 t)
  have hz' := Nat.div_add_mod (z x0 (t + 1)) (M x0 (t + 1))
  have hr := Nat.mod_lt (z x0 t) (M_pos x0 t)
  have hr' := Nat.mod_lt (z x0 (t + 1)) (M_pos x0 (t + 1))
  have hk := a_toNat x0 t
  have hk' := a_toNat x0 (t + 1)
  have he : e x0 t = eps x0 t + a x0 t - a x0 (t + 1) := rfl
  simp only [d, u_eq]
  set U := z x0 t / M x0 t
  set U' := z x0 (t + 1) / M x0 (t + 1)
  set R0 := z x0 t % M x0 t
  set R0' := z x0 (t + 1) % M x0 (t + 1)
  rcases e_cases x0 t with he' | he' <;> rw [he'] <;>
    rcases step_cases x0 t with ⟨h, hzs⟩ | ⟨h, hzs⟩
  · -- even step, e = 0: equal moduli
    have hMM : M x0 (t + 1) = M x0 t := by
      simp only [M]; congr 1; omega
    rw [hMM] at hz' hr'
    have key := digit_bound (Mp := (M x0 t : ℤ)) (D := 2 * (U' : ℤ) - U)
      (X := (R0 : ℤ) + 1 - 2 * R0') (by exact_mod_cast M_pos x0 t)
      (by zify at hz hz' hzs; linear_combination 2 * hz' - hz + hzs) (by zify at hr; linarith)
      (by zify at hr'; linarith)
    have : (2 : ℝ) * (U' : ℝ) - (3 : ℝ) ^ (0 : ℤ) * U = ((2 * (U' : ℤ) - U : ℤ) : ℝ) := by
      push_cast; ring
    rw [this]; exact_mod_cast key
  · -- odd step, e = 0: the modulus triples
    have hMM : M x0 (t + 1) = 3 * M x0 t := by
      simp only [M]; rw [show (a x0 (t + 1)).toNat = (a x0 t).toNat + 1 by omega, pow_succ]
      ring
    rw [hMM] at hz' hr'
    have key := digit_bound (Mp := 3 * (M x0 t : ℤ)) (D := 2 * (U' : ℤ) - U)
      (X := 3 * (R0 : ℤ) - 2 * R0') (by have := M_pos x0 t; omega)
      (by zify at hz hz' hzs; linear_combination 2 * hz' - 3 * hz + hzs) (by zify at hr; linarith)
      (by zify at hr'; linarith)
    have : (2 : ℝ) * (U' : ℝ) - (3 : ℝ) ^ (0 : ℤ) * U = ((2 * (U' : ℤ) - U : ℤ) : ℝ) := by
      push_cast; ring
    rw [this]; exact_mod_cast key
  · -- even step, e = 1: the modulus drops by a factor three
    have hMM : M x0 t = 3 * M x0 (t + 1) := by
      simp only [M]; rw [show (a x0 t).toNat = (a x0 (t + 1)).toNat + 1 by omega, pow_succ]
      ring
    rw [hMM] at hz hr
    have key := digit_bound (Mp := (M x0 (t + 1) : ℤ)) (D := 2 * (U' : ℤ) - 3 * U)
      (X := (R0 : ℤ) + 1 - 2 * R0') (by exact_mod_cast M_pos x0 (t + 1))
      (by zify at hz hz' hzs; linear_combination 2 * hz' - hz + hzs) (by zify at hr; linarith)
      (by zify at hr'; linarith)
    have : (2 : ℝ) * (U' : ℝ) - (3 : ℝ) ^ (1 : ℤ) * U = ((2 * (U' : ℤ) - 3 * U : ℤ) : ℝ) := by
      push_cast; ring
    rw [this]; exact_mod_cast key
  · -- odd step, e = 1: equal moduli
    have hMM : M x0 (t + 1) = M x0 t := by
      simp only [M]; congr 1; omega
    rw [hMM] at hz' hr'
    have key := digit_bound (Mp := (M x0 t : ℤ)) (D := 2 * (U' : ℤ) - 3 * U)
      (X := 3 * (R0 : ℤ) - 2 * R0') (by exact_mod_cast M_pos x0 t)
      (by zify at hz hz' hzs; linear_combination 2 * hz' - 3 * hz + hzs) (by zify at hr; linarith)
      (by zify at hr'; linarith)
    have : (2 : ℝ) * (U' : ℝ) - (3 : ℝ) ^ (1 : ℤ) * U = ((2 * (U' : ℤ) - 3 * U : ℤ) : ℝ) := by
      push_cast; ring
    rw [this]; exact_mod_cast key

/-! ## The shadow bracket and the shadow identity -/

theorem z_real (x0 t : ℕ) :
    (z x0 t : ℝ) = 3 ^ oddCount x0 t * ((z x0 0 : ℝ) + c x0 t) / 2 ^ t := by
  have h3 : (3 : ℝ) ^ oddCount x0 t ≠ 0 := by positivity
  rw [c, deposit_real, eq_div_iff (by positivity)]
  field_simp
  ring

theorem three_rpow_rho_mul (t : ℕ) : (3 : ℝ) ^ ((t : ℝ) * rho) = 2 ^ t := by
  rw [mul_comm, Real.rpow_mul (by norm_num), rho,
    Real.rpow_logb (by norm_num) (by norm_num) (by norm_num), Real.rpow_natCast]

theorem three_zpow_eq_rpow (k : ℤ) : (3 : ℝ) ^ k = (3 : ℝ) ^ (k : ℝ) :=
  (Real.rpow_intCast 3 k).symm

theorem shadow_identity (x0 : ℕ) (cInf : ℝ) (t : ℕ) :
    (z x0 t : ℝ) / (3 : ℝ) ^ a x0 t =
      xi x0 cInf * (3 : ℝ) ^ O' x0 t / 2 ^ t - f x0 cInf t / (3 : ℝ) ^ a x0 t := by
  rw [z_real, O', zpow_sub₀ (by norm_num), zpow_natCast, xi, f]
  have h3 : (3 : ℝ) ^ a x0 t ≠ 0 := by positivity
  field_simp
  ring

theorem three_zpow_a_gt (x0 t : ℕ) : w x0 t / 3 < (3 : ℝ) ^ a x0 t := by
  rw [three_zpow_eq_rpow]
  have h := Int.lt_floor_add_one (Real.logb 3 (w x0 t))
  have h2 : (3 : ℝ) ^ (Real.logb 3 (w x0 t) - 1) < 3 ^ ((a x0 t : ℤ) : ℝ) :=
    Real.rpow_lt_rpow_of_exponent_lt (by norm_num) (by simp only [a]; linarith)
  rwa [Real.rpow_sub (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) (w_pos x0 t),
    Real.rpow_one] at h2

theorem Q_mono' (x0 : ℕ) : Monotone (Q x0) := fun i j hij =>
  Real.logb_le_logb_of_le (by norm_num) (by linarith [c_nonneg x0 i])
    (by linarith [c_mono x0 hij])

section Converging

variable {x0 : ℕ} {cInf : ℝ} (hc : Tendsto (c x0) atTop (𝓝 cInf))
include hc

theorem c_le_cInf (t : ℕ) : c x0 t ≤ cInf := (c_mono x0).ge_of_tendsto hc t

theorem cInf_nonneg : 0 ≤ cInf := le_trans (c_nonneg x0 0) (c_le_cInf hc 0)

theorem three_rpow_beta : (3 : ℝ) ^ beta cInf = 1 + cInf :=
  Real.rpow_logb (by norm_num) (by norm_num) (by linarith [cInf_nonneg hc])

/-- `ybar_t = R 3^theta_t` with `theta_t = Obar_t - (t rho - beta)` in `[0, 1)`. -/
theorem ybar_eq (t : ℕ) :
    ybar x0 cInf t = R x0 cInf * (3 : ℝ) ^ ((Obar cInf t : ℝ) - ((t : ℝ) * rho - beta cInf)) := by
  have h0 := cInf_nonneg hc
  rw [ybar, R, Real.rpow_sub (by norm_num), Real.rpow_sub (by norm_num), three_rpow_rho_mul,
    three_rpow_beta hc, three_zpow_eq_rpow]
  field_simp

theorem one_lt_R (hx : 1 ≤ x0) : 1 < R x0 cInf := by
  have h0 := cInf_nonneg hc
  rw [R, xi, lt_div_iff₀ (by linarith)]
  have hx' : (1 : ℝ) ≤ x0 := by exact_mod_cast hx
  have : (z x0 0 : ℝ) = x0 + 1 := by simp [z, orbit]
  linarith

theorem ybar_bracket (hx : 1 ≤ x0) (t : ℕ) :
    R x0 cInf ≤ ybar x0 cInf t ∧ ybar x0 cInf t < 3 * R x0 cInf := by
  have hR : 0 < R x0 cInf := lt_trans one_pos (one_lt_R hc hx)
  rw [ybar_eq hc]
  set b := (t : ℝ) * rho - beta cInf
  have h1 : b ≤ (Obar cInf t : ℝ) := Int.le_ceil b
  have h2 : (Obar cInf t : ℝ) < b + 1 := Int.ceil_lt_add_one b
  constructor
  · have : (1 : ℝ) ≤ 3 ^ ((Obar cInf t : ℝ) - b) := Real.one_le_rpow (by norm_num) (by linarith)
    nlinarith
  · have : (3 : ℝ) ^ ((Obar cInf t : ℝ) - b) < 3 ^ (1 : ℝ) :=
      Real.rpow_lt_rpow_of_exponent_lt (by norm_num) (by linarith)
    rw [Real.rpow_one] at this
    nlinarith

theorem f_nonneg (t : ℕ) : 0 ≤ f x0 cInf t := by
  have := c_le_cInf hc t
  unfold f; apply mul_nonneg (by positivity); linarith

theorem g_le (t : ℕ) : f x0 cInf t / (3 : ℝ) ^ a x0 t ≤ 3 * (cInf - c x0 t) := by
  have hw := w_pos x0 t
  have hc1 := c_nonneg x0 t
  have hcl := c_le_cInf hc t
  calc f x0 cInf t / (3 : ℝ) ^ a x0 t ≤ f x0 cInf t / (w x0 t / 3) :=
        div_le_div_of_nonneg_left (f_nonneg hc t) (by positivity) (three_zpow_a_gt x0 t).le
    _ = 3 * (cInf - c x0 t) / (1 + c x0 t) := by
        rw [f, w_eq]
        have h3 : (3 : ℝ) ^ oddCount x0 t ≠ 0 := by positivity
        have h1 : (1 : ℝ) + c x0 t ≠ 0 := by linarith
        field_simp
    _ ≤ 3 * (cInf - c x0 t) := div_le_self (by linarith) (by linarith)

theorem g_tendsto : Tendsto (fun t => f x0 cInf t / (3 : ℝ) ^ a x0 t) atTop (𝓝 0) := by
  have h : Tendsto (fun t => 3 * (cInf - c x0 t)) atTop (𝓝 (3 * (cInf - cInf))) :=
    (hc.const_sub cInf).const_mul 3
  rw [sub_self, mul_zero] at h
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds h
    (fun t => div_nonneg (f_nonneg hc t) (by positivity)) (g_le hc)

theorem Q_le_beta (t : ℕ) : Q x0 t ≤ beta cInf :=
  Real.logb_le_logb_of_le (by norm_num) (by linarith [c_nonneg x0 t])
    (by linarith [c_le_cInf hc t])

/-- The late increment window `s rho - delta - 1 < O'_(t+s) - O'_t < s rho + 1`. -/
theorem window (K t s : ℕ) (hKt : K ≤ t) :
    (s : ℝ) * rho - (beta cInf - Q x0 K) - 1 < ((O' x0 (t + s) - O' x0 t : ℤ) : ℝ) ∧
      ((O' x0 (t + s) - O' x0 t : ℤ) : ℝ) < (s : ℝ) * rho + 1 := by
  have hQ1 := Q_mono' x0 hKt
  have hQ2 := Q_mono' x0 (Nat.le_add_right t s)
  have hQ3 := Q_le_beta hc (t + s)
  rw [Int.cast_sub, O'_eq, O'_eq]
  have a1 := Int.le_ceil (((t + s : ℕ) : ℝ) * rho - Q x0 (t + s))
  have a2 := Int.ceil_lt_add_one (((t + s : ℕ) : ℝ) * rho - Q x0 (t + s))
  have b1 := Int.le_ceil ((t : ℝ) * rho - Q x0 t)
  have b2 := Int.ceil_lt_add_one ((t : ℝ) * rho - Q x0 t)
  push_cast at a1 a2 ⊢
  constructor <;> nlinarith

end Converging

/-! ## Bank alignment -/

theorem O'_succ (x0 n : ℕ) : O' x0 (n + 1) = O' x0 n + e x0 n := by
  simp only [O', e, oddCount_succ]; push_cast; ring

theorem count_eq (x0 t s : ℕ) : count x0 t s = O' x0 (t + s) - O' x0 t := by
  induction s with
  | zero => simp [count]
  | succ s ih =>
    rw [count, Finset.sum_range_succ, ← count, ih, ← add_assoc, O'_succ]; ring

section Bank

variable {x0 : ℕ} {cInf : ℝ} (hc : Tendsto (c x0) atTop (𝓝 cInf)) {K : ℕ}
  (hK : beta cInf - Q x0 K < 1) {B : Finset ℕ} (hBK : ∀ t ∈ B, K ≤ t)
include hc hK hBK

theorem bank_spread (s : ℕ) : ∀ t ∈ B, ∀ t' ∈ B, count x0 t s - count x0 t' s ≤ 2 := by
  intro t ht t' ht'
  have h1 := window hc K t s (hBK t ht)
  have h2 := window hc K t' s (hBK t' ht')
  rw [← count_eq] at h1 h2
  have h3 : ((count x0 t s - count x0 t' s : ℤ) : ℝ) < 3 := by push_cast; linarith
  have h4 : count x0 t s - count x0 t' s < 3 := by exact_mod_cast h3
  omega

theorem bank_factor (hB : B.Nonempty) (s : ℕ) :
    ∀ t ∈ B, (3 : ℝ) ^ (B.sup' hB (fun t' => count x0 t' s) - count x0 t s) ∈
      ({1, 3, 9} : Set ℝ) := by
  intro t ht
  obtain ⟨t', ht', heq⟩ := Finset.exists_mem_eq_sup' hB (fun t' => count x0 t' s)
  have hle : count x0 t s ≤ B.sup' hB (fun t' => count x0 t' s) :=
    Finset.le_sup' (fun t' => count x0 t' s) ht
  have hsp := bank_spread hc hK hBK s t' ht' t ht
  rw [heq] at hle ⊢
  generalize hk : count x0 t' s - count x0 t s = k
  have h0 : 0 ≤ k := by omega
  have h2 : k ≤ 2 := by omega
  interval_cases k <;> norm_num

theorem bank_defect (hB : B.Nonempty) (s : ℕ) :
    ∀ t ∈ B, ∀ j : ℕ,
      |(3 : ℝ) ^ (B.sup' hB (fun t' => count x0 t' s) - count x0 t s) * d x0 j| ≤ 27 := by
  intro t ht j
  have hf := bank_factor hc hK hBK hB s t ht
  have hd := d_bounds x0 j
  set F := (3 : ℝ) ^ (B.sup' hB (fun t' => count x0 t' s) - count x0 t s)
  have hF0 : 0 < F := by
    rcases hf with h | h | h <;> rw [h] <;> norm_num
  have hF9 : F ≤ 9 := by
    rcases hf with h | h | h <;> rw [h] <;> norm_num
  rw [abs_mul, abs_of_pos hF0]
  have hda : |d x0 j| ≤ 3 := abs_le.mpr ⟨by linarith, hd.2⟩
  nlinarith [abs_nonneg (d x0 j)]

end Bank

/-! ## Equidistribution upper bound for the rotation by `rho` -/

theorem rho_irrational : Irrational rho := by
  rintro ⟨r, hr⟩
  have hpos : (0 : ℝ) < r := by rw [hr]; exact rho_pos
  have hnum : 0 < r.num := Rat.num_pos.mpr (by exact_mod_cast hpos)
  have hlog3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hden : (0 : ℝ) < r.den := by exact_mod_cast r.pos
  have key : Real.log ((2 : ℝ) ^ r.den) = Real.log ((3 : ℝ) ^ r.num.toNat) := by
    rw [Real.log_pow, Real.log_pow]
    have h1 : ((r.num.toNat : ℕ) : ℝ) = r.num := by exact_mod_cast Int.toNat_of_nonneg hnum.le
    rw [h1]
    have h2 : (r : ℝ) = Real.log 2 / Real.log 3 := hr
    rw [Rat.cast_def, div_eq_div_iff hden.ne' hlog3.ne'] at h2
    linarith
  have key2 : (2 : ℝ) ^ r.den = (3 : ℝ) ^ r.num.toNat :=
    Real.log_injOn_pos (Set.mem_Ioi.mpr (by positivity)) (Set.mem_Ioi.mpr (by positivity)) key
  have key3 : 2 ^ r.den = 3 ^ r.num.toNat := by exact_mod_cast key2
  have he : Even (2 ^ r.den) := Nat.even_pow.mpr ⟨even_two, r.den_nz⟩
  have ho : Odd (3 ^ r.num.toNat) := Odd.pow (by decide)
  rw [key3] at he
  exact (Nat.not_even_iff_odd.mpr ho) he

/-- Reduced rational approximations `|xi - p/q| < 1/q^2` with arbitrarily large `q`. -/
theorem exists_good_approx {ξ : ℝ} (hξ : Irrational ξ) (Q0 : ℕ) :
    ∃ p : ℤ, ∃ q : ℕ, Q0 ≤ q ∧ 0 < q ∧ IsCoprime (q : ℤ) p ∧
      |ξ - (p : ℝ) / q| < 1 / (q : ℝ) ^ 2 := by
  set B : ℤ := ⌈|ξ| + 1⌉ * Q0
  obtain ⟨r, hr, hrF⟩ :=
    (Real.infinite_rat_abs_sub_lt_one_div_den_sq_of_irrational hξ).exists_notMem_finset
      ((Finset.Icc (-B) B ×ˢ Finset.range Q0).image (fun x : ℤ × ℕ => (x.1 : ℚ) / x.2))
  have hr' : |ξ - r| < 1 / (r.den : ℝ) ^ 2 := hr
  refine ⟨r.num, r.den, ?_, r.pos, ?_, by rwa [← Rat.cast_def]⟩
  · by_contra hlt
    push Not at hlt
    apply hrF
    rw [Finset.mem_image]
    refine ⟨(r.num, r.den), ?_, by simp [Rat.num_div_den]⟩
    rw [Finset.mem_product, Finset.mem_Icc, Finset.mem_range]
    refine ⟨?_, hlt⟩
    have hden : (1 : ℝ) ≤ r.den := by exact_mod_cast r.pos
    have h1 : |ξ - r| < 1 :=
      lt_of_lt_of_le hr' (by rw [div_le_one (by positivity)]; nlinarith)
    have h2 : |(r : ℝ)| < |ξ| + 1 := by
      calc |(r : ℝ)| = |ξ - (ξ - r)| := by ring_nf
        _ ≤ |ξ| + |ξ - r| := abs_sub _ _
        _ < |ξ| + 1 := by linarith
    have h3 : |(r.num : ℝ)| = |(r : ℝ)| * r.den := by
      rw [Rat.cast_def, abs_div, Nat.abs_cast]; field_simp
    have h4 : |(r.num : ℝ)| ≤ (⌈|ξ| + 1⌉ : ℝ) * Q0 := by
      rw [h3]
      have : (r.den : ℝ) ≤ Q0 := by exact_mod_cast hlt.le
      have : |ξ| + 1 ≤ (⌈|ξ| + 1⌉ : ℝ) := Int.le_ceil _
      nlinarith [abs_nonneg (r : ℝ)]
    have h5 : |r.num| ≤ B := by
      have : ((|r.num| : ℤ) : ℝ) ≤ ((B : ℤ) : ℝ) := by push_cast [B]; exact h4
      exact_mod_cast this
    exact abs_le.mp h5
  · rw [Int.isCoprime_iff_gcd_eq_one]
    have := r.reduced
    simpa [Int.gcd, Nat.Coprime, Nat.gcd_comm] using this

/-- A block of `q` consecutive rotation points meets an interval of length
`eta` at most `q eta + 3` times. -/
theorem block_count {ξ c α η : ℝ} {p : ℤ} {q : ℕ} (hη : 0 ≤ η) (hq : 0 < q)
    (hcop : IsCoprime (q : ℤ) p) (happ : |ξ - (p : ℝ) / q| < 1 / (q : ℝ) ^ 2) :
    (((Finset.range q).filter
      (fun j : ℕ => Int.fract (c + j * ξ) ∈ Set.Ico α (α + η))).card : ℝ) ≤ q * η + 3 := by
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  set L : ℝ := q * (α - c) - 1 with hLdef
  set U : ℝ := q * (α + η - c) + 1 with hUdef
  let m : ℕ → ℤ := fun j => j * p - q * ⌊c + j * ξ⌋
  have hmaps : Set.MapsTo m ((Finset.range q).filter
      (fun j : ℕ => Int.fract (c + j * ξ) ∈ Set.Ico α (α + η)) : Set ℕ)
      (Finset.Ioo ⌊L⌋ ⌈U⌉ : Set ℤ) := by
    intro j hj
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq, Set.mem_Ico] at hj
    obtain ⟨hjq, hF1, hF2⟩ := hj
    have hmj : ((m j : ℤ) : ℝ) =
        q * (Int.fract (c + j * ξ) - c) - j * (q * (ξ - p / q)) := by
      simp only [m, Int.fract]; push_cast; field_simp; ring
    have herr : |(j : ℝ) * (q * (ξ - p / q))| < 1 := by
      rw [abs_mul, abs_mul, Nat.abs_cast, Nat.abs_cast]
      have hj' : (j : ℝ) ≤ q := by exact_mod_cast hjq.le
      calc (j : ℝ) * (q * |ξ - p / q|) ≤ q * (q * |ξ - p / q|) := by gcongr
        _ < q * (q * (1 / q ^ 2)) := by gcongr
        _ = 1 := by field_simp
    rw [abs_lt] at herr
    have k1 := mul_le_mul_of_nonneg_left hF1 hq'.le
    have k2 := mul_lt_mul_of_pos_left hF2 hq'
    simp only [Finset.coe_Ioo, Set.mem_Ioo]
    constructor
    · have : (⌊L⌋ : ℝ) < m j := by
        calc (⌊L⌋ : ℝ) ≤ L := Int.floor_le L
          _ < m j := by rw [hmj, hLdef]; linarith
      exact_mod_cast this
    · have : (m j : ℝ) < ⌈U⌉ := by
        calc (m j : ℝ) < U := by rw [hmj, hUdef]; linarith
          _ ≤ ⌈U⌉ := Int.le_ceil U
      exact_mod_cast this
  have hinj : Set.InjOn m ((Finset.range q).filter
      (fun j : ℕ => Int.fract (c + j * ξ) ∈ Set.Ico α (α + η)) : Set ℕ) := by
    intro i hi j hj hij
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hi hj
    have hdvd : (q : ℤ) ∣ ((i : ℤ) - j) * p :=
      ⟨⌊c + i * ξ⌋ - ⌊c + j * ξ⌋, by simp only [m] at hij; linear_combination hij⟩
    have hdvd' := hcop.dvd_of_dvd_mul_right hdvd
    have habs : |(i : ℤ) - j| < q := by rw [abs_lt]; constructor <;> omega
    have := Int.eq_zero_of_abs_lt_dvd hdvd' habs
    omega
  have hcard := Finset.card_le_card_of_injOn m hmaps hinj
  rw [Int.card_Ioo] at hcard
  have h1 : ((⌈U⌉ - ⌊L⌋ - 1).toNat : ℝ) ≤ q * η + 3 := by
    have hU := Int.ceil_lt_add_one U
    have hL := Int.lt_floor_add_one L
    rcases le_or_gt 0 (⌈U⌉ - ⌊L⌋ - 1) with h | h
    · have h' : ((⌈U⌉ - ⌊L⌋ - 1).toNat : ℤ) = ⌈U⌉ - ⌊L⌋ - 1 := Int.toNat_of_nonneg h
      have h'' : ((⌈U⌉ - ⌊L⌋ - 1).toNat : ℝ) = ((⌈U⌉ - ⌊L⌋ - 1 : ℤ) : ℝ) := by
        exact_mod_cast h'
      rw [h'']; push_cast; rw [hUdef] at hU; rw [hLdef] at hL; linarith
    · rw [Int.toNat_of_nonpos h.le]; push_cast; positivity
  calc _ ≤ ((⌈U⌉ - ⌊L⌋ - 1).toNat : ℝ) := by exact_mod_cast hcard
    _ ≤ _ := h1

theorem range_count (P : ℕ → Prop) [DecidablePred P] {q : ℕ} {B : ℝ}
    (hblock : ∀ m, (((Finset.range q).filter (fun j => P (m + j))).card : ℝ) ≤ B) (n : ℕ) :
    (((Finset.range (q * n)).filter P).card : ℝ) ≤ n * B := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.mul_succ, Finset.card_filter, Finset.sum_range_add, ← Finset.card_filter,
      ← Finset.card_filter]
    push_cast
    have := hblock (q * n)
    linarith

/-- Uniform upper frequency of rotation visits to intervals of length `eta`. -/
theorem visits_le {ξ : ℝ} (hξ : Irrational ξ) (γ : ℝ) {η ε : ℝ} (hη : 0 ≤ η) (hε : 0 < ε) :
    ∃ N0 : ℕ, ∀ N : ℕ, N0 ≤ N → ∀ α : ℝ,
      (((Finset.range N).filter
        (fun t : ℕ => Int.fract (t * ξ + γ) ∈ Set.Ico α (α + η))).card : ℝ) ≤ (η + ε) * N := by
  obtain ⟨p, q, hQ, hq, hcop, happ⟩ := exists_good_approx hξ (⌈6 / ε⌉₊ + 1)
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have hqε : 6 / ε < q := by
    have h1 := Nat.le_ceil (6 / ε)
    have h2 : ((⌈6 / ε⌉₊ + 1 : ℕ) : ℝ) ≤ q := by exact_mod_cast hQ
    push_cast at h2; linarith
  have h3q : 3 / q < ε / 2 := by
    rw [div_lt_iff₀ hq']; rw [div_lt_iff₀ hε] at hqε; linarith
  refine ⟨⌈2 * (q * η + 3) / ε⌉₊, fun N hN α => ?_⟩
  have hblock : ∀ m : ℕ, (((Finset.range q).filter (fun j =>
      Int.fract (((m + j : ℕ) : ℝ) * ξ + γ) ∈ Set.Ico α (α + η))).card : ℝ) ≤ q * η + 3 := by
    intro m
    have h := block_count (c := m * ξ + γ) (α := α) hη hq hcop happ
    have heq : (Finset.range q).filter (fun j =>
        Int.fract (((m + j : ℕ) : ℝ) * ξ + γ) ∈ Set.Ico α (α + η)) =
        (Finset.range q).filter (fun j : ℕ =>
          Int.fract ((m * ξ + γ) + j * ξ) ∈ Set.Ico α (α + η)) := by
      apply Finset.filter_congr
      intro j _
      rw [show ((m + j : ℕ) : ℝ) * ξ + γ = (m * ξ + γ) + j * ξ by push_cast; ring]
    rw [heq]; exact h
  have hrc := range_count (fun t : ℕ => Int.fract (t * ξ + γ) ∈ Set.Ico α (α + η)) hblock
    (N / q + 1)
  have hsub : (Finset.range N).filter (fun t : ℕ => Int.fract (t * ξ + γ) ∈ Set.Ico α (α + η)) ⊆
      (Finset.range (q * (N / q + 1))).filter
        (fun t : ℕ => Int.fract (t * ξ + γ) ∈ Set.Ico α (α + η)) :=
    Finset.filter_subset_filter _ (Finset.range_mono (Nat.lt_mul_div_succ N hq).le)
  have hle := Finset.card_le_card hsub
  have hdiv : ((N / q : ℕ) : ℝ) ≤ N / q := Nat.cast_div_le
  have hN' : 2 * (q * η + 3) / ε ≤ N := le_trans (Nat.le_ceil _) (by exact_mod_cast hN)
  have hN'' : q * η + 3 ≤ ε / 2 * N := by
    rw [div_le_iff₀ hε] at hN'; linarith
  have hB : 0 ≤ (q : ℝ) * η + 3 := by positivity
  have hN0 : (0 : ℝ) ≤ N := by positivity
  calc (((Finset.range N).filter
        (fun t : ℕ => Int.fract (t * ξ + γ) ∈ Set.Ico α (α + η))).card : ℝ)
      ≤ (((N / q + 1 : ℕ) : ℝ)) * (q * η + 3) := le_trans (by exact_mod_cast hle) hrc
    _ ≤ ((N : ℝ) / q + 1) * (q * η + 3) := by
        apply mul_le_mul_of_nonneg_right _ hB; rw [Nat.cast_succ]; linarith
    _ = N * η + N * (3 / q) + (q * η + 3) := by field_simp
    _ ≤ N * η + N * (ε / 2) + ε / 2 * N := by
        have := mul_le_mul_of_nonneg_left h3q.le hN0
        linarith
    _ = (η + ε) * N := by ring

/-! ## The density-zero event set -/

/-- L4358's quotient is the floor of `z_t / 3^a_t`. -/
theorem u_floor (x0 t : ℕ) : u x0 t = ((⌊(z x0 t : ℝ) / (3 : ℝ) ^ a x0 t⌋ : ℤ) : ℝ) := by
  have hz := Nat.div_add_mod (z x0 t) (M x0 t)
  have hr := Nat.mod_lt (z x0 t) (M_pos x0 t)
  have hM : (0 : ℝ) < M x0 t := by exact_mod_cast M_pos x0 t
  have hz' : ((M x0 t : ℕ) : ℝ) * ((z x0 t / M x0 t : ℕ) : ℝ) +
      ((z x0 t % M x0 t : ℕ) : ℝ) = z x0 t := by exact_mod_cast hz
  have hr' : ((z x0 t % M x0 t : ℕ) : ℝ) < M x0 t := by exact_mod_cast hr
  have hr0 : (0 : ℝ) ≤ ((z x0 t % M x0 t : ℕ) : ℝ) := Nat.cast_nonneg _
  rw [u_eq, ← M_real]
  have hfl : ⌊(z x0 t : ℝ) / M x0 t⌋ = ((z x0 t / M x0 t : ℕ) : ℤ) := by
    rw [Int.floor_eq_iff, Int.cast_natCast]
    constructor
    · rw [le_div_iff₀ hM]; nlinarith
    · rw [div_lt_iff₀ hM]; nlinarith
  rw [hfl]; push_cast; rfl

/-- The arcs carrying late events: `[0, eta)`, `[1 - eta, 1)`, and one arc of
length `eta` below each integer level `n = i + 1` of the shadow. -/
noncomputable def arcStart (Rr η : ℝ) : ℕ → ℝ
  | 0 => 0
  | 1 => 1 - η
  | i + 2 => 1 - Real.logb 3 (((i : ℝ) + 1 + η) / Rr)

theorem one_lt_log_three : 1 < Real.log 3 := by
  rw [Real.lt_log_iff_exp_lt (by norm_num)]
  have := Real.exp_one_lt_d9
  linarith

theorem logb_one_add_lt {η n : ℝ} (hη : 0 < η) (hn : 1 ≤ n) :
    Real.logb 3 (1 + η / n) < η := by
  have hn0 : 0 < n := by linarith
  have h1 : Real.log (1 + η / n) ≤ η / n := by
    have := Real.log_le_sub_one_of_pos (x := 1 + η / n) (by positivity)
    linarith
  have h2 : η / n ≤ η := div_le_self hη.le hn
  have h3 := one_lt_log_three
  rw [Real.logb, div_lt_iff₀ (by linarith)]
  nlinarith

/-- A late event lies on one of the arcs. -/
theorem event_arc {x0 : ℕ} (hx : 1 ≤ x0) {cInf : ℝ} (hc : Tendsto (c x0) atTop (𝓝 cInf))
    {η : ℝ} (hη0 : 0 < η) {t : ℕ} (hδ : beta cInf - Q x0 t < η)
    (hg : f x0 cInf t / (3 : ℝ) ^ a x0 t < η)
    (hev : O' x0 t ≠ Obar cInf t ∨ u x0 t ≠ (ubar x0 cInf t : ℝ)) :
    ∃ i < ⌈3 * R x0 cInf⌉₊ + 2, Int.fract ((t : ℝ) * rho + -beta cInf) ∈
      Set.Ico (arcStart (R x0 cInf) η i) (arcStart (R x0 cInf) η i + η) := by
  set b := (t : ℝ) * rho - beta cInf with hb
  rw [← sub_eq_add_neg, ← hb]
  set φ := Int.fract b with hφ
  have hφ0 : 0 ≤ φ := Int.fract_nonneg b
  have hφ1 : φ < 1 := Int.fract_lt_one b
  by_cases h1 : φ < η
  · exact ⟨0, by omega, by simp only [arcStart, zero_add, Set.mem_Ico]; exact ⟨hφ0, h1⟩⟩
  by_cases h2 : 1 - η ≤ φ
  · exact ⟨1, by omega, by simp only [arcStart, Set.mem_Ico]; exact ⟨h2, by linarith⟩⟩
  push Not at h1 h2
  have hfl : b = ⌊b⌋ + φ := (Int.floor_add_fract b).symm
  have hceil : ⌈b⌉ = ⌊b⌋ + 1 :=
    Int.ceil_eq_iff.mpr ⟨by push_cast; linarith, by push_cast; linarith⟩
  have hQb := Q_le_beta hc t
  -- the clock agrees with the shadow clock
  have hclock : O' x0 t = Obar cInf t := by
    rw [O'_eq, Obar, ← hb, hceil, Int.ceil_eq_iff]
    push_cast
    constructor <;> linarith
  have hval : u x0 t ≠ (ubar x0 cInf t : ℝ) := by
    rcases hev with h | h
    · exact absurd hclock h
    · exact h
  -- the shadow value
  set Rr := R x0 cInf
  have hR := one_lt_R hc hx
  set y := ybar x0 cInf t with hy
  have hyR : y = Rr * (3 : ℝ) ^ (1 - φ) := by
    rw [hy, ybar_eq hc, Obar, ← hb, hceil]
    congr 2
    push_cast; linarith
  have hbr := ybar_bracket hc hx t
  rw [← hy] at hbr
  set g := f x0 cInf t / (3 : ℝ) ^ a x0 t
  have hg0 : 0 ≤ g := div_nonneg (f_nonneg hc t) (by positivity)
  have hzy : (z x0 t : ℝ) / (3 : ℝ) ^ a x0 t = y - g := by
    rw [shadow_identity, hclock, hy, ybar]
  rw [u_floor, hzy, ubar, ← hy] at hval
  have hfr : y - ⌊y⌋ < η := by
    by_contra hcon
    push Not at hcon
    apply hval
    congr 1
    rw [Int.floor_eq_iff]
    constructor
    · linarith
    · linarith [Int.lt_floor_add_one y]
  -- the integer level
  have hn1 : 1 ≤ ⌊y⌋ := Int.le_floor.mpr (by push_cast; linarith)
  set m := (⌊y⌋ - 1).toNat with hm
  have hmn : ((m : ℤ) : ℝ) + 1 = ((⌊y⌋ : ℤ) : ℝ) := by
    have : (m : ℤ) = ⌊y⌋ - 1 := Int.toNat_of_nonneg (by omega)
    rw [this]; push_cast; ring
  push_cast at hmn
  have hnle : ((⌊y⌋ : ℤ) : ℝ) ≤ y := Int.floor_le y
  refine ⟨m + 2, ?_, ?_⟩
  · have h3 : (m : ℝ) + 1 < ⌈3 * Rr⌉₊ := by
      have := Nat.le_ceil (3 * Rr)
      linarith
    have : m + 1 < ⌈3 * Rr⌉₊ := by exact_mod_cast h3
    omega
  · simp only [arcStart, Set.mem_Ico]
    rw [hmn]
    have hR0 : 0 < Rr := by linarith
    have hn0 : (0 : ℝ) < ⌊y⌋ := by exact_mod_cast hn1
    have hlog : 1 - φ = Real.logb 3 (y / Rr) := by
      rw [hyR, mul_div_cancel_left₀ _ hR0.ne', Real.logb_rpow (by norm_num) (by norm_num)]
    have hsplit : Real.logb 3 ((⌊y⌋ + η) / Rr) =
        Real.logb 3 (⌊y⌋ / Rr) + Real.logb 3 (1 + η / ⌊y⌋) := by
      rw [← Real.logb_mul (by positivity) (by positivity)]
      congr 1
      field_simp
    have hlt := logb_one_add_lt hη0 (by exact_mod_cast hn1 : (1 : ℝ) ≤ ⌊y⌋)
    have hA : Real.logb 3 (y / Rr) ≤ Real.logb 3 ((⌊y⌋ + η) / Rr) :=
      Real.logb_le_logb_of_le (by norm_num) (div_pos (by linarith) hR0)
        (div_le_div_of_nonneg_right (by linarith) hR0.le)
    have hB : Real.logb 3 (⌊y⌋ / Rr) ≤ Real.logb 3 (y / Rr) :=
      Real.logb_le_logb_of_le (by norm_num) (by positivity)
        (div_le_div_of_nonneg_right hnle hR0.le)
    constructor <;> linarith

theorem Q_tendsto {x0 : ℕ} {cInf : ℝ} (hc : Tendsto (c x0) atTop (𝓝 cInf)) :
    Tendsto (Q x0) atTop (𝓝 (beta cInf)) := by
  have h0 := cInf_nonneg hc
  have h := ((Real.continuousAt_log (by linarith : (1 + cInf) ≠ 0)).tendsto.comp
    (tendsto_const_nhds.add hc)).div_const (Real.log 3)
  exact h

theorem density_zero {x0 : ℕ} (hx : 1 ≤ x0) {cInf : ℝ} (hc : Tendsto (c x0) atTop (𝓝 cInf)) :
    Tendsto (fun N : ℕ =>
      (((Finset.range N).filter (fun t =>
        O' x0 t ≠ Obar cInf t ∨ u x0 t ≠ (ubar x0 cInf t : ℝ))).card : ℝ) / N)
      atTop (𝓝 0) := by
  classical
  set Rr := R x0 cInf
  set K := ⌈3 * Rr⌉₊ + 2 with hK
  have hK0 : (0 : ℝ) < K := Nat.cast_pos.mpr (by omega)
  rw [Metric.tendsto_atTop]
  intro ε hε
  set η := min (ε / (4 * K)) (1 / 4) with hηdef
  have hη0 : 0 < η := lt_min (by positivity) (by norm_num)
  have hηK : (K : ℝ) * (2 * η) ≤ ε / 2 := by
    have : η ≤ ε / (4 * K) := min_le_left _ _
    rw [le_div_iff₀ (by positivity)] at this
    nlinarith
  -- late times
  obtain ⟨T1, hT1⟩ := Metric.tendsto_atTop.mp (Q_tendsto hc) η hη0
  obtain ⟨T2, hT2⟩ := Metric.tendsto_atTop.mp (g_tendsto hc) η hη0
  set T := max T1 T2
  obtain ⟨N0, hN0⟩ := visits_le rho_irrational (-beta cInf) hη0.le hη0
  refine ⟨max N0 (⌈2 * T / ε⌉₊ + 1), fun N hN => ?_⟩
  have hNN0 : N0 ≤ N := le_trans (le_max_left _ _) hN
  have hNT : ⌈2 * T / ε⌉₊ + 1 ≤ N := le_trans (le_max_right _ _) hN
  have hNpos : (0 : ℝ) < N := by
    have : 0 < N := by omega
    exact_mod_cast this
  have hNT' : 2 * T / ε < N := by
    have h1 := Nat.le_ceil (2 * T / ε)
    have h2 : ((⌈2 * T / ε⌉₊ + 1 : ℕ) : ℝ) ≤ N := by exact_mod_cast hNT
    push_cast at h2; linarith
  set arc : ℕ → Finset ℕ := fun i => (Finset.range N).filter (fun t : ℕ =>
    Int.fract ((t : ℝ) * rho + -beta cInf) ∈
      Set.Ico (arcStart Rr η i) (arcStart Rr η i + η))
  have hsub : (Finset.range N).filter (fun t =>
        O' x0 t ≠ Obar cInf t ∨ u x0 t ≠ (ubar x0 cInf t : ℝ)) ⊆
      Finset.range T ∪ (Finset.range K).biUnion arc := by
    intro t ht
    rw [Finset.mem_filter, Finset.mem_range] at ht
    rw [Finset.mem_union, Finset.mem_range, Finset.mem_biUnion]
    by_cases htT : t < T
    · exact Or.inl htT
    · right
      push Not at htT
      have hd1 := hT1 t (le_trans (le_max_left _ _) htT)
      have hd2 := hT2 t (le_trans (le_max_right _ _) htT)
      rw [Real.dist_eq, abs_lt] at hd1 hd2
      obtain ⟨i, hi, hmem⟩ := event_arc hx hc hη0 (by linarith) (by linarith) ht.2
      exact ⟨i, Finset.mem_range.mpr hi, by
        simp only [arc, Finset.mem_filter, Finset.mem_range]; exact ⟨ht.1, hmem⟩⟩
  have hcard := (Finset.card_le_card hsub).trans ((Finset.card_union_le _ _).trans
    (add_le_add_right Finset.card_biUnion_le _))
  rw [Finset.card_range] at hcard
  have hcardR : (((Finset.range N).filter (fun t =>
        O' x0 t ≠ Obar cInf t ∨ u x0 t ≠ (ubar x0 cInf t : ℝ))).card : ℝ) ≤
      T + ∑ i ∈ Finset.range K, ((arc i).card : ℝ) := by
    exact_mod_cast hcard
  have harc : ∀ i ∈ Finset.range K, ((arc i).card : ℝ) ≤ (η + η) * N :=
    fun i _ => hN0 N hNN0 (arcStart Rr η i)
  have hsum := Finset.sum_le_sum harc
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (by positivity), div_lt_iff₀ hNpos]
  have hT : (T : ℝ) < ε / 2 * N := by
    rw [div_lt_iff₀ hε] at hNT'; linarith
  nlinarith

theorem claim : statement := by
  intro x0 hx cInf hc
  refine ⟨one_lt_R hc hx, ybar_bracket hc hx, shadow_identity x0 cInf, g_tendsto hc,
    density_zero hx hc, fun K _ t hKt s _ => window hc K t s hKt, ?_⟩
  intro K hK B hB hBK s
  exact ⟨bank_spread hc hK hBK s, bank_factor hc hK hBK hB s, bank_defect hc hK hBK hB s⟩

end Collatz.L4361
