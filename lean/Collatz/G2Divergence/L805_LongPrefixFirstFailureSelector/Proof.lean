/-
Collatz/G2Divergence/L805_LongPrefixFirstFailureSelector/Proof.lean -- proof
of claim L805.

Wiki claim: wiki/theory/g2_divergence/L805_long_prefix_first_failure_selector
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Divisibility by 2: factoring `G = (X - 1) H` turns the vanishing
  window of `G * F` into sums of the even differences `g_j`, so every
  `[GF]_k` with `k ≥ L + 1` is even; this makes the `d_i` the integers
  `zd i = [GF]_{N+i} / 2`, with `p ∤ zd 0`, and the Toeplitz matrix
  `Dmat` the image of an integer lower triangular matrix `Dz` of
  determinant `zd 0 ^ r`.
* The cross polynomial: `v = adj(Dz) h` is integral and
  `Dz v = zd 0 ^ r h`; with `V = ∑ v_j X^j` the polynomial
  `Qz = 2 zd 0 ^ r - X^s G V` has degree at most `2r`, the rows of
  `M_r Qz` are coefficients of `F * Qz` (`mr_row`), which vanish by the
  triangular solve, and `Qz.eval 1 = 2 zd 0 ^ r` since `G(1) = 0`.
* Height: under (A) or (B) the triangular recursion bounds
  `|zd 0| ^ i |v_i| ≤ |zd 0| ^ (r - 1) 16 ^ i` (`vbound`; (B) uses the
  closed form of `T` and `geomA`), hence `|v_i| ≤ 16 ^ (r - 1)` and
  every coefficient of `Qz` is at most `2 |zd 0| ^ r + W 16 ^ (r - 1)`
  (`abs_coeff_mul_le`), whose square is at most `2 ^ (9 r)`.
* Ranks: `M_r` times the integer matrix of the shifted columns
  `X^(s+j) G` is `2 Dz`, a unit over `F_p`, so `M_r` has rank `r` mod
  `p`; the all-ones row is independent of the row space because
  `Qz` is in the kernel of `M_r` with `Qz.eval 1` a unit mod `p`, so
  the appended matrix has rank `r + 1`.
* Linear complexity: the cofactor `H` gives a normalized recurrence of
  order `L` for the `g_j` through term `N - 2`, so `Lg (N - 2) ≤ L`; a
  recurrence of order below `N - 1 - L` on `g_2, ..., g_N` would force
  the discrepancy `[GF]_N` to vanish mod `p`, so
  `N - 1 - L ≤ Lg (N - 1)`; the level identity is a ceiling
  computation, and the conclusions are assembled at the end.
-/
import Collatz.G2Divergence.L805_LongPrefixFirstFailureSelector.Statement

open Polynomial Finset

namespace Collatz.L805

lemma F_coeff (a : ℕ → ℤ) (r n : ℕ) :
    (F a r).coeff n = if n ≤ 3 * r then a n else 0 := by
  simp only [F, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

lemma coeff_mul_range {S : Type*} [Semiring S] (P R : S[X]) (n : ℕ) :
    (P * R).coeff n = ∑ k ∈ range (n + 1), P.coeff k * R.coeff (n - k) := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => P.coeff i * R.coeff j)]

lemma coeff_mul_range' {S : Type*} [Semiring S] (P R : S[X]) (m n : ℕ)
    (hP : P.natDegree ≤ m) (hmn : m ≤ n) :
    (P * R).coeff n = ∑ k ∈ range (m + 1), P.coeff k * R.coeff (n - k) := by
  rw [coeff_mul_range]
  symm
  apply Finset.sum_subset
  · intro x hx; simp only [mem_range] at hx ⊢; omega
  · intro x hx hx'
    simp only [mem_range] at hx hx'
    rw [coeff_eq_zero_of_natDegree_lt (by omega), zero_mul]

lemma mr_row (a : ℕ → ℤ) (r : ℕ) (R : ℤ[X]) (hR : R.natDegree ≤ 2 * r) (i : ℕ) (hi : i < r) :
    ∑ k : Fin (2 * r + 1), a (2 * r + 1 + i - k) * R.coeff k = (F a r * R).coeff (2 * r + 1 + i) := by
  rw [mul_comm (F a r) R, coeff_mul_range' R (F a r) (2 * r) (2 * r + 1 + i) hR (by omega),
    Fin.sum_univ_eq_sum_range (fun k => a (2 * r + 1 + i - k) * R.coeff k)]
  apply sum_congr rfl
  intro k hk
  rw [mem_range] at hk
  rw [F_coeff, if_pos (by omega), mul_comm]

lemma abs_coeff_mul_le (G R : ℤ[X]) (B : ℤ) (hR : ∀ y, |R.coeff y| ≤ B) (m : ℕ) :
    |(G * R).coeff m| ≤ W G * B := by
  have hB : 0 ≤ B := le_trans (abs_nonneg _) (hR 0)
  rw [coeff_mul_range]
  calc |∑ k ∈ range (m + 1), G.coeff k * R.coeff (m - k)|
      ≤ ∑ k ∈ range (m + 1), |G.coeff k * R.coeff (m - k)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ k ∈ range (m + 1), |G.coeff k| * B := by
        apply sum_le_sum; intro k _; rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (hR _) (abs_nonneg _)
    _ = (∑ k ∈ range (m + 1), |G.coeff k|) * B := by rw [sum_mul]
    _ ≤ W G * B := by
        apply mul_le_mul_of_nonneg_right _ hB
        calc ∑ k ∈ range (m + 1), |G.coeff k|
            ≤ ∑ k ∈ range (m + 1 + (G.natDegree + 1)), |G.coeff k| :=
              sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega))
                (fun _ _ _ => abs_nonneg _)
          _ = W G := by
              unfold W; symm; apply sum_subset (range_subset_range.mpr (by omega))
              intro x hx hx'; simp only [mem_range] at hx hx'
              rw [coeff_eq_zero_of_natDegree_lt (by omega), abs_zero]

lemma vbound (r : ℕ) (hr : 1 ≤ r) (zd v b : ℕ → ℤ)
    (hrow : ∀ i, i < r → ∑ j ∈ range (i + 1), zd (i - j) * v j = zd 0 ^ r * b i)
    (hb : ∀ i, i < r → |b i| ≤ 1) (hδ : 0 < |zd 0|)
    (HB : ∀ i, i < r →
      |zd 0| ^ i + ∑ j ∈ range i, |zd (i - j)| * |zd 0| ^ (i - 1 - j) * 16 ^ j ≤ 16 ^ i) :
    ∀ i, i < r → |zd 0| ^ i * |v i| ≤ |zd 0| ^ (r - 1) * 16 ^ i := by
  intro i
  induction i using Nat.strong_induction_on with
  | _ i ih =>
  intro hi
  have e1 := hrow i hi
  rw [sum_range_succ, Nat.sub_self] at e1
  have habs : |zd 0| * |v i| ≤ |zd 0| ^ r + ∑ j ∈ range i, |zd (i - j)| * |v j| := by
    have h2 : zd 0 * v i = zd 0 ^ r * b i - ∑ j ∈ range i, zd (i - j) * v j := by linarith
    calc |zd 0| * |v i| = |zd 0 * v i| := (abs_mul _ _).symm
      _ = |zd 0 ^ r * b i - ∑ j ∈ range i, zd (i - j) * v j| := by rw [h2]
      _ ≤ |zd 0 ^ r * b i| + |∑ j ∈ range i, zd (i - j) * v j| := abs_sub _ _
      _ ≤ |zd 0| ^ r + ∑ j ∈ range i, |zd (i - j)| * |v j| := by
        apply add_le_add
        · rw [abs_mul, abs_pow]
          calc |zd 0| ^ r * |b i| ≤ |zd 0| ^ r * 1 :=
                mul_le_mul_of_nonneg_left (hb i hi) (by positivity)
            _ = _ := mul_one _
        · calc _ ≤ ∑ j ∈ range i, |zd (i - j) * v j| := abs_sum_le_sum_abs _ _
            _ = _ := by simp only [abs_mul]
  have hterm : ∀ j ∈ range i, |zd (i - j)| * (|zd 0| ^ i * |v j|) ≤
      |zd 0| ^ r * (|zd (i - j)| * |zd 0| ^ (i - 1 - j) * 16 ^ j) := by
    intro j hj
    rw [mem_range] at hj
    have hih := ih j hj (by omega)
    have hp : |zd 0| ^ i = |zd 0| ^ (i - j) * |zd 0| ^ j := by
      rw [← pow_add]; congr 1; omega
    have hp2 : |zd 0| ^ (i - j) * |zd 0| ^ (r - 1) = |zd 0| ^ r * |zd 0| ^ (i - 1 - j) := by
      rw [← pow_add, ← pow_add]; congr 1; omega
    calc |zd (i - j)| * (|zd 0| ^ i * |v j|)
        = |zd (i - j)| * |zd 0| ^ (i - j) * (|zd 0| ^ j * |v j|) := by rw [hp]; ring
      _ ≤ |zd (i - j)| * |zd 0| ^ (i - j) * (|zd 0| ^ (r - 1) * 16 ^ j) :=
          mul_le_mul_of_nonneg_left hih (by positivity)
      _ = |zd (i - j)| * (|zd 0| ^ (i - j) * |zd 0| ^ (r - 1)) * 16 ^ j := by ring
      _ = |zd 0| ^ r * (|zd (i - j)| * |zd 0| ^ (i - 1 - j) * 16 ^ j) := by rw [hp2]; ring
  have hr' : |zd 0| ^ r = |zd 0| * |zd 0| ^ (r - 1) := by
    rw [← pow_succ']; congr 1; omega
  have hmain : |zd 0| * (|zd 0| ^ i * |v i|) ≤ |zd 0| * (|zd 0| ^ (r - 1) * 16 ^ i) := by
    calc |zd 0| * (|zd 0| ^ i * |v i|) = |zd 0| ^ i * (|zd 0| * |v i|) := by ring
      _ ≤ |zd 0| ^ i * (|zd 0| ^ r + ∑ j ∈ range i, |zd (i - j)| * |v j|) :=
          mul_le_mul_of_nonneg_left habs (by positivity)
      _ = |zd 0| ^ r * |zd 0| ^ i + ∑ j ∈ range i, |zd (i - j)| * (|zd 0| ^ i * |v j|) := by
          rw [mul_add, mul_sum]
          congr 1
          · ring
          · apply sum_congr rfl; intro j _; ring
      _ ≤ |zd 0| ^ r * |zd 0| ^ i +
            ∑ j ∈ range i, |zd 0| ^ r * (|zd (i - j)| * |zd 0| ^ (i - 1 - j) * 16 ^ j) :=
          add_le_add_right (sum_le_sum hterm) _
      _ = |zd 0| ^ r * (|zd 0| ^ i + ∑ j ∈ range i, |zd (i - j)| * |zd 0| ^ (i - 1 - j) * 16 ^ j) := by
          rw [mul_add, mul_sum]
      _ ≤ |zd 0| ^ r * 16 ^ i := mul_le_mul_of_nonneg_left (HB i hi) (by positivity)
      _ = |zd 0| * (|zd 0| ^ (r - 1) * 16 ^ i) := by rw [hr']; ring
  exact le_of_mul_le_mul_left hmain hδ

lemma T_closed (d : ℕ → ℚ) : ∀ i, T d i = ∑ j ∈ range i, |d (i - j)| * |d 0| ^ (i - 1 - j) * 16 ^ j
  | 0 => by simp [T]
  | i + 1 => by
    rw [show T d (i + 1) = 16 * T d i + |d (i + 1)| * |d 0| ^ i from rfl, T_closed d i,
      sum_range_succ', mul_sum]
    congr 1
    · apply sum_congr rfl; intro j hj
      rw [show i + 1 - (j + 1) = i - j by omega, show i + 1 - 1 - (j + 1) = i - 1 - j by omega,
        pow_succ]
      ring
    · simp

lemma geomA : ∀ i : ℕ, (8 : ℤ) ^ i + ∑ j ∈ range i, (8 : ℤ) ^ (i - j) * 16 ^ j = 16 ^ i
  | 0 => by simp
  | i + 1 => by
    rw [sum_range_succ]
    have h := geomA i
    have h2 : ∑ j ∈ range i, (8 : ℤ) ^ (i + 1 - j) * 16 ^ j = 8 * ∑ j ∈ range i, (8 : ℤ) ^ (i - j) * 16 ^ j := by
      rw [mul_sum]; apply sum_congr rfl; intro j hj; rw [mem_range] at hj
      rw [show i + 1 - j = (i - j) + 1 by omega, pow_succ]; ring
    rw [h2, show i + 1 - i = 1 by omega]
    linear_combination (8 : ℤ) * h

set_option maxHeartbeats 1600000 in
open Matrix in
theorem claim : statement := by
  intro p N L r s a G hp hL hN hr ha hG1 hG2 hGe hp0 hvan hpN hs hB
  have hpp : p.Prime := by rcases hp with rfl | rfl <;> norm_num
  have := Fact.mk hpp
  have hpZ : _root_.Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hp2 : ¬ (p : ℤ) ∣ 2 := by
    intro h
    have := Int.le_of_dvd (by norm_num) h
    have := hpp.two_le
    omega
  have hr2 : L + 1 ≤ r := by omega
  have hr0 : 0 < r := by omega
  have hNr : N = 2 * r ∨ N = 2 * r + 1 := by omega
  have hsN : s + N = 2 * r + 1 := by omega
  -- the cofactor `H` with `G = (X - 1) H`
  obtain ⟨H, hHdef⟩ : ∃ H, H = G /ₘ (X - C 1) := ⟨_, rfl⟩
  have hGH : (X - C 1) * H = G := by
    rw [hHdef]; exact mul_divByMonic_eq_iff_isRoot.mpr hGe
  have hHdeg : H.natDegree ≤ L := by
    rw [hHdef, natDegree_divByMonic _ (monic_X_sub_C 1), natDegree_X_sub_C]; omega
  have hH0 : G.coeff 0 = - H.coeff 0 := by
    rw [← hGH]; simp [sub_mul]
  have hc : ∀ k, L + 1 ≤ k → k ≤ 3 * r →
      (G * F a r).coeff k = - ∑ i ∈ range (L + 1), H.coeff i * g a (k - i) := by
    intro k hk1 hk2
    rw [← hGH, show (X - C 1) * H * F a r = H * ((X - C 1) * F a r) by ring,
      coeff_mul_range' H _ L k hHdeg (by omega), ← sum_neg_distrib]
    apply sum_congr rfl; intro i hi; rw [mem_range] at hi
    obtain ⟨m, hm⟩ : ∃ m, k - i = m + 1 := ⟨k - i - 1, by omega⟩
    rw [hm, sub_mul, coeff_sub, coeff_X_mul, coeff_C_mul, F_coeff, F_coeff, if_pos (by omega),
      if_pos (by omega), g, show m + 1 - 1 = m by omega]
    ring
  have hg2 : ∀ j, 1 ≤ j → j ≤ 3 * r → (2 : ℤ) ∣ g a j := by
    intro j hj1 hj2
    unfold g
    rcases ha j hj2 with h1 | h1 <;> rcases ha (j - 1) (by omega) with h2 | h2 <;>
      rw [h1, h2] <;> norm_num
  have heven : ∀ k, L + 1 ≤ k → k ≤ 3 * r → (2 : ℤ) ∣ (G * F a r).coeff k := by
    intro k hk1 hk2; rw [hc k hk1 hk2, dvd_neg]
    apply dvd_sum; intro i hi; rw [mem_range] at hi
    exact Dvd.dvd.mul_left (hg2 _ (by omega) (by omega)) _
  -- the integers `d_i`
  obtain ⟨zd, hzd_def⟩ : ∃ zd : ℕ → ℤ, zd = fun i => (G * F a r).coeff (N + i) / 2 := ⟨_, rfl⟩
  have hzd : ∀ i, i < r → 2 * zd i = (G * F a r).coeff (N + i) := by
    intro i hi; rw [hzd_def]; exact Int.mul_ediv_cancel' (heven _ (by omega) (by omega))
  have hdq : ∀ i, i < r → dq a r G N i = (zd i : ℚ) := by
    intro i hi; unfold dq; rw [← hzd i hi]; push_cast; ring
  have hzd0 : ¬ (p : ℤ) ∣ zd 0 := by
    intro h; apply hpN; rw [show N = N + 0 by rfl, ← hzd 0 hr0]; exact Dvd.dvd.mul_left h _
  have h2zd0 : ¬ (p : ℤ) ∣ 2 * zd 0 := by
    rw [hzd 0 hr0]; exact hpN
  have hδ : 0 < |zd 0| := by
    rw [abs_pos]; rintro h; rw [h] at hzd0; exact hzd0 (dvd_zero _)
  have hcN : ∀ i j, i < r → j < r →
      (G * F a r).coeff (N + i - j) = if j ≤ i then 2 * zd (i - j) else 0 := by
    intro i j hi hj
    split_ifs with hji
    · rw [show N + i - j = N + (i - j) by omega, hzd (i - j) (by omega)]
    · exact hvan _ (by omega) (by omega)
  -- the matrix `D` over `ℤ`
  obtain ⟨Dz, hDz⟩ : ∃ Dz : Matrix (Fin r) (Fin r) ℤ,
      Dz = Matrix.of fun (i j : Fin r) => if (j : ℕ) ≤ (i : ℕ) then zd ((i : ℕ) - j) else 0 := ⟨_, rfl⟩
  have hDmat : Dmat (dq a r G N) r = Dz.map (Int.cast : ℤ → ℚ) := by
    ext i j
    have := i.isLt
    simp only [Dmat, hDz, Matrix.of_apply, Matrix.map_apply]
    split_ifs with h
    · rw [hdq _ (by omega)]
    · simp
  have hdetD : Dz.det = zd 0 ^ r := by
    rw [Matrix.det_of_isLowerTriangular]
    · simp [hDz]
    · intro i j hij
      have h' : i < j := by simpa using hij
      have h'' : ¬ ((j : ℕ) ≤ i) := by have := Fin.lt_def.mp h'; omega
      simp only [hDz, Matrix.of_apply]; rw [if_neg h'']
  obtain ⟨hzv, hhzv⟩ : ∃ hzv : Fin r → ℤ, hzv = fun i : Fin r => a (2 * r + 1 + (i : ℕ)) := ⟨_, rfl⟩
  obtain ⟨vz, hvz⟩ : ∃ vz : Fin r → ℤ, vz = Dz.adjugate *ᵥ hzv := ⟨_, rfl⟩
  obtain ⟨vN, hvN⟩ : ∃ vN : ℕ → ℤ, vN = fun n => if h : n < r then vz ⟨n, h⟩ else 0 := ⟨_, rfl⟩
  have hvzN : ∀ j : Fin r, vz j = vN j := by
    intro j; simp [hvN, j.isLt]
  have hvN0 : ∀ n, r ≤ n → vN n = 0 := by
    intro n hn; simp [hvN]; omega
  have hhq : ((Mr a r).map (Int.cast : ℤ → ℚ)) *ᵥ (Pi.single 0 1) = fun i => ((hzv i : ℤ) : ℚ) := by
    ext i; simp [Matrix.mulVec_single_one, Mr, hhzv]
  have hadj : (Dmat (dq a r G N) r).adjugate = Dz.adjugate.map (Int.cast : ℤ → ℚ) := by
    rw [hDmat]
    have := RingHom.map_adjugate (Int.castRingHom ℚ) Dz
    rw [RingHom.mapMatrix_apply, RingHom.mapMatrix_apply, Int.coe_castRingHom] at this
    exact this.symm
  have hv : ∀ j, ((Dmat (dq a r G N) r).adjugate *ᵥ
      (((Mr a r).map (Int.cast : ℤ → ℚ)) *ᵥ (Pi.single 0 1))) j = ((vN j : ℤ) : ℚ) := by
    intro j
    rw [hhq, hadj, ← hvzN, hvz]
    have := RingHom.map_mulVec (Int.castRingHom ℚ) Dz.adjugate hzv j
    rw [Int.coe_castRingHom] at this
    exact this.symm
  have hDv : Dz *ᵥ vz = zd 0 ^ r • hzv := by
    rw [hvz, Matrix.mulVec_mulVec, Matrix.mul_adjugate, hdetD, Matrix.smul_mulVec,
      Matrix.one_mulVec]
  have hsplit : ∀ i, i < r → ∀ f : ℕ → ℤ,
      ∑ j ∈ range r, (if j ≤ i then f j else 0) = ∑ j ∈ range (i + 1), f j := by
    intro i hi f
    symm
    rw [show ∑ j ∈ range (i + 1), f j = ∑ j ∈ range (i + 1), (if j ≤ i then f j else 0) from
      sum_congr rfl (fun j hj => by rw [mem_range] at hj; rw [if_pos (by omega)])]
    apply sum_subset (range_subset_range.mpr (by omega))
    intro j hj hj'; simp only [mem_range] at hj hj'; rw [if_neg (by omega)]
  have hrow0 : ∀ i, i < r →
      ∑ j ∈ range r, (if j ≤ i then zd (i - j) * vN j else 0) = zd 0 ^ r * a (2 * r + 1 + i) := by
    intro i hi
    have := congrFun hDv ⟨i, hi⟩
    simp only [Matrix.mulVec, dotProduct, hDz, Matrix.of_apply, Pi.smul_apply, smul_eq_mul,
      hhzv, hvzN] at this
    rw [← this, Fin.sum_univ_eq_sum_range (fun j => (if j ≤ i then zd (i - j) else 0) * vN j) r]
    apply sum_congr rfl; intro j _
    split_ifs <;> simp
  have hrow : ∀ i, i < r →
      ∑ j ∈ range (i + 1), zd (i - j) * vN j = zd 0 ^ r * a (2 * r + 1 + i) := by
    intro i hi; rw [← hsplit i hi, hrow0 i hi]
  have hconv : ∀ i, i < r →
      ∑ k ∈ range r, vN k * (G * F a r).coeff (N + i - k) = 2 * (zd 0 ^ r * a (2 * r + 1 + i)) := by
    intro i hi
    rw [← hrow0 i hi, mul_sum]
    apply sum_congr rfl; intro k hk; rw [mem_range] at hk
    rw [hcN i k hi hk]; split_ifs <;> ring
  -- the polynomial `Q` over `ℤ`
  obtain ⟨V, hV⟩ : ∃ V : ℤ[X], V = ∑ j ∈ range r, C (vN j) * X ^ j := ⟨_, rfl⟩
  have hVc : ∀ y, V.coeff y = vN y := by
    intro y
    rw [hV, finsetSum_coeff]
    simp only [coeff_C_mul_X_pow]
    rw [sum_ite_eq]
    split_ifs with h
    · rfl
    · rw [hvN0 y (by simpa using h)]
  have hVdeg : V.natDegree ≤ r - 1 := by
    rw [hV]
    apply natDegree_sum_le_of_forall_le
    intro j hj; rw [mem_range] at hj
    exact (natDegree_C_mul_X_pow_le _ _).trans (by omega)
  obtain ⟨Qz, hQz⟩ : ∃ Qz : ℤ[X], Qz = C (2 * zd 0 ^ r) - X ^ s * G * V := ⟨_, rfl⟩
  have hQ : Q a r G N s = Qz.map (Int.castRingHom ℚ) := by
    simp only [Q, hv, hdq 0 hr0]
    rw [Fin.sum_univ_eq_sum_range (fun j => C ((vN j : ℤ) : ℚ) * X ^ j) r]
    simp [hQz, hV, Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_sum]
    exact Or.inl (map_ofNat C 2)
  have hQzdeg : Qz.natDegree ≤ 2 * r := by
    rw [hQz]
    have h1 : (X ^ s * G * V).natDegree ≤ s + (L + 1) + (r - 1) :=
      natDegree_mul_le.trans (add_le_add (natDegree_mul_le.trans
        (add_le_add (natDegree_X_pow_le s) hG2)) hVdeg)
    refine (natDegree_sub_le _ _).trans (max_le (by rw [natDegree_C]; omega) ?_)
    omega
  have hFQ : ∀ i, i < r → (F a r * Qz).coeff (2 * r + 1 + i) = 0 := by
    intro i hi
    rw [show F a r * Qz = C (2 * zd 0 ^ r) * F a r - X ^ s * (V * (G * F a r)) by rw [hQz]; ring,
      coeff_sub, coeff_C_mul, coeff_X_pow_mul', if_pos (by omega), F_coeff, if_pos (by omega),
      show 2 * r + 1 + i - s = N + i by omega,
      coeff_mul_range' V (G * F a r) (r - 1) (N + i) hVdeg (by omega), show r - 1 + 1 = r by omega]
    simp_rw [hVc]
    rw [hconv i hi]; ring
  have hMQ : (Mr a r) *ᵥ (fun k : Fin (2 * r + 1) => Qz.coeff k) = 0 := by
    ext i
    simp only [Matrix.mulVec, dotProduct, Mr, Matrix.of_apply, Pi.zero_apply]
    rw [mr_row a r Qz hQzdeg i i.isLt, hFQ i i.isLt]
  have hQzeval : Qz.eval 1 = 2 * zd 0 ^ r := by
    rw [hQz]; simp [hGe]
  have hsum1 : ∀ R : ℤ[X], R.natDegree ≤ 2 * r →
      ∑ k : Fin (2 * r + 1), R.coeff k = R.eval 1 := by
    intro R hR
    rw [eval_eq_sum_range' (by omega : R.natDegree < 2 * r + 1),
      Fin.sum_univ_eq_sum_range (fun k => R.coeff k)]
    simp
  -- coefficient bounds
  have hW0 : 0 ≤ W G := sum_nonneg (fun _ _ => abs_nonneg _)
  have hcoefW : ∀ k, |(G * F a r).coeff k| ≤ W G := by
    intro k
    have := abs_coeff_mul_le G (F a r) 1 (fun y => by
      rw [F_coeff]; split_ifs with h
      · rcases ha y h with h' | h' <;> simp [h']
      · simp) k
    simpa using this
  have hcases : (|zd 0| ≤ 16 ∧ ∀ i, i < r →
      |zd 0| ^ i + ∑ j ∈ range i, |zd (i - j)| * |zd 0| ^ (i - 1 - j) * 16 ^ j ≤ 16 ^ i) ∧
      (2 * |zd 0| ^ r + W G * 16 ^ (r - 1)) ^ 2 ≤ (2 : ℤ) ^ (9 * r) := by
    have hX0 : 0 ≤ 2 * |zd 0| ^ r + W G * 16 ^ (r - 1) :=
      add_nonneg (by positivity) (mul_nonneg hW0 (by positivity))
    have e16' : (16 : ℤ) * 16 ^ (r - 1) = 16 ^ r := by rw [← pow_succ']; congr 1; omega
    rcases hB with hA | ⟨hr4, -, hδ16q, hW2, hBT⟩
    · have h8 : ∀ l, l < r → |zd l| ≤ 8 := by
        intro l hl
        have := (hcoefW (N + l)).trans hA
        rw [← hzd l hl, abs_mul, abs_two] at this
        linarith
      refine ⟨⟨(h8 0 hr0).trans (by norm_num), ?_⟩, ?_⟩
      · intro i hi
        rw [← geomA i]
        apply add_le_add (pow_le_pow_left₀ (abs_nonneg _) (h8 0 hr0) i)
        apply sum_le_sum; intro j hj; rw [mem_range] at hj
        rw [show (8 : ℤ) ^ (i - j) = 8 * 8 ^ (i - 1 - j) by rw [← pow_succ']; congr 1; omega]
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        exact mul_le_mul (h8 _ (by omega)) (pow_le_pow_left₀ (abs_nonneg _) (h8 0 hr0) _)
          (by positivity) (by norm_num)
      · have ht : (4 : ℤ) ≤ 2 ^ r := by
          calc (4 : ℤ) = 2 ^ 2 := by norm_num
            _ ≤ 2 ^ r := pow_le_pow_right₀ (by norm_num) (by omega)
        have e8 : (8 : ℤ) ^ r = (2 ^ r) ^ 3 := by
          rw [← pow_mul, show (8 : ℤ) = 2 ^ 3 by norm_num, ← pow_mul, mul_comm]
        have e16 : (16 : ℤ) ^ r = (2 ^ r) ^ 4 := by
          rw [← pow_mul, show (16 : ℤ) = 2 ^ 4 by norm_num, ← pow_mul, mul_comm]
        have e512 : (2 : ℤ) ^ (9 * r) = (2 ^ r) ^ 9 := by rw [← pow_mul, mul_comm]
        have hX1 : 2 * |zd 0| ^ r + W G * 16 ^ (r - 1) ≤ 2 * (2 ^ r) ^ 3 + (2 ^ r) ^ 4 := by
          have a1 : |zd 0| ^ r ≤ 8 ^ r := pow_le_pow_left₀ (abs_nonneg _) (h8 0 hr0) r
          have a2 : W G * 16 ^ (r - 1) ≤ 16 * 16 ^ (r - 1) :=
            mul_le_mul_of_nonneg_right hA (by positivity)
          rw [← e8, ← e16, ← e16']; linarith
        have ht3 : ((2 : ℤ) ^ r + 2) ^ 2 ≤ (2 ^ r) ^ 3 := by
          nlinarith [mul_le_mul_of_nonneg_left ht (sq_nonneg ((2 : ℤ) ^ r))]
        calc (2 * |zd 0| ^ r + W G * 16 ^ (r - 1)) ^ 2
            ≤ (2 * (2 ^ r) ^ 3 + (2 ^ r) ^ 4) ^ 2 := pow_le_pow_left₀ hX0 hX1 2
          _ = ((2 : ℤ) ^ r) ^ 6 * ((2 ^ r) + 2) ^ 2 := by ring
          _ ≤ ((2 : ℤ) ^ r) ^ 6 * (2 ^ r) ^ 3 := mul_le_mul_of_nonneg_left ht3 (by positivity)
          _ = (2 : ℤ) ^ (9 * r) := by rw [e512]; ring
    · have hδ16 : |zd 0| ≤ 16 := by
        rw [hdq 0 hr0] at hδ16q; exact_mod_cast hδ16q
      refine ⟨⟨hδ16, ?_⟩, ?_⟩
      · intro i hi
        rcases Nat.eq_zero_or_pos i with rfl | hi1
        · simp
        have hT := hBT i hi1 hi
        have hT2 : T (dq a r G N) i =
            ((∑ j ∈ range i, |zd (i - j)| * |zd 0| ^ (i - 1 - j) * 16 ^ j : ℤ) : ℚ) := by
          rw [T_closed]; push_cast
          apply sum_congr rfl; intro j hj; rw [mem_range] at hj
          rw [hdq _ (by omega), hdq 0 hr0]
        rw [hT2, hdq 0 hr0] at hT
        have hT3 : (∑ j ∈ range i, |zd (i - j)| * |zd 0| ^ (i - 1 - j) * 16 ^ j : ℤ) ≤
            16 ^ i - |zd 0| ^ i := by exact_mod_cast hT
        linarith
      · have e1 : (2 : ℤ) ^ (9 * r) = 2 ^ r * 256 * ((16 : ℤ) ^ (r - 1)) ^ 2 := by
          rw [show (16 : ℤ) = 2 ^ 4 by norm_num, ← pow_mul, ← pow_mul,
            show (256 : ℤ) = 2 ^ 8 by norm_num, ← pow_add, ← pow_add]
          congr 1; omega
        have hR : (16 : ℤ) ≤ 2 ^ r := by
          calc (16 : ℤ) = 2 ^ 4 := by norm_num
            _ ≤ 2 ^ r := pow_le_pow_right₀ (by norm_num) hr4
        have hX1 : 2 * |zd 0| ^ r + W G * 16 ^ (r - 1) ≤ 16 ^ (r - 1) * (32 + W G) := by
          have a1 : |zd 0| ^ r ≤ 16 ^ r := pow_le_pow_left₀ (abs_nonneg _) hδ16 r
          rw [← e16'] at a1; nlinarith
        have hW3 : (32 + W G) ^ 2 ≤ 256 * 2 ^ r := by nlinarith [sq_nonneg (W G - 1)]
        calc (2 * |zd 0| ^ r + W G * 16 ^ (r - 1)) ^ 2
            ≤ (16 ^ (r - 1) * (32 + W G)) ^ 2 := pow_le_pow_left₀ hX0 hX1 2
          _ = ((16 : ℤ) ^ (r - 1)) ^ 2 * (32 + W G) ^ 2 := by ring
          _ ≤ ((16 : ℤ) ^ (r - 1)) ^ 2 * (256 * 2 ^ r) :=
            mul_le_mul_of_nonneg_left hW3 (by positivity)
          _ = (2 : ℤ) ^ (9 * r) := by rw [e1]; ring
  obtain ⟨⟨hδ16, hHB⟩, hnum⟩ := hcases
  have hvbd : ∀ i, |vN i| ≤ 16 ^ (r - 1) := by
    intro i
    by_cases hi : i < r
    · have h1 := vbound r hr0 zd vN (fun i => a (2 * r + 1 + i)) hrow
        (fun i hi => by rcases ha (2 * r + 1 + i) (by omega) with h' | h' <;> simp [h']) hδ hHB i hi
      have h2 : |zd 0| ^ (r - 1) * 16 ^ i ≤ |zd 0| ^ i * 16 ^ (r - 1) := by
        rw [show r - 1 = i + (r - 1 - i) by omega, pow_add, pow_add]
        have := pow_le_pow_left₀ (abs_nonneg (zd 0)) hδ16 (r - 1 - i)
        calc |zd 0| ^ i * |zd 0| ^ (r - 1 - i) * 16 ^ i
            = (|zd 0| ^ i * 16 ^ i) * |zd 0| ^ (r - 1 - i) := by ring
          _ ≤ (|zd 0| ^ i * 16 ^ i) * 16 ^ (r - 1 - i) :=
            mul_le_mul_of_nonneg_left this (by positivity)
          _ = |zd 0| ^ i * (16 ^ i * 16 ^ (r - 1 - i)) := by ring
      exact le_of_mul_le_mul_left (h1.trans h2) (pow_pos hδ i)
    · rw [hvN0 i (by omega), abs_zero]; positivity
  have hQcoef : ∀ k, |Qz.coeff k| ≤ 2 * |zd 0| ^ r + W G * 16 ^ (r - 1) := by
    intro k
    rw [hQz, mul_assoc, coeff_sub]
    refine (abs_sub _ _).trans (add_le_add ?_ ?_)
    · rw [coeff_C]; split_ifs
      · simp [abs_mul, abs_pow]
      · simp only [abs_zero]; positivity
    · rw [coeff_X_pow_mul']; split_ifs
      · exact abs_coeff_mul_le G V _ (fun y => by rw [hVc]; exact hvbd y) _
      · rw [abs_zero]; exact mul_nonneg hW0 (by positivity)
  have hfin : ∀ k, (Qz.coeff k) ^ 2 ≤ (2 : ℤ) ^ (9 * r) := by
    intro k
    refine le_trans ?_ hnum
    rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (hQcoef k) 2
  have hreal : ∀ k, (((|(Q a r G N s).coeff k| : ℚ)) : ℝ) ≤ (2 : ℝ) ^ ((9 / 2 : ℝ) * r) := by
    intro k
    rw [hQ, coeff_map, eq_intCast]
    have key : ((2 : ℝ) ^ ((9 / 2 : ℝ) * r)) ^ 2 = (2 : ℝ) ^ (9 * r) := by
      rw [← Real.rpow_natCast _ 2, ← Real.rpow_mul (by norm_num),
        show (9 / 2 : ℝ) * r * ((2 : ℕ) : ℝ) = ((9 * r : ℕ) : ℝ) by push_cast; ring,
        Real.rpow_natCast]
    have h1 : ((Qz.coeff k : ℤ) : ℝ) ^ 2 ≤ ((2 : ℝ) ^ ((9 / 2 : ℝ) * r)) ^ 2 := by
      rw [key]; exact_mod_cast hfin k
    have h2 := abs_le_of_sq_le_sq h1 (by positivity)
    push_cast
    exact h2
  -- ranks
  have hne : ∀ x : ℤ, ¬ (p : ℤ) ∣ x → ((x : ZMod p)) ≠ 0 := by
    intro x hx h; exact hx ((ZMod.intCast_zmod_eq_zero_iff_dvd x p).mp h)
  have hp2z : ¬ (p : ℤ) ∣ 2 * zd 0 ^ r := by
    intro h
    rcases hpZ.dvd_or_dvd h with h' | h'
    · exact hp2 h'
    · exact hzd0 (hpZ.dvd_of_dvd_pow h')
  obtain ⟨Yz, hYz⟩ : ∃ Yz : Matrix (Fin (2 * r + 1)) (Fin r) ℤ,
      Yz = Matrix.of fun (k : Fin (2 * r + 1)) (j : Fin r) => (X ^ (s + (j : ℕ)) * G).coeff k :=
    ⟨_, rfl⟩
  have hYdeg : ∀ j : Fin r, (X ^ (s + (j : ℕ)) * G).natDegree ≤ 2 * r := by
    intro j
    have hj := j.isLt
    exact (natDegree_mul_le.trans (add_le_add (natDegree_X_pow_le _) hG2)).trans (by omega)
  have hMY : Mr a r * Yz = (2 : ℤ) • Dz := by
    ext i j
    have hi := i.isLt; have hj := j.isLt
    rw [Matrix.mul_apply]
    simp only [Mr, hYz, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul, hDz]
    rw [mr_row a r _ (hYdeg j) i hi,
      show F a r * (X ^ (s + (j : ℕ)) * G) = X ^ (s + (j : ℕ)) * (G * F a r) by ring,
      coeff_X_pow_mul', if_pos (by omega),
      show 2 * r + 1 + (i : ℕ) - (s + (j : ℕ)) = N + i - j by omega, hcN i j hi hj]
    split_ifs <;> ring
  have hdet2 : ((2 : ℤ) • Dz).det = (2 * zd 0) ^ r := by
    rw [Matrix.det_smul, hdetD, Fintype.card_fin, mul_pow]
  have hdet2p : ((((2 : ℤ) • Dz).map (Int.cast : ℤ → ZMod p))).det =
      (((2 * zd 0) ^ r : ℤ) : ZMod p) := by
    rw [← hdet2]; exact (RingHom.map_det (Int.castRingHom (ZMod p)) _).symm
  have hunit : IsUnit (((2 : ℤ) • Dz).map (Int.cast : ℤ → ZMod p)) := by
    rw [Matrix.isUnit_iff_isUnit_det, isUnit_iff_ne_zero, hdet2p]
    exact hne _ (fun h => h2zd0 (hpZ.dvd_of_dvd_pow h))
  have hprod : (Mr a r).map (Int.cast : ℤ → ZMod p) * Yz.map (Int.cast : ℤ → ZMod p) =
      ((2 : ℤ) • Dz).map (Int.cast : ℤ → ZMod p) := by
    rw [← hMY]; exact (Matrix.map_mul (f := Int.castRingHom (ZMod p))).symm
  have hrankM : ((Mr a r).map (Int.cast : ℤ → ZMod p)).rank = r := by
    apply le_antisymm
    · simpa using Matrix.rank_le_card_height ((Mr a r).map (Int.cast : ℤ → ZMod p))
    · have h1 := Matrix.rank_mul_le_left ((Mr a r).map (Int.cast : ℤ → ZMod p))
        (Yz.map (Int.cast : ℤ → ZMod p))
      rw [hprod, Matrix.rank_of_isUnit _ hunit, Fintype.card_fin] at h1
      exact h1
  have hrankO : (MrOnes p a r).rank = r + 1 := by
    apply le_antisymm
    · simpa using Matrix.rank_le_card_height (MrOnes p a r)
    · obtain ⟨Bm, hBm⟩ : ∃ Bm : Matrix (Fin (2 * r + 1)) (Fin r ⊕ Unit) (ZMod p),
          Bm = Matrix.fromCols (Yz.map (Int.cast : ℤ → ZMod p))
            (Matrix.of fun (k : Fin (2 * r + 1)) (_ : Unit) => ((Qz.coeff k : ℤ) : ZMod p)) :=
        ⟨_, rfl⟩
      have h1 := Matrix.rank_mul_le_left (MrOnes p a r) Bm
      have h2 : MrOnes p a r * Bm = Matrix.fromBlocks (((2 : ℤ) • Dz).map (Int.cast : ℤ → ZMod p)) 0 0
          (Matrix.of fun (_ _ : Unit) => (((2 * zd 0 ^ r : ℤ)) : ZMod p)) := by
        rw [hBm, MrOnes, Matrix.fromRows_mul_fromCols, hprod]
        congr 1
        · ext i u
          have := congrFun hMQ i
          simp only [Matrix.mulVec, dotProduct, Pi.zero_apply] at this
          have := congrArg (Int.cast : ℤ → ZMod p) this
          push_cast at this
          simpa [Matrix.mul_apply] using this
        · ext u j
          have := hsum1 _ (hYdeg j)
          rw [eval_mul, eval_pow, eval_X, hGe, mul_zero] at this
          have := congrArg (Int.cast : ℤ → ZMod p) this
          push_cast at this
          simpa [Matrix.mul_apply, hYz] using this
        · ext u u'
          have := hsum1 _ hQzdeg
          rw [hQzeval] at this
          have := congrArg (Int.cast : ℤ → ZMod p) this
          push_cast at this
          simpa [Matrix.mul_apply] using this
      have hunit2 : IsUnit (MrOnes p a r * Bm) := by
        rw [h2, Matrix.isUnit_iff_isUnit_det, isUnit_iff_ne_zero, Matrix.det_fromBlocks_zero₂₁,
          hdet2p, Matrix.det_unique (Matrix.of fun (_ _ : Unit) => (((2 * zd 0 ^ r : ℤ)) : ZMod p))]
        simp only [Matrix.of_apply]
        exact mul_ne_zero (hne _ (fun h => h2zd0 (hpZ.dvd_of_dvd_pow h))) (hne _ hp2z)
      rw [Matrix.rank_of_isUnit _ hunit2] at h1
      simpa using h1
  -- the linear complexity profile
  have hH0p : ((H.coeff 0 : ℤ) : ZMod p) ≠ 0 := by
    apply hne; intro h; apply hp0; rw [hH0]; exact (dvd_neg).mpr h
  obtain ⟨e, he⟩ : ∃ e : ℕ → ZMod p,
      e = fun i => ((H.coeff i : ℤ) : ZMod p) * ((H.coeff 0 : ℤ) : ZMod p)⁻¹ := ⟨_, rfl⟩
  have he0 : e 0 = 1 := by rw [he]; exact mul_inv_cancel₀ hH0p
  have hrec1 : ∀ k, L ≤ k → k + 2 ≤ 3 * r →
      ∑ i ∈ range (L + 1), e i * ((g a (k - i + 2) : ℤ) : ZMod p) =
        -(((G * F a r).coeff (k + 2) : ℤ) : ZMod p) * ((H.coeff 0 : ℤ) : ZMod p)⁻¹ := by
    intro k hk1 hk2
    rw [hc (k + 2) (by omega) hk2]
    push_cast
    rw [neg_neg, sum_mul]
    apply sum_congr rfl; intro i hi; rw [mem_range] at hi
    rw [he, show k - i + 2 = k + 2 - i by omega]; ring
  have hLg1 : Lg p a (N - 2) ≤ L := by
    unfold Lg
    apply Nat.sInf_le
    refine ⟨e, he0, fun k hk1 hk2 => ?_⟩
    rw [hrec1 k hk1 (by omega), hvan (k + 2) (by omega) (by omega)]; simp
  have hLg2 : N - 1 - L ≤ Lg p a (N - 1) := by
    unfold Lg
    apply le_csInf
    · exact ⟨N - 1, fun i => if i = 0 then 1 else 0, by simp, fun k hk1 hk2 => by omega⟩
    · rintro h ⟨e', he'0, he'⟩
      by_contra hlt
      push_neg at hlt
      have hdisc := hrec1 (N - 2) (by omega) (by omega)
      rw [show N - 2 + 2 = N by omega] at hdisc
      have hS1 : ∑ i ∈ range (L + 1), ∑ l ∈ range (h + 1),
          e i * e' l * ((g a (N - i - l) : ℤ) : ZMod p) = 0 := by
        apply sum_eq_zero; intro i hi; rw [mem_range] at hi
        have := he' (N - 2 - i) (by omega) (by omega)
        calc ∑ l ∈ range (h + 1), e i * e' l * ((g a (N - i - l) : ℤ) : ZMod p)
            = e i * ∑ l ∈ range (h + 1), e' l * ((g a (N - 2 - i - l + 2) : ℤ) : ZMod p) := by
              rw [mul_sum]; apply sum_congr rfl; intro l hl; rw [mem_range] at hl
              rw [show N - 2 - i - l + 2 = N - i - l by omega]; ring
          _ = 0 := by rw [this, mul_zero]
      have hz : ∀ l ∈ range h, ∑ i ∈ range (L + 1),
          e i * e' (l + 1) * ((g a (N - i - (l + 1)) : ℤ) : ZMod p) = 0 := by
        intro l hl; rw [mem_range] at hl
        have := hrec1 (N - 2 - (l + 1)) (by omega) (by omega)
        rw [hvan (N - 2 - (l + 1) + 2) (by omega) (by omega)] at this
        simp only [Int.cast_zero, neg_zero, zero_mul] at this
        calc ∑ i ∈ range (L + 1), e i * e' (l + 1) * ((g a (N - i - (l + 1)) : ℤ) : ZMod p)
            = e' (l + 1) * ∑ i ∈ range (L + 1),
                e i * ((g a (N - 2 - (l + 1) - i + 2) : ℤ) : ZMod p) := by
              rw [mul_sum]; apply sum_congr rfl; intro i hi; rw [mem_range] at hi
              rw [show N - 2 - (l + 1) - i + 2 = N - i - (l + 1) by omega]; ring
          _ = 0 := by rw [this, mul_zero]
      have hS2 : ∑ i ∈ range (L + 1), ∑ l ∈ range (h + 1),
          e i * e' l * ((g a (N - i - l) : ℤ) : ZMod p) =
            -(((G * F a r).coeff N : ℤ) : ZMod p) * ((H.coeff 0 : ℤ) : ZMod p)⁻¹ := by
        rw [sum_comm, sum_range_succ', sum_eq_zero hz, zero_add, he'0, ← hdisc]
        apply sum_congr rfl; intro i hi; rw [mem_range] at hi
        rw [show N - 2 - i + 2 = N - i - 0 by omega]; ring
      have h3 := hS1.symm.trans hS2
      have hcN0 : (((G * F a r).coeff N : ℤ) : ZMod p) = 0 := by
        have h' := h3.symm
        rw [neg_mul, neg_eq_zero, mul_eq_zero] at h'
        rcases h' with h' | h'
        · exact h'
        · exact absurd h' (inv_ne_zero hH0p)
      exact hne _ hpN hcN0
  have hceil : ⌈(((N - 2 + 1 : ℕ) : ℚ)) / 2⌉₊ = r := by
    rw [Nat.ceil_eq_iff (by omega)]
    obtain ⟨r', hr'⟩ : ∃ r', r = r' + 1 := ⟨r - 1, by omega⟩
    rcases hNr with h | h
    · rw [show N - 2 + 1 = 2 * r' + 1 by omega, hr', Nat.add_sub_cancel]
      push_cast; constructor <;> linarith
    · rw [show N - 2 + 1 = 2 * r' + 2 by omega, hr', Nat.add_sub_cancel]
      push_cast; constructor <;> linarith
  refine ⟨fun i hi => ⟨zd i, hdq i hi⟩, ⟨zd 0, hdq 0 hr0, hzd0⟩,
    fun k => ⟨Qz.coeff k, by rw [hQ, coeff_map, eq_intCast]⟩, ?_, ?_, hreal, ?_,
    ⟨2 * zd 0 ^ r, ?_, hp2z⟩, hLg1, by omega, hLg2, hceil, hrankM, hrankO⟩
  · rw [hQ]; exact natDegree_map_le.trans hQzdeg
  · rw [hQ]
    ext i
    have := congrFun hMQ i
    simp only [Matrix.mulVec, dotProduct, Pi.zero_apply] at this
    simp only [Matrix.mulVec, dotProduct, Matrix.map_apply, coeff_map, eq_intCast, Pi.zero_apply]
    exact_mod_cast this
  · rw [hQ, eval_one_map, hQzeval, eq_intCast, hdq 0 hr0]; push_cast; ring
  · rw [hQ, eval_one_map, hQzeval, eq_intCast]

end Collatz.L805
