/-
Collatz/G0Cycles/L8670_GroupedLiteralDescent/Proof.lean -- proof of claim
L8670.

Wiki claim: wiki/theory/g0_cycles/L8670_grouped_literal_descent (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Bookkeeping: `K = k g`, `E = e g`, `h_i = floor(i e / k) - S_i`, and the
  `K`-periodicity of the residues, heights and weights; the one-step law
  `w_(i+1) = 2^(e_i - b0) w_i` with `b0 = (r_i + e) / k`.
* Group shift: the successor `i -> i + 1` carries the group `r_i = r`
  onto the group `r_i = r'` (cyclic re-indexing of `K`-periodic sums),
  giving `m L_r + c F_r = 2^b0 L_r'` and `F_r' >= 2^(1 - b0) F_r`.
* The grouped row: `b_j >= 1`, the telescoping `sum b_j = e`, the row
  `m y_j + c = 2^b_j y_(j+1)` and the weighted-average bounds.
* Integrality: `y_j` has a dyadic multiple of `A`-denominator and
  `(2^e - m^k) y_j` is an integer (composition of the `k` rows); Bezout
  with `gcd(A, 2^e - m^k) = 1` and oddness of `2^e - m^k` give `y_j in Z`,
  then oddness from the row and the periodic orbit of the odd step map.
* The countercycle exclusion: the literal cycle contradicts minimality.
-/
import Collatz.G0Cycles.L8670_GroupedLiteralDescent.Statement

namespace Collatz.L8670

open Finset

/-! Bookkeeping -/

theorem gcd_pos' {K : ℕ} (ee : ℕ → ℕ) (hK : 0 < K) : 0 < Nat.gcd K (totalExp K ee) :=
  Nat.gcd_pos_of_pos_left _ hK

theorem K_eq {K : ℕ} (ee : ℕ → ℕ) : K = redLen K ee * Nat.gcd K (totalExp K ee) :=
  (Nat.div_mul_cancel (Nat.gcd_dvd_left _ _)).symm

theorem E_eq {K : ℕ} (ee : ℕ → ℕ) :
    totalExp K ee = redExp K ee * Nat.gcd K (totalExp K ee) :=
  (Nat.div_mul_cancel (Nat.gcd_dvd_right _ _)).symm

theorem redLen_pos {K : ℕ} (ee : ℕ → ℕ) (hK : 0 < K) : 0 < redLen K ee :=
  Nat.div_pos (Nat.gcd_le_left _ hK) (gcd_pos' ee hK)

theorem prefixExp_add {K : ℕ} {ee : ℕ → ℕ} (he : ∀ i, ee (i + K) = ee i) (i : ℕ) :
    prefixExp ee (i + K) = prefixExp ee i + totalExp K ee := by
  induction i with
  | zero => simp [prefixExp, totalExp]
  | succ i ih =>
    have : i + 1 + K = (i + K) + 1 := by omega
    rw [this]
    unfold prefixExp at ih ⊢
    rw [sum_range_succ, sum_range_succ, ih, he]
    ring

theorem height_eq {K : ℕ} (ee : ℕ → ℕ) (hK : 0 < K) (i : ℕ) :
    height K ee i = ((i * redExp K ee / redLen K ee : ℕ) : ℤ) - (prefixExp ee i : ℤ) := by
  have hk := redLen_pos ee hK
  unfold height resid
  have h := Nat.div_add_mod (i * redExp K ee) (redLen K ee)
  have h' : (((i * redExp K ee : ℕ) : ℤ) - (redLen K ee : ℤ) * (prefixExp ee i : ℤ)
      - ((i * redExp K ee % redLen K ee : ℕ) : ℤ)) =
      (redLen K ee : ℤ) * (((i * redExp K ee / redLen K ee : ℕ) : ℤ) - (prefixExp ee i : ℤ)) := by
    have h2 : ((redLen K ee * (i * redExp K ee / redLen K ee) + i * redExp K ee % redLen K ee : ℕ) : ℤ)
        = ((i * redExp K ee : ℕ) : ℤ) := by exact_mod_cast h
    push_cast at h2 ⊢
    linarith
  rw [h']
  exact Int.mul_ediv_cancel_left _ (by exact_mod_cast hk.ne')

theorem shift_eq {K : ℕ} (ee : ℕ → ℕ) (i : ℕ) :
    (i + K) * redExp K ee
      = i * redExp K ee + redLen K ee * (Nat.gcd K (totalExp K ee) * redExp K ee) := by
  have h := congrArg (· * redExp K ee) (K_eq (K := K) ee)
  calc (i + K) * redExp K ee = i * redExp K ee + K * redExp K ee := by ring
    _ = _ := by rw [h]; ring

theorem mul_div_add {K : ℕ} (ee : ℕ → ℕ) (hK : 0 < K) (i : ℕ) :
    (i + K) * redExp K ee / redLen K ee
      = i * redExp K ee / redLen K ee + Nat.gcd K (totalExp K ee) * redExp K ee := by
  have hk := redLen_pos ee hK
  rw [shift_eq, Nat.add_mul_div_left _ _ hk]

theorem resid_add {K : ℕ} (ee : ℕ → ℕ) (i : ℕ) : resid K ee (i + K) = resid K ee i := by
  unfold resid
  rw [shift_eq, Nat.add_mul_mod_self_left]

theorem height_add {K : ℕ} {ee : ℕ → ℕ} (hK : 0 < K) (he : ∀ i, ee (i + K) = ee i) (i : ℕ) :
    height K ee (i + K) = height K ee i := by
  rw [height_eq ee hK, height_eq ee hK, mul_div_add ee hK, prefixExp_add he]
  push_cast
  have h := E_eq (K := K) ee
  have h2 : ((totalExp K ee : ℕ) : ℤ) = ((redExp K ee * Nat.gcd K (totalExp K ee) : ℕ) : ℤ) := by
    exact_mod_cast h
  push_cast at h2
  rw [h2]
  ring

theorem weight_add {K : ℕ} {ee : ℕ → ℕ} (hK : 0 < K) (he : ∀ i, ee (i + K) = ee i) (i : ℕ) :
    weight K ee (i + K) = weight K ee i := by
  unfold weight; rw [height_add hK he]

theorem weight_pos (K : ℕ) (ee : ℕ → ℕ) (i : ℕ) : 0 < weight K ee i := by
  unfold weight; positivity

theorem floor_step (K : ℕ) (ee : ℕ → ℕ) (hK : 0 < K) (i : ℕ) :
    (i + 1) * redExp K ee / redLen K ee
      = i * redExp K ee / redLen K ee + (resid K ee i + redExp K ee) / redLen K ee := by
  have hk := redLen_pos ee hK
  have h := Nat.div_add_mod (i * redExp K ee) (redLen K ee)
  have : (i + 1) * redExp K ee
      = (resid K ee i + redExp K ee) + redLen K ee * (i * redExp K ee / redLen K ee) := by
    unfold resid; nlinarith
  rw [this, Nat.add_mul_div_left _ _ hk]
  ring

theorem weight_succ (K : ℕ) (ee : ℕ → ℕ) (hK : 0 < K) (i : ℕ) :
    weight K ee (i + 1) = weight K ee i *
      (2 : ℚ) ^ ((ee i : ℤ) - (((resid K ee i + redExp K ee) / redLen K ee : ℕ) : ℤ)) := by
  unfold weight
  rw [← zpow_add₀ (by norm_num)]
  congr 1
  rw [height_eq ee hK, height_eq ee hK, floor_step K ee hK]
  have : prefixExp ee (i + 1) = prefixExp ee i + ee i := by
    unfold prefixExp; rw [sum_range_succ]
  rw [this]
  push_cast
  ring

theorem weight_mul_two_pow (K : ℕ) (ee : ℕ → ℕ) (hK : 0 < K) (i : ℕ) :
    weight K ee i * (2 : ℚ) ^ (ee i) =
      (2 : ℚ) ^ ((resid K ee i + redExp K ee) / redLen K ee) * weight K ee (i + 1) := by
  have h : (2 : ℚ) ^ (ee i) = (2 : ℚ) ^ ((resid K ee i + redExp K ee) / redLen K ee) *
      (2 : ℚ) ^ ((ee i : ℤ) - (((resid K ee i + redExp K ee) / redLen K ee : ℕ) : ℤ)) := by
    rw [← zpow_natCast, ← zpow_natCast, ← zpow_add₀ (by norm_num)]
    congr 1
    push_cast
    ring
  rw [weight_succ K ee hK, h]
  ring

/-! Group shift -/

theorem sum_shift {K : ℕ} (g : ℕ → ℚ) (hg : ∀ i, g (i + K) = g i) :
    ∑ i ∈ range K, g (i + 1) = ∑ i ∈ range K, g i := by
  have h1 := sum_range_succ g K
  have h2 := sum_range_succ' g K
  have h3 := hg 0
  simp only [zero_add] at h3
  linarith

theorem resid_succ_iff (K : ℕ) (ee : ℕ → ℕ) (i j : ℕ) :
    resid K ee (i + 1) = resid K ee (j + 1) ↔ resid K ee i = resid K ee j := by
  unfold resid
  rw [add_one_mul, add_one_mul]
  constructor
  · intro h
    exact Nat.ModEq.add_right_cancel' (redExp K ee) h
  · intro h
    exact Nat.ModEq.add_right (redExp K ee) h

theorem group_shift {K : ℕ} (ee : ℕ → ℕ) (f : ℕ → ℚ) (hf : ∀ i, f (i + K) = f i) (j : ℕ) :
    ∑ i ∈ range K, (if resid K ee i = resid K ee (j + 1) then f i else 0) =
      ∑ i ∈ range K, (if resid K ee i = resid K ee j then f (i + 1) else 0) := by
  have := sum_shift (K := K) (fun i => if resid K ee i = resid K ee (j + 1) then f i else 0)
    (by intro i; simp only [resid_add, hf])
  simp only [resid_succ_iff] at this
  exact this.symm

/-! The grouped row -/

theorem sumL_ite (K : ℕ) (ee x : ℕ → ℕ) (r : ℕ) :
    sumL K ee x r = ∑ i ∈ range K, (if resid K ee i = r then weight K ee i * (x i : ℚ) else 0) := by
  unfold sumL; rw [sum_filter]

theorem sumF_ite (K : ℕ) (ee : ℕ → ℕ) (r : ℕ) :
    sumF K ee r = ∑ i ∈ range K, (if resid K ee i = r then weight K ee i else 0) := by
  unfold sumF; rw [sum_filter]

theorem row_sum {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} (hc : IsCycle m c K ee x) (j : ℕ) :
    (m : ℚ) * sumL K ee x (resid K ee j) + c * sumF K ee (resid K ee j) =
      (2 : ℚ) ^ ((resid K ee j + redExp K ee) / redLen K ee) * sumL K ee x (resid K ee (j + 1)) := by
  have hK := hc.K_pos
  rw [sumL_ite, sumL_ite, sumF_ite]
  have hsh := group_shift (K := K) ee (fun i => weight K ee i * (x i : ℚ))
    (by intro i; simp only [weight_add hK hc.e_per, hc.x_per]) j
  rw [hsh, mul_sum, mul_sum, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl (fun i _ => ?_)
  by_cases h : resid K ee i = resid K ee j
  · simp only [h, ite_true]
    have hrow : (m : ℚ) * x i + c = 2 ^ ee i * x (i + 1) := by exact_mod_cast hc.row i
    have hw := weight_mul_two_pow K ee hK i
    rw [h] at hw
    calc (m : ℚ) * (weight K ee i * x i) + c * weight K ee i
        = weight K ee i * ((m : ℚ) * x i + c) := by ring
      _ = weight K ee i * (2 ^ ee i * x (i + 1)) := by rw [hrow]
      _ = (weight K ee i * 2 ^ ee i) * x (i + 1) := by ring
      _ = _ := by rw [hw]; ring
  · simp [h]

theorem sumF_ge {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} (hc : IsCycle m c K ee x) (j : ℕ) :
    (2 : ℚ) ^ (1 - (((resid K ee j + redExp K ee) / redLen K ee : ℕ) : ℤ)) * sumF K ee (resid K ee j)
      ≤ sumF K ee (resid K ee (j + 1)) := by
  have hK := hc.K_pos
  rw [sumF_ite, sumF_ite]
  have hsh := group_shift (K := K) ee (fun i => weight K ee i)
    (by intro i; simp only [weight_add hK hc.e_per]) j
  rw [hsh, mul_sum]
  refine sum_le_sum (fun i _ => ?_)
  by_cases h : resid K ee i = resid K ee j
  · simp only [h, ite_true]
    rw [weight_succ K ee hK, h, mul_comm]
    refine mul_le_mul_of_nonneg_left ?_ (weight_pos K ee i).le
    refine zpow_le_zpow_right₀ (by norm_num) ?_
    have := hc.e_pos i
    omega
  · simp [h]

/-! Exponents and the grouped row -/

/-- The cumulative exponent `floor(j e / k) + v_(j e mod k)`, of which `b_j` is the
increment. -/
def Phi (K : ℕ) (ee : ℕ → ℕ) (v : ℕ → ℤ) (j : ℕ) : ℤ :=
  ((j * redExp K ee / redLen K ee : ℕ) : ℤ) + v (j * redExp K ee % redLen K ee)

theorem bExp_eq_Phi (K : ℕ) (ee : ℕ → ℕ) (v : ℕ → ℤ) (j : ℕ) :
    bExp K ee v j = Phi K ee v (j + 1) - Phi K ee v j := by
  unfold bExp Phi; ring

theorem Phi_add (K : ℕ) (ee : ℕ → ℕ) (v : ℕ → ℤ) (hK : 0 < K) (j : ℕ) :
    Phi K ee v (j + redLen K ee) = Phi K ee v j + (redExp K ee : ℤ) := by
  have hk := redLen_pos ee hK
  have h : (j + redLen K ee) * redExp K ee = j * redExp K ee + redLen K ee * redExp K ee := by ring
  unfold Phi
  rw [h, Nat.add_mul_div_left _ _ hk, Nat.add_mul_mod_self_left]
  push_cast
  ring

theorem bExp_add (K : ℕ) (ee : ℕ → ℕ) (v : ℕ → ℤ) (hK : 0 < K) (j : ℕ) :
    bExp K ee v (j + redLen K ee) = bExp K ee v j := by
  rw [bExp_eq_Phi, bExp_eq_Phi, show j + redLen K ee + 1 = (j + 1) + redLen K ee by ring,
    Phi_add K ee v hK, Phi_add K ee v hK]
  ring

theorem bExp_eq (K : ℕ) (ee : ℕ → ℕ) (v : ℕ → ℤ) (hK : 0 < K) (j : ℕ) :
    bExp K ee v j = (((resid K ee j + redExp K ee) / redLen K ee : ℕ) : ℤ)
      + v (resid K ee (j + 1)) - v (resid K ee j) := by
  unfold bExp
  have := floor_step K ee hK j
  rw [this]
  unfold resid
  push_cast
  ring

theorem sum_bExp (K : ℕ) (ee : ℕ → ℕ) (v : ℕ → ℤ) (hK : 0 < K) :
    ∑ j ∈ range (redLen K ee), bExp K ee v j = (redExp K ee : ℤ) := by
  simp only [bExp_eq_Phi]
  rw [sum_range_sub (Phi K ee v) (redLen K ee)]
  have := Phi_add K ee v hK 0
  rw [zero_add] at this
  rw [this]; ring


theorem resid_lt (K : ℕ) (ee : ℕ → ℕ) (hK : 0 < K) (j : ℕ) : resid K ee j < redLen K ee :=
  Nat.mod_lt _ (redLen_pos ee hK)

theorem sumF_resid {K : ℕ} {ee : ℕ → ℕ} {A : ℕ} {v : ℕ → ℤ} (hK : 0 < K)
    (hA : CommonOddPart K ee A v) (j : ℕ) :
    sumF K ee (resid K ee j) = (A : ℚ) * (2 : ℚ) ^ v (resid K ee j) :=
  hA.2.2 _ (resid_lt K ee hK j)

theorem bExp_ge {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} {A : ℕ} {v : ℕ → ℤ} (hc : IsCycle m c K ee x)
    (hA : CommonOddPart K ee A v) (j : ℕ) : 1 ≤ bExp K ee v j := by
  have hK := hc.K_pos
  have h := sumF_ge hc j
  rw [sumF_resid hK hA, sumF_resid hK hA] at h
  have hApos : (0 : ℚ) < A := by exact_mod_cast hA.1
  rw [bExp_eq K ee v hK]
  have h2 : (2 : ℚ) ^ (1 - (((resid K ee j + redExp K ee) / redLen K ee : ℕ) : ℤ) + v (resid K ee j))
      ≤ (2 : ℚ) ^ v (resid K ee (j + 1)) := by
    rw [zpow_add₀ (by norm_num)]
    have : (A : ℚ) * ((2 : ℚ) ^ (1 - (((resid K ee j + redExp K ee) / redLen K ee : ℕ) : ℤ))
        * (2 : ℚ) ^ v (resid K ee j)) ≤ (A : ℚ) * (2 : ℚ) ^ v (resid K ee (j + 1)) := by
      calc _ = (2 : ℚ) ^ (1 - (((resid K ee j + redExp K ee) / redLen K ee : ℕ) : ℤ))
              * ((A : ℚ) * (2 : ℚ) ^ v (resid K ee j)) := by ring
        _ ≤ _ := h
    exact le_of_mul_le_mul_left this hApos
  have h3 := (zpow_le_zpow_iff_right₀ (show (1 : ℚ) < 2 by norm_num)).mp h2
  omega

theorem y_row {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} {A : ℕ} {v : ℕ → ℤ} (hc : IsCycle m c K ee x)
    (hA : CommonOddPart K ee A v) (j : ℕ) :
    (m : ℚ) * yVal K ee x j + c = (2 : ℚ) ^ bExp K ee v j * yVal K ee x (j + 1) := by
  have hK := hc.K_pos
  have hrow := row_sum hc j
  have hApos : (0 : ℚ) < A := by exact_mod_cast hA.1
  have e1 := sumF_resid hK hA j
  have e2 := sumF_resid hK hA (j + 1)
  have hF1 : sumF K ee (resid K ee j) ≠ 0 := by rw [e1]; positivity
  have hF2 : sumF K ee (resid K ee (j + 1)) ≠ 0 := by rw [e2]; positivity
  unfold yVal
  change (m : ℚ) * (sumL K ee x (resid K ee j) / sumF K ee (resid K ee j)) + c =
    (2 : ℚ) ^ bExp K ee v j * (sumL K ee x (resid K ee (j + 1)) / sumF K ee (resid K ee (j + 1)))
  rw [bExp_eq K ee v hK, e2, zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num), zpow_natCast]
  rw [e1] at hF1 hrow ⊢
  have : (m : ℚ) * sumL K ee x (resid K ee j) = (2 : ℚ) ^ ((resid K ee j + redExp K ee) / redLen K ee)
      * sumL K ee x (resid K ee (j + 1)) - c * ((A : ℚ) * (2 : ℚ) ^ v (resid K ee j)) := by
    linarith
  have h2a : (2 : ℚ) ^ v (resid K ee j) ≠ 0 := by positivity
  have h2b : (2 : ℚ) ^ v (resid K ee (j + 1)) ≠ 0 := by positivity
  field_simp
  linarith

theorem y_bounds {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} {A : ℕ} {v : ℕ → ℤ} (hc : IsCycle m c K ee x)
    (hA : CommonOddPart K ee A v) (j : ℕ) :
    (∃ i < K, (x i : ℚ) ≤ yVal K ee x j) ∧ (∃ i < K, yVal K ee x j ≤ (x i : ℚ)) := by
  have hK := hc.K_pos
  have hApos : (0 : ℚ) < A := by exact_mod_cast hA.1
  have hFpos : 0 < sumF K ee (resid K ee j) := by
    rw [sumF_resid hK hA]; positivity
  have hne : (range K).Nonempty := nonempty_range_iff.mpr hK.ne'
  obtain ⟨i0, hi0, hmin⟩ := exists_min_image (range K) x hne
  obtain ⟨i1, hi1, hmax⟩ := exists_max_image (range K) x hne
  unfold yVal
  change (∃ i < K, (x i : ℚ) ≤ sumL K ee x (resid K ee j) / sumF K ee (resid K ee j)) ∧
    ∃ i < K, sumL K ee x (resid K ee j) / sumF K ee (resid K ee j) ≤ (x i : ℚ)
  rw [sumL_ite]
  refine ⟨⟨i0, mem_range.mp hi0, ?_⟩, ⟨i1, mem_range.mp hi1, ?_⟩⟩
  · rw [le_div_iff₀ hFpos, sumF_ite, mul_sum]
    refine sum_le_sum (fun i hi => ?_)
    split_ifs
    · have : (x i0 : ℚ) ≤ x i := by exact_mod_cast hmin i hi
      nlinarith [weight_pos K ee i]
    · simp
  · rw [div_le_iff₀ hFpos, sumF_ite, mul_sum]
    refine sum_le_sum (fun i hi => ?_)
    split_ifs
    · have : (x i : ℚ) ≤ x i1 := by exact_mod_cast hmax i hi
      nlinarith [weight_pos K ee i]
    · simp

/-! Dyadic rationals -/

/-- `z` is a dyadic rational: `z 2^s` is an integer for some `s`. -/
def Dy (z : ℚ) : Prop := ∃ (s : ℕ) (n : ℤ), z * (2 : ℚ) ^ s = n

theorem Dy_int (n : ℤ) : Dy (n : ℚ) := ⟨0, n, by simp⟩

theorem Dy_zero : Dy 0 := ⟨0, 0, by simp⟩

theorem Dy_add {a b : ℚ} (ha : Dy a) (hb : Dy b) : Dy (a + b) := by
  obtain ⟨s, n, hn⟩ := ha
  obtain ⟨t, p, hp⟩ := hb
  refine ⟨s + t, n * 2 ^ t + p * 2 ^ s, ?_⟩
  push_cast
  rw [← hn, ← hp]
  ring

theorem Dy_mul {a b : ℚ} (ha : Dy a) (hb : Dy b) : Dy (a * b) := by
  obtain ⟨s, n, hn⟩ := ha
  obtain ⟨t, p, hp⟩ := hb
  refine ⟨s + t, n * p, ?_⟩
  push_cast
  rw [← hn, ← hp]
  ring

theorem Dy_zpow_two (t : ℤ) : Dy ((2 : ℚ) ^ t) := by
  rcases le_or_gt 0 t with h | h
  · obtain ⟨n, rfl⟩ := Int.eq_ofNat_of_zero_le h
    exact ⟨0, 2 ^ n, by rw [zpow_natCast]; simp⟩
  · obtain ⟨n, rfl⟩ : ∃ n : ℕ, t = -(n : ℤ) := ⟨(-t).toNat, by omega⟩
    refine ⟨n, 1, ?_⟩
    rw [zpow_neg, zpow_natCast]
    simp

theorem Dy_sum {ι : Type} (s : Finset ι) (f : ι → ℚ) (h : ∀ i ∈ s, Dy (f i)) :
    Dy (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using Dy_zero
  | insert a s ha ih =>
    rw [sum_insert ha]
    exact Dy_add (h a (mem_insert_self a s)) (ih (fun i hi => h i (mem_insert_of_mem hi)))

theorem int_of_dyadic {y : ℚ} {A D : ℤ} (hcop : IsCoprime A D) (hD : Odd D)
    (h1 : Dy ((A : ℚ) * y)) (h2 : ∃ N : ℤ, (D : ℚ) * y = N) : ∃ n : ℤ, y = n := by
  obtain ⟨s, n, hn⟩ := h1
  obtain ⟨N, hN⟩ := h2
  obtain ⟨u, t, hut⟩ := hcop
  have hut' : (u : ℚ) * A + t * D = 1 := by exact_mod_cast hut
  have hM : y * (2 : ℚ) ^ s = ((u * n + t * N * 2 ^ s : ℤ) : ℚ) := by
    push_cast
    rw [← hn, ← hN]
    calc y * 2 ^ s = ((u : ℚ) * A + t * D) * y * 2 ^ s := by rw [hut']; ring
      _ = _ := by ring
  have hDM : D * (u * n + t * N * 2 ^ s) = N * 2 ^ s := by
    have : ((D * (u * n + t * N * 2 ^ s) : ℤ) : ℚ) = ((N * 2 ^ s : ℤ) : ℚ) := by
      push_cast at hM ⊢
      rw [← hM, ← hN]
      ring
    exact_mod_cast this
  have hc2 : IsCoprime ((2 : ℤ) ^ s) D := by
    refine IsCoprime.pow_left ?_
    rw [Int.isCoprime_iff_gcd_eq_one]
    obtain ⟨d, hd⟩ := hD
    rw [hd]
    simp [Int.gcd]
  have hdvd : (2 : ℤ) ^ s ∣ u * n + t * N * 2 ^ s := by
    have : (2 : ℤ) ^ s ∣ D * (u * n + t * N * 2 ^ s) := by
      rw [hDM]; exact dvd_mul_left _ _
    exact hc2.dvd_of_dvd_mul_left this
  obtain ⟨w, hw⟩ := hdvd
  refine ⟨w, ?_⟩
  have : y * (2 : ℚ) ^ s = (w : ℚ) * 2 ^ s := by
    rw [hM, hw]; push_cast; ring
  exact mul_right_cancel₀ (by positivity) this

/-! Integrality of the grouped values -/

theorem yVal_add (K : ℕ) (ee x : ℕ → ℕ) (j : ℕ) :
    yVal K ee x (j + redLen K ee) = yVal K ee x j := by
  have := resid_add (K := K) ee
  unfold yVal
  have h : (j + redLen K ee) * redExp K ee % redLen K ee = j * redExp K ee % redLen K ee := by
    rw [add_mul, Nat.add_mod, Nat.mul_mod_right, add_zero, Nat.mod_mod]
  rw [h]

theorem y_dyadic {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} {A : ℕ} {v : ℕ → ℤ} (hc : IsCycle m c K ee x)
    (hA : CommonOddPart K ee A v) (j : ℕ) : Dy ((A : ℚ) * yVal K ee x j) := by
  have hK := hc.K_pos
  have hApos : (0 : ℚ) < A := by exact_mod_cast hA.1
  have e1 := sumF_resid hK hA j
  have h : (A : ℚ) * yVal K ee x j = sumL K ee x (resid K ee j) * (2 : ℚ) ^ (-v (resid K ee j)) := by
    unfold yVal
    change (A : ℚ) * (sumL K ee x (resid K ee j) / sumF K ee (resid K ee j)) = _
    rw [e1, zpow_neg]
    have : (2 : ℚ) ^ v (resid K ee j) ≠ 0 := by positivity
    field_simp
  rw [h]
  refine Dy_mul ?_ (Dy_zpow_two _)
  rw [sumL_ite]
  refine Dy_sum _ _ (fun i _ => ?_)
  split_ifs
  · have := Dy_mul (Dy_zpow_two (-height K ee i)) (Dy_int (x i : ℤ))
    simpa [weight] using this
  · exact Dy_zero

theorem Phi_le {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} {A : ℕ} {v : ℕ → ℤ} (hc : IsCycle m c K ee x)
    (hA : CommonOddPart K ee A v) (j t : ℕ) : Phi K ee v j ≤ Phi K ee v (j + t) := by
  induction t with
  | zero => simp
  | succ t ih =>
    have h1 := bExp_ge hc hA (j + t)
    rw [bExp_eq_Phi] at h1
    rw [show j + (t + 1) = j + t + 1 by ring]
    omega

theorem compose {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} {A : ℕ} {v : ℕ → ℤ} (hc : IsCycle m c K ee x)
    (hA : CommonOddPart K ee A v) (j t : ℕ) :
    ∃ M : ℤ, (2 : ℚ) ^ (Phi K ee v (j + t) - Phi K ee v j) * yVal K ee x (j + t)
      = (m : ℚ) ^ t * yVal K ee x j + c * M := by
  induction t with
  | zero => exact ⟨0, by simp⟩
  | succ t ih =>
    obtain ⟨M, hM⟩ := ih
    have hle := Phi_le hc hA j t
    obtain ⟨Bn, hB⟩ : ∃ Bn : ℕ, Phi K ee v (j + t) - Phi K ee v j = Bn :=
      ⟨(Phi K ee v (j + t) - Phi K ee v j).toNat, by omega⟩
    rw [hB, zpow_natCast] at hM
    refine ⟨m * M + 2 ^ Bn, ?_⟩
    have hr := y_row hc hA (j + t)
    rw [show j + (t + 1) = j + t + 1 by ring]
    have e : Phi K ee v (j + t + 1) - Phi K ee v j
        = bExp K ee v (j + t) + (Bn : ℤ) := by
      rw [bExp_eq_Phi]; omega
    rw [e, zpow_add₀ (by norm_num), zpow_natCast]
    push_cast
    calc (2 : ℚ) ^ bExp K ee v (j + t) * (2 : ℚ) ^ Bn * yVal K ee x (j + t + 1)
        = (2 : ℚ) ^ Bn * ((2 : ℚ) ^ bExp K ee v (j + t) * yVal K ee x (j + t + 1)) := by ring
      _ = (2 : ℚ) ^ Bn * ((m : ℚ) * yVal K ee x (j + t) + c) := by rw [← hr]
      _ = (m : ℚ) * ((2 : ℚ) ^ Bn * yVal K ee x (j + t)) + c * 2 ^ Bn := by ring
      _ = _ := by rw [hM]; ring

theorem redExp_pos {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} (hc : IsCycle m c K ee x) : 0 < redExp K ee := by
  have hK := hc.K_pos
  have hE : 0 < totalExp K ee := by
    unfold totalExp
    have hne : (range K).Nonempty := nonempty_range_iff.mpr hK.ne'
    exact sum_pos (fun i _ => hc.e_pos i) hne
  have h := E_eq (K := K) ee
  by_contra h0
  have : redExp K ee = 0 := by omega
  rw [this] at h
  omega

theorem y_int {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} {A : ℕ} {v : ℕ → ℤ} (hc : IsCycle m c K ee x)
    (hA : CommonOddPart K ee A v)
    (hcop : Int.gcd (A : ℤ) ((2 : ℤ) ^ redExp K ee - (m : ℤ) ^ redLen K ee) = 1) (j : ℕ) :
    ∃ n : ℤ, yVal K ee x j = n := by
  have hK := hc.K_pos
  obtain ⟨M, hM⟩ := compose hc hA j (redLen K ee)
  rw [yVal_add, Phi_add K ee v hK, add_sub_cancel_left, zpow_natCast] at hM
  have hq := redExp_pos hc
  have hDodd : Odd ((2 : ℤ) ^ redExp K ee - (m : ℤ) ^ redLen K ee) := by
    refine Even.sub_odd ?_ ?_
    · exact even_two.pow_of_ne_zero hq.ne'
    · exact ((Int.odd_coe_nat m).mpr hc.m_odd).pow
  refine int_of_dyadic (Int.isCoprime_iff_gcd_eq_one.mpr hcop) hDodd ?_ ⟨c * M, ?_⟩
  · have := y_dyadic hc hA j
    simpa using this
  · push_cast
    linarith

/-! The literal cycle -/

theorem step_eq {m : ℕ} {c a b : ℤ} {bn : ℕ} (hodd : Odd b) (h : (m : ℤ) * a + c = 2 ^ bn * b) :
    step m c a = b := by
  unfold step
  rw [h]
  have hodd' : Odd b.natAbs := Int.natAbs_odd.mpr hodd
  have hb : ¬ 2 ∣ b.natAbs := by
    rw [← even_iff_two_dvd]; exact Nat.not_even_iff_odd.mpr hodd'
  have hb0 : b.natAbs ≠ 0 := by rintro h0; rw [h0] at hodd'; exact absurd hodd' (by decide)
  have hv : padicValNat 2 ((2 : ℤ) ^ bn * b).natAbs = bn := by
    rw [Int.natAbs_mul, Int.natAbs_pow, show (2 : ℤ).natAbs = 2 from rfl,
      padicValNat.mul (by positivity) hb0, padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd hb]
    rfl
  rw [hv]
  exact Int.mul_ediv_cancel_left _ (by positivity)

theorem literal {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} {A : ℕ} {v : ℕ → ℤ} (hc : IsCycle m c K ee x)
    (hA : CommonOddPart K ee A v)
    (hcop : Int.gcd (A : ℤ) ((2 : ℤ) ^ redExp K ee - (m : ℤ) ^ redLen K ee) = 1) :
    ∃ z : ℕ → ℕ, (∀ j, (z j : ℚ) = yVal K ee x j) ∧
      (∀ j, 0 < z j ∧ Odd (z j) ∧ step m c (z j) = (z (j + 1) : ℤ)) ∧
      (∀ j, z (j + redLen K ee) = z j) ∧
      (∀ j, (m : ℤ) * z j + c = 2 ^ (bExp K ee v j).toNat * z (j + 1)) ∧
      (∀ j, ∃ i < K, (x i : ℚ) ≤ z j) := by
  choose n hn using y_int hc hA hcop
  have hge : ∀ j, ∃ i < K, (x i : ℚ) ≤ yVal K ee x j := fun j => (y_bounds hc hA j).1
  have hn1 : ∀ j, 1 ≤ n j := by
    intro j
    obtain ⟨i, _, hi⟩ := hge j
    have h1 : (1 : ℚ) ≤ x i := by exact_mod_cast hc.x_pos i
    rw [hn j] at hi
    have : (1 : ℚ) ≤ n j := le_trans h1 hi
    exact_mod_cast this
  have hz : ∀ j, (((n j).toNat : ℕ) : ℚ) = yVal K ee x j := by
    intro j
    rw [hn j]
    have : (((n j).toNat : ℕ) : ℤ) = n j := Int.toNat_of_nonneg (by have := hn1 j; omega)
    exact_mod_cast this
  have hrow : ∀ j, (m : ℤ) * ((n j).toNat : ℤ) + c =
      2 ^ (bExp K ee v j).toNat * ((n (j + 1)).toNat : ℤ) := by
    intro j
    have hr := y_row hc hA j
    have hb := bExp_ge hc hA j
    have e : (2 : ℚ) ^ bExp K ee v j = (2 : ℚ) ^ (bExp K ee v j).toNat := by
      rw [← zpow_natCast, Int.toNat_of_nonneg (by omega)]
    rw [e, ← hz j, ← hz (j + 1)] at hr
    exact_mod_cast hr
  have hodd : ∀ j, Odd ((n j).toNat) := by
    intro j
    have hb := bExp_ge hc hA j
    have h := hrow j
    have hev : Even ((2 : ℤ) ^ (bExp K ee v j).toNat * ((n (j + 1)).toNat : ℤ)) :=
      Int.even_mul.mpr (Or.inl (Int.even_pow.mpr ⟨even_two, by omega⟩))
    rw [← h, Int.even_add, Int.even_mul] at hev
    have hc' : ¬ Even c := Int.not_even_iff_odd.mpr hc.c_odd
    have : ¬ (Even (m : ℤ) ∨ Even ((n j).toNat : ℤ)) := fun hh => hc' (hev.mp hh)
    refine Nat.not_even_iff_odd.mp (fun h2 => this (Or.inr ?_))
    exact (Int.even_coe_nat _).mpr h2
  refine ⟨fun j => (n j).toNat, hz, ?_, ?_, hrow, ?_⟩
  · intro j
    refine ⟨by show 0 < (n j).toNat; have := hn1 j; omega, hodd j, ?_⟩
    exact step_eq ((Int.odd_coe_nat _).mpr (hodd (j + 1))) (hrow j)
  · intro j
    have : (((n (j + redLen K ee)).toNat : ℕ) : ℚ) = (((n j).toNat : ℕ) : ℚ) := by
      rw [hz, hz, yVal_add]
    exact_mod_cast this
  · intro j
    obtain ⟨i, hi, h⟩ := hge j
    exact ⟨i, hi, by rw [hz j]; exact h⟩

/-! The claim -/

theorem redLen_lt {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} (hc : IsCycle m c K ee x)
    (hg : 1 < Nat.gcd K (totalExp K ee)) : redLen K ee < K := by
  have h1 := K_eq (K := K) ee
  have h2 := redLen_pos ee hc.K_pos
  nlinarith

theorem periodic_mod {z : ℕ → ℕ} {k : ℕ} (hz : ∀ j, z (j + k) = z j) (n : ℕ) :
    z n = z (n % k) := by
  have h : ∀ t a, z (a + k * t) = z a := by
    intro t
    induction t with
    | zero => simp
    | succ t ih =>
      intro a
      rw [Nat.mul_succ, ← add_assoc, hz, ih]
  conv_lhs => rw [← Nat.mod_add_div n k]
  exact h _ _

theorem part_one {m : ℕ} {c : ℤ} {K : ℕ} {ee x : ℕ → ℕ} (hc : IsCycle m c K ee x)
    (hg : 1 < Nat.gcd K (totalExp K ee)) {A : ℕ} {v : ℕ → ℤ} (hA : CommonOddPart K ee A v) :
    (∀ j, 1 ≤ bExp K ee v j) ∧
      ∑ j ∈ range (redLen K ee), bExp K ee v j = (redExp K ee : ℤ) ∧
      (∀ j, (∃ i < K, (x i : ℚ) ≤ yVal K ee x j) ∧ (∃ i < K, yVal K ee x j ≤ (x i : ℚ))) ∧
      (∀ j, (m : ℚ) * yVal K ee x j + c = (2 : ℚ) ^ bExp K ee v j * yVal K ee x (j + 1)) ∧
      (Int.gcd (A : ℤ) ((2 : ℤ) ^ redExp K ee - (m : ℤ) ^ redLen K ee) = 1 →
        ∃ z : ℕ → ℕ, (∀ j, (z j : ℚ) = yVal K ee x j) ∧
          (∀ j, 0 < z j ∧ Odd (z j) ∧ step m c (z j) = (z (j + 1) : ℤ)) ∧
          (step m c)^[redLen K ee] (z 0) = (z 0 : ℤ) ∧
          (Set.range fun n => (step m c)^[n] (z 0)).ncard ≤ redLen K ee ∧
          redLen K ee < K ∧
          ∀ n, ∃ i < K, (x i : ℚ) ≤ (((step m c)^[n] (z 0) : ℤ) : ℚ)) := by
  have hK := hc.K_pos
  refine ⟨bExp_ge hc hA, sum_bExp K ee v hK, y_bounds hc hA, y_row hc hA, ?_⟩
  intro hcop
  obtain ⟨z, hz, hzs, hper, -, hzmin⟩ := literal hc hA hcop
  have hit : ∀ n, (step m c)^[n] (z 0) = (z n : ℤ) := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih => rw [Function.iterate_succ_apply', ih, (hzs n).2.2]
  have hk := redLen_pos ee hK
  refine ⟨z, hz, hzs, ?_, ?_, redLen_lt hc hg, ?_⟩
  · rw [hit]; simpa using hper 0
  · have hsub : (Set.range fun n => (step m c)^[n] (z 0)) ⊆
        ((range (redLen K ee)).image (fun j => (z j : ℤ)) : Set ℤ) := by
      rintro _ ⟨n, rfl⟩
      simp only [hit, coe_image, coe_range, Set.mem_image, Set.mem_Iio]
      exact ⟨n % redLen K ee, Nat.mod_lt _ hk, by rw [← periodic_mod hper n]⟩
    refine le_trans (Set.ncard_le_ncard hsub (Finset.finite_toSet _)) ?_
    rw [Set.ncard_coe_finset]
    exact card_image_le.trans (by simp)
  · intro n
    rw [hit]
    obtain ⟨i, hi, h⟩ := hzmin n
    exact ⟨i, hi, by simpa using h⟩

theorem part_two (K : ℕ) (ee x : ℕ → ℕ) (hc : IsCycle 3 1 K ee x) (h5 : ∀ i, 5 ≤ x i)
    (hmin : ∀ (K' : ℕ) (ee' x' : ℕ → ℕ), K' < K → IsCycle 3 1 K' ee' x' → ¬ ∀ i, 5 ≤ x' i) :
    ¬ (1 < Nat.gcd K (totalExp K ee) ∧ ∃ (A : ℕ) (v : ℕ → ℤ), CommonOddPart K ee A v ∧
      Int.gcd (A : ℤ) ((2 : ℤ) ^ redExp K ee - (3 : ℤ) ^ redLen K ee) = 1) := by
  rintro ⟨hg, A, v, hA, hcop⟩
  have hK := hc.K_pos
  obtain ⟨z, hz, hzs, hper, hrow, hzmin⟩ := literal hc hA hcop
  refine hmin (redLen K ee) (fun j => (bExp K ee v j).toNat) z (redLen_lt hc hg) ?_ ?_
  · refine ⟨le_refl _, ⟨1, rfl⟩, ⟨0, rfl⟩, redLen_pos ee hK, ?_, ?_, hper,
      fun j => (hzs j).1, fun j => (hzs j).2.1, hrow⟩
    · intro j
      have := bExp_ge hc hA j
      show 1 ≤ (bExp K ee v j).toNat
      omega
    · intro j
      show (bExp K ee v (j + redLen K ee)).toNat = (bExp K ee v j).toNat
      rw [bExp_add K ee v hK]
  · intro j
    obtain ⟨i, _, hi⟩ := hzmin j
    have h1 : x i ≤ z j := by exact_mod_cast hi
    have := h5 i
    omega

theorem claim : statement :=
  ⟨fun _ _ _ _ _ hc hg _ _ hA => part_one hc hg hA, part_two⟩

end Collatz.L8670
