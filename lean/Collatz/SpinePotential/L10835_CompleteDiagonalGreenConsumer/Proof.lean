/-
Collatz/SpinePotential/L10835_CompleteDiagonalGreenConsumer/Proof.lean --
proof of claim L10835.

Wiki claim: wiki/theory/spine_potential/L10835_complete_diagonal_green_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit calculus: `orbit_formula` writes `T^t(m) = m * lambda_t(m) *
  carry`, the carry being the product of `1 + 1/(3x)` over the odd
  states before `t`.
* Distinct-integer carry bound: the elementary inequality
  `six_pow_bound` and the induction `prod_bound` (peeling off the
  largest odd state, which is at least `2r - 1`; `card_le_of_odd`) give
  `carry^6 <= 6(t+1)` on a distinct prefix (`carry_pow_le`).
* Windows: `ell`, `two_pow_ell_le`, `ell_sq_le` and `window_le` (every
  state of a window `[tau_g, tau_(g+1)]` is below `(x+1)^(log_2 3)`).
* Sampled maximum: `sample_bound` takes the largest sampled state `X` of
  a distinct prefix, counts the distinct samples (`tau_g + 1 <= X ell(X)`)
  and combines the carry bound with `ell(X)^2 <= 4X` to get
  `X^9 <= 144 (m B)^12`.
* From finiteness of `D`: `lam_le` bounds every sampled coefficient by
  `D^(20/7) (m+1)^5` using `v(m) >= (m+1)^(-5/4)`; `prefix_bound`
  turns the sampled bound into `A (m+1)^(8 log_2 3)` with `A = aConst D`.
* `orbit_bound`: an infinite distinct orbit would be an injection into a
  bounded set; so the orbit has a first repeat and every state lies in the
  distinct prefix, giving eventual periodicity and the bound for all `t`.
  `claim` composes these and reads off that no orbit diverges.
-/
import Collatz.SpinePotential.L10835_CompleteDiagonalGreenConsumer.Statement

namespace Collatz.L10835

theorem T_pos {n : ℕ} (h : 0 < n) : 0 < collatzT n := by
  unfold collatzT; split_ifs <;> omega

theorem iter_pos {m : ℕ} (h : 0 < m) (k : ℕ) : 0 < collatzT^[k] m := by
  induction k with
  | zero => simpa
  | succ k ih => rw [Function.iterate_succ_apply']; exact T_pos ih

theorem T_real_odd {n : ℕ} (h : n % 2 = 1) :
    ((collatzT n : ℕ) : ℝ) = (3 * (n : ℝ) + 1) / 2 := by
  rw [collatzT_of_odd h]
  have : 2 ∣ 3 * n + 1 := by omega
  obtain ⟨c, hc⟩ := this
  rw [hc]
  have : (3 * (n : ℝ) + 1) = 2 * c := by exact_mod_cast hc
  rw [this]; simp

theorem T_real_even {n : ℕ} (h : n % 2 = 0) :
    ((collatzT n : ℕ) : ℝ) = (n : ℝ) / 2 := by
  rw [collatzT_of_even h]
  obtain ⟨c, hc⟩ : 2 ∣ n := by omega
  rw [hc]; push_cast; simp

/-- The carry: the product of `1 + 1/(3x)` over the odd states before `t`. -/
noncomputable def carry (t m : ℕ) : ℝ :=
  ∏ i ∈ Finset.range t,
    if collatzT^[i] m % 2 = 1 then 1 + 1 / (3 * ((collatzT^[i] m : ℕ) : ℝ)) else 1

theorem oddCount_succ (t m : ℕ) :
    oddCount (t + 1) m = oddCount t m + if collatzT^[t] m % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem orbit_formula {m : ℕ} (hm : 0 < m) (t : ℕ) :
    ((collatzT^[t] m : ℕ) : ℝ) = (m : ℝ) * lam t m * carry t m := by
  induction t with
  | zero => simp [lam, carry, oddCount]
  | succ t ih =>
    have hx : (0 : ℝ) < ((collatzT^[t] m : ℕ) : ℝ) := by exact_mod_cast iter_pos hm t
    rw [Function.iterate_succ_apply', carry, Finset.prod_range_succ, ← carry, lam, oddCount_succ]
    unfold lam at ih
    by_cases h : collatzT^[t] m % 2 = 1
    · rw [T_real_odd h]
      simp only [h, ite_true, pow_succ]
      have e : (3 * ((collatzT^[t] m : ℕ) : ℝ) + 1) / 2
          = (collatzT^[t] m : ℕ) * (3 / 2) * (1 + 1 / (3 * ((collatzT^[t] m : ℕ) : ℝ))) := by
        field_simp
      rw [e, ih]; field_simp
    · have h0 : collatzT^[t] m % 2 = 0 := by omega
      rw [T_real_even h0]
      simp only [h, ite_false, pow_succ, add_zero]
      rw [div_eq_mul_inv, ih]; field_simp

/-! ## The distinct-integer carry bound -/

theorem six_pow_bound {a : ℝ} (ha : 1 < a) :
    (1 + 1 / (3 * a)) ^ 6 ≤ (a + 1) / (a - 1) := by
  have h0 : (0 : ℝ) < a := by linarith
  have h : (1 + 1 / (3 * a)) = (3 * a + 1) / (3 * a) := by field_simp
  rw [h, div_pow, div_le_div_iff₀ (by positivity) (by linarith)]
  have e : (a + 1) * (3 * a) ^ 6 - (3 * a + 1) ^ 6 * (a - 1)
      = 243 * a ^ 5 + 675 * a ^ 4 + 405 * a ^ 3 + 117 * a ^ 2 + 17 * a + 1 := by ring
  have : 0 < 243 * a ^ 5 + 675 * a ^ 4 + 405 * a ^ 3 + 117 * a ^ 2 + 17 * a + 1 := by positivity
  linarith

/-- A set of odd naturals with all elements `≤ a` has at most `(a+1)/2` elements. -/
theorem card_le_of_odd {S : Finset ℕ} (hS : ∀ y ∈ S, y % 2 = 1) {a : ℕ}
    (ha : ∀ y ∈ S, y ≤ a) : 2 * S.card ≤ a + 1 := by
  have h : S.card ≤ (Finset.range ((a + 1) / 2)).card := by
    apply Finset.card_le_card_of_injOn (fun y => y / 2)
    · intro y hy
      have h1 := hS y hy
      have h2 := ha y hy
      simp only [Finset.coe_range, Set.mem_Iio]
      omega
    · intro y hy z hz hyz
      have h1 := hS y hy
      have h2 := hS z hz
      simp only at hyz
      omega
  simp only [Finset.card_range] at h
  omega

/-- The product over a finite set of distinct odd positive integers of
`(1 + 1/(3y))^6` is at most `6` times the cardinality. -/
theorem prod_bound (S : Finset ℕ) (hS : ∀ y ∈ S, y % 2 = 1) (hne : S.Nonempty) :
    ∏ y ∈ S, (1 + 1 / (3 * (y : ℝ))) ^ 6 ≤ 6 * (S.card : ℝ) := by
  induction S using Finset.induction_on_max with
  | empty => simp at hne
  | insert a s hlt ih =>
    have ha : a % 2 = 1 := hS a (Finset.mem_insert_self a s)
    have has : a ∉ s := fun h => lt_irrefl _ (hlt a h)
    have ha1 : (1 : ℝ) ≤ a := by
      have : 1 ≤ a := by omega
      exact_mod_cast this
    rw [Finset.prod_insert has, Finset.card_insert_of_notMem has]
    by_cases hs : s.Nonempty
    · have ih' := ih (fun y hy => hS y (Finset.mem_insert_of_mem hy)) hs
      have hcard : 2 * (insert a s).card ≤ a + 1 := by
        apply card_le_of_odd hS
        intro y hy
        rcases Finset.mem_insert.1 hy with rfl | h
        · exact le_rfl
        · exact (hlt y h).le
      rw [Finset.card_insert_of_notMem has] at hcard
      have hr : 1 ≤ s.card := Finset.card_pos.2 hs
      have hrR : (1 : ℝ) ≤ s.card := by exact_mod_cast hr
      have hcardR : 2 * (s.card : ℝ) + 1 ≤ a := by
        have : 2 * s.card + 1 ≤ a := by omega
        exact_mod_cast this
      have hf := six_pow_bound (a := a) (by linarith)
      have hfn : 0 ≤ (1 + 1 / (3 * (a : ℝ))) ^ 6 := by positivity
      have h1 : ((a : ℝ) + 1) * (s.card : ℝ) ≤ (s.card + 1) * ((a : ℝ) - 1) := by nlinarith
      have h2 : ((a : ℝ) + 1) / ((a : ℝ) - 1) * (s.card : ℝ) ≤ s.card + 1 := by
        rw [div_mul_eq_mul_div, div_le_iff₀ (by linarith)]
        exact h1
      push_cast
      calc (1 + 1 / (3 * (a : ℝ))) ^ 6 * ∏ y ∈ s, (1 + 1 / (3 * (y : ℝ))) ^ 6
          ≤ (a + 1) / (a - 1) * (6 * s.card) := mul_le_mul hf ih'
              (Finset.prod_nonneg fun _ _ => by positivity) (by
                have : 0 < (a : ℝ) - 1 := by linarith
                positivity)
        _ = 6 * ((a + 1) / (a - 1) * s.card) := by ring
        _ ≤ 6 * (s.card + 1) := by linarith
    · rw [Finset.not_nonempty_iff_eq_empty] at hs
      subst hs
      simp only [Finset.prod_empty, mul_one, Finset.card_empty]
      have h3 : 1 / (3 * (a : ℝ)) ≤ 1 / 3 := by
        rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
      have h4 : (1 + 1 / (3 * (a : ℝ))) ^ 6 ≤ (1 + 1 / 3) ^ 6 :=
        pow_le_pow_left₀ (by positivity) (by linarith) 6
      norm_num at h4 ⊢
      linarith

/-- The orbit of `m` has pairwise distinct states `T^i(m)`, `i ≤ N`. -/
def DistinctUpTo (m N : ℕ) : Prop :=
  ∀ i j : ℕ, i ≤ N → j ≤ N → collatzT^[i] m = collatzT^[j] m → i = j

theorem DistinctUpTo.mono {m N M : ℕ} (h : DistinctUpTo m N) (hMN : M ≤ N) :
    DistinctUpTo m M :=
  fun i j hi hj => h i j (hi.trans hMN) (hj.trans hMN)

/-- The distinct-integer carry bound: `carry^6 ≤ 6(t+1)` on a distinct prefix. -/
theorem carry_pow_le {m t : ℕ} (hd : DistinctUpTo m t) :
    carry t m ^ 6 ≤ 6 * ((t : ℝ) + 1) := by
  set I := (Finset.range t).filter fun i => collatzT^[i] m % 2 = 1 with hI
  have hcar : carry t m = ∏ i ∈ I, (1 + 1 / (3 * ((collatzT^[i] m : ℕ) : ℝ))) := by
    rw [hI, Finset.prod_filter]; rfl
  have hinj : Set.InjOn (fun i => collatzT^[i] m) (I : Set ℕ) := by
    intro i hi j hj hij
    simp only [hI, Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hi hj
    exact hd i j (by omega) (by omega) hij
  have himg : carry t m =
      ∏ y ∈ I.image (fun i => collatzT^[i] m), (1 + 1 / (3 * (y : ℝ))) := by
    rw [hcar, Finset.prod_image hinj]
  have hcard : (I.image (fun i => collatzT^[i] m)).card ≤ t := by
    calc _ ≤ I.card := Finset.card_image_le
      _ ≤ (Finset.range t).card := Finset.card_filter_le _ _
      _ = t := Finset.card_range t
  have ht : (0 : ℝ) ≤ t := Nat.cast_nonneg t
  by_cases hne : (I.image (fun i => collatzT^[i] m)).Nonempty
  · rw [himg, ← Finset.prod_pow]
    refine (prod_bound _ ?_ hne).trans ?_
    · intro y hy
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.1 hy
      simp only [hI, Finset.mem_filter] at hi
      exact hi.2
    · have : ((I.image (fun i => collatzT^[i] m)).card : ℝ) ≤ t := by exact_mod_cast hcard
      linarith
  · rw [Finset.not_nonempty_iff_eq_empty] at hne
    rw [himg, hne]
    simp only [Finset.prod_empty, one_pow]
    linarith

/-! ## Windows -/

theorem ell_pos (x : ℕ) : 1 ≤ ell x := le_max_left _ _

theorem ell_mono {x y : ℕ} (h : x ≤ y) : ell x ≤ ell y :=
  max_le_max le_rfl (Nat.log_mono_right h)

theorem two_pow_ell_le {x : ℕ} (hx : 1 ≤ x) : 2 ^ ell x ≤ x + 1 := by
  unfold ell
  rcases Nat.eq_zero_or_pos (Nat.log 2 x) with h | h
  · have : x < 2 := by
      by_contra hc
      have := Nat.log_pos (b := 2) (n := x) (by norm_num) (by omega)
      omega
    rw [h]; simp only [max_eq_left (Nat.zero_le 1)]; omega
  · rw [max_eq_right (by omega)]
    have := Nat.pow_log_le_self 2 (show x ≠ 0 by omega)
    omega

theorem sq_le_two_pow (k : ℕ) : k ^ 2 ≤ 2 ^ (k + 1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h1 : k < 2 ^ k := Nat.lt_two_pow_self
    have : 2 ^ (k + 1 + 1) = 2 * 2 ^ (k + 1) := by ring
    nlinarith [pow_succ 2 k]

theorem ell_sq_le {x : ℕ} (hx : 1 ≤ x) : ell x ^ 2 ≤ 4 * x := by
  have h1 := sq_le_two_pow (ell x)
  have h2 := two_pow_ell_le hx
  have : 2 ^ (ell x + 1) = 2 * 2 ^ ell x := by ring
  omega

theorem T_succ_le (n : ℕ) : ((collatzT n : ℕ) : ℝ) + 1 ≤ 3 / 2 * ((n : ℝ) + 1) := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · rw [T_real_even h]
    have : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    linarith
  · rw [T_real_odd h]; linarith

theorem iter_succ_le (x u : ℕ) :
    ((collatzT^[u] x : ℕ) : ℝ) + 1 ≤ (3 / 2) ^ u * ((x : ℝ) + 1) := by
  induction u with
  | zero => simp
  | succ u ih =>
    rw [Function.iterate_succ_apply', pow_succ]
    have := T_succ_le (collatzT^[u] x)
    nlinarith

theorem three_halves_pow_le {x : ℕ} (hx : 1 ≤ x) :
    (3 / 2 : ℝ) ^ ell x * ((x : ℝ) + 1) ≤ ((x : ℝ) + 1) ^ Real.logb 2 3 := by
  have hc : (1 : ℝ) ≤ Real.logb 2 3 := by
    rw [Real.le_logb_iff_rpow_le (by norm_num) (by norm_num)]; norm_num
  have hx1 : (0 : ℝ) < (x : ℝ) + 1 := by positivity
  have h2 : (2 : ℝ) ^ (Real.logb 2 3 - 1) = 3 / 2 := by
    rw [Real.rpow_sub_one (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)]
  have h3 : (2 : ℝ) ^ ell x ≤ (x : ℝ) + 1 := by exact_mod_cast two_pow_ell_le hx
  have h4 : ((2 : ℝ) ^ ell x) ^ (Real.logb 2 3 - 1) ≤ ((x : ℝ) + 1) ^ (Real.logb 2 3 - 1) :=
    Real.rpow_le_rpow (by positivity) h3 (by linarith)
  have h5 : ((2 : ℝ) ^ ell x) ^ (Real.logb 2 3 - 1) = (3 / 2) ^ ell x := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), mul_comm, Real.rpow_mul (by norm_num),
      h2, Real.rpow_natCast]
  have h6 : ((x : ℝ) + 1) ^ Real.logb 2 3
      = ((x : ℝ) + 1) * ((x : ℝ) + 1) ^ (Real.logb 2 3 - 1) := by
    rw [← Real.rpow_one_add' hx1.le (by linarith)]
    congr 1; ring
  rw [h6, mul_comm ((x : ℝ) + 1)]
  exact mul_le_mul_of_nonneg_right (h5 ▸ h4) hx1.le

/-- Every state inside a window is below `(x+1)^(log_2 3)` (shifted by one). -/
theorem window_le {x u : ℕ} (hx : 1 ≤ x) (hu : u ≤ ell x) :
    ((collatzT^[u] x : ℕ) : ℝ) + 1 ≤ ((x : ℝ) + 1) ^ Real.logb 2 3 := by
  refine (iter_succ_le x u).trans ((mul_le_mul_of_nonneg_right ?_ (by positivity)).trans
    (three_halves_pow_le hx))
  exact pow_le_pow_right₀ (by norm_num) hu

/-! ## Sampled states -/

theorem R_iter (m g : ℕ) : R^[g] m = collatzT^[tau m g] m := by
  induction g with
  | zero => simp [tau]
  | succ g ih =>
    rw [Function.iterate_succ_apply', ih, tau, ih, R, ← Function.iterate_add_apply, add_comm]

theorem tau_succ (m g : ℕ) : tau m (g + 1) = tau m g + ell (collatzT^[tau m g] m) := by
  rw [tau, R_iter]

theorem tau_lt_succ (m g : ℕ) : tau m g < tau m (g + 1) := by
  have := ell_pos (collatzT^[tau m g] m)
  rw [tau_succ]; omega

theorem tau_mono (m : ℕ) : Monotone (tau m) :=
  monotone_nat_of_le_succ fun g => (tau_lt_succ m g).le

theorem tau_strictMono (m : ℕ) : StrictMono (tau m) :=
  strictMono_nat_of_lt_succ fun g => tau_lt_succ m g

theorem le_tau (m g : ℕ) : g ≤ tau m g := (tau_strictMono m).id_le g

theorem exists_window (m k : ℕ) : ∃ g, tau m g ≤ k ∧ k ≤ tau m (g + 1) := by
  induction k with
  | zero => exact ⟨0, by simp [tau]⟩
  | succ k ih =>
    obtain ⟨g, h1, h2⟩ := ih
    by_cases h : k + 1 ≤ tau m (g + 1)
    · exact ⟨g, by omega, h⟩
    · refine ⟨g + 1, by omega, ?_⟩
      have := tau_lt_succ m (g + 1)
      omega

theorem lam_nonneg (t m : ℕ) : 0 ≤ lam t m := by unfold lam; positivity

/-- The sampled-maximum estimate: on a distinct prefix `[0, N]` of the orbit
of `m` with every sampled `lambda` at most `B`, the maximal sampled state `X`
satisfies `X^9 ≤ 144 (m B)^12` and bounds every orbit state up to `N` by
`(X+1)^(log_2 3) - 1`. -/
theorem sample_bound {m N : ℕ} (hm : 1 ≤ m) {B : ℝ} (hd : DistinctUpTo m N)
    (hB : ∀ g, lam (tau m g) m ≤ B) :
    ∃ X : ℕ, 1 ≤ X ∧ ((X : ℝ)) ^ 9 ≤ 144 * ((m : ℝ) * B) ^ 12 ∧
      ∀ k ≤ N, ((collatzT^[k] m : ℕ) : ℝ) + 1 ≤ ((X : ℝ) + 1) ^ Real.logb 2 3 := by
  set s : ℕ → ℕ := fun g => collatzT^[tau m g] m with hs
  have hspos : ∀ g, 1 ≤ s g := fun g => iter_pos (by omega) _
  set G := (Finset.range (N + 1)).filter fun g => tau m g ≤ N with hG
  have hG0 : 0 ∈ G := by simp [hG, tau]
  obtain ⟨gs, hgsG, hgsmax⟩ := Finset.exists_max_image G s ⟨0, hG0⟩
  have hgs : tau m gs ≤ N := (Finset.mem_filter.1 hgsG).2
  set X := s gs with hX
  have hX1 : 1 ≤ X := hspos gs
  have hmemG : ∀ g, tau m g ≤ N → g ∈ G := fun g hg =>
    Finset.mem_filter.2 ⟨Finset.mem_range.2 (by have := le_tau m g; omega), hg⟩
  have hsX : ∀ g, tau m g ≤ N → s g ≤ X := fun g hg => hgsmax g (hmemG g hg)
  have hle : ∀ g ≤ gs, tau m g ≤ N := fun g hg => (tau_mono m hg).trans hgs
  -- distinct samples
  have hcnt : gs + 1 ≤ X := by
    have h : (Finset.range (gs + 1)).card ≤ (Finset.Icc 1 X).card := by
      apply Finset.card_le_card_of_injOn s
      · intro g hg
        simp only [Finset.coe_range, Set.mem_Iio] at hg
        simp only [Finset.coe_Icc, Set.mem_Icc]
        exact ⟨hspos g, hsX g (hle g (by omega))⟩
      · intro g hg h hh hgh
        simp only [Finset.coe_range, Set.mem_Iio] at hg hh
        have := hd _ _ (hle g (by omega)) (hle h (by omega)) hgh
        exact (tau_strictMono m).injective this
    simpa using h
  -- the elapsed time to the maximal sample
  have htau : ∀ g ≤ gs, tau m g ≤ g * ell X := by
    intro g
    induction g with
    | zero => intro _; simp [tau]
    | succ g ih =>
      intro hg
      have h1 := ih (by omega)
      have h2 : ell (s g) ≤ ell X := ell_mono (hsX g (hle g (by omega)))
      rw [tau_succ]
      have : tau m g + ell (collatzT^[tau m g] m) ≤ g * ell X + ell X := by
        have h3 : ell (collatzT^[tau m g] m) ≤ ell X := h2
        omega
      calc _ ≤ g * ell X + ell X := this
        _ = (g + 1) * ell X := by ring
  have hell1 := ell_pos X
  have htau1 : tau m gs + 1 ≤ X * ell X := by
    have := htau gs le_rfl
    have h2 : gs * ell X + 1 ≤ X * ell X := by
      have : gs + 1 ≤ X := hcnt
      nlinarith
    omega
  -- the carry bound at the maximal sample
  have hform := orbit_formula (by omega : 0 < m) (tau m gs)
  have hcar := carry_pow_le (hd.mono hgs)
  have hlam0 := lam_nonneg (tau m gs) m
  have hcar0 : 0 ≤ carry (tau m gs) m := by
    unfold carry; apply Finset.prod_nonneg; intro i _; split_ifs <;> positivity
  have hmB : (m : ℝ) * lam (tau m gs) m ≤ (m : ℝ) * B :=
    mul_le_mul_of_nonneg_left (hB gs) (by positivity)
  have hP : ((m : ℝ) * lam (tau m gs) m) ^ 6 ≤ ((m : ℝ) * B) ^ 6 :=
    pow_le_pow_left₀ (by positivity) hmB 6
  have hXR : ((X : ℕ) : ℝ) = (m : ℝ) * lam (tau m gs) m * carry (tau m gs) m := hform
  have htauR : (tau m gs : ℝ) + 1 ≤ (X : ℝ) * ell X := by exact_mod_cast htau1
  have hX6 : (X : ℝ) ^ 6 ≤ ((m : ℝ) * B) ^ 6 * (6 * ((X : ℝ) * ell X)) := by
    have e : (X : ℝ) ^ 6 = ((m : ℝ) * lam (tau m gs) m) ^ 6 * carry (tau m gs) m ^ 6 := by
      rw [← mul_pow, ← hXR]
    rw [e]
    have h1 : carry (tau m gs) m ^ 6 ≤ 6 * ((X : ℝ) * ell X) := by
      refine hcar.trans ?_; linarith
    exact mul_le_mul hP h1 (by positivity) (by positivity)
  have hLsq : ((ell X : ℝ)) ^ 2 ≤ 4 * X := by exact_mod_cast ell_sq_le hX1
  have hXpos : (0 : ℝ) < X := by exact_mod_cast hX1
  have hP0 : (0 : ℝ) ≤ ((m : ℝ) * B) ^ 6 := by
    have : 0 ≤ (m : ℝ) * B := (by positivity : (0 : ℝ) ≤ m * lam (tau m gs) m).trans hmB
    positivity
  have hX9 : (X : ℝ) ^ 9 ≤ 144 * ((m : ℝ) * B) ^ 12 := by
    have h1 : ((X : ℝ) ^ 6) ^ 2 ≤ (((m : ℝ) * B) ^ 6 * (6 * ((X : ℝ) * ell X))) ^ 2 :=
      pow_le_pow_left₀ (by positivity) hX6 2
    have h2 : (((m : ℝ) * B) ^ 6 * (6 * ((X : ℝ) * ell X))) ^ 2
        = 36 * (((m : ℝ) * B) ^ 6) ^ 2 * (X : ℝ) ^ 2 * (ell X : ℝ) ^ 2 := by ring
    have h3 : 36 * (((m : ℝ) * B) ^ 6) ^ 2 * (X : ℝ) ^ 2 * (ell X : ℝ) ^ 2
        ≤ 36 * (((m : ℝ) * B) ^ 6) ^ 2 * (X : ℝ) ^ 2 * (4 * X) :=
      mul_le_mul_of_nonneg_left hLsq (by positivity)
    have h4 : (X : ℝ) ^ 3 * (X : ℝ) ^ 9 ≤ (X : ℝ) ^ 3 * (144 * ((m : ℝ) * B) ^ 12) := by
      calc (X : ℝ) ^ 3 * (X : ℝ) ^ 9 = ((X : ℝ) ^ 6) ^ 2 := by ring
        _ ≤ _ := h1
        _ = _ := h2
        _ ≤ _ := h3
        _ = _ := by ring
    exact le_of_mul_le_mul_left h4 (by positivity)
  refine ⟨X, hX1, hX9, ?_⟩
  intro k hk
  obtain ⟨g, hg1, hg2⟩ := exists_window m k
  have hgN : tau m g ≤ N := by omega
  have hsg : (s g : ℕ) ≤ X := hsX g hgN
  have hkeq : collatzT^[k] m = collatzT^[k - tau m g] (s g) := by
    rw [hs]; simp only
    rw [← Function.iterate_add_apply]
    congr 1; omega
  have hu : k - tau m g ≤ ell (s g) := by
    have := tau_succ m g
    show _ ≤ ell (collatzT^[tau m g] m)
    omega
  rw [hkeq]
  refine (window_le (hspos g) hu).trans ?_
  have hc : 0 ≤ Real.logb 2 3 := Real.logb_nonneg (by norm_num) (by norm_num)
  apply Real.rpow_le_rpow (by positivity) _ hc
  have : (s g : ℝ) ≤ X := by exact_mod_cast hsg
  linarith

/-! ## From finiteness of `D` to a bound on every sampled coefficient -/

theorem term_nonneg (q : ℕ × ℕ) : 0 ≤ term q := by
  unfold term
  exact mul_nonneg (Real.rpow_nonneg (by unfold vv; positivity) _)
    (Real.rpow_nonneg (lam_nonneg _ _) _)

/-- Each sampled coefficient is at most `C^(20/7) (m+1)^5`, `C = D`. -/
theorem lam_le (hsum : Summable term) {m : ℕ} (hm : 1 ≤ m) (g : ℕ) :
    lam (tau m g) m ≤ (∑' q, term q) ^ ((20 : ℝ) / 7) * ((m : ℝ) + 1) ^ 5 := by
  obtain ⟨a, rfl⟩ : ∃ a, m = a + 1 := ⟨m - 1, by omega⟩
  have h1 : term (a, g) ≤ ∑' q, term q :=
    hsum.le_tsum (a, g) (fun j _ => term_nonneg j)
  have hC : 0 ≤ ∑' q, term q := tsum_nonneg term_nonneg
  set u : ℝ := ((a + 1 : ℕ) : ℝ) + 1 with hu
  have hu0 : 0 < u := by positivity
  set l := lam (tau (a + 1) g) (a + 1) with hl
  have hl0 : 0 ≤ l := lam_nonneg _ _
  have hv : (u ^ ((5 : ℝ) / 4))⁻¹ ≤ vv (a + 1) := by
    unfold vv
    rw [← one_div]
    apply div_le_div_of_nonneg_right _ (by positivity)
    exact one_le_pow₀ (by norm_num)
  have hv2 : ((u ^ ((5 : ℝ) / 4))⁻¹) ^ ((7 : ℝ) / 5) ≤ vv (a + 1) ^ ((7 : ℝ) / 5) :=
    Real.rpow_le_rpow (by positivity) hv (by norm_num)
  have hv3 : ((u ^ ((5 : ℝ) / 4))⁻¹) ^ ((7 : ℝ) / 5) = (u ^ ((7 : ℝ) / 4))⁻¹ := by
    rw [Real.inv_rpow (by positivity), ← Real.rpow_mul hu0.le]
    norm_num
  have h2 : (u ^ ((7 : ℝ) / 4))⁻¹ * l ^ ((7 : ℝ) / 20) ≤ ∑' q, term q := by
    refine le_trans ?_ h1
    unfold term
    rw [← hv3]
    exact mul_le_mul_of_nonneg_right hv2 (Real.rpow_nonneg hl0 _)
  have h3 : l ^ ((7 : ℝ) / 20) ≤ (∑' q, term q) * u ^ ((7 : ℝ) / 4) := by
    rw [inv_mul_le_iff₀ (by positivity)] at h2
    linarith
  have h4 : l = (l ^ ((7 : ℝ) / 20)) ^ ((20 : ℝ) / 7) := by
    rw [← Real.rpow_mul hl0]; norm_num
  calc l = (l ^ ((7 : ℝ) / 20)) ^ ((20 : ℝ) / 7) := h4
    _ ≤ ((∑' q, term q) * u ^ ((7 : ℝ) / 4)) ^ ((20 : ℝ) / 7) :=
        Real.rpow_le_rpow (Real.rpow_nonneg hl0 _) h3 (by norm_num)
    _ = (∑' q, term q) ^ ((20 : ℝ) / 7) * u ^ 5 := by
        rw [Real.mul_rpow hC (by positivity), ← Real.rpow_mul hu0.le]
        have : (7 : ℝ) / 4 * (20 / 7) = ((5 : ℕ) : ℝ) := by norm_num
        rw [this, Real.rpow_natCast]

/-! ## The orbit bound and eventual periodicity -/

/-- The constant `K2 = (144 K1^12)^(1/9)`, `K1 = D^(20/7)`. -/
noncomputable def kConst (D : ℝ) : ℝ :=
  (144 * (D ^ ((20 : ℝ) / 7)) ^ 12) ^ (((9 : ℕ) : ℝ)⁻¹)

/-- The constant `A` of the statement, a function of `D`. -/
noncomputable def aConst (D : ℝ) : ℝ :=
  (kConst D + 1) ^ Real.logb 2 3

theorem kConst_pow (D : ℝ) :
    kConst D ^ 9 = 144 * (D ^ ((20 : ℝ) / 7)) ^ 12 := by
  unfold kConst
  exact Real.rpow_inv_natCast_pow (by positivity) (by norm_num)

/-- On a distinct prefix every orbit state is at most `A (m+1)^(8 log_2 3)`. -/
theorem prefix_bound (hsum : Summable term) {m N : ℕ} (hm : 1 ≤ m)
    (hd : DistinctUpTo m N) (k : ℕ) (hk : k ≤ N) :
    ((collatzT^[k] m : ℕ) : ℝ) ≤
      aConst (∑' q, term q) * ((m : ℝ) + 1) ^ (8 * Real.logb 2 3) := by
  set D := ∑' q, term q
  have hD0 : 0 ≤ D := tsum_nonneg term_nonneg
  set K1 : ℝ := D ^ ((20 : ℝ) / 7) with hK1
  have hK10 : 0 ≤ K1 := Real.rpow_nonneg hD0 _
  set u : ℝ := (m : ℝ) + 1 with hu
  have hu1 : 1 ≤ u := by rw [hu]; have : (0 : ℝ) ≤ m := Nat.cast_nonneg m; linarith
  obtain ⟨X, hX1, hX9, hXk⟩ := sample_bound (B := K1 * u ^ 5) hm hd
    (fun g => lam_le hsum hm g)
  have hmu : (m : ℝ) ≤ u := by rw [hu]; linarith
  have hmB : (m : ℝ) * (K1 * u ^ 5) ≤ K1 * u ^ 6 := by
    have : (m : ℝ) * (K1 * u ^ 5) ≤ u * (K1 * u ^ 5) :=
      mul_le_mul_of_nonneg_right hmu (by positivity)
    calc _ ≤ _ := this
      _ = _ := by ring
  have hm0 : (0 : ℝ) ≤ (m : ℝ) * (K1 * u ^ 5) := by positivity
  have hX9' : (X : ℝ) ^ 9 ≤ (kConst D * u ^ 8) ^ 9 := by
    have e : (kConst D * u ^ 8) ^ 9 = 144 * (K1 * u ^ 6) ^ 12 := by
      rw [mul_pow, kConst_pow D, ← hK1]; ring
    rw [e]
    refine hX9.trans ?_
    have h1 : ((m : ℝ) * (K1 * u ^ 5)) ^ 12 ≤ (K1 * u ^ 6) ^ 12 :=
      pow_le_pow_left₀ hm0 hmB 12
    linarith
  have hXle : (X : ℝ) ≤ kConst D * u ^ 8 :=
    le_of_pow_le_pow_left₀ (by norm_num) (by unfold kConst; positivity) hX9'
  have hX1' : (X : ℝ) + 1 ≤ (kConst D + 1) * u ^ 8 := by
    have : (1 : ℝ) ≤ u ^ 8 := one_le_pow₀ hu1
    nlinarith
  have hc : 0 ≤ Real.logb 2 3 := Real.logb_nonneg (by norm_num) (by norm_num)
  have hk0 : (0 : ℝ) ≤ kConst D := by unfold kConst; positivity
  calc ((collatzT^[k] m : ℕ) : ℝ) ≤ ((collatzT^[k] m : ℕ) : ℝ) + 1 := by linarith
    _ ≤ ((X : ℝ) + 1) ^ Real.logb 2 3 := hXk k hk
    _ ≤ ((kConst D + 1) * u ^ 8) ^ Real.logb 2 3 :=
        Real.rpow_le_rpow (by positivity) hX1' hc
    _ = aConst D * u ^ (8 * Real.logb 2 3) := by
        rw [Real.mul_rpow (by positivity) (by positivity), aConst,
          ← Real.rpow_natCast, ← Real.rpow_mul (by linarith)]
        norm_num

/-- Boundedness and eventual periodicity of the orbit of `m`. -/
theorem orbit_bound (hsum : Summable term) {m : ℕ} (hm : 1 ≤ m) :
    (∃ a p : ℕ, 0 < p ∧ collatzT^[p] (collatzT^[a] m) = collatzT^[a] m) ∧
    ∀ t : ℕ, ((collatzT^[t] m : ℕ) : ℝ) ≤
      aConst (∑' q, term q) * ((m : ℝ) + 1) ^ (8 * Real.logb 2 3) := by
  set M := aConst (∑' q, term q) * ((m : ℝ) + 1) ^ (8 * Real.logb 2 3) with hM
  have hdist0 : DistinctUpTo m 0 := by
    intro i j hi hj _; omega
  by_cases hall : ∀ N, DistinctUpTo m N
  · exfalso
    have hinj : Function.Injective (fun k => collatzT^[k] m) := by
      intro i j hij
      exact hall (max i j) i j (le_max_left _ _) (le_max_right _ _) hij
    have hfin : (Set.range fun k => collatzT^[k] m).Finite := by
      refine (Set.finite_Iic ⌈M⌉₊).subset ?_
      rintro _ ⟨k, rfl⟩
      simp only [Set.mem_Iic]
      have h := (prefix_bound hsum hm (hall k) k le_rfl).trans (Nat.le_ceil M)
      exact_mod_cast h
    exact Set.infinite_range_of_injective hinj hfin
  · push Not at hall
    have hex : ∃ N, ¬ DistinctUpTo m N := by
      obtain ⟨N, hN⟩ := hall; exact ⟨N, hN⟩
    classical
    set N1 := Nat.find hex with hN1
    have hN1spec : ¬ DistinctUpTo m N1 := Nat.find_spec hex
    have hN1pos : 0 < N1 := by
      rcases Nat.eq_zero_or_pos N1 with h | h
      · exact absurd (h ▸ hdist0) hN1spec
      · exact h
    have hprev : DistinctUpTo m (N1 - 1) := by
      by_contra hc
      exact Nat.find_min hex (by omega : N1 - 1 < N1) hc
    have hrep : ∃ a, a < N1 ∧ collatzT^[a] m = collatzT^[N1] m := by
      unfold DistinctUpTo at hN1spec
      push Not at hN1spec
      obtain ⟨i, j, hi, hj, hij, hne⟩ := hN1spec
      by_cases hi' : i = N1
      · exact ⟨j, by omega, hij.symm ▸ (by rw [hi']) ⟩
      · by_cases hj' : j = N1
        · exact ⟨i, by omega, by rw [hij, hj']⟩
        · exact absurd (hprev i j (by omega) (by omega) hij) hne
    obtain ⟨a, haN, hax⟩ := hrep
    have hcover : ∀ t, ∃ k ≤ N1 - 1, collatzT^[t] m = collatzT^[k] m := by
      intro t
      induction t using Nat.strong_induction_on with
      | _ t ih =>
        by_cases ht : t ≤ N1 - 1
        · exact ⟨t, ht, rfl⟩
        · obtain ⟨n, rfl⟩ : ∃ n, t = N1 + n := ⟨t - N1, by omega⟩
          have : collatzT^[N1 + n] m = collatzT^[a + n] m := by
            rw [add_comm N1 n, add_comm a n, Function.iterate_add_apply,
              Function.iterate_add_apply, ← hax]
          rw [this]
          exact ih (a + n) (by omega)
    refine ⟨⟨a, N1 - a, by omega, ?_⟩, ?_⟩
    · rw [← Function.iterate_add_apply, show N1 - a + a = N1 by omega, hax]
    · intro t
      obtain ⟨k, hk, htk⟩ := hcover t
      rw [htk]
      exact prefix_bound hsum hm hprev k hk

/-- **L10835.** Finiteness of the complete diagonal Green sum gives
eventual periodicity of every positive orbit, no divergent orbit, and the
uniform bound `A (m+1)^(8 log_2 3)`. -/
theorem claim : statement := by
  refine ⟨fun hsum => ⟨fun n hn => (orbit_bound hsum hn).1, fun n hn hT => ?_⟩,
    aConst, fun hsum m t hm => (orbit_bound hsum hm).2 t⟩
  obtain ⟨k, hk⟩ := (hT.eventually_gt_atTop ⌈aConst (∑' q, term q) *
    ((n : ℝ) + 1) ^ (8 * Real.logb 2 3)⌉₊).exists
  have h1 := (orbit_bound hsum hn).2 k
  have h2 := Nat.le_ceil (aConst (∑' q, term q) * ((n : ℝ) + 1) ^ (8 * Real.logb 2 3))
  have h3 : ((⌈aConst (∑' q, term q) * ((n : ℝ) + 1) ^ (8 * Real.logb 2 3)⌉₊ : ℕ) : ℝ) <
      ((collatzT^[k] n : ℕ) : ℝ) := by exact_mod_cast hk
  linarith

end Collatz.L10835
