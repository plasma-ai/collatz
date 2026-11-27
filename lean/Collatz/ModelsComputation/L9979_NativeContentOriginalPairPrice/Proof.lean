/-
Collatz/ModelsComputation/L9979_NativeContentOriginalPairPrice/Proof.lean --
proof of claim L9979.

Wiki claim: wiki/theory/models_computation/burst_compression/L9979_native_content_original_pair_price
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Integrality: column `k` of `3^N P_r(z)` and `3^N Q_r(z)` with
  `N = (2M+5)k + e_(M-k)` is an integer, because every term is
  `q^(kM + binom(j,2) + C_j) z^(j+k)` with `j <= M-k` and `e` is increasing
  (`eFun_mono`, `col_mem`, `colQ_mem`); the factor `3^(v3(r_k))` of `r_k`
  absorbs the part of the exponent beyond `E_r` (`scaled_mem`, `pairA_int`,
  `pairB_int`).
* Exact division: `origA` and `origB` are `3^(E - E_r)` times the integers of
  the pair by the definitions (`pair_division`).
* Two-adic precision: the coefficients of `Q_r F` beyond `M + n` are the terms
  `r_k q^(kM) a_(m-k) z^m`, whose norms are at most `2^(-W_r)` by the valuation
  of `r_k`, `q`, `a_j`, `z` and the monotonicity of the exponent in `m`
  (`norm_uTerm_le'`, `precisionW_le_term`), and `3^E_r` is a two-adic unit
  (`tail_bound'`).
* Height: `|R_k(q)| <= H q^(ord R_k)` (`abs_eval_le`), with the truncated sums
  of L9978 and `(243/115)^2 < 5` (`height_bound`).
-/
import Collatz.ModelsComputation.L9979_NativeContentOriginalPairPrice.Statement
import Collatz.ModelsComputation.L9978_GeneralOriginalRectangleConsumer.Proof

namespace Collatz.L9979

open Polynomial
open Collatz.L4471 (qBase zPoint prefixCount coeffA seriesF truncVal qBase_ne_zero)
open Collatz.L9978 (polyQ polyP kernelSet exponentE twoAdicF intRow origA origB supNorm
  intRange mem_intRange int_mem int_pow_term eval_polyP eval_polyQ uTerm wTerm uTerm_eq
  hasSum_uTerm eval_polyP_sum_ell norm_qBase norm_zPoint prefixCount_le truncVal_bounds geom_le
  coeffA_nonneg coeffA_le_one zPoint_nonneg norm_three_pow_le)

/-! ### Monotonicity of `e_j` and the defining inequalities -/

theorem prefixCount_mono (ε : ℕ → Bool) {a b : ℕ} (h : a ≤ b) : prefixCount ε a ≤ prefixCount ε b :=
  Finset.sum_le_sum_of_subset (Finset.range_subset_range.mpr h)

theorem eFun_mono (ε : ℕ → Bool) {a b : ℕ} (h : a ≤ b) : eFun ε a ≤ eFun ε b := by
  unfold eFun
  have h1 : a * (a - 1) ≤ b * (b - 1) := Nat.mul_le_mul h (Nat.sub_le_sub_right h 1)
  have h2 := prefixCount_mono ε h
  omega

theorem exponentEr_ge (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) (k : Fin (d + 1))
    (hk : r k ≠ 0) :
    (((2 * M + 5) * (k : ℕ) + eFun ε (M - k) : ℕ) : ℤ) - (padicValInt 3 (r k) : ℤ) ≤
      exponentEr ε M d r :=
  le_csSup (((Set.toFinite {k : Fin (d + 1) | r k ≠ 0}).image _).bddAbove) ⟨k, hk, rfl⟩

theorem precisionW_le_term (ε : ℕ → Bool) (n M d : ℕ) (r : Fin (d + 1) → ℤ) (k : Fin (d + 1))
    (hk : r k ≠ 0) :
    precisionW ε n M d r ≤ padicValInt 2 (r k) + 3 * M * (k : ℕ) +
      3 * Nat.choose (M + n + 1 - k) 2 + 3 * prefixCount ε (M + n + 1 - k) + 7 * (M + n + 1) :=
  Nat.sInf_le ⟨k, hk, rfl⟩

/-! ### Integrality -/

theorem col_term_mem (ε : ℕ → Bool) (M k m : ℕ) (hkM : k ≤ M) (hm : m ≤ M) :
    (3 : ℚ) ^ ((2 * M + 5) * k + eFun ε (M - k)) *
      (qBase ^ (k * M) * ((if k ≤ m then coeffA ε (m - k) else 0) * zPoint ^ m)) ∈ intRange := by
  by_cases hkm : k ≤ m
  · rw [ite_eq_left hkm]
    obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le' hkm
    rw [Nat.add_sub_cancel, coeffA]
    have hej : eFun ε j ≤ eFun ε (M - k) := eFun_mono ε (by omega)
    have hev : 2 * (j * (j - 1) / 2) = j * (j - 1) :=
      Nat.two_mul_div_two_of_even (Nat.even_mul_pred_self j)
    obtain ⟨t, ht⟩ := int_pow_term (k * M + (j * (j - 1) / 2 + prefixCount ε j)) (j + k)
      ((2 * M + 5) * k + eFun ε (M - k)) (by
        have hej' : j * (j - 1) + 2 * prefixCount ε j + 5 * j ≤ eFun ε (M - k) := hej
        have hk2 : (2 * M + 5) * k = 2 * (k * M) + 5 * k := by ring
        generalize k * M = w at *
        generalize eFun ε (M - k) = F at *
        omega)
    exact mem_intRange.mpr ⟨t, by rw [← ht]; ring⟩
  · rw [ite_eq_right hkm]; simp

theorem col_mem (ε : ℕ → Bool) (M k : ℕ) (hkM : k ≤ M) :
    (3 : ℚ) ^ ((2 * M + 5) * k + eFun ε (M - k)) * (qBase ^ (k * M) * truncVal ε (M + 1) k) ∈
      intRange := by
  simp only [Collatz.L4471.truncVal, Finset.mul_sum]
  exact intRange.sum_mem fun m hm =>
    col_term_mem ε M k m hkM (by have := Finset.mem_range.mp hm; omega)

theorem colQ_mem (ε : ℕ → Bool) (M k : ℕ) :
    (3 : ℚ) ^ ((2 * M + 5) * k + eFun ε (M - k)) * (qBase ^ (k * M) * zPoint ^ k) ∈
      intRange := by
  obtain ⟨t, ht⟩ := int_pow_term (k * M) k ((2 * M + 5) * k + eFun ε (M - k)) (by nlinarith)
  exact mem_intRange.mpr ⟨t, ht.symm⟩

theorem scaled_mem (x : ℚ) (c : ℤ) (v N : ℕ) (E : ℤ) (hE : (N : ℤ) - v ≤ E)
    (hc : (3 : ℤ) ^ v ∣ c) (hx : (3 : ℚ) ^ N * x ∈ intRange) :
    (3 : ℚ) ^ E * ((c : ℚ) * x) ∈ intRange := by
  obtain ⟨u, rfl⟩ := hc
  obtain ⟨s, hs⟩ : ∃ s : ℕ, E = (s : ℤ) + N - v := ⟨(E - N + v).toNat, by omega⟩
  obtain ⟨y, hy⟩ := mem_intRange.mp hx
  refine mem_intRange.mpr ⟨3 ^ s * u * y, ?_⟩
  have h3 : (3 : ℚ) ≠ 0 := by norm_num
  rw [hs, zpow_sub₀ h3, zpow_add₀ h3, zpow_natCast, zpow_natCast, zpow_natCast]
  push_cast
  rw [hy]
  field_simp

theorem pairA_int (ε : ℕ → Bool) (M d : ℕ) (hdM : d ≤ M) (r : Fin (d + 1) → ℤ) :
    ∃ a : ℤ, (a : ℚ) = pairA ε M d r := by
  rw [← mem_intRange, pairA, eval_polyP, Finset.mul_sum]
  refine intRange.sum_mem fun k _ => ?_
  by_cases hk : r k = 0
  · simp [intRow, hk]
  · have := scaled_mem (qBase ^ ((k : ℕ) * M) * truncVal ε (M + 1) k) (r k)
      (padicValInt 3 (r k)) ((2 * M + 5) * (k : ℕ) + eFun ε (M - k)) (exponentEr ε M d r)
      (exponentEr_ge ε M d r k hk) (by simpa using padicValInt_dvd (p := 3) (r k))
      (col_mem ε M k (by omega))
    simpa [intRow] using this

theorem pairB_int (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) :
    ∃ b : ℤ, (b : ℚ) = pairB ε M d r := by
  rw [← mem_intRange, pairB, eval_polyQ, Finset.mul_sum]
  refine intRange.sum_mem fun k _ => ?_
  by_cases hk : r k = 0
  · simp [intRow, hk]
  · have := scaled_mem (qBase ^ ((k : ℕ) * M) * zPoint ^ (k : ℕ)) (r k)
      (padicValInt 3 (r k)) ((2 * M + 5) * (k : ℕ) + eFun ε (M - k)) (exponentEr ε M d r)
      (exponentEr_ge ε M d r k hk) (by simpa using padicValInt_dvd (p := 3) (r k))
      (colQ_mem ε M k)
    simpa [intRow] using this

theorem pair_division (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) :
    origA ε M d r = (3 : ℚ) ^ ((exponentE M d : ℤ) - exponentEr ε M d r) * pairA ε M d r ∧
      origB M d r = (3 : ℚ) ^ ((exponentE M d : ℤ) - exponentEr ε M d r) * pairB ε M d r := by
  have h3 : (3 : ℚ) ≠ 0 := by norm_num
  have key : (3 : ℚ) ^ (exponentE M d : ℕ) =
      (3 : ℚ) ^ ((exponentE M d : ℤ) - exponentEr ε M d r) * (3 : ℚ) ^ exponentEr ε M d r := by
    rw [← zpow_add₀ h3, sub_add_cancel, zpow_natCast]
  constructor
  · rw [origA, pairA, ← mul_assoc, ← key]
  · rw [origB, pairB, ← mul_assoc, ← key]

/-! ### Two-adic precision -/

theorem norm_int_two (c : ℤ) (hc : c ≠ 0) :
    ‖((c : ℤ) : ℚ_[2])‖ = (1 / 2 : ℝ) ^ padicValInt 2 c := by
  have h : ((c : ℤ) : ℚ_[2]) = ((c : ℚ) : ℚ_[2]) := by push_cast; rfl
  rw [h, Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero (by exact_mod_cast hc),
    padicValRat.of_int]
  norm_num [zpow_neg]
  simp [one_div, inv_pow]

theorem norm_term_le' (ε : ℕ → Bool) (M k m : ℕ) :
    ‖((qBase ^ (k * M) * (coeffA ε (m - k) * zPoint ^ m) : ℚ) : ℚ_[2])‖ ≤
      (1 / 2 : ℝ) ^ (3 * (k * M) + 3 * ((m - k) * (m - k - 1) / 2 + prefixCount ε (m - k)) +
        7 * m) := by
  rw [coeffA]
  push_cast
  rw [norm_mul, norm_mul, norm_pow, norm_pow, norm_pow, norm_qBase, norm_zPoint]
  have h8 : (1 / 8 : ℝ) = (1 / 2) ^ 3 := by norm_num
  have h128 : (1 / 128 : ℝ) = (1 / 2) ^ 7 := by norm_num
  rw [h8, h128, ← pow_mul, ← pow_mul, ← pow_mul]
  refine le_of_eq ?_
  rw [← pow_add, ← pow_add, add_assoc, mul_add 3]

theorem norm_uTerm_le' (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) (m B : ℕ)
    (h : ∀ k : Fin (d + 1), r k ≠ 0 → (k : ℕ) ≤ m →
      B ≤ padicValInt 2 (r k) + 3 * (k * M) +
        3 * ((m - k) * (m - k - 1) / 2 + prefixCount ε (m - k)) + 7 * m) :
    ‖uTerm ε M d r m‖ ≤ (1 / 2 : ℝ) ^ B := by
  rw [uTerm_eq]
  refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (by positivity) fun k _ => ?_
  rw [wTerm, norm_mul]
  by_cases hr : r k = 0
  · simp [hr]
  by_cases hkm : (k : ℕ) ≤ m
  · simp only [ite_eq_left hkm]
    rw [norm_int_two _ hr]
    calc (1 / 2 : ℝ) ^ padicValInt 2 (r k) * _ ≤ (1 / 2 : ℝ) ^ padicValInt 2 (r k) *
          (1 / 2 : ℝ) ^ (3 * ((k : ℕ) * M) +
            3 * ((m - k) * (m - k - 1) / 2 + prefixCount ε (m - k)) + 7 * m) :=
          mul_le_mul_of_nonneg_left (norm_term_le' ε M k m) (by positivity)
      _ = (1 / 2 : ℝ) ^ (padicValInt 2 (r k) + 3 * ((k : ℕ) * M) +
            3 * ((m - k) * (m - k - 1) / 2 + prefixCount ε (m - k)) + 7 * m) := by
          rw [← pow_add]; congr 1; ring
      _ ≤ _ := pow_le_pow_of_le_one (by norm_num) (by norm_num) (h k hr hkm)
  · simp only [ite_eq_right hkm]
    simp

theorem norm_three : ‖((3 : ℚ_[2]))‖ = 1 := by
  have h : ((3 : ℚ_[2])) = (((3 : ℚ)) : ℚ_[2]) := by push_cast; rfl
  have h3 : padicValRat 2 (3 : ℚ) = 0 := by
    have h3 : (3 : ℚ) = ((3 : ℕ) : ℚ) := by norm_num
    rw [h3, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by decide)]; rfl
  rw [h, Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero (by norm_num), h3]
  simp

theorem norm_three_zpow (E : ℤ) : ‖(((3 : ℚ) ^ E : ℚ) : ℚ_[2])‖ = 1 := by
  have h : (((3 : ℚ) ^ E : ℚ) : ℚ_[2]) = (3 : ℚ_[2]) ^ E := by push_cast; rfl
  rw [h, norm_zpow, norm_three, one_zpow]

theorem tail_bound' (ε : ℕ → Bool) (n M d : ℕ) (hn : 1 ≤ n) (hdM : d ≤ M)
    (r : Fin (d + 1) → ℤ) (hr : intRow r ∈ kernelSet ε n M d) :
    ‖((pairB ε M d r : ℚ) : ℚ_[2]) * twoAdicF ε - ((pairA ε M d r : ℚ) : ℚ_[2])‖ ≤
      ((2 : ℝ) ^ precisionW ε n M d r)⁻¹ := by
  have hsum := hasSum_uTerm ε M d r
  have hsplit := hsum.summable.sum_add_tsum_nat_add (M + n + 1)
  rw [hsum.tsum_eq] at hsplit
  have hP : (((polyP ε M d (intRow r)).eval zPoint : ℚ) : ℚ_[2]) =
      ∑ i ∈ Finset.range (M + n + 1), uTerm ε M d r i := by
    rw [eval_polyP_sum_ell ε n M d r hr]
    simp only [uTerm]
    push_cast
    rfl
  have hdiff : (((polyQ M d (intRow r)).eval zPoint : ℚ) : ℚ_[2]) * twoAdicF ε -
      (((polyP ε M d (intRow r)).eval zPoint : ℚ) : ℚ_[2]) =
      ∑' i, uTerm ε M d r (i + (M + n + 1)) := by
    rw [hP, ← hsplit]; ring
  have htail : ‖∑' i, uTerm ε M d r (i + (M + n + 1))‖ ≤
      (1 / 2 : ℝ) ^ precisionW ε n M d r := by
    refine IsUltrametricDist.norm_tsum_le_of_forall_le fun i => ?_
    refine norm_uTerm_le' ε M d r _ _ fun k hk hkm => ?_
    refine (precisionW_le_term ε n M d r k hk).trans ?_
    have hkM : (k : ℕ) ≤ M := by have := k.isLt; omega
    have hch : Nat.choose (M + n + 1 - k) 2 = (M + n + 1 - k) * (M + n + 1 - k - 1) / 2 :=
      Nat.choose_two_right _
    have hc1 : (M + n + 1 - k) * (M + n + 1 - k - 1) / 2 ≤
        (i + (M + n + 1) - k) * (i + (M + n + 1) - k - 1) / 2 :=
      Nat.div_le_div_right (Nat.mul_le_mul (by omega) (by omega))
    have hc2 := prefixCount_mono ε (show M + n + 1 - k ≤ i + (M + n + 1) - k by omega)
    have hc3 : 3 * M * (k : ℕ) = 3 * ((k : ℕ) * M) := by ring
    omega
  have hAB : ((pairB ε M d r : ℚ) : ℚ_[2]) * twoAdicF ε - ((pairA ε M d r : ℚ) : ℚ_[2]) =
      (((3 : ℚ) ^ exponentEr ε M d r : ℚ) : ℚ_[2]) *
        ((((polyQ M d (intRow r)).eval zPoint : ℚ) : ℚ_[2]) * twoAdicF ε -
          (((polyP ε M d (intRow r)).eval zPoint : ℚ) : ℚ_[2])) := by
    simp only [pairA, pairB]
    push_cast
    ring
  rw [hAB, hdiff, norm_mul, norm_three_zpow, one_mul, one_div, inv_pow] at *
  exact htail

/-! ### Height -/

theorem abs_eval_le (R : ℤ[X]) :
    |R.eval₂ (Int.castRingHom ℚ) qBase| ≤ (normL1 R : ℚ) * qBase ^ R.natTrailingDegree := by
  have hq0 : 0 ≤ qBase := by norm_num [qBase]
  have hq1 : qBase ≤ 1 := by norm_num [qBase]
  rw [Polynomial.eval₂_eq_sum, Polynomial.sum_def, normL1]
  push_cast
  rw [Finset.sum_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i hi => ?_)
  rw [abs_mul, abs_of_nonneg (pow_nonneg hq0 _)]
  have hc : (R.coeff i) ≠ 0 := Polynomial.mem_support_iff.mp hi
  refine mul_le_mul (by simp) ?_ (pow_nonneg hq0 _) (Nat.cast_nonneg _)
  exact pow_le_pow_of_le_one hq0 hq1 (Polynomial.natTrailingDegree_le_of_ne_zero hc)

theorem abs_sum_le (M d : ℕ) (R : Fin (d + 1) → ℤ[X]) (r : Fin (d + 1) → ℤ)
    (hrow : ∀ k, (r k : ℚ) = 9 ^ rowDeg R * (R k).eval₂ (Int.castRingHom ℚ) qBase)
    (T : Fin (d + 1) → ℚ) (hT0 : ∀ k, 0 ≤ T k) (hT : ∀ k, T k ≤ zPoint ^ (k : ℕ) * (243 / 115)) :
    |∑ k : Fin (d + 1), intRow r k * (qBase ^ ((k : ℕ) * M) * T k)| ≤
      5 * (9 : ℚ) ^ rowDeg R * (maxL1 R : ℚ) * qBase ^ orderM M d R := by
  have hq0 : 0 ≤ qBase := by norm_num [qBase]
  have hq1 : qBase ≤ 1 := by norm_num [qBase]
  set G : ℚ := (9 : ℚ) ^ rowDeg R * (maxL1 R : ℚ) * qBase ^ orderM M d R with hG
  have hG0 : 0 ≤ G := by positivity
  calc |∑ k : Fin (d + 1), intRow r k * (qBase ^ ((k : ℕ) * M) * T k)|
      ≤ ∑ k : Fin (d + 1), |intRow r k * (qBase ^ ((k : ℕ) * M) * T k)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ k : Fin (d + 1), G * (zPoint ^ (k : ℕ) * (243 / 115)) := by
        refine Finset.sum_le_sum fun k _ => ?_
        by_cases hRk : R k = 0
        · have : r k = 0 := by
            have := hrow k
            rw [hRk] at this
            simpa using this
          simp only [intRow, this, Int.cast_zero, zero_mul, abs_zero]
          exact mul_nonneg hG0 (mul_nonneg (pow_nonneg zPoint_nonneg _) (by norm_num))
        · have hm : orderM M d R ≤ (R k).natTrailingDegree + M * (k : ℕ) :=
            Nat.sInf_le ⟨k, hRk, rfl⟩
          have hHk : normL1 (R k) ≤ maxL1 R := Finset.le_sup (f := fun k => normL1 (R k))
            (Finset.mem_univ k)
          have h1 : |intRow r k| ≤ (9 : ℚ) ^ rowDeg R * ((maxL1 R : ℚ) *
              qBase ^ (R k).natTrailingDegree) := by
            simp only [intRow]
            rw [hrow k, abs_mul, abs_of_nonneg (by positivity)]
            refine mul_le_mul_of_nonneg_left ((abs_eval_le (R k)).trans ?_) (by positivity)
            exact mul_le_mul_of_nonneg_right (by exact_mod_cast hHk) (pow_nonneg hq0 _)
          have hqm : qBase ^ ((R k).natTrailingDegree + M * (k : ℕ)) ≤ qBase ^ orderM M d R :=
            pow_le_pow_of_le_one hq0 hq1 hm
          rw [abs_mul, abs_of_nonneg (mul_nonneg (pow_nonneg hq0 _) (hT0 k))]
          have h2 : qBase ^ ((k : ℕ) * M) * T k ≤ qBase ^ ((k : ℕ) * M) *
              (zPoint ^ (k : ℕ) * (243 / 115)) :=
            mul_le_mul_of_nonneg_left (hT k) (pow_nonneg hq0 _)
          calc |intRow r k| * (qBase ^ ((k : ℕ) * M) * T k)
              ≤ ((9 : ℚ) ^ rowDeg R * ((maxL1 R : ℚ) * qBase ^ (R k).natTrailingDegree)) *
                (qBase ^ ((k : ℕ) * M) * (zPoint ^ (k : ℕ) * (243 / 115))) :=
                mul_le_mul h1 h2 (mul_nonneg (pow_nonneg hq0 _) (hT0 k)) (by positivity)
            _ = (9 : ℚ) ^ rowDeg R * (maxL1 R : ℚ) *
                qBase ^ ((R k).natTrailingDegree + M * (k : ℕ)) *
                (zPoint ^ (k : ℕ) * (243 / 115)) := by
                rw [pow_add]; ring
            _ ≤ G * (zPoint ^ (k : ℕ) * (243 / 115)) := by
                refine mul_le_mul_of_nonneg_right ?_ (by have := zPoint_nonneg; positivity)
                rw [hG]
                exact mul_le_mul_of_nonneg_left hqm (by positivity)
    _ = G * (243 / 115) * ∑ k ∈ Finset.range (d + 1), zPoint ^ k := by
        rw [Fin.sum_univ_eq_sum_range (fun k => G * (zPoint ^ k * (243 / 115))) (d + 1),
          Finset.mul_sum]
        exact Finset.sum_congr rfl fun k _ => by ring
    _ ≤ G * (243 / 115) * (243 / 115) :=
        mul_le_mul_of_nonneg_left (geom_le _) (by positivity)
    _ ≤ 5 * (9 : ℚ) ^ rowDeg R * (maxL1 R : ℚ) * qBase ^ orderM M d R := by
        rw [hG]; nlinarith [show (0 : ℚ) ≤ (9 : ℚ) ^ rowDeg R * (maxL1 R : ℚ) * qBase ^ orderM M d R
          from hG0]

theorem height_bound (ε : ℕ → Bool) (M d : ℕ) (r : Fin (d + 1) → ℤ) (R : Fin (d + 1) → ℤ[X])
    (hrow : ∀ k, (r k : ℚ) = 9 ^ rowDeg R * (R k).eval₂ (Int.castRingHom ℚ) qBase) :
    max |pairA ε M d r| |pairB ε M d r| ≤
      5 * (maxL1 R : ℚ) * (3 : ℚ) ^ (exponentEr ε M d r + 2 * (rowDeg R : ℤ)) *
        qBase ^ orderM M d R := by
  have h3 : (3 : ℚ) ^ (exponentEr ε M d r + 2 * (rowDeg R : ℤ)) =
      (3 : ℚ) ^ exponentEr ε M d r * (9 : ℚ) ^ rowDeg R := by
    rw [zpow_add₀ (by norm_num), zpow_mul, zpow_ofNat]
    norm_num
  have h30 : (0 : ℚ) ≤ (3 : ℚ) ^ exponentEr ε M d r := by positivity
  rw [h3]
  refine max_le ?_ ?_
  · rw [pairA, abs_mul, abs_of_nonneg h30, eval_polyP]
    have := abs_sum_le M d R r hrow (fun k => truncVal ε (M + 1) k)
      (fun k => (truncVal_bounds ε k (M + 1)).1) (fun k => (truncVal_bounds ε k (M + 1)).2)
    calc (3 : ℚ) ^ exponentEr ε M d r * |∑ k : Fin (d + 1), intRow r k *
          (qBase ^ ((k : ℕ) * M) * truncVal ε (M + 1) k)|
        ≤ (3 : ℚ) ^ exponentEr ε M d r * (5 * (9 : ℚ) ^ rowDeg R * (maxL1 R : ℚ) *
          qBase ^ orderM M d R) := mul_le_mul_of_nonneg_left this h30
      _ = _ := by ring
  · rw [pairB, abs_mul, abs_of_nonneg h30, eval_polyQ]
    have := abs_sum_le M d R r hrow (fun k => zPoint ^ (k : ℕ)) (fun k => pow_nonneg zPoint_nonneg _)
      (fun k => le_mul_of_one_le_right (pow_nonneg zPoint_nonneg _) (by norm_num))
    calc (3 : ℚ) ^ exponentEr ε M d r * |∑ k : Fin (d + 1), intRow r k *
          (qBase ^ ((k : ℕ) * M) * zPoint ^ (k : ℕ))|
        ≤ (3 : ℚ) ^ exponentEr ε M d r * (5 * (9 : ℚ) ^ rowDeg R * (maxL1 R : ℚ) *
          qBase ^ orderM M d R) := mul_le_mul_of_nonneg_left this h30
      _ = _ := by ring

theorem claim : statement := by
  intro ε n M d hn hd hM r _hr0 hr
  refine ⟨?_, tail_bound' ε n M d hn hM r hr, fun R hrow => height_bound ε M d r R hrow⟩
  obtain ⟨a, ha⟩ := pairA_int ε M d hM r
  obtain ⟨b, hb⟩ := pairB_int ε M d r
  have hdiv := pair_division ε M d r
  exact ⟨a, b, ha, hb, by rw [← ha] at hdiv; exact hdiv.1, by rw [← hb] at hdiv; exact hdiv.2⟩

end Collatz.L9979
