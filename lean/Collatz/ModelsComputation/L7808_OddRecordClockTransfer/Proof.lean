/-
Collatz/ModelsComputation/L7808_OddRecordClockTransfer/Proof.lean -- proof of
claim L7808.

Wiki claim: wiki/theory/models_computation/pair_trace/L7808_odd_record_clock_transfer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* First hits one step forward: at a noncyclic `x` every source hitting `x`
  first hits `Tx` one step later (`firstHit_T`), the clock is multiplied by
  `c(x)` (`hitClock_T`) and the age rises by exactly `rho` (`age_T`,
  `recordCount_succ`).
* Coercivity: positive carry (L7800) bounds each summand by `x^2/y^2`
  (`demand_le`), the self-source gives `x^(-2) <= f_a` (`inv_sq_le_fPot`),
  and `f_a(y)^(-1/4) <= sqrt y` gives the charge bound (`tsum_charge_le`).
  Value growth `x + 1 <= (3/2)^age (y + 1)` for both clocks (`odd_growth`,
  `record_growth`) makes the age of a fixed source tend to infinity with
  the endpoint, and dominated convergence gives `f_a -> 0`
  (`tendsto_fPot`).
* Exact extension: pointwise the demand at `Tx` splits into the shifted
  demand at `x` and the outside summand (`demand_T_split`), which gives
  `f_a(Tx) = g^2 (f_a - d_a) + B_a` (`extension`); even edges pay nothing
  (`dPot_even`); the Bellman form is a rearrangement (`bellman_iff`).
* Odd edges: the halving sources `2^k Tx` never hit `x`, have age `0` and
  clocks `2^(-k)`, so `B_a >= 4/(3 (Tx)^2)` (`four_thirds_le_tsum_outside`,
  `sixteen_27`); for noncyclic `Tx` the outside sources are the self-source
  and the basin of `2Tx = 3x+1` (`outside_split`, `bPot_formula`).
* Harmonic schedule: sourcewise, one odd-edge payment is dominated by its own
  slack once `2^y >= x` (`harmonic_paid_le`, with `1/(x+1) <= 1 - g^6`
  in `one_sub_g_pow_six`); the height fact `2^y >= x` for every source
  hitting an odd noncyclic `x < 2^200000` is the finite certificate: each
  source `3 <= y < 200000` is followed until its orbit first drops below `y`,
  checking that every odd value is below `2^y` (`prefOK`, kernel-checked in
  chunks `cert_0`, ..., `cert_19`), and strong induction on `y` continues
  the orbit from the smaller point (`orbit_odd_lt`, `hit_le_pow`).
-/
import Collatz.ModelsComputation.L7808_OddRecordClockTransfer.Statement
import Collatz.ModelsComputation.L7800_FirstHitPotential.Proof

namespace Collatz.L7808

open Filter Collatz.L7800

/-! First hits one step forward -/

theorem firstHit_T {x y : ℕ} (hx : Noncyclic x) (h : ∃ m, collatzT^[m] y = x) :
    firstHit (collatzT x) y = firstHit x y + 1 := by
  have hτ := firstHit_spec h
  have hT : collatzT^[firstHit x y + 1] y = collatzT x := by
    rw [Function.iterate_succ_apply', hτ]
  have hex : ∃ m, collatzT^[m] y = collatzT x := ⟨_, hT⟩
  have hle := firstHit_le hT
  have hs := firstHit_spec hex
  by_contra hne
  have hlt : firstHit (collatzT x) y < firstHit x y + 1 := lt_of_le_of_ne hle hne
  set s := firstHit (collatzT x) y with hsdef
  have h1 : collatzT^[firstHit x y - s] (collatzT x) = x := by
    rw [← hs, ← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
    exact hτ
  apply hx (firstHit x y - s + 1) (by omega)
  rw [Function.iterate_succ_apply]
  exact h1

theorem hits_T {x y : ℕ} (h : ∃ m, collatzT^[m] y = x) :
    ∃ m, collatzT^[m] y = collatzT x := by
  refine ⟨firstHit x y + 1, ?_⟩
  rw [Function.iterate_succ_apply', firstHit_spec h]

theorem hitClock_T {x y : ℕ} (hx : Noncyclic x) (h : ∃ m, collatzT^[m] y = x) :
    hitClock (collatzT x) y = stepFactor x * hitClock x y := by
  rw [hitClock_of_hit (hits_T h), hitClock_of_hit h, firstHit_T hx h,
    clockAt_succ (firstHit_spec h)]

/-! Running maxima and records -/

theorem le_runMax {y j m : ℕ} (hj : j ≤ m) : collatzT^[j] y ≤ runMax y m :=
  Finset.le_sup (f := fun i => collatzT^[i] y) (Finset.mem_range.mpr (Nat.lt_succ_of_le hj))

theorem runMax_lt_iff {y m v : ℕ} : runMax y m < v ↔ ∀ j ≤ m, collatzT^[j] y < v := by
  rcases Nat.eq_zero_or_pos v with rfl | hv
  · simp only [not_lt_zero, false_iff, not_forall]
    exact ⟨0, Nat.zero_le _, by simp⟩
  · unfold runMax
    rw [Finset.sup_lt_iff hv]
    simp

theorem recordCount_succ (y m : ℕ) :
    recordCount y (m + 1) =
      recordCount y m + if runMax y m < collatzT^[m + 1] y then 1 else 0 := by
  unfold recordCount
  have hI : Finset.Icc 1 (m + 1) = insert (m + 1) (Finset.Icc 1 m) := by
    ext i
    simp only [Finset.mem_Icc, Finset.mem_insert]
    omega
  rw [hI, Finset.filter_insert]
  have hiff : (∀ j < m + 1, collatzT^[j] y < collatzT^[m + 1] y) ↔
      runMax y m < collatzT^[m + 1] y := by
    rw [runMax_lt_iff]
    exact ⟨fun h j hj => h j (Nat.lt_succ_of_le hj), fun h j hj => h j (Nat.le_of_lt_succ hj)⟩
  by_cases hc : runMax y m < collatzT^[m + 1] y
  · have h1 := hiff.mpr hc
    rw [if_pos h1, if_pos hc, Finset.card_insert_of_notMem (by simp)]
  · have h1 : ¬ ∀ j < m + 1, collatzT^[j] y < collatzT^[m + 1] y := fun h => hc (hiff.mp h)
    rw [if_neg h1, if_neg hc, add_zero]

theorem age_T {a : Clock} {x y : ℕ} (hx : Noncyclic x) (h : ∃ m, collatzT^[m] y = x) :
    age a (collatzT x) y = age a x y + rho a x y := by
  have hτ := firstHit_spec h
  cases a with
  | O =>
    simp only [age, rho]
    rw [firstHit_T hx h, oddCount_succ, hτ]
  | R =>
    simp only [age, rho]
    rw [firstHit_T hx h, recordCount_succ, Function.iterate_succ_apply', hτ]

/-! Growth of the value along an orbit, per clock -/

theorem two_T_succ_le (z : ℕ) : 2 * (collatzT z + 1) ≤ 3 * (z + 1) := by
  rcases Nat.mod_two_eq_zero_or_one z with h | h
  · have := two_mul_T_even h; omega
  · have := two_mul_T_odd h; omega

theorem odd_growth (y m : ℕ) :
    (collatzT^[m] y + 1) * 2 ^ oddCount y m ≤ 3 ^ oddCount y m * (y + 1) := by
  induction m with
  | zero => simp [oddCount]
  | succ m ih =>
    rw [oddCount_succ, Function.iterate_succ_apply']
    generalize collatzT^[m] y = z at ih ⊢
    generalize oddCount y m = o at ih ⊢
    rcases Nat.mod_two_eq_zero_or_one z with h | h
    · have h1 := two_mul_T_even h
      have : ¬ z % 2 = 1 := by omega
      simp only [this, ite_false, add_zero]
      have h2 : collatzT z + 1 ≤ z + 1 := by omega
      exact (Nat.mul_le_mul_right _ h2).trans ih
    · have h1 := two_mul_T_odd h
      simp only [h, ite_true, pow_succ]
      nlinarith [Nat.zero_le (2 ^ o), Nat.zero_le (3 ^ o)]

theorem runMax_succ (y m : ℕ) :
    runMax y (m + 1) = max (runMax y m) (collatzT^[m + 1] y) := by
  unfold runMax
  rw [Finset.range_add_one (n := m + 1), Finset.sup_insert, max_comm]

theorem runMax_zero (y : ℕ) : runMax y 0 = y := by
  simp [runMax]

theorem record_growth (y m : ℕ) :
    (runMax y m + 1) * 2 ^ recordCount y m ≤ 3 ^ recordCount y m * (y + 1) := by
  induction m with
  | zero => simp [runMax_zero, recordCount]
  | succ m ih =>
    rw [recordCount_succ, runMax_succ]
    by_cases hc : runMax y m < collatzT^[m + 1] y
    · simp only [hc, ↓reduceIte]
      rw [max_eq_right hc.le, pow_succ, pow_succ]
      have h1 : collatzT^[m] y ≤ runMax y m := le_runMax (Nat.le_refl m)
      have h2 := two_T_succ_le (collatzT^[m] y)
      rw [← Function.iterate_succ_apply' (f := collatzT)] at h2
      nlinarith [Nat.zero_le (2 ^ recordCount y m), Nat.zero_le (3 ^ recordCount y m)]
    · simp only [hc, ↓reduceIte, add_zero]
      rw [max_eq_left (not_lt.mp hc)]
      exact ih

theorem age_growth {a : Clock} {x y : ℕ} (h : ∃ m, collatzT^[m] y = x) :
    (x + 1) * 2 ^ age a x y ≤ 3 ^ age a x y * (y + 1) := by
  have hτ := firstHit_spec h
  cases a with
  | O =>
    have := odd_growth y (firstHit x y)
    rw [hτ] at this
    exact this
  | R =>
    have := record_growth y (firstHit x y)
    have hx : x ≤ runMax y (firstHit x y) := by
      have := le_runMax (y := y) (j := firstHit x y) (m := firstHit x y) le_rfl
      rwa [hτ] at this
    exact (Nat.mul_le_mul_right _ (Nat.succ_le_succ hx)).trans this

/-! The summands -/

theorem q_le_one {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) {y : ℕ} (hy : 0 < y) (j : ℕ) :
    q y j ≤ 1 := by
  obtain ⟨h0, _, hanti, _⟩ := hq y hy
  have := hanti (Nat.zero_le j)
  rwa [h0] at this

theorem demand_nonneg {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) {y : ℕ}
    (hy : 0 < y) : 0 ≤ demand q a x y :=
  mul_nonneg (sq_nonneg _) ((hq y hy).2.1 _)

theorem hit_sq_le {x y : ℕ} (hy : 0 < y) :
    hitClock x y ^ 2 ≤ (x : ℝ) ^ 2 * (((y : ℕ) : ℝ) ^ 2)⁻¹ := by
  have h := pow_le_pow_left₀ (hitClock_nonneg x y) (hitClock_le (x := x) hy) 2
  calc hitClock x y ^ 2 ≤ ((x : ℝ) / ((y : ℕ) : ℝ)) ^ 2 := h
    _ = _ := by rw [div_pow, div_eq_mul_inv]

theorem demand_le {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) {y : ℕ}
    (hy : 0 < y) : demand q a x y ≤ (x : ℝ) ^ 2 * (((y : ℕ) : ℝ) ^ 2)⁻¹ :=
  (mul_le_of_le_one_right (sq_nonneg _) (q_le_one hq hy _)).trans (hit_sq_le hy)

theorem summable_inv_sq : Summable (fun y : ℕ+ => (((y : ℕ) : ℝ) ^ 2)⁻¹) := by
  refine (summable_pnat_rpow (p := 2) (by norm_num)).congr fun y => ?_
  rw [Real.rpow_neg (Nat.cast_nonneg _), Real.rpow_two]

theorem tsum_inv_sq : ∑' y : ℕ+, (((y : ℕ) : ℝ) ^ 2)⁻¹ = (riemannZeta 2).re := by
  have h := zeta_re_eq (p := 2) (by norm_num)
  rw [show (((2 : ℝ)) : ℂ) = 2 by norm_num] at h
  rw [h]
  refine tsum_congr fun y => ?_
  rw [Real.rpow_neg (Nat.cast_nonneg _), Real.rpow_two]

theorem summable_demand {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) :
    Summable (fun y : ℕ+ => demand q a x (y : ℕ)) :=
  Summable.of_nonneg_of_le (fun y => demand_nonneg hq a x y.pos)
    (fun y => demand_le hq a x y.pos) (summable_inv_sq.mul_left _)

theorem self_demand {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ} (hx : 0 < x) :
    demand q a x x = 1 := by
  have h0 : firstHit x x = 0 := Nat.le_zero.mp (firstHit_le (m := 0) rfl)
  have hage : age a x x = 0 := by
    cases a <;> simp [age, h0, oddCount, recordCount]
  unfold demand
  rw [hitClock_self, hage, (hq x hx).1]
  norm_num

theorem inv_sq_le_fPot {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ} (hx : 0 < x) :
    ((x : ℝ) ^ 2)⁻¹ ≤ fPot q a x := by
  have hx0 : (0 : ℝ) < (x : ℝ) ^ 2 := by positivity
  have h := (summable_demand hq a x).le_tsum (⟨x, hx⟩ : ℕ+)
    (fun j _ => demand_nonneg hq a x j.pos)
  have h2 : (1 : ℝ) ≤ ∑' y : ℕ+, demand q a x (y : ℕ) :=
    (self_demand hq a hx).symm.le.trans h
  unfold fPot
  rw [inv_eq_one_div]
  exact div_le_div_of_nonneg_right h2 hx0.le

theorem fPot_le_zeta {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ} (hx : 0 < x) :
    fPot q a x ≤ (riemannZeta 2).re := by
  have hx0 : (0 : ℝ) < (x : ℝ) ^ 2 := by positivity
  unfold fPot
  rw [div_le_iff₀ hx0, ← tsum_inv_sq]
  have := Summable.tsum_le_tsum (fun y : ℕ+ => demand_le hq a x y.pos)
    (summable_demand hq a x) (summable_inv_sq.mul_left ((x : ℝ) ^ 2))
  rw [tsum_mul_left] at this
  linarith

/-! Decay of `f_a` -/

theorem demand_div_le {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x y : ℕ} (hx : 0 < x)
    (hy : 0 < y) : demand q a x y / (x : ℝ) ^ 2 ≤ (((y : ℕ) : ℝ) ^ 2)⁻¹ * q y (age a x y) := by
  have hx0 : (0 : ℝ) < (x : ℝ) ^ 2 := by positivity
  rw [div_le_iff₀ hx0]
  have h := mul_le_mul_of_nonneg_right (hit_sq_le (x := x) hy) ((hq y hy).2.1 (age a x y))
  unfold demand
  calc hitClock x y ^ 2 * q y (age a x y)
      ≤ (x : ℝ) ^ 2 * (((y : ℕ) : ℝ) ^ 2)⁻¹ * q y (age a x y) := h
    _ = (((y : ℕ) : ℝ) ^ 2)⁻¹ * q y (age a x y) * (x : ℝ) ^ 2 := by ring

theorem age_ge {a : Clock} {x y N : ℕ} (h : ∃ m, collatzT^[m] y = x)
    (hx : 3 ^ N * (y + 1) ≤ x) : N ≤ age a x y := by
  by_contra hlt
  have hlt := not_le.mp hlt
  have h1 := age_growth (a := a) h
  have h2 : x + 1 ≤ (x + 1) * 2 ^ age a x y :=
    Nat.le_mul_of_pos_right _ ((Nat.pos_of_ne_zero (by positivity)))
  have h3 : 3 ^ age a x y ≤ 3 ^ N := Nat.pow_le_pow_right (by norm_num) hlt.le
  have h4 : 3 ^ age a x y * (y + 1) ≤ 3 ^ N * (y + 1) := Nat.mul_le_mul_right _ h3
  omega

theorem demand_eq_zero_of_not_hit {q : ℕ → ℕ → ℝ} (a : Clock) {x y : ℕ}
    (h : ¬ ∃ m, collatzT^[m] y = x) : demand q a x y = 0 := by
  unfold demand
  rw [hitClock_of_not_hit h]
  norm_num

theorem tendsto_fPot {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) :
    Tendsto (fPot q a) atTop (nhds 0) := by
  have h : fPot q a = fun x => ∑' y : ℕ+, demand q a x (y : ℕ) / (x : ℝ) ^ 2 := by
    funext x
    unfold fPot
    rw [tsum_div_const]
  rw [h]
  have h0 : (0 : ℝ) = ∑' y : ℕ+, (0 : ℝ) := by simp
  rw [h0]
  refine tendsto_tsum_of_dominated_convergence
    (bound := fun y : ℕ+ => (((y : ℕ) : ℝ) ^ 2)⁻¹) summable_inv_sq (fun y => ?_) ?_
  · rw [tendsto_order]
    refine ⟨fun c hc => ?_, fun ε hε => ?_⟩
    · filter_upwards [eventually_gt_atTop 0] with x hx
      exact lt_of_lt_of_le hc (div_nonneg (demand_nonneg hq a x y.pos) (by positivity))
    · have hy0 : (0 : ℝ) < (((y : ℕ) : ℝ) ^ 2)⁻¹ := by
        have : (0 : ℝ) < ((y : ℕ) : ℝ) := by exact_mod_cast y.pos
        positivity
      have hev := (hq y y.pos).2.2.2.eventually (gt_mem_nhds (div_pos hε hy0))
      obtain ⟨N, hN⟩ := hev.exists
      filter_upwards [eventually_ge_atTop (3 ^ N * ((y : ℕ) + 1)), eventually_gt_atTop 0]
        with x hx hx0
      by_cases hit : ∃ m, collatzT^[m] y = x
      · have hage := age_ge (a := a) hit hx
        have h1 := demand_div_le hq a hx0 y.pos
        have h2 : q y (age a x y) ≤ q y N := (hq y y.pos).2.2.1 hage
        have h3 : (((y : ℕ) : ℝ) ^ 2)⁻¹ * q y (age a x y) < ε := by
          calc (((y : ℕ) : ℝ) ^ 2)⁻¹ * q y (age a x y)
              ≤ (((y : ℕ) : ℝ) ^ 2)⁻¹ * q y N := mul_le_mul_of_nonneg_left h2 hy0.le
            _ < (((y : ℕ) : ℝ) ^ 2)⁻¹ * (ε / (((y : ℕ) : ℝ) ^ 2)⁻¹) :=
                mul_lt_mul_of_pos_left hN hy0
            _ = ε := by field_simp
        exact lt_of_le_of_lt h1 h3
      · rw [demand_eq_zero_of_not_hit a hit, zero_div]
        exact hε
  · filter_upwards [eventually_gt_atTop 0] with x hx y
    rw [Real.norm_eq_abs, abs_of_nonneg (div_nonneg (demand_nonneg hq a x y.pos) (by positivity))]
    exact (demand_div_le hq a hx y.pos).trans
      (mul_le_of_le_one_right (by positivity) (q_le_one hq y.pos _))

/-! The charge bound -/

theorem fPot_pow_div_le {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {y : ℕ+} :
    fPot q a (y : ℕ) ^ (-(1 / 4 : ℝ)) / ((y : ℕ) : ℝ) ^ 2 ≤ ((y : ℕ) : ℝ) ^ (-(3 / 2 : ℝ)) := by
  have hy0 : (0 : ℝ) < ((y : ℕ) : ℝ) := by exact_mod_cast y.pos
  have h1 := inv_sq_le_fPot hq a y.pos
  have hpos : (0 : ℝ) < (((y : ℕ) : ℝ) ^ 2)⁻¹ := by positivity
  have h2 := Real.rpow_le_rpow_of_nonpos hpos h1 (show -(1 / 4 : ℝ) ≤ 0 by norm_num)
  have h3 : ((((y : ℕ) : ℝ) ^ 2)⁻¹) ^ (-(1 / 4 : ℝ)) = ((y : ℕ) : ℝ) ^ (1 / 2 : ℝ) := by
    rw [← Real.rpow_natCast, ← Real.rpow_neg (by positivity), ← Real.rpow_mul hy0.le]
    norm_num
  rw [h3] at h2
  have h4 : ((y : ℕ) : ℝ) ^ (-(3 / 2 : ℝ)) = ((y : ℕ) : ℝ) ^ (1 / 2 : ℝ) / ((y : ℕ) : ℝ) ^ 2 := by
    rw [show (-(3 / 2 : ℝ)) = 1 / 2 - (2 : ℕ) by norm_num, Real.rpow_sub hy0, Real.rpow_natCast]
  rw [h4]
  exact div_le_div_of_nonneg_right h2 (by positivity)

theorem summable_charge {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) :
    Summable (fun y : ℕ+ => fPot q a (y : ℕ) ^ (-(1 / 4 : ℝ)) / ((y : ℕ) : ℝ) ^ 2) := by
  refine Summable.of_nonneg_of_le (fun y => ?_) (fun y => fPot_pow_div_le hq a)
    (summable_pnat_rpow (by norm_num))
  have : (0 : ℝ) ≤ fPot q a (y : ℕ) := (le_trans (by positivity) (inv_sq_le_fPot hq a y.pos))
  exact div_nonneg (Real.rpow_nonneg this _) (by positivity)

theorem tsum_charge_le {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) :
    ∑' y : ℕ+, fPot q a (y : ℕ) ^ (-(1 / 4 : ℝ)) / ((y : ℕ) : ℝ) ^ 2 ≤
      (riemannZeta (((3 / 2 : ℝ)) : ℂ)).re := by
  rw [zeta_re_eq (by norm_num)]
  exact Summable.tsum_le_tsum (fun y => fPot_pow_div_le hq a) (summable_charge hq a)
    (summable_pnat_rpow (by norm_num))

/-! The extension identity -/

/-- The summand `h_x(y)^2 q_y(a_x(y) + rho)` of the demand after the step. -/
noncomputable def shifted (q : ℕ → ℕ → ℝ) (a : Clock) (x y : ℕ) : ℝ :=
  hitClock x y ^ 2 * q y (age a x y + rho a x y)

theorem demand_sub_paid (q : ℕ → ℕ → ℝ) (a : Clock) (x y : ℕ) :
    demand q a x y - paid q a x y = shifted q a x y := by
  unfold demand paid shifted
  ring

theorem demand_T_split {q : ℕ → ℕ → ℝ} (a : Clock) {x : ℕ} (hx : Noncyclic x) (y : ℕ) :
    demand q a (collatzT x) y = stepFactor x ^ 2 * shifted q a x y + outside q a x y := by
  classical
  by_cases hit : ∃ m, collatzT^[m] y = x
  · have h1 : outside q a x y = 0 := by
      unfold outside
      rw [if_pos hit]
    rw [h1, add_zero]
    unfold demand shifted
    rw [hitClock_T hx hit, age_T hx hit]
    ring
  · have h1 : outside q a x y = demand q a (collatzT x) y := by
      unfold outside
      rw [if_neg hit]
    have h2 : shifted q a x y = 0 := by
      unfold shifted
      rw [hitClock_of_not_hit hit]
      norm_num
    rw [h1, h2]
    ring

theorem shifted_nonneg {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) {y : ℕ}
    (hy : 0 < y) : 0 ≤ shifted q a x y :=
  mul_nonneg (sq_nonneg _) ((hq y hy).2.1 _)

theorem shifted_le {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) {y : ℕ}
    (hy : 0 < y) : shifted q a x y ≤ (x : ℝ) ^ 2 * (((y : ℕ) : ℝ) ^ 2)⁻¹ :=
  (mul_le_of_le_one_right (sq_nonneg _) (q_le_one hq hy _)).trans (hit_sq_le hy)

theorem summable_shifted {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) :
    Summable (fun y : ℕ+ => shifted q a x (y : ℕ)) :=
  Summable.of_nonneg_of_le (fun y => shifted_nonneg hq a x y.pos)
    (fun y => shifted_le hq a x y.pos) (summable_inv_sq.mul_left _)

theorem paid_nonneg {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) {y : ℕ}
    (hy : 0 < y) : 0 ≤ paid q a x y :=
  mul_nonneg (sq_nonneg _) (sub_nonneg.mpr ((hq y hy).2.2.1 (Nat.le_add_right _ _)))

theorem paid_le_demand {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) {y : ℕ}
    (hy : 0 < y) : paid q a x y ≤ demand q a x y := by
  have := demand_sub_paid q a x y
  have := shifted_nonneg hq a x hy
  linarith

theorem summable_paid {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) :
    Summable (fun y : ℕ+ => paid q a x (y : ℕ)) :=
  Summable.of_nonneg_of_le (fun y => paid_nonneg hq a x y.pos)
    (fun y => paid_le_demand hq a x y.pos) (summable_demand hq a x)

theorem outside_nonneg {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) {y : ℕ}
    (hy : 0 < y) : 0 ≤ outside q a x y := by
  classical
  unfold outside
  split_ifs
  · exact le_rfl
  · exact demand_nonneg hq a _ hy

theorem outside_le_demand {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) {y : ℕ}
    (hy : 0 < y) : outside q a x y ≤ demand q a (collatzT x) y := by
  classical
  unfold outside
  split_ifs
  · exact demand_nonneg hq a _ hy
  · exact le_rfl

theorem summable_outside {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) (x : ℕ) :
    Summable (fun y : ℕ+ => outside q a x (y : ℕ)) :=
  Summable.of_nonneg_of_le (fun y => outside_nonneg hq a x y.pos)
    (fun y => outside_le_demand hq a x y.pos) (summable_demand hq a _)

theorem cast_T_pos' {x : ℕ} (hx : 0 < x) : (0 : ℝ) < (collatzT x : ℝ) := cast_T_pos hx

theorem extension {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ} (hx0 : 0 < x)
    (hx : Noncyclic x) :
    fPot q a (collatzT x) = g x ^ 2 * (fPot q a x - dPot q a x) + bPot q a x := by
  have hz : (0 : ℝ) < (collatzT x : ℝ) := cast_T_pos hx0
  have hxr : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx0
  have e1 : ∑' y : ℕ+, demand q a (collatzT x) (y : ℕ) =
      stepFactor x ^ 2 * ∑' y : ℕ+, shifted q a x (y : ℕ) +
        ∑' y : ℕ+, outside q a x (y : ℕ) := by
    rw [tsum_congr (fun y : ℕ+ => demand_T_split (q := q) a hx (y : ℕ)),
      Summable.tsum_add ((summable_shifted hq a x).mul_left _) (summable_outside hq a x),
      tsum_mul_left]
  have e2 : ∑' y : ℕ+, demand q a x (y : ℕ) - ∑' y : ℕ+, paid q a x (y : ℕ) =
      ∑' y : ℕ+, shifted q a x (y : ℕ) := by
    rw [← Summable.tsum_sub (summable_demand hq a x) (summable_paid hq a x)]
    exact tsum_congr (fun y : ℕ+ => demand_sub_paid q a x (y : ℕ))
  have e3 : fPot q a x - dPot q a x = (∑' y : ℕ+, shifted q a x (y : ℕ)) / (x : ℝ) ^ 2 := by
    unfold fPot dPot
    rw [← sub_div, e2]
  rw [e3]
  unfold fPot bPot g
  rw [e1]
  field_simp

theorem rho_eq_zero_of_even (a : Clock) {x y : ℕ} (hx0 : 0 < x) (hx : x % 2 = 0)
    (hit : ∃ m, collatzT^[m] y = x) : rho a x y = 0 := by
  cases a with
  | O => simp [rho, hx]
  | R =>
    have hτ := firstHit_spec hit
    have h1 : x ≤ runMax y (firstHit x y) := by
      have := le_runMax (y := y) (j := firstHit x y) (m := firstHit x y) le_rfl
      rwa [hτ] at this
    have h2 := two_mul_T_even hx
    have : ¬ runMax y (firstHit x y) < collatzT x := by omega
    simp [rho, this]

theorem paid_eq_zero_of_even {q : ℕ → ℕ → ℝ} (a : Clock) {x : ℕ} (hx0 : 0 < x)
    (hx : x % 2 = 0) (y : ℕ) : paid q a x y = 0 := by
  by_cases hit : ∃ m, collatzT^[m] y = x
  · unfold paid
    rw [rho_eq_zero_of_even a hx0 hx hit, add_zero, sub_self, mul_zero]
  · unfold paid
    rw [hitClock_of_not_hit hit]
    norm_num

theorem dPot_even {q : ℕ → ℕ → ℝ} (a : Clock) {x : ℕ} (hx0 : 0 < x) (hx : x % 2 = 0) :
    dPot q a x = 0 := by
  unfold dPot
  rw [tsum_congr (fun y : ℕ+ => paid_eq_zero_of_even (q := q) a hx0 hx (y : ℕ))]
  simp

/-! Halving sources -/

theorem two_pow_succ_mul_mod {n w : ℕ} : (2 ^ (n + 1) * w) % 2 = 0 := by
  rw [show 2 ^ (n + 1) * w = 2 * (2 ^ n * w) by ring]
  exact Nat.mul_mod_right _ _

theorem T_two_pow_mul {n w : ℕ} : collatzT (2 ^ (n + 1) * w) = 2 ^ n * w := by
  rw [collatzT_of_even two_pow_succ_mul_mod, show 2 ^ (n + 1) * w = 2 * (2 ^ n * w) by ring]
  exact Nat.mul_div_cancel_left _ (by norm_num)

theorem iter_halving {w n i : ℕ} (hi : i ≤ n) :
    collatzT^[i] (2 ^ n * w) = 2 ^ (n - i) * w := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply', ih (by omega)]
    have : n - i = (n - (i + 1)) + 1 := by omega
    rw [this, T_two_pow_mul]

theorem iter_halving_self {w n : ℕ} : collatzT^[n] (2 ^ n * w) = w := by
  simpa using iter_halving (w := w) (n := n) (i := n) le_rfl

theorem firstHit_halving {w k : ℕ} (hw : 0 < w) : firstHit w (2 ^ k * w) = k := by
  have hle : firstHit w (2 ^ k * w) ≤ k := firstHit_le iter_halving_self
  have hs := firstHit_spec (x := w) (y := 2 ^ k * w) ⟨k, iter_halving_self⟩
  by_contra hne
  have hlt : firstHit w (2 ^ k * w) < k := lt_of_le_of_ne hle hne
  rw [iter_halving hlt.le] at hs
  have h1 : 2 ≤ 2 ^ (k - firstHit w (2 ^ k * w)) := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ _ := Nat.pow_le_pow_right (by norm_num) (by omega)
  nlinarith

theorem oddCount_halving {w k : ℕ} : oddCount (2 ^ k * w) k = 0 := by
  unfold oddCount
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro i hi
  rw [Finset.mem_range] at hi
  rw [iter_halving hi.le]
  have : 2 ^ (k - i) * w % 2 = 0 := by
    have : k - i = (k - i - 1) + 1 := by omega
    rw [this]
    exact two_pow_succ_mul_mod
  omega

theorem recordCount_halving {w k : ℕ} (hw : 0 < w) : recordCount (2 ^ k * w) k = 0 := by
  unfold recordCount
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro i hi
  rw [Finset.mem_Icc] at hi
  intro hrec
  have h1 := hrec (i - 1) (by omega)
  rw [iter_halving (by omega), iter_halving (by omega)] at h1
  have : k - (i - 1) = (k - i) + 1 := by omega
  rw [this, pow_succ] at h1
  have : 0 < 2 ^ (k - i) * w := by positivity
  nlinarith

theorem age_halving (a : Clock) {w k : ℕ} (hw : 0 < w) : age a w (2 ^ k * w) = 0 := by
  cases a with
  | O => simp only [age]; rw [firstHit_halving hw, oddCount_halving]
  | R => simp only [age]; rw [firstHit_halving hw, recordCount_halving hw]

theorem hitClock_halving {w k : ℕ} (hw : 0 < w) : hitClock w (2 ^ k * w) = 1 / 2 ^ k := by
  rw [hitClock_of_hit ⟨k, iter_halving_self⟩, firstHit_halving hw]
  unfold clockAt
  rw [oddCount_halving]
  simp

/-! The lower bound on `B_a` at an odd point -/

theorem T_gt_of_odd {x : ℕ} (hx : x % 2 = 1) : x < collatzT x := by
  have := two_mul_T_odd hx
  omega

theorem halving_not_hit {x k : ℕ} (hxodd : x % 2 = 1) (hx : Noncyclic x) :
    ¬ ∃ m, collatzT^[m] (2 ^ k * collatzT x) = x := by
  rintro ⟨m, hm⟩
  have hlt := T_gt_of_odd hxodd
  by_cases hmk : m ≤ k
  · rw [iter_halving hmk] at hm
    have : collatzT x ≤ 2 ^ (k - m) * collatzT x :=
      Nat.le_mul_of_pos_left _ (Nat.pos_of_ne_zero (by positivity))
    omega
  · have h1 : collatzT^[m - k] (collatzT x) = x := by
      have : m = (m - k) + k := by omega
      rw [← iter_halving_self (w := collatzT x) (n := k), ← Function.iterate_add_apply,
        ← this]
      exact hm
    apply hx (m - k + 1) (by omega)
    rw [Function.iterate_succ_apply]
    exact h1

theorem halving_outside {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ} (hx0 : 0 < x)
    (hxodd : x % 2 = 1) (hx : Noncyclic x) (k : ℕ) :
    outside q a x (2 ^ k * collatzT x) = (1 / 4 : ℝ) ^ k := by
  classical
  have hz := T_pos hx0
  have hpos : 0 < 2 ^ k * collatzT x := by positivity
  unfold outside
  rw [if_neg (halving_not_hit hxodd hx)]
  unfold demand
  rw [hitClock_halving hz, age_halving a hz, (hq _ hpos).1, mul_one, div_pow, one_pow,
    ← pow_mul, mul_comm, pow_mul]
  norm_num
  rw [one_div, inv_pow]

theorem four_thirds_le_tsum_outside {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ}
    (hx0 : 0 < x) (hxodd : x % 2 = 1) (hx : Noncyclic x) :
    4 / 3 ≤ ∑' y : ℕ+, outside q a x (y : ℕ) := by
  have hz := T_pos hx0
  let e : ℕ → ℕ+ := fun k => ⟨2 ^ k * collatzT x, by positivity⟩
  have he : Function.Injective e := by
    intro i j hij
    have h : 2 ^ i * collatzT x = 2 ^ j * collatzT x := congrArg PNat.val hij
    exact Nat.pow_right_injective (le_refl 2) (Nat.eq_of_mul_eq_mul_right hz h)
  have h1 := tsum_comp_le_tsum_of_inj (summable_outside hq a x)
    (fun y => outside_nonneg hq a x y.pos) he
  have h2 : (fun y : ℕ+ => outside q a x (y : ℕ)) ∘ e = fun k : ℕ => (1 / 4 : ℝ) ^ k := by
    funext k
    exact halving_outside hq a hx0 hxodd hx k
  rw [h2, tsum_geometric_of_lt_one (by norm_num) (by norm_num)] at h1
  norm_num at h1
  linarith

theorem sixteen_27 {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ} (hx0 : 0 < x)
    (hxodd : x % 2 = 1) (hx : Noncyclic x) :
    16 / 27 ≤ (x : ℝ) ^ 2 * bPot q a x / g x ^ 2 := by
  have hz : (0 : ℝ) < (collatzT x : ℝ) := cast_T_pos hx0
  have hxr : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx0
  have hS := four_thirds_le_tsum_outside hq a hx0 hxodd hx
  have hg : g x = 3 / 2 * (x : ℝ) / (collatzT x : ℝ) := by
    unfold g stepFactor
    have : ¬ x % 2 = 0 := by omega
    simp [this]
  unfold bPot
  rw [hg]
  have : (x : ℝ) ^ 2 * ((∑' y : ℕ+, outside q a x (y : ℕ)) / (collatzT x : ℝ) ^ 2) /
      (3 / 2 * (x : ℝ) / (collatzT x : ℝ)) ^ 2 =
      4 / 9 * ∑' y : ℕ+, outside q a x (y : ℕ) := by
    field_simp
    ring
  rw [this]
  linarith

/-! The formula for `B_a` at an odd point with noncyclic successor -/

theorem T_two_mul {w : ℕ} : collatzT (2 * w) = w := by
  simpa using T_two_pow_mul (n := 0) (w := w)

theorem noncyclic_double {z : ℕ} (hz : Noncyclic z) : Noncyclic (2 * z) := by
  intro k hk h
  apply hz k hk
  have h1 : collatzT^[k] z = collatzT (collatzT^[k] (2 * z)) := by
    rw [← Function.iterate_succ_apply' (f := collatzT), Function.iterate_succ_apply,
      T_two_mul]
  rw [h1, h, T_two_mul]

theorem not_hit_succ {x z : ℕ} (hxz : collatzT x = z) (hx : Noncyclic x) :
    ¬ ∃ m, collatzT^[m] z = x := by
  rintro ⟨m, hm⟩
  apply hx (m + 1) (by omega)
  rw [Function.iterate_succ_apply, hxz]
  exact hm

theorem not_hit_double {z : ℕ} (hz : Noncyclic z) : ¬ ∃ m, collatzT^[m] z = 2 * z :=
  not_hit_succ T_two_mul (noncyclic_double hz)

theorem not_hit_both {x y : ℕ} (hxodd : x % 2 = 1) (hz : Noncyclic (collatzT x)) :
    ¬ ((∃ m, collatzT^[m] y = x) ∧ ∃ m, collatzT^[m] y = 2 * collatzT x) := by
  rintro ⟨⟨m1, h1⟩, ⟨m2, h2⟩⟩
  have hpar : x ≠ 2 * collatzT x := by omega
  rcases le_total m1 m2 with hle | hle
  · have h3 : collatzT^[m2 - m1] x = 2 * collatzT x := by
      have h4 := h2
      rw [show m2 = (m2 - m1) + m1 by omega, Function.iterate_add_apply, h1] at h4
      exact h4
    have hd : m2 - m1 ≠ 0 := fun h0 => hpar (by rw [h0] at h3; simpa using h3)
    obtain ⟨d, hd'⟩ := Nat.exists_eq_succ_of_ne_zero hd
    rw [hd', Function.iterate_succ_apply] at h3
    apply hz (d + 1) (by omega)
    rw [Function.iterate_succ_apply', h3, T_two_mul]
  · have h3 : collatzT^[m1 - m2] (2 * collatzT x) = x := by
      have h4 := h1
      rw [show m1 = (m1 - m2) + m2 by omega, Function.iterate_add_apply, h2] at h4
      exact h4
    have hd : m1 - m2 ≠ 0 := fun h0 => hpar (by rw [h0] at h3; simpa using h3.symm)
    obtain ⟨d, hd'⟩ := Nat.exists_eq_succ_of_ne_zero hd
    rw [hd', Function.iterate_succ_apply, T_two_mul] at h3
    apply hz (d + 1) (by omega)
    rw [Function.iterate_succ_apply', h3]

theorem hits_pred {x y : ℕ} (hxodd : x % 2 = 1) (hne : y ≠ collatzT x)
    (h : ∃ m, collatzT^[m] y = collatzT x) :
    (∃ m, collatzT^[m] y = x) ∨ ∃ m, collatzT^[m] y = 2 * collatzT x := by
  have hs := firstHit_spec h
  obtain ⟨s, hs'⟩ : ∃ s, firstHit (collatzT x) y = s + 1 := by
    apply Nat.exists_eq_succ_of_ne_zero
    intro h0
    rw [h0] at hs
    exact hne hs
  rw [hs', Function.iterate_succ_apply'] at hs
  have hx2 := two_mul_T_odd hxodd
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[s] y) with hw | hw
  · right
    have := two_mul_T_even hw
    rw [hs] at this
    exact ⟨s, by omega⟩
  · left
    have := two_mul_T_odd hw
    rw [hs] at this
    exact ⟨s, by omega⟩

theorem outside_split {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ} (hx0 : 0 < x)
    (hxodd : x % 2 = 1) (hx : Noncyclic x) (hz : Noncyclic (collatzT x)) {y : ℕ} (hy : 0 < y) :
    outside q a x y = (if y = collatzT x then 1 else 0) +
      demand q a (2 * collatzT x) y / 4 := by
  classical
  have hzpos := T_pos hx0
  have hd : demand q a (collatzT (2 * collatzT x)) y =
      stepFactor (2 * collatzT x) ^ 2 * shifted q a (2 * collatzT x) y +
        outside q a (2 * collatzT x) y :=
    demand_T_split a (noncyclic_double hz) y
  rw [T_two_mul] at hd
  by_cases hit : ∃ m, collatzT^[m] y = x
  · have h1 : outside q a x y = 0 := by
      unfold outside
      rw [if_pos hit]
    have h2 : ¬ ∃ m, collatzT^[m] y = 2 * collatzT x := fun h => not_hit_both hxodd hz ⟨hit, h⟩
    have h3 : y ≠ collatzT x := by
      rintro rfl
      exact not_hit_succ rfl hx hit
    rw [h1, if_neg h3, demand_eq_zero_of_not_hit a h2]
    norm_num
  · have h1 : outside q a x y = demand q a (collatzT x) y := by
      unfold outside
      rw [if_neg hit]
    rw [h1]
    by_cases hyz : y = collatzT x
    · have h2 : ¬ ∃ m, collatzT^[m] y = 2 * collatzT x := by
        rw [hyz]; exact not_hit_double hz
      rw [if_pos hyz, demand_eq_zero_of_not_hit a h2, hyz, self_demand hq a hzpos]
      norm_num
    · rw [if_neg hyz]
      by_cases hit2 : ∃ m, collatzT^[m] y = 2 * collatzT x
      · have h4 : outside q a (2 * collatzT x) y = 0 := by
          unfold outside
          rw [if_pos hit2]
        have h5 : stepFactor (2 * collatzT x) = 1 / 2 := by
          unfold stepFactor
          simp
        have h6 : shifted q a (2 * collatzT x) y = demand q a (2 * collatzT x) y := by
          unfold shifted demand
          rw [rho_eq_zero_of_even a (by omega) (by omega) hit2, add_zero]
        rw [h4, h5, h6] at hd
        rw [hd]
        ring
      · have h4 : ¬ ∃ m, collatzT^[m] y = collatzT x := fun h => by
          rcases hits_pred hxodd hyz h with h' | h'
          · exact hit h'
          · exact hit2 h'
        rw [demand_eq_zero_of_not_hit a h4, demand_eq_zero_of_not_hit a hit2]
        norm_num

theorem summable_indicator {z : ℕ} (hz : 0 < z) :
    Summable (fun y : ℕ+ => if (y : ℕ) = z then (1 : ℝ) else 0) := by
  obtain ⟨zp, hzp⟩ : ∃ zp : ℕ+, (zp : ℕ) = z := ⟨⟨z, hz⟩, rfl⟩
  refine summable_of_ne_finset_zero (s := {zp}) fun b hb => ?_
  have : (b : ℕ) ≠ z := fun h => hb (by rw [Finset.mem_singleton, PNat.eq (h.trans hzp.symm)])
  simp [this]

theorem tsum_indicator {z : ℕ} (hz : 0 < z) :
    ∑' y : ℕ+, (if (y : ℕ) = z then (1 : ℝ) else 0) = 1 := by
  obtain ⟨zp, hzp⟩ : ∃ zp : ℕ+, (zp : ℕ) = z := ⟨⟨z, hz⟩, rfl⟩
  rw [tsum_eq_single zp]
  · simp [hzp]
  · intro b hb
    have : (b : ℕ) ≠ z := fun h => hb (PNat.eq (h.trans hzp.symm))
    simp [this]

theorem bPot_formula {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ} (hx0 : 0 < x)
    (hxodd : x % 2 = 1) (hx : Noncyclic x) (hz : Noncyclic (collatzT x)) :
    bPot q a x = ((collatzT x : ℝ) ^ 2)⁻¹ + fPot q a (3 * x + 1) := by
  have hzpos := T_pos hx0
  have hzr : (0 : ℝ) < (collatzT x : ℝ) := by exact_mod_cast hzpos
  have e : 3 * x + 1 = 2 * collatzT x := (two_mul_T_odd hxodd).symm
  have hsum : ∑' y : ℕ+, outside q a x (y : ℕ) =
      1 + (∑' y : ℕ+, demand q a (2 * collatzT x) (y : ℕ)) / 4 := by
    rw [tsum_congr (fun y : ℕ+ => outside_split hq a hx0 hxodd hx hz y.pos),
      Summable.tsum_add (summable_indicator hzpos)
        ((summable_demand hq a (2 * collatzT x)).div_const 4),
      tsum_indicator hzpos, tsum_div_const]
  unfold bPot fPot
  rw [hsum, e]
  push_cast
  field_simp
  ring

/-! The Bellman inequality in its equivalent form -/

theorem bellman_iff {q : ℕ → ℕ → ℝ} (hq : IsSchedule q) (a : Clock) {x : ℕ} (hx0 : 0 < x)
    (hx : Noncyclic x) :
    g x ^ 8 * fPot q a x ≤ fPot q a (collatzT x) ↔
      (x : ℝ) ^ 2 * dPot q a x ≤
        (x : ℝ) ^ 2 * bPot q a x / g x ^ 2 + (1 - g x ^ 6) * ((x : ℝ) ^ 2 * fPot q a x) := by
  have hg := g_pos hx0
  rw [extension hq a hx0 hx]
  generalize g x = G at hg ⊢
  generalize fPot q a x = F
  generalize dPot q a x = D
  generalize bPot q a x = B
  have key : G ^ 2 * (F - D) + B - G ^ 8 * F = G ^ 2 * (B / G ^ 2 + (1 - G ^ 6) * F - D) := by
    field_simp
    ring
  have key2 : (x : ℝ) ^ 2 * B / G ^ 2 + (1 - G ^ 6) * ((x : ℝ) ^ 2 * F) - (x : ℝ) ^ 2 * D =
      (x : ℝ) ^ 2 * (B / G ^ 2 + (1 - G ^ 6) * F - D) := by
    field_simp
  constructor
  · intro h
    have h1 : 0 ≤ G ^ 2 * (B / G ^ 2 + (1 - G ^ 6) * F - D) := by
      rw [← key]; linarith
    have h2 := (mul_nonneg_iff_of_pos_left (pow_pos hg 2)).mp h1
    have h3 := mul_nonneg (sq_nonneg (x : ℝ)) h2
    linarith
  · intro h
    have h1 : 0 ≤ (x : ℝ) ^ 2 * (B / G ^ 2 + (1 - G ^ 6) * F - D) := by
      rw [← key2]; linarith
    have hx2 : (0 : ℝ) < (x : ℝ) ^ 2 := by
      have : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx0
      positivity
    have h2 := (mul_nonneg_iff_of_pos_left hx2).mp h1
    have h3 := mul_nonneg (pow_pos hg 2).le h2
    linarith

/-! The harmonic schedule -/

theorem harmonic_schedule : IsSchedule harmonic := by
  intro y _
  have hA : (0 : ℝ) < 2 ^ y := by positivity
  refine ⟨?_, fun j => ?_, ?_, ?_⟩
  · simp [harmonic, hA.ne']
  · unfold harmonic
    positivity
  · intro i j hij
    unfold harmonic
    have : (i : ℝ) ≤ j := by exact_mod_cast hij
    exact div_le_div_of_nonneg_left hA.le (by positivity) (by linarith)
  · unfold harmonic
    have : Tendsto (fun j : ℕ => (2 : ℝ) ^ y + j) atTop atTop :=
      tendsto_atTop_add_const_left _ _ tendsto_natCast_atTop_atTop
    exact tendsto_const_nhds.div_atTop this

theorem harmonic_step {y : ℕ} {s : ℝ} (j : ℕ) (hs : 1 / ((2 : ℝ) ^ y + j + 1) ≤ s) :
    harmonic y j - harmonic y (j + 1) ≤ s * harmonic y j := by
  have hA : (0 : ℝ) < 2 ^ y := by positivity
  have h1 : harmonic y j - harmonic y (j + 1) = harmonic y j * (1 / ((2 : ℝ) ^ y + j + 1)) := by
    unfold harmonic
    push_cast
    field_simp
    ring
  have h2 : 0 ≤ harmonic y j := by unfold harmonic; positivity
  rw [h1, mul_comm]
  exact mul_le_mul_of_nonneg_right hs h2

/-! The finite source-height certificate -/

/-- The check for the source `y`: following the orbit from `v`, every odd value stays
below `2^y` until the orbit first drops below `y` (within the fuel). -/
def prefOK (y : ℕ) : ℕ → ℕ → Bool
  | 0, _ => false
  | fuel + 1, v =>
    if v < y then true
    else if v % 2 = 1 ∧ y ≤ Nat.log2 v then false
    else prefOK y fuel (collatzT v)

/-- The check for the `n` sources `s, s + 1, ..., s + n - 1`. -/
def allPrefOK (fuel : ℕ) : ℕ → ℕ → Bool
  | 0, _ => true
  | n + 1, y => prefOK y fuel y && allPrefOK fuel n (y + 1)

theorem prefOK_sound {y : ℕ} : ∀ (fuel v : ℕ), prefOK y fuel v = true →
    ∃ m, collatzT^[m] v < y ∧ ∀ i < m, collatzT^[i] v % 2 = 1 → collatzT^[i] v < 2 ^ y := by
  intro fuel
  induction fuel with
  | zero => intro v h; simp [prefOK] at h
  | succ fuel ih =>
    intro v h
    unfold prefOK at h
    by_cases h1 : v < y
    · exact ⟨0, by simpa using h1, fun i hi => absurd hi (by omega)⟩
    · rw [if_neg h1] at h
      by_cases h2 : v % 2 = 1 ∧ y ≤ Nat.log2 v
      · rw [if_pos h2] at h
        exact absurd h (by simp)
      · rw [if_neg h2] at h
        obtain ⟨m, hm, hpre⟩ := ih _ h
        refine ⟨m + 1, by rwa [Function.iterate_succ_apply], fun i hi hodd => ?_⟩
        rcases i with _ | i
        · simp only [Function.iterate_zero, id_eq] at hodd ⊢
          have hv : v ≠ 0 := by omega
          exact (Nat.log2_lt hv).mp (by omega)
        · rw [Function.iterate_succ_apply] at hodd ⊢
          exact hpre i (by omega) hodd

theorem allPrefOK_sound (fuel : ℕ) : ∀ (n s : ℕ), allPrefOK fuel n s = true →
    ∀ y, s ≤ y → y < s + n → prefOK y fuel y = true := by
  intro n
  induction n with
  | zero => intro s _ y h1 h2; omega
  | succ n ih =>
    intro s h y h1 h2
    unfold allPrefOK at h
    rw [Bool.and_eq_true] at h
    rcases Nat.eq_or_lt_of_le h1 with rfl | hlt
    · exact h.1
    · exact ih (s + 1) h.2 y hlt (by omega)

theorem cert_0 : allPrefOK 600 10000 3 = true := by decide +kernel

theorem cert_1 : allPrefOK 600 10000 10003 = true := by decide +kernel

theorem cert_2 : allPrefOK 600 10000 20003 = true := by decide +kernel

theorem cert_3 : allPrefOK 600 10000 30003 = true := by decide +kernel

theorem cert_4 : allPrefOK 600 10000 40003 = true := by decide +kernel

theorem cert_5 : allPrefOK 600 10000 50003 = true := by decide +kernel

theorem cert_6 : allPrefOK 600 10000 60003 = true := by decide +kernel

theorem cert_7 : allPrefOK 600 10000 70003 = true := by decide +kernel

theorem cert_8 : allPrefOK 600 10000 80003 = true := by decide +kernel

theorem cert_9 : allPrefOK 600 10000 90003 = true := by decide +kernel

theorem cert_10 : allPrefOK 600 10000 100003 = true := by decide +kernel

theorem cert_11 : allPrefOK 600 10000 110003 = true := by decide +kernel

theorem cert_12 : allPrefOK 600 10000 120003 = true := by decide +kernel

theorem cert_13 : allPrefOK 600 10000 130003 = true := by decide +kernel

theorem cert_14 : allPrefOK 600 10000 140003 = true := by decide +kernel

theorem cert_15 : allPrefOK 600 10000 150003 = true := by decide +kernel

theorem cert_16 : allPrefOK 600 10000 160003 = true := by decide +kernel

theorem cert_17 : allPrefOK 600 10000 170003 = true := by decide +kernel

theorem cert_18 : allPrefOK 600 10000 180003 = true := by decide +kernel

theorem cert_19 : allPrefOK 600 9997 190003 = true := by decide +kernel

theorem cert : ∀ y, 3 ≤ y → y < 200000 → prefOK y 600 y = true := by
  intro y h3 hy
  by_cases h0 : y < 10003
  · exact allPrefOK_sound 600 _ _ cert_0 y (by omega) (by omega)
  by_cases h1 : y < 20003
  · exact allPrefOK_sound 600 _ _ cert_1 y (by omega) (by omega)
  by_cases h2 : y < 30003
  · exact allPrefOK_sound 600 _ _ cert_2 y (by omega) (by omega)
  by_cases h3 : y < 40003
  · exact allPrefOK_sound 600 _ _ cert_3 y (by omega) (by omega)
  by_cases h4 : y < 50003
  · exact allPrefOK_sound 600 _ _ cert_4 y (by omega) (by omega)
  by_cases h5 : y < 60003
  · exact allPrefOK_sound 600 _ _ cert_5 y (by omega) (by omega)
  by_cases h6 : y < 70003
  · exact allPrefOK_sound 600 _ _ cert_6 y (by omega) (by omega)
  by_cases h7 : y < 80003
  · exact allPrefOK_sound 600 _ _ cert_7 y (by omega) (by omega)
  by_cases h8 : y < 90003
  · exact allPrefOK_sound 600 _ _ cert_8 y (by omega) (by omega)
  by_cases h9 : y < 100003
  · exact allPrefOK_sound 600 _ _ cert_9 y (by omega) (by omega)
  by_cases h10 : y < 110003
  · exact allPrefOK_sound 600 _ _ cert_10 y (by omega) (by omega)
  by_cases h11 : y < 120003
  · exact allPrefOK_sound 600 _ _ cert_11 y (by omega) (by omega)
  by_cases h12 : y < 130003
  · exact allPrefOK_sound 600 _ _ cert_12 y (by omega) (by omega)
  by_cases h13 : y < 140003
  · exact allPrefOK_sound 600 _ _ cert_13 y (by omega) (by omega)
  by_cases h14 : y < 150003
  · exact allPrefOK_sound 600 _ _ cert_14 y (by omega) (by omega)
  by_cases h15 : y < 160003
  · exact allPrefOK_sound 600 _ _ cert_15 y (by omega) (by omega)
  by_cases h16 : y < 170003
  · exact allPrefOK_sound 600 _ _ cert_16 y (by omega) (by omega)
  by_cases h17 : y < 180003
  · exact allPrefOK_sound 600 _ _ cert_17 y (by omega) (by omega)
  by_cases h18 : y < 190003
  · exact allPrefOK_sound 600 _ _ cert_18 y (by omega) (by omega)
  exact allPrefOK_sound 600 _ _ cert_19 y (by omega) (by omega)

theorem iter_one_two {y : ℕ} (hy : y = 1 ∨ y = 2) (n : ℕ) :
    collatzT^[n] y = 1 ∨ collatzT^[n] y = 2 := by
  induction n with
  | zero => simpa using hy
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h | h <;> rw [h] <;> simp [collatzT]

theorem orbit_odd_lt : ∀ y, 1 ≤ y → y < 200000 → ∀ n, Noncyclic (collatzT^[n] y) →
    collatzT^[n] y % 2 = 1 → collatzT^[n] y < 2 ^ y := by
  intro y
  induction y using Nat.strong_induction_on with
  | _ y ih =>
    intro hy1 hy2 n hnc hodd
    by_cases hy3 : y ≤ 2
    · exfalso
      have hy : y = 1 ∨ y = 2 := by omega
      rcases iter_one_two hy n with h | h
      · exact hnc 2 (by norm_num) (by rw [h]; simp [collatzT])
      · exact hnc 2 (by norm_num) (by rw [h]; simp [collatzT])
    · obtain ⟨m, hm, hpre⟩ := prefOK_sound 600 y (cert y (by omega) hy2)
      by_cases hnm : n < m
      · exact hpre n hnm hodd
      · have hy' : 0 < collatzT^[m] y := iter_pos (by omega) m
        have h1 : collatzT^[n] y = collatzT^[n - m] (collatzT^[m] y) := by
          rw [← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
        rw [h1] at hnc hodd ⊢
        have := ih _ hm hy' (by omega) (n - m) hnc hodd
        exact this.trans_le (Nat.pow_le_pow_right (by norm_num) hm.le)

theorem noncyclic_ne_one {x : ℕ} (hx : Noncyclic x) : x ≠ 1 := by
  rintro rfl
  exact hx 2 (by norm_num) (by simp [collatzT])

theorem hit_le_pow {x y : ℕ} (hy : 0 < y) (hxodd : x % 2 = 1) (hx : Noncyclic x)
    (hlt : x < 2 ^ 200000) (h : ∃ m, collatzT^[m] y = x) : x ≤ 2 ^ y := by
  obtain ⟨m, rfl⟩ := h
  by_cases hy2 : y < 200000
  · exact (orbit_odd_lt y hy hy2 m hx hxodd).le
  · exact hlt.le.trans (Nat.pow_le_pow_right (by norm_num) (by omega))

/-! The harmonic Bellman inequality below `2^200000` -/

theorem rho_zero_or_one (a : Clock) (x y : ℕ) : rho a x y = 0 ∨ rho a x y = 1 := by
  cases a <;> simp only [rho] <;> split_ifs <;> simp

theorem one_sub_g_pow_six {x : ℕ} (hodd : x % 2 = 1) (h3 : 3 ≤ x) :
    1 / ((x : ℝ) + 1) ≤ 1 - g x ^ 6 := by
  have hx3 : (3 : ℝ) ≤ x := by exact_mod_cast h3
  have hT : (collatzT x : ℝ) = (3 * x + 1) / 2 := by
    have : (2 : ℝ) * collatzT x = 3 * x + 1 := by exact_mod_cast two_mul_T_odd hodd
    linarith
  have hg : g x = 1 - 1 / (3 * (x : ℝ) + 1) := by
    unfold g stepFactor
    have : ¬ x % 2 = 0 := by omega
    simp only [this, ite_false]
    rw [hT]
    field_simp
    ring
  have he0 : 0 < 1 / (3 * (x : ℝ) + 1) := by positivity
  have he1 : 1 / (3 * (x : ℝ) + 1) ≤ 1 / 10 := by
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    linarith
  generalize he : 1 / (3 * (x : ℝ) + 1) = e at hg he0 he1
  have hpoly : (1 - e) ^ 6 ≤ 1 - 9 / 2 * e := by
    have h1 : 0 ≤ e * (3 / 2 - 15 * e) := mul_nonneg he0.le (by linarith)
    have h2 : 0 ≤ e ^ 3 * (20 - 15 * e + 6 * e ^ 2 - e ^ 3) :=
      mul_nonneg (pow_nonneg he0.le 3) (by nlinarith [pow_nonneg he0.le 3, sq_nonneg e])
    nlinarith [h1, h2]
  have hb : 1 / ((x : ℝ) + 1) ≤ 9 / 2 * e := by
    rw [← he, show (9 : ℝ) / 2 * (1 / (3 * (x : ℝ) + 1)) = 9 / (2 * (3 * (x : ℝ) + 1)) by
      field_simp, div_le_div_iff₀ (by positivity) (by positivity)]
    linarith
  rw [hg]
  linarith

theorem harmonic_paid_le (a : Clock) {x : ℕ} (hx0 : 0 < x) (hx : Noncyclic x)
    (hlt : x < 2 ^ 200000) {y : ℕ} (hy : 0 < y) :
    paid harmonic a x y ≤ (1 - g x ^ 6) * demand harmonic a x y := by
  have hgpos := g_pos hx0
  have hs0 : 0 ≤ 1 - g x ^ 6 := sub_nonneg.mpr (pow_le_one₀ hgpos.le (g_le_one hx0))
  have hd := demand_nonneg harmonic_schedule a x hy
  by_cases hit : ∃ m, collatzT^[m] y = x
  · rcases Nat.mod_two_eq_zero_or_one x with hxe | hxodd
    · rw [paid_eq_zero_of_even a hx0 hxe]
      exact mul_nonneg hs0 hd
    · rcases rho_zero_or_one a x y with h0 | h1
      · unfold paid
        rw [h0, add_zero, sub_self, mul_zero]
        exact mul_nonneg hs0 hd
      · have hxy : (x : ℝ) ≤ 2 ^ y := by exact_mod_cast hit_le_pow hy hxodd hx hlt hit
        have h3 : 3 ≤ x := by
          have := noncyclic_ne_one hx
          omega
        have hs := one_sub_g_pow_six hxodd h3
        have hj : (0 : ℝ) ≤ age a x y := Nat.cast_nonneg _
        have hs' : 1 / ((2 : ℝ) ^ y + age a x y + 1) ≤ 1 - g x ^ 6 :=
          (one_div_le_one_div_of_le (by positivity) (by linarith)).trans hs
        have hstep := harmonic_step (y := y) (age a x y) hs'
        unfold paid demand
        rw [h1]
        calc hitClock x y ^ 2 * (harmonic y (age a x y) - harmonic y (age a x y + 1))
            ≤ hitClock x y ^ 2 * ((1 - g x ^ 6) * harmonic y (age a x y)) :=
              mul_le_mul_of_nonneg_left hstep (sq_nonneg _)
          _ = (1 - g x ^ 6) * (hitClock x y ^ 2 * harmonic y (age a x y)) := by ring
  · have h1 : paid harmonic a x y = 0 := by
      unfold paid
      rw [hitClock_of_not_hit hit]
      norm_num
    rw [h1, demand_eq_zero_of_not_hit a hit, mul_zero]

theorem harmonic_bellman (a : Clock) {x : ℕ} (hx0 : 0 < x) (hx : Noncyclic x)
    (hlt : x < 2 ^ 200000) :
    g x ^ 8 * fPot harmonic a x ≤ fPot harmonic a (collatzT x) := by
  rw [bellman_iff harmonic_schedule a hx0 hx]
  have hxr : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx0
  have hx2 : (0 : ℝ) < (x : ℝ) ^ 2 := by positivity
  have hB : 0 ≤ (x : ℝ) ^ 2 * bPot harmonic a x / g x ^ 2 := by
    have : 0 ≤ bPot harmonic a x :=
      div_nonneg (tsum_nonneg fun y => outside_nonneg harmonic_schedule a x y.pos)
        (sq_nonneg _)
    exact div_nonneg (mul_nonneg hx2.le this) (sq_nonneg _)
  have e1 : (x : ℝ) ^ 2 * dPot harmonic a x = ∑' y : ℕ+, paid harmonic a x (y : ℕ) := by
    unfold dPot
    field_simp
  have e2 : (x : ℝ) ^ 2 * fPot harmonic a x = ∑' y : ℕ+, demand harmonic a x (y : ℕ) := by
    unfold fPot
    field_simp
  have hsum : ∑' y : ℕ+, paid harmonic a x (y : ℕ) ≤
      (1 - g x ^ 6) * ∑' y : ℕ+, demand harmonic a x (y : ℕ) := by
    rw [← tsum_mul_left]
    exact Summable.tsum_le_tsum (fun y => harmonic_paid_le a hx0 hx hlt y.pos)
      (summable_paid harmonic_schedule a x) ((summable_demand harmonic_schedule a x).mul_left _)
  rw [e1, e2]
  linarith

/-! The claim -/

/-- The claim. -/
theorem claim : statement := by
  refine ⟨fun a q hq => ⟨fun x hx => ⟨summable_demand hq a x, inv_sq_le_fPot hq a hx,
    fPot_le_zeta hq a hx⟩, tendsto_fPot hq a, summable_charge hq a, tsum_charge_le hq a,
    fun x hx0 hx => ⟨summable_paid hq a x, summable_outside hq a x, extension hq a hx0 hx,
      fun he => dPot_even a hx0 he, fun ho => ⟨sixteen_27 hq a hx0 ho hx,
        fun hz => bPot_formula hq a hx0 ho hx hz⟩, bellman_iff hq a hx0 hx⟩⟩,
    fun a x hx0 hx hlt => harmonic_bellman a hx0 hx hlt⟩

end Collatz.L7808
