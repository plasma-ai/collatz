/-
Collatz/G0Cycles/L2558_FiniteReturnRootGraph/Proof.lean -- proof of
claim L2558.

Wiki claim: wiki/theory/g0_cycles/L2558_finite_return_root_graph (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The exact maximum: at a fixed letter sum `a` every prefix sum of a
  positive word is at most that of `(a-d+1, 1, ..., 1)`
  (`numer_le_maxWord`), whose numerator is a geometric sum
  (`numer_maxWord`); the quotient `N_max(a)/(2^a - m^d)` is monotone
  in `2^a` on each side of `m^d` (`root_le_Hd_pos`, `root_le_Hd_neg`),
  and `topExp` is the integer bit length bound (`topExp_eq`).
* Projection bound: a projected point lies within `2/g` above the root,
  so inside `(0, H_d + 2]`; those points over all `g ∣ q` form a finite
  set, which bounds the states reachable from any finite seed set
  (`proj_bound`, `proj_finite`, `reach_finite`).
* Fixed projection: the actual d-step map is affine with multiplier
  `lambda = m^d/2^s` in `(0, 1)` when `b > 0` and the root is positive
  (`run_affine`); two odd points of the grid `(2Z+1)/q` differ by at
  least `2/q`, so a nonreturn sits more than `2/q` from its root, while
  a projection onto the grid of its own reduced denominator lies within
  `2/q` (`fixed_projection`).
-/
import Collatz.G0Cycles.L2558_FiniteReturnRootGraph.Statement
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Data.Rat.Lemmas
import Mathlib.Data.Nat.Log

namespace Collatz.L2558

/-! ### The numerator and the maximizing word -/

theorem numer_cast (m d : ℕ) (u : List ℕ) :
    numer m d u = ((∑ j ∈ Finset.range d, m ^ (d - 1 - j) * 2 ^ (u.take j).sum : ℕ) : ℚ) := by
  simp [numer]

theorem numer_pos {m : ℕ} (hm : 1 ≤ m) {d : ℕ} (hd : 1 ≤ d) (u : List ℕ) :
    0 < numer m d u := by
  unfold numer
  apply Finset.sum_pos
  · intro j _
    have : (0 : ℚ) < m := by exact_mod_cast hm
    positivity
  · exact ⟨0, Finset.mem_range.mpr hd⟩

theorem length_le_sum {l : List ℕ} (h : ∀ e ∈ l, 1 ≤ e) : l.length ≤ l.sum := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have := h a (by simp)
    have := ih (fun e he => h e (by simp [he]))
    simp only [List.length_cons, List.sum_cons]
    omega

theorem sum_take_maxWord {d a j : ℕ} (hj : 1 ≤ j) (hja : j ≤ d) (hd : d ≤ a) :
    ((maxWord d a).take j).sum = a - d + j := by
  obtain ⟨j, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
  obtain ⟨d, rfl⟩ : ∃ i, d = i + 1 := ⟨d - 1, by omega⟩
  simp only [maxWord, List.take_succ_cons, List.sum_cons, Nat.add_sub_cancel]
  have : (List.replicate d 1).take j = List.replicate j 1 := by
    rw [List.take_replicate]; congr 1; omega
  rw [this]; simp; omega

theorem sum_take_le {d a : ℕ} {u : List ℕ} (hu : IsWord d u) (hs : u.sum = a) {j : ℕ} :
    (u.take j).sum + (d - j) ≤ a := by
  have h1 : (u.take j).sum + (u.drop j).sum = a := by
    rw [← hs, ← List.sum_append, List.take_append_drop]
  have h2 := length_le_sum (l := u.drop j)
    (fun e he => hu.2 e (List.mem_of_mem_drop he))
  rw [List.length_drop, hu.1] at h2
  omega

theorem sum_maxWord {d a : ℕ} (hd : 1 ≤ d) (ha : d ≤ a) : (maxWord d a).sum = a := by
  obtain ⟨d, rfl⟩ : ∃ i, d = i + 1 := ⟨d - 1, by omega⟩
  simp [maxWord]; omega

theorem isWord_maxWord {d a : ℕ} (hd : 1 ≤ d) : IsWord d (maxWord d a) := by
  obtain ⟨d, rfl⟩ : ∃ i, d = i + 1 := ⟨d - 1, by omega⟩
  refine ⟨by simp [maxWord], ?_⟩
  intro e he
  simp only [maxWord, List.mem_cons, List.mem_replicate] at he
  omega

theorem numer_le_maxWord {m : ℕ} {d a : ℕ} {u : List ℕ} (hu : IsWord d u)
    (hs : u.sum = a) : numer m d u ≤ numer m d (maxWord d a) := by
  have hda : d ≤ a := by
    have := length_le_sum hu.2; rw [hu.1] at this; omega
  apply Finset.sum_le_sum
  intro j hj
  have hj := Finset.mem_range.mp hj
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  apply pow_le_pow_right₀ (by norm_num)
  rcases Nat.eq_zero_or_pos j with rfl | hj1
  · simp
  · rw [sum_take_maxWord hj1 hj.le hda]
    have := sum_take_le (j := j) hu hs
    omega

theorem numer_maxWord {m d a : ℕ} (hm : 3 ≤ m) (hd : 1 ≤ d) (ha : d ≤ a) :
    numer m d (maxWord d a) =
      (m : ℚ) ^ (d - 1) + 2 ^ (a - d + 1) * ((m : ℚ) ^ (d - 1) - 2 ^ (d - 1)) / (m - 2) := by
  obtain ⟨n, rfl⟩ : ∃ i, d = i + 1 := ⟨d - 1, by omega⟩
  have hm2 : (m : ℚ) - 2 ≠ 0 := by
    have : (3 : ℚ) ≤ m := by exact_mod_cast hm
    linarith
  unfold numer
  rw [Finset.sum_range_succ']
  have h1 : ∀ j ∈ Finset.range n, (m : ℚ) ^ (n + 1 - 1 - (j + 1)) * 2 ^ ((maxWord (n + 1) a).take (j + 1)).sum
      = 2 ^ (a - (n + 1) + 1) * (2 ^ j * (m : ℚ) ^ (n - 1 - j)) := by
    intro j hj
    have hj := Finset.mem_range.mp hj
    rw [sum_take_maxWord (by omega) (by omega) ha]
    have : n + 1 - 1 - (j + 1) = n - 1 - j := by omega
    rw [this, show a - (n + 1) + (j + 1) = (a - (n + 1) + 1) + j by omega, pow_add]
    ring
  rw [Finset.sum_congr rfl h1, ← Finset.mul_sum]
  have hg := geom_sum₂_mul (2 : ℚ) (m : ℚ) n
  have : ∑ i ∈ Finset.range n, (2 : ℚ) ^ i * (m : ℚ) ^ (n - 1 - i)
      = ((m : ℚ) ^ n - 2 ^ n) / (m - 2) := by
    rw [eq_div_iff hm2]
    have : (2 : ℚ) - m = -((m : ℚ) - 2) := by ring
    rw [this] at hg
    linarith
  rw [this]
  simp only [List.take_zero, List.sum_nil, pow_zero, mul_one, Nat.add_sub_cancel, Nat.sub_zero]
  ring

/-! ### The exact maximum -/

theorem topExp_pos (m d : ℕ) {b : ℤ} (hb : 0 < b) : topExp m b d = Nat.clog 2 (m ^ d) := by
  unfold topExp
  simp only [hb, ↓reduceIte]
  have := Real.natCeil_logb_natCast 2 (m ^ d)
  push_cast at this
  exact this

theorem topExp_neg (m d : ℕ) {b : ℤ} (hb : ¬ 0 < b) : topExp m b d = Nat.log 2 (m ^ d) := by
  unfold topExp
  simp only [hb, ↓reduceIte]
  have := Real.natFloor_logb_natCast 2 (m ^ d)
  push_cast at this
  exact this

theorem two_pow_ne {m d : ℕ} (hm : Odd m) (hm3 : 3 ≤ m) (hd : 1 ≤ d) (s : ℕ) :
    2 ^ s ≠ m ^ d := by
  intro h
  rcases Nat.eq_zero_or_pos s with rfl | hs
  · have : m ≤ m ^ d := Nat.le_self_pow (by omega) m
    simp at h
    omega
  · have h1 : Even (2 ^ s) := (Nat.even_pow' hs.ne').mpr even_two
    have h2 : Odd (m ^ d) := hm.pow
    rw [h] at h1
    exact (Nat.not_even_iff_odd.mpr h2) h1

theorem quot_anti_pos {α β P X Y : ℚ} (hα : 0 < α) (hβ : 0 ≤ β) (hPX : P < X) (hXY : X ≤ Y)
    (hP : 0 < P) : (α + β * Y) / (Y - P) ≤ (α + β * X) / (X - P) := by
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hXY) (add_nonneg hα.le (mul_nonneg hβ hP.le))]

theorem quot_anti_neg {α β P X Y : ℚ} (hα : 0 < α) (hβ : 0 ≤ β) (hXP : X < P) (hYX : Y ≤ X)
    (hP : 0 < P) : (α + β * Y) / (P - Y) ≤ (α + β * X) / (P - X) := by
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hYX) (add_nonneg hα.le (mul_nonneg hβ hP.le))]

theorem numer_maxWord' {m d s : ℕ} (hm : 3 ≤ m) (hd : 1 ≤ d) (hs : d ≤ s) :
    numer m d (maxWord d s) = (m : ℚ) ^ (d - 1) +
      (2 * (((m : ℚ) ^ (d - 1) - 2 ^ (d - 1)) / (m - 2)) / 2 ^ d) * 2 ^ s := by
  rw [numer_maxWord hm hd hs]
  have h : (2 : ℚ) ^ (s - d + 1) = 2 ^ s * 2 / 2 ^ d := by
    rw [eq_div_iff (by positivity), ← pow_succ, ← pow_add]
    congr 1; omega
  rw [h]
  ring

theorem coeff_nonneg {m d : ℕ} (hm : 3 ≤ m) :
    0 ≤ 2 * (((m : ℚ) ^ (d - 1) - 2 ^ (d - 1)) / (m - 2)) / 2 ^ d := by
  have h3 : (3 : ℚ) ≤ m := by exact_mod_cast hm
  have : (2 : ℚ) ^ (d - 1) ≤ (m : ℚ) ^ (d - 1) :=
    pow_le_pow_left₀ (by norm_num) (by linarith) _
  have : 0 ≤ ((m : ℚ) ^ (d - 1) - 2 ^ (d - 1)) / (m - 2) :=
    div_nonneg (by linarith) (by linarith)
  positivity

theorem sum_ge {d : ℕ} {u : List ℕ} (hu : IsWord d u) : d ≤ u.sum := by
  have := length_le_sum hu.2
  rw [hu.1] at this
  exact this

theorem lt_of_root_pos_pos {m d : ℕ} {b : ℤ} (hm : 1 ≤ m) (hd : 1 ≤ d) (hb : 0 < b)
    {u : List ℕ} (hz : 0 < root m b d u) : (m : ℚ) ^ d < 2 ^ u.sum := by
  by_contra h
  push Not at h
  have hN := numer_pos hm hd u
  have hb' : (0 : ℚ) < b := by exact_mod_cast hb
  have : root m b d u ≤ 0 :=
    div_nonpos_of_nonneg_of_nonpos (by positivity) (by linarith)
  linarith

theorem lt_of_root_pos_neg {m d : ℕ} {b : ℤ} (hm : 1 ≤ m) (hd : 1 ≤ d) (hb : b < 0)
    {u : List ℕ} (hz : 0 < root m b d u) : (2 : ℚ) ^ u.sum < (m : ℚ) ^ d := by
  by_contra h
  push Not at h
  have hN := numer_pos hm hd u
  have hb' : (b : ℚ) < 0 := by exact_mod_cast hb
  have : root m b d u ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg (by nlinarith) (by linarith)
  linarith

theorem root_pos_of_lt_pos {m d : ℕ} {b : ℤ} (hm : 1 ≤ m) (hd : 1 ≤ d) (hb : 0 < b)
    {u : List ℕ} (h : (m : ℚ) ^ d < 2 ^ u.sum) : 0 < root m b d u := by
  have hN := numer_pos hm hd u
  have hb' : (0 : ℚ) < b := by exact_mod_cast hb
  unfold root
  apply div_pos (by positivity) (by linarith)

theorem root_pos_of_lt_neg {m d : ℕ} {b : ℤ} (hm : 1 ≤ m) (hd : 1 ≤ d) (hb : b < 0)
    {u : List ℕ} (h : (2 : ℚ) ^ u.sum < (m : ℚ) ^ d) : 0 < root m b d u := by
  have hN := numer_pos hm hd u
  have hb' : (b : ℚ) < 0 := by exact_mod_cast hb
  unfold root
  apply div_pos_of_neg_of_neg (by nlinarith) (by linarith)

theorem topExp_facts {m d : ℕ} {b : ℤ} (hm : Odd m) (hm3 : 3 ≤ m) (hd : 1 ≤ d) (hb : b ≠ 0) :
    d ≤ topExp m b d ∧
    (0 < b → (m : ℚ) ^ d < 2 ^ topExp m b d ∧
      ∀ s : ℕ, (m : ℚ) ^ d < 2 ^ s → topExp m b d ≤ s) ∧
    (b < 0 → (2 : ℚ) ^ topExp m b d < (m : ℚ) ^ d ∧
      ∀ s : ℕ, (2 : ℚ) ^ s < (m : ℚ) ^ d → s ≤ topExp m b d) := by
  have hP0 : m ^ d ≠ 0 := by positivity
  have h2d : 2 ^ d ≤ m ^ d := Nat.pow_le_pow_left (by omega) d
  have hne := two_pow_ne hm hm3 hd
  have h2d' : 2 ^ d < m ^ d := lt_of_le_of_ne h2d (hne d)
  refine ⟨?_, ?_, ?_⟩
  · rcases lt_or_gt_of_ne hb with hb | hb
    · rw [topExp_neg m d (by omega)]
      exact Nat.le_log_of_pow_le (by norm_num) h2d
    · rw [topExp_pos m d hb]
      have := Nat.le_pow_clog (by norm_num : 1 < 2) (m ^ d)
      have h3 : 2 ^ d < 2 ^ Nat.clog 2 (m ^ d) := lt_of_lt_of_le h2d' this
      exact ((Nat.pow_lt_pow_iff_right (by norm_num)).mp h3).le
  · intro hb
    rw [topExp_pos m d hb]
    have hle := Nat.le_pow_clog (by norm_num : 1 < 2) (m ^ d)
    refine ⟨?_, ?_⟩
    · have := lt_of_le_of_ne hle (hne _).symm
      exact_mod_cast this
    · intro s hs
      have hs' : m ^ d ≤ 2 ^ s := by
        have : m ^ d < 2 ^ s := by exact_mod_cast hs
        exact this.le
      exact Nat.clog_le_of_le_pow hs'
  · intro hb
    rw [topExp_neg m d (by omega)]
    refine ⟨?_, ?_⟩
    · have hle := Nat.pow_log_le_self 2 hP0
      have := lt_of_le_of_ne hle (hne _)
      exact_mod_cast this
    · intro s hs
      have : 2 ^ s ≤ m ^ d := by
        have : 2 ^ s < m ^ d := by exact_mod_cast hs
        exact this.le
      exact Nat.le_log_of_pow_le (by norm_num) this

theorem root_maxWord_eq {m d a : ℕ} {b : ℤ} (hm : 3 ≤ m) (hd : 1 ≤ d) (ha : d ≤ a) :
    root m b d (maxWord d a) =
      b * ((m : ℚ) ^ (d - 1) + (2 * (((m : ℚ) ^ (d - 1) - 2 ^ (d - 1)) / (m - 2)) / 2 ^ d) *
        2 ^ a) / (2 ^ a - (m : ℚ) ^ d) := by
  unfold root
  rw [sum_maxWord hd ha, numer_maxWord' hm hd ha]

theorem root_le_Hd {m d : ℕ} {b : ℤ} (hm : Odd m) (hm3 : 3 ≤ m) (hd : 1 ≤ d) (hb : b ≠ 0)
    {u : List ℕ} (hu : IsWord d u) (hz : 0 < root m b d u) : root m b d u ≤ Hd m b d := by
  obtain ⟨had, hpos, hneg⟩ := topExp_facts hm hm3 hd hb
  have hs := sum_ge hu
  have hN := numer_le_maxWord (m := m) hu rfl
  rw [numer_maxWord' hm3 hd hs] at hN
  have hα : (0 : ℚ) < (m : ℚ) ^ (d - 1) := by
    have : (0 : ℚ) < m := by exact_mod_cast (by omega : 0 < m)
    positivity
  have hβ := coeff_nonneg (m := m) (d := d) hm3
  have hP : (0 : ℚ) < (m : ℚ) ^ d := by
    have : (0 : ℚ) < m := by exact_mod_cast (by omega : 0 < m)
    positivity
  unfold Hd
  rw [root_maxWord_eq hm3 hd had]
  unfold root
  generalize 2 * (((m : ℚ) ^ (d - 1) - 2 ^ (d - 1)) / (m - 2)) / 2 ^ d = β at hβ hN ⊢
  generalize (m : ℚ) ^ (d - 1) = α at hα hN ⊢
  rcases lt_or_gt_of_ne hb with hb | hb
  · -- negative forcing
    obtain ⟨hX, hmax⟩ := hneg hb
    have hY := lt_of_root_pos_neg (by omega) hd hb hz
    have hsa := hmax _ hY
    have hb' : (b : ℚ) < 0 := by exact_mod_cast hb
    have hXY : (2 : ℚ) ^ u.sum ≤ 2 ^ topExp m b d := pow_le_pow_right₀ (by norm_num) hsa
    have e1 : ∀ (c : ℚ) (X : ℚ), b * c / (X - (m : ℚ) ^ d) = (-b) * c / ((m : ℚ) ^ d - X) := by
      intro c X
      rw [← neg_div_neg_eq (b * c) (X - (m : ℚ) ^ d)]
      congr 1 <;> ring
    rw [e1, e1]
    have h1 : (-b : ℚ) * numer m d u / ((m : ℚ) ^ d - 2 ^ u.sum) ≤
        (-b : ℚ) * (α + β * 2 ^ u.sum) / ((m : ℚ) ^ d - 2 ^ u.sum) :=
      div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hN (by linarith)) (by linarith)
    refine h1.trans ?_
    rw [mul_div_assoc, mul_div_assoc]
    exact mul_le_mul_of_nonneg_left (quot_anti_neg hα hβ hX hXY hP) (by linarith)
  · -- positive forcing
    obtain ⟨hX, hmax⟩ := hpos hb
    have hY := lt_of_root_pos_pos (by omega) hd hb hz
    have hsa := hmax _ hY
    have hb' : (0 : ℚ) < b := by exact_mod_cast hb
    have hXY : (2 : ℚ) ^ topExp m b d ≤ 2 ^ u.sum := pow_le_pow_right₀ (by norm_num) hsa
    have h1 : (b : ℚ) * numer m d u / (2 ^ u.sum - (m : ℚ) ^ d) ≤
        (b : ℚ) * (α + β * 2 ^ u.sum) / (2 ^ u.sum - (m : ℚ) ^ d) :=
      div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hN hb'.le) (by linarith)
    refine h1.trans ?_
    rw [mul_div_assoc, mul_div_assoc]
    exact mul_le_mul_of_nonneg_left (quot_anti_pos hα hβ hX hXY hP) hb'.le

theorem Hd_pos {m d : ℕ} {b : ℤ} (hm : Odd m) (hm3 : 3 ≤ m) (hd : 1 ≤ d) (hb : b ≠ 0) :
    0 < Hd m b d := by
  obtain ⟨had, hpos, hneg⟩ := topExp_facts hm hm3 hd hb
  unfold Hd
  rcases lt_or_gt_of_ne hb with hb | hb
  · exact root_pos_of_lt_neg (by omega) hd hb
      (by rw [sum_maxWord hd had]; exact (hneg hb).1)
  · exact root_pos_of_lt_pos (by omega) hd hb
      (by rw [sum_maxWord hd had]; exact (hpos hb).1)

/-! ### The projection graph -/

theorem proj_bound {g : ℕ} {z : ℚ} (hg : 0 < g) {y : ℚ} (hy : y ∈ Proj g z) :
    0 < y ∧ y ≤ z + 2 / g := by
  obtain ⟨h, -, hh, rfl, hc⟩ := hy
  have hg' : (0 : ℚ) < g := by exact_mod_cast hg
  have hh' : (0 : ℚ) < h := by exact_mod_cast hh
  refine ⟨by positivity, ?_⟩
  rw [div_le_iff₀ hg', add_mul, div_mul_cancel₀ _ hg'.ne']
  rcases hc with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · have : (0 : ℚ) ≤ 2 := by norm_num
    linarith
  · linarith

theorem proj_bound' {g q : ℕ} (hq : Odd q) (hgq : g ∣ q) {z H : ℚ} (hz : z ≤ H) {y : ℚ}
    (hy : y ∈ Proj g z) : 0 < y ∧ y ≤ H + 2 := by
  have hg : 0 < g := Nat.pos_of_dvd_of_pos hgq hq.pos
  obtain ⟨h1, h2⟩ := proj_bound hg hy
  refine ⟨h1, ?_⟩
  have hg' : (1 : ℚ) ≤ g := by exact_mod_cast hg
  have : 2 / (g : ℚ) ≤ 2 := div_le_self (by norm_num) hg'
  linarith

theorem proj_finite {H : ℚ} {q : ℕ} (hq : Odd q) (hH : 0 ≤ H) :
    {y | ∃ g, g ∣ q ∧ ∃ z, 0 < z ∧ z ≤ H ∧ y ∈ Proj g z}.Finite := by
  have hq0 : (1 : ℚ) ≤ q := by exact_mod_cast hq.pos
  refine Set.Finite.subset
    (((Finset.range (q + 1)) ×ˢ (Finset.Icc (0 : ℤ) ⌈(H + 2) * q⌉)).image
      (fun p : ℕ × ℤ => (p.2 : ℚ) / p.1)).finite_toSet ?_
  rintro y ⟨g, hgq, z, hz0, hzH, hy⟩
  have hg : 0 < g := Nat.pos_of_dvd_of_pos hgq hq.pos
  have hgle : g ≤ q := Nat.le_of_dvd hq.pos hgq
  obtain ⟨h, -, hh, rfl, hc⟩ := hy
  have hg' : (0 : ℚ) < g := by exact_mod_cast hg
  have hgq' : (g : ℚ) ≤ q := by exact_mod_cast hgle
  simp only [Finset.coe_image, Finset.coe_product, Finset.coe_range, Finset.coe_Icc,
    Set.mem_image, Set.mem_prod, Set.mem_Iio, Set.mem_Icc, Prod.exists]
  refine ⟨g, h, ⟨by omega, hh.le, ?_⟩, rfl⟩
  have hb : (h : ℚ) ≤ (H + 2) * q := by
    have h2 : (h : ℚ) ≤ z * g + 2 := by
      rcases hc with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> linarith
    have h3 : z * g ≤ H * q := mul_le_mul hzH hgq' hg'.le hH
    nlinarith
  exact Int.cast_le.mp (hb.trans (Int.le_ceil _))

theorem sum_take_succ {u : List ℕ} {k : ℕ} (hk : k < u.length) :
    (u.take (k + 1)).sum = (u.take k).sum + u.getD k 0 := by
  rw [List.sum_take_succ u k hk]
  simp [List.getD_eq_getElem?_getD, hk]

/-- The affine form of `d` odd steps along a word. -/
theorem run_affine {m : ℕ} {b : ℤ} {d : ℕ} {x : ℚ} {u : List ℕ} {e : ℚ}
    (h : Run m b d x u e) :
    e * 2 ^ u.sum = (m : ℚ) ^ d * x + b * numer m d u := by
  obtain ⟨-, -, hw, xs, hx0, hxe, hstep⟩ := h
  have key : ∀ k, k ≤ d → xs k * 2 ^ (u.take k).sum =
      (m : ℚ) ^ k * x + b * ∑ j ∈ Finset.range k, (m : ℚ) ^ (k - 1 - j) * 2 ^ (u.take j).sum := by
    intro k
    induction k with
    | zero => intro _; simp [hx0]
    | succ k ih =>
      intro hk
      have ih := ih (by omega)
      have hs := hstep k (by omega)
      have hlen : k < u.length := by rw [hw.1]; omega
      rw [sum_take_succ hlen, pow_add]
      have h2 : xs (k + 1) * 2 ^ u.getD k 0 = m * xs k + b := by
        rw [hs.2.2, div_mul_cancel₀ _ (by positivity)]
      have h3 : ∑ j ∈ Finset.range (k + 1), (m : ℚ) ^ (k + 1 - 1 - j) * 2 ^ (u.take j).sum =
          m * ∑ j ∈ Finset.range k, (m : ℚ) ^ (k - 1 - j) * 2 ^ (u.take j).sum +
            2 ^ (u.take k).sum := by
        rw [Finset.sum_range_succ, Finset.mul_sum]
        simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul]
        congr 1
        apply Finset.sum_congr rfl
        intro j hj
        have := Finset.mem_range.mp hj
        rw [← mul_assoc, ← pow_succ']
        congr 2; omega
      rw [h3]
      calc xs (k + 1) * (2 ^ (u.take k).sum * 2 ^ u.getD k 0)
          = (xs (k + 1) * 2 ^ u.getD k 0) * 2 ^ (u.take k).sum := by ring
        _ = (m * xs k + b) * 2 ^ (u.take k).sum := by rw [h2]
        _ = m * (xs k * 2 ^ (u.take k).sum) + b * 2 ^ (u.take k).sum := by ring
        _ = _ := by rw [ih]; ring
  have := key d le_rfl
  have hu : u.take d = u := by rw [← hw.1]; exact List.take_length
  rw [hu, hxe] at this
  rw [this]
  unfold numer
  rfl

theorem den_dvd_of_mul {r : ℚ} {D : ℕ} (hD : 0 < D) {M : ℤ} (h : r * D = M) : r.den ∣ D := by
  have h1 : r = (M : ℚ) / D := by
    rw [← h]; field_simp
  have h2 : ((r.den : ℤ)) ∣ (D : ℤ) := by
    have := Rat.den_dvd M D
    rw [Rat.divInt_eq_div] at this
    push_cast at this
    rw [← h1] at this
    exact this
  exact Int.natCast_dvd_natCast.mp h2

theorem odd_diff {n e : ℚ} (hn : OddRat n) (he : OddRat e) (hd : e.den ∣ n.den) (hne : e ≠ n) :
    2 / (n.den : ℚ) ≤ |e - n| := by
  obtain ⟨c, hc⟩ := hd
  have hq : (0 : ℚ) < n.den := by exact_mod_cast n.den_pos
  have hcodd : Odd c := Nat.Odd.of_mul_right (hc ▸ hn.2)
  have he1 : e = ((e.num * c : ℤ) : ℚ) / n.den := by
    rw [eq_div_iff hq.ne']
    have : (n.den : ℚ) = e.den * c := by exact_mod_cast hc
    rw [this, Int.cast_mul, Int.cast_natCast]
    have := Rat.mul_den_eq_num e
    calc e * (e.den * c) = (e * e.den) * c := by ring
      _ = _ := by rw [this]
  have hn1 : n = (n.num : ℚ) / n.den := (Rat.num_div_den n).symm
  have hodd : Odd (e.num * c) := he.1.mul (by exact_mod_cast hcodd)
  have hdiff : e - n = ((e.num * c - n.num : ℤ) : ℚ) / n.den := by
    rw [Int.cast_sub, sub_div, ← he1, ← hn1]
  have hev : Even (e.num * c - n.num) := Odd.sub_odd hodd hn.1
  have hne0 : e.num * c - n.num ≠ 0 := by
    intro h0
    rw [h0] at hdiff
    simp at hdiff
    exact hne (sub_eq_zero.mp hdiff)
  obtain ⟨t, ht⟩ := hev
  have h2 : (2 : ℤ) ≤ |e.num * c - n.num| := by
    have : t ≠ 0 := by omega
    rw [ht]
    have : 1 ≤ |t| := Int.one_le_abs this
    rw [show t + t = 2 * t by ring, abs_mul]
    simp
    omega
  rw [hdiff, abs_div, abs_of_pos hq]
  apply div_le_div_of_nonneg_right _ hq.le
  have : ((2 : ℤ) : ℚ) ≤ ((|e.num * c - n.num| : ℤ) : ℚ) := by exact_mod_cast h2
  simpa using this

theorem fixed_projection {m : ℕ} {b : ℤ} {d : ℕ} (hm : 1 ≤ m) (hd : 1 ≤ d) (hb : 0 < b)
    {n : ℚ} {u : List ℕ} {e : ℚ} {g : ℕ} {y : ℚ} (hrun : Run m b d n u e)
    (hz : 0 < root m b d u) (hg : g ∣ n.den) (hy : y ∈ Proj g (root m b d u)) (hyn : y = n) :
    e = n := by
  by_contra hne
  have haff := run_affine hrun
  have hX := lt_of_root_pos_pos hm hd hb hz
  have hN := numer_pos hm hd u
  have hP : (0 : ℚ) < (m : ℚ) ^ d := by
    have : (0 : ℚ) < m := by exact_mod_cast (by omega : 0 < m)
    positivity
  set z := root m b d u with hzdef
  set X : ℚ := 2 ^ u.sum with hXdef
  have hXpos : 0 < X := by positivity
  have hzfix : z * (X - (m : ℚ) ^ d) = b * numer m d u := by
    rw [hzdef, root, div_mul_cancel₀ _ (by linarith)]
  -- the affine relation between the endpoint and the root
  have hrel : (e - n) * X = ((m : ℚ) ^ d - X) * (n - z) := by
    nlinarith
  -- the endpoint is on the grid of the denominator of `n`
  obtain ⟨hn0, hnodd, hword, xs, hx0, hxe, hstep⟩ := hrun
  have heodd : OddRat e := by
    have := (hstep (d - 1) (by omega)).2.1
    rwa [show d - 1 + 1 = d by omega, hxe] at this
  have hden : e.den ∣ n.den := by
    have hq0 : 0 < 2 ^ u.sum * n.den := by positivity
    have hint : e * ((2 ^ u.sum * n.den : ℕ) : ℚ) =
        (((m ^ d : ℕ) * n.num + b * ((∑ j ∈ Finset.range d,
          m ^ (d - 1 - j) * 2 ^ (u.take j).sum : ℕ) : ℤ) * n.den : ℤ) : ℚ) := by
      have hnn := Rat.mul_den_eq_num n
      have hnumer : numer m d u =
          ∑ x ∈ Finset.range d, (m : ℚ) ^ (d - 1 - x) * 2 ^ (u.take x).sum := rfl
      push_cast
      rw [← hnumer, ← hnn]
      calc e * (2 ^ u.sum * (n.den : ℚ)) = (e * 2 ^ u.sum) * n.den := by ring
        _ = _ := by rw [haff]; ring
    have h1 := den_dvd_of_mul hq0 hint
    have hcop : Nat.Coprime e.den (2 ^ u.sum) :=
      Nat.Coprime.pow_right _ (Nat.coprime_two_right.mpr heodd.2)
    exact hcop.dvd_of_dvd_mul_left h1
  have hdiff := odd_diff hnodd heodd hden hne
  -- the projection onto the grid of `n.den` is within `2 / n.den` of the root
  obtain ⟨h, -, hh, hyh, hc⟩ := hy
  have hgpos : 0 < g := Nat.pos_of_dvd_of_pos hg n.den_pos
  have hg' : (0 : ℚ) < g := by exact_mod_cast hgpos
  have hdg : n.den ∣ g := by
    have h1 := Rat.den_dvd h g
    rw [Rat.divInt_eq_div] at h1
    push_cast at h1
    rw [← hyh, hyn] at h1
    exact Int.natCast_dvd_natCast.mp h1
  have hgq : g = n.den := Nat.dvd_antisymm hg hdg
  have hq' : (g : ℚ) = n.den := by exact_mod_cast hgq
  rw [← hq'] at hdiff
  have hnq : n * g = h := by rw [← hyn, hyh]; field_simp
  have hclose : |n - z| ≤ 2 / (g : ℚ) := by
    rw [abs_le, ← neg_div, div_le_iff₀ hg', le_div_iff₀ hg']
    have : (n - z) * g = h - z * g := by rw [sub_mul, hnq]
    constructor <;> rcases hc with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> nlinarith
  -- contradiction between the two distances
  have habs : |e - n| * X = (X - (m : ℚ) ^ d) * |n - z| := by
    have := congrArg abs hrel
    rw [abs_mul, abs_mul, abs_of_pos hXpos, abs_of_neg (by linarith : (m : ℚ) ^ d - X < 0),
      neg_sub] at this
    exact this
  have hApos : 0 < |e - n| := abs_pos.mpr (sub_ne_zero.mpr hne)
  have hBpos : 0 < |n - z| := by
    by_contra hB
    have : |n - z| = 0 := le_antisymm (not_lt.mp hB) (abs_nonneg _)
    rw [this] at habs
    nlinarith
  have hlt : |e - n| < |n - z| := by nlinarith
  linarith

theorem claim : statement := by
  intro m hm hm3 b hb d hd
  have hH := Hd_pos hm hm3 hd hb
  refine ⟨⟨isWord_maxWord hd, hH, fun u hu hz => root_le_Hd hm hm3 hd hb hu hz,
    numer_maxWord hm3 hd (topExp_facts hm hm3 hd hb).1⟩, ?_, ?_⟩
  · intro q hq
    have hV : {y | ∃ u g, IsWord d u ∧ 0 < root m b d u ∧ g ∣ q ∧
        y ∈ Proj g (root m b d u)}.Finite := by
      refine (proj_finite hq hH.le).subset ?_
      rintro y ⟨u, g, hu, hz, hgq, hy⟩
      exact ⟨g, hgq, _, hz, root_le_Hd hm hm3 hd hb hu hz, hy⟩
    refine ⟨?_, hV, ?_, ?_⟩
    · intro u g y hu hz hgq hy
      exact proj_bound' hq hgq (root_le_Hd hm hm3 hd hb hu hz) hy
    · rintro x y ⟨u, e, hrun, hz, g, hgq, hy⟩
      exact proj_bound' hq hgq (root_le_Hd hm hm3 hd hb hrun.2.2.1 hz) hy
    · intro S hS
      refine (hS.union hV).subset ?_
      rintro y ⟨x, hx, hxy⟩
      rcases hxy.cases_tail with rfl | ⟨c, -, u, e, hrun, hz, g, hgq, hy⟩
      · exact Or.inl hx
      · exact Or.inr ⟨u, g, hrun.2.2.1, hz, hgq, hy⟩
  · intro _ hbp n u e g y hrun hz hg hy hyn
    exact fixed_projection (by omega) hd hbp hrun hz hg hy hyn

end Collatz.L2558
