/-
Collatz/G0Cycles/L2100_CoupledHeightDecomposition/Proof.lean -- proof of
claim L2100.

Wiki claim: wiki/theory/g0_cycles/L2100_coupled_height_decomposition (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The recurrence `2^g_i v_(i+1) = 3 v_i + c_i`: unrolling to
  `2^(G_n) v_n = 3^n v_0 + rho_c(g)` (`rec_unroll`), determination by the
  initial value (`rec_eq_of_zero`), uniqueness and existence of the
  (anti)periodic solution when `ε 2^G - 3^n ≠ 0` (`rec_unique`,
  `rec_exists`), and the numerators `D z_0 = rho`, `M y_0 = -rho_s`
  (`per_numerator`, `anti_numerator`).
* Heights: the window sums over `2t` are constant, so `h_(i+t) = -h_i`
  and `h_(i+1) = h_i + w_(i+t) - w_i` (`height_add_t`, `height_succ`).
* The normalized words: `alpha`, `beta` are positive, `t`-periodic of
  total `a` by case analysis on the signs of the heights (`omega` over
  `min`/`max`) and telescoping (`alpha_pos`, `beta_pos`, `alpha_add_t`,
  `sum_alpha`, `sum_beta`).
* The source equations `2^alpha_i S_(i+1) = 3 S_i + 1 + 2^H_i` and
  `2^alpha_i U_(i+1) = 3 U_i + s_i (1 - 2^H_i)` (`sumHalf_rec`,
  `difHalf_rec`), with the forcing identities `key_sum`, `key_dif`, and
  the (anti)periodicity of `S`, `U` (`sumHalf_add_t`, `difHalf_add_t`).
* Decomposition: `z^alpha + 2^H z^beta` and `y^alpha - 2^H y^beta` solve the
  same recurrences as `S`, `U` (`combo_per_rec`, `combo_anti_rec`), so
  uniqueness identifies them; the numerator identities follow at `i = 0`.
-/
import Collatz.G0Cycles.L2100_CoupledHeightDecomposition.Statement
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace Collatz.L2100

/-! The linear recurrence `2^g_i v_(i+1) = 3 v_i + c_i` -/

theorem two_zpow_ne_zero (n : ℤ) : (2 : ℚ) ^ n ≠ 0 :=
  zpow_ne_zero n (by norm_num)

/-- Unrolling: `2^(G_n) v_n = 3^n v_0 + rho_c(g)`. -/
theorem rec_unroll {g : ℕ → ℤ} {c v : ℕ → ℚ} (h : Rec g c v) (n : ℕ) :
    2 ^ (∑ k ∈ Finset.range n, g k) * v n = 3 ^ n * v 0 + rhoForced g c n := by
  induction n with
  | zero => simp [rhoForced]
  | succ n ih =>
    have hr : rhoForced g c (n + 1) = 3 * rhoForced g c n + 2 ^ (∑ k ∈ Finset.range n, g k) * c n := by
      unfold rhoForced
      rw [Finset.sum_range_succ, Finset.mul_sum]
      congr 1
      · refine Finset.sum_congr rfl fun j hj => ?_
        have hj := Finset.mem_range.mp hj
        have : n + 1 - 1 - j = (n - 1 - j) + 1 := by omega
        rw [this, pow_succ]; ring
      · simp
    rw [hr, Finset.sum_range_succ, zpow_add₀ (by norm_num), pow_succ]
    have := h n
    linear_combination (2 ^ (∑ k ∈ Finset.range n, g k)) * this + 3 * ih

/-- A solution is determined by its initial value. -/
theorem rec_eq_of_zero {g : ℕ → ℤ} {c u v : ℕ → ℚ} (hu : Rec g c u) (hv : Rec g c v)
    (h0 : u 0 = v 0) : u = v := by
  funext n
  induction n with
  | zero => exact h0
  | succ n ih =>
    have h1 := hu n
    have h2 := hv n
    rw [ih] at h1
    have := two_zpow_ne_zero (g n)
    exact mul_left_cancel₀ this (h1.trans h2.symm)

/-- Uniqueness of the `ε`-periodic solution. -/
theorem rec_unique {g : ℕ → ℤ} {c u v : ℕ → ℚ} {n : ℕ} {ε : ℚ} (hu : Rec g c u)
    (hv : Rec g c v) (hpu : u n = ε * u 0) (hpv : v n = ε * v 0)
    (hne : ε * 2 ^ (∑ k ∈ Finset.range n, g k) - 3 ^ n ≠ 0) : u = v := by
  apply rec_eq_of_zero hu hv
  have h1 := rec_unroll hu n
  have h2 := rec_unroll hv n
  rw [hpu] at h1
  rw [hpv] at h2
  have : (u 0 - v 0) * (ε * 2 ^ (∑ k ∈ Finset.range n, g k) - 3 ^ n) = 0 := by
    linear_combination h1 - h2
  rcases mul_eq_zero.mp this with h | h
  · linarith
  · exact absurd h hne

/-- The solution of the recurrence from an initial value. -/
noncomputable def solFrom (g : ℕ → ℤ) (c : ℕ → ℚ) (v0 : ℚ) : ℕ → ℚ
  | 0 => v0
  | i + 1 => (3 * solFrom g c v0 i + c i) / 2 ^ g i

theorem rec_solFrom (g : ℕ → ℤ) (c : ℕ → ℚ) (v0 : ℚ) : Rec g c (solFrom g c v0) := by
  intro i
  have := two_zpow_ne_zero (g i)
  simp only [solFrom]
  field_simp

/-- Existence of an `ε`-periodic solution. -/
theorem rec_exists {g : ℕ → ℤ} {c : ℕ → ℚ} {n : ℕ} {ε : ℚ} (hg : ∀ i, g (i + n) = g i)
    (hc : ∀ i, c (i + n) = ε * c i)
    (hne : ε * 2 ^ (∑ k ∈ Finset.range n, g k) - 3 ^ n ≠ 0) :
    ∃ v : ℕ → ℚ, Rec g c v ∧ ∀ i, v (i + n) = ε * v i := by
  set v0 := rhoForced g c n / (ε * 2 ^ (∑ k ∈ Finset.range n, g k) - 3 ^ n) with hv0
  have hrec := rec_solFrom g c v0
  have hn : solFrom g c v0 n = ε * solFrom g c v0 0 := by
    have h1 := rec_unroll hrec n
    have : solFrom g c v0 0 = v0 := rfl
    rw [this] at h1 ⊢
    have h2 : v0 * (ε * 2 ^ (∑ k ∈ Finset.range n, g k) - 3 ^ n) = rhoForced g c n := by
      rw [hv0]; field_simp
    have h3 : 2 ^ (∑ k ∈ Finset.range n, g k) * (solFrom g c v0 n - ε * v0) = 0 := by
      linear_combination h1 - h2
    rcases mul_eq_zero.mp h3 with h | h
    · exact absurd h (two_zpow_ne_zero _)
    · linarith
  refine ⟨solFrom g c v0, hrec, fun i => ?_⟩
  have := congrFun (rec_eq_of_zero (g := g) (c := fun i => ε * c i)
    (u := fun i => solFrom g c v0 (i + n)) (v := fun i => ε * solFrom g c v0 i)
    (fun i => by
      have := hrec (i + n)
      simp only [hg i, hc i] at this
      simpa [add_assoc, add_comm, add_left_comm] using this)
    (fun i => by
      have := hrec i
      simp only
      linear_combination ε * this)
    (by simpa using hn)) i
  exact this

/-! Heights -/

theorem window_two_t {w : ℕ → ℕ} {t : ℕ} (hw : ∀ i, w (i + 2 * t) = w i) (i : ℕ) :
    ∑ j ∈ Finset.range (2 * t), w (i + j) = ∑ j ∈ Finset.range (2 * t), w j := by
  induction i with
  | zero => simp
  | succ i ih =>
    have h1 := Finset.sum_range_succ (fun j => w (i + j)) (2 * t)
    have h2 := Finset.sum_range_succ' (fun j => w (i + j)) (2 * t)
    simp only [add_zero, hw i] at h1 h2
    rw [← ih]
    have e : ∑ j ∈ Finset.range (2 * t), w (i + (j + 1))
        = ∑ j ∈ Finset.range (2 * t), w (i + 1 + j) :=
      Finset.sum_congr rfl fun j _ => congrArg w (by ring)
    omega

theorem height_add_t {w : ℕ → ℕ} {t a : ℕ} (hw : ∀ i, w (i + 2 * t) = w i)
    (hs : ∑ i ∈ Finset.range (2 * t), w i = 2 * a) (i : ℕ) :
    height w t a (i + t) = -height w t a i := by
  have h := window_two_t hw i
  rw [hs, two_mul, Finset.sum_range_add] at h
  unfold height
  have h' : ∑ j ∈ Finset.range t, (w (i + t + j) : ℤ) + ∑ j ∈ Finset.range t, (w (i + j) : ℤ)
      = 2 * a := by
    have := congrArg (fun n : ℕ => (n : ℤ)) h
    push_cast at this
    have e : ∑ j ∈ Finset.range t, (w (i + (t + j)) : ℤ)
        = ∑ j ∈ Finset.range t, (w (i + t + j) : ℤ) :=
      Finset.sum_congr rfl fun j _ => congrArg (fun n => (w n : ℤ)) (by ring)
    linarith
  linarith

theorem height_succ (w : ℕ → ℕ) (t a i : ℕ) :
    height w t a (i + 1) = height w t a i + w (i + t) - w i := by
  unfold height
  have h1 := Finset.sum_range_succ (fun j => (w (i + j) : ℤ)) t
  have h2 := Finset.sum_range_succ' (fun j => (w (i + j) : ℤ)) t
  have e : ∑ j ∈ Finset.range t, (w (i + (j + 1)) : ℤ)
      = ∑ j ∈ Finset.range t, (w (i + 1 + j) : ℤ) :=
    Finset.sum_congr rfl fun j _ => congrArg (fun n => (w n : ℤ)) (by ring)
  simp only [add_zero] at h2
  linarith

theorem abs_height_add_t {w : ℕ → ℕ} {t a : ℕ} (hw : ∀ i, w (i + 2 * t) = w i)
    (hs : ∑ i ∈ Finset.range (2 * t), w i = 2 * a) (i : ℕ) :
    absHeight w t a (i + t) = absHeight w t a i := by
  unfold absHeight
  rw [height_add_t hw hs, abs_neg]

/-! Sign lemmas for the key forcing identities -/

theorem key_sum (h : ℤ) :
    (2 : ℚ) ^ (-min h 0) * (1 + 2 ^ h) = 1 + 2 ^ |h| := by
  rcases le_or_gt 0 h with hh | hh
  · rw [min_eq_right hh, abs_of_nonneg hh]; simp
  · rw [min_eq_left hh.le, abs_of_neg hh, mul_add, ← zpow_add₀ (by norm_num)]
    simp [add_comm]

theorem key_dif (h : ℤ) (s : ℤ) (hs : h ≠ 0 → s = Int.sign h) :
    (2 : ℚ) ^ (-min h 0) * (1 - 2 ^ h) = s * (1 - 2 ^ |h|) := by
  rcases lt_trichotomy h 0 with hh | hh | hh
  · have := hs hh.ne
    rw [Int.sign_eq_neg_one_of_neg hh] at this
    rw [min_eq_left hh.le, abs_of_neg hh, mul_sub, ← zpow_add₀ (by norm_num), this]
    simp
  · subst hh; simp
  · have := hs hh.ne'
    rw [Int.sign_eq_one_of_pos hh] at this
    rw [min_eq_right hh.le, abs_of_pos hh, this]
    simp

/-! The recurrences of `S` and `U` -/

theorem sumHalf_rec {w : ℕ → ℕ} {t a : ℕ} {x : ℕ → ℚ}
    (hx : Rec (fun i => (w i : ℤ)) (fun _ => 1) x) :
    Rec (alpha w t a) (fun i => 1 + 2 ^ absHeight w t a i) (sumHalf w x t a) := by
  intro i
  have hx1 := hx i
  have hx2 := hx (i + t)
  simp only [] at hx1 hx2
  have e : i + t + 1 = i + 1 + t := by ring
  rw [e] at hx2
  have hh := height_succ w t a i
  unfold sumHalf alpha
  have hk := key_sum (height w t a i)
  have hAbs : absHeight w t a i = |height w t a i| := rfl
  set h := height w t a i
  set h' := height w t a (i + 1)
  set m := lowHeight w t a i
  set m' := lowHeight w t a (i + 1)
  have hk : (2 : ℚ) ^ (-m) * (1 + 2 ^ h) = 1 + 2 ^ absHeight w t a i := hk
  have hA : (2 : ℚ) ^ (w i + m' - m) = 2 ^ (w i : ℤ) * 2 ^ m' / 2 ^ m := by
    rw [zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num)]
  have hB : (2 : ℚ) ^ h' * 2 ^ (w i : ℤ) = 2 ^ h * 2 ^ (w (i + t) : ℤ) := by
    rw [← zpow_add₀ (by norm_num), ← zpow_add₀ (by norm_num)]
    congr 1; omega
  have hC : (2 : ℚ) ^ (-m) = (2 ^ m)⁻¹ := zpow_neg _ _
  have hC' : (2 : ℚ) ^ (-m') = (2 ^ m')⁻¹ := zpow_neg _ _
  rw [hA, hC, hC']
  have h2m := two_zpow_ne_zero m
  have h2m' := two_zpow_ne_zero m'
  rw [hC] at hk
  show _ = _ + (1 + 2 ^ absHeight w t a i)
  have h2e := two_zpow_ne_zero (w i : ℤ)
  field_simp
  have hk2 : (2 : ℚ) ^ m * (1 + 2 ^ absHeight w t a i) = 1 + 2 ^ h := by
    rw [← hk]; field_simp
  linear_combination hx1 + x (i + 1 + t) * hB + 2 ^ h * hx2 - hk2

theorem difHalf_rec {w : ℕ → ℕ} {t a : ℕ} {x : ℕ → ℚ} {s : ℕ → ℤ}
    (hx : Rec (fun i => (w i : ℤ)) (fun _ => 1) x)
    (hsg : ∀ i, height w t a i ≠ 0 → s i = Int.sign (height w t a i)) :
    Rec (alpha w t a) (fun i => (s i : ℚ) * (1 - 2 ^ absHeight w t a i)) (difHalf w x t a) := by
  intro i
  have hx1 := hx i
  have hx2 := hx (i + t)
  simp only [] at hx1 hx2
  have e : i + t + 1 = i + 1 + t := by ring
  rw [e] at hx2
  have hh := height_succ w t a i
  unfold difHalf alpha
  have hk := key_dif (height w t a i) (s i) (hsg i)
  have hAbs : absHeight w t a i = |height w t a i| := rfl
  set h := height w t a i
  set h' := height w t a (i + 1)
  set m := lowHeight w t a i
  set m' := lowHeight w t a (i + 1)
  have hk : (2 : ℚ) ^ (-m) * (1 - 2 ^ h) = s i * (1 - 2 ^ absHeight w t a i) := hk
  have hA : (2 : ℚ) ^ (w i + m' - m) = 2 ^ (w i : ℤ) * 2 ^ m' / 2 ^ m := by
    rw [zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num)]
  have hB : (2 : ℚ) ^ h' * 2 ^ (w i : ℤ) = 2 ^ h * 2 ^ (w (i + t) : ℤ) := by
    rw [← zpow_add₀ (by norm_num), ← zpow_add₀ (by norm_num)]
    congr 1; omega
  have hC : (2 : ℚ) ^ (-m) = (2 ^ m)⁻¹ := zpow_neg _ _
  have hC' : (2 : ℚ) ^ (-m') = (2 ^ m')⁻¹ := zpow_neg _ _
  rw [hA, hC, hC']
  have h2m := two_zpow_ne_zero m
  have h2m' := two_zpow_ne_zero m'
  rw [hC] at hk
  show _ = _ + (s i : ℚ) * (1 - 2 ^ absHeight w t a i)
  have h2e := two_zpow_ne_zero (w i : ℤ)
  field_simp
  have hk2 : (2 : ℚ) ^ m * ((s i : ℚ) * (1 - 2 ^ absHeight w t a i)) = 1 - 2 ^ h := by
    rw [← hk]; field_simp
  linear_combination hx1 - x (i + 1 + t) * hB - 2 ^ h * hx2 - hk2

/-! The normalized words -/

theorem alpha_pos {w : ℕ → ℕ} {t a : ℕ} (hpos : ∀ i, 1 ≤ w i) (i : ℕ) :
    0 < alpha w t a i := by
  have hh := height_succ w t a i
  have h1 := hpos i
  have h2 := hpos (i + t)
  unfold alpha lowHeight
  omega

theorem beta_pos {w : ℕ → ℕ} {t a : ℕ} (hpos : ∀ i, 1 ≤ w i) (i : ℕ) :
    0 < beta w t a i := by
  have hh := height_succ w t a i
  have h1 := hpos i
  have h2 := hpos (i + t)
  unfold beta alpha lowHeight absHeight
  rw [abs_eq_max_neg, abs_eq_max_neg]
  omega

theorem alpha_add_t {w : ℕ → ℕ} {t a : ℕ} (hw : ∀ i, w (i + 2 * t) = w i)
    (hs : ∑ i ∈ Finset.range (2 * t), w i = 2 * a) (i : ℕ) :
    alpha w t a (i + t) = alpha w t a i := by
  have h1 := height_add_t hw hs i
  have h2 := height_add_t hw hs (i + 1)
  have e : i + t + 1 = i + 1 + t := by ring
  have hh := height_succ w t a i
  unfold alpha lowHeight
  rw [e, h2, h1, hh]
  omega

theorem beta_add_t {w : ℕ → ℕ} {t a : ℕ} (hw : ∀ i, w (i + 2 * t) = w i)
    (hs : ∑ i ∈ Finset.range (2 * t), w i = 2 * a) (i : ℕ) :
    beta w t a (i + t) = beta w t a i := by
  have e : i + t + 1 = i + 1 + t := by ring
  unfold beta
  rw [alpha_add_t hw hs, e, abs_height_add_t hw hs, abs_height_add_t hw hs]

theorem sum_alpha {w : ℕ → ℕ} {t a : ℕ} (hw : ∀ i, w (i + 2 * t) = w i)
    (hs : ∑ i ∈ Finset.range (2 * t), w i = 2 * a) :
    ∑ i ∈ Finset.range t, alpha w t a i = a := by
  have h1 : ∀ i, alpha w t a i = (w i : ℤ) + (lowHeight w t a (i + 1) - lowHeight w t a i) := by
    intro i; unfold alpha; ring
  simp only [h1, Finset.sum_add_distrib]
  rw [Finset.sum_range_sub (fun i => lowHeight w t a i) t]
  have h2 : ∑ j ∈ Finset.range t, (w j : ℤ) = height w t a 0 + a := by
    unfold height; simp
  have h3 := height_add_t hw hs 0
  rw [zero_add] at h3
  rw [h2]
  unfold lowHeight
  rw [h3]
  omega

theorem sum_beta {w : ℕ → ℕ} {t a : ℕ} (hw : ∀ i, w (i + 2 * t) = w i)
    (hs : ∑ i ∈ Finset.range (2 * t), w i = 2 * a) :
    ∑ i ∈ Finset.range t, beta w t a i = a := by
  have h1 : ∀ i, beta w t a i = alpha w t a i + (absHeight w t a (i + 1) - absHeight w t a i) := by
    intro i; unfold beta; ring
  simp only [h1, Finset.sum_add_distrib]
  rw [Finset.sum_range_sub (fun i => absHeight w t a i) t, sum_alpha hw hs]
  have h3 := abs_height_add_t hw hs 0
  rw [zero_add] at h3
  rw [h3]; ring

/-! Periodicity of `S` and `U` -/

theorem sumHalf_add_t {w : ℕ → ℕ} {t a : ℕ} {x : ℕ → ℚ}
    (hw : ∀ i, w (i + 2 * t) = w i) (hs : ∑ i ∈ Finset.range (2 * t), w i = 2 * a)
    (hxper : ∀ i, x (i + 2 * t) = x i) (i : ℕ) :
    sumHalf w x t a (i + t) = sumHalf w x t a i := by
  have h1 := height_add_t hw hs i
  have hx : x (i + t + t) = x i := by
    rw [add_assoc, ← two_mul]; exact hxper i
  unfold sumHalf lowHeight
  rw [h1, hx]
  have hexp : -min (-height w t a i) 0 = -min (height w t a i) 0 + height w t a i := by omega
  rw [hexp, zpow_add₀ (by norm_num)]
  have hz : (2 : ℚ) ^ height w t a i * 2 ^ (-height w t a i) = 1 := by
    rw [← zpow_add₀ (by norm_num)]; simp
  linear_combination (2 ^ (-min (height w t a i) 0) * x i) * hz

theorem difHalf_add_t {w : ℕ → ℕ} {t a : ℕ} {x : ℕ → ℚ}
    (hw : ∀ i, w (i + 2 * t) = w i) (hs : ∑ i ∈ Finset.range (2 * t), w i = 2 * a)
    (hxper : ∀ i, x (i + 2 * t) = x i) (i : ℕ) :
    difHalf w x t a (i + t) = -difHalf w x t a i := by
  have h1 := height_add_t hw hs i
  have hx : x (i + t + t) = x i := by
    rw [add_assoc, ← two_mul]; exact hxper i
  unfold difHalf lowHeight
  rw [h1, hx]
  have hexp : -min (-height w t a i) 0 = -min (height w t a i) 0 + height w t a i := by omega
  rw [hexp, zpow_add₀ (by norm_num)]
  have hz : (2 : ℚ) ^ height w t a i * 2 ^ (-height w t a i) = 1 := by
    rw [← zpow_add₀ (by norm_num)]; simp
  linear_combination (-(2 ^ (-min (height w t a i) 0) * x i)) * hz

/-! Existence, uniqueness and numerators of the normalized solutions -/

theorem cast_pow_ne {t a : ℕ} (hD : 3 ^ t < 2 ^ a) :
    (2 : ℚ) ^ a - 3 ^ t ≠ 0 := by
  have : (3 : ℚ) ^ t < 2 ^ a := by exact_mod_cast hD
  linarith

theorem per_exists_unique {t a : ℕ} {g : ℕ → ℤ} (hg : ∀ i, g (i + t) = g i)
    (hsum : ∑ i ∈ Finset.range t, g i = a) (hD : 3 ^ t < 2 ^ a) :
    ∃! z, IsPerSol t g z := by
  have hne : (1 : ℚ) * 2 ^ (∑ k ∈ Finset.range t, g k) - 3 ^ t ≠ 0 := by
    rw [hsum, zpow_natCast, one_mul]; exact cast_pow_ne hD
  obtain ⟨v, hv, hvp⟩ := rec_exists (g := g) (c := fun _ => (1 : ℚ)) (n := t) (ε := 1) hg
    (fun i => by simp) hne
  refine ⟨v, ⟨fun i => by simpa using hvp i, hv⟩, fun u hu => ?_⟩
  exact rec_unique (n := t) (ε := 1) hu.2 hv (by simpa using hu.1 0) (by simpa using hvp 0) hne

theorem anti_exists_unique {t a : ℕ} {s : ℕ → ℤ} {g : ℕ → ℤ} (hg : ∀ i, g (i + t) = g i)
    (hsa : ∀ i, s (i + t) = -s i)
    (hsum : ∑ i ∈ Finset.range t, g i = a) :
    ∃! y, IsAntiSol t s g y := by
  have hne : (-1 : ℚ) * 2 ^ (∑ k ∈ Finset.range t, g k) - 3 ^ t ≠ 0 := by
    rw [hsum, zpow_natCast]
    have : (0 : ℚ) < 2 ^ a := by positivity
    have : (0 : ℚ) < 3 ^ t := by positivity
    linarith
  obtain ⟨v, hv, hvp⟩ := rec_exists (g := g) (c := fun i => (s i : ℚ)) (n := t) (ε := -1) hg
    (fun i => by simp [hsa i]) hne
  refine ⟨v, ⟨fun i => by simpa using hvp i, hv⟩, fun u hu => ?_⟩
  exact rec_unique (n := t) (ε := -1) hu.2 hv (by simpa using hu.1 0) (by simpa using hvp 0) hne

theorem per_numerator {t a : ℕ} {g : ℕ → ℤ} {z : ℕ → ℚ}
    (hsum : ∑ i ∈ Finset.range t, g i = a) (hz : IsPerSol t g z) :
    ((2 : ℚ) ^ a - 3 ^ t) * z 0 = rhoForced g (fun _ => 1) t := by
  have h := rec_unroll hz.2 t
  have h0 := hz.1 0
  rw [zero_add] at h0
  rw [hsum, zpow_natCast, h0] at h
  linear_combination h

theorem anti_numerator {t a : ℕ} {s : ℕ → ℤ} {g : ℕ → ℤ} {y : ℕ → ℚ}
    (hsum : ∑ i ∈ Finset.range t, g i = a) (hy : IsAntiSol t s g y) :
    ((2 : ℚ) ^ a + 3 ^ t) * y 0 = -rhoForced g (fun i => (s i : ℚ)) t := by
  have h := rec_unroll hy.2 t
  have h0 := hy.1 0
  rw [zero_add] at h0
  rw [hsum, zpow_natCast, h0] at h
  linear_combination -h

/-! Combining the two normalized solutions -/

theorem combo_per_rec {w : ℕ → ℕ} {t a : ℕ} {zα zβ : ℕ → ℚ}
    (hα : Rec (alpha w t a) (fun _ => 1) zα) (hβ : Rec (beta w t a) (fun _ => 1) zβ) :
    Rec (alpha w t a) (fun i => 1 + 2 ^ absHeight w t a i)
      (fun i => zα i + 2 ^ absHeight w t a i * zβ i) := by
  intro i
  have h1 := hα i
  have h2 := hβ i
  simp only [] at h1 h2
  have hB : (2 : ℚ) ^ alpha w t a i * 2 ^ absHeight w t a (i + 1)
      = 2 ^ beta w t a i * 2 ^ absHeight w t a i := by
    rw [← zpow_add₀ (by norm_num), ← zpow_add₀ (by norm_num)]
    congr 1; unfold beta; ring
  linear_combination h1 + 2 ^ absHeight w t a i * h2 + zβ (i + 1) * hB

theorem combo_anti_rec {w : ℕ → ℕ} {t a : ℕ} {s : ℕ → ℤ} {yα yβ : ℕ → ℚ}
    (hα : Rec (alpha w t a) (fun i => (s i : ℚ)) yα)
    (hβ : Rec (beta w t a) (fun i => (s i : ℚ)) yβ) :
    Rec (alpha w t a) (fun i => (s i : ℚ) * (1 - 2 ^ absHeight w t a i))
      (fun i => yα i - 2 ^ absHeight w t a i * yβ i) := by
  intro i
  have h1 := hα i
  have h2 := hβ i
  simp only [] at h1 h2
  have hB : (2 : ℚ) ^ alpha w t a i * 2 ^ absHeight w t a (i + 1)
      = 2 ^ beta w t a i * 2 ^ absHeight w t a i := by
    rw [← zpow_add₀ (by norm_num), ← zpow_add₀ (by norm_num)]
    congr 1; unfold beta; ring
  linear_combination h1 - 2 ^ absHeight w t a i * h2 - yβ (i + 1) * hB

/-- The claim. -/
theorem claim : statement := by
  intro t a w x s hpos hper hsum hD hxper hxrec _ hsg hsa
  have hsα := sum_alpha hper hsum
  have hsβ := sum_beta hper hsum
  have hαp : ∀ i, alpha w t a (i + t) = alpha w t a i := alpha_add_t hper hsum
  have hβp : ∀ i, beta w t a (i + t) = beta w t a i := beta_add_t hper hsum
  refine ⟨⟨alpha_pos hpos, hαp, hsα⟩, ⟨beta_pos hpos, hβp, hsβ⟩,
    per_exists_unique hαp hsα hD, per_exists_unique hβp hsβ hD,
    anti_exists_unique hαp hsa hsα, anti_exists_unique hβp hsa hsβ, ?_⟩
  intro zα zβ yα yβ hzα hzβ hyα hyβ
  have hne : (1 : ℚ) * 2 ^ (∑ k ∈ Finset.range t, alpha w t a k) - 3 ^ t ≠ 0 := by
    rw [hsα, zpow_natCast, one_mul]; exact cast_pow_ne hD
  have hne' : (-1 : ℚ) * 2 ^ (∑ k ∈ Finset.range t, alpha w t a k) - 3 ^ t ≠ 0 := by
    rw [hsα, zpow_natCast]
    have : (0 : ℚ) < 2 ^ a := by positivity
    have : (0 : ℚ) < 3 ^ t := by positivity
    linarith
  have hS : ∀ i, sumHalf w x t a i = zα i + 2 ^ absHeight w t a i * zβ i := by
    intro i
    have := congrFun (rec_unique (n := t) (ε := 1) (sumHalf_rec (t := t) (a := a) hxrec)
      (combo_per_rec hzα.2 hzβ.2)
      (by simpa using sumHalf_add_t hper hsum hxper 0)
      (by
        have h1 := hzα.1 0
        have h2 := hzβ.1 0
        have h3 := abs_height_add_t hper hsum 0
        simp only [zero_add] at h1 h2 h3 ⊢
        rw [h1, h2, h3]; ring)
      hne) i
    exact this
  have hU : ∀ i, difHalf w x t a i = yα i - 2 ^ absHeight w t a i * yβ i := by
    intro i
    have := congrFun (rec_unique (n := t) (ε := -1) (difHalf_rec (t := t) (a := a) hxrec hsg)
      (combo_anti_rec hyα.2 hyβ.2)
      (by simpa using difHalf_add_t hper hsum hxper 0)
      (by
        have h1 := hyα.1 0
        have h2 := hyβ.1 0
        have h3 := abs_height_add_t hper hsum 0
        simp only [zero_add] at h1 h2 h3 ⊢
        rw [h1, h2, h3]; ring)
      hne') i
    exact this
  refine ⟨hS, hU, ?_, ?_⟩
  · rw [hS 0]
    linear_combination per_numerator hsα hzα
      + 2 ^ absHeight w t a 0 * per_numerator hsβ hzβ
  · rw [hU 0]
    linear_combination anti_numerator hsα hyα - 2 ^ absHeight w t a 0 * anti_numerator hsβ hyβ

end Collatz.L2100
