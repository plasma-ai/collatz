/-
Collatz/G0Cycles/L973_SeparatorClockTransfer/Proof.lean -- proof of claim L973.

Wiki claim: wiki/theory/g0_cycles/L973_separator_clock_transfer (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Branch compositions over ℚ: `branchMap` of a concatenation, of
  `false` blocks (division by a power of 2) and of `true` blocks (the
  affine map `z -> (3/2)^k (z + 1) - 1`), giving closed forms for
  `F_w` and `F_v` (`Fw_eq`, `Fv_eq`) and the displacement (`D_eq`).
* Carry identity: `F_v(X - D) = F_w(X) - d` (`key`), and injectivity
  of the affine branch `F_v` (`Fv_inj`), so an accepted origin is
  forced to be `x - D`.
* Realization: a rational branch value that is a positive integer is
  realized by an actual shortcut word (`realize`), and conversely an
  actual word reads off its branch value (`follows_branchMap`), which
  gives acceptance iff `D` is an integer; the bound on the changed
  block comes from the growth estimate `follows_bound`.
* Unit displacement: integrality of `2^P E / 3^j` is divisibility
  `3^j | E` (`isInt_iff`). For `d = 1` and `r = 2` the numerator is
  `2^t + 1`, and `9 | 2^t + 1` iff `t % 6 = 3` (`nine_dvd_iff`,
  `int_r2`); for `r > 2` the numerator is at most `2^(r-1)`, below `3^r`
  (`two_pow_le`), so `D` is never a positive integer. The 3-adic
  valuation of `D` comes from lifting the exponent
  (`v3_pow_add`, `v3_c`, `v3_two_mul`).
* Copied inverse steps: the copied boundaries are
  `ref j - 2^(a 0 + ... + a (j-1)) * D / 3^j` (`hcopy` in `claim`), so
  the earlier boundary is integral exactly when `3^s | D` (`isInt_iff`),
  equivalently `t` is an odd multiple of `3^(s+1)`; positivity
  propagates back along the inverse steps by induction on `j`.
* The explicit family: `3^(s+2) | 2^(3^(s+1)) + 1` (`three_pow_dvd`)
  makes `D` a positive integer, and `part6` checks the words and
  endpoints from `N` and `M`.
-/
import Mathlib
import Collatz.G0Cycles.L973_SeparatorClockTransfer.Statement

namespace Collatz.L973

lemma branchMap_append (u v : List Bool) (z : ℚ) :
    branchMap (u ++ v) z = branchMap v (branchMap u z) := by
  induction u generalizing z with
  | nil => rfl
  | cons b u ih => simp [branchMap, ih]

lemma branchMap_false (k : ℕ) (z : ℚ) :
    branchMap (List.replicate k false) z = z / 2 ^ k := by
  induction k generalizing z with
  | zero => simp [branchMap]
  | succ k ih => rw [List.replicate_succ, branchMap, ih]; simp [branchStep]; ring

lemma branchMap_true (k : ℕ) (z : ℚ) :
    branchMap (List.replicate k true) z = (3 / 2) ^ k * (z + 1) - 1 := by
  induction k generalizing z with
  | zero => simp [branchMap]
  | succ k ih => rw [List.replicate_succ, branchMap, ih]; simp [branchStep]; ring

lemma branchMap_not_int (u : List Bool) :
    ∀ (o : ℤ) (j : ℕ), Odd o → 1 ≤ j → ∀ m : ℤ, branchMap u ((o : ℚ) / 2 ^ j) ≠ m := by
  induction u with
  | nil =>
    intro o j ho hj m h
    simp only [branchMap] at h
    have h1 : (o : ℚ) = m * 2 ^ j := by
      field_simp at h; linarith
    have h2 : o = m * 2 ^ j := by exact_mod_cast h1
    obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
    rw [h2, pow_succ] at ho
    exact (Int.not_even_iff_odd.mpr ho) ⟨m * 2 ^ j', by ring⟩
  | cons b u ih =>
    intro o j ho hj m h
    cases b with
    | true =>
      apply ih (3 * o + 2 ^ j) (j + 1) _ (by omega) m
      · rw [← h]; simp only [branchMap, branchStep, ite_true]
        congr 1; push_cast; field_simp; ring
      · obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
        rw [pow_succ]
        exact Odd.add_even (Odd.mul (by decide) ho) ⟨2 ^ j', by ring⟩
    | false =>
      apply ih o (j + 1) ho (by omega) m
      rw [← h]; simp only [branchMap, branchStep]
      congr 1; simp; field_simp; ring

lemma realize (u : List Bool) : ∀ (y m : ℤ), 0 < m → branchMap u (y : ℚ) = m →
    0 < y ∧ followsWord u y.toNat ∧ ((collatzT^[u.length] y.toNat : ℕ) : ℤ) = m := by
  induction u with
  | nil =>
    intro y m hm h
    simp only [branchMap] at h
    have : y = m := by exact_mod_cast h
    subst this
    refine ⟨hm, fun i hi => by simp at hi, ?_⟩
    simp; omega
  | cons b u ih =>
    intro y m hm h
    cases b with
    | true =>
      rcases Int.even_or_odd y with hy | hy
      · exfalso
        apply branchMap_not_int u (3 * y + 1) 1 (Even.add_one (Even.mul_left hy 3)) le_rfl m
        rw [← h]; simp only [branchMap, branchStep, ite_true]; push_cast; ring_nf
      · obtain ⟨c, hc⟩ := hy
        have hstep : branchStep true (y : ℚ) = ((3 * c + 2 : ℤ) : ℚ) := by
          simp only [branchStep, ite_true]; rw [hc]; push_cast; ring
        simp only [branchMap] at h
        rw [hstep] at h
        obtain ⟨h1, h2, h3⟩ := ih _ m hm h
        have hc0 : 0 ≤ c := by omega
        lift c to ℕ using hc0
        subst hc
        have hT : collatzT (2 * (c : ℤ) + 1).toNat = (3 * (c : ℤ) + 2).toNat := by
          have e1 : (2 * (c : ℤ) + 1).toNat = 2 * c + 1 := by omega
          have e2 : (3 * (c : ℤ) + 2).toNat = 3 * c + 2 := by omega
          rw [e1, e2, collatzT_of_odd (by omega)]; omega
        refine ⟨by omega, ?_, ?_⟩
        · intro i hi
          cases i with
          | zero => simp; omega
          | succ i =>
            rw [Function.iterate_succ_apply, hT]
            simpa using h2 i (by simpa using hi)
        · simp only [List.length_cons]
          rw [Function.iterate_succ_apply, hT]; exact h3
    | false =>
      rcases Int.even_or_odd y with hy | hy
      · obtain ⟨c, hc⟩ := hy
        have hstep : branchStep false (y : ℚ) = ((c : ℤ) : ℚ) := by
          simp only [branchStep]; rw [hc]; push_cast; simp
        simp only [branchMap] at h
        rw [hstep] at h
        obtain ⟨h1, h2, h3⟩ := ih _ m hm h
        lift c to ℕ using h1.le
        subst hc
        have hT : collatzT ((c : ℤ) + c).toNat = (c : ℤ).toNat := by
          have e1 : ((c : ℤ) + c).toNat = 2 * c := by omega
          rw [e1, collatzT_of_even (by omega)]; simp
        refine ⟨by omega, ?_, ?_⟩
        · intro i hi
          cases i with
          | zero => simp; omega
          | succ i =>
            rw [Function.iterate_succ_apply, hT]
            simpa using h2 i (by simpa using hi)
        · simp only [List.length_cons]
          rw [Function.iterate_succ_apply, hT]; exact h3
      · exfalso
        apply branchMap_not_int u y 1 hy le_rfl m
        rw [← h]; simp only [branchMap, branchStep]; simp

lemma follows_branchMap (u : List Bool) : ∀ y : ℕ, followsWord u y →
    branchMap u (y : ℚ) = ((collatzT^[u.length] y : ℕ) : ℚ) := by
  induction u with
  | nil => intro y _; simp [branchMap]
  | cons b u ih =>
    intro y hy
    have h0 := hy 0 (by simp)
    have hrest : followsWord u (collatzT y) := by
      intro i hi
      have := hy (i + 1) (by simp; omega)
      rw [Function.iterate_succ_apply] at this
      simpa using this
    have hstep : branchStep b (y : ℚ) = ((collatzT y : ℕ) : ℚ) := by
      cases b with
      | true =>
        have hy1 : y % 2 = 1 := by simpa using h0
        rw [collatzT_of_odd hy1]; simp only [branchStep, ite_true]
        rw [Nat.cast_div (by omega) (by norm_num)]; push_cast; ring
      | false =>
        have hy1 : y % 2 = 0 := by simp at h0; omega
        rw [collatzT_of_even hy1]; simp only [branchStep]
        rw [Nat.cast_div (by omega) (by norm_num)]; push_cast; simp
    simp only [branchMap, List.length_cons, Function.iterate_succ_apply]
    rw [hstep]; exact ih _ hrest

lemma follows_bound (u : List Bool) : ∀ y : ℕ, followsWord u y → ∀ h ≤ u.length,
    ((collatzT^[h] y : ℕ) : ℚ) + 1 ≤ (3 / 2) ^ (u.count true) * (y + 1) := by
  induction u with
  | nil => intro y _ h hh; simp at hh; subst hh; simp
  | cons b u ih =>
    intro y hy h hh
    have h0 := hy 0 (by simp)
    have hrest : followsWord u (collatzT y) := by
      intro i hi
      have := hy (i + 1) (by simp; omega)
      rw [Function.iterate_succ_apply] at this
      simpa using this
    have hstep : ((collatzT y : ℕ) : ℚ) + 1 ≤ (3 / 2) ^ (if b = true then 1 else 0) * (y + 1) := by
      cases b with
      | true =>
        have hy1 : y % 2 = 1 := by simpa using h0
        rw [collatzT_of_odd hy1]; simp only [ite_true]
        rw [Nat.cast_div (by omega) (by norm_num)]; push_cast; linarith
      | false =>
        have hy1 : y % 2 = 0 := by simp at h0; omega
        rw [collatzT_of_even hy1]; simp; omega
    have hc : (b :: u).count true = u.count true + (if b = true then 1 else 0) := by
      cases b <;> simp
    rw [hc, pow_add]
    have hpos : (0 : ℚ) ≤ (3 / 2) ^ u.count true := by positivity
    have hone : (1 : ℚ) ≤ (3 / 2) ^ u.count true := one_le_pow₀ (by norm_num)
    have hy0 : (0 : ℚ) ≤ y := by positivity
    cases h with
    | zero =>
      simp only [Function.iterate_zero, id]
      have : (1 : ℚ) ≤ (3 / 2) ^ (if b = true then 1 else 0) := by split_ifs <;> norm_num
      nlinarith
    | succ h =>
      rw [Function.iterate_succ_apply]
      have := ih _ hrest h (by simp at hh; omega)
      calc _ ≤ (3 / 2) ^ u.count true * ((collatzT y : ℕ) + 1 : ℚ) := this
        _ ≤ _ := by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left hstep hpos


lemma Fw_eq (q p t : ℕ) (z : ℚ) : branchMap (wordW (q + 2) (t + 1 + p)) z =
    (3 / 2) ^ (q + 1) * ((3 * z + 1) / 2 / 2 ^ (t + p) + 1) - 1 := by
  unfold wordW
  rw [show t + 1 + p - 1 = t + p by omega, show q + 2 - 1 = q + 1 by omega]
  simp only [branchMap, branchMap_append, branchMap_false, branchMap_true, branchStep, ite_true]

lemma Fv_eq (q p t : ℕ) (z : ℚ) : branchMap (wordV (q + 2) (t + 1 + p) t) z =
    ((3 / 2) ^ (q + 1) * ((3 * z + 1) / 2 / 2 ^ p + 1) - 1) / 2 ^ t := by
  unfold wordV
  rw [show t + 1 + p - t - 1 = p by omega, show q + 2 - 1 = q + 1 by omega]
  simp only [branchMap, branchMap_append, branchMap_false, branchMap_true, branchStep, ite_true]

lemma D_eq (q p t : ℕ) (d : ℤ) : displacement (q + 2) (t + 1 + p) t d =
    2 ^ (p + 1) * (2 ^ (q + 1 + t) * d - (2 ^ t - 1) * (3 ^ (q + 1) - 2 ^ (q + 1))) / 3 ^ (q + 2) := by
  unfold displacement
  rw [show t + 1 + p - t = p + 1 by omega, show q + 2 - 1 = q + 1 by omega]

lemma key (q p t : ℕ) (d : ℤ) (X : ℚ) :
    ((3 / 2) ^ (q + 1) * ((3 * (X - 2 ^ (p + 1) * (2 ^ (q + 1 + t) * d - (2 ^ t - 1) *
      (3 ^ (q + 1) - 2 ^ (q + 1))) / 3 ^ (q + 2)) + 1) / 2 / 2 ^ p + 1) - 1) / 2 ^ t =
    (3 / 2) ^ (q + 1) * ((3 * X + 1) / 2 / 2 ^ (t + p) + 1) - 1 - d := by
  simp only [div_pow]
  field_simp
  ring

lemma Fv_affine (q p t : ℕ) (z : ℚ) :
    ((3 / 2) ^ (q + 1) * ((3 * z + 1) / 2 / 2 ^ p + 1) - 1) / 2 ^ t =
    ((3 / 2) ^ (q + 1) * 3 / 2 / 2 ^ p / 2 ^ t) * z +
      ((3 / 2) ^ (q + 1) * ((3 * 0 + 1) / 2 / 2 ^ p + 1) - 1) / 2 ^ t := by
  ring

lemma Fv_inj (q p t : ℕ) (z w : ℚ)
    (h : ((3 / 2) ^ (q + 1) * ((3 * z + 1) / 2 / 2 ^ p + 1) - 1) / 2 ^ t =
      ((3 / 2) ^ (q + 1) * ((3 * w + 1) / 2 / 2 ^ p + 1) - 1) / 2 ^ t) : z = w := by
  rw [Fv_affine, Fv_affine q p t w] at h
  have hα : ((3 / 2 : ℚ) ^ (q + 1) * 3 / 2 / 2 ^ p / 2 ^ t) ≠ 0 := by positivity
  exact mul_left_cancel₀ hα (by linarith)

lemma isInt_iff (P j : ℕ) (E : ℤ) : IsInt ((2 : ℚ) ^ P * E / 3 ^ j) ↔ (3 : ℤ) ^ j ∣ E := by
  constructor
  · rintro ⟨k, hk⟩
    have h1 : ((2 : ℤ) ^ P * E : ℚ) = (3 ^ j * k : ℤ) := by
      push_cast; field_simp at hk; linarith
    have h2 : (2 : ℤ) ^ P * E = 3 ^ j * k := by exact_mod_cast h1
    have hc : IsCoprime ((3 : ℤ) ^ j) ((2 : ℤ) ^ P) :=
      IsCoprime.pow (Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num))
    exact hc.dvd_of_dvd_mul_left ⟨k, h2⟩
  · rintro ⟨c, rfl⟩
    exact ⟨2 ^ P * c, by push_cast; field_simp⟩

lemma nine_dvd_iff (t : ℕ) : 9 ∣ 2 ^ t + 1 ↔ t % 6 = 3 := by
  have h : 2 ^ t % 9 = 2 ^ (t % 6) % 9 := by
    conv_lhs => rw [← Nat.div_add_mod t 6, pow_add, pow_mul]
    rw [Nat.mul_mod, Nat.pow_mod]; norm_num
  rw [Nat.dvd_iff_mod_eq_zero, Nat.add_mod, h]
  have : t % 6 < 6 := Nat.mod_lt _ (by norm_num)
  generalize t % 6 = j at *
  interval_cases j <;> simp

lemma two_pow_le (q : ℕ) : (2 : ℤ) ^ (q + 3) ≤ 3 ^ (q + 2) := by
  induction q with
  | zero => norm_num
  | succ q ih =>
    have := pow_pos (by norm_num : (0 : ℤ) < 3) (q + 2)
    rw [pow_succ, pow_succ 3]; linarith

lemma v3_pow_add (t : ℕ) (ht : Odd t) : padicValNat 3 (2 ^ t + 1) = 1 + padicValNat 3 t := by
  have := padicValNat.pow_add_pow (p := 3) (x := 2) (y := 1) (by decide) (by norm_num)
    (by norm_num) ht
  rw [one_pow] at this
  rw [this]
  norm_num

lemma three_pow_dvd (s : ℕ) : 3 ^ (s + 2) ∣ 2 ^ (3 ^ (s + 1)) + 1 := by
  have hv : padicValNat 3 (2 ^ (3 ^ (s + 1)) + 1) = s + 2 := by
    rw [v3_pow_add _ (Odd.pow (by decide)), padicValNat.prime_pow]; omega
  rw [← hv]; exact pow_padicValNat_dvd


lemma part6 (s : ℕ) : ∃ D N M : ℕ,
      (D : ℚ) = 2 ^ (s + 1) * (2 ^ 3 ^ (s + 1) + 1) / 3 ^ (s + 2) ∧
      (N : ℚ) = 2 ^ (s + 3 ^ (s + 1) + 2) - 1 + 3 * D ∧
      (M : ℚ) = 2 ^ (s + 3 ^ (s + 1) + 2) - 1 + 2 * D ∧
      0 < D ∧ 0 < N ∧ 0 < M ∧ M < N ∧
      (List.replicate (s + 1) true ++ List.replicate (3 ^ (s + 1)) false ++ [true]).length
        = s + 3 ^ (s + 1) + 2 ∧
      followsWord (List.replicate (s + 1) true ++ List.replicate (3 ^ (s + 1)) false ++ [true]) N ∧
      collatzT^[s + 3 ^ (s + 1) + 2] N = 3 ^ (s + 2) + 2 ∧
      (List.replicate (s + 2) true ++ List.replicate (3 ^ (s + 1)) false).length
        = s + 3 ^ (s + 1) + 2 ∧
      followsWord (List.replicate (s + 2) true ++ List.replicate (3 ^ (s + 1)) false) M ∧
      collatzT^[s + 3 ^ (s + 1) + 2] M = 3 ^ (s + 2) + 1 := by
  obtain ⟨c, hc⟩ := three_pow_dvd s
  generalize ht : 3 ^ (s + 1) = t at hc ⊢
  have hcq : ((2 : ℚ) ^ t + 1) = 3 ^ (s + 2) * c := by exact_mod_cast hc
  have hc0 : 0 < c := Nat.pos_of_ne_zero (by rintro rfl; simp at hc)
  have hg : 0 < 2 ^ (s + 1) * c := by positivity
  have h1 : 1 ≤ 2 ^ (s + t + 2) := Nat.one_le_two_pow
  have hcq' : (c : ℚ) = (2 ^ t + 1) / 3 ^ (s + 2) := by rw [hcq]; field_simp
  have hlenN : (List.replicate (s + 1) true ++ List.replicate t false ++ [true]).length
      = s + t + 2 := by simp; omega
  have hlenM : (List.replicate (s + 2) true ++ List.replicate t false).length
      = s + t + 2 := by simp; omega
  set N := 2 ^ (s + t + 2) - 1 + 3 * (2 ^ (s + 1) * c) with hN
  set M := 2 ^ (s + t + 2) - 1 + 2 * (2 ^ (s + 1) * c) with hM
  have hNq : (N : ℚ) = 2 ^ (s + t + 2) - 1 + 3 * (2 ^ (s + 1) * c) := by
    rw [hN, Nat.cast_add, Nat.cast_sub h1]; push_cast; ring
  have hMq : (M : ℚ) = 2 ^ (s + t + 2) - 1 + 2 * (2 ^ (s + 1) * c) := by
    rw [hM, Nat.cast_add, Nat.cast_sub h1]; push_cast; ring
  have hFN : branchMap (List.replicate (s + 1) true ++ List.replicate t false ++ [true])
      ((N : ℤ) : ℚ) = ((3 ^ (s + 2) + 2 : ℕ) : ℤ) := by
    simp only [branchMap_append, branchMap_true, branchMap_false, branchMap, branchStep,
      ite_true]
    push_cast
    rw [hNq, hcq']
    simp only [div_pow]
    field_simp
    ring
  have hFM : branchMap (List.replicate (s + 2) true ++ List.replicate t false)
      ((M : ℤ) : ℚ) = ((3 ^ (s + 2) + 1 : ℕ) : ℤ) := by
    simp only [branchMap_append, branchMap_true, branchMap_false]
    push_cast
    rw [hMq, hcq']
    simp only [div_pow]
    field_simp
    ring
  obtain ⟨-, hfN, hTN⟩ := realize _ _ _ (by positivity) hFN
  obtain ⟨-, hfM, hTM⟩ := realize _ _ _ (by positivity) hFM
  simp only [Int.toNat_natCast, hlenN, hlenM, Nat.cast_inj] at hfN hTN hfM hTM
  refine ⟨2 ^ (s + 1) * c, N, M, ?_, by rw [hNq]; push_cast; ring, by rw [hMq]; push_cast; ring,
    hg, by rw [hN]; omega, by rw [hM]; omega, by rw [hN, hM]; omega, hlenN, hfN, hTN, hlenM,
    hfM, hTM⟩
  push_cast; rw [hcq']; field_simp


lemma int_r2 (p t : ℕ) : IsInt ((2 : ℚ) ^ (p + 1) * (2 ^ t + 1) / 9) ↔ t % 6 = 3 := by
  have h := isInt_iff (p + 1) 2 ((2 ^ t + 1 : ℕ) : ℤ)
  push_cast at h
  norm_num at h
  rw [h, ← nine_dvd_iff]
  exact_mod_cast Iff.rfl

lemma v3_c (t c : ℕ) (ht : Odd t) (hc : 2 ^ t + 1 = 9 * c) :
    padicValNat 3 c + 1 = padicValNat 3 t := by
  have hc0 : c ≠ 0 := by rintro rfl; simp at hc
  have h1 := v3_pow_add t ht
  rw [hc, padicValNat.mul (by norm_num) hc0, show (9 : ℕ) = 3 ^ 2 by norm_num,
    padicValNat.prime_pow] at h1
  omega

lemma v3_two_mul (p c : ℕ) (hc0 : c ≠ 0) : padicValNat 3 (2 ^ (p + 1) * c) = padicValNat 3 c := by
  rw [padicValNat.mul (by positivity) hc0, padicValNat.eq_zero_of_not_dvd
    (fun h => by have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h; norm_num at this)]
  simp

theorem claim : statement := by
  refine ⟨?_, part6⟩
  intro r b t x n d hr hb htb hx hn hw hF hm
  obtain ⟨q, rfl⟩ : ∃ q, r = q + 2 := ⟨r - 2, by omega⟩
  obtain ⟨p, rfl⟩ : ∃ p, b = t + 1 + p := ⟨b - t - 1, by omega⟩
  have hB : t + 1 + p + (q + 2) - 1 = (wordV (q + 2) (t + 1 + p) t).length := by
    simp [wordV]; omega
  have hcount : (wordV (q + 2) (t + 1 + p) t).count true = q + 2 := by
    simp [wordV, List.count_replicate]
  rw [Fw_eq] at hF
  simp only [D_eq]
  have hkey0 := key q p t d x
  generalize hD : (2 : ℚ) ^ (p + 1) * (2 ^ (q + 1 + t) * d - (2 ^ t - 1) *
      (3 ^ (q + 1) - 2 ^ (q + 1))) / 3 ^ (q + 2) = D at hkey0 ⊢
  rw [hF] at hkey0
  -- an accepted origin is `x - D`
  have hacc : ∀ y, Accepts (q + 2) (t + 1 + p) t ((n : ℤ) - d) y → (y : ℚ) = x - D := by
    rintro y ⟨-, hyf, hyT⟩
    have h1 := follows_branchMap _ y hyf
    rw [Fv_eq, ← hB] at h1
    have h2 : ((collatzT^[t + 1 + p + (q + 2) - 1] y : ℕ) : ℚ) = ((n : ℤ) - d : ℤ) := by
      exact_mod_cast hyT
    rw [h2] at h1
    apply Fv_inj q p t
    rw [h1, hkey0]; push_cast; ring
  -- an integral displacement gives an accepted origin
  have hint : ∀ k : ℤ, D = k →
      0 < (x : ℤ) - k ∧ Accepts (q + 2) (t + 1 + p) t ((n : ℤ) - d) ((x : ℤ) - k).toNat := by
    intro k hk
    have hFv : branchMap (wordV (q + 2) (t + 1 + p) t) (((x : ℤ) - k : ℤ) : ℚ) =
        ((n : ℤ) - d : ℤ) := by
      rw [Fv_eq]; push_cast; rw [← hk, hkey0]
    obtain ⟨h0, hf, hT⟩ := realize _ _ _ hm hFv
    refine ⟨h0, by omega, hf, ?_⟩
    rw [hB]; exact hT
  refine ⟨⟨fun ⟨y, hy⟩ => ⟨x - y, by have := hacc y hy; push_cast; linarith⟩,
    fun ⟨k, hk⟩ => ⟨_, (hint k hk).2⟩⟩, ?_, ?_, ?_, ?_⟩
  · intro y hy
    have := hacc y hy
    exact ⟨this, by constructor <;> intro h <;> linarith⟩
  · intro y hy hD0 h hh
    have hy' := hacc y hy
    have hb := follows_bound _ y hy.2.1 h (by rw [← hB]; exact hh)
    rw [hcount] at hb
    have hpos : (0 : ℚ) ≤ (3 / 2) ^ (q + 2) := by positivity
    have : (3 / 2 : ℚ) ^ (q + 2) * (y + 1) ≤ (3 / 2) ^ (q + 2) * (x + 1) :=
      mul_le_mul_of_nonneg_left (by linarith) hpos
    linarith
  · intro hd1
    subst hd1
    set E : ℤ := 2 ^ (q + 1 + t) * 1 - (2 ^ t - 1) * (3 ^ (q + 1) - 2 ^ (q + 1)) with hE
    have hDE : D = 2 ^ (p + 1) * (E : ℚ) / 3 ^ (q + 2) := by rw [← hD, hE]; push_cast; ring
    refine ⟨?_, ?_⟩
    · rw [hDE, isInt_iff]
      rcases q with _ | q
      · have hE1 : E = ((2 ^ t + 1 : ℕ) : ℤ) := by rw [hE]; push_cast; ring
        rw [hE1, ← nine_dvd_iff]
        constructor
        · rintro ⟨-, h⟩; exact ⟨rfl, by exact_mod_cast h⟩
        · rintro ⟨-, h⟩; exact ⟨by positivity, by exact_mod_cast h⟩
      · have h2 := two_pow_le q
        have hT : (1 : ℤ) ≤ 2 ^ t := one_le_pow₀ (by norm_num)
        have hle : E ≤ 2 ^ (q + 2) := by
          rw [hE]
          have : (2 : ℤ) ^ (q + 1 + 1 + t) = 2 ^ (q + 2) * 2 ^ t := by ring
          rw [this, pow_succ (2 : ℤ) (q + 2)] at *
          nlinarith [mul_nonneg (sub_nonneg.mpr hT) (sub_nonneg.mpr h2)]
        have hlt : (2 : ℤ) ^ (q + 2) < 3 ^ (q + 1 + 2) := by
          have h5 : (2 : ℤ) ^ (q + 2) < 2 ^ (q + 3) := pow_lt_pow_right₀ (by norm_num) (by omega)
          have h6 : (3 : ℤ) ^ (q + 2) ≤ 3 ^ (q + 3) := pow_le_pow_right₀ (by norm_num) (by omega)
          rw [show q + 1 + 2 = q + 3 by ring]; linarith
        constructor
        · rintro ⟨hpos, hdvd⟩
          exfalso
          have hE0 : 0 < E := by
            have h3 : (0 : ℚ) < 3 ^ (q + 1 + 2) := by positivity
            have h4 : (0 : ℚ) < 2 ^ (p + 1) := by positivity
            have : (0 : ℚ) < 2 ^ (p + 1) * E := by
              have := div_pos_iff.mp hpos
              rcases this with ⟨h, -⟩ | ⟨-, h⟩
              · exact h
              · linarith
            exact_mod_cast pos_of_mul_pos_right this h4.le
          have := Int.le_of_dvd hE0 hdvd
          linarith
        · rintro ⟨h, -⟩; omega
    · rintro ⟨hq, ht6⟩
      obtain rfl : q = 0 := by omega
      obtain ⟨c, hc⟩ := (nine_dvd_iff t).2 ht6
      have hodd : Odd t := Nat.odd_iff.mpr (by omega)
      have hc0 : c ≠ 0 := by rintro rfl; simp at hc
      have hD2 : D = 2 ^ (p + 1) * (2 ^ t + 1) / 9 := by rw [← hD]; push_cast; ring
      rw [show t + 1 + p - t = p + 1 by omega]
      refine ⟨hD2, ?_⟩
      have hcq : ((2 : ℚ) ^ t + 1) = 9 * c := by exact_mod_cast hc
      have hDc : D = ((2 ^ (p + 1) * c : ℕ) : ℚ) := by rw [hD2, hcq]; push_cast; ring
      rw [hDc, ← padicValRat_of_nat, v3_two_mul p c hc0]
      have := v3_c t c hodd hc
      omega
  · intro hd1 hq k hk s a ref ha href0 hrec
    subst hd1
    obtain rfl : q = 0 := by omega
    have hD2 : D = 2 ^ (p + 1) * (2 ^ t + 1) / 9 := by rw [← hD]; push_cast; ring
    have ht6 : t % 6 = 3 := (int_r2 p t).1 (hD2 ▸ ⟨k, hk⟩)
    have hy0 : 0 < (x : ℤ) - k := (hint k hk).1
    have hpow : ∀ j < s, (2 : ℤ) ≤ 2 ^ a j := fun j hj => by
      calc (2 : ℤ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ a j := pow_le_pow_right₀ (by norm_num) (ha j hj)
    have hcopy : ∀ j ≤ s, copyBoundary a (x - D) j =
        ref j - 2 ^ (∑ i ∈ Finset.range j, a i) * k / 3 ^ j := by
      intro j
      induction j with
      | zero => intro _; simp [copyBoundary, href0, hk]
      | succ j ih =>
        intro hj
        rw [copyBoundary, ih (by omega), Finset.sum_range_succ]
        have h1 : (3 * ref (j + 1) + 1 : ℚ) = 2 ^ a j * ref j := by
          exact_mod_cast hrec j (by omega)
        have hr : (ref (j + 1) : ℚ) = (2 ^ a j * ref j - 1) / 3 := by linarith
        rw [hr]; field_simp; ring
    have hi : IsInt (copyBoundary a (x - D) s) ↔ (3 : ℤ) ^ s ∣ k := by
      rw [hcopy s le_rfl, ← isInt_iff (∑ i ∈ Finset.range s, a i)]
      constructor
      · rintro ⟨m, hm⟩; exact ⟨ref s - m, by push_cast; linarith⟩
      · rintro ⟨m, hm⟩; exact ⟨ref s - m, by push_cast; linarith⟩
    refine ⟨hi, ?_, ?_, ?_⟩
    · obtain ⟨c, hc⟩ := (nine_dvd_iff t).2 ht6
      have hodd : Odd t := Nat.odd_iff.mpr (by omega)
      have hc0 : c ≠ 0 := by rintro rfl; simp at hc
      have hcq : ((2 : ℚ) ^ t + 1) = 9 * c := by exact_mod_cast hc
      have hkc : k = ((2 ^ (p + 1) * c : ℕ) : ℤ) := by
        have : (k : ℚ) = ((2 ^ (p + 1) * c : ℕ) : ℚ) := by
          rw [← hk, hD2, hcq]; push_cast; ring
        exact_mod_cast this
      have hv := v3_c t c hodd hc
      have ht0 : t ≠ 0 := by omega
      rw [hkc, show ((3 : ℤ) ^ s) = ((3 ^ s : ℕ) : ℤ) by push_cast; rfl, Int.natCast_dvd_natCast,
        padicValNat_dvd_iff_le (by positivity), v3_two_mul p c hc0,
        padicValNat_dvd_iff_le ht0]
      constructor
      · intro h; exact ⟨hodd, by omega⟩
      · rintro ⟨-, h⟩; omega
    · intro hI
      obtain ⟨e, he⟩ := hi.1 hI
      have hintj : ∀ j ≤ s, IsInt (copyBoundary a (x - D) j) := by
        intro j hj
        rw [hcopy j hj]
        refine ⟨ref j - 2 ^ (∑ i ∈ Finset.range j, a i) * 3 ^ (s - j) * e, ?_⟩
        rw [he]; push_cast
        rw [show (3 : ℚ) ^ s = 3 ^ (s - j) * 3 ^ j by rw [← pow_add]; congr 1; omega]
        field_simp
      have hposj : ∀ j ≤ s, ∀ m : ℤ, copyBoundary a (x - D) j = m → 0 < m := by
        intro j
        induction j with
        | zero =>
          intro _ m hm
          simp only [copyBoundary, hk] at hm
          have : ((x : ℤ) - k : ℤ) = m := by exact_mod_cast hm
          omega
        | succ j ih =>
          intro hj m hm
          obtain ⟨m0, hm0⟩ := hintj j (by omega)
          have h0 := ih (by omega) m0 hm0
          rw [copyBoundary, hm0] at hm
          have h1 : (3 * m + 1 : ℚ) = 2 ^ a j * m0 := by linarith
          have h2 : 3 * m + 1 = 2 ^ a j * m0 := by exact_mod_cast h1
          have := hpow j (by omega)
          nlinarith
      intro j hj
      obtain ⟨m, hm⟩ := hintj j hj
      exact ⟨m, hm, hposj j hj m hm⟩
    · intro j
      induction j with
      | zero => intro _; rw [href0]; exact_mod_cast hx
      | succ j ih =>
        intro hj
        have h0 := ih (by omega)
        have h1 := hrec j (by omega)
        have := hpow j (by omega)
        nlinarith

end Collatz.L973
