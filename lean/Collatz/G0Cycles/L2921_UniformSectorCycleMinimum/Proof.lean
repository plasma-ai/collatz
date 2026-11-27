/-
Collatz/G0Cycles/L2921_UniformSectorCycleMinimum/Proof.lean -- proof of
claim L2921.

Wiki claim: wiki/theory/g0_cycles/L2921_uniform_sector_cycle_minimum (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The infinite range `n ≥ 2^65536`: L2919's bound
  `Lambda > (37/42) e^(-12288) n^(-14/3)` and
  `2^(-18433) < (37/42) e^(-12288)`, from `log 2 > 2/3` (`const_lt`,
  `huge_range`).
* The finite range, without coprimality: with `A = 3n + 2c` and
  `K = 2n + c < 5n/2 < (5/2) 2^65536`, `Lambda = A log 2 - K log 3` is
  `log 2 |K log_2 3 - A|`. L2920's certified digit list of `log_2 3`
  (`Collatz.L2920.cf_data`), whose last denominator exceeds
  `(5/2) 2^327680`, brackets `q_j ≤ K < q_(j+1)` with a unimodular pair
  on opposite sides of `log_2 3` (`pair_facts`). Either
  `2 K |K log_2 3 - A| ≥ 1`, or Legendre's criterion at the pair
  (`legendre_pair`) makes `A/K = p_j/q_j`, unreduced, and the successor
  digit `a ≤ 698813 < 2^32` (`q_succ_le`) gives
  `|K log_2 3 - A| > 1 / ((a + 2) K)`; so `Lambda > log 2 / (698815 K)`
  (`finite_gap`).
* The sector bound: `log 2 / (698815 K) > 2^(-35) / n ≥
  2^(-18433) n^(-14/3)` for `n ≥ 1` (`small_target`, `sector_bound`).
* The cycle minimum: a cycle through `1` is the fixed cycle (`all_one`),
  and every odd start from `3` through `31` descends below itself
  (L2920's `desc_check`), so `m ≥ 33` (`min_ge`). The product of the
  `K` literal rows `prod (3 x_i + 1) = 2^A prod x_i` (`prod_eq`) gives
  `3^K < 2^A`, `33^K 2^A ≤ 100^K` and `m^K 2^A ≤ (3m+1)^K` (`totals`),
  hence `3/2 < A/K < 8/5` (`slopes`) and
  `0 < Lambda < K / (3m)` (`lambda_pos`, `lambda_lt`). The coordinates
  `n = 2K - A`, `c = 2A - 3K` satisfy `n ≥ 1`, `0 < c < n/2` and
  `n < K`, so the sector bound gives
  `2^(-18433) K^(-14/3) < K / (3m)` (`rearrange`, `cycle_minimum`).
-/
import Collatz.G0Cycles.L2921_UniformSectorCycleMinimum.Statement
import Collatz.G0Cycles.L2919_ExplicitOneSidedLogBound.Proof
import Collatz.G0Cycles.L2920_DyadicPrvCycleExclusion.Proof

namespace Collatz.L2921

/-! ### The infinite range -/

theorem log_two_gt : (2 / 3 : ℝ) < Real.log 2 := by
  have := Real.log_two_gt_d9
  linarith

/-- `2^(-18433) < (37/42) e^(-12288)`. -/
theorem const_lt : (2 : ℝ) ^ (-(18433 : ℝ)) < 37 / 42 * Real.exp (-12288) := by
  have hl := log_two_gt
  have h1 : (2 : ℝ) ^ (-(18433 : ℝ)) = Real.exp (-(18432 : ℝ) * Real.log 2) / 2 := by
    rw [Real.rpow_def_of_pos (by norm_num),
      show Real.log 2 * -(18433 : ℝ) = -(18432 : ℝ) * Real.log 2 - Real.log 2 by ring,
      Real.exp_sub, Real.exp_log (by norm_num)]
  have h2 : Real.exp (-(18432 : ℝ) * Real.log 2) < Real.exp (-12288) :=
    Real.exp_lt_exp.mpr (by linarith)
  have h3 : 0 < Real.exp (-(18432 : ℝ) * Real.log 2) := Real.exp_pos _
  rw [h1]
  linarith

/-- The range `n ≥ 2^65536`, from L2919. -/
theorem huge_range (n c : ℤ) (hn : (2 : ℤ) ^ 65536 ≤ n) (hc : 0 < c)
    (hcn : (c : ℝ) < (n : ℝ) / 2) (hΛ : 0 < Collatz.L2919.linForm n c) :
    (2 : ℝ) ^ (-(18433 : ℝ)) * (n : ℝ) ^ (-(14 / 3 : ℝ)) < Collatz.L2919.linForm n c := by
  have h := Collatz.L2919.claim n c hn hc hcn hΛ
  have hn0 : (0 : ℝ) < n := by
    have : (0 : ℤ) < n := lt_of_lt_of_le (by positivity) hn
    exact_mod_cast this
  have hp : 0 < (n : ℝ) ^ (-(14 / 3 : ℝ)) := Real.rpow_pos_of_pos hn0 _
  calc (2 : ℝ) ^ (-(18433 : ℝ)) * (n : ℝ) ^ (-(14 / 3 : ℝ))
      < 37 / 42 * Real.exp (-12288) * (n : ℝ) ^ (-(14 / 3 : ℝ)) :=
        mul_lt_mul_of_pos_right const_lt hp
    _ < Collatz.L2919.linForm n c := h

/-! ### The finite range -/

/-- Legendre's criterion at a bracketing pair: if `(p, q)` and `(p', q')`
form a unimodular pair whose ratios lie on opposite sides of `v`, and
`q ≤ K < q'`, then `2 K |K v - A| < 1` forces `A/K = p/q`. -/
theorem legendre_pair {v : ℝ} {A K p q p' q' : ℤ} (hq : 0 ≤ q) (hqK : q ≤ K)
    (hKq : K < q') (hdet : p * q' - p' * q = 1 ∨ p * q' - p' * q = -1)
    (hside : ((q : ℝ) * v - p) * ((q' : ℝ) * v - p') < 0)
    (happ : 2 * (K : ℝ) * |(K : ℝ) * v - A| < 1) : A * q = p * K := by
  by_contra hne
  obtain ⟨d, hd, hd2⟩ : ∃ d : ℤ, p * q' - p' * q = d ∧ d * d = 1 := by
    rcases hdet with h | h <;> exact ⟨_, h, by norm_num⟩
  set u := d * (A * q' - p' * K) with hu
  set w := d * (p * K - A * q) with hw
  have hA : u * p + w * p' = A := by
    have : u * p + w * p' = d * d * A := by rw [hu, hw, ← hd]; ring
    rw [this, hd2, one_mul]
  have hK : u * q + w * q' = K := by
    have : u * q + w * q' = d * d * K := by rw [hu, hw, ← hd]; ring
    rw [this, hd2, one_mul]
  have hw0 : w ≠ 0 := by
    intro h0
    rw [hw] at h0
    rcases mul_eq_zero.mp h0 with h | h
    · rw [h] at hd2
      norm_num at hd2
    · exact hne (by linarith)
  have hu0 : u ≠ 0 := by
    intro h0
    rw [h0, zero_mul, zero_add] at hK
    rcases lt_or_gt_of_ne hw0 with h | h
    · nlinarith
    · nlinarith
  have huw : u * w < 0 := by
    rcases lt_or_gt_of_ne hu0 with h1 | h1 <;> rcases lt_or_gt_of_ne hw0 with h2 | h2
    · nlinarith
    · nlinarith
    · nlinarith
    · nlinarith
  have hKr : ((K : ℝ) * v - A) = (u : ℝ) * (q * v - p) + w * (q' * v - p') := by
    have e1 : ((A : ℤ) : ℝ) = ((u * p + w * p' : ℤ) : ℝ) := by rw [hA]
    have e2 : ((K : ℤ) : ℝ) = ((u * q + w * q' : ℤ) : ℝ) := by rw [hK]
    rw [e1, e2]
    push_cast
    ring
  have huw' : ((u : ℝ) * w) < 0 := by exact_mod_cast huw
  have hge : |(q : ℝ) * v - p| ≤ |(K : ℝ) * v - A| := by
    rw [hKr]
    set δ := (q : ℝ) * v - p
    set δ' := (q' : ℝ) * v - p'
    have hprod : 0 < ((u : ℝ) * δ) * (w * δ') := by
      have : ((u : ℝ) * δ) * (w * δ') = (u * w) * (δ * δ') := by ring
      rw [this]
      exact mul_pos_of_neg_of_neg huw' hside
    have h1 : |(u : ℝ) * δ| ≤ |(u : ℝ) * δ + w * δ'| := by
      rcases le_or_gt 0 ((u : ℝ) * δ) with h | h
      · have h' : 0 < (w : ℝ) * δ' := by
          rcases lt_or_eq_of_le h with h | h
          · exact pos_of_mul_pos_right hprod h.le
          · rw [← h, zero_mul] at hprod
            exact absurd hprod (lt_irrefl 0)
        rw [abs_of_nonneg h, abs_of_pos (by linarith)]
        linarith
      · have h' : (w : ℝ) * δ' < 0 := by
          by_contra hc
          push Not at hc
          nlinarith
        rw [abs_of_neg h, abs_of_neg (by linarith)]
        linarith
    have h2 : |δ| ≤ |(u : ℝ) * δ| := by
      have hu1 : (1 : ℝ) ≤ |(u : ℝ)| := by
        have : (1 : ℤ) ≤ |u| := Int.one_le_abs hu0
        exact_mod_cast this
      rw [abs_mul]
      nlinarith [abs_nonneg δ]
    linarith
  have hid : ((p * K - A * q : ℤ) : ℝ) =
      (q : ℝ) * ((K : ℝ) * v - A) - K * ((q : ℝ) * v - p) := by
    push_cast
    ring
  have hqr : (0 : ℝ) ≤ q := by exact_mod_cast hq
  have hqKr : (q : ℝ) ≤ K := by exact_mod_cast hqK
  have hbound : |((p * K - A * q : ℤ) : ℝ)| < 1 := by
    rw [hid]
    calc |(q : ℝ) * ((K : ℝ) * v - A) - K * ((q : ℝ) * v - p)|
        ≤ |(q : ℝ) * ((K : ℝ) * v - A)| + |(K : ℝ) * ((q : ℝ) * v - p)| := abs_sub _ _
      _ = q * |(K : ℝ) * v - A| + K * |(q : ℝ) * v - p| := by
          rw [abs_mul, abs_mul, abs_of_nonneg hqr, abs_of_nonneg (hqr.trans hqKr)]
      _ ≤ K * |(K : ℝ) * v - A| + K * |(K : ℝ) * v - A| := by
          apply add_le_add
          · exact mul_le_mul_of_nonneg_right hqKr (abs_nonneg _)
          · exact mul_le_mul_of_nonneg_left hge (hqr.trans hqKr)
      _ = 2 * K * |(K : ℝ) * v - A| := by ring
      _ < 1 := happ
  have h2 : p * K - A * q = 0 := by
    have : |p * K - A * q| < 1 := by
      have : ((|p * K - A * q| : ℤ) : ℝ) < 1 := by push_cast; exact_mod_cast hbound
      exact_mod_cast this
    exact Int.abs_lt_one_iff.mp this
  exact hne (by linarith)

set_option exponentiation.threshold 400000 in
open Collatz.L2920 in
/-- The range `K < (5/2) 2^65536`: the digit list of L2920 brackets `K`
between consecutive convergent denominators `q_j ≤ K < q_(j+1)`; either
Legendre's criterion fails and `2 K |K log_2 3 - A| ≥ 1`, or `A/K` is the
convergent `p_j/q_j` and its successor digit `a ≤ 698813` gives
`|K log_2 3 - A| > 1 / ((a + 2) K)`. -/
theorem finite_gap {A K : ℕ} (hK1 : 1 ≤ K) (hK : 2 * K < 5 * 2 ^ 65536)
    (hΛ0 : 0 < (A : ℝ) * Real.log 2 - K * Real.log 3) :
    Real.log 2 / (698815 * K) < (A : ℝ) * Real.log 2 - K * Real.log 3 := by
  obtain ⟨as, xx, hx, hv, hlen, hpos, hle, _, _, hCap⟩ := cf_data
  have hdpos : ∀ d ∈ 1 :: as, 1 ≤ d := by
    intro d hd
    rcases List.mem_cons.mp hd with h | h
    · omega
    · exact hpos d h
  -- `K < cap < q_T`
  have hKcap : K < qd (1 :: as) 191334 := by
    have hc : capN = 5 * 2 ^ 327679 := rfl
    have hp : (2 : ℕ) ^ 65536 ≤ 2 ^ 327679 := Nat.pow_le_pow_right (by norm_num) (by norm_num)
    rw [hc] at hCap
    generalize (2 : ℕ) ^ 327679 = P at hCap hp
    generalize (2 : ℕ) ^ 65536 = R at hK hp
    omega
  clear hCap
  -- the bracketing convergents `q_j ≤ K < q_(j+1)`
  set ds := 1 :: as with hds
  have hdl : ds.length = 191335 := by simp [hds, hlen]
  have hq0 : qd ds 0 ≤ K := by
    have : qd ds 0 = 1 := by simp [hds, qd, foldMat, stepM]
    omega
  set j := Nat.findGreatest (fun j => qd ds j ≤ K) 191334 with hjdef
  have hjK : qd ds j ≤ K :=
    Nat.findGreatest_spec (P := fun j => qd ds j ≤ K) (Nat.zero_le _) hq0
  have hj1 : j < 191334 := by
    have := Nat.findGreatest_le (P := fun j => qd ds j ≤ K) 191334
    rcases Nat.lt_or_ge j 191334 with h | h
    · exact h
    · have : j = 191334 := by omega
      rw [this] at hjK
      omega
  have hKj : K < qd ds (j + 1) := by
    have := Nat.findGreatest_is_greatest (P := fun j => qd ds j ≤ K) (Nat.lt_succ_self j)
      (by omega)
    simp only [not_le] at this
    exact this
  clear_value j
  -- the prefix cylinder of length `j + 2`
  set M := foldMat (1, 0, 0, 1) (ds.take (j + 2)) with hM
  have hMe := take_succ_foldMat ds j (by omega)
  have hM4 : M.2.2.2 = qd ds j := by rw [hM, hMe]; rfl
  have hM3 : M.2.2.1 = qd ds (j + 1) := rfl
  have htpos : ∀ d ∈ ds.take (j + 2), 1 ≤ d := fun d hd => hdpos d (List.mem_of_mem_take hd)
  have hdrpos : ∀ d ∈ ds.drop (j + 2), 1 ≤ d := fun d hd => hdpos d (List.mem_of_mem_drop hd)
  set y := evalCF (ds.drop (j + 2)) xx with hy
  have hy1 : 1 < y := evalCF_gt_one _ hdrpos xx hx
  have hvM : Real.logb 2 3 = mob M y := by
    rw [hv, ← List.take_append_drop (j + 2) ds, evalCF_append, ← hy]
    exact evalCF_eq_mob _ htpos y hy1
  obtain ⟨_, _, hdet⟩ := foldMat_facts _ htpos
  -- the successor digit gives `q_(j+1) ≤ 698814 q_j`
  have hle' : ∀ d ∈ ds, d ≤ 698813 := by
    intro d hd
    rcases List.mem_cons.mp hd with h | h
    · omega
    · exact hle d h
  have hq' := q_succ_le ds hdpos hle' j (by rw [hdl]; exact Nat.succ_lt_succ hj1)
  have hQ1 : 1 ≤ M.2.2.2 := by
    rw [hM4]
    have h0 : qd ds 0 = 1 := by simp [hds, qd, foldMat, stepM]
    have := qd_mono ds hdpos 0 j (Nat.zero_le _) (by rw [hdl]; omega)
    omega
  obtain ⟨hside, hgap⟩ := pair_facts M.1 M.2.1 M.2.2.1 M.2.2.2 _ y hy1 hQ1 hvM hdet
  -- `Lambda = log 2 |K log_2 3 - A|`
  have hl0 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hval : (A : ℝ) * Real.log 2 - K * Real.log 3 =
      Real.log 2 * |(K : ℝ) * Real.logb 2 3 - A| := by
    have e : (K : ℝ) * Real.logb 2 3 - A =
        -(((A : ℝ) * Real.log 2 - K * Real.log 3) / Real.log 2) := by
      rw [logb_eq]; field_simp; ring
    rw [e, abs_neg, abs_div, abs_of_pos hΛ0, abs_of_pos hl0]
    field_simp
  rw [hval]
  have hKr : (1 : ℝ) ≤ K := by exact_mod_cast hK1
  suffices h : 1 < 698815 * K * |(K : ℝ) * Real.logb 2 3 - A| by
    rw [div_lt_iff₀ (by positivity)]
    nlinarith [mul_lt_mul_of_pos_left h hl0]
  by_cases happ : 2 * (K : ℝ) * |(K : ℝ) * Real.logb 2 3 - A| < 1
  · -- Legendre's criterion: `A/K` is the convergent `p_j/q_j`
    have hdetZ : (M.2.1 : ℤ) * M.2.2.1 - M.1 * M.2.2.2 = 1 ∨
        (M.2.1 : ℤ) * M.2.2.1 - M.1 * M.2.2.2 = -1 := by
      simp only [detM] at hdet
      rcases hdet with h | h
      · right; linarith
      · left; linarith
    have hlat := legendre_pair (v := Real.logb 2 3) (A := A) (K := K) (p := M.2.1)
      (q := M.2.2.2) (p' := M.1) (q' := M.2.2.1) (by positivity)
      (by rw [hM4]; exact_mod_cast hjK) (by rw [hM3]; exact_mod_cast hKj) hdetZ
      (by push_cast; exact hside) (by push_cast; exact happ)
    have hlatR : (A : ℝ) * M.2.2.2 = M.2.1 * K := by exact_mod_cast hlat
    set Q : ℝ := (M.2.2.2 : ℝ) with hQdef
    set g : ℝ := |Q * Real.logb 2 3 - M.2.1| with hg
    set X : ℝ := |(K : ℝ) * Real.logb 2 3 - A| with hX
    have hQr : (1 : ℝ) ≤ Q := by rw [hQdef]; exact_mod_cast hQ1
    have hQK : Q ≤ K := by rw [hQdef, hM4]; exact_mod_cast hjK
    have hQX : Q * X = K * g := by
      have e : Q * ((K : ℝ) * Real.logb 2 3 - A) = K * (Q * Real.logb 2 3 - M.2.1) := by
        linear_combination -hlatR
      have h := congrArg (fun t : ℝ => |t|) e
      simp only [abs_mul, abs_of_pos (by linarith : (0 : ℝ) < Q),
        abs_of_pos (by linarith : (0 : ℝ) < K)] at h
      rw [hX, hg]
      exact h
    have hq'r : ((M.2.2.1 : ℕ) : ℝ) ≤ 698814 * Q := by
      rw [hQdef, hM3, hM4]; exact_mod_cast hq'
    have hg1 : 1 < ((M.2.2.1 : ℝ) + Q) * g := by
      have hpos : (0 : ℝ) < (M.2.2.1 : ℝ) + Q := by positivity
      rw [div_lt_iff₀ hpos] at hgap
      linarith
    have hg0 : 0 ≤ g := abs_nonneg _
    have h1 : 1 < 698815 * Q * g := by nlinarith
    have h2 : Q * g ≤ K * X := by
      have : Q * (Q * g) ≤ Q * (K * X) := by
        have : Q * (K * X) = K * (K * g) := by rw [← hQX]; ring
        rw [this]
        have := mul_le_mul hQK hQK (by linarith) (by linarith)
        nlinarith
      exact le_of_mul_le_mul_left this (by linarith)
    nlinarith
  · push Not at happ
    nlinarith

/-! ### The sector bound -/

/-- `2^(-18433) n^(-14/3) ≤ 2^(-35) / n` for `n ≥ 1`. -/
theorem small_target {n : ℝ} (hn : 1 ≤ n) :
    (2 : ℝ) ^ (-(18433 : ℝ)) * n ^ (-(14 / 3 : ℝ)) ≤ 1 / (2 ^ 35 * n) := by
  have h1 : n ^ (-(14 / 3 : ℝ)) ≤ n ^ (-1 : ℝ) :=
    Real.rpow_le_rpow_of_exponent_le hn (by norm_num)
  have h2 : (2 : ℝ) ^ (-(18433 : ℝ)) ≤ (2 : ℝ) ^ (-(35 : ℝ)) :=
    Real.rpow_le_rpow_of_exponent_le (by norm_num) (by norm_num)
  have e1 : (2 : ℝ) ^ (-(35 : ℝ)) = 1 / 2 ^ 35 := by
    rw [Real.rpow_neg (by norm_num), show (35 : ℝ) = ((35 : ℕ) : ℝ) by norm_num,
      Real.rpow_natCast, one_div]
  rw [Real.rpow_neg_one] at h1
  have h3 := mul_le_mul h2 h1 (by positivity) (by positivity)
  rw [e1] at h3
  calc (2 : ℝ) ^ (-(18433 : ℝ)) * n ^ (-(14 / 3 : ℝ)) ≤ 1 / 2 ^ 35 * n⁻¹ := h3
    _ = 1 / (2 ^ 35 * n) := by field_simp

set_option exponentiation.threshold 400000 in
/-- The first assertion: `Lambda > 2^(-18433) n^(-14/3)` for every
`n ≥ 1` and `0 < c < n/2` with `Lambda > 0`. -/
theorem sector_bound : sectorBound := by
  intro n c hn hc hcn hΛ
  rcases le_or_gt ((2 : ℤ) ^ 65536) n with hbig | hsmall
  · exact huge_range n c hbig hc hcn hΛ
  lift n to ℕ using (by omega)
  lift c to ℕ using hc.le
  have hn1 : 1 ≤ n := by exact_mod_cast hn
  have hc0 : 0 < c := by exact_mod_cast hc
  have h2c : 2 * c < n := by
    push_cast at hcn
    have : ((2 * c : ℕ) : ℝ) < n := by push_cast; linarith
    exact_mod_cast this
  have hnR : n < 2 ^ 65536 := by exact_mod_cast hsmall
  rw [Collatz.L2920.linForm_eq] at hΛ ⊢
  have hK : 2 * (2 * n + c) < 5 * 2 ^ 65536 := by
    generalize (2 : ℕ) ^ 65536 = R at hnR
    omega
  have hgap := finite_gap (A := 3 * n + 2 * c) (K := 2 * n + c) (by omega) hK hΛ
  have hnr : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  rw [show ((n : ℤ) : ℝ) = (n : ℝ) from Int.cast_natCast n]
  refine lt_of_le_of_lt (small_target hnr) (lt_trans ?_ hgap)
  -- `1 / (2^35 n) < log 2 / (698815 K)`, with `K < 5n/2` and `log 2 > 2/3`
  have hl := log_two_gt
  have hKn : ((2 * n + c : ℕ) : ℝ) * 2 < 5 * n := by
    have : (2 * n + c) * 2 < 5 * n := by omega
    exact_mod_cast this
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_lt_mul_of_pos_right hl (by positivity : (0 : ℝ) < 2 ^ 35 * n)]

/-! ### The minimum of an ordinary positive cycle -/

section Cycle

variable {x : ℕ → ℕ} {K : ℕ}

theorem iterate_state (hC : Collatz.L2920.Cycle x K) (i : ℕ) :
    ∀ t, x (i + t) = syracuse^[t] (x i) := by
  intro t
  induction t with
  | zero => rfl
  | succ t ih => rw [← Nat.add_assoc, hC.step, ih, Function.iterate_succ_apply']

theorem syracuse_one : syracuse 1 = 1 := by
  have h := oddPart_two_pow_mul (k := 2) (w := 1) odd_one
  simpa [syracuse] using h

/-- A cycle through `1` is the odd fixed cycle. -/
theorem all_one (hC : Collatz.L2920.Cycle x K) {i : ℕ} (hi : x i = 1) (k : ℕ) : x k = 1 := by
  have hper : ∀ t, x (k + K * t) = x k := by
    intro t
    induction t with
    | zero => simp
    | succ t ih => rw [mul_add, mul_one, ← add_assoc, hC.periodic, ih]
  have hiK : i ≤ K * i := Nat.le_mul_of_pos_left i hC.period_pos
  have e := iterate_state hC i (k + K * i - i)
  rw [show i + (k + K * i - i) = k + K * i by omega, hper, hi,
    Function.iterate_fixed syracuse_one] at e
  exact e

/-- The minimum of a nontrivial cycle is at least `33`: every odd start
from `3` through `31` descends below itself (L2920's descent check). -/
theorem min_ge (hC : Collatz.L2920.Cycle x K) (hnt : ∃ i, x i ≠ 1) {m : ℕ}
    (hm : ∃ i, x i = m) (hmin : ∀ i, m ≤ x i) : 33 ≤ m := by
  obtain ⟨i, hi⟩ := hm
  by_contra hlt
  push Not at hlt
  have hodd : m % 2 = 1 := by rw [← hi]; exact Nat.odd_iff.mp (hC.odd i)
  have h1 : m ≠ 1 := by
    rintro rfl
    obtain ⟨k, hk⟩ := hnt
    exact hk (all_one hC hi k)
  obtain ⟨j, hj⟩ := Collatz.L2920.desc_spec 200 m m
    (Collatz.L2920.desc_check m (by omega) hodd (by omega))
  have h2 := hmin (i + (j + 1))
  rw [iterate_state hC i, hi] at h2
  omega

theorem step_eq (hC : Collatz.L2920.Cycle x K) (i : ℕ) :
    2 ^ padicValNat 2 (3 * x i + 1) * x (i + 1) = 3 * x i + 1 := by
  rw [hC.step]
  exact two_pow_padicValNat_mul_oddPart _

/-- The product of the `K` literal rows:
`prod (3 x_i + 1) = 2^A prod x_i`. -/
theorem prod_eq (hC : Collatz.L2920.Cycle x K) :
    ∏ i ∈ Finset.range K, (3 * x i + 1) =
      2 ^ (∑ i ∈ Finset.range K, padicValNat 2 (3 * x i + 1)) *
        ∏ i ∈ Finset.range K, x i := by
  have hshift : ∏ i ∈ Finset.range K, x (i + 1) = ∏ i ∈ Finset.range K, x i := by
    have h1 := Finset.prod_range_succ' x K
    have h2 := Finset.prod_range_succ x K
    have h3 : x K = x 0 := by simpa using hC.periodic 0
    have hx0 : 0 < x 0 := (hC.odd 0).pos
    rw [h2, h3] at h1
    exact (Nat.eq_of_mul_eq_mul_right hx0 h1).symm
  rw [← Finset.prod_pow_eq_pow_sum, ← hshift, ← Finset.prod_mul_distrib]
  exact Finset.prod_congr rfl fun i _ => (step_eq hC i).symm

theorem prod_const_mul (c : ℕ) (f : ℕ → ℕ) (K : ℕ) :
    ∏ i ∈ Finset.range K, (c * f i) = c ^ K * ∏ i ∈ Finset.range K, f i := by
  rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_range]

/-- The exact totals of a cycle whose states are at least `m ≥ 33`, with
`A` the valuation total: `3^K < 2^A`, `33^K 2^A ≤ 100^K` and
`m^K 2^A ≤ (3m+1)^K`. -/
theorem totals (hC : Collatz.L2920.Cycle x K) {m : ℕ} (hm33 : 33 ≤ m) (hmin : ∀ i, m ≤ x i) :
    3 ^ K < 2 ^ (∑ i ∈ Finset.range K, padicValNat 2 (3 * x i + 1)) ∧
      33 ^ K * 2 ^ (∑ i ∈ Finset.range K, padicValNat 2 (3 * x i + 1)) ≤ 100 ^ K ∧
      m ^ K * 2 ^ (∑ i ∈ Finset.range K, padicValNat 2 (3 * x i + 1)) ≤ (3 * m + 1) ^ K := by
  have hprod := prod_eq hC
  set A := ∑ i ∈ Finset.range K, padicValNat 2 (3 * x i + 1)
  set P := ∏ i ∈ Finset.range K, x i with hPdef
  have hpos : ∀ i, 0 < x i := fun i => (hC.odd i).pos
  have hP : 0 < P := Finset.prod_pos fun i _ => hpos i
  refine ⟨?_, ?_, ?_⟩
  · -- `prod 3 x_i < prod (3 x_i + 1)`
    have hlt : ∏ i ∈ Finset.range K, (3 * x i) < ∏ i ∈ Finset.range K, (3 * x i + 1) := by
      obtain ⟨K', hK'⟩ : ∃ K', K = K' + 1 := ⟨K - 1, by have := hC.period_pos; omega⟩
      rw [hK', Finset.prod_range_succ, Finset.prod_range_succ]
      have h1 : ∏ i ∈ Finset.range K', (3 * x i) ≤ ∏ i ∈ Finset.range K', (3 * x i + 1) :=
        Finset.prod_le_prod fun i _ => Nat.le_succ _
      have h2 : 0 < ∏ i ∈ Finset.range K', (3 * x i + 1) :=
        Finset.prod_pos fun i _ => Nat.succ_pos _
      have h3 := hpos K'
      nlinarith
    rw [prod_const_mul, hprod] at hlt
    exact Nat.lt_of_mul_lt_mul_right hlt
  · -- `33 (3 x + 1) ≤ 100 x` for `x ≥ 33`
    have hle : ∏ i ∈ Finset.range K, (33 * (3 * x i + 1)) ≤
        ∏ i ∈ Finset.range K, (100 * x i) :=
      Finset.prod_le_prod fun i _ => by have := hm33.trans (hmin i); omega
    rw [prod_const_mul, prod_const_mul, hprod, ← mul_assoc] at hle
    exact Nat.le_of_mul_le_mul_right hle hP
  · -- `m (3 x + 1) ≤ (3 m + 1) x` for `x ≥ m`
    have hle : ∏ i ∈ Finset.range K, (m * (3 * x i + 1)) ≤
        ∏ i ∈ Finset.range K, ((3 * m + 1) * x i) :=
      Finset.prod_le_prod fun i _ => by have := hmin i; nlinarith
    rw [prod_const_mul, prod_const_mul, hprod, ← mul_assoc] at hle
    exact Nat.le_of_mul_le_mul_right hle hP

end Cycle

/-- The strict slope bounds `3/2 < A/K < 8/5`, from `2^3 < 3^2` and
`100^5 < 2^8 33^5`. -/
theorem slopes {A K : ℕ} (hK : 0 < K) (h1 : 3 ^ K < 2 ^ A) (h2 : 33 ^ K * 2 ^ A ≤ 100 ^ K) :
    3 * K < 2 * A ∧ 5 * A < 8 * K := by
  constructor
  · have h : 2 ^ (3 * K) < 2 ^ (2 * A) := by
      calc 2 ^ (3 * K) = 8 ^ K := by rw [pow_mul]; norm_num
        _ < 9 ^ K := Nat.pow_lt_pow_left (by norm_num) hK.ne'
        _ = (3 ^ 2) ^ K := by norm_num
        _ = (3 ^ K) ^ 2 := by rw [← pow_mul, ← pow_mul, mul_comm]
        _ < (2 ^ A) ^ 2 := Nat.pow_lt_pow_left h1 (by norm_num)
        _ = 2 ^ (2 * A) := by ring
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp h
  · have h3 : (33 ^ 5) ^ K * 2 ^ (5 * A) ≤ (100 ^ 5) ^ K := by
      have := Nat.pow_le_pow_left h2 5
      calc (33 ^ 5) ^ K * 2 ^ (5 * A) = (33 ^ K * 2 ^ A) ^ 5 := by
            rw [mul_pow, ← pow_mul, ← pow_mul, ← pow_mul]; ring
        _ ≤ (100 ^ K) ^ 5 := this
        _ = (100 ^ 5) ^ K := by rw [← pow_mul, ← pow_mul, mul_comm]
    have h4 : (100 ^ 5) ^ K < (2 ^ 8 * 33 ^ 5) ^ K := Nat.pow_lt_pow_left (by norm_num) hK.ne'
    have h5 : (33 ^ 5) ^ K * 2 ^ (5 * A) < (33 ^ 5) ^ K * 2 ^ (8 * K) := by
      calc (33 ^ 5) ^ K * 2 ^ (5 * A) ≤ (100 ^ 5) ^ K := h3
        _ < (2 ^ 8 * 33 ^ 5) ^ K := h4
        _ = (33 ^ 5) ^ K * 2 ^ (8 * K) := by rw [mul_pow, ← pow_mul]; ring
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp (Nat.lt_of_mul_lt_mul_left h5)

/-- `Lambda = A log 2 - K log 3 > 0` from `3^K < 2^A`. -/
theorem lambda_pos {A K : ℕ} (h : 3 ^ K < 2 ^ A) :
    0 < (A : ℝ) * Real.log 2 - K * Real.log 3 := by
  have h' : ((3 ^ K : ℕ) : ℝ) < ((2 ^ A : ℕ) : ℝ) := by exact_mod_cast h
  push_cast at h'
  have := Real.log_lt_log (by positivity) h'
  rw [Real.log_pow, Real.log_pow] at this
  linarith

/-- `Lambda = sum log(1 + 1/(3 x_i)) < K / (3m)`, from
`m^K 2^A ≤ (3m+1)^K`. -/
theorem lambda_lt {A K m : ℕ} (hK : 0 < K) (hm : 0 < m) (h : m ^ K * 2 ^ A ≤ (3 * m + 1) ^ K) :
    (A : ℝ) * Real.log 2 - K * Real.log 3 < K / (3 * m) := by
  have h' : ((m ^ K * 2 ^ A : ℕ) : ℝ) ≤ (((3 * m + 1) ^ K : ℕ) : ℝ) := by exact_mod_cast h
  push_cast at h'
  have hmr : (0 : ℝ) < m := by exact_mod_cast hm
  have hKr : (0 : ℝ) < K := by exact_mod_cast hK
  have hl := Real.log_le_log (by positivity) h'
  rw [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow,
    Real.log_pow] at hl
  have hne : (3 * (m : ℝ) + 1) / (3 * m) ≠ 1 := by
    rw [Ne, div_eq_one_iff_eq (by positivity)]
    linarith
  have hq := Real.log_lt_sub_one_of_pos (by positivity) hne
  rw [Real.log_div (by positivity) (by positivity), Real.log_mul (by norm_num) hmr.ne'] at hq
  have e : (3 * (m : ℝ) + 1) / (3 * m) - 1 = 1 / (3 * m) := by
    field_simp
    ring
  rw [e] at hq
  have h3 : (K : ℝ) * (Real.log (3 * m + 1) - (Real.log 3 + Real.log m)) < K * (1 / (3 * m)) :=
    mul_lt_mul_of_pos_left hq hKr
  rw [mul_one_div] at h3
  nlinarith

/-- `2^(-18433) K^(-14/3) < K / (3m)` rearranges to
`m < (2^18433/3) K^(17/3)`. -/
theorem rearrange {m K : ℝ} (hm : 0 < m) (hK : 0 < K)
    (h : (2 : ℝ) ^ (-(18433 : ℝ)) * K ^ (-(14 / 3 : ℝ)) < K / (3 * m)) :
    m < (2 : ℝ) ^ (18433 : ℕ) / 3 * K ^ (17 / 3 : ℝ) := by
  have e1 : (2 : ℝ) ^ (-(18433 : ℝ)) = ((2 : ℝ) ^ (18433 : ℕ))⁻¹ := by
    rw [Real.rpow_neg (by norm_num), show (18433 : ℝ) = ((18433 : ℕ) : ℝ) by norm_num,
      Real.rpow_natCast]
  have e2 : K ^ (-(14 / 3 : ℝ)) = (K ^ (14 / 3 : ℝ))⁻¹ := Real.rpow_neg hK.le _
  have e3 : K ^ (17 / 3 : ℝ) = K * K ^ (14 / 3 : ℝ) := by
    rw [show (17 / 3 : ℝ) = 1 + 14 / 3 by norm_num, Real.rpow_add hK, Real.rpow_one]
  have hP : 0 < (2 : ℝ) ^ (18433 : ℕ) := by positivity
  have hQ : 0 < K ^ (14 / 3 : ℝ) := Real.rpow_pos_of_pos hK _
  rw [e1, e2, ← mul_inv, inv_eq_one_div, div_lt_div_iff₀ (by positivity) (by positivity)] at h
  rw [e3, div_mul_eq_mul_div, lt_div_iff₀ (by norm_num)]
  generalize (2 : ℝ) ^ (18433 : ℕ) = P at h hP ⊢
  nlinarith

/-- The second assertion: every nontrivial positive ordinary integer
cycle with `K` odd steps and minimum `m` has `m < (2^18433/3) K^(17/3)`. -/
theorem cycle_minimum : cycleMinimum := by
  intro x K hC hnt m hm hmin
  have hm33 := min_ge hC hnt hm hmin
  obtain ⟨t1, t2, t3⟩ := totals hC hm33 hmin
  generalize ∑ i ∈ Finset.range K, padicValNat 2 (3 * x i + 1) = A at t1 t2 t3
  have hK := hC.period_pos
  obtain ⟨s1, s2⟩ := slopes hK t1 t2
  have hΛ0 := lambda_pos t1
  have hΛ1 := lambda_lt hK (by omega) t3
  -- the integer coordinates `n = 2K - A`, `c = 2A - 3K`
  obtain ⟨n, hn⟩ : ∃ n, n + A = 2 * K := ⟨2 * K - A, by omega⟩
  obtain ⟨c, hc⟩ : ∃ c, c + 3 * K = 2 * A := ⟨2 * A - 3 * K, by omega⟩
  have hlin : Collatz.L2919.linForm n c = (A : ℝ) * Real.log 2 - K * Real.log 3 := by
    rw [Collatz.L2920.linForm_eq, show 3 * n + 2 * c = A by omega,
      show 2 * n + c = K by omega]
  have hcn : ((c : ℤ) : ℝ) < ((n : ℤ) : ℝ) / 2 := by
    have : ((2 * c : ℕ) : ℝ) < (n : ℝ) := by exact_mod_cast (show 2 * c < n by omega)
    push_cast at this ⊢
    linarith
  have hsec := sector_bound n c (by exact_mod_cast (show 1 ≤ n by omega))
    (by exact_mod_cast (show 0 < c by omega)) hcn (by rw [hlin]; exact hΛ0)
  rw [hlin, show ((n : ℤ) : ℝ) = (n : ℝ) from Int.cast_natCast n] at hsec
  -- `n < K` lowers `n^(-14/3)` to `K^(-14/3)`
  have hnr : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hnK : (n : ℝ) < K := by exact_mod_cast (show n < K by omega)
  have hpow : (K : ℝ) ^ (-(14 / 3 : ℝ)) < (n : ℝ) ^ (-(14 / 3 : ℝ)) :=
    Real.rpow_lt_rpow_of_neg hnr hnK (by norm_num)
  have h2 : (0 : ℝ) < (2 : ℝ) ^ (-(18433 : ℝ)) := Real.rpow_pos_of_pos (by norm_num) _
  have hfin : (2 : ℝ) ^ (-(18433 : ℝ)) * (K : ℝ) ^ (-(14 / 3 : ℝ)) < K / (3 * m) := by
    calc (2 : ℝ) ^ (-(18433 : ℝ)) * (K : ℝ) ^ (-(14 / 3 : ℝ))
        < (2 : ℝ) ^ (-(18433 : ℝ)) * (n : ℝ) ^ (-(14 / 3 : ℝ)) :=
          mul_lt_mul_of_pos_left hpow h2
      _ < (A : ℝ) * Real.log 2 - K * Real.log 3 := hsec
      _ < K / (3 * m) := hΛ1
  exact rearrange (by exact_mod_cast (show 0 < m by omega)) (by exact_mod_cast hK) hfin

theorem claim : statement :=
  ⟨sector_bound, cycle_minimum⟩

end Collatz.L2921
