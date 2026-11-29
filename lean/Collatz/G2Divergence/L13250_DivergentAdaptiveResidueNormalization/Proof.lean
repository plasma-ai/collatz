/-
Collatz/G2Divergence/L13250_DivergentAdaptiveResidueNormalization/Proof.lean
-- proof of claim L13250.

Wiki claim: wiki/theory/g2_divergence/L13250_divergent_adaptive_residue_normalization
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit calculus: `2 z_(t+1) = 3^eps z_t + 1 - eps`, hence the recursions
  for `E_t`, `w_t`, `c_t` (`zz_succ`, `E_succ`, `w_succ`, `cc_succ`); the
  weight bounds `1 <= w_t <= P_t` (`one_le_w`, `w_le_P`) and
  `w_t <= z_t <= z_0 w_t`.
* Archimedean levels: the floor `a_t` satisfies `3^a_t <= w_t < 3^(a_t+1)`
  (`aa_spec`) and `a_t <= O(t)`; the residue `r_t` is `z_t mod M_t`
  (`rr_eq`, by invertibility of `2^t` modulo `3^a_t`), so `u_t` is the
  integer quotient (`uu_eq`) and `1 <= u_t < 3 z_0`, `omega_t < 4`
  (`one_le_qq`, `qq_lt`, `omega_lt_four`).
* One step: the levels move by `a_(t+1) - a_t in {0, 1}` or `{-1, 0}`
  (`aa_rel`), so `e_t in {0, 1}`, `M_(t+1) 3^e_t = 3^eps M_t`, and
  `d_t M_(t+1) = 3^eps r_t + 1 - eps - 2 r_(t+1)` gives
  `-1 <= d_t <= 3` and the parity (`dd_mul`, `dd_bounds`, `dd_parity`).
* Clock and phase: `log_3 w_t = O(t) + Q_t - rho t` (`logb_w`) gives
  `O'_t = ceil(rho t - Q_t)` and `theta_t = fract(Q_t - rho t)`
  (`Op_eq`, `theta_eq`, `theta_succ`); `R_t = 1 + (z_0 - 1)/(1 + c_t)`
  is nonincreasing and converges (`RR_eq`, `RR_anti`, `RR_limit`).
* Aligned transport: the `O'_i(s)` differ by the Q-increments over at most
  `T` steps plus four ceiling errors (`spread_aux`); `Omega_s` rises by
  0 or 1 (`Omega_succ_bounds`), `3^e lambda_(i,s+1) = K_s lambda_(i,s)`
  (`lam_step`), and summing the one-step relation gives
  `2 N_(s+1) = K_s N_s + delta_s` (`transport`); the integers `A`, `B`
  are `sum gamma_i 2^(T-t_i) (P/M)_i` and the displayed form of
  `2^t u_t` (`AB_bound`, `MM_mul_FF`); an odd-next selector forces
  `v_2(N_0) = m` (`selector_val`).
* Divergence: an unbounded orbit tends to infinity by pigeonhole
  (`tendsto_orbit`); then `w_t -> infinity`, `b_t -> 0`
  (`w_tendsto`, `bb_tendsto`) and `D(T) = o(T)` (`DD_tendsto`).
* Aperiodicity: `u_t = floor(R_t 3^theta_t)` (`uu_floor`, `zM_eq`);
  Dirichlet approximation of `L rho` with a block step whose
  perturbation is below the rotation step makes `theta_t` cross every
  arc along every arithmetic progression (`cross`, `visit`), so both
  parities occur (`floor_visit`, `parity_visit`,
  `not_eventually_periodic`).
* Selectors: Kronecker's leading-Hankel argument over `F_2` (`hankel`,
  the functional `phi`, `hankel_succ_det_ne`, `hankel_cofinal`) gives
  cofinally many odd Hankel determinants (`det_cofinal`); for such `m`
  the adjugate column of the integer row matrix `lambda d` is an
  odd-next selector of order `m` (`selector_exists`).
-/
import Collatz.G2Divergence.L13250_DivergentAdaptiveResidueNormalization.Statement

open Filter Topology

namespace Collatz.L13250

section Basics

theorem eps_cases (x : ℕ → ℕ) (t : ℕ) :
    (x t % 2 = 0 ∧ eps x t = 0) ∨ (x t % 2 = 1 ∧ eps x t = 1) := by
  unfold eps
  rcases Nat.mod_two_eq_zero_or_one (x t) with h | h
  · left; exact ⟨h, h⟩
  · right; exact ⟨h, h⟩

theorem Ocount_succ (x : ℕ → ℕ) (t : ℕ) : Ocount x (t + 1) = Ocount x t + eps x t := by
  simp [Ocount, Finset.sum_range_succ]

theorem P_succ (x : ℕ → ℕ) (t : ℕ) : P x (t + 1) = 3 ^ eps x t * P x t := by
  simp [P, Ocount_succ, pow_add, mul_comm]

theorem P_pos (x : ℕ → ℕ) (t : ℕ) : 0 < P x t := by
  simp [P]

theorem zz_succ {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (2 : ℤ) * (zz x (t + 1) : ℤ) = 3 ^ eps x t * (zz x t : ℤ) + (1 - (eps x t : ℤ)) := by
  have h1 := hx t
  rcases eps_cases x t with ⟨h, he⟩ | ⟨h, he⟩
  · rw [Collatz.collatzT_of_even h] at h1
    simp only [zz, he]
    push_cast
    omega
  · rw [Collatz.collatzT_of_odd h] at h1
    simp only [zz, he]
    push_cast
    omega

theorem E_succ {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    E x (t + 1) = 3 ^ eps x t * E x t + (1 - (eps x t : ℤ)) * 2 ^ t := by
  have hz := zz_succ hx t
  unfold E
  rw [P_succ]
  push_cast
  linear_combination (2 : ℤ) ^ t * hz

theorem E_zero (x : ℕ → ℕ) : E x 0 = 0 := by
  simp [E, P, Ocount]

theorem E_nonneg {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) : 0 ≤ E x t := by
  induction t with
  | zero => simp [E_zero]
  | succ k ih =>
    rw [E_succ hx]
    rcases eps_cases x k with ⟨_, he⟩ | ⟨_, he⟩ <;> simp [he] <;> positivity

theorem w_mul (x : ℕ → ℕ) (t : ℕ) : w x t * 2 ^ t = (P x t : ℝ) + (E x t : ℝ) := by
  unfold w
  field_simp

theorem w_succ {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    w x (t + 1) = (3 ^ eps x t * w x t + (1 - (eps x t : ℝ))) / 2 := by
  have h1 := w_mul x (t + 1)
  have h2 := w_mul x t
  have hE := E_succ hx t
  have hE' : (E x (t + 1) : ℝ) = 3 ^ eps x t * (E x t : ℝ) + (1 - (eps x t : ℝ)) * 2 ^ t := by
    exact_mod_cast hE
  have hP : (P x (t + 1) : ℝ) = 3 ^ eps x t * (P x t : ℝ) := by
    rw [P_succ]; push_cast; ring
  rw [eq_div_iff (by norm_num : (2 : ℝ) ≠ 0)]
  apply mul_right_cancel₀ (pow_ne_zero t (two_ne_zero : (2 : ℝ) ≠ 0))
  rw [pow_succ] at h1
  linear_combination h1 + hP + hE' - 3 ^ eps x t * h2

end Basics

section WeightLevels

theorem one_le_w {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) : 1 ≤ w x t := by
  induction t with
  | zero => simp [w, P, Ocount, E_zero]
  | succ k ih =>
    rw [w_succ hx]
    rcases eps_cases x k with ⟨_, he⟩ | ⟨_, he⟩ <;> simp [he] <;> linarith

theorem w_le_P {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    w x t ≤ (P x t : ℝ) := by
  induction t with
  | zero => simp [w, P, Ocount, E_zero]
  | succ k ih =>
    have hP1 : (1 : ℝ) ≤ (P x k : ℝ) := by exact_mod_cast P_pos x k
    rw [w_succ hx, P_succ]
    rcases eps_cases x k with ⟨_, he⟩ | ⟨_, he⟩ <;> simp [he] <;> linarith

theorem aa_cast {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    ((aa x t : ℕ) : ℤ) = ⌊Real.logb 3 (w x t)⌋ := by
  unfold aa
  apply Int.toNat_of_nonneg
  exact Int.floor_nonneg.2 (Real.logb_nonneg (by norm_num) (one_le_w hx t))

theorem aa_spec {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (3 : ℝ) ^ aa x t ≤ w x t ∧ w x t < 3 ^ (aa x t + 1) := by
  have hw := one_le_w hx t
  have hc : ((aa x t : ℤ) : ℝ) = (⌊Real.logb 3 (w x t)⌋ : ℝ) := by rw [aa_cast hx]
  have h1 : (aa x t : ℝ) ≤ Real.logb 3 (w x t) := by
    have := Int.floor_le (Real.logb 3 (w x t))
    rw [← hc] at this
    simpa using this
  have h2 : Real.logb 3 (w x t) < aa x t + 1 := by
    have := Int.lt_floor_add_one (Real.logb 3 (w x t))
    rw [← hc] at this
    simpa using this
  constructor
  · have := (Real.le_logb_iff_rpow_le (by norm_num : (1 : ℝ) < 3) (by linarith)).1 h1
    simpa [Real.rpow_natCast] using this
  · have := (Real.logb_lt_iff_lt_rpow (by norm_num : (1 : ℝ) < 3) (by linarith)).1 h2
    rwa [show ((aa x t : ℝ) + 1) = ((aa x t + 1 : ℕ) : ℝ) by push_cast; ring,
      Real.rpow_natCast] at this

theorem aa_le_Ocount {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    aa x t ≤ Ocount x t := by
  by_contra h
  push Not at h
  have h1 := (aa_spec hx t).1
  have h2 := w_le_P hx t
  have h3 : (3 : ℝ) ^ Ocount x t < 3 ^ aa x t := pow_lt_pow_right₀ (by norm_num) h
  have : (P x t : ℝ) = 3 ^ Ocount x t := by simp [P]
  linarith

theorem MM_pos (x : ℕ → ℕ) (t : ℕ) : 0 < MM x t := by simp [MM]

theorem MM_dvd_P {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    MM x t ∣ P x t := pow_dvd_pow 3 (aa_le_Ocount hx t)

theorem rr_eq {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    rr x t = zz x t % MM x t := by
  have hdvd := MM_dvd_P hx t
  unfold rr
  have hE : ((E x t : ℤ) : ZMod (MM x t)) = 2 ^ t * (zz x t : ZMod (MM x t)) := by
    have h : E x t = 2 ^ t * (zz x t : ℤ) - (P x t : ℤ) * zz x 0 := rfl
    rw [h]
    push_cast
    have hP0 : ((P x t : ℕ) : ZMod (MM x t)) = 0 := (ZMod.natCast_eq_zero_iff _ _).2 hdvd
    rw [hP0]
    simp
  have hu : IsUnit ((2 : ZMod (MM x t)) ^ t) := by
    have h23 : Nat.Coprime 2 (MM x t) := Nat.Coprime.pow_right _ (by norm_num : Nat.Coprime 2 3)
    have hcop : Nat.Coprime (2 ^ t) (MM x t) := h23.pow_left t
    have h := (ZMod.isUnit_iff_coprime (2 ^ t) (MM x t)).2 hcop
    simpa using h
  rw [hE, mul_comm, ← mul_assoc, ZMod.inv_mul_of_unit _ hu, one_mul, ZMod.val_natCast]

theorem rr_lt {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    rr x t < MM x t := by
  rw [rr_eq hx]
  exact Nat.mod_lt _ (MM_pos x t)

/-- `q_t = floor(z_t / M_t)`, the natural-number form of `u_t`. -/
noncomputable def qq (x : ℕ → ℕ) (t : ℕ) : ℕ := zz x t / MM x t

theorem zz_split {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    zz x t = MM x t * qq x t + rr x t := by
  rw [rr_eq hx]
  exact (Nat.div_add_mod _ _).symm

theorem uu_eq {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    uu x t = (qq x t : ℤ) := by
  unfold uu
  have h := zz_split hx t
  have h' : (zz x t : ℤ) - (rr x t : ℤ) = (MM x t : ℤ) * (qq x t : ℤ) := by
    have : (zz x t : ℤ) = (MM x t : ℤ) * (qq x t : ℤ) + (rr x t : ℤ) := by exact_mod_cast h
    linarith
  rw [h']
  exact Int.mul_ediv_cancel_left _ (by exact_mod_cast (MM_pos x t).ne')

theorem uu_dvd {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (MM x t : ℤ) ∣ (zz x t : ℤ) - (rr x t : ℤ) := by
  have h := zz_split hx t
  refine ⟨(qq x t : ℤ), ?_⟩
  have : (zz x t : ℤ) = (MM x t : ℤ) * (qq x t : ℤ) + (rr x t : ℤ) := by exact_mod_cast h
  linarith

theorem zz_mul {x : ℕ → ℕ} (t : ℕ) :
    (zz x t : ℝ) * 2 ^ t = (P x t : ℝ) * (zz x 0 : ℝ) + (E x t : ℝ) := by
  have h : E x t = 2 ^ t * (zz x t : ℤ) - (P x t : ℤ) * zz x 0 := rfl
  have : (E x t : ℝ) = 2 ^ t * (zz x t : ℝ) - (P x t : ℝ) * (zz x 0 : ℝ) := by
    rw [h]; push_cast; ring
  linarith

theorem zz0_ge (x : ℕ → ℕ) : (1 : ℝ) ≤ (zz x 0 : ℝ) := by
  have : 1 ≤ zz x 0 := by simp [zz]
  exact_mod_cast this

theorem w_le_zz {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    w x t ≤ (zz x t : ℝ) := by
  have h1 := w_mul x t
  have h2 := zz_mul (x := x) t
  have hE : (0 : ℝ) ≤ (E x t : ℝ) := by exact_mod_cast E_nonneg hx t
  have hP : (0 : ℝ) ≤ (P x t : ℝ) := by positivity
  have hz := zz0_ge x
  have h2t : (0 : ℝ) < 2 ^ t := by positivity
  by_contra h
  push Not at h
  have := mul_lt_mul_of_pos_right h h2t
  nlinarith

theorem zz_le_w {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (zz x t : ℝ) ≤ (zz x 0 : ℝ) * w x t := by
  have h1 := w_mul x t
  have h2 := zz_mul (x := x) t
  have hE : (0 : ℝ) ≤ (E x t : ℝ) := by exact_mod_cast E_nonneg hx t
  have hP : (0 : ℝ) ≤ (P x t : ℝ) := by positivity
  have hz := zz0_ge x
  have h2t : (0 : ℝ) < 2 ^ t := by positivity
  have : (zz x t : ℝ) * 2 ^ t ≤ (zz x 0 : ℝ) * w x t * 2 ^ t := by
    nlinarith
  exact le_of_mul_le_mul_right this h2t

theorem MM_le_w {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (MM x t : ℝ) ≤ w x t := by
  have := (aa_spec hx t).1
  simpa [MM] using this

theorem w_lt_MM {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    w x t < 3 * (MM x t : ℝ) := by
  have := (aa_spec hx t).2
  simpa [MM, pow_succ, mul_comm] using this

theorem one_le_qq {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    1 ≤ qq x t := by
  unfold qq
  apply Nat.div_pos _ (MM_pos x t)
  have := (MM_le_w hx t).trans (w_le_zz hx t)
  exact_mod_cast this

theorem qq_lt {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    qq x t < 3 * zz x 0 := by
  unfold qq
  rw [Nat.div_lt_iff_lt_mul (MM_pos x t)]
  have h1 := zz_le_w hx t
  have h2 := w_lt_MM hx t
  have hz := zz0_ge x
  have : (zz x t : ℝ) < ((3 * zz x 0 * MM x t : ℕ) : ℝ) := by
    push_cast
    nlinarith
  exact_mod_cast this

theorem omega_lt_four {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    omega x t < 4 := by
  unfold omega
  have hM : (0 : ℝ) < (MM x t : ℝ) := by exact_mod_cast MM_pos x t
  have h2t : (0 : ℝ) < 2 ^ t := by positivity
  rw [div_lt_iff₀ (by positivity)]
  have hE : (0 : ℝ) ≤ (E x t : ℝ) := by exact_mod_cast E_nonneg hx t
  have hr : (rr x t : ℝ) < (MM x t : ℝ) := by exact_mod_cast rr_lt hx t
  have hr0 : (0 : ℝ) ≤ (rr x t : ℝ) := by positivity
  have h1 := w_mul x t
  have h3 := w_lt_MM hx t
  have habs : |(E x t : ℝ) - 2 ^ t * (rr x t : ℝ)| ≤ (E x t : ℝ) + 2 ^ t * (rr x t : ℝ) := by
    rw [abs_le]; constructor <;> nlinarith
  nlinarith

end WeightLevels

section Step

theorem aa_rel {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (eps x t = 1 ∧ aa x t ≤ aa x (t + 1) ∧ aa x (t + 1) ≤ aa x t + 1) ∨
    (eps x t = 0 ∧ aa x (t + 1) ≤ aa x t ∧ aa x t ≤ aa x (t + 1) + 1) := by
  obtain ⟨h1, h2⟩ := aa_spec hx t
  obtain ⟨h3, h4⟩ := aa_spec hx (t + 1)
  have hw := w_succ hx t
  have hA : (1 : ℝ) ≤ 3 ^ aa x t := one_le_pow₀ (by norm_num)
  have hB : (1 : ℝ) ≤ 3 ^ aa x (t + 1) := one_le_pow₀ (by norm_num)
  rcases eps_cases x t with ⟨_, he⟩ | ⟨_, he⟩
  · right
    refine ⟨he, ?_, ?_⟩
    · by_contra h
      push Not at h
      have : (3 : ℝ) ^ (aa x t + 1) ≤ 3 ^ aa x (t + 1) := pow_le_pow_right₀ (by norm_num) h
      rw [he] at hw
      simp only [pow_succ] at this h2
      simp at hw
      linarith
    · by_contra h
      push Not at h
      have : (3 : ℝ) ^ (aa x (t + 1) + 2) ≤ 3 ^ aa x t := pow_le_pow_right₀ (by norm_num) h
      rw [he] at hw
      simp only [pow_succ] at this h4
      simp at hw
      linarith
  · left
    refine ⟨he, ?_, ?_⟩
    · by_contra h
      push Not at h
      have : (3 : ℝ) ^ (aa x (t + 1) + 1) ≤ 3 ^ aa x t := pow_le_pow_right₀ (by norm_num) h
      rw [he] at hw
      simp only [pow_succ] at this h4
      simp at hw
      linarith
    · by_contra h
      push Not at h
      have : (3 : ℝ) ^ (aa x t + 2) ≤ 3 ^ aa x (t + 1) := pow_le_pow_right₀ (by norm_num) h
      rw [he] at hw
      simp only [pow_succ] at this h2
      simp at hw
      linarith

theorem ee_cases {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    ee x t = 0 ∨ ee x t = 1 := by
  unfold ee
  rcases aa_rel hx t with ⟨he, h1, h2⟩ | ⟨he, h1, h2⟩ <;> rw [he] <;> omega

theorem MM_step {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (MM x (t + 1) : ℤ) * 3 ^ (ee x t).toNat = 3 ^ eps x t * (MM x t : ℤ) := by
  unfold MM
  push_cast
  rw [← pow_add, ← pow_add]
  congr 1
  have h := ee_cases hx t
  have hd : ee x t = (eps x t : ℤ) + (aa x t : ℤ) - (aa x (t + 1) : ℤ) := rfl
  omega

theorem dd_mul {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    dd x t * (MM x (t + 1) : ℤ) =
      3 ^ eps x t * (rr x t : ℤ) + (1 - (eps x t : ℤ)) - 2 * (rr x (t + 1) : ℤ) := by
  have hz' : (zz x (t + 1) : ℤ) = (MM x (t + 1) : ℤ) * (qq x (t + 1) : ℤ) + (rr x (t + 1) : ℤ) := by
    exact_mod_cast zz_split hx (t + 1)
  have hz : (zz x t : ℤ) = (MM x t : ℤ) * (qq x t : ℤ) + (rr x t : ℤ) := by
    exact_mod_cast zz_split hx t
  have hs := zz_succ hx t
  have hM := MM_step hx t
  unfold dd
  rw [uu_eq hx, uu_eq hx]
  linear_combination (-2) * hz' + hs + 3 ^ eps x t * hz - (qq x t : ℤ) * hM

theorem dd_bounds {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    -1 ≤ dd x t ∧ dd x t ≤ 3 := by
  have h := dd_mul hx t
  have hM' : (0 : ℤ) < (MM x (t + 1) : ℤ) := by exact_mod_cast MM_pos x (t + 1)
  have hr : (rr x t : ℤ) < (MM x t : ℤ) := by exact_mod_cast rr_lt hx t
  have hr' : (rr x (t + 1) : ℤ) < (MM x (t + 1) : ℤ) := by exact_mod_cast rr_lt hx (t + 1)
  have hr0 : (0 : ℤ) ≤ (rr x t : ℤ) := by positivity
  have hr0' : (0 : ℤ) ≤ (rr x (t + 1) : ℤ) := by positivity
  have hM := MM_step hx t
  have he := ee_cases hx t
  constructor
  · by_contra hc
    push Not at hc
    have : dd x t ≤ -2 := by omega
    rcases eps_cases x t with ⟨_, hε⟩ | ⟨_, hε⟩ <;> rw [hε] at h <;> push_cast at h <;> nlinarith
  · by_contra hc
    push Not at hc
    have h4 : 4 ≤ dd x t := by omega
    have h3 : (3 : ℤ) ^ (ee x t).toNat ≤ 3 := by
      rcases he with he | he <;> rw [he] <;> norm_num
    rcases eps_cases x t with ⟨_, hε⟩ | ⟨_, hε⟩ <;> rw [hε] at h hM <;> push_cast at h hM <;>
      nlinarith

theorem dd_parity {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    dd x t % 2 = uu x t % 2 := by
  unfold dd
  rcases ee_cases hx t with he | he <;> rw [he] <;> simp <;> omega

end Step

section Clock

theorem P_real_pos (x : ℕ → ℕ) (t : ℕ) : (0 : ℝ) < (P x t : ℝ) := by
  exact_mod_cast P_pos x t

theorem w_pos {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) : 0 < w x t :=
  lt_of_lt_of_le one_pos (one_le_w hx t)

theorem cc_nonneg {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) : 0 ≤ cc x t := by
  unfold cc
  have : (0 : ℝ) ≤ (E x t : ℝ) := by exact_mod_cast E_nonneg hx t
  have := P_real_pos x t
  positivity

theorem cc_succ {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    cc x (t + 1) = cc x t + (1 - (eps x t : ℝ)) * 2 ^ t / (P x t : ℝ) := by
  have hE : (E x (t + 1) : ℝ) = 3 ^ eps x t * (E x t : ℝ) + (1 - (eps x t : ℝ)) * 2 ^ t := by
    exact_mod_cast E_succ hx t
  have hP : (P x (t + 1) : ℝ) = 3 ^ eps x t * (P x t : ℝ) := by
    rw [P_succ]; push_cast; ring
  have hp := P_real_pos x t
  unfold cc
  rw [hE, hP]
  rcases eps_cases x t with ⟨_, he⟩ | ⟨_, he⟩ <;> rw [he] <;> field_simp <;> norm_num

theorem cc_mono {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) : Monotone (cc x) := by
  apply monotone_nat_of_le_succ
  intro t
  rw [cc_succ hx]
  have hp := P_real_pos x t
  rcases eps_cases x t with ⟨_, he⟩ | ⟨_, he⟩ <;> rw [he] <;> norm_num <;> positivity

theorem onec_w {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    1 + cc x t = w x t * 2 ^ t / (P x t : ℝ) := by
  have hp := P_real_pos x t
  rw [w_mul]
  unfold cc
  field_simp

theorem logb_w {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    Real.logb 3 (w x t) = Ocount x t + QQ x t - rho * t := by
  have hp := P_real_pos x t
  have hw := w_pos hx t
  have hc : 0 < 1 + cc x t := by linarith [cc_nonneg hx t]
  have h1 : w x t = 3 ^ Ocount x t * (1 + cc x t) / 2 ^ t := by
    rw [onec_w hx]
    have : (P x t : ℝ) = 3 ^ Ocount x t := by simp [P]
    rw [← this]
    field_simp
  rw [h1, Real.logb_div (by positivity) (by positivity), Real.logb_mul (by positivity) hc.ne',
    Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  unfold QQ rho
  ring

theorem aa_eq {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (aa x t : ℤ) = (Ocount x t : ℤ) + ⌊QQ x t - rho * t⌋ := by
  rw [aa_cast hx, logb_w hx, show (Ocount x t : ℝ) + QQ x t - rho * t
    = (QQ x t - rho * t) + (Ocount x t : ℕ) by ring, Int.floor_add_natCast]
  ring

theorem Op_eq {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    Op x t = ⌈rho * t - QQ x t⌉ := by
  unfold Op
  rw [aa_eq hx, show rho * t - QQ x t = -(QQ x t - rho * t) by ring, Int.ceil_neg]
  ring

theorem QQ_mono {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) : Monotone (QQ x) := by
  intro s t hst
  unfold QQ
  have h1 := cc_nonneg hx s
  exact Real.logb_le_logb_of_le (by norm_num) (by linarith) (by linarith [cc_mono hx hst])

theorem bb_nonneg {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) : 0 ≤ bb x t := by
  unfold bb
  linarith [QQ_mono hx (Nat.le_succ t)]

theorem theta_eq {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    theta x t = Int.fract (QQ x t - rho * t) := by
  unfold theta
  have h : ((aa x t : ℕ) : ℝ) = (Ocount x t : ℝ) + (⌊QQ x t - rho * t⌋ : ℝ) := by
    have := aa_eq hx t
    exact_mod_cast this
  rw [logb_w hx, h, Int.fract]
  ring

theorem theta_succ {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    theta x (t + 1) = Int.fract (theta x t - rho + bb x t) := by
  rw [theta_eq hx, theta_eq hx]
  unfold bb
  have h1 : Int.fract (QQ x t - rho * t) - rho + (QQ x (t + 1) - QQ x t) =
      (QQ x (t + 1) - rho * ((t + 1 : ℕ) : ℝ)) - (⌊QQ x t - rho * t⌋ : ℤ) := by
    rw [Int.fract]; push_cast; ring
  rw [h1, Int.fract_sub_intCast]

end Clock

section Clock2

theorem RR_eq {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    RR x t = 1 + ((zz x 0 : ℝ) - 1) / (1 + cc x t) := by
  have hp := P_real_pos x t
  have hw := w_pos hx t
  have hE : (0 : ℝ) ≤ (E x t : ℝ) := by exact_mod_cast E_nonneg hx t
  have h1 := w_mul x t
  have h2 := zz_mul (x := x) t
  have h2t : (0 : ℝ) < 2 ^ t := by positivity
  have hz : (zz x t : ℝ) = ((P x t : ℝ) * (zz x 0 : ℝ) + (E x t : ℝ)) / 2 ^ t := by
    rw [eq_div_iff h2t.ne']; exact h2
  have hw' : w x t = ((P x t : ℝ) + (E x t : ℝ)) / 2 ^ t := by
    rw [eq_div_iff h2t.ne']; exact h1
  have hPE : (P x t : ℝ) + (E x t : ℝ) ≠ 0 := by positivity
  unfold RR cc
  rw [hz, hw']
  field_simp
  ring

theorem RR_anti {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) : Antitone (RR x) := by
  apply antitone_nat_of_succ_le
  intro t
  rw [RR_eq hx, RR_eq hx]
  have hc := cc_nonneg hx t
  have hm := cc_mono hx (Nat.le_succ t)
  have hz := zz0_ge x
  have : ((zz x 0 : ℝ) - 1) / (1 + cc x (t + 1)) ≤ ((zz x 0 : ℝ) - 1) / (1 + cc x t) :=
    div_le_div_of_nonneg_left (by linarith) (by linarith) (by linarith)
  linarith

theorem RR_bounds {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    1 ≤ RR x t ∧ RR x t ≤ (zz x 0 : ℝ) := by
  rw [RR_eq hx]
  have hc := cc_nonneg hx t
  have hz := zz0_ge x
  constructor
  · have : 0 ≤ ((zz x 0 : ℝ) - 1) / (1 + cc x t) := div_nonneg (by linarith) (by linarith)
    linarith
  · have : ((zz x 0 : ℝ) - 1) / (1 + cc x t) ≤ ((zz x 0 : ℝ) - 1) / 1 :=
      div_le_div_of_nonneg_left (by linarith) (by norm_num) (by linarith)
    linarith

theorem RR_limit {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) :
    ∃ R : ℝ, 1 ≤ R ∧ R ≤ (zz x 0 : ℝ) ∧ Tendsto (RR x) atTop (𝓝 R) := by
  have hb : BddBelow (Set.range (RR x)) := ⟨1, by rintro _ ⟨t, rfl⟩; exact (RR_bounds hx t).1⟩
  refine ⟨⨅ t, RR x t, le_ciInf fun t => (RR_bounds hx t).1, ?_, tendsto_atTop_ciInf (RR_anti hx) hb⟩
  exact (ciInf_le hb 0).trans (RR_bounds hx 0).2

theorem onec_succ_le {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    1 + cc x (t + 1) ≤ (1 + cc x t) * (1 + 1 / w x t) := by
  have hp := P_real_pos x t
  have hw := w_pos hx t
  have h2t : (0 : ℝ) < 2 ^ t := by positivity
  have h1 : (1 + cc x t) * (1 / w x t) = 2 ^ t / (P x t : ℝ) := by
    rw [onec_w hx]
    field_simp
  have h2 := cc_succ hx t
  have h3 : (1 - (eps x t : ℝ)) * 2 ^ t / (P x t : ℝ) ≤ 2 ^ t / (P x t : ℝ) := by
    rw [div_le_div_iff_of_pos_right hp]
    rcases eps_cases x t with ⟨_, he⟩ | ⟨_, he⟩ <;> rw [he] <;> norm_num <;> positivity
  nlinarith

theorem bb_le_log {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    bb x t ≤ Real.logb 3 (1 + 1 / w x t) := by
  have hw := w_pos hx t
  have hc : 0 < 1 + cc x t := by linarith [cc_nonneg hx t]
  have hc' : 0 < 1 + cc x (t + 1) := by linarith [cc_nonneg hx (t + 1)]
  have h := onec_succ_le hx t
  have hl := Real.logb_le_logb_of_le (b := 3) (by norm_num) hc' h
  rw [Real.logb_mul hc.ne' (by positivity)] at hl
  unfold bb QQ
  linarith

theorem bb_le_rho {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    bb x t ≤ rho := by
  refine (bb_le_log hx t).trans ?_
  have hw := one_le_w hx t
  unfold rho
  apply Real.logb_le_logb_of_le (by norm_num) (by positivity)
  have : 1 / w x t ≤ 1 := by rw [div_le_one (by linarith)]; exact hw
  linarith

theorem QQ_diff_le {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (v T : ℕ) :
    QQ x (v + T) - QQ x v ≤ rho * T := by
  induction T with
  | zero => simp
  | succ k ih =>
    have := bb_le_rho hx (v + k)
    unfold bb at this
    have e : v + (k + 1) = v + k + 1 := rfl
    rw [e]
    push_cast
    linarith

theorem QQ_diff_bdd {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (T : ℕ) :
    BddAbove (Set.range fun v : ℕ => QQ x (v + T) - QQ x v) :=
  ⟨rho * T, by rintro _ ⟨v, rfl⟩; exact QQ_diff_le hx v T⟩

theorem clock {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) : Clock x :=
  ⟨fun t => ⟨Op_eq hx t, bb_nonneg hx t, theta_succ hx t⟩, QQ_diff_bdd hx, RR_anti hx,
    RR_limit hx⟩

theorem normalization {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) : Normalization x := by
  intro t
  refine ⟨?_, aa_le_Ocount hx t, uu_dvd hx t, ?_, ?_, omega_lt_four hx t, ee_cases hx t,
    dd_bounds hx t, dd_parity hx t⟩
  · exact Int.floor_nonneg.2 (Real.logb_nonneg (by norm_num) (one_le_w hx t))
  · rw [uu_eq hx]; exact_mod_cast one_le_qq hx t
  · rw [uu_eq hx]; exact_mod_cast qq_lt hx t

end Clock2

section Aligned1

theorem Op_succ (x : ℕ → ℕ) (t : ℕ) : Op x (t + 1) = Op x t + ee x t := by
  unfold Op ee
  rw [Ocount_succ]
  push_cast
  ring

/-- The fractional correction in `O'_t = rho t - Q_t + frp_t`. -/
noncomputable def frp (x : ℕ → ℕ) (t : ℕ) : ℝ := (Op x t : ℝ) - (rho * t - QQ x t)

theorem frp_bounds {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    0 ≤ frp x t ∧ frp x t < 1 := by
  unfold frp
  rw [Op_eq hx]
  have h1 := Int.le_ceil (rho * t - QQ x t)
  have h2 := Int.ceil_lt_add_one (rho * t - QQ x t)
  constructor <;> linarith

theorem Qdiff_bound {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (T v k : ℕ) (hk : k ≤ T) :
    0 ≤ QQ x (v + k) - QQ x v ∧ QQ x (v + k) - QQ x v ≤ DD x T := by
  constructor
  · linarith [QQ_mono hx (Nat.le_add_right v k)]
  · have h1 : QQ x (v + k) ≤ QQ x (v + T) := QQ_mono hx (by omega)
    have h2 : QQ x (v + T) - QQ x v ≤ DD x T :=
      le_ciSup (f := fun v : ℕ => QQ x (v + T) - QQ x v) (QQ_diff_bdd hx T) v
    linarith

theorem DD_nonneg {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (T : ℕ) : 0 ≤ DD x T := by
  have := Qdiff_bound hx T 0 T le_rfl
  linarith [this.1, this.2]

theorem Op_diff_real {x : ℕ → ℕ} (t s : ℕ) :
    (((Op x (t + s) - Op x t : ℤ)) : ℝ) =
      rho * s - (QQ x (t + s) - QQ x t) + (frp x (t + s) - frp x t) := by
  unfold frp
  push_cast
  ring

theorem spread_aux {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (a b s T : ℕ)
    (hab : a ≤ b) (hbT : b ≤ T) :
    |(((Op x (b + s) - Op x b : ℤ)) : ℝ) - (((Op x (a + s) - Op x a : ℤ)) : ℝ)| ≤ DD x T + 2 := by
  rw [Op_diff_real, Op_diff_real]
  have e : b + s = (a + s) + (b - a) := by omega
  have e2 : b = a + (b - a) := by omega
  have h1 := Qdiff_bound hx T (a + s) (b - a) (by omega)
  have h2 := Qdiff_bound hx T a (b - a) (by omega)
  rw [← e] at h1
  rw [← e2] at h2
  have f1 := frp_bounds hx (b + s)
  have f2 := frp_bounds hx b
  have f3 := frp_bounds hx (a + s)
  have f4 := frp_bounds hx a
  rw [abs_le]
  constructor <;> linarith [h1.1, h1.2, h2.1, h2.2, f1.1, f1.2, f2.1, f2.2, f3.1, f3.2, f4.1, f4.2]

variable {n : ℕ} (x : ℕ → ℕ) (t : Fin (n + 1) → ℕ)

theorem Oi_le_Omega (i : Fin (n + 1)) (s : ℕ) : Oi x t i s ≤ Omega x t s :=
  Finset.le_sup' (fun i => Oi x t i s) (Finset.mem_univ i)

theorem Omega_attained (s : ℕ) : ∃ i, Omega x t s = Oi x t i s := by
  obtain ⟨i, _, hi⟩ := Finset.exists_mem_eq_sup' (Finset.univ_nonempty (α := Fin (n + 1)))
    (fun i => Oi x t i s)
  exact ⟨i, hi⟩

theorem Omega_le (s : ℕ) (c : ℤ) (h : ∀ i, Oi x t i s ≤ c) : Omega x t s ≤ c :=
  Finset.sup'_le _ _ fun i _ => h i

theorem Oi_zero (i : Fin (n + 1)) : Oi x t i 0 = 0 := by simp [Oi]

theorem Omega_zero : Omega x t 0 = 0 := by
  obtain ⟨i, hi⟩ := Omega_attained x t 0
  rw [hi, Oi_zero]

theorem Oi_succ (i : Fin (n + 1)) (s : ℕ) :
    Oi x t i (s + 1) = Oi x t i s + ee x (t i + s) := by
  unfold Oi
  have : t i + (s + 1) = (t i + s) + 1 := rfl
  rw [this, Op_succ]
  ring

variable {x}

theorem Omega_succ_bounds (hx : ∀ t, x (t + 1) = collatzT (x t)) (s : ℕ) :
    Omega x t s ≤ Omega x t (s + 1) ∧ Omega x t (s + 1) ≤ Omega x t s + 1 := by
  constructor
  · obtain ⟨i, hi⟩ := Omega_attained x t s
    have h1 := Oi_le_Omega x t i (s + 1)
    have h2 := Oi_succ x t i s
    have h3 := ee_cases hx (t i + s)
    omega
  · apply Omega_le
    intro i
    have h1 := Oi_le_Omega x t i s
    have h2 := Oi_succ x t i s
    have h3 := ee_cases hx (t i + s)
    omega

theorem KK_cases (hx : ∀ t, x (t + 1) = collatzT (x t)) (s : ℕ) :
    KK x t s = 1 ∨ KK x t s = 3 := by
  have h := Omega_succ_bounds t hx s
  unfold KK
  have : Omega x t (s + 1) - Omega x t s = 0 ∨ Omega x t (s + 1) - Omega x t s = 1 := by omega
  rcases this with h0 | h0 <;> rw [h0] <;> simp

theorem lam_step (hx : ∀ t, x (t + 1) = collatzT (x t)) (i : Fin (n + 1)) (s : ℕ) :
    (3 : ℤ) ^ (ee x (t i + s)).toNat * lam x t i (s + 1) = KK x t s * lam x t i s := by
  unfold lam KK
  rw [← pow_add, ← pow_add]
  congr 1
  have h1 := Oi_le_Omega x t i s
  have h2 := Oi_le_Omega x t i (s + 1)
  have h3 := Oi_succ x t i s
  have h4 := ee_cases hx (t i + s)
  have h5 := Omega_succ_bounds t hx s
  omega

theorem Omega_lt (hx : ∀ t, x (t + 1) = collatzT (x t)) (s : ℕ) :
    ((Omega x t s : ℤ) : ℝ) < rho * s + 1 := by
  obtain ⟨i, hi⟩ := Omega_attained x t s
  rw [hi]
  unfold Oi
  rw [show t i + s = t i + s from rfl, Op_diff_real]
  have h1 := Qdiff_bound hx 0 (t i) 0 le_rfl
  have h2 := QQ_mono hx (Nat.le_add_right (t i) s)
  have f1 := frp_bounds hx (t i + s)
  have f2 := frp_bounds hx (t i)
  linarith [f1.1, f1.2, f2.1, f2.2]

end Aligned1

section Aligned2

variable {n : ℕ} {x : ℕ → ℕ} (t : Fin (n + 1) → ℕ)

theorem transport (hx : ∀ t, x (t + 1) = collatzT (x t)) (γ : Fin (n + 1) → ℤ) (μ : ℤ) (s : ℕ) :
    2 * NN x t γ μ (s + 1) = KK x t s * NN x t γ μ s + delta x t γ μ s := by
  have key : ∀ i, 2 * (γ i * lam x t i (s + 1) * uu x (t i + (s + 1))) =
      KK x t s * (γ i * lam x t i s * uu x (t i + s)) +
        γ i * lam x t i (s + 1) * dd x (t i + s) := by
    intro i
    have h1 : 2 * uu x (t i + s + 1) =
        3 ^ (ee x (t i + s)).toNat * uu x (t i + s) + dd x (t i + s) := by
      unfold dd; ring
    have h2 := lam_step t hx i s
    have e : t i + (s + 1) = t i + s + 1 := rfl
    rw [e]
    linear_combination (γ i * lam x t i (s + 1)) * h1 + (γ i * uu x (t i + s)) * h2
  simp only [NN, delta, mul_add, Finset.mul_sum]
  rw [Finset.sum_congr rfl (fun i _ => key i), Finset.sum_add_distrib]
  ring

/-- `P_t / M_t`, an integer. -/
noncomputable def pm (x : ℕ → ℕ) (t : ℕ) : ℕ := 3 ^ (Ocount x t - aa x t)

theorem P_eq_MM_pm (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    P x t = MM x t * pm x t := by
  unfold P MM pm
  rw [← pow_add]
  congr 1
  have := aa_le_Ocount hx t
  omega

/-- `F_t = (E_t - 2^t r_t) / M_t`, an integer. -/
noncomputable def FF (x : ℕ → ℕ) (t : ℕ) : ℤ :=
  2 ^ t * (qq x t : ℤ) - (pm x t : ℤ) * (zz x 0 : ℤ)

theorem MM_mul_FF (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (MM x t : ℤ) * FF x t = E x t - 2 ^ t * (rr x t : ℤ) := by
  have h1 : (zz x t : ℤ) = (MM x t : ℤ) * (qq x t : ℤ) + (rr x t : ℤ) := by
    exact_mod_cast zz_split hx t
  have h2 : (P x t : ℤ) = (MM x t : ℤ) * (pm x t : ℤ) := by exact_mod_cast P_eq_MM_pm hx t
  have h3 : E x t = 2 ^ t * (zz x t : ℤ) - (P x t : ℤ) * zz x 0 := rfl
  unfold FF
  rw [h3, h2, h1]
  ring

theorem pm_add_abs_FF (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (pm x t : ℝ) + |(FF x t : ℝ)| = omega x t * 2 ^ t := by
  have hM : (0 : ℝ) < (MM x t : ℝ) := by exact_mod_cast MM_pos x t
  have h1 : (MM x t : ℝ) * (FF x t : ℝ) = (E x t : ℝ) - 2 ^ t * (rr x t : ℝ) := by
    exact_mod_cast MM_mul_FF hx t
  have h2 : (P x t : ℝ) = (MM x t : ℝ) * (pm x t : ℝ) := by exact_mod_cast P_eq_MM_pm hx t
  unfold omega
  rw [← h1, abs_mul, abs_of_pos hM, h2]
  have h2t : (0 : ℝ) < 2 ^ t := by positivity
  field_simp

theorem NN_zero (hx : ∀ t, x (t + 1) = collatzT (x t)) (γ : Fin (n + 1) → ℤ) (μ : ℤ) :
    NN x t γ μ 0 = ∑ i, γ i * (qq x (t i) : ℤ) + μ := by
  unfold NN lam
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  rw [Omega_zero, Oi_zero, uu_eq hx]
  simp

theorem AB_bound (hx : ∀ t, x (t + 1) = collatzT (x t)) (γ : Fin (n + 1) → ℤ) (μ : ℤ) (T : ℕ)
    (hT : ∀ i, t i ≤ T) :
    ∃ A : ℤ, (A : ℝ) = ∑ i, (γ i : ℝ) * (2 ^ (T - t i) * (P x (t i) : ℝ) / (MM x (t i) : ℝ)) ∧
      |(A : ℝ)| + |((2 ^ T * NN x t γ μ 0 - A * (zz x 0 : ℤ) : ℤ) : ℝ)|
        ≤ 2 ^ T * Wt x t γ μ := by
  set A : ℤ := ∑ i, γ i * (2 ^ (T - t i) * (pm x (t i) : ℤ)) with hA
  have hAr : (A : ℝ) = ∑ i, (γ i : ℝ) * (2 ^ (T - t i) * (pm x (t i) : ℝ)) := by
    rw [hA]; push_cast; rfl
  have per : ∀ i, 2 ^ T * (γ i * (qq x (t i) : ℤ)) -
      γ i * (2 ^ (T - t i) * (pm x (t i) : ℤ)) * (zz x 0 : ℤ) =
      γ i * (2 ^ (T - t i) * FF x (t i)) := by
    intro i
    have e : (2 : ℤ) ^ T = 2 ^ (T - t i) * 2 ^ t i := (pow_sub_mul_pow 2 (hT i)).symm
    unfold FF
    rw [e]
    ring
  have hB : (2 ^ T * NN x t γ μ 0 - A * (zz x 0 : ℤ) : ℤ) =
      ∑ i, γ i * (2 ^ (T - t i) * FF x (t i)) + 2 ^ T * μ := by
    have hs : ∑ i, (2 ^ T * (γ i * (qq x (t i) : ℤ)) -
        γ i * (2 ^ (T - t i) * (pm x (t i) : ℤ)) * (zz x 0 : ℤ)) =
        ∑ i, γ i * (2 ^ (T - t i) * FF x (t i)) := Finset.sum_congr rfl (fun i _ => per i)
    rw [Finset.sum_sub_distrib] at hs
    rw [NN_zero t hx, mul_add, Finset.mul_sum, hA, Finset.sum_mul]
    linarith
  have hBr : (((2 ^ T * NN x t γ μ 0 - A * (zz x 0 : ℤ) : ℤ)) : ℝ) =
      ∑ i, (γ i : ℝ) * (2 ^ (T - t i) * (FF x (t i) : ℝ)) + 2 ^ T * (μ : ℝ) := by
    rw [hB]; push_cast; rfl
  refine ⟨A, ?_, ?_⟩
  · rw [hAr]
    apply Finset.sum_congr rfl
    intro i _
    have hM : (0 : ℝ) < (MM x (t i) : ℝ) := by exact_mod_cast MM_pos x (t i)
    have h2 : (P x (t i) : ℝ) = (MM x (t i) : ℝ) * (pm x (t i) : ℝ) := by
      exact_mod_cast P_eq_MM_pm hx (t i)
    rw [h2]
    field_simp
  · rw [hBr, hAr]
    have h1 : |∑ i, (γ i : ℝ) * (2 ^ (T - t i) * (pm x (t i) : ℝ))| ≤
        ∑ i, |(γ i : ℝ)| * (2 ^ (T - t i) * (pm x (t i) : ℝ)) := by
      refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
      apply Finset.sum_congr rfl
      intro i _
      rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ 2 ^ (T - t i)),
        abs_of_nonneg (by positivity : (0 : ℝ) ≤ (pm x (t i) : ℝ))]
    have h2 : |∑ i, (γ i : ℝ) * (2 ^ (T - t i) * (FF x (t i) : ℝ)) + 2 ^ T * (μ : ℝ)| ≤
        ∑ i, |(γ i : ℝ)| * (2 ^ (T - t i) * |(FF x (t i) : ℝ)|) + 2 ^ T * |(μ : ℝ)| := by
      refine (abs_add_le _ _).trans (add_le_add ?_ (le_of_eq ?_))
      · refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
        apply Finset.sum_congr rfl
        intro i _
        rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ 2 ^ (T - t i))]
      · rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ 2 ^ T)]
    have h3 : ∑ i, |(γ i : ℝ)| * (2 ^ (T - t i) * (pm x (t i) : ℝ)) +
        (∑ i, |(γ i : ℝ)| * (2 ^ (T - t i) * |(FF x (t i) : ℝ)|) + 2 ^ T * |(μ : ℝ)|) =
        2 ^ T * Wt x t γ μ := by
      unfold Wt
      rw [mul_add, Finset.mul_sum, ← add_assoc, ← Finset.sum_add_distrib]
      congr 1
      apply Finset.sum_congr rfl
      intro i _
      have e : (2 : ℝ) ^ T = 2 ^ (T - t i) * 2 ^ t i := (pow_sub_mul_pow 2 (hT i)).symm
      have := pm_add_abs_FF hx (t i)
      rw [e]
      have : (pm x (t i) : ℝ) = omega x (t i) * 2 ^ t i - |(FF x (t i) : ℝ)| := by linarith
      rw [this]
      ring
    linarith

end Aligned2

section Selector

variable {n : ℕ} {x : ℕ → ℕ} (t : Fin (n + 1) → ℕ)

theorem pv_two_pow_mul (m : ℕ) (N : ℤ) (hN : Odd N) : padicValInt 2 (2 ^ m * N) = m := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hN0 : N ≠ 0 := by rintro rfl; simp at hN
  have hnd : ¬ (2 : ℤ) ∣ N := by
    rw [← even_iff_two_dvd]; exact Int.not_even_iff_odd.2 hN
  have h0 : padicValInt 2 N = 0 := padicValInt.eq_zero_of_not_dvd (by exact_mod_cast hnd)
  rw [padicValInt.mul (by positivity) hN0, h0, add_zero]
  unfold padicValInt
  rw [Int.natAbs_pow]
  simpa using padicValNat.prime_pow (p := 2) m

theorem selector_val (hx : ∀ t, x (t + 1) = collatzT (x t)) (γ : Fin (n + 1) → ℤ) (μ : ℤ)
    (m : ℕ) (h : IsOddNextSelector x t γ μ m) :
    NN x t γ μ 0 ≠ 0 ∧ padicValInt 2 (NN x t γ μ 0) = m := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  obtain ⟨h0, hodd⟩ := h
  have hPi_odd : ∀ s, Odd (∏ r ∈ Finset.range s, KK x t r) := by
    intro s
    induction s with
    | zero => simp
    | succ k ih =>
      rw [Finset.prod_range_succ]
      refine ih.mul ?_
      rcases KK_cases t hx k with h | h <;> rw [h] <;> decide
  have hrel : ∀ s ≤ m, 2 ^ s * NN x t γ μ s = (∏ r ∈ Finset.range s, KK x t r) * NN x t γ μ 0 := by
    intro s
    induction s with
    | zero => intro _; simp
    | succ k ih =>
      intro hk
      have h1 := transport t hx γ μ k
      rw [h0 k (by omega), add_zero] at h1
      have ih' := ih (by omega)
      rw [Finset.prod_range_succ]
      calc 2 ^ (k + 1) * NN x t γ μ (k + 1) = 2 ^ k * (2 * NN x t γ μ (k + 1)) := by ring
        _ = 2 ^ k * (KK x t k * NN x t γ μ k) := by rw [h1]
        _ = KK x t k * (2 ^ k * NN x t γ μ k) := by ring
        _ = _ := by rw [ih']; ring
  have key := hrel m le_rfl
  have hNm : Odd (NN x t γ μ m) := by
    have h1 := transport t hx γ μ m
    rw [Int.odd_iff] at hodd ⊢
    rcases KK_cases t hx m with hK | hK <;> rw [hK] at h1 <;> omega
  have hNm0 : NN x t γ μ m ≠ 0 := by rintro h; rw [h] at hNm; simp at hNm
  have hPi0 : (∏ r ∈ Finset.range m, KK x t r) ≠ 0 := by
    rintro h; have := hPi_odd m; rw [h] at this; simp at this
  have hN0 : NN x t γ μ 0 ≠ 0 := by
    intro h
    rw [h, mul_zero] at key
    exact mul_ne_zero (pow_ne_zero _ (by norm_num)) hNm0 key
  refine ⟨hN0, ?_⟩
  have e := pv_two_pow_mul m _ hNm
  rw [key, padicValInt.mul hPi0 hN0] at e
  have hnd : ¬ (2 : ℤ) ∣ (∏ r ∈ Finset.range m, KK x t r) := by
    rw [← even_iff_two_dvd]; exact Int.not_even_iff_odd.2 (hPi_odd m)
  rw [padicValInt.eq_zero_of_not_dvd (by exact_mod_cast hnd), zero_add] at e
  exact e

theorem aligned (hx : ∀ t, x (t + 1) = collatzT (x t)) (T : ℕ) (hT : ∀ i, t i ≤ T) :
    Aligned x T n t := by
  refine ⟨?_, fun s => Omega_lt t hx s, fun γ μ => ⟨KK_cases t hx, transport t hx γ μ, ?_⟩⟩
  · intro s i j
    rcases le_total (t i) (t j) with h | h
    · rw [abs_sub_comm]
      exact spread_aux hx (t i) (t j) s T h (hT j)
    · exact spread_aux hx (t j) (t i) s T h (hT i)
  · obtain ⟨A, hA1, hA2⟩ := AB_bound t hx γ μ T hT
    refine ⟨A, hA1, hA2, fun m hm => ?_⟩
    obtain ⟨h1, h2⟩ := selector_val t hx γ μ m hm
    refine ⟨h1, h2, ?_⟩
    have : A * (zz x 0 : ℤ) + (2 ^ T * NN x t γ μ 0 - A * (zz x 0 : ℤ)) = 2 ^ T * NN x t γ μ 0 := by
      ring
    rw [this]
    exact mul_ne_zero (pow_ne_zero _ (by norm_num)) h1

end Selector

section Divergence1

theorem tendsto_orbit {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t))
    (hu : ∀ B : ℕ, ∃ t : ℕ, B < x t) : Tendsto x atTop atTop := by
  rw [tendsto_atTop_atTop]
  intro b
  by_contra h
  push Not at h
  have hinf : {t : ℕ | x t < b}.Infinite := by
    apply Set.infinite_of_forall_exists_gt
    intro a
    obtain ⟨c, hc, hcb⟩ := h (a + 1)
    exact ⟨c, hcb, by omega⟩
  obtain ⟨s, hs, t, ht, hne, hxx⟩ := hinf.exists_ne_map_eq_of_mapsTo
    (f := x) (t := Set.Iio b) (fun n hn => hn) (Set.finite_Iio b)
  -- order the two repeated times
  obtain ⟨s, t, hst, hxx⟩ : ∃ s t : ℕ, s < t ∧ x s = x t := by
    rcases lt_or_gt_of_ne hne with h1 | h1
    · exact ⟨s, t, h1, hxx⟩
    · exact ⟨t, s, h1, hxx.symm⟩
  set p := t - s with hp
  have hper : ∀ n, s ≤ n → x (n + p) = x n := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base =>
      have : s + p = t := by omega
      rw [this, hxx]
    | succ k hk ih =>
      have e : k + 1 + p = (k + p) + 1 := by omega
      rw [e, hx, ih, ← hx]
  have hall : ∀ n, ∃ j ≤ t, x n = x j := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      by_cases hn : n ≤ t
      · exact ⟨n, hn, rfl⟩
      · have h1 : s ≤ n - p := by omega
        have h2 : n - p < n := by omega
        obtain ⟨j, hj, hxj⟩ := ih (n - p) h2
        refine ⟨j, hj, ?_⟩
        have := hper (n - p) h1
        rw [show n - p + p = n by omega] at this
        rw [this, hxj]
  obtain ⟨c, hc⟩ := hu ((Finset.range (t + 1)).sup x)
  obtain ⟨j, hj, hxj⟩ := hall c
  have : x j ≤ (Finset.range (t + 1)).sup x := Finset.le_sup (f := x) (by simp; omega)
  omega

theorem w_tendsto {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t))
    (hd : Tendsto x atTop atTop) : Tendsto (w x) atTop atTop := by
  have h1 : Tendsto (fun t => ((zz x t : ℕ) : ℝ)) atTop atTop := by
    apply tendsto_natCast_atTop_atTop.comp
    exact tendsto_atTop_mono (fun t => Nat.le_succ _) hd
  have h2 : Tendsto (fun t => ((zz x t : ℕ) : ℝ) / (zz x 0 : ℝ)) atTop atTop :=
    h1.atTop_div_const (by have := zz0_ge x; linarith)
  refine tendsto_atTop_mono (fun t => ?_) h2
  have hz := zz0_ge x
  rw [div_le_iff₀ (by linarith)]
  linarith [zz_le_w hx t]

theorem bb_tendsto {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t))
    (hd : Tendsto x atTop atTop) : Tendsto (bb x) atTop (𝓝 0) := by
  have hw := w_tendsto hx hd
  have h1 : Tendsto (fun t => 1 / w x t) atTop (𝓝 0) := by
    have := tendsto_inv_atTop_zero.comp hw
    simp only [one_div]
    exact this
  have h2 : Tendsto (fun t => 1 + 1 / w x t) atTop (𝓝 1) := by
    simpa using h1.const_add 1
  have h3 : Tendsto (fun t => Real.logb 3 (1 + 1 / w x t)) atTop (𝓝 0) := by
    have := ((Real.continuousAt_logb (b := 3) (by norm_num : (1 : ℝ) ≠ 0)).tendsto.comp h2)
    rw [Real.logb_one] at this
    exact this
  exact squeeze_zero (fun t => bb_nonneg hx t) (fun t => bb_le_log hx t) h3

theorem QQ_nonneg {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) : 0 ≤ QQ x t := by
  unfold QQ
  exact Real.logb_nonneg (by norm_num) (by linarith [cc_nonneg hx t])

theorem DD_tendsto {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t))
    (hb : Tendsto (bb x) atTop (𝓝 0)) : Tendsto (fun T : ℕ => DD x T / T) atTop (𝓝 0) := by
  rw [Metric.tendsto_atTop]
  intro ε hε
  obtain ⟨N, hN⟩ := (Metric.tendsto_atTop.1 hb) (ε / 2) (by linarith)
  have hbN : ∀ j, N ≤ j → bb x j ≤ ε / 2 := by
    intro j hj
    have := hN j hj
    rw [Real.dist_eq, sub_zero] at this
    exact (le_abs_self _).trans this.le
  have tail : ∀ v, N ≤ v → ∀ T, QQ x (v + T) - QQ x v ≤ ε / 2 * T := by
    intro v hv T
    induction T with
    | zero => simp
    | succ k ih =>
      have := hbN (v + k) (by omega)
      unfold bb at this
      have e : v + (k + 1) = v + k + 1 := rfl
      rw [e]
      push_cast
      linarith
  have bound : ∀ v T, QQ x (v + T) - QQ x v ≤ QQ x N + ε / 2 * T := by
    intro v T
    have hq0 := QQ_nonneg hx v
    have hqN := QQ_nonneg hx N
    have hT0 : (0 : ℝ) ≤ ε / 2 * T := by positivity
    by_cases hv : N ≤ v
    · have := tail v hv T
      linarith
    · by_cases hvT : N ≤ v + T
      · have h1 := tail N le_rfl (v + T - N)
        rw [show N + (v + T - N) = v + T by omega] at h1
        have h2 : (ε / 2) * ((v + T - N : ℕ) : ℝ) ≤ ε / 2 * T := by
          apply mul_le_mul_of_nonneg_left _ (by positivity)
          exact_mod_cast (by omega : v + T - N ≤ T)
        have h3 : QQ x N ≤ QQ x N := le_rfl
        linarith
      · have := QQ_mono hx (le_of_lt (not_le.1 hvT))
        linarith
  have hDD : ∀ T, DD x T ≤ QQ x N + ε / 2 * T := by
    intro T
    exact ciSup_le fun v => bound v T
  refine ⟨⌈2 * QQ x N / ε⌉₊ + 1, fun T hT => ?_⟩
  have hTpos : (0 : ℝ) < T := by
    have : 0 < T := by omega
    exact_mod_cast this
  have hD0 := DD_nonneg hx T
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (div_nonneg hD0 hTpos.le), div_lt_iff₀ hTpos]
  have h1 : 2 * QQ x N / ε < T := by
    have := Nat.le_ceil (2 * QQ x N / ε)
    have h2 : ((⌈2 * QQ x N / ε⌉₊ + 1 : ℕ) : ℝ) ≤ T := by exact_mod_cast hT
    push_cast at h2
    linarith
  rw [div_lt_iff₀ hε] at h1
  have := hDD T
  nlinarith

theorem rho_irrational : Irrational rho := by
  rintro ⟨q, hq⟩
  have hρ : 0 < rho := Real.logb_pos (by norm_num) (by norm_num)
  have hqpos : 0 < q := by
    have : (0 : ℝ) < (q : ℝ) := by rw [hq]; exact hρ
    exact_mod_cast this
  have hnum : 0 < q.num := Rat.num_pos.2 hqpos
  obtain ⟨n, hn⟩ : ∃ n : ℕ, q.num = n := ⟨q.num.toNat, (Int.toNat_of_nonneg hnum.le).symm⟩
  have hρ' : rho * (q.den : ℝ) = n := by
    have h1 : q * (q.den : ℚ) = q.num := Rat.mul_den_eq_num q
    have h2 : (q : ℝ) * (q.den : ℝ) = (q.num : ℝ) := by exact_mod_cast h1
    rw [← hq, h2, hn]; simp
  have h3 : (3 : ℝ) ^ rho = 2 := Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)
  have h4 : (2 : ℝ) ^ q.den = 3 ^ n := by
    calc (2 : ℝ) ^ q.den = ((3 : ℝ) ^ rho) ^ q.den := by rw [h3]
      _ = (3 : ℝ) ^ (rho * (q.den : ℝ)) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      _ = 3 ^ n := by rw [hρ', Real.rpow_natCast]
  have h5 : (2 : ℕ) ^ q.den = 3 ^ n := by exact_mod_cast h4
  have h6 : 2 ∣ (3 : ℕ) ^ n := by
    rw [← h5]; exact dvd_pow_self 2 q.den_nz
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h6
  omega

end Divergence1

section Visit

theorem cross (z : ℕ → ℝ) (lam c : ℝ) (hstep : ∀ i, |z (i + 1) - z i| < lam) (h0 : z 0 ≤ c)
    (hex : ∃ i, c < z i) : ∃ i, c < z i ∧ z i < c + lam := by
  classical
  have hi := Nat.find_spec hex
  have hne : Nat.find hex ≠ 0 := by
    intro h
    rw [h] at hi
    linarith
  obtain ⟨k, hk⟩ : ∃ k, Nat.find hex = k + 1 := ⟨Nat.find hex - 1, by omega⟩
  have hprev : ¬ c < z k := Nat.find_min hex (by omega)
  refine ⟨Nat.find hex, hi, ?_⟩
  rw [hk]
  have := hstep k
  rw [abs_lt] at this
  push Not at hprev
  linarith [this.2]

theorem visit (Q : ℕ → ℝ) (hQ : Monotone Q)
    (hb : Tendsto (fun t => Q (t + 1) - Q t) atTop (𝓝 0)) (L r T0 : ℕ) (hL : 0 < L)
    (α lam : ℝ) (hα : 0 ≤ α) (hlam : 0 < lam) (hαl : α + lam ≤ 1) :
    ∃ t : ℕ, T0 ≤ t ∧ t % L = r % L ∧ α < Int.fract (Q t - rho * t) ∧
      Int.fract (Q t - rho * t) < α + lam := by
  -- Dirichlet approximation of `L * rho`
  set N : ℕ := ⌈2 / lam⌉₊ + 1 with hN
  have hNpos : 0 < N := by omega
  have hNlam : 1 / ((N : ℝ) + 1) < lam / 2 := by
    have h1 : 2 / lam < (N : ℝ) := by
      have := Nat.le_ceil (2 / lam)
      rw [hN]; push_cast; linarith
    rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
    rw [div_lt_iff₀ hlam] at h1
    nlinarith
  obtain ⟨j, k, hk0, hkN, hjk⟩ := Real.exists_int_int_abs_mul_sub_le ((L : ℝ) * rho) hNpos
  set σ : ℝ := (k : ℝ) * ((L : ℝ) * rho) - (j : ℝ) with hσ
  have hσirr : Irrational σ := by
    have h1 : Irrational ((L : ℝ) * rho) := rho_irrational.natCast_mul hL.ne'
    have h2 : Irrational ((k : ℝ) * ((L : ℝ) * rho)) := h1.intCast_mul hk0.ne'
    exact h2.sub_intCast j
  have hσne : σ ≠ 0 := hσirr.ne_zero
  have hσsmall : |σ| < lam / 2 := lt_of_le_of_lt hjk hNlam
  have hσpos : 0 < |σ| := abs_pos.2 hσne
  -- the block length
  obtain ⟨kn, hkn⟩ : ∃ kn : ℕ, (kn : ℤ) = k := ⟨k.toNat, Int.toNat_of_nonneg hk0.le⟩
  have hknpos : 0 < kn := by omega
  set m : ℕ := kn * L with hm
  have hmpos : 0 < m := Nat.mul_pos hknpos hL
  have hmr : rho * (m : ℝ) = (j : ℝ) + σ := by
    have : ((kn : ℕ) : ℝ) = (k : ℝ) := by exact_mod_cast hkn
    rw [hm, hσ]
    push_cast
    rw [this]
    ring
  -- late increments are small
  set η : ℝ := |σ| / (2 * m) with hη
  have hηpos : 0 < η := by
    have : (0 : ℝ) < m := by exact_mod_cast hmpos
    positivity
  obtain ⟨T1, hT1⟩ := eventually_atTop.1 (hb.eventually (gt_mem_nhds hηpos))
  have hblock : ∀ t, T1 ≤ t → ∀ i : ℕ, Q (t + i) - Q t ≤ i * η := by
    intro t ht i
    induction i with
    | zero => simp
    | succ i ih =>
      have := hT1 (t + i) (by omega)
      have e : t + (i + 1) = t + i + 1 := rfl
      rw [e]
      push_cast
      linarith
  have hmη : (m : ℝ) * η = |σ| / 2 := by
    have : (0 : ℝ) < m := by exact_mod_cast hmpos
    rw [hη]; field_simp
  -- the times
  set T2 : ℕ := r % L + L * (T0 + T1) with hT2
  set tt : ℕ → ℕ := fun i => T2 + i * m with htt
  have htt_mod : ∀ i, tt i % L = r % L := by
    intro i
    have : tt i = r % L + L * (T0 + T1 + i * kn) := by
      simp only [htt, hT2, hm]; ring
    rw [this, Nat.add_mul_mod_self_left, Nat.mod_mod]
  have htt_ge : ∀ i, T0 + T1 ≤ tt i := by
    intro i
    simp only [htt, hT2]
    have : T0 + T1 ≤ L * (T0 + T1) := Nat.le_mul_of_pos_left _ hL
    omega
  set zs : ℕ → ℝ := fun i => Q (tt i) - rho * (tt i : ℝ) + (i : ℝ) * (j : ℝ) with hzs
  have hstep : ∀ i, zs (i + 1) - zs i = (Q (tt i + m) - Q (tt i)) - σ := by
    intro i
    have e : tt (i + 1) = tt i + m := by simp only [htt]; ring
    simp only [hzs]
    rw [e]
    push_cast
    have : rho * ((tt i : ℝ) + (m : ℝ)) = rho * (tt i : ℝ) + ((j : ℝ) + σ) := by
      rw [mul_add, hmr]
    rw [this]
    ring
  have hβ : ∀ i, 0 ≤ Q (tt i + m) - Q (tt i) ∧ Q (tt i + m) - Q (tt i) ≤ |σ| / 2 := by
    intro i
    constructor
    · linarith [hQ (Nat.le_add_right (tt i) m)]
    · have := hblock (tt i) (by have := htt_ge i; omega) m
      linarith
  -- fract of the sequence equals the target fract
  have hfr : ∀ i, Int.fract (zs i) = Int.fract (Q (tt i) - rho * (tt i : ℝ)) := by
    intro i
    simp only [hzs]
    have : (i : ℝ) * (j : ℝ) = ((i * j : ℤ) : ℝ) := by push_cast; ring
    rw [this, Int.fract_add_intCast]
  -- find an integer `n0` and an index with `n0 + α < zs i < n0 + α + lam`
  have hfind : ∃ (n0 : ℤ) (i : ℕ), (n0 : ℝ) + α < zs i ∧ zs i < n0 + α + lam := by
    have habs : ∀ i, |zs (i + 1) - zs i| < lam := by
      intro i
      rw [hstep i, abs_lt]
      have := hβ i
      rcases lt_or_gt_of_ne hσne with hneg | hpos
      · rw [abs_of_neg hneg] at this hσsmall
        constructor <;> linarith [this.1, this.2]
      · rw [abs_of_pos hpos] at this hσsmall
        constructor <;> linarith [this.1, this.2]
    rcases lt_or_gt_of_ne hσne with hneg | hpos
    · -- upward drift
      rw [abs_of_neg hneg] at hβ hσsmall hσpos
      have hup : ∀ i : ℕ, zs 0 + (i : ℝ) * (-σ) ≤ zs i := by
        intro i
        induction i with
        | zero => simp
        | succ i ih =>
          have := hstep i
          have := (hβ i).1
          push_cast
          linarith
      set n1 : ℤ := ⌈zs 0 - α⌉ with hn1
      have hc0 : zs 0 ≤ (n1 : ℝ) + α := by
        have := Int.le_ceil (zs 0 - α)
        rw [← hn1] at this
        linarith
      have hc1 : (n1 : ℝ) + α < zs 0 + 1 := by
        have := Int.ceil_lt_add_one (zs 0 - α)
        rw [← hn1] at this
        linarith
      obtain ⟨i, hi⟩ := exists_nat_gt (((n1 : ℝ) + α - zs 0) / (-σ))
      have hex : (n1 : ℝ) + α < zs i := by
        have h1 := hup i
        rw [div_lt_iff₀ (by linarith)] at hi
        linarith
      obtain ⟨i', hi'1, hi'2⟩ := cross zs lam ((n1 : ℝ) + α) habs hc0 ⟨i, hex⟩
      exact ⟨n1, i', hi'1, by linarith⟩
    · -- downward drift
      rw [abs_of_pos hpos] at hβ hσsmall hσpos
      have hdown : ∀ i : ℕ, zs i ≤ zs 0 - (i : ℝ) * (σ / 2) := by
        intro i
        induction i with
        | zero => simp
        | succ i ih =>
          have := hstep i
          have := (hβ i).2
          push_cast
          linarith
      set n0 : ℤ := ⌊zs 0 - α - lam⌋ with hn0
      have hc0 : (n0 : ℝ) + α + lam ≤ zs 0 := by
        have := Int.floor_le (zs 0 - α - lam)
        rw [← hn0] at this
        linarith
      have hc1 : zs 0 < (n0 : ℝ) + α + lam + 1 := by
        have := Int.lt_floor_add_one (zs 0 - α - lam)
        rw [← hn0] at this
        linarith
      obtain ⟨i, hi⟩ := exists_nat_gt ((zs 0 - ((n0 : ℝ) + α + lam)) / (σ / 2))
      have hex : -((n0 : ℝ) + α + lam) < -zs i := by
        have h1 := hdown i
        rw [div_lt_iff₀ (by linarith)] at hi
        linarith
      obtain ⟨i', hi'1, hi'2⟩ := cross (fun i => -zs i) lam (-((n0 : ℝ) + α + lam))
        (fun i => by
          have := habs i
          rw [← abs_neg]
          convert this using 2
          ring)
        (by show -zs 0 ≤ _; linarith) ⟨i, hex⟩
      exact ⟨n0, i', by linarith, by linarith⟩
  obtain ⟨n0, i, h1, h2⟩ := hfind
  refine ⟨tt i, by have := htt_ge i; omega, htt_mod i, ?_⟩
  rw [← hfr i]
  have hf : Int.fract (zs i) = zs i - n0 := by
    rw [Int.fract_eq_iff]
    refine ⟨by linarith, by linarith, n0, by ring⟩
  rw [hf]
  constructor <;> linarith

end Visit

section Parity

theorem uu_floor {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    uu x t = ⌊(zz x t : ℝ) / (MM x t : ℝ)⌋ := by
  rw [uu_eq hx, eq_comm, Int.floor_eq_iff]
  have hM : (0 : ℝ) < (MM x t : ℝ) := by exact_mod_cast MM_pos x t
  have h1 : (zz x t : ℝ) = (MM x t : ℝ) * (qq x t : ℝ) + (rr x t : ℝ) := by
    exact_mod_cast zz_split hx t
  have h2 : (rr x t : ℝ) < (MM x t : ℝ) := by exact_mod_cast rr_lt hx t
  have h3 : (0 : ℝ) ≤ (rr x t : ℝ) := by positivity
  push_cast
  constructor
  · rw [le_div_iff₀ hM]; nlinarith
  · rw [div_lt_iff₀ hM]; nlinarith

theorem zM_eq {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t : ℕ) :
    (zz x t : ℝ) / (MM x t : ℝ) = RR x t * (3 : ℝ) ^ (theta x t) := by
  have hw := w_pos hx t
  have hM : (0 : ℝ) < (MM x t : ℝ) := by exact_mod_cast MM_pos x t
  have h3 : (3 : ℝ) ^ (theta x t) = w x t / (MM x t : ℝ) := by
    unfold theta
    rw [Real.rpow_sub (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) hw,
      Real.rpow_natCast]
    simp [MM]
  rw [h3]
  unfold RR
  field_simp

theorem floor_visit {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t))
    (hb : Tendsto (bb x) atTop (𝓝 0)) (R : ℝ) (hR1 : 1 ≤ R) (hR : Tendsto (RR x) atTop (𝓝 R))
    (a b δ : ℝ) (f : ℤ) (ha : R ≤ a) (hab : a < b) (hb3 : b ≤ 3 * R) (hδ : 0 < δ)
    (hfa : (f : ℝ) ≤ a - δ) (hfb : b + δ < f + 1) (L r T0 : ℕ) (hL : 0 < L) :
    ∃ t : ℕ, T0 ≤ t ∧ t % L = r % L ∧ uu x t = f := by
  have hR0 : 0 < R := by linarith
  have haR0 : 0 < a / R := div_pos (by linarith) hR0
  have hbR0 : 0 < b / R := div_pos (by linarith) hR0
  obtain ⟨T0', hT0'⟩ := Metric.tendsto_atTop.1 hR (δ / 3) (by linarith)
  set α : ℝ := Real.logb 3 (a / R) with hα
  set β : ℝ := Real.logb 3 (b / R) with hβ
  have haR : 1 ≤ a / R := by rw [le_div_iff₀ hR0]; linarith
  have hαnn : 0 ≤ α := Real.logb_nonneg (by norm_num) haR
  have hαβ : α < β := by
    apply Real.logb_lt_logb (by norm_num) haR0
    exact div_lt_div_of_pos_right hab hR0
  have hβ1 : β ≤ 1 := by
    have : b / R ≤ 3 := by rw [div_le_iff₀ hR0]; linarith
    calc β ≤ Real.logb 3 3 := Real.logb_le_logb_of_le (by norm_num) hbR0 this
      _ = 1 := Real.logb_self_eq_one (by norm_num)
  have hbb : Tendsto (fun t => QQ x (t + 1) - QQ x t) atTop (𝓝 0) := hb
  obtain ⟨t, ht0, htm, hlo, hhi⟩ := visit (QQ x) (QQ_mono hx) hbb L r (max T0 T0') hL α (β - α)
    hαnn (by linarith) (by linarith)
  have hθ : theta x t = Int.fract (QQ x t - rho * t) := theta_eq hx t
  rw [← hθ] at hlo hhi
  have hlo' : a / R < (3 : ℝ) ^ (theta x t) := by
    have := (Real.rpow_lt_rpow_left_iff (by norm_num : (1 : ℝ) < 3)).2 hlo
    rwa [hα, Real.rpow_logb (by norm_num) (by norm_num) haR0] at this
  have hhi' : (3 : ℝ) ^ (theta x t) < b / R := by
    have := (Real.rpow_lt_rpow_left_iff (by norm_num : (1 : ℝ) < 3)).2 (show theta x t < β by linarith)
    rwa [hβ, Real.rpow_logb (by norm_num) (by norm_num) hbR0] at this
  have hth1 : theta x t < 1 := by rw [hθ]; exact Int.fract_lt_one _
  have h3le : (3 : ℝ) ^ (theta x t) ≤ 3 := by
    calc (3 : ℝ) ^ (theta x t) ≤ 3 ^ (1 : ℝ) :=
          Real.rpow_le_rpow_of_exponent_le (by norm_num) hth1.le
      _ = 3 := by simp
  have h3pos : 0 < (3 : ℝ) ^ (theta x t) := by positivity
  have hRt := hT0' t (by have := le_max_right T0 T0'; omega)
  rw [Real.dist_eq, abs_lt] at hRt
  have hy : (zz x t : ℝ) / (MM x t : ℝ) = RR x t * (3 : ℝ) ^ (theta x t) := zM_eq hx t
  have hlo2 : a < R * (3 : ℝ) ^ (theta x t) := by
    rw [div_lt_iff₀ hR0] at hlo'; linarith
  have hhi2 : R * (3 : ℝ) ^ (theta x t) < b := by
    rw [lt_div_iff₀ hR0] at hhi'; linarith
  refine ⟨t, by have := le_max_left T0 T0'; omega, htm, ?_⟩
  rw [uu_floor hx, hy, Int.floor_eq_iff]
  constructor
  · nlinarith [hRt.1, hRt.2]
  · nlinarith [hRt.1, hRt.2]

theorem parity_visit {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t))
    (hb : Tendsto (bb x) atTop (𝓝 0)) (L r : ℕ) (hL : 0 < L) (T0 : ℕ) :
    (∃ t : ℕ, T0 ≤ t ∧ t % L = r % L ∧ uu x t % 2 = 0) ∧
    (∃ t : ℕ, T0 ≤ t ∧ t % L = r % L ∧ uu x t % 2 = 1) := by
  obtain ⟨R, hR1, -, hR⟩ := RR_limit hx
  set k0 : ℤ := ⌊R⌋ + 1 with hk0
  have hk1 : R < k0 := by rw [hk0]; push_cast; exact Int.lt_floor_add_one R
  have hk2 : (k0 : ℝ) ≤ R + 1 := by
    rw [hk0]; push_cast; linarith [Int.floor_le R]
  have hk3 : (k0 : ℝ) < 3 * R := by linarith
  set μ : ℝ := min (1 / 8) (min (((k0 : ℝ) - R) / 4) ((3 * R - k0) / 4)) with hμ
  have hμpos : 0 < μ := by
    rw [hμ]
    refine lt_min (by norm_num) (lt_min ?_ ?_) <;> linarith
  have hμ1 : μ ≤ 1 / 8 := min_le_left _ _
  have hμ2 : μ ≤ ((k0 : ℝ) - R) / 4 := (min_le_right _ _).trans (min_le_left _ _)
  have hμ3 : μ ≤ (3 * R - k0) / 4 := (min_le_right _ _).trans (min_le_right _ _)
  obtain ⟨t1, ht1, htm1, hu1⟩ := floor_visit hx hb R hR1 hR ((k0 : ℝ) - 2 * μ) ((k0 : ℝ) - μ)
    (μ / 2) (k0 - 1) (by linarith) (by linarith) (by linarith) (by linarith)
    (by push_cast; linarith) (by push_cast; linarith) L r T0 hL
  obtain ⟨t2, ht2, htm2, hu2⟩ := floor_visit hx hb R hR1 hR ((k0 : ℝ) + μ) ((k0 : ℝ) + 2 * μ)
    (μ / 2) k0 (by linarith) (by linarith) (by linarith) (by linarith)
    (by linarith) (by linarith) L r T0 hL
  rcases Int.emod_two_eq_zero_or_one k0 with h | h
  · refine ⟨⟨t2, ht2, htm2, by rw [hu2]; exact h⟩, ⟨t1, ht1, htm1, by rw [hu1]; omega⟩⟩
  · refine ⟨⟨t1, ht1, htm1, by rw [hu1]; omega⟩, ⟨t2, ht2, htm2, by rw [hu2]; exact h⟩⟩

theorem not_eventually_periodic {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t))
    (hb : Tendsto (bb x) atTop (𝓝 0)) :
    ¬ ∃ p : ℕ, 0 < p ∧ ∃ N : ℕ, ∀ t : ℕ, N ≤ t → uu x (t + p) % 2 = uu x t % 2 := by
  rintro ⟨p, hp, N, hN⟩
  obtain ⟨⟨t1, ht1, htm1, hu1⟩, -⟩ := parity_visit hx hb p 0 hp N
  obtain ⟨-, ⟨t2, ht2, htm2, hu2⟩⟩ := parity_visit hx hb p t1 hp t1
  -- t2 = t1 + p * c, so the parities agree by periodicity
  have hper : ∀ c : ℕ, uu x (t1 + p * c) % 2 = uu x t1 % 2 := by
    intro c
    induction c with
    | zero => simp
    | succ c ih =>
      have := hN (t1 + p * c) (by omega)
      have e : t1 + p * (c + 1) = t1 + p * c + p := by ring
      rw [e, this, ih]
  obtain ⟨c, hc⟩ : ∃ c, t2 = t1 + p * c := by
    refine ⟨(t2 - t1) / p, ?_⟩
    have h1 : t2 % p = t1 % p := htm2
    have := Nat.div_add_mod (t2 - t1) p
    have h2 : (t2 - t1) % p = 0 := by
      rw [Nat.sub_mod_eq_zero_of_mod_eq h1]
    rw [h2] at this
    omega
  have := hper c
  rw [← hc] at this
  omega

end Parity

section Hankel

open Polynomial

variable {F : Type} [Field F]

/-- The `h x h` Hankel matrix `(a_(i+j))`. -/
def hankel (a : ℕ → F) (h : ℕ) : Matrix (Fin h) (Fin h) F := Matrix.of fun i j => a (i + j)

/-- The linear functional `X^n ↦ a_n`. -/
noncomputable def phi (a : ℕ → F) : F[X] →ₗ[F] F :=
  Polynomial.lsum fun n => LinearMap.toSpanSingleton F F (a n)

theorem phi_monomial (a : ℕ → F) (n : ℕ) (c : F) : phi a (monomial n c) = c * a n := by
  unfold phi
  rw [Polynomial.lsum_apply, Polynomial.sum_monomial_index _ _ (by simp)]
  simp

theorem phi_C_mul_X_pow (a : ℕ → F) (c : F) (n : ℕ) : phi a (C c * X ^ n) = c * a n := by
  rw [C_mul_X_pow_eq_monomial, phi_monomial]

/-- The monic polynomial `X^h - sum_k c_k X^k`. -/
noncomputable def gpoly {h : ℕ} (c : Fin h → F) : F[X] :=
  X ^ h - ∑ k : Fin h, C (c k) * X ^ (k : ℕ)

/-- The residual `e_n = a_(n+h) - sum_k c_k a_(n+k)`. -/
def eres (a : ℕ → F) {h : ℕ} (c : Fin h → F) (n : ℕ) : F :=
  a (n + h) - ∑ k : Fin h, c k * a (n + k)

theorem gpoly_monic {h : ℕ} (c : Fin h → F) : (gpoly c).Monic :=
  monic_X_pow_sub (degree_sum_fin_lt c)

theorem gpoly_natDegree {h : ℕ} (c : Fin h → F) : (gpoly c).natDegree = h := by
  apply natDegree_eq_of_degree_eq_some
  unfold gpoly
  rw [degree_sub_eq_left_of_degree_lt (by rw [degree_X_pow]; exact degree_sum_fin_lt c),
    degree_X_pow]

theorem phi_X_pow_mul_g (a : ℕ → F) {h : ℕ} (c : Fin h → F) (n : ℕ) :
    phi a (X ^ n * gpoly c) = eres a c n := by
  unfold gpoly eres
  have : (X : F[X]) ^ n * (X ^ h - ∑ k : Fin h, C (c k) * X ^ (k : ℕ)) =
      X ^ (n + h) - ∑ k : Fin h, C (c k) * X ^ (n + (k : ℕ)) := by
    rw [mul_sub, Finset.mul_sum, pow_add]
    congr 1
    apply Finset.sum_congr rfl
    intro k _
    rw [pow_add]; ring
  rw [this, map_sub, map_sum]
  have h1 : phi a (X ^ (n + h)) = a (n + h) := by
    have := phi_C_mul_X_pow a 1 (n + h)
    simpa using this
  rw [h1]
  congr 1
  apply Finset.sum_congr rfl
  intro k _
  rw [phi_C_mul_X_pow]

theorem phi_mul_g (a : ℕ → F) {h : ℕ} (c : Fin h → F) (J : ℕ) (hJ : ∀ n < J, eres a c n = 0)
    (q : F[X]) (hq : q.natDegree ≤ J) : phi a (q * gpoly c) = q.coeff J * eres a c J := by
  conv_lhs => rw [as_sum_range' q (J + 1) (by omega)]
  rw [Finset.sum_mul, map_sum, Finset.sum_range_succ]
  have h1 : ∀ n ∈ Finset.range J, phi a (monomial n (q.coeff n) * gpoly c) = 0 := by
    intro n hn
    rw [← C_mul_X_pow_eq_monomial, mul_assoc]
    have : phi a (C (q.coeff n) * (X ^ n * gpoly c)) = q.coeff n * eres a c n := by
      rw [← smul_eq_C_mul, map_smul, phi_X_pow_mul_g]; rfl
    rw [this, hJ n (Finset.mem_range.1 hn), mul_zero]
  rw [Finset.sum_eq_zero h1, zero_add, ← C_mul_X_pow_eq_monomial, mul_assoc]
  rw [← smul_eq_C_mul, map_smul, phi_X_pow_mul_g]
  rfl

end Hankel

section Hankel2

open Polynomial

variable {F : Type} [Field F]

theorem hankel_succ_det_ne (a : ℕ → F) (h J : ℕ) (hJ : h ≤ J) (hdet : (hankel a h).det ≠ 0)
    (c : Fin h → F) (he : ∀ n < J, eres a c n = 0) (heJ : eres a c J ≠ 0) :
    (hankel a (J + 1)).det ≠ 0 := by
  intro hdz
  obtain ⟨v, hv0, hv⟩ := Matrix.exists_mulVec_eq_zero_iff.2 hdz
  set g := gpoly c with hg
  have hgmonic : g.Monic := gpoly_monic c
  have hgdeg : g.natDegree = h := gpoly_natDegree c
  set p : F[X] := ∑ j : Fin (J + 1), C (v j) * X ^ (j : ℕ) with hp
  have hpdeg : p.natDegree ≤ J := by
    apply natDegree_sum_le_of_forall_le
    intro j _
    exact (natDegree_C_mul_X_pow_le _ _).trans (by have := j.2; omega)
  -- the functional kills `X^i * p` for `i ≤ J`
  have hphi : ∀ i, i ≤ J → phi a (X ^ i * p) = 0 := by
    intro i hi
    have h1 : phi a (X ^ i * p) = ∑ j : Fin (J + 1), v j * a (i + (j : ℕ)) := by
      rw [hp, Finset.mul_sum, map_sum]
      apply Finset.sum_congr rfl
      intro j _
      rw [← mul_assoc, mul_comm (X ^ i) (C (v j)), mul_assoc, ← pow_add, phi_C_mul_X_pow]
    have h2 := congrFun hv ⟨i, by omega⟩
    simp only [Matrix.mulVec, dotProduct, hankel, Matrix.of_apply, Pi.zero_apply] at h2
    rw [h1, ← h2]
    apply Finset.sum_congr rfl
    intro j _
    ring
  -- division by the monic polynomial `g`
  obtain ⟨s, ρ', hdecomp, hρdeg, hsdeg⟩ : ∃ s ρ' : F[X], ρ' + g * s = p ∧ ρ'.degree < h ∧
      s.natDegree ≤ J - h := by
    refine ⟨p /ₘ g, p %ₘ g, modByMonic_add_div p g, ?_, ?_⟩
    · have := degree_modByMonic_lt p hgmonic
      rwa [degree_eq_natDegree hgmonic.ne_zero, hgdeg] at this
    · rw [natDegree_divByMonic p hgmonic, hgdeg]
      omega
  -- the remainder vanishes
  have hρ0 : ρ' = 0 := by
    by_contra hne
    have hlt : ρ'.natDegree < h := (natDegree_lt_iff_degree_lt hne).2 hρdeg
    have hz : ∀ i, i < h → phi a (X ^ i * ρ') = 0 := by
      intro i hi
      have e1 : X ^ i * ρ' = X ^ i * p - (X ^ i * s) * g := by
        rw [← hdecomp]; ring
      have hd : (X ^ i * s).natDegree ≤ J := by
        refine natDegree_mul_le.trans ?_
        rw [natDegree_X_pow]
        omega
      have e2 : phi a (X ^ i * s * g) = (X ^ i * s).coeff J * eres a c J :=
        phi_mul_g a c J he (X ^ i * s) hd
      have hcoef : (X ^ i * s).coeff J = 0 := by
        apply coeff_eq_zero_of_natDegree_lt
        refine lt_of_le_of_lt natDegree_mul_le ?_
        rw [natDegree_X_pow]
        omega
      rw [e1, map_sub, hphi i (by omega), e2, hcoef]
      simp
    set r : Fin h → F := fun j => ρ'.coeff j with hr
    have hHr : (hankel a h).mulVec r = 0 := by
      ext i
      simp only [Matrix.mulVec, dotProduct, hankel, Matrix.of_apply, Pi.zero_apply]
      have h1 := hz i i.2
      rw [as_sum_range' ρ' h hlt, Finset.mul_sum, map_sum] at h1
      have h2 : ∀ j ∈ Finset.range h, phi a (X ^ (i : ℕ) * monomial j (ρ'.coeff j)) =
          ρ'.coeff j * a ((i : ℕ) + j) := by
        intro j _
        rw [← C_mul_X_pow_eq_monomial, mul_left_comm, ← pow_add, phi_C_mul_X_pow]
      rw [Finset.sum_congr rfl h2] at h1
      rw [← Fin.sum_univ_eq_sum_range (fun j => ρ'.coeff j * a ((i : ℕ) + j)) h] at h1
      rw [← h1]
      apply Finset.sum_congr rfl
      intro j _
      ring
    have hr0 := Matrix.eq_zero_of_mulVec_eq_zero hdet hHr
    apply hne
    rw [as_sum_range' ρ' h hlt]
    apply Finset.sum_eq_zero
    intro j hj
    have := congrFun hr0 ⟨j, Finset.mem_range.1 hj⟩
    simp only [hr, Pi.zero_apply] at this
    rw [this]
    simp
  -- the quotient vanishes
  have hs0 : s = 0 := by
    by_contra hsne
    set d := s.natDegree with hd
    have hdle : d ≤ J - h := hsdeg
    set q : F[X] := X ^ (J - d) * s with hq
    have hqdeg : q.natDegree = J := by
      rw [hq, natDegree_X_pow_mul _ hsne]; omega
    have hqg : q * g = X ^ (J - d) * p := by
      rw [← hdecomp, hρ0, hq]; ring
    have h1 : phi a (q * g) = q.coeff J * eres a c J := phi_mul_g a c J he q hqdeg.le
    have hqc : q.coeff J = s.leadingCoeff := by
      have := coeff_X_pow_mul s (J - d) d
      rw [show d + (J - d) = J by omega] at this
      rw [hq, this]; rfl
    rw [hqg, hphi (J - d) (by omega), hqc] at h1
    exact mul_ne_zero (leadingCoeff_ne_zero.2 hsne) heJ h1.symm
  -- hence `p = 0` and `v = 0`
  have hp0 : p = 0 := by rw [← hdecomp, hρ0, hs0]; simp
  apply hv0
  ext j
  have : p.coeff (j : ℕ) = v j := by
    rw [hp, finsetSum_coeff]
    simp only [coeff_C_mul_X_pow]
    simp [Fin.val_inj]
  rw [hp0] at this
  simpa using this.symm

end Hankel2

section Hankel3

open Polynomial

theorem hankel_cofinal (a : ℕ → ZMod 2)
    (hnp : ¬ ∃ p : ℕ, 0 < p ∧ ∃ N : ℕ, ∀ n : ℕ, N ≤ n → a (n + p) = a n) :
    ∀ H : ℕ, ∃ h : ℕ, H ≤ h ∧ (hankel a h).det ≠ 0 := by
  classical
  by_contra hcon
  push Not at hcon
  obtain ⟨H, hH⟩ := hcon
  have hP0 : (hankel a 0).det ≠ 0 := by simp [hankel]
  set hs := Nat.findGreatest (fun h => (hankel a h).det ≠ 0) H with hhs
  have hPs : (hankel a hs).det ≠ 0 := Nat.findGreatest_spec (P := fun h => (hankel a h).det ≠ 0)
    (Nat.zero_le H) hP0
  have hgreat : ∀ k, hs < k → (hankel a k).det = 0 := by
    intro k hk
    by_cases hkH : k ≤ H
    · by_contra hne
      exact Nat.findGreatest_is_greatest (P := fun h => (hankel a h).det ≠ 0) hk hkH hne
    · exact hH k (by omega)
  -- the recurrence coefficients
  set c : Fin hs → ZMod 2 := ((hankel a hs)⁻¹).mulVec (fun j : Fin hs => a (j + hs)) with hcdef
  have hc : (hankel a hs).mulVec c = fun j : Fin hs => a (j + hs) := by
    rw [hcdef, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.2 hPs),
      Matrix.one_mulVec]
  have he0 : ∀ n < hs, eres a c n = 0 := by
    intro n hn
    have := congrFun hc ⟨n, hn⟩
    simp only [Matrix.mulVec, dotProduct, hankel, Matrix.of_apply] at this
    unfold eres
    rw [← this]
    simp [mul_comm]
  have hall : ∀ n, eres a c n = 0 := by
    by_contra hne
    push Not at hne
    have hJ : hs ≤ Nat.find hne := by
      by_contra hlt
      push Not at hlt
      exact Nat.find_spec hne (he0 _ hlt)
    have hlt : ∀ n < Nat.find hne, eres a c n = 0 := by
      intro n hn
      have := Nat.find_min hne hn
      push Not at this
      exact this
    exact hankel_succ_det_ne a hs (Nat.find hne) hJ hPs c hlt (Nat.find_spec hne)
      (hgreat _ (by omega))
  have hrec : ∀ n, a (n + hs) = ∑ k : Fin hs, c k * a (n + k) := by
    intro n
    have := hall n
    unfold eres at this
    exact sub_eq_zero.1 this
  -- pigeonhole on the windows
  obtain ⟨s, t, hne, hst⟩ := Finite.exists_ne_map_eq_of_infinite
    (fun n : ℕ => fun k : Fin hs => a (n + k))
  obtain ⟨s, t, hlt, hst⟩ : ∃ s t : ℕ, s < t ∧ (fun k : Fin hs => a (s + k)) = fun k : Fin hs => a (t + k) := by
    rcases lt_or_gt_of_ne hne with h1 | h1
    · exact ⟨s, t, h1, hst⟩
    · exact ⟨t, s, h1, hst.symm⟩
  have hper : ∀ n, s ≤ n → a (n + (t - s)) = a n := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro hsn
      by_cases hlt' : n < s + hs
      · have := congrFun hst ⟨n - s, by omega⟩
        simp only at this
        rw [show s + (n - s) = n by omega, show t + (n - s) = n + (t - s) by omega] at this
        exact this.symm
      · obtain ⟨n', rfl⟩ : ∃ n', n = n' + hs := ⟨n - hs, by omega⟩
        rw [show n' + hs + (t - s) = (n' + (t - s)) + hs by ring, hrec (n' + (t - s)), hrec n']
        apply Finset.sum_congr rfl
        intro k _
        rw [show n' + (t - s) + (k : ℕ) = (n' + k) + (t - s) by ring]
        congr 1
        exact ih (n' + k) (by have := k.2; omega) (by omega)
  exact hnp ⟨t - s, by omega, s, hper⟩

end Hankel3

section Final

theorem odd_det_iff {m : ℕ} (M : Matrix (Fin m) (Fin m) ℤ) :
    Odd M.det ↔ ((Int.castRingHom (ZMod 2)).mapMatrix M).det ≠ 0 := by
  rw [← RingHom.map_det]
  simp only [eq_intCast]
  rw [Int.odd_iff]
  constructor
  · intro h h0
    have := (ZMod.intCast_eq_intCast_iff' M.det 0 2).1 (by simpa using h0)
    omega
  · intro h
    rcases Int.emod_two_eq_zero_or_one M.det with h0 | h1
    · exfalso
      apply h
      have := (ZMod.intCast_eq_intCast_iff' M.det 0 2).2 (by simpa using h0)
      simpa using this
    · exact h1

theorem det_cofinal {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t))
    (hb : Tendsto (bb x) atTop (𝓝 0)) (t0 : ℕ) (M0 : ℕ) :
    ∃ m : ℕ, M0 ≤ m ∧
      Odd (Matrix.det (Matrix.of fun i j : Fin (m + 1) => uu x (t0 + i + j) % 2)) := by
  set a : ℕ → ZMod 2 := fun j => ((uu x (t0 + j) : ℤ) : ZMod 2) with ha
  have hnp : ¬ ∃ p : ℕ, 0 < p ∧ ∃ N : ℕ, ∀ n : ℕ, N ≤ n → a (n + p) = a n := by
    rintro ⟨p, hp, N, hN⟩
    apply not_eventually_periodic hx hb
    refine ⟨p, hp, t0 + N, fun t ht => ?_⟩
    have := hN (t - t0) (by omega)
    simp only [ha] at this
    rw [show t0 + (t - t0 + p) = t + p by omega, show t0 + (t - t0) = t by omega] at this
    exact (ZMod.intCast_eq_intCast_iff' _ _ 2).1 this
  obtain ⟨h, hh, hdet⟩ := hankel_cofinal a hnp (M0 + 1)
  obtain ⟨m, rfl⟩ : ∃ m, h = m + 1 := ⟨h - 1, by omega⟩
  refine ⟨m, by omega, ?_⟩
  rw [odd_det_iff]
  convert hdet using 2
  ext i j
  simp only [RingHom.mapMatrix_apply, Matrix.map_apply, Matrix.of_apply, hankel, eq_intCast, ha]
  rw [add_assoc]
  exact (ZMod.intCast_eq_intCast_iff' _ _ 2).2 (by push_cast; omega)

end Final

section Final2

theorem sum_fin_ext {M : Type} [AddCommMonoid M] {m n : ℕ} (hle : m ≤ n) (f : Fin m → M) :
    ∑ j : Fin n, (if h : (j : ℕ) < m then f ⟨j, h⟩ else 0) = ∑ i : Fin m, f i := by
  set f' : ℕ → M := fun k => if h : k < m then f ⟨k, h⟩ else 0 with hf'
  have h1 : ∑ j : Fin n, (if h : (j : ℕ) < m then f ⟨j, h⟩ else 0) = ∑ k ∈ Finset.range n, f' k :=
    Fin.sum_univ_eq_sum_range f' n
  have h2 : ∑ i : Fin m, f i = ∑ k ∈ Finset.range m, f' k := by
    rw [← Fin.sum_univ_eq_sum_range f' m]
    apply Finset.sum_congr rfl
    intro i _
    simp [hf', i.2]
  rw [h1, h2]
  symm
  apply Finset.sum_subset (Finset.range_subset_range.2 hle)
  intro k _ hk
  simp only [Finset.mem_range, not_lt] at hk
  simp [hf', not_lt.2 hk]

theorem lam_cast {x : ℕ → ℕ} {n : ℕ} (t : Fin (n + 1) → ℕ) (i : Fin (n + 1)) (s : ℕ) :
    ((lam x t i s : ℤ) : ZMod 2) = 1 := by
  unfold lam
  push_cast
  have : (3 : ZMod 2) = 1 := by decide
  rw [this, one_pow]

theorem selector_exists {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t)) (t0 m n : ℕ)
    (hn : m + 1 ≤ n)
    (hodd : Odd (Matrix.det (Matrix.of fun i j : Fin (m + 1) => uu x (t0 + i + j) % 2))) :
    ∃ (γ : Fin (n + 1) → ℤ) (μ : ℤ), IsOddNextSelector x (fun i : Fin (n + 1) => t0 + i) γ μ m := by
  set tt : Fin (n + 1) → ℕ := fun i => t0 + (i : ℕ) with htt
  have hle : m + 1 ≤ n + 1 := by omega
  set ι : Fin (m + 1) → Fin (n + 1) := Fin.castLE hle with hι
  set Cm : Matrix (Fin (m + 1)) (Fin (m + 1)) ℤ :=
    Matrix.of fun s i => lam x tt (ι i) (s + 1) * dd x (t0 + i + s) with hCm
  have hCdet : Odd Cm.det := by
    rw [odd_det_iff]
    rw [odd_det_iff] at hodd
    convert hodd using 2
    ext s i
    simp only [RingHom.mapMatrix_apply, Matrix.map_apply, Matrix.of_apply, hCm, eq_intCast]
    push_cast
    rw [show ((lam x tt (ι i) (s + 1) : ℤ) : ZMod 2) = 1 from lam_cast tt _ _, one_mul]
    have h1 := dd_parity hx (t0 + i + s)
    have h2 : ((dd x (t0 + i + s) : ℤ) : ZMod 2) = ((uu x (t0 + i + s) : ℤ) : ZMod 2) :=
      (ZMod.intCast_eq_intCast_iff' _ _ 2).2 (by push_cast; omega)
    rw [h2, show t0 + (i : ℕ) + (s : ℕ) = t0 + (s : ℕ) + (i : ℕ) by ring]
    exact ((ZMod.intCast_eq_intCast_iff' _ _ 2).2 (by push_cast; omega)).symm
  set γ : Fin (n + 1) → ℤ :=
    fun j => if h : (j : ℕ) < m + 1 then Cm.adjugate ⟨j, h⟩ (Fin.last m) else 0 with hγ
  have hdelta : ∀ s : Fin (m + 1), delta x tt γ 0 s = (Cm * Cm.adjugate) s (Fin.last m) := by
    intro s
    unfold delta
    simp only [zero_mul, add_zero]
    rw [Matrix.mul_apply]
    have h1 : ∀ j : Fin (n + 1), γ j * lam x tt j (s + 1) * dd x (tt j + s) =
        if h : (j : ℕ) < m + 1 then Cm s ⟨j, h⟩ * Cm.adjugate ⟨j, h⟩ (Fin.last m) else 0 := by
      intro j
      by_cases h : (j : ℕ) < m + 1
      · have hj : ι ⟨j, h⟩ = j := Fin.ext rfl
        simp only [hγ, h, dif_pos, hCm, Matrix.of_apply, hj, htt]
        ring
      · have hg0 : γ j = 0 := by simp only [hγ]; rw [dif_neg h]
        rw [hg0, dif_neg h]; ring
    rw [Finset.sum_congr rfl (fun j _ => h1 j)]
    exact sum_fin_ext hle (fun i => Cm s i * Cm.adjugate i (Fin.last m))
  have hdet : ∀ s : Fin (m + 1), delta x tt γ 0 s =
      if s = Fin.last m then Cm.det else 0 := by
    intro s
    rw [hdelta, Matrix.mul_adjugate]
    simp [Matrix.one_apply]
  refine ⟨γ, 0, fun s hs => ?_, ?_⟩
  · have := hdet ⟨s, by omega⟩
    rw [if_neg (by intro h; have := congrArg Fin.val h; simp at this; omega)] at this
    exact this
  · have := hdet (Fin.last m)
    rw [if_pos rfl] at this
    rw [show delta x tt γ 0 m = delta x tt γ 0 ((Fin.last m : Fin (m + 1)) : ℕ) from rfl, this]
    exact hCdet

end Final2

theorem divergent_consequences {x : ℕ → ℕ} (hx : ∀ t, x (t + 1) = collatzT (x t))
    (hu : ∀ B : ℕ, ∃ t : ℕ, B < x t) : DivergentConsequences x := by
  have hd := tendsto_orbit hx hu
  have hb := bb_tendsto hx hd
  refine ⟨w_tendsto hx hd, hb, DD_tendsto hx hb, not_eventually_periodic hx hb,
    fun L r hL T0 => parity_visit hx hb L r hL T0, fun t0 => ⟨det_cofinal hx hb t0, ?_⟩⟩
  intro m hm n hn
  exact selector_exists hx t0 m n hn hm

theorem claim : statement := by
  intro x _ hx
  exact ⟨normalization hx, clock hx, fun T n t _ hT => aligned t hx T hT,
    fun hu => divergent_consequences hx hu⟩

end Collatz.L13250
