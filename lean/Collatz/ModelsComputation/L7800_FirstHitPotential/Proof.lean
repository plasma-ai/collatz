/-
Collatz/ModelsComputation/L7800_FirstHitPotential/Proof.lean -- proof of
claim L7800.

Wiki claim: wiki/theory/models_computation/pair_trace/L7800_first_hit_potential
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit bookkeeping: the odd-step count is additive along an orbit
  (`oddCount_add`), and positive affine carry gives `3^O y ≤ x_m 2^m`
  (`carry_le`), hence `h_x(y) ≤ x / y` (`hitClock_le`).
* First hits: returning to a point only shrinks the clock
  (`clockAt_le_of_return`), so transferring a hit of `x` one step forward
  gives `c(x) h_x(y) ≤ h_(Tx)(y)` even when `Tx` was hit earlier
  (`stepFactor_mul_hitClock_le`).
* Bounds: `h^p ≤ x^p y^(-p)` gives summability and `F_p ≤ zeta(p) x^p`
  (`zeta_re_eq` identifies `Re zeta(p)` with the sum over `ℕ+`); the
  self-source gives `1 ≤ F_p`; summing the transfer gives
  `f_p(Tx) ≥ g(x)^p f_p(x)` (`f_transfer`).
* `Phi`: the transfer at `p = 3/2` gives the Bellman inequality
  (`Phi_bellman`), the self-source gives `Phi ≤ sqrt x`, and the charge
  bound follows (`tsum_Phi_le`).
* Decay: if every orbit is bounded, each source's clock vanishes at large
  endpoints and dominated convergence against `y^(-p)` gives
  `f_p → 0` (`tendsto_f_of_bounded`). Conversely, an unbounded orbit never
  repeats, so L6000's carry bound with `M = 1` bounds `x_m / clock_m` by
  `n exp(K/3)` (`ratio_le`); the one source `n` then gives
  `f_p(x_m) ≥ (n exp(K/3))^(-p)` along the orbit, which contradicts
  `f_p → 0` (`not_tendsto_of_unbounded`).
-/
import Collatz.ModelsComputation.L7800_FirstHitPotential.Statement
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Statement
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Proof

namespace Collatz.L7800

open Filter

/-! The shortcut map and its orbits -/

theorem two_mul_T_even {z : ℕ} (h : z % 2 = 0) : 2 * collatzT z = z := by
  rw [collatzT_of_even h]; omega

theorem two_mul_T_odd {z : ℕ} (h : z % 2 = 1) : 2 * collatzT z = 3 * z + 1 := by
  rw [collatzT_of_odd h]; omega

theorem T_pos {z : ℕ} (hz : 0 < z) : 0 < collatzT z := by
  rcases Nat.mod_two_eq_zero_or_one z with h | h
  · have := two_mul_T_even h; omega
  · have := two_mul_T_odd h; omega

theorem iter_pos {y : ℕ} (hy : 0 < y) (m : ℕ) : 0 < collatzT^[m] y := by
  induction m with
  | zero => simpa using hy
  | succ m ih => rw [Function.iterate_succ_apply']; exact T_pos ih

theorem oddCount_succ (y m : ℕ) :
    oddCount y (m + 1) = oddCount y m + if collatzT^[m] y % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem oddCount_add (y a b : ℕ) :
    oddCount y (a + b) = oddCount y a + oddCount (collatzT^[a] y) b := by
  induction b with
  | zero => simp [oddCount]
  | succ b ih =>
    rw [← add_assoc, oddCount_succ, oddCount_succ, ih, ← Function.iterate_add_apply,
      add_comm b a]
    ring

/-- Positive affine carry: `3^O y ≤ x_m 2^m`. -/
theorem carry_le (y m : ℕ) : 3 ^ oddCount y m * y ≤ collatzT^[m] y * 2 ^ m := by
  induction m with
  | zero => simp [oddCount]
  | succ m ih =>
    rw [oddCount_succ, Function.iterate_succ_apply', pow_succ]
    generalize collatzT^[m] y = z at ih ⊢
    generalize oddCount y m = o at ih ⊢
    rcases Nat.mod_two_eq_zero_or_one z with h | h
    · have h1 := two_mul_T_even h
      have : ¬ z % 2 = 1 := by omega
      simp only [this, ite_false, add_zero]
      nlinarith [Nat.zero_le (2 ^ m)]
    · have h1 := two_mul_T_odd h
      simp only [h, ite_true, pow_add, pow_one]
      nlinarith [Nat.zero_le (2 ^ m)]

/-! The affine clock -/

/-- The clock `3^O / 2^m` after `m` steps from `y`. -/
noncomputable def clockAt (y m : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount y m / 2 ^ m

theorem clockAt_pos (y m : ℕ) : 0 < clockAt y m := by
  unfold clockAt; positivity

theorem firstHit_spec {x y : ℕ} (h : ∃ m, collatzT^[m] y = x) :
    collatzT^[firstHit x y] y = x :=
  Nat.sInf_mem (s := {m | collatzT^[m] y = x}) h

theorem firstHit_le {x y m : ℕ} (h : collatzT^[m] y = x) : firstHit x y ≤ m :=
  Nat.sInf_le (s := {m | collatzT^[m] y = x}) h

theorem hitClock_of_hit {x y : ℕ} (h : ∃ m, collatzT^[m] y = x) :
    hitClock x y = clockAt y (firstHit x y) := by
  classical
  simp [hitClock, h, clockAt]

theorem hitClock_of_not_hit {x y : ℕ} (h : ¬ ∃ m, collatzT^[m] y = x) :
    hitClock x y = 0 := by
  classical
  simp [hitClock, h]

theorem hitClock_nonneg (x y : ℕ) : 0 ≤ hitClock x y := by
  by_cases h : ∃ m, collatzT^[m] y = x
  · rw [hitClock_of_hit h]; exact (clockAt_pos _ _).le
  · rw [hitClock_of_not_hit h]

/-- Returning to a point can only shrink the clock. -/
theorem clockAt_le_of_return {y s t : ℕ} (hy : 0 < y) (hst : s ≤ t)
    (h : collatzT^[s] y = collatzT^[t] y) : clockAt y t ≤ clockAt y s := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hst
  have hz := iter_pos hy s
  have hk : collatzT^[k] (collatzT^[s] y) = collatzT^[s] y := by
    rw [← Function.iterate_add_apply, add_comm, h]
  have h1 := carry_le (collatzT^[s] y) k
  rw [hk] at h1
  have h2 : 3 ^ oddCount (collatzT^[s] y) k ≤ 2 ^ k :=
    Nat.le_of_mul_le_mul_right (by linarith) hz
  have h3 : (3 : ℝ) ^ oddCount (collatzT^[s] y) k ≤ 2 ^ k := by exact_mod_cast h2
  unfold clockAt
  rw [oddCount_add, pow_add, pow_add, div_le_div_iff₀ (by positivity) (by positivity)]
  have : (0 : ℝ) < 3 ^ oddCount y s := by positivity
  have : (0 : ℝ) < 2 ^ s := by positivity
  nlinarith [mul_le_mul_of_nonneg_left h3 (mul_pos ‹(0:ℝ) < 3 ^ oddCount y s› ‹(0:ℝ) < 2 ^ s›).le]

theorem clockAt_succ {x y τ : ℕ} (h : collatzT^[τ] y = x) :
    clockAt y (τ + 1) = stepFactor x * clockAt y τ := by
  unfold clockAt stepFactor
  rw [oddCount_succ, h]
  split_ifs with h1 h2 h2
  · omega
  · simp [pow_succ]; field_simp
  · simp [pow_succ]; field_simp
  · omega

/-- Transferring the hit of `x` one step forward. -/
theorem stepFactor_mul_hitClock_le {x y : ℕ} (hy : 0 < y) :
    stepFactor x * hitClock x y ≤ hitClock (collatzT x) y := by
  by_cases h : ∃ m, collatzT^[m] y = x
  · have hτ := firstHit_spec h
    have hT : collatzT^[firstHit x y + 1] y = collatzT x := by
      rw [Function.iterate_succ_apply', hτ]
    have hex : ∃ m, collatzT^[m] y = collatzT x := ⟨_, hT⟩
    have hs := firstHit_spec hex
    have hle := firstHit_le hT
    rw [hitClock_of_hit h, hitClock_of_hit hex, ← clockAt_succ hτ]
    exact clockAt_le_of_return hy hle (hs.trans hT.symm)
  · rw [hitClock_of_not_hit h, mul_zero]; exact hitClock_nonneg _ _

/-- Positive carry at the first hit: `h_x(y) ≤ x / y`. -/
theorem hitClock_le {x y : ℕ} (hy : 0 < y) : hitClock x y ≤ (x : ℝ) / y := by
  by_cases h : ∃ m, collatzT^[m] y = x
  · have hτ := firstHit_spec h
    have h1 := carry_le y (firstHit x y)
    rw [hτ] at h1
    have h2 : (3 : ℝ) ^ oddCount y (firstHit x y) * y ≤ x * 2 ^ firstHit x y := by
      exact_mod_cast h1
    rw [hitClock_of_hit h]
    unfold clockAt
    rw [div_le_div_iff₀ (by positivity) (by exact_mod_cast hy)]
    exact h2
  · rw [hitClock_of_not_hit h]; positivity

/-! The zeta bound and summability -/

theorem summable_pnat_rpow {p : ℝ} (hp : 1 < p) :
    Summable (fun y : ℕ+ => ((y : ℕ) : ℝ) ^ (-p)) := by
  have h := (Real.summable_nat_rpow_inv.mpr hp).comp_injective PNat.coe_injective
  refine h.congr fun y => ?_
  simp [Real.rpow_neg (Nat.cast_nonneg _)]

theorem zeta_re_eq {p : ℝ} (hp : 1 < p) :
    (riemannZeta (p : ℂ)).re = ∑' y : ℕ+, ((y : ℕ) : ℝ) ^ (-p) := by
  have hs : 1 < (p : ℂ).re := by simpa using hp
  rw [zeta_eq_tsum_one_div_nat_add_one_cpow hs]
  have h1 := tsum_pnat_eq_tsum_succ (f := fun n : ℕ => 1 / (n : ℂ) ^ (p : ℂ))
  have h2 : ∑' n : ℕ, 1 / ((n : ℂ) + 1) ^ (p : ℂ) =
      ∑' n : ℕ+, 1 / ((n : ℕ) : ℂ) ^ (p : ℂ) := by
    rw [h1]; push_cast; rfl
  rw [h2]
  have h3 : ∀ n : ℕ+, 1 / ((n : ℕ) : ℂ) ^ (p : ℂ) = ((((n : ℕ) : ℝ) ^ (-p) : ℝ) : ℂ) := by
    intro n
    rw [Complex.ofReal_cpow (Nat.cast_nonneg _)]
    push_cast
    rw [Complex.cpow_neg]
    simp
  rw [tsum_congr h3, ← Complex.ofReal_tsum, Complex.ofReal_re]

theorem hitClock_rpow_le {p : ℝ} (hp : 0 < p) {x y : ℕ} (hy : 0 < y) :
    hitClock x y ^ p ≤ (x : ℝ) ^ p * ((y : ℝ) ^ (-p)) := by
  have h := Real.rpow_le_rpow (hitClock_nonneg x y) (hitClock_le (x := x) hy) hp.le
  rw [Real.div_rpow (Nat.cast_nonneg _) (Nat.cast_nonneg _)] at h
  rw [Real.rpow_neg (Nat.cast_nonneg _), ← div_eq_mul_inv]
  exact h

theorem summable_hitClock {p : ℝ} (hp : 1 < p) {x : ℕ} :
    Summable (fun y : ℕ+ => hitClock x (y : ℕ) ^ p) :=
  Summable.of_nonneg_of_le (fun y => Real.rpow_nonneg (hitClock_nonneg _ _) _)
    (fun y => hitClock_rpow_le (by linarith) y.pos)
    ((summable_pnat_rpow hp).mul_left _)

theorem hitClock_self {x : ℕ} : hitClock x x = 1 := by
  have h : ∃ m, collatzT^[m] x = x := ⟨0, rfl⟩
  have h0 : firstHit x x = 0 := Nat.le_zero.mp (firstHit_le (m := 0) rfl)
  rw [hitClock_of_hit h, h0]
  simp [clockAt, oddCount]

theorem one_le_F {p : ℝ} (hp : 1 < p) {x : ℕ} (hx : 0 < x) : 1 ≤ F p x := by
  have h := (summable_hitClock (x := x) hp).le_tsum (⟨x, hx⟩ : ℕ+)
    (fun j _ => Real.rpow_nonneg (hitClock_nonneg _ _) _)
  simpa [F, hitClock_self] using h

theorem F_le {p : ℝ} (hp : 1 < p) {x : ℕ} :
    F p x ≤ (riemannZeta (p : ℂ)).re * (x : ℝ) ^ p := by
  rw [zeta_re_eq hp, ← tsum_mul_right]
  refine Summable.tsum_le_tsum (fun y => ?_) (summable_hitClock hp)
    ((summable_pnat_rpow hp).mul_right _)
  rw [mul_comm]
  exact hitClock_rpow_le (by linarith) y.pos

/-! The transfer inequality -/

theorem F_transfer {p : ℝ} (hp : 1 < p) {x : ℕ} :
    stepFactor x ^ p * F p x ≤ F p (collatzT x) := by
  unfold F
  rw [← tsum_mul_left]
  refine Summable.tsum_le_tsum (fun y => ?_) ((summable_hitClock hp).mul_left _)
    (summable_hitClock hp)
  have hc : 0 ≤ stepFactor x := by unfold stepFactor; split_ifs <;> norm_num
  rw [← Real.mul_rpow hc (hitClock_nonneg _ _)]
  exact Real.rpow_le_rpow (mul_nonneg hc (hitClock_nonneg _ _))
    (stepFactor_mul_hitClock_le y.pos) (by linarith)

theorem stepFactor_nonneg (x : ℕ) : 0 ≤ stepFactor x := by
  unfold stepFactor; split_ifs <;> norm_num

theorem cast_T_pos {x : ℕ} (hx : 0 < x) : (0 : ℝ) < collatzT x := by
  exact_mod_cast T_pos hx

theorem g_pos {x : ℕ} (hx : 0 < x) : 0 < g x := by
  unfold g
  have := cast_T_pos hx
  have : (0 : ℝ) < x := by exact_mod_cast hx
  have : 0 < stepFactor x := by unfold stepFactor; split_ifs <;> norm_num
  positivity

theorem g_le_one {x : ℕ} (hx : 0 < x) : g x ≤ 1 := by
  unfold g stepFactor
  have hT := cast_T_pos hx
  rw [div_le_one hT]
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · have h1 : (2 : ℝ) * collatzT x = x := by exact_mod_cast two_mul_T_even h
    simp only [h, ite_true]; linarith
  · have h1 : (2 : ℝ) * collatzT x = 3 * x + 1 := by exact_mod_cast two_mul_T_odd h
    have : ¬ x % 2 = 0 := by omega
    simp only [this, ite_false]; linarith

theorem f_transfer {p : ℝ} (hp : 1 < p) {x : ℕ} (hx : 0 < x) :
    g x ^ p * f p x ≤ f p (collatzT x) := by
  have hx0 : (0 : ℝ) < x := by exact_mod_cast hx
  have hxp : (0 : ℝ) < (x : ℝ) ^ p := by positivity
  have hTp : (0 : ℝ) < (collatzT x : ℝ) ^ p := Real.rpow_pos_of_pos (cast_T_pos hx) _
  unfold f g
  rw [Real.div_rpow (by have := stepFactor_nonneg x; positivity) (cast_T_pos hx).le,
    Real.mul_rpow (stepFactor_nonneg x) (Nat.cast_nonneg _)]
  have h := F_transfer (x := x) hp
  calc stepFactor x ^ p * (x : ℝ) ^ p / (collatzT x : ℝ) ^ p * (F p x / (x : ℝ) ^ p)
      = stepFactor x ^ p * F p x / (collatzT x : ℝ) ^ p := by field_simp
    _ ≤ F p (collatzT x) / (collatzT x : ℝ) ^ p :=
        div_le_div_of_nonneg_right h hTp.le

/-! The potential `Phi` -/

theorem f_pos {p : ℝ} (hp : 1 < p) {x : ℕ} (hx : 0 < x) : 0 < f p x := by
  have h1 := one_le_F hp hx
  have : (0 : ℝ) < x := by exact_mod_cast hx
  unfold f; positivity

theorem Phi_nonneg {x : ℕ} (hx : 0 < x) : 0 ≤ Phi x :=
  Real.rpow_nonneg (f_pos (by norm_num) hx).le _

/-- The self-source gives `Phi(x) ≤ sqrt x`. -/
theorem Phi_le {x : ℕ} (hx : 0 < x) : Phi x ≤ (x : ℝ) ^ (1 / 2 : ℝ) := by
  have hx0 : (0 : ℝ) < x := by exact_mod_cast hx
  have h1 : 1 ≤ F (3 / 2) x := one_le_F (by norm_num) hx
  have h2 : (x : ℝ) ^ (-(3 / 2 : ℝ)) ≤ f (3 / 2) x := by
    unfold f
    rw [Real.rpow_neg hx0.le, ← one_div]
    exact div_le_div_of_nonneg_right h1 (by positivity)
  have h3 := Real.rpow_le_rpow_of_nonpos (by positivity) h2 (show -(1 : ℝ) / 3 ≤ 0 by norm_num)
  unfold Phi
  rw [← Real.rpow_mul hx0.le] at h3
  norm_num at h3 ⊢
  exact h3

theorem Phi_bellman {x : ℕ} (hx : 0 < x) : g x ^ 2 * Phi (collatzT x) ≤ Phi x := by
  have hg := g_pos hx
  have hg1 := g_le_one hx
  have hf := f_pos (p := 3 / 2) (by norm_num) hx
  have h1 := f_transfer (p := 3 / 2) (by norm_num) hx
  have hpos : 0 < g x ^ (3 / 2 : ℝ) * f (3 / 2) x := by positivity
  have h2 := Real.rpow_le_rpow_of_nonpos hpos h1 (show -(1 : ℝ) / 3 ≤ 0 by norm_num)
  rw [Real.mul_rpow (by positivity) hf.le, ← Real.rpow_mul hg.le] at h2
  have h3 : g x ^ 2 = g x ^ (2 : ℝ) := by norm_cast
  have h4 : g x ^ (2 : ℝ) * g x ^ (3 / 2 * (-(1 : ℝ) / 3)) = g x ^ (3 / 2 : ℝ) := by
    rw [← Real.rpow_add hg]; norm_num
  have h5 : g x ^ (3 / 2 : ℝ) ≤ 1 := Real.rpow_le_one hg.le hg1 (by norm_num)
  have hP := Phi_nonneg hx
  unfold Phi at hP ⊢
  calc g x ^ 2 * f (3 / 2) (collatzT x) ^ (-(1 : ℝ) / 3)
      ≤ g x ^ 2 * (g x ^ (3 / 2 * (-(1 : ℝ) / 3)) * f (3 / 2) x ^ (-(1 : ℝ) / 3)) :=
        mul_le_mul_of_nonneg_left h2 (by positivity)
    _ = g x ^ (3 / 2 : ℝ) * f (3 / 2) x ^ (-(1 : ℝ) / 3) := by rw [← mul_assoc, h3, h4]
    _ ≤ f (3 / 2) x ^ (-(1 : ℝ) / 3) := by nlinarith

theorem Phi_div_le {y : ℕ+} :
    Phi (y : ℕ) / ((y : ℕ) : ℝ) ^ 2 ≤ ((y : ℕ) : ℝ) ^ (-(3 / 2 : ℝ)) := by
  have hy0 : (0 : ℝ) < ((y : ℕ) : ℝ) := by exact_mod_cast y.pos
  have h := Phi_le y.pos
  have h2 : ((y : ℕ) : ℝ) ^ (-(3 / 2 : ℝ)) = ((y : ℕ) : ℝ) ^ (1 / 2 : ℝ) / ((y : ℕ) : ℝ) ^ 2 := by
    rw [show (-(3 / 2 : ℝ)) = 1 / 2 - (2 : ℕ) by norm_num, Real.rpow_sub hy0, Real.rpow_natCast]
  rw [h2]
  exact div_le_div_of_nonneg_right h (by positivity)

theorem summable_Phi : Summable (fun y : ℕ+ => Phi (y : ℕ) / ((y : ℕ) : ℝ) ^ 2) :=
  Summable.of_nonneg_of_le
    (fun y => div_nonneg (Phi_nonneg y.pos) (by positivity)) (fun y => Phi_div_le)
    (summable_pnat_rpow (by norm_num))

theorem tsum_Phi_le :
    ∑' y : ℕ+, Phi (y : ℕ) / ((y : ℕ) : ℝ) ^ 2 ≤ (riemannZeta (((3 / 2 : ℝ)) : ℂ)).re := by
  rw [zeta_re_eq (by norm_num)]
  exact Summable.tsum_le_tsum (fun y => Phi_div_le) summable_Phi (summable_pnat_rpow (by norm_num))

/-! Bounded orbits give decay -/

theorem hitClock_eq_zero_of_bound {x y B : ℕ} (hB : ∀ m, collatzT^[m] y ≤ B) (hx : B < x) :
    hitClock x y = 0 := by
  refine hitClock_of_not_hit (fun ⟨m, hm⟩ => ?_)
  have := hB m
  omega

theorem tendsto_f_of_bounded {p : ℝ} (hp : 1 < p)
    (hb : ∀ n : ℕ, 0 < n → ∃ B : ℕ, ∀ m : ℕ, collatzT^[m] n ≤ B) :
    Tendsto (f p) atTop (nhds 0) := by
  have h : f p = fun x => ∑' y : ℕ+, hitClock x (y : ℕ) ^ p / (x : ℝ) ^ p := by
    funext x
    unfold f F
    rw [tsum_div_const]
  rw [h]
  have h0 : (0 : ℝ) = ∑' y : ℕ+, (0 : ℝ) := by simp
  rw [h0]
  refine tendsto_tsum_of_dominated_convergence (bound := fun y : ℕ+ => ((y : ℕ) : ℝ) ^ (-p))
    (summable_pnat_rpow hp) (fun y => ?_) ?_
  · obtain ⟨B, hB⟩ := hb y y.pos
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_gt_atTop B] with x hx
    rw [hitClock_eq_zero_of_bound hB hx, Real.zero_rpow (by linarith)]
    simp
  · filter_upwards [eventually_gt_atTop 0] with x hx y
    have hx0 : (0 : ℝ) < (x : ℝ) ^ p := by
      have : (0 : ℝ) < x := by exact_mod_cast hx
      positivity
    rw [Real.norm_eq_abs, abs_of_nonneg (div_nonneg (Real.rpow_nonneg (hitClock_nonneg _ _) _) hx0.le),
      div_le_iff₀ hx0, mul_comm]
    exact hitClock_rpow_le (by linarith) y.pos

/-! Unbounded orbits give a coercivity failure -/

theorem bounded_of_collision {n i j : ℕ} (hij : i < j) (h : collatzT^[i] n = collatzT^[j] n) :
    ∃ B : ℕ, ∀ m : ℕ, collatzT^[m] n ≤ B := by
  refine ⟨∑ k ∈ Finset.range j, collatzT^[k] n, fun m => ?_⟩
  have key : ∀ m, ∃ k < j, collatzT^[m] n = collatzT^[k] n := by
    intro m
    by_cases hm : m < j
    · exact ⟨m, hm, rfl⟩
    · have hper : Function.IsPeriodicPt collatzT (j - i) (collatzT^[i] n) := by
        show collatzT^[j - i] (collatzT^[i] n) = collatzT^[i] n
        rw [← Function.iterate_add_apply, Nat.sub_add_cancel hij.le, ← h]
      refine ⟨(m - i) % (j - i) + i, ?_, ?_⟩
      · have := Nat.mod_lt (m - i) (show 0 < j - i by omega)
        omega
      · have e1 : collatzT^[m] n = collatzT^[m - i] (collatzT^[i] n) := by
          rw [← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
        rw [e1, Function.iterate_add_apply, hper.iterate_mod_apply]
  obtain ⟨k, hk, hmk⟩ := key m
  rw [hmk]
  exact Finset.single_le_sum (f := fun k => collatzT^[k] n) (fun _ _ => Nat.zero_le _)
    (Finset.mem_range.mpr hk)

theorem orbit_injective {n : ℕ} (hn : ¬ ∃ B : ℕ, ∀ m : ℕ, collatzT^[m] n ≤ B) {i j : ℕ}
    (h : collatzT^[i] n = collatzT^[j] n) : i = j := by
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · exact hn (bounded_of_collision hlt h)
  · exact hn (bounded_of_collision hlt h.symm)

theorem prefixCarry_succ (m : ℕ) (x : ℕ → ℕ) :
    L6000.prefixCarry (m + 1) x = L6000.prefixCarry m x +
      if x m % 2 = 1 then Real.log (1 + 1 / (3 * (x m : ℝ))) else 0 := by
  unfold L6000.prefixCarry
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.sum_insert (by simp)]; ring
  · simp

/-- The ratio `x_m / clock_m` is `n` times the logarithmic carry exponential. -/
theorem log_ratio {n : ℕ} (hn : 0 < n) (m : ℕ) :
    Real.log ((collatzT^[m] n : ℝ) / clockAt n m) =
      Real.log n + L6000.prefixCarry m (fun i => collatzT^[i] n) := by
  induction m with
  | zero =>
    simp [clockAt, oddCount, L6000.prefixCarry]
  | succ m ih =>
    rw [prefixCarry_succ, ← add_assoc, ← ih, clockAt_succ rfl, Function.iterate_succ_apply']
    have hpos : (0 : ℝ) < collatzT^[m] n := by exact_mod_cast iter_pos hn m
    have hc := clockAt_pos n m
    generalize collatzT^[m] n = a at hpos ⊢
    generalize clockAt n m = c at hc ⊢
    rcases Nat.mod_two_eq_zero_or_one a with h | h
    · have h1 : (2 : ℝ) * collatzT a = a := by exact_mod_cast two_mul_T_even h
      have : ¬ a % 2 = 1 := by omega
      simp [stepFactor, h]
      congr 1
      field_simp
      linarith
    · have h1 : (2 : ℝ) * collatzT a = 3 * a + 1 := by exact_mod_cast two_mul_T_odd h
      have : ¬ a % 2 = 0 := by omega
      simp [stepFactor, h]
      rw [← Real.log_mul (by positivity) (by positivity)]
      congr 1
      field_simp
      linarith

theorem ratio_le {n : ℕ} (hn : 0 < n) (hu : ¬ ∃ B : ℕ, ∀ m : ℕ, collatzT^[m] n ≤ B) (m : ℕ) :
    (collatzT^[m] n : ℝ) / clockAt n m ≤ n * Real.exp (L6000.reciprocalConst / 3) := by
  have hcarry : L6000.carryBound := L6000.claim.2.2
  have hpre : L6000.IsDistinctPrefix m (fun i => collatzT^[i] n) := by
    refine ⟨fun i _ => iter_pos hn i, fun i _ j _ h => orbit_injective hu h, fun i _ => ?_⟩
    exact Function.iterate_succ_apply' collatzT i n
  have h1 := hcarry m _ hpre 1 le_rfl (fun i _ => by exact_mod_cast iter_pos hn i)
  rw [Real.one_rpow, mul_one] at h1
  have h2 := log_ratio hn m
  have hpos : (0 : ℝ) < (collatzT^[m] n : ℝ) / clockAt n m := by
    have : (0 : ℝ) < collatzT^[m] n := by exact_mod_cast iter_pos hn m
    have := clockAt_pos n m
    positivity
  have hn0 : (0 : ℝ) < n := by exact_mod_cast hn
  rw [← Real.exp_log hpos, h2, Real.exp_add, Real.exp_log hn0]
  exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr h1) hn0.le

theorem hitClock_orbit {n : ℕ} (hu : ¬ ∃ B : ℕ, ∀ m : ℕ, collatzT^[m] n ≤ B) (m : ℕ) :
    hitClock (collatzT^[m] n) n = clockAt n m := by
  have h : ∃ k, collatzT^[k] n = collatzT^[m] n := ⟨m, rfl⟩
  rw [hitClock_of_hit h]
  congr 1
  exact orbit_injective hu (firstHit_spec h)

theorem not_tendsto_of_unbounded {p : ℝ} (hp : 1 < p) {n : ℕ} (hn : 0 < n)
    (hu : ¬ ∃ B : ℕ, ∀ m : ℕ, collatzT^[m] n ≤ B) : ¬ Tendsto (f p) atTop (nhds 0) := by
  intro ht
  set Λ : ℝ := n * Real.exp (L6000.reciprocalConst / 3) with hΛ
  have hn0 : (0 : ℝ) < n := by exact_mod_cast hn
  have hΛ0 : 0 < Λ := by positivity
  have hδ : 0 < (1 / Λ) ^ p := by positivity
  obtain ⟨X, hX⟩ := eventually_atTop.mp (ht.eventually (gt_mem_nhds hδ))
  obtain ⟨m, hm⟩ : ∃ m, X < collatzT^[m] n := by
    by_contra hcon
    exact hu ⟨X, fun m => not_lt.mp (fun h => hcon ⟨m, h⟩)⟩
  have hxm : 0 < collatzT^[m] n := iter_pos hn m
  have hxm0 : (0 : ℝ) < collatzT^[m] n := by exact_mod_cast hxm
  have hlow : (1 / Λ) ^ p ≤ f p (collatzT^[m] n) := by
    have hF : hitClock (collatzT^[m] n) n ^ p ≤ F p (collatzT^[m] n) := by
      have := (summable_hitClock (x := collatzT^[m] n) hp).le_tsum (⟨n, hn⟩ : ℕ+)
        (fun j _ => Real.rpow_nonneg (hitClock_nonneg _ _) _)
      simpa [F] using this
    rw [hitClock_orbit hu] at hF
    have hr := ratio_le hn hu m
    have hc := clockAt_pos n m
    have h1 : 1 / Λ ≤ clockAt n m / (collatzT^[m] n : ℝ) := by
      rw [div_le_div_iff₀ hΛ0 hxm0]
      rw [div_le_iff₀ hc] at hr
      linarith
    calc (1 / Λ) ^ p ≤ (clockAt n m / (collatzT^[m] n : ℝ)) ^ p :=
          Real.rpow_le_rpow (by positivity) h1 (by linarith)
      _ = clockAt n m ^ p / (collatzT^[m] n : ℝ) ^ p := Real.div_rpow hc.le hxm0.le _
      _ ≤ f p (collatzT^[m] n) := by
          unfold f
          exact div_le_div_of_nonneg_right hF (by positivity)
  have := hX _ hm.le
  linarith

/-- The claim. -/
theorem claim : statement := by
  refine ⟨fun p hp1 _ x hx => ⟨summable_hitClock hp1, one_le_F hp1 hx, F_le hp1,
    f_transfer hp1 hx⟩, fun x hx => Phi_bellman hx, summable_Phi, tsum_Phi_le,
    fun p hp1 _ => ⟨fun ht n hn => ?_, tendsto_f_of_bounded hp1⟩⟩
  by_contra hB
  exact not_tendsto_of_unbounded hp1 hn hB ht

end Collatz.L7800
