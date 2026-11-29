/-
Collatz/ModelsComputation/L6008_InverseClockCalculus/Proof.lean -- proof of
claim L6008.

Wiki claim: wiki/theory/models_computation/pair_trace/L6008_inverse_clock_calculus
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Affine carry: `2^k * T^[k] y = 3^P * y + C` with `C ≥ 0` (`affine`), whence
  `clock y M * y ≤ T^[M] y` (`clock_mul_le`) and a cycle at `x` has clock at
  most one (`clock_cycle_le`); clocks multiply along concatenated words
  (`clock_add`).
* Attainment: only sources `1 ≤ y ≤ x` can have clock at least one, and for
  each such source the first visit of `x` has the largest clock; a finite
  maximum over first-visit clocks and the empty clock is the supremum
  (`isGreatest_kappa`).
* Maximizing prefixes: a prefix of multiplier below one would leave a
  suffix path of larger clock (`prefix_clock_ge_one`).
* Branching: splitting a word at its final edge, the positive predecessors
  of `x` are `2x` and, for `x ≡ 2 (mod 3)`, `(2x-1)/3` (`kappa_branch`).
* Orbit recurrence: the branching identity at `x_(s+1)` divided by
  `A_(s+1)` (`orbit_recurrence`).
-/
import Collatz.ModelsComputation.L6008_InverseClockCalculus.Statement
import Mathlib.Tactic

namespace Collatz.L6008

theorem T_pos {n : ℕ} (h : 0 < n) : 0 < collatzT n := by
  unfold collatzT; split_ifs <;> omega

theorem iterate_T_pos {n : ℕ} (h : 0 < n) (k : ℕ) : 0 < collatzT^[k] n := by
  induction k with
  | zero => simpa using h
  | succ k ih => rw [Function.iterate_succ_apply']; exact T_pos ih

theorem oddCount_zero (y : ℕ) : oddCount y 0 = 0 := by simp [oddCount]

theorem oddCount_succ (y k : ℕ) :
    oddCount y (k + 1) = oddCount y k + collatzT^[k] y % 2 := by
  simp [oddCount, Finset.sum_range_succ]

theorem oddCount_add (y k m : ℕ) :
    oddCount y (k + m) = oddCount y k + oddCount (collatzT^[k] y) m := by
  induction m with
  | zero => simp [oddCount_zero]
  | succ m ih =>
    have h : collatzT^[k + m] y = collatzT^[m] (collatzT^[k] y) := by
      rw [add_comm, Function.iterate_add_apply]
    rw [← add_assoc, oddCount_succ, oddCount_succ, ih, h, add_assoc]

theorem clock_add (y k m : ℕ) :
    clock y (k + m) = clock y k * clock (collatzT^[k] y) m := by
  unfold clock
  rw [oddCount_add, pow_add, pow_add]
  field_simp

theorem clock_zero (y : ℕ) : clock y 0 = 1 := by simp [clock, oddCount_zero]

theorem clock_pos (y M : ℕ) : 0 < clock y M := by unfold clock; positivity

/-- Affine carry: `2^k * T^[k] y = 3^P * y + C`. -/
theorem affine (y k : ℕ) :
    ∃ C : ℕ, 2 ^ k * collatzT^[k] y = 3 ^ oddCount y k * y + C := by
  induction k with
  | zero => exact ⟨0, by simp [oddCount_zero]⟩
  | succ k ih =>
    obtain ⟨C, hC⟩ := ih
    rw [oddCount_succ, Function.iterate_succ_apply']
    set z := collatzT^[k] y with hz
    rcases Nat.mod_two_eq_zero_or_one z with h | h
    · refine ⟨C, ?_⟩
      rw [collatzT_of_even h, h, add_zero, pow_succ]
      have : 2 * (z / 2) = z := by omega
      calc 2 ^ k * 2 * (z / 2) = 2 ^ k * (2 * (z / 2)) := by ring
        _ = _ := by rw [this, hC]
    · refine ⟨3 * C + 2 ^ k, ?_⟩
      rw [collatzT_of_odd h, h, pow_succ, pow_succ]
      have : 2 * ((3 * z + 1) / 2) = 3 * z + 1 := by omega
      calc 2 ^ k * 2 * ((3 * z + 1) / 2) = 2 ^ k * (2 * ((3 * z + 1) / 2)) := by ring
        _ = 2 ^ k * (3 * z + 1) := by rw [this]
        _ = 3 * (2 ^ k * z) + 2 ^ k := by ring
        _ = _ := by rw [hC]; ring

theorem clock_mul_le (y M : ℕ) : clock y M * y ≤ (collatzT^[M] y : ℝ) := by
  obtain ⟨C, hC⟩ := affine y M
  have h : (2 : ℝ) ^ M * (collatzT^[M] y : ℝ) = 3 ^ oddCount y M * y + C := by
    exact_mod_cast hC
  unfold clock
  have h2 : (0 : ℝ) < 2 ^ M := by positivity
  rw [div_mul_eq_mul_div, div_le_iff₀ h2]
  have : (0 : ℝ) ≤ C := Nat.cast_nonneg C
  linarith

theorem clock_cycle_le {x m : ℕ} (hx : 0 < x) (h : collatzT^[m] x = x) : clock x m ≤ 1 := by
  have := clock_mul_le x m
  rw [h] at this
  have hx' : (0 : ℝ) < x := by exact_mod_cast hx
  nlinarith

/-- The set whose supremum is `kappa x`. -/
def clockSet (x : ℕ) : Set ℝ :=
  {c : ℝ | ∃ y M : ℕ, 0 < y ∧ collatzT^[M] y = x ∧ clock y M = c}

theorem kappa_eq_sSup (x : ℕ) : kappa x = sSup (clockSet x) := rfl

theorem one_mem_clockSet {x : ℕ} (hx : 0 < x) : (1 : ℝ) ∈ clockSet x :=
  ⟨x, 0, hx, by simp, clock_zero x⟩

/-- A later visit of `x` has no larger clock than an earlier one. -/
theorem clock_le_of_visit {x y M0 M : ℕ} (hx : 0 < x) (h0 : collatzT^[M0] y = x)
    (hM : collatzT^[M] y = x) (hle : M0 ≤ M) : clock y M ≤ clock y M0 := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hle
  have hd : collatzT^[d] x = x := by
    rw [← h0, ← Function.iterate_add_apply, add_comm, h0]; exact hM
  rw [clock_add, h0]
  have := clock_cycle_le hx hd
  have := clock_pos y M0
  nlinarith

theorem isGreatest_clockSet {x : ℕ} (hx : 1 ≤ x) : IsGreatest (clockSet x) (kappa x) := by
  classical
  let f : ℕ → ℝ := fun y =>
    if h : ∃ M, collatzT^[M] y = x then clock y (Nat.find h) else 1
  let F : Finset ℝ := insert 1 ((Finset.Icc 1 x).image f)
  have hF1 : (1 : ℝ) ∈ F := Finset.mem_insert_self _ _
  have hne : F.Nonempty := ⟨1, hF1⟩
  have hmem : F.max' hne ∈ clockSet x := by
    have hm := F.max'_mem hne
    rcases Finset.mem_insert.mp hm with h | h
    · rw [h]; exact one_mem_clockSet hx
    · obtain ⟨y, hy, hfy⟩ := Finset.mem_image.mp h
      rw [← hfy]
      have hy1 : 0 < y := (Finset.mem_Icc.mp hy).1
      by_cases hh : ∃ M, collatzT^[M] y = x
      · simp only [f, hh, dite_true]
        exact ⟨y, Nat.find hh, hy1, Nat.find_spec hh, rfl⟩
      · simp only [f, hh, dite_false]; exact one_mem_clockSet hx
  have hub : ∀ c ∈ clockSet x, c ≤ F.max' hne := by
    rintro c ⟨y, M, hy, hM, rfl⟩
    have h1 : (1 : ℝ) ≤ F.max' hne := F.le_max' _ hF1
    by_cases hc : clock y M ≤ 1
    · exact hc.trans h1
    · push Not at hc
      have hcy := clock_mul_le y M
      rw [hM] at hcy
      have hyx : y ≤ x := by
        have : (y : ℝ) ≤ x := by
          have : (0 : ℝ) ≤ y := Nat.cast_nonneg y
          nlinarith
        exact_mod_cast this
      have hh : ∃ M, collatzT^[M] y = x := ⟨M, hM⟩
      have hfin : clock y (Nat.find hh) ∈ F := by
        apply Finset.mem_insert_of_mem
        refine Finset.mem_image.mpr ⟨y, Finset.mem_Icc.mpr ⟨hy, hyx⟩, ?_⟩
        simp only [f, hh, dite_true]
      calc clock y M ≤ clock y (Nat.find hh) :=
            clock_le_of_visit (by omega) (Nat.find_spec hh) hM (Nat.find_min' hh hM)
        _ ≤ F.max' hne := F.le_max' _ hfin
  have hk : kappa x = F.max' hne := (IsGreatest.csSup_eq ⟨hmem, hub⟩)
  rw [hk]
  exact ⟨hmem, hub⟩

theorem attained {x : ℕ} (hx : 1 ≤ x) :
    ∃ y M : ℕ, 0 < y ∧ collatzT^[M] y = x ∧ clock y M = kappa x :=
  (isGreatest_clockSet hx).1

theorem one_le_kappa {x : ℕ} (hx : 1 ≤ x) : 1 ≤ kappa x :=
  (isGreatest_clockSet hx).2 (one_mem_clockSet hx)

theorem kappa_le {x : ℕ} (hx : 1 ≤ x) : kappa x ≤ x := by
  obtain ⟨y, M, hy, hM, hc⟩ := attained hx
  have h := clock_mul_le y M
  rw [hM, hc] at h
  have hy' : (1 : ℝ) ≤ y := by exact_mod_cast hy
  have := one_le_kappa hx
  nlinarith

theorem clock_le_kappa {x y M : ℕ} (hx : 1 ≤ x) (hy : 0 < y) (hM : collatzT^[M] y = x) :
    clock y M ≤ kappa x :=
  (isGreatest_clockSet hx).2 ⟨y, M, hy, hM, rfl⟩

/-- Maximizing prefixes: every prefix of a word attaining `kappa x` has
multiplier at least one. -/
theorem prefix_clock_ge_one {x y M : ℕ} (hx : 1 ≤ x) (hy : 0 < y)
    (hM : collatzT^[M] y = x) (hc : clock y M = kappa x) {k : ℕ} (hk : k ≤ M) :
    1 ≤ clock y k := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hk
  have hu : 0 < collatzT^[k] y := iterate_T_pos hy k
  have hd : collatzT^[d] (collatzT^[k] y) = x := by
    rw [← Function.iterate_add_apply, add_comm]; exact hM
  have h1 := clock_le_kappa hx hu hd
  rw [clock_add] at hc
  have h2 := one_le_kappa hx
  have h3 := clock_pos (collatzT^[k] y) d
  by_contra hlt
  push Not at hlt
  have h4 := clock_pos y k
  nlinarith

theorem clock_succ (y M : ℕ) :
    clock y (M + 1) = clock y M * (if collatzT^[M] y % 2 = 1 then 3 / 2 else 1 / 2) := by
  unfold clock
  rw [oddCount_succ, pow_succ]
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[M] y) with h | h
  · rw [h]; simp; field_simp
  · rw [h]; simp [pow_succ]; field_simp

/-- One more step from a word ending at `u` with `T u = x`. -/
theorem clock_step_le_kappa {x u y M : ℕ} (hx : 1 ≤ x) (hy : 0 < y)
    (hM : collatzT^[M] y = u) (hu : collatzT u = x) :
    clock y M * (if u % 2 = 1 then 3 / 2 else 1 / 2) ≤ kappa x := by
  have hM1 : collatzT^[M + 1] y = x := by
    rw [Function.iterate_succ_apply', hM, hu]
  have := clock_le_kappa hx hy hM1
  rw [clock_succ, hM] at this
  exact this

theorem kappa_branch {x : ℕ} (hx : 1 ≤ x) :
    kappa x = max (max 1 (kappa (2 * x) / 2))
      (if x % 3 = 2 then 3 / 2 * kappa ((2 * x - 1) / 3) else 0) := by
  have h2x : collatzT (2 * x) = x := by
    rw [collatzT_of_even (by omega)]; omega
  have hB : kappa (2 * x) / 2 ≤ kappa x := by
    obtain ⟨y, M, hy, hM, hc⟩ := attained (x := 2 * x) (by omega)
    have := clock_step_le_kappa hx hy hM h2x
    rw [hc] at this
    simp only [show ¬ (2 * x) % 2 = 1 by omega, ↓reduceIte] at this
    linarith
  have hC : x % 3 = 2 → 3 / 2 * kappa ((2 * x - 1) / 3) ≤ kappa x := by
    intro h3
    have hz : collatzT ((2 * x - 1) / 3) = x := by
      rw [collatzT_of_odd (by omega)]; omega
    obtain ⟨y, M, hy, hM, hc⟩ := attained (x := (2 * x - 1) / 3) (by omega)
    have := clock_step_le_kappa hx hy hM hz
    rw [hc] at this
    simp only [show ((2 * x - 1) / 3) % 2 = 1 by omega, ↓reduceIte] at this
    linarith
  have hA := one_le_kappa hx
  apply le_antisymm
  · obtain ⟨y, M, hy, hM, hc⟩ := attained hx
    cases M with
    | zero =>
      simp only [Function.iterate_zero, id] at hM
      subst hM
      rw [clock_zero] at hc
      rw [← hc]; exact le_max_of_le_left (le_max_left _ _)
    | succ d =>
      have hu : 0 < collatzT^[d] y := iterate_T_pos hy d
      have hTu : collatzT (collatzT^[d] y) = x := by
        rw [← Function.iterate_succ_apply' collatzT d y]; exact hM
      rw [clock_succ] at hc
      set u := collatzT^[d] y with hudef
      rcases Nat.mod_two_eq_zero_or_one u with h | h
      · rw [collatzT_of_even h] at hTu
        have hu2 : u = 2 * x := by omega
        have h1 : clock y d ≤ kappa (2 * x) :=
          clock_le_kappa (by omega) hy (hu2 ▸ hudef.symm)
        rw [h] at hc
        simp only [show ¬ (0 : ℕ) = 1 by omega, ↓reduceIte] at hc
        refine le_max_of_le_left (le_max_of_le_right ?_)
        linarith
      · rw [collatzT_of_odd h] at hTu
        have h3 : x % 3 = 2 := by omega
        have hu2 : u = (2 * x - 1) / 3 := by omega
        have h1 : clock y d ≤ kappa ((2 * x - 1) / 3) :=
          clock_le_kappa (by omega) hy (hu2 ▸ hudef.symm)
        rw [h] at hc
        simp only [↓reduceIte] at hc
        refine le_max_of_le_right ?_
        simp only [h3, ↓reduceIte]
        linarith
  · refine max_le (max_le hA hB) ?_
    split_ifs with h3
    · exact hC h3
    · linarith

theorem orbit_recurrence {n : ℕ} (hn : 0 < n) (s : ℕ) :
    kappa (collatzT^[s + 1] n) / ((3 : ℝ) ^ oddCount n (s + 1) / 2 ^ (s + 1)) =
      max (max (kappa (collatzT^[s] n) / ((3 : ℝ) ^ oddCount n s / 2 ^ s))
          (1 / ((3 : ℝ) ^ oddCount n (s + 1) / 2 ^ (s + 1))))
        (if collatzT^[s] n % 2 = 1 then
            kappa (3 * collatzT^[s] n + 1) / (3 * ((3 : ℝ) ^ oddCount n s / 2 ^ s))
          else if collatzT^[s] n % 6 = 4 then
            3 * kappa ((collatzT^[s] n - 1) / 3) / ((3 : ℝ) ^ oddCount n s / 2 ^ s)
          else 0) := by
  have e : ∀ t, (3 : ℝ) ^ oddCount n t / 2 ^ t = clock n t := fun _ => rfl
  simp only [e]
  have ha : 0 < collatzT^[s] n := iterate_T_pos hn s
  have hA : 0 < clock n s := clock_pos n s
  rw [Function.iterate_succ_apply', clock_succ]
  generalize collatzT^[s] n = a at ha ⊢
  generalize clock n s = A at hA ⊢
  rcases Nat.mod_two_eq_zero_or_one a with h | h
  · have hb : collatzT a = a / 2 := collatzT_of_even h
    have h1 : ¬ a % 2 = 1 := by omega
    simp only [hb, h1, ↓reduceIte]
    have hA' : 0 < A * (1 / 2) := by positivity
    rw [kappa_branch (by omega), ← max_div_div_right hA'.le, ← max_div_div_right hA'.le,
      show 2 * (a / 2) = a by omega]
    have e1 : kappa a / 2 / (A * (1 / 2)) = kappa a / A := by field_simp
    rw [e1, max_comm (1 / (A * (1 / 2)))]
    congr 1
    by_cases h4 : a % 6 = 4
    · have h5 : a / 2 % 3 = 2 := by omega
      simp only [h4, h5, ↓reduceIte]
      field_simp
    · have h5 : ¬ a / 2 % 3 = 2 := by omega
      simp [h4, h5]
  · have hb : collatzT a = (3 * a + 1) / 2 := collatzT_of_odd h
    simp only [hb, h, ↓reduceIte]
    have hA' : 0 < A * (3 / 2) := by positivity
    have h2 : 2 * ((3 * a + 1) / 2) = 3 * a + 1 := by omega
    have h3 : (3 * a + 1) / 2 % 3 = 2 := by omega
    rw [kappa_branch (by omega), ← max_div_div_right hA'.le, ← max_div_div_right hA'.le, h2]
    simp only [h3, ↓reduceIte, show (3 * a + 1 - 1) / 3 = a by omega]
    have e1 : kappa (3 * a + 1) / 2 / (A * (3 / 2)) = kappa (3 * a + 1) / (3 * A) := by
      field_simp
    have e2 : 3 / 2 * kappa a / (A * (3 / 2)) = kappa a / A := by field_simp
    rw [e1, e2, max_comm (1 / (A * (3 / 2))), max_comm (max _ _) (kappa a / A),
      ← max_assoc, max_right_comm]

theorem claim : statement := by
  refine ⟨fun x hx => ⟨attained hx, one_le_kappa hx, kappa_le hx, kappa_branch hx, ?_⟩,
    fun n hn s => orbit_recurrence hn s⟩
  intro y M hy hM hc k hk
  exact prefix_clock_ge_one hx hy hM hc hk

end Collatz.L6008
