/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Fence.lean --
claim L607, N14 and N14.1: the LP certificate for every non-Sturmian
factor, its computed table, and the subshift ceiling.

The rotation number `beta = log_r 2` enters only through exact integer
tests: the convergents `15601/9126 < beta < 665/389` (`3^p` against
`2^(p+q)`), the identity `r^(a + b beta) = (3/2)^a 2^b`, and the fact
that `k beta` is never an integer. `G(m)` is evaluated by a
kernel-checked sign certificate over `1 ≤ k ≤ 60`; every fence
comparison `m eps_H ≤ a + b beta` is the rational test
`(1 + 1/n_H)^m ≤ (3/2)^a 2^b`.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Phase

namespace Collatz.L607

open Filter

/-! ### The rotation number by exact integer tests -/

private lemma log_three_halves_pos : 0 < Real.log (3 / 2 : ℝ) := Real.log_pos (by norm_num)

/-- `p/q < beta` from the integer test `3^p < 2^(p+q)`. -/
private lemma lt_afsBeta_of (p q : ℕ) (hq : 0 < q) (h : 3 ^ p < 2 ^ (p + q)) :
    (p : ℝ) / q < afsBeta := by
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have h' : ((3 : ℝ) / 2) ^ p < 2 ^ q := by
    rw [div_pow, div_lt_iff₀ (by positivity), ← pow_add, add_comm]
    exact_mod_cast h
  have hl := Real.log_lt_log (by positivity) h'
  rw [Real.log_pow, Real.log_pow] at hl
  unfold afsBeta Real.logb
  rw [div_lt_div_iff₀ hq' log_three_halves_pos]
  linarith

/-- `beta < p/q` from the integer test `2^(p+q) < 3^p`. -/
private lemma afsBeta_lt_of (p q : ℕ) (hq : 0 < q) (h : 2 ^ (p + q) < 3 ^ p) :
    afsBeta < (p : ℝ) / q := by
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have h' : (2 : ℝ) ^ q < ((3 : ℝ) / 2) ^ p := by
    rw [div_pow, lt_div_iff₀ (by positivity), ← pow_add, add_comm]
    exact_mod_cast h
  have hl := Real.log_lt_log (by positivity) h'
  rw [Real.log_pow, Real.log_pow] at hl
  unfold afsBeta Real.logb
  rw [div_lt_div_iff₀ log_three_halves_pos hq']
  linarith

/-- `beta > 15601/9126` (a convergent of `beta`). -/
lemma fence_beta_gt : (15601 : ℝ) / 9126 < afsBeta := by
  have := lt_afsBeta_of 15601 9126 (by norm_num) (by decide +kernel)
  exact_mod_cast this

/-- `beta < 665/389` (a convergent of `beta`). -/
lemma fence_beta_lt : afsBeta < (665 : ℝ) / 389 := by
  have := afsBeta_lt_of 665 389 (by norm_num) (by decide +kernel)
  exact_mod_cast this

private lemma rpow_afsBeta : ((3 : ℝ) / 2) ^ afsBeta = 2 :=
  Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)

/-- `r^(a + b beta) = (3/2)^a 2^b`. -/
lemma fence_rpow_lin (a b : ℤ) :
    ((3 : ℝ) / 2) ^ ((a : ℝ) + b * afsBeta) = ((3 : ℝ) / 2) ^ a * (2 : ℝ) ^ b := by
  rw [Real.rpow_add (by norm_num), Real.rpow_intCast, mul_comm (b : ℝ),
    Real.rpow_mul (by norm_num), rpow_afsBeta, Real.rpow_intCast]

/-- `k beta` is never an integer for `k ≥ 1` (`3^N ≠ 2^(k+N)`). -/
private lemma natCast_mul_afsBeta_ne {k : ℕ} (hk : 1 ≤ k) (N : ℤ) :
    (k : ℝ) * afsBeta ≠ N := by
  intro h
  have h1 : ((3 : ℝ) / 2) ^ ((k : ℝ) * afsBeta) = ((3 : ℝ) / 2) ^ (N : ℝ) := by rw [h]
  rw [mul_comm, Real.rpow_mul (by norm_num), rpow_afsBeta, Real.rpow_natCast,
    Real.rpow_intCast] at h1
  have h2 : (2 : ℝ) ≤ 2 ^ k := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ k := pow_le_pow_right₀ (by norm_num) hk
  rcases N with N | N
  · simp only [Int.ofNat_eq_natCast, zpow_natCast] at h1
    rw [div_pow, eq_div_iff (by positivity), ← pow_add] at h1
    have h3 : 2 ^ (k + N) = 3 ^ N := by exact_mod_cast h1
    have h4 : 2 ∣ 2 ^ (k + N) := dvd_pow_self 2 (by omega)
    have h5 : (3 ^ N) % 2 = 1 := by
      rw [Nat.pow_mod]; simp
    omega
  · rw [zpow_negSucc] at h1
    have : (1 : ℝ) ≤ ((3 : ℝ) / 2) ^ (N + 1) := one_le_pow₀ (by norm_num)
    have : (((3 : ℝ) / 2) ^ (N + 1))⁻¹ ≤ 1 := inv_le_one_of_one_le₀ this
    linarith

/-! ### Distance to the nearest integer and the floor `G(m)` -/

private lemma le_afsDistZ_of {x v : ℝ} (N : ℤ) (h1 : v ≤ x - N) (h2 : v ≤ N + 1 - x) :
    v ≤ afsDistZ x := by
  unfold afsDistZ
  rcases le_or_gt (round x) N with h | h
  · have : (round x : ℝ) ≤ N := by exact_mod_cast h
    calc v ≤ x - round x := by linarith
      _ ≤ |x - round x| := le_abs_self _
  · have h' : N + 1 ≤ round x := h
    have : (N : ℝ) + 1 ≤ round x := by exact_mod_cast h'
    calc v ≤ -(x - round x) := by linarith
      _ ≤ |x - round x| := neg_le_abs _

private lemma afsDistZ_le (x : ℝ) (N : ℤ) : afsDistZ x ≤ |x - N| := round_le x N

private lemma afsDistZ_pos {k : ℕ} (hk : 1 ≤ k) : 0 < afsDistZ (k * afsBeta) :=
  abs_pos.2 (sub_ne_zero.2 (natCast_mul_afsBeta_ne hk _))

private lemma lpFloor_succ (m : ℕ) :
    lpFloor (m + 1) = min (lpFloor m) (afsDistZ (((m : ℝ) + 1) * afsBeta)) := by
  simp [lpFloor, List.range_succ, List.foldl_append]

private lemma lpFloor_le {m k : ℕ} (hk : 1 ≤ k) (hkm : k ≤ m) :
    lpFloor m ≤ afsDistZ (k * afsBeta) := by
  induction m with
  | zero => omega
  | succ m ih =>
      rw [lpFloor_succ]
      rcases Nat.lt_or_ge k (m + 1) with h | h
      · exact (min_le_left _ _).trans (ih (by omega))
      · have : k = m + 1 := by omega
        subst this
        push_cast
        exact min_le_right _ _

private lemma le_lpFloor {m : ℕ} {v : ℝ} (hm : 1 ≤ m)
    (h : ∀ k : ℕ, 1 ≤ k → k ≤ m → v ≤ afsDistZ (k * afsBeta)) : v ≤ lpFloor m := by
  induction m with
  | zero => omega
  | succ m ih =>
      rw [lpFloor_succ]
      have hlast := h (m + 1) (by omega) le_rfl
      push_cast at hlast
      rcases Nat.eq_zero_or_pos m with h0 | h0
      · subst h0
        have h1 := h 1 le_rfl le_rfl
        simp only [Nat.cast_one, one_mul] at h1
        exact le_min h1 hlast
      · exact le_min (ih h0 fun k hk hkm => h k hk (by omega)) hlast

private lemma lpFloor_pos (m : ℕ) : 0 < lpFloor m := by
  induction m with
  | zero =>
      have := afsDistZ_pos (k := 1) le_rfl
      simpa [lpFloor] using this
  | succ m ih =>
      rw [lpFloor_succ]
      have := afsDistZ_pos (k := m + 1) (by omega)
      push_cast at this
      exact lt_min ih this

private lemma lpFloor_antitone : Antitone lpFloor :=
  antitone_nat_of_succ_le fun m => by rw [lpFloor_succ]; exact min_le_left _ _

private lemma lpFloor_le_half (m : ℕ) : lpFloor m ≤ 1 / 2 :=
  (lpFloor_antitone (Nat.zero_le m)).trans (abs_sub_round _)

/-! ### Exact evaluation of `G(m)` -/

/-- A sound sign test for `c + d beta ≥ 0` from the convergent bounds. -/
private def fenceLinNonneg (c d : ℤ) : Bool :=
  if d = 0 then decide (0 ≤ c)
  else if 0 < d then decide (0 ≤ c * 9126 + d * 15601)
  else decide (0 ≤ c * 389 + d * 665)

private lemma fenceLinNonneg_sound {c d : ℤ} (h : fenceLinNonneg c d = true) :
    (0 : ℝ) ≤ c + d * afsBeta := by
  have hlo := fence_beta_gt
  have hhi := fence_beta_lt
  unfold fenceLinNonneg at h
  split_ifs at h with h0 h1
  · subst h0
    have : (0 : ℝ) ≤ c := by exact_mod_cast of_decide_eq_true h
    simpa using this
  · have hd : (0 : ℝ) < d := by exact_mod_cast h1
    have hc : (0 : ℝ) ≤ c * 9126 + d * 15601 := by exact_mod_cast of_decide_eq_true h
    nlinarith [mul_lt_mul_of_pos_left hlo hd]
  · have hd : (d : ℝ) < 0 := by
      have : d < 0 := by omega
      exact_mod_cast this
    have hc : (0 : ℝ) ≤ c * 389 + d * 665 := by exact_mod_cast of_decide_eq_true h
    nlinarith [mul_lt_mul_of_neg_left hhi hd]

/-- The certificate that `a + b beta ≤ ||k beta||` for all `1 ≤ k ≤ m`,
with `floor(k beta)` guessed from the lower convergent. -/
private def fenceFloorCheck (a b : ℤ) : ℕ → Bool
  | 0 => true
  | k + 1 =>
      fenceFloorCheck a b k &&
        (fenceLinNonneg (-(((k + 1 : ℕ) : ℤ) * 15601 / 9126 + a)) ((k + 1 : ℕ) - b) &&
          fenceLinNonneg (((k + 1 : ℕ) : ℤ) * 15601 / 9126 + 1 - a)
            (-((k + 1 : ℕ) : ℤ) - b))

private lemma fenceFloorCheck_sound {a b : ℤ} {m : ℕ} (h : fenceFloorCheck a b m = true) :
    ∀ k : ℕ, 1 ≤ k → k ≤ m → (a : ℝ) + b * afsBeta ≤ afsDistZ (k * afsBeta) := by
  induction m with
  | zero => intro k hk hkm; omega
  | succ m ih =>
      simp only [fenceFloorCheck, Bool.and_eq_true] at h
      obtain ⟨hm, h1, h2⟩ := h
      intro k hk hkm
      rcases Nat.lt_or_ge k (m + 1) with hlt | hge
      · exact ih hm k hk (by omega)
      · have : k = m + 1 := by omega
        subst this
        have s1 := fenceLinNonneg_sound h1
        have s2 := fenceLinNonneg_sound h2
        apply le_afsDistZ_of ((((m + 1 : ℕ) : ℤ) * 15601 / 9126))
        · push_cast at s1 ⊢; linarith
        · push_cast at s2 ⊢; linarith

/-- `G(m) = a + b beta` from a passing certificate and a witness `k₀ ≤ m`. -/
private lemma lpFloor_eq_of_check (a b : ℤ) (M m k₀ : ℕ) (N₀ : ℤ)
    (hc : fenceFloorCheck a b M = true) (hmM : m ≤ M) (hk₀ : 1 ≤ k₀) (hk₀m : k₀ ≤ m)
    (habs : |(k₀ : ℝ) * afsBeta - N₀| ≤ a + b * afsBeta) :
    lpFloor m = a + b * afsBeta :=
  le_antisymm ((lpFloor_le hk₀ hk₀m).trans ((afsDistZ_le _ _).trans habs))
    (le_lpFloor (by omega) fun k hk hkm => fenceFloorCheck_sound hc k hk (by omega))

private lemma lpFloor_eq_a {m : ℕ} (h1 : 1 ≤ m) (h2 : m ≤ 2) :
    lpFloor m = 2 - afsBeta := by
  have := lpFloor_eq_of_check 2 (-1) 2 m 1 2 (by decide +kernel) h2 (by norm_num) h1 (by
    have := fence_beta_gt; have := fence_beta_lt
    rw [abs_le]; constructor <;> push_cast <;> linarith)
  rw [this]; push_cast; ring

private lemma lpFloor_eq_b {m : ℕ} (h1 : 3 ≤ m) (h2 : m ≤ 6) :
    lpFloor m = 3 * afsBeta - 5 := by
  have := lpFloor_eq_of_check (-5) 3 6 m 3 5 (by decide +kernel) h2 (by norm_num) h1 (by
    have := fence_beta_gt; have := fence_beta_lt
    rw [abs_le]; constructor <;> push_cast <;> linarith)
  rw [this]; push_cast; ring

private lemma lpFloor_eq_c {m : ℕ} (h1 : 7 ≤ m) (h2 : m ≤ 23) :
    lpFloor m = 12 - 7 * afsBeta := by
  have := lpFloor_eq_of_check 12 (-7) 23 m 7 12 (by decide +kernel) h2 (by norm_num) h1 (by
    have := fence_beta_gt; have := fence_beta_lt
    rw [abs_le]; constructor <;> push_cast <;> linarith)
  rw [this]; push_cast; ring

private lemma lpFloor_eq_d {m : ℕ} (h1 : 24 ≤ m) (h2 : m ≤ 30) :
    lpFloor m = 24 * afsBeta - 41 := by
  have := lpFloor_eq_of_check (-41) 24 30 m 24 41 (by decide +kernel) h2 (by norm_num) h1 (by
    have := fence_beta_gt; have := fence_beta_lt
    rw [abs_le]; constructor <;> push_cast <;> linarith)
  rw [this]; push_cast; ring

private lemma lpFloor_eq_e {m : ℕ} (h1 : 31 ≤ m) (h2 : m ≤ 60) :
    lpFloor m = 53 - 31 * afsBeta := by
  have := lpFloor_eq_of_check 53 (-31) 60 m 31 53 (by decide +kernel) h2 (by norm_num) h1 (by
    have := fence_beta_gt; have := fence_beta_lt
    rw [abs_le]; constructor <;> push_cast <;> linarith)
  rw [this]; push_cast; ring

/-! ### The LP endpoints `A(w)`, `B(w)` -/

private lemma foldl_max_le_iff (l : List ℕ) (f : ℕ → ℝ) (init x : ℝ) :
    l.foldl (fun a i => max a (f i)) init ≤ x ↔ init ≤ x ∧ ∀ i ∈ l, f i ≤ x := by
  induction l generalizing init with
  | nil => simp
  | cons j l ih => simp [List.foldl_cons, ih, and_assoc]

private lemma le_foldl_min_iff (l : List ℕ) (f : ℕ → ℝ) (init x : ℝ) :
    x ≤ l.foldl (fun b i => min b (f i)) init ↔ x ≤ init ∧ ∀ i ∈ l, x ≤ f i := by
  induction l generalizing init with
  | nil => simp
  | cons j l ih => simp [List.foldl_cons, ih, and_assoc]

private lemma lt_foldl_min_iff (l : List ℕ) (f : ℕ → ℝ) (init x : ℝ) :
    x < l.foldl (fun b i => min b (f i)) init ↔ x < init ∧ ∀ i ∈ l, x < f i := by
  induction l generalizing init with
  | nil => simp
  | cons j l ih => simp [List.foldl_cons, ih, lt_min_iff, and_assoc]

private lemma foldl_max_cases (l : List ℕ) (f : ℕ → ℝ) (init : ℝ) :
    l.foldl (fun a i => max a (f i)) init = init ∨
      ∃ i ∈ l, l.foldl (fun a i => max a (f i)) init = f i := by
  induction l generalizing init with
  | nil => simp
  | cons j l ih =>
      rw [List.foldl_cons]
      rcases ih (max init (f j)) with h | ⟨i, hi, h⟩
      · rw [h]
        rcases max_choice init (f j) with h' | h'
        · exact Or.inl h'
        · exact Or.inr ⟨j, List.mem_cons_self, h'⟩
      · exact Or.inr ⟨i, List.mem_cons_of_mem _ hi, h⟩

private lemma foldl_min_cases (l : List ℕ) (f : ℕ → ℝ) (init : ℝ) :
    l.foldl (fun b i => min b (f i)) init = init ∨
      ∃ i ∈ l, l.foldl (fun b i => min b (f i)) init = f i := by
  induction l generalizing init with
  | nil => simp
  | cons j l ih =>
      rw [List.foldl_cons]
      rcases ih (min init (f j)) with h | ⟨i, hi, h⟩
      · rw [h]
        rcases min_choice init (f j) with h' | h'
        · exact Or.inl h'
        · exact Or.inr ⟨j, List.mem_cons_self, h'⟩
      · exact Or.inr ⟨i, List.mem_cons_of_mem _ hi, h⟩

private lemma mem_lpIdx {w : List ℕ} {a i : ℕ} :
    i ∈ (List.range w.length).filter (fun i => w[i]? = some a) ↔
      i < w.length ∧ w[i]? = some a := by
  simp

private lemma lpA_le_iff (w : List ℕ) (x : ℝ) :
    lpA w ≤ x ↔
      0 ≤ x ∧ ∀ i < w.length, w[i]? = some 1 → afsCut - lpPrefix w i ≤ x := by
  unfold lpA
  rw [foldl_max_le_iff]
  simp only [mem_lpIdx, and_imp]

private lemma le_lpB_iff (w : List ℕ) (x : ℝ) :
    x ≤ lpB w ↔
      x ≤ 1 ∧ ∀ i < w.length, w[i]? = some 2 → x ≤ afsCut - lpPrefix w i := by
  unfold lpB
  rw [le_foldl_min_iff]
  simp only [mem_lpIdx, and_imp]

private lemma lt_lpB_iff (w : List ℕ) (x : ℝ) :
    x < lpB w ↔ x < 1 ∧ ∀ i < w.length, w[i]? = some 2 → x < afsCut - lpPrefix w i := by
  unfold lpB
  rw [lt_foldl_min_iff]
  simp only [mem_lpIdx, and_imp]

private lemma lpA_cases (w : List ℕ) :
    lpA w = 0 ∨ ∃ i < w.length, w[i]? = some 1 ∧ lpA w = afsCut - lpPrefix w i := by
  unfold lpA
  rcases foldl_max_cases ((List.range w.length).filter (fun i => w[i]? = some 1))
    (fun i => afsCut - lpPrefix w i) 0 with h | ⟨i, hi, h⟩
  · exact Or.inl h
  · rw [mem_lpIdx] at hi
    exact Or.inr ⟨i, hi.1, hi.2, h⟩

private lemma lpB_cases (w : List ℕ) :
    lpB w = 1 ∨ ∃ i < w.length, w[i]? = some 2 ∧ lpB w = afsCut - lpPrefix w i := by
  unfold lpB
  rcases foldl_min_cases ((List.range w.length).filter (fun i => w[i]? = some 2))
    (fun i => afsCut - lpPrefix w i) 1 with h | ⟨i, hi, h⟩
  · exact Or.inl h
  · rw [mem_lpIdx] at hi
    exact Or.inr ⟨i, hi.1, hi.2, h⟩

private lemma lpPrefix_zero (w : List ℕ) : lpPrefix w 0 = 0 := by
  simp [lpPrefix]

private lemma lpPrefix_succ (w : List ℕ) {i : ℕ} (hi : i < w.length) :
    lpPrefix w (i + 1) = lpPrefix w i + w[i] - afsBeta := by
  unfold lpPrefix
  rw [List.take_add_one, List.getElem?_eq_getElem hi]
  simp only [Option.toList_some, List.sum_append, List.sum_singleton]
  push_cast
  ring

private lemma lpGap_nil : lpGap [] = -1 := by
  simp [lpGap, lpA, lpB]

/-! ### N14(1): the Sturmian language is the LP feasibility -/

private lemma one_sub_afsAlpha : 1 - afsAlpha = afsCut := by
  unfold afsAlpha afsCut; ring

/-- One rotation step: the fractional part advances by the coded letter minus `beta`. -/
private lemma fract_sturm_succ (φ : ℝ) (i : ℕ) :
    Int.fract (φ + ((i + 1 : ℕ) : ℝ) * afsAlpha) =
      Int.fract (φ + (i : ℝ) * afsAlpha) + sturmCoding φ i - afsBeta := by
  have hlo := fence_beta_gt
  have hhi := fence_beta_lt
  set q := Int.fract (φ + (i : ℝ) * afsAlpha) with hq
  have hq0 : 0 ≤ q := Int.fract_nonneg _
  have hq1 : q < 1 := Int.fract_lt_one _
  have hfl := Int.floor_add_fract (φ + (i : ℝ) * afsAlpha)
  unfold sturmCoding
  rw [one_sub_afsAlpha, ← hq]
  rw [Int.fract_eq_iff]
  unfold afsAlpha afsCut at *
  split_ifs with h
  · refine ⟨by push_cast; linarith, by push_cast; linarith,
      ⌊φ + (i : ℝ) * (2 - afsBeta)⌋ + 1, ?_⟩
    push_cast
    linarith
  · refine ⟨by push_cast; linarith, by push_cast; linarith,
      ⌊φ + (i : ℝ) * (2 - afsBeta)⌋, ?_⟩
    push_cast
    linarith

/-- Along an agreeing prefix, the rotation's fractional part is `frac φ + c_i`. -/
private lemma fract_sturm_eq (φ : ℝ) (w : List ℕ) :
    ∀ i ≤ w.length, (∀ j (hj : j < w.length), j < i → w[j] = sturmCoding φ j) →
      Int.fract (φ + (i : ℝ) * afsAlpha) = Int.fract φ + lpPrefix w i := by
  intro i
  induction i with
  | zero => intro _ _; simp [lpPrefix_zero]
  | succ i ih =>
      intro hi h
      rw [fract_sturm_succ, ih (by omega) (fun j hj hji => h j hj (by omega)),
        lpPrefix_succ w (by omega), h i (by omega) (by omega)]
      ring

private lemma sturmCoding_eq_one_iff (φ : ℝ) (i : ℕ) :
    sturmCoding φ i = 1 ↔ afsCut ≤ Int.fract (φ + i * afsAlpha) := by
  unfold sturmCoding; rw [one_sub_afsAlpha]; split_ifs with h <;> simp [h]

private lemma sturmCoding_eq_two_iff (φ : ℝ) (i : ℕ) :
    sturmCoding φ i = 2 ↔ Int.fract (φ + i * afsAlpha) < afsCut := by
  unfold sturmCoding; rw [one_sub_afsAlpha]
  split_ifs with h
  · simp only [show (1 : ℕ) ≠ 2 by decide, false_iff, not_lt]; exact h
  · simp only [true_iff]; exact lt_of_not_ge h

/-- N14(1). -/
private lemma sturmLang_iff {w : List ℕ} (hw : IsAfsOffsetWord w) :
    w ∈ sturmLang ↔ lpA w < lpB w := by
  constructor
  · rintro ⟨φ, hφ⟩
    have hq := fract_sturm_eq φ w
    have hA : lpA w ≤ Int.fract φ := by
      rw [lpA_le_iff]
      refine ⟨Int.fract_nonneg _, fun i hi hw1 => ?_⟩
      rw [List.getElem?_eq_getElem hi, Option.some_inj, hφ i hi, sturmCoding_eq_one_iff,
        hq i hi.le (fun j hj _ => hφ j hj)] at hw1
      linarith
    have hB : Int.fract φ < lpB w := by
      rw [lt_lpB_iff]
      refine ⟨Int.fract_lt_one _, fun i hi hw2 => ?_⟩
      rw [List.getElem?_eq_getElem hi, Option.some_inj, hφ i hi, sturmCoding_eq_two_iff,
        hq i hi.le (fun j hj _ => hφ j hj)] at hw2
      linarith
    exact lt_of_le_of_lt hA hB
  · intro hAB
    refine ⟨lpA w, ?_⟩
    have hA0 : 0 ≤ lpA w := ((lpA_le_iff w _).1 le_rfl).1
    have hB1 : lpB w ≤ 1 := ((le_lpB_iff w _).1 le_rfl).1
    have hfA : Int.fract (lpA w) = lpA w := Int.fract_eq_self.2 ⟨hA0, by linarith⟩
    have key : ∀ i ≤ w.length, ∀ j (hj : j < w.length), j < i →
        w[j] = sturmCoding (lpA w) j := by
      intro i
      induction i with
      | zero => intro _ j _ hj; omega
      | succ i ih =>
          intro hi j hj hji
          rcases Nat.lt_or_ge j i with hlt | hge
          · exact ih (by omega) j hj hlt
          · have hji' : j = i := by omega
            subst hji'
            have hq := fract_sturm_eq (lpA w) w j (by omega) (ih (by omega))
            rw [hfA] at hq
            rcases hw _ (List.getElem_mem hj) with h1 | h2
            · have := ((lpA_le_iff w _).1 le_rfl).2 j hj (by rw [List.getElem?_eq_getElem hj, h1])
              rw [h1, eq_comm, sturmCoding_eq_one_iff, hq]
              linarith
            · have := ((le_lpB_iff w _).1 le_rfl).2 j hj (by rw [List.getElem?_eq_getElem hj, h2])
              rw [h2, eq_comm, sturmCoding_eq_two_iff, hq]
              linarith
    exact fun i hi => key w.length le_rfl i hi hi

/-! ### N14(3): the Diophantine floor -/

private lemma lpFloor_le_lpGap {w : List ℕ} (hw : IsAfsOffsetWord w)
    (hns : w ∉ sturmLang) : lpFloor w.length ≤ lpGap w := by
  rw [sturmLang_iff hw, not_lt] at hns
  have hg : 0 ≤ lpGap w := by unfold lpGap; linarith
  -- `g = |k beta - N|` for some `1 ≤ k ≤ m`
  suffices h : ∃ k : ℕ, 1 ≤ k ∧ k ≤ w.length ∧
      ∃ N : ℤ, |(k : ℝ) * afsBeta - N| = lpGap w by
    obtain ⟨k, hk1, hkm, N, hN⟩ := h
    exact (lpFloor_le hk1 hkm).trans ((afsDistZ_le _ N).trans hN.le)
  have hS : ∀ i, ∃ S : ℕ, lpPrefix w i = (S : ℝ) - i * afsBeta := fun i => ⟨_, rfl⟩
  rcases lpA_cases w with hA | ⟨i, hi, hwi, hA⟩ <;>
    rcases lpB_cases w with hB | ⟨j, hj, hwj, hB⟩
  · unfold lpGap at hg; linarith
  · obtain ⟨S, hS⟩ := hS j
    refine ⟨j + 1, by omega, by omega, S + 1, ?_⟩
    unfold lpGap at hg ⊢
    rw [hA, hB, hS] at hg ⊢
    unfold afsCut at hg ⊢
    rw [abs_of_nonpos (by push_cast; linarith)]
    push_cast; ring
  · obtain ⟨S, hS⟩ := hS i
    refine ⟨i + 1, by omega, by omega, S + 2, ?_⟩
    unfold lpGap at hg ⊢
    rw [hA, hB, hS] at hg ⊢
    unfold afsCut at hg ⊢
    rw [abs_of_nonneg (by push_cast; linarith)]
    push_cast; ring
  · obtain ⟨S, hSi⟩ := hS i
    obtain ⟨T, hTj⟩ := hS j
    have hij : i ≠ j := by rintro rfl; rw [hwi] at hwj; simp at hwj
    unfold lpGap at hg ⊢
    rw [hA, hB, hSi, hTj] at hg ⊢
    rcases Nat.lt_or_gt_of_ne hij with h | h
    · refine ⟨j - i, by omega, by omega, (T : ℤ) - S, ?_⟩
      rw [Nat.cast_sub h.le, abs_of_nonpos (by push_cast; linarith)]
      push_cast; ring
    · refine ⟨i - j, by omega, by omega, (S : ℤ) - T, ?_⟩
      rw [Nat.cast_sub h.le, abs_of_nonneg (by push_cast; linarith)]
      push_cast; ring


/-! ### The error scale `eps_H` -/

private lemma afsEps_nonneg (H : ℕ) : 0 ≤ afsEps H :=
  Real.logb_nonneg (by norm_num)
    (by have : (0 : ℝ) ≤ 1 / (afsClassStart H : ℝ) := by positivity
        linarith)

private lemma afsEps_pos {H : ℕ} (hH : 1 ≤ H) : 0 < afsEps H := by
  have : (1 : ℝ) ≤ afsClassStart H := by exact_mod_cast one_le_afsClassStart hH
  exact Real.logb_pos (by norm_num)
    (by have : (0 : ℝ) < 1 / (afsClassStart H : ℝ) := by positivity
        linarith)

private lemma afsEps_anti {H H' : ℕ} (hH : 1 ≤ H) (h : H ≤ H') : afsEps H' ≤ afsEps H := by
  have h1 : (1 : ℝ) ≤ afsClassStart H := by exact_mod_cast one_le_afsClassStart hH
  have h2 : (afsClassStart H : ℝ) ≤ afsClassStart H' := by
    exact_mod_cast afsClassStart_strictMono.monotone h
  have h3 : 1 / (afsClassStart H' : ℝ) ≤ 1 / afsClassStart H :=
    one_div_le_one_div_of_le (by linarith) h2
  unfold afsEps
  exact (Real.logb_le_logb (by norm_num) (by positivity) (by positivity)).2 (by linarith)

/-- `m eps_H ≤ x` iff `(1 + 1/n_H)^m ≤ r^x`. -/
private lemma mul_afsEps_le_iff {H : ℕ} (m : ℕ) (x : ℝ) :
    (m : ℝ) * afsEps H ≤ x ↔
      (1 + 1 / (afsClassStart H : ℝ)) ^ m ≤ ((3 : ℝ) / 2) ^ x := by
  unfold afsEps
  rw [← Real.logb_pow, Real.logb_le_iff_le_rpow (by norm_num) (by positivity)]

private lemma tendsto_afsEps : Tendsto afsEps atTop (nhds 0) := by
  have h1 : Tendsto (fun H => (afsClassStart H : ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.comp afsClassStart_strictMono.tendsto_atTop
  have h2 : Tendsto (fun H => 1 + 1 / (afsClassStart H : ℝ)) atTop (nhds 1) := by
    have := h1.inv_tendsto_atTop.const_add 1
    simpa [one_div] using this
  have h3 := (Real.continuousAt_logb (b := 3 / 2) one_ne_zero).tendsto.comp h2
  show Tendsto (fun H => Real.logb (3 / 2) (1 + 1 / (afsClassStart H : ℝ))) atTop (nhds 0)
  simpa [Function.comp_def] using h3

/-! ### N14(2): the realized certificate -/

private lemma lpGap_lt_of_realized (hPE : phaseEngine) {n i H : ℕ} {w : List ℕ} (hn : 1 ≤ n)
    (hH : 1 ≤ H) (hw : afsPassWord n i w.length = w)
    (hh : ∀ j < w.length, H ≤ afsLen (afsPassHalf n (i + j))) :
    lpGap w < w.length * afsEps H := by
  rcases Nat.eq_zero_or_pos w.length with h0 | hpos
  · rw [List.length_eq_zero_iff.1 h0, lpGap_nil]; simp
  have hPE' := hPE.2 n hn
  have hε := afsEps_nonneg H
  have hlet : ∀ j (hj : j < w.length), w[j] = afsPassOffset n (i + j) := by
    intro j hj
    have h1 : (afsPassWord n i w.length)[j]? = some (afsPassOffset n (i + j)) := by
      simp [afsPassWord, hj]
    rw [hw, List.getElem?_eq_getElem hj] at h1
    exact Option.some_inj.1 h1
  -- `p_{i+j} = p_i + c_j + D_j` with `0 ≤ D_j ≤ j eps_H`
  have hP : ∀ j ≤ w.length, afsPhase n i + lpPrefix w j ≤ afsPhase n (i + j) ∧
      afsPhase n (i + j) ≤ afsPhase n i + lpPrefix w j + j * afsEps H := by
    intro j
    induction j with
    | zero => intro _; simp [lpPrefix_zero]
    | succ j ih =>
        intro hj
        obtain ⟨-, -, -, h4, h5, -, -, -, -, h10⟩ := hPE' (i + j)
        have hdj := (h10 H hH (hh j (by omega))).2.2
        obtain ⟨ih1, ih2⟩ := ih (by omega)
        rw [lpPrefix_succ w (by omega), hlet j (by omega), ← add_assoc, h4]
        push_cast
        constructor <;> linarith
  obtain ⟨-, -, -, -, -, h6, h7, -, -, h10⟩ := hPE' i
  have hx := (h10 H hH (by simpa using hh 0 hpos)).2.1
  have hεm : afsEps H ≤ w.length * afsEps H :=
    le_mul_of_one_le_left hε (by exact_mod_cast hpos)
  have hA : lpA w ≤ afsPhase n i + w.length * afsEps H := by
    rw [lpA_le_iff]
    refine ⟨by linarith, fun j hj hw1 => ?_⟩
    rw [List.getElem?_eq_getElem hj, Option.some_inj, hlet j hj] at hw1
    obtain ⟨-, -, -, -, -, -, -, -, h9, h10'⟩ := hPE' (i + j)
    have hy := (h10' H hH (hh j hj)).1
    have h9' := h9 hw1
    have hPj := (hP j hj.le).2
    have : ((j : ℝ) + 1) * afsEps H ≤ w.length * afsEps H :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast hj) hε
    nlinarith
  have hB : afsPhase n i < lpB w := by
    rw [lt_lpB_iff]
    refine ⟨h6, fun j hj hw2 => ?_⟩
    rw [List.getElem?_eq_getElem hj, Option.some_inj, hlet j hj] at hw2
    obtain ⟨-, -, -, -, -, -, -, h8, -, -⟩ := hPE' (i + j)
    have := h8 hw2
    have hPj := (hP j hj.le).1
    linarith
  unfold lpGap
  linarith

/-- N14(2), the rational ban form. -/
private lemma not_realized_of_rpow_le (hPE : phaseEngine) {n i H : ℕ} {w : List ℕ}
    (hn : 1 ≤ n) (hH : 1 ≤ H)
    (hle : (1 + 1 / (afsClassStart H : ℝ)) ^ w.length ≤ Real.rpow (3 / 2) (lpGap w))
    (hh : ∀ j < w.length, H ≤ afsLen (afsPassHalf n (i + j))) :
    afsPassWord n i w.length ≠ w := by
  intro hw
  have := lpGap_lt_of_realized hPE hn hH hw hh
  rw [Real.rpow_eq_pow, ← mul_afsEps_le_iff] at hle
  linarith

/-! ### N14(4): the uniform fence -/

private lemma offsetWord_afsPassWord (hPE : phaseEngine) {n : ℕ} (hn : 1 ≤ n) (i m : ℕ) :
    IsAfsOffsetWord (afsPassWord n i m) := by
  intro a ha
  simp only [afsPassWord, List.mem_map, List.mem_range] at ha
  obtain ⟨j, -, rfl⟩ := ha
  exact (hPE.2 n hn (i + j)).1

private lemma nil_mem_sturmLang : ([] : List ℕ) ∈ sturmLang :=
  ⟨0, fun i hi => by simp at hi⟩

/-- N14(4): below the fence every realized factor is Sturmian. -/
private lemma sturm_of_fence (hPE : phaseEngine) {H m : ℕ} (hH : 1 ≤ H)
    (hf : (m : ℝ) * afsEps H ≤ lpFloor m) {n i m' : ℕ} (hn : 1 ≤ n) (hm' : m' ≤ m)
    (hh : ∀ j < m', H ≤ afsLen (afsPassHalf n (i + j))) :
    afsPassWord n i m' ∈ sturmLang := by
  by_contra hns
  have hlen : (afsPassWord n i m').length = m' := by simp [afsPassWord]
  have h3 := lpFloor_le_lpGap (offsetWord_afsPassWord hPE hn i m') hns
  have h2 := lpGap_lt_of_realized hPE hn hH (w := afsPassWord n i m') (by rw [hlen])
    (by rw [hlen]; exact hh)
  rw [hlen] at h3 h2
  have : lpFloor m ≤ lpFloor m' := lpFloor_antitone hm'
  have : (m' : ℝ) * afsEps H ≤ m * afsEps H :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hm') (afsEps_nonneg H)
  linarith

private lemma fenceSet_bddAbove {H : ℕ} (hH : 1 ≤ H) :
    BddAbove {m : ℕ | 1 ≤ m ∧ m * afsEps H ≤ lpFloor m} := by
  have hε := afsEps_pos hH
  obtain ⟨N, hN⟩ := exists_nat_gt (1 / (2 * afsEps H))
  refine ⟨N, fun m hm => ?_⟩
  by_contra hlt
  rw [not_le] at hlt
  have h1 : (N : ℝ) < m := by exact_mod_cast hlt
  have h2 := lpFloor_le_half m
  have h3 : (m : ℝ) ≤ 1 / (2 * afsEps H) := by
    rw [le_div_iff₀ (by positivity)]
    linarith [hm.2]
  linarith

/-- `M(H) -> infinity`: `eps_H -> 0` while `G(m) > 0`, and the fence set is bounded. -/
private lemma tendsto_fenceLen : Tendsto fenceLen atTop atTop := by
  rw [tendsto_atTop_atTop]
  intro b
  have hM1 : 1 ≤ max b 1 := le_max_right _ _
  have hM : (0 : ℝ) < (max b 1 : ℕ) := by exact_mod_cast hM1
  have hG := lpFloor_pos (max b 1)
  have hev : ∀ᶠ H in atTop, afsEps H < lpFloor (max b 1) / (max b 1 : ℕ) :=
    tendsto_afsEps.eventually (gt_mem_nhds (by positivity))
  obtain ⟨H₀, hH₀⟩ := eventually_atTop.1 hev
  refine ⟨max H₀ 1, fun H hH => ?_⟩
  have hH1 : 1 ≤ H := le_trans (le_max_right _ _) hH
  have hmem : max b 1 ∈ {m : ℕ | 1 ≤ m ∧ m * afsEps H ≤ lpFloor m} := by
    refine ⟨hM1, ?_⟩
    have := hH₀ H (le_trans (le_max_left _ _) hH)
    rw [lt_div_iff₀ hM] at this
    linarith
  exact le_trans (le_max_left b 1) (le_csSup (fenceSet_bddAbove hH1) hmem)

/-- N14 from the phase engine. -/
private lemma lpFence_of (hPE : phaseEngine) : lpFence :=
  ⟨fun _ hw => sturmLang_iff hw,
    fun _ _ _ _ hn hH hw hh => lpGap_lt_of_realized hPE hn hH hw hh,
    fun _ _ _ _ hn hH hle hh => not_realized_of_rpow_le hPE hn hH hle hh,
    fun _ hw _ hns => ⟨lpFloor_pos _, lpFloor_le_lpGap hw hns⟩,
    fun _ _ hH _ hf _ _ _ hn hm' hh => sturm_of_fence hPE hH hf hn hm' hh,
    tendsto_fenceLen⟩


/-! ### N14's computed table -/

private lemma lpA_eq_of {w : List ℕ} {v : ℝ} (h0 : 0 ≤ v)
    (hle : ∀ i < w.length, w[i]? = some 1 → afsCut - lpPrefix w i ≤ v)
    (hex : ∃ i < w.length, w[i]? = some 1 ∧ afsCut - lpPrefix w i = v) : lpA w = v := by
  obtain ⟨i, hi, hwi, rfl⟩ := hex
  exact le_antisymm ((lpA_le_iff w _).2 ⟨h0, hle⟩) (((lpA_le_iff w _).1 le_rfl).2 i hi hwi)

private lemma lpB_eq_one_of {w : List ℕ}
    (hle : ∀ i < w.length, w[i]? = some 2 → 1 ≤ afsCut - lpPrefix w i) : lpB w = 1 :=
  le_antisymm ((le_lpB_iff w _).1 le_rfl).1 ((le_lpB_iff w _).2 ⟨le_rfl, hle⟩)

private lemma lpB_eq_of {w : List ℕ} {v : ℝ} (h1 : v ≤ 1)
    (hle : ∀ i < w.length, w[i]? = some 2 → v ≤ afsCut - lpPrefix w i)
    (hex : ∃ i < w.length, w[i]? = some 2 ∧ afsCut - lpPrefix w i = v) : lpB w = v := by
  obtain ⟨i, hi, hwi, rfl⟩ := hex
  exact le_antisymm (((le_lpB_iff w _).1 le_rfl).2 i hi hwi) ((le_lpB_iff w _).2 ⟨h1, hle⟩)

private lemma rpow_lpGap_of {w : List ℕ} (a b : ℤ) (h : lpGap w = a + b * afsBeta) :
    Real.rpow (3 / 2) (lpGap w) = ((3 : ℝ) / 2) ^ a * (2 : ℝ) ^ b := by
  rw [Real.rpow_eq_pow, h, fence_rpow_lin]

private lemma lpGap_11 : lpGap [1, 1] = (-3 : ℤ) + (2 : ℤ) * afsBeta := by
  have := fence_beta_gt; have := fence_beta_lt
  unfold lpGap
  rw [lpA_eq_of (v := 2 * afsBeta - 2), lpB_eq_one_of]
  · push_cast; ring
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i <;> simp at h
  · linarith
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i
    all_goals (try simp at h)
    all_goals (try norm_num [lpPrefix, afsCut])
    all_goals linarith
  · exact ⟨1, by simp, by simp, by norm_num [lpPrefix, afsCut]; ring⟩

private lemma lpGap_121 : lpGap [1, 2, 1] = (-5 : ℤ) + (3 : ℤ) * afsBeta := by
  have := fence_beta_gt; have := fence_beta_lt
  unfold lpGap
  rw [lpA_eq_of (v := 3 * afsBeta - 4), lpB_eq_one_of]
  · push_cast; ring
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i
    all_goals (try simp at h)
    all_goals (try norm_num [lpPrefix, afsCut])
    all_goals linarith
  · linarith
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i
    all_goals (try simp at h)
    all_goals (try norm_num [lpPrefix, afsCut])
    all_goals linarith
  · exact ⟨2, by simp, by simp, by norm_num [lpPrefix, afsCut]; ring⟩

private lemma lpA_eq_zero_of {w : List ℕ}
    (hle : ∀ i < w.length, w[i]? = some 1 → afsCut - lpPrefix w i ≤ 0) : lpA w = 0 :=
  le_antisymm ((lpA_le_iff w _).2 ⟨le_rfl, hle⟩) ((lpA_le_iff w _).1 le_rfl).1

private lemma lpGap_2222 : lpGap [2, 2, 2, 2] = (7 : ℤ) + (-4 : ℤ) * afsBeta := by
  have := fence_beta_gt; have := fence_beta_lt
  unfold lpGap
  rw [lpA_eq_zero_of, lpB_eq_of (v := 4 * afsBeta - 7)]
  · push_cast; ring
  · linarith
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i
    all_goals (try simp at h)
    all_goals (try norm_num [lpPrefix, afsCut])
    all_goals linarith
  · exact ⟨3, by simp, by simp, by norm_num [lpPrefix, afsCut]; ring⟩
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i <;> simp at h

private lemma lpGap_2221222 : lpGap [2, 2, 2, 1, 2, 2, 2] = (12 : ℤ) + (-7 : ℤ) * afsBeta := by
  have := fence_beta_gt; have := fence_beta_lt
  unfold lpGap
  rw [lpA_eq_zero_of, lpB_eq_of (v := 7 * afsBeta - 12)]
  · push_cast; ring
  · linarith
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i
    all_goals (try simp at h)
    all_goals (try norm_num [lpPrefix, afsCut])
    all_goals linarith
  · exact ⟨6, by simp, by simp, by norm_num [lpPrefix, afsCut]; ring⟩
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i
    all_goals (try simp at h)
    all_goals (try norm_num [lpPrefix, afsCut])
    all_goals linarith

private lemma lpGap_1221221221 :
    lpGap [1, 2, 2, 1, 2, 2, 1, 2, 2, 1] = (-17 : ℤ) + (10 : ℤ) * afsBeta := by
  have := fence_beta_gt; have := fence_beta_lt
  unfold lpGap
  rw [lpA_eq_of (v := 10 * afsBeta - 16), lpB_eq_one_of]
  · push_cast; ring
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i
    all_goals (try simp at h)
    all_goals (try norm_num [lpPrefix, afsCut])
    all_goals linarith
  · linarith
  · intro i hi h
    simp only [List.length_cons, List.length_nil] at hi
    interval_cases i
    all_goals (try simp at h)
    all_goals (try norm_num [lpPrefix, afsCut])
    all_goals linarith
  · exact ⟨9, by simp, by simp, by norm_num [lpPrefix, afsCut]; ring⟩

/-- `m eps_H ≤ a + b beta` from the rational test `(1 + 1/n_H)^m ≤ (3/2)^a 2^b`. -/
private lemma mul_afsEps_le_lin {H m N : ℕ} (a b : ℤ) (hN : afsClassStart H = N)
    (h : (1 + 1 / (N : ℝ)) ^ m ≤ ((3 : ℝ) / 2) ^ a * (2 : ℝ) ^ b) :
    (m : ℝ) * afsEps H ≤ a + b * afsBeta := by
  rw [mul_afsEps_le_iff, fence_rpow_lin, hN]
  exact h

/-- `a + b beta < m eps_H` from the rational test `(3/2)^a 2^b < (1 + 1/n_H)^m`. -/
private lemma lin_lt_mul_afsEps {H m N : ℕ} (a b : ℤ) (hN : afsClassStart H = N)
    (h : ((3 : ℝ) / 2) ^ a * (2 : ℝ) ^ b < (1 + 1 / (N : ℝ)) ^ m) :
    (a : ℝ) + b * afsBeta < m * afsEps H := by
  rw [← not_le, mul_afsEps_le_iff, fence_rpow_lin, hN, not_le]
  exact h

/-- `fenceHeight m = H` from the fence holding at `H` and failing at `H - 1`. -/
private lemma fenceHeight_eq {m H : ℕ} (hH : 2 ≤ H) (h1 : (m : ℝ) * afsEps H ≤ lpFloor m)
    (h2 : lpFloor m < m * afsEps (H - 1)) : fenceHeight m = H := by
  have hmem : H ∈ {H : ℕ | 1 ≤ H ∧ (m : ℝ) * afsEps H ≤ lpFloor m} := ⟨by omega, h1⟩
  unfold fenceHeight
  apply le_antisymm (Nat.sInf_le hmem)
  apply le_csInf ⟨H, hmem⟩
  rintro H' ⟨hH'1, hH'⟩
  by_contra hlt
  rw [not_le] at hlt
  have h3 := afsEps_anti hH'1 (show H' ≤ H - 1 by omega)
  have : (m : ℝ) * afsEps (H - 1) ≤ m * afsEps H' :=
    mul_le_mul_of_nonneg_left h3 (Nat.cast_nonneg m)
  linarith

/-- `fenceLen H = m` from the fence holding at `m` and failing at `m + 1`. -/
private lemma fenceLen_eq {H m : ℕ} (hH : 1 ≤ H) (hm : 1 ≤ m)
    (h1 : (m : ℝ) * afsEps H ≤ lpFloor m)
    (h2 : lpFloor (m + 1) < ((m + 1 : ℕ) : ℝ) * afsEps H) : fenceLen H = m := by
  have hmem : m ∈ {m : ℕ | 1 ≤ m ∧ (m : ℝ) * afsEps H ≤ lpFloor m} := ⟨hm, h1⟩
  unfold fenceLen
  apply le_antisymm _ (le_csSup (fenceSet_bddAbove hH) hmem)
  apply csSup_le ⟨m, hmem⟩
  rintro m' ⟨-, hm'⟩
  by_contra hlt
  rw [not_le] at hlt
  have := lpFloor_antitone (show m + 1 ≤ m' by omega)
  have : ((m + 1 : ℕ) : ℝ) * afsEps H ≤ m' * afsEps H :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hlt) (afsEps_nonneg H)
  linarith




/-! ### The `11` clause: the phase engine's own `11` ban and its sources -/

/-- On an even source `x`, pass `0` is `x` itself and pass `1` is the first even value of
the orbit of `x/2`. -/
private lemma fence_passSource_one {x h : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x)
    (he : collatzT^[h] (x / 2) % 2 = 0) (ho : ∀ j < h, collatzT^[j] (x / 2) % 2 = 1) :
    afsPassSource x 0 = x ∧ afsPassHalf x 0 = x / 2 ∧
      afsPassSource x 1 = collatzT^[h] (x / 2) := by
  have hx1 : 1 ≤ x := by omega
  have ht : afsPassTime x 0 = 0 := Nat.nth_zero_of_zero (p := fun t => collatzT^[t] x % 2 = 0) hx
  have hs0 : afsPassSource x 0 = x := by simp [afsPassSource, ht]
  have hy0 : afsPassHalf x 0 = x / 2 := by simp [afsPassHalf, hs0]
  refine ⟨hs0, hy0, ?_⟩
  have h1 := afsPassSource_succ hx1 0
  have h2 := afsPassSource_even hx1 1
  rw [h1, hy0] at h2 ⊢
  rcases lt_trichotomy (afsPassRun x 0) h with hlt | heq | hgt
  · have := ho _ hlt; omega
  · rw [heq]
  · have := afsPassRun_odd hx1 0 h (by omega)
    rw [hy0] at this; omega

private lemma fence_afsPassWord_two (n i : ℕ) :
    afsPassWord n i 2 = [afsPassOffset n i, afsPassOffset n (i + 1)] := by
  simp [afsPassWord, List.range_succ]

set_option synthInstance.maxSize 1024 in
/-- The finite replay below `48`: the first odd run from `x/2` and the two offsets. -/
private lemma fence_eleven_replay : ∀ x < 48, x % 2 = 0 → 2 ≤ x →
    ∃ h < 10, collatzT^[h] (x / 2) % 2 = 0 ∧ (∀ j < h, collatzT^[j] (x / 2) % 2 = 1) ∧
      (afsOffset x = 1 → afsOffset (collatzT^[h] (x / 2)) = 1 → x = 2 ∨ x = 4) := by
  decide +kernel

/-- The `11` clause from `lpFence`: `(13/12)^2 < 32/27` at height `6`. -/
private lemma fence_eleven_ban (hPE : phaseEngine) {n i : ℕ} (hn : 1 ≤ n)
    (hw : afsPassWord n i 2 = [1, 1]) : ∃ j < 2, afsLen (afsPassHalf n (i + j)) < 6 := by
  by_contra hc
  simp only [not_exists, not_and, not_lt] at hc
  refine not_realized_of_rpow_le hPE (H := 6) (w := [1, 1]) hn (by norm_num) ?_ hc hw
  rw [rpow_lpGap_of _ _ lpGap_11, show afsClassStart 6 = 12 from rfl]
  norm_num

/-- An odd run never decreases the value. -/
private lemma fence_le_iterate_odd {z h : ℕ} (ho : ∀ j < h, collatzT^[j] z % 2 = 1) :
    z ≤ collatzT^[h] z := by
  have hstep : ∀ y : ℕ, y % 2 = 1 → y ≤ collatzT y := by
    intro y hy
    unfold collatzT
    split_ifs <;> omega
  induction h with
  | zero => simp
  | succ h ih =>
      rw [Function.iterate_succ_apply']
      exact (ih fun j hj => ho j (by omega)).trans (hstep _ (ho h (by omega)))

/-- The sources of a realized `11`: exactly `{2, 4}`. -/
private lemma fence_eleven_sources (hPE : phaseEngine) :
    {x : ℕ | x % 2 = 0 ∧ 2 ≤ x ∧ afsPassWord x 0 2 = [1, 1]} = {2, 4} := by
  ext x
  simp only [Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
  constructor
  · rintro ⟨hx, hx2, hw⟩
    have hx1 : 1 ≤ x := by omega
    -- an output below height 6 bounds the source by 47
    have hlow : ∀ y : ℕ, afsLen y < 6 → y < 12 := fun y hy =>
      (lt_afsClassStart_afsLen_succ y).trans_le
        (afsClassStart_strictMono.monotone (show afsLen y + 1 ≤ 6 by omega))
    have hbound : x < 48 := by
      obtain ⟨j, hj, hlen⟩ := fence_eleven_ban hPE hx1 hw
      have ht : afsPassTime x 0 = 0 :=
        Nat.nth_zero_of_zero (p := fun t => collatzT^[t] x % 2 = 0) hx
      have hy0 : afsPassHalf x 0 = x / 2 := by simp [afsPassHalf, afsPassSource, ht]
      interval_cases j <;> simp only [add_zero, zero_add] at hlen
      · have := hlow _ hlen; rw [hy0] at this; omega
      · have h1 := hlow _ hlen
        have h2 := afsPassSource_succ hx1 0
        have h3 : afsPassHalf x 0 ≤ afsPassSource x 1 := by
          rw [h2]; exact fence_le_iterate_odd fun j hj => afsPassRun_odd hx1 0 j hj
        rw [hy0] at h3
        have : afsPassHalf x 1 = afsPassSource x 1 / 2 := rfl
        omega
    obtain ⟨h, -, he, ho, hcase⟩ := fence_eleven_replay x hbound hx hx2
    obtain ⟨hs0, -, hs1⟩ := fence_passSource_one hx hx2 he ho
    rw [fence_afsPassWord_two] at hw
    simp only [afsPassOffset, zero_add, hs0, hs1, List.cons.injEq, and_true] at hw
    exact hcase hw.1 hw.2
  · rintro (rfl | rfl)
    · obtain ⟨hs0, -, hs1⟩ := fence_passSource_one (x := 2) (h := 1) (by norm_num) le_rfl
        (by decide) (by decide)
      refine ⟨by norm_num, le_rfl, ?_⟩
      rw [fence_afsPassWord_two]
      simp only [afsPassOffset, zero_add, hs0, hs1]
      decide
    · obtain ⟨hs0, -, hs1⟩ := fence_passSource_one (x := 4) (h := 0) (by norm_num)
        (by norm_num) (by decide) (by decide)
      refine ⟨by norm_num, by norm_num, ?_⟩
      rw [fence_afsPassWord_two]
      simp only [afsPassOffset, zero_add, hs0, hs1]
      decide

private lemma fence_eleven_heights :
    ∀ x ∈ ({2, 4} : Set ℕ), ∃ j < 2, afsLen (afsPassHalf x j) = 1 := by
  intro x hx
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
  rcases hx with rfl | rfl
  · obtain ⟨-, hy0, -⟩ := fence_passSource_one (x := 2) (h := 1) (by norm_num) le_rfl
      (by decide) (by decide)
    exact ⟨0, by norm_num, by rw [hy0]; decide⟩
  · obtain ⟨-, -, hs1⟩ := fence_passSource_one (x := 4) (h := 0) (by norm_num)
      (by norm_num) (by decide) (by decide)
    refine ⟨1, by norm_num, ?_⟩
    show afsLen (afsPassSource 4 1 / 2) = 1
    rw [hs1]
    decide


/-! ### The table of `G`, the fence heights and the fence lengths -/

private lemma fenceHeight_of {m H N N' : ℕ} (a b : ℤ) (hH : 2 ≤ H)
    (hG : lpFloor m = a + b * afsBeta)
    (hN : afsClassStart H = N) (hN' : afsClassStart (H - 1) = N')
    (h1 : (1 + 1 / (N : ℝ)) ^ m ≤ ((3 : ℝ) / 2) ^ a * (2 : ℝ) ^ b)
    (h2 : ((3 : ℝ) / 2) ^ a * (2 : ℝ) ^ b < (1 + 1 / (N' : ℝ)) ^ m) : fenceHeight m = H :=
  fenceHeight_eq hH (by rw [hG]; exact mul_afsEps_le_lin a b hN h1)
    (by rw [hG]; exact lin_lt_mul_afsEps a b hN' h2)

private lemma fenceLen_of {H m N : ℕ} (a b a' b' : ℤ) (hH : 1 ≤ H) (hm : 1 ≤ m)
    (hG : lpFloor m = a + b * afsBeta) (hG' : lpFloor (m + 1) = a' + b' * afsBeta)
    (hN : afsClassStart H = N)
    (h1 : (1 + 1 / (N : ℝ)) ^ m ≤ ((3 : ℝ) / 2) ^ a * (2 : ℝ) ^ b)
    (h2 : ((3 : ℝ) / 2) ^ a' * (2 : ℝ) ^ b' < (1 + 1 / (N : ℝ)) ^ (m + 1)) : fenceLen H = m :=
  fenceLen_eq hH hm (by rw [hG]; exact mul_afsEps_le_lin a b hN h1)
    (by rw [hG']; exact lin_lt_mul_afsEps a' b' hN h2)

private lemma lpFloor_lin_a {m : ℕ} (h1 : 1 ≤ m) (h2 : m ≤ 2) :
    lpFloor m = (2 : ℤ) + (-1 : ℤ) * afsBeta := by
  rw [lpFloor_eq_a h1 h2]; push_cast; ring

private lemma lpFloor_lin_b {m : ℕ} (h1 : 3 ≤ m) (h2 : m ≤ 6) :
    lpFloor m = (-5 : ℤ) + (3 : ℤ) * afsBeta := by
  rw [lpFloor_eq_b h1 h2]; push_cast; ring

private lemma lpFloor_lin_c {m : ℕ} (h1 : 7 ≤ m) (h2 : m ≤ 23) :
    lpFloor m = (12 : ℤ) + (-7 : ℤ) * afsBeta := by
  rw [lpFloor_eq_c h1 h2]; push_cast; ring

private lemma lpFloor_lin_d {m : ℕ} (h1 : 24 ≤ m) (h2 : m ≤ 30) :
    lpFloor m = (-41 : ℤ) + (24 : ℤ) * afsBeta := by
  rw [lpFloor_eq_d h1 h2]; push_cast; ring

private lemma lpFloor_lin_e {m : ℕ} (h1 : 31 ≤ m) (h2 : m ≤ 60) :
    lpFloor m = (53 : ℤ) + (-31 : ℤ) * afsBeta := by
  rw [lpFloor_eq_e h1 h2]; push_cast; ring

/-- N14's table from the phase engine. -/
private lemma lpTable_of (hPE : phaseEngine) : lpTable := by
  refine ⟨?_, ?_, ?_, ?_, ?_, fun n i hn hw => fence_eleven_ban hPE hn hw,
    fence_eleven_sources hPE, fence_eleven_heights,
    lpFloor_eq_a (by norm_num) le_rfl, lpFloor_eq_b le_rfl (by norm_num),
    lpFloor_eq_b (by norm_num) (by norm_num), fun m h1 h2 => lpFloor_eq_c h1 (by omega),
    lpFloor_eq_d le_rfl (by norm_num), lpFloor_eq_e le_rfl (by norm_num), ?_⟩
  · rw [rpow_lpGap_of _ _ lpGap_11]; norm_num
  · rw [rpow_lpGap_of _ _ lpGap_121]; norm_num
  · rw [rpow_lpGap_of _ _ lpGap_2222]; norm_num
  · rw [rpow_lpGap_of _ _ lpGap_2221222]; norm_num
  · rw [rpow_lpGap_of _ _ lpGap_1221221221]; norm_num
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact fenceHeight_of (N := 18) (N' := 12) 2 (-1) (by norm_num)
      (lpFloor_lin_a (by norm_num) le_rfl) rfl rfl (by norm_num) (by norm_num)
  · exact fenceHeight_of (N := 62) (N' := 41) (-5) 3 (by norm_num)
      (lpFloor_lin_b le_rfl (by norm_num)) rfl rfl (by norm_num) (by norm_num)
  · exact fenceHeight_of (N := 93) (N' := 62) (-5) 3 (by norm_num)
      (lpFloor_lin_b (by norm_num) (by norm_num)) rfl rfl (by norm_num) (by norm_num)
  · exact fenceHeight_of (N := 710) (N' := 473) 12 (-7) (by norm_num)
      (lpFloor_lin_c le_rfl (by norm_num)) rfl rfl (by norm_num) (by norm_num)
  · exact fenceHeight_of (N := 1065) (N' := 710) 12 (-7) (by norm_num)
      (lpFloor_lin_c (by norm_num) (by norm_num)) rfl rfl (by norm_num) (by norm_num)
  · exact fenceHeight_of (N := 1598) (N' := 1065) 12 (-7) (by norm_num)
      (lpFloor_lin_c (by norm_num) (by norm_num)) rfl rfl (by norm_num) (by norm_num)
  · exact fenceHeight_of (N := 2397) (N' := 1598) (-41) 24 (by norm_num)
      (lpFloor_lin_d le_rfl (by norm_num)) rfl rfl (by norm_num) (by norm_num)
  · exact fenceHeight_of (N := 18206) (N' := 12137) 53 (-31) (by norm_num)
      (lpFloor_lin_e le_rfl (by norm_num)) rfl rfl (by norm_num) (by norm_num)
  · exact fenceLen_of (N := 62) (-5) 3 (-5) 3 (by norm_num) (by norm_num)
      (lpFloor_lin_b le_rfl (by norm_num)) (lpFloor_lin_b (by norm_num) (by norm_num)) rfl
      (by norm_num) (by norm_num)
  · exact fenceLen_of (N := 140) (-5) 3 12 (-7) (by norm_num) (by norm_num)
      (lpFloor_lin_b (by norm_num) le_rfl) (lpFloor_lin_c le_rfl (by norm_num)) rfl
      (by norm_num) (by norm_num)
  · exact fenceLen_of (N := 710) 12 (-7) 12 (-7) (by norm_num) (by norm_num)
      (lpFloor_lin_c (by norm_num) (by norm_num)) (lpFloor_lin_c (by norm_num) (by norm_num))
      rfl (by norm_num) (by norm_num)
  · exact fenceLen_of (N := 1065) 12 (-7) 12 (-7) (by norm_num) (by norm_num)
      (lpFloor_lin_c (by norm_num) (by norm_num)) (lpFloor_lin_c (by norm_num) (by norm_num))
      rfl (by norm_num) (by norm_num)
  · exact fenceLen_of (N := 1598) 12 (-7) 12 (-7) (by norm_num) (by norm_num)
      (lpFloor_lin_c (by norm_num) (by norm_num)) (lpFloor_lin_c (by norm_num) (by norm_num))
      rfl (by norm_num) (by norm_num)
  · exact fenceLen_of (N := 3596) (-41) 24 53 (-31) (by norm_num) (by norm_num)
      (lpFloor_lin_d (by norm_num) le_rfl) (lpFloor_lin_e le_rfl (by norm_num)) rfl
      (by norm_num) (by norm_num)
  · exact fenceLen_of (N := 18206) 53 (-31) 53 (-31) (by norm_num) (by norm_num)
      (lpFloor_lin_e (by norm_num) (by norm_num)) (lpFloor_lin_e (by norm_num) (by norm_num))
      rfl (by norm_num) (by norm_num)
  · exact fenceLen_of (N := 27309) 53 (-31) 53 (-31) (by norm_num) (by norm_num)
      (lpFloor_lin_e (by norm_num) (by norm_num)) (lpFloor_lin_e (by norm_num) (by norm_num))
      rfl (by norm_num) (by norm_num)

/-! ### N14.1: the subshift ceiling -/

private lemma fence_exists_height {m : ℕ} (hm : 1 ≤ m) :
    ∃ H₀, ∀ H ≥ H₀, 1 ≤ H ∧ (m : ℝ) * afsEps H ≤ lpFloor m := by
  have hM : (0 : ℝ) < m := by exact_mod_cast hm
  have hev : ∀ᶠ H in atTop, afsEps H < lpFloor m / m :=
    tendsto_afsEps.eventually (gt_mem_nhds (div_pos (lpFloor_pos m) hM))
  obtain ⟨H₀, hH₀⟩ := eventually_atTop.1 hev
  refine ⟨max H₀ 1, fun H hH => ⟨le_trans (le_max_right _ _) hH, ?_⟩⟩
  have := hH₀ H (le_trans (le_max_left _ _) hH)
  rw [lt_div_iff₀ hM] at this
  linarith

/-- On a divergent orbit only finitely many pass outputs sit below any height. -/
private lemma fence_eventually_high {n : ℕ} (hn : 1 ≤ n) (hdiv : L529.DivergentOrbit n)
    (H : ℕ) :
    ∃ I, ∀ i ≥ I, H ≤ afsLen (afsPassHalf n i) := by
  have hmono : StrictMono (fun i => afsPassTime n i + 1) := fun a b hab => by
    show afsPassTime n a + 1 < afsPassTime n b + 1
    have := afsPassTime_strictMono hn hab
    omega
  have h2 := hdiv.comp hmono.tendsto_atTop
  obtain ⟨I, hI⟩ := eventually_atTop.1 (h2.eventually_ge_atTop (afsClassStart H))
  refine ⟨I, fun i hi => ?_⟩
  have h3 := hI i hi
  simp only [Function.comp_apply] at h3
  rw [afsPassHalf_eq hn]
  calc H = afsLen (afsClassStart H) := (afsLen_afsClassStart H).symm
    _ ≤ _ := afsLen_mono h3

/-- A factor recurring infinitely often on a divergent orbit is Sturmian: a non-Sturmian
factor needs an output below its fence height, and those are finitely many. -/
private lemma fence_infinite_sturm (hPE : phaseEngine) {n : ℕ} (hn : 1 ≤ n)
    (hdiv : L529.DivergentOrbit n) {w : List ℕ}
    (hinf : {i : ℕ | afsPassWord n i w.length = w}.Infinite) : w ∈ sturmLang := by
  by_contra hns
  rcases Nat.eq_zero_or_pos w.length with h0 | hpos
  · exact hns (List.length_eq_zero_iff.1 h0 ▸ nil_mem_sturmLang)
  obtain ⟨H₀, hH₀⟩ := fence_exists_height hpos
  obtain ⟨hH, hf⟩ := hH₀ H₀ le_rfl
  obtain ⟨I, hI⟩ := fence_eventually_high hn hdiv H₀
  apply hinf
  apply (Set.finite_lt_nat I).subset
  intro i hi
  simp only [Set.mem_ofPred_eq] at hi ⊢
  by_contra hge
  rw [not_lt] at hge
  apply hns
  rw [← hi]
  exact sturm_of_fence hPE hH hf hn le_rfl fun j _ => hI (i + j) (by omega)

/-- Every factor of a shift-limit point recurs infinitely often, hence is Sturmian. -/
private lemma fence_limit_sturm (hPE : phaseEngine) {n : ℕ} (hn : 1 ≤ n)
    (hdiv : L529.DivergentOrbit n) {u : ℕ → ℕ}
    (hu : ∀ m : ℕ, ∃ᶠ i in atTop, ∀ j < m, afsPassOffset n (i + j) = u j) (i m : ℕ) :
    (List.range m).map (fun j => u (i + j)) ∈ sturmLang := by
  apply fence_infinite_sturm hPE hn hdiv
  have hF := Nat.frequently_atTop_iff_infinite.1 (hu (i + m))
  refine Set.Infinite.mono ?_ (Set.Infinite.image (add_left_injective i).injOn hF)
  rintro _ ⟨i', hi', rfl⟩
  simp only [Set.mem_ofPred_eq, List.length_map, List.length_range, afsPassWord] at hi' ⊢
  apply List.map_congr_left
  intro j hj
  rw [List.mem_range] at hj
  rw [show i' + i + j = i' + (i + j) by ring]
  exact hi' (i + j) (by omega)

/-- N14.1 from the phase engine. -/
private lemma subshiftCeiling_of (hPE : phaseEngine) : subshiftCeiling := fun _ hn hdiv =>
  ⟨fun _ hw => fence_infinite_sturm hPE hn hdiv hw,
    fun _ hu i m => fence_limit_sturm hPE hn hdiv hu i m⟩

/-! ### The section theorems -/

/-- **N14.** The LP language criterion, the realized certificate and its rational ban form,
the Diophantine floor, and the uniform fence with `M(H) -> infinity`. -/
theorem lpFence_holds : lpFence :=
  lpFence_of phaseEngine_holds

/-- **N14's table.** The five hand certificates, the `11` clause with its sources `{2, 4}`,
and the computed values of `G`, the least fence heights and `M(H)`. -/
theorem lpTable_holds : lpTable :=
  lpTable_of phaseEngine_holds

/-- **N14.1.** On a divergent orbit every infinitely recurring factor, and every factor of a
shift-limit point, is Sturmian. -/
theorem subshiftCeiling_holds : subshiftCeiling :=
  subshiftCeiling_of phaseEngine_holds

end Collatz.L607
