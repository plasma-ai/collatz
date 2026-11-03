/-
Collatz/G1Tower/L857_BinaryContactPoleProduct/Proof.lean -- proof of
claim L857.

Wiki claim: wiki/theory/g1_tower/L857_binary_contact_pole_product (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Hadamard's inequality, which Mathlib lacks, from the Gram-Schmidt
  orthonormal basis of the rows (`abs_det_le_prod_norm`), and its
  entry-bounded form `|det A| ≤ h^(h/2)` (`abs_det_le_sqrt_pow`).
* The binary prefix: below `K` every `c_i` is positive and
  `c_(i+d) = c_i 2^e` with `e ≤ d` (`binary_pos`, `binary_ratio`).
* Hankel matrices after the transient: the power series
  `F = P / Q` over ℝ satisfies the order-`h` recurrence past the
  numerator (`coeff_polyMul`); the companion shift gives
  `|det H_(n+1)| = |q_h / q_0| |det H_n|` (`hankel_shift`, by a cyclic
  row permutation and `det_updateRow_sum`), iterated to (1)
  (`hankel_iterate`); `H_n` is nonsingular for `n ≥ t`
  (`hankel_det_ne_zero`): a kernel vector yields a polynomial `W` of
  degree `< h` with `W N = Q S` for the tail numerator `N`, and
  coprimality of `Q` with `N` forces `Q ∣ W`.
* Lower and upper determinant bounds (2), (3): row divisibility by
  the first binary coefficient of each row gives an integer matrix of
  nonzero determinant, and column scaling by `2^j` plus Hadamard gives
  the upper bound (`hankel_bounds`); the row products at `t + m` and
  `t` differ by a factor in `[1, 2^(mh)]` (`rowProd_bounds`).
* The product formula `|q_0| = |q_h| ∏ |zeta_j|` over the complex
  zeros (`root_prod`).
* `pole_bound` combines these into (4) and takes base-2 logarithms
  to reach `2^(-1-eta) ≤ (∏ |zeta_j|)^(1/h) ≤ 2^eta`.
* Poles of one modulus: `m ≥ delta` from `K ≥ 3 delta`,
  `log_2 h ≤ h/2 + 1` from `h^2 ≤ 2^(h+2)` (`sq_le_two_pow_add_two`),
  hence `eta ≤ 3/4`, and `2^(-7/4) > 9/32 > 1/4 + delta^(-1/4)`
  (`same_modulus`).
* `claim` pairs `pole_bound` and `same_modulus`.
-/
import Collatz.G1Tower.L857_BinaryContactPoleProduct.Statement

namespace Collatz.L857

open Polynomial

/-! Hadamard's determinant inequality -/

/-- Hadamard's inequality: `|det A|` is at most the product of the
Euclidean norms of the rows of `A`, through the Gram-Schmidt
orthonormal basis of the rows. -/
theorem abs_det_le_prod_norm {h : ℕ} (A : Matrix (Fin h) (Fin h) ℝ) :
    |A.det| ≤ ∏ i, ‖WithLp.toLp 2 (A i)‖ := by
  classical
  set v : Fin h → EuclideanSpace ℝ (Fin h) := fun i => WithLp.toLp 2 (A i) with hv
  have hcard : Module.finrank ℝ (EuclideanSpace ℝ (Fin h)) = Fintype.card (Fin h) :=
    finrank_euclideanSpace
  set b := InnerProductSpace.gramSchmidtOrthonormalBasis hcard v
  set e := EuclideanSpace.basisFun (Fin h) ℝ
  have hA : A.det = e.toBasis.det v := by
    rw [Module.Basis.det_apply, ← Matrix.det_transpose]
    congr 1
  have hsplit : e.toBasis.det v = e.toBasis.det b * b.toBasis.det v := by
    have := AlternatingMap.eq_smul_basis_det b.toBasis e.toBasis.det
    conv_lhs => rw [this]
    simp
  have he : |e.toBasis.det b| = 1 := by
    rcases e.det_to_matrix_orthonormalBasis_real b with h | h <;> simp [h]
  rw [hA, hsplit, abs_mul, he, one_mul, InnerProductSpace.gramSchmidtOrthonormalBasis_det,
    Finset.abs_prod]
  refine Finset.prod_le_prod₀ (fun i _ => abs_nonneg _) (fun i _ => ?_)
  calc |inner ℝ (b i) (v i)| ≤ ‖b i‖ * ‖v i‖ := abs_real_inner_le_norm _ _
    _ = ‖v i‖ := by rw [b.orthonormal.1 i, one_mul]

/-- Hadamard's inequality for entries of absolute value at most one:
`|det A| ≤ h^(h/2)`, written `sqrt h ^ h`. -/
theorem abs_det_le_sqrt_pow {h : ℕ} (A : Matrix (Fin h) (Fin h) ℝ)
    (hA : ∀ i j, |A i j| ≤ 1) : |A.det| ≤ Real.sqrt h ^ h := by
  refine (abs_det_le_prod_norm A).trans ?_
  calc ∏ i, ‖WithLp.toLp 2 (A i)‖ ≤ ∏ _i : Fin h, Real.sqrt h := by
        refine Finset.prod_le_prod₀ (fun i _ => norm_nonneg _) (fun i _ => ?_)
        rw [EuclideanSpace.norm_eq]
        apply Real.sqrt_le_sqrt
        calc ∑ j, ‖(WithLp.toLp 2 (A i)).ofLp j‖ ^ 2 ≤ ∑ _j : Fin h, (1 : ℝ) := by
              refine Finset.sum_le_sum fun j _ => ?_
              simp only [Real.norm_eq_abs, sq_abs]
              have h1 := hA i j
              have h2 := abs_nonneg (A i j)
              nlinarith [sq_abs (A i j)]
          _ = h := by simp
    _ = Real.sqrt h ^ h := by simp

/-! The binary prefix -/

/-- The binary prefix is positive below `K`. -/
theorem binary_pos {K : ℕ} {c : ℕ → ℝ} (h0 : c 0 = 1)
    (hc : ∀ i : ℕ, i + 1 < K → c (i + 1) / c i = 1 ∨ c (i + 1) / c i = 2) :
    ∀ i, i < K → 0 < c i := by
  intro i
  induction i with
  | zero => intro _; rw [h0]; norm_num
  | succ i ih =>
    intro hi
    have hpos := ih (by omega)
    rcases hc i hi with h | h
    · rw [div_eq_one_iff_eq hpos.ne'] at h; rw [h]; exact hpos
    · rw [div_eq_iff hpos.ne'] at h; rw [h]; positivity

/-- Below `K`, `c_(i+d) = c_i 2^e` with `e ≤ d`. -/
theorem binary_ratio {K : ℕ} {c : ℕ → ℝ} (h0 : c 0 = 1)
    (hc : ∀ i : ℕ, i + 1 < K → c (i + 1) / c i = 1 ∨ c (i + 1) / c i = 2) :
    ∀ i d, i + d < K → ∃ e ≤ d, c (i + d) = c i * 2 ^ e := by
  intro i d
  induction d with
  | zero => intro _; exact ⟨0, le_rfl, by simp⟩
  | succ d ih =>
    intro hid
    obtain ⟨e, he, hce⟩ := ih (by omega)
    have hpos := binary_pos h0 hc (i + d) (by omega)
    rcases hc (i + d) (by omega) with h | h
    · rw [div_eq_one_iff_eq hpos.ne'] at h
      exact ⟨e, by omega, by rw [← add_assoc, h, hce]⟩
    · rw [div_eq_iff hpos.ne'] at h
      exact ⟨e + 1, by omega, by rw [← add_assoc, h, hce]; ring⟩

/-! Power series coefficients -/

/-- The coefficient of `Q φ` at an index `k ≥ deg Q`. -/
theorem coeff_polyMul (Q : ℝ[X]) (φ : PowerSeries ℝ) {k : ℕ} (hk : Q.natDegree ≤ k) :
    PowerSeries.coeff k ((Q : PowerSeries ℝ) * φ) =
      ∑ j ∈ Finset.range (Q.natDegree + 1), Q.coeff j * PowerSeries.coeff (k - j) φ := by
  rw [PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp only [Polynomial.coeff_coe]
  symm
  apply Finset.sum_subset
  · intro j hj
    simp only [Finset.mem_range] at hj ⊢
    omega
  · intro j hj hj'
    simp only [Finset.mem_range, not_lt] at hj hj'
    rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by omega), zero_mul]

/-- A power series whose coefficients vanish from index `d` on is a
polynomial: its truncation below `d`. -/
theorem eq_coe_trunc {φ : PowerSeries ℝ} {d : ℕ}
    (hφ : ∀ r, d ≤ r → PowerSeries.coeff r φ = 0) :
    φ = ((PowerSeries.trunc d φ : ℝ[X]) : PowerSeries ℝ) := by
  ext r
  rw [Polynomial.coeff_coe, PowerSeries.coeff_trunc]
  split_ifs with hr
  · rfl
  · exact hφ r (by omega)

/-! Hankel matrices: the companion shift and nonsingularity -/

/-- The Hankel matrix `H_n = (f_(n+i+j))_(0 ≤ i,j < h)`. -/
def hankel (f : ℕ → ℝ) (h n : ℕ) : Matrix (Fin h) (Fin h) ℝ :=
  Matrix.of fun i j => f (n + i + j)

/-- The companion shift: when the order-`h` recurrence holds at the
rows of `H_(n+1)`, `|det H_(n+1)| = |q_h / q_0| |det H_n|`. -/
theorem hankel_shift {f q : ℕ → ℝ} {h n : ℕ} (hh : 1 ≤ h) (hq0 : q 0 ≠ 0)
    (hrec : ∀ i, i < h → ∑ j ∈ Finset.range (h + 1), q j * f (n + i + h - j) = 0) :
    |(hankel f h (n + 1)).det| = |q h / q 0| * |(hankel f h n).det| := by
  obtain ⟨g, rfl⟩ : ∃ g, h = g + 1 := ⟨h - 1, by omega⟩
  set H := hankel f (g + 1) n with hH
  set a : Fin (g + 1) → ℝ := fun k => -q (g + 1 - k) / q 0 with ha
  have hrow : (∑ k, a k • H k) = fun j : Fin (g + 1) => f (n + (g + 1) + j) := by
    funext j
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, H, hankel, Matrix.of_apply, a]
    have h1 := hrec j j.isLt
    rw [Finset.sum_range_succ'] at h1
    rw [Fin.sum_univ_eq_sum_range (fun k => -q (g + 1 - k) / q 0 * f (n + k + j)),
      ← Finset.sum_range_reflect]
    have h2 : ∑ l ∈ Finset.range (g + 1),
        -q (g + 1 - (g + 1 - 1 - l)) / q 0 * f (n + (g + 1 - 1 - l) + j) =
          -(∑ l ∈ Finset.range (g + 1), q (l + 1) * f (n + j + (g + 1) - (l + 1))) / q 0 := by
      rw [neg_div, Finset.sum_div, ← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun l hl => ?_
      simp only [Finset.mem_range] at hl
      have e1 : g + 1 - (g + 1 - 1 - l) = l + 1 := by omega
      have e2 : n + (g + 1 - 1 - l) + j = n + j + (g + 1) - (l + 1) := by omega
      rw [e1, e2]
      ring
    rw [h2, div_eq_iff hq0]
    have e3 : n + j + (g + 1) - 0 = n + (g + 1) + j := by omega
    rw [e3] at h1
    linear_combination -h1
  have hmat : hankel f (g + 1) (n + 1) =
      (H.updateRow 0 (∑ k, a k • H k)).submatrix (finRotate (g + 1)) id := by
    ext i j
    simp only [Matrix.submatrix_apply, id]
    by_cases hi : i = Fin.last g
    · subst hi
      rw [finRotate_last, Matrix.updateRow_self, hrow]
      simp only [hankel, Matrix.of_apply, Fin.val_last]
      congr 1
      omega
    · have hlt : i < Fin.last g := lt_of_le_of_ne (Fin.le_last i) hi
      have hval : ((i + 1 : Fin (g + 1)) : ℕ) = i + 1 := Fin.val_add_one_of_lt hlt
      have hne : (i + 1 : Fin (g + 1)) ≠ 0 := by
        intro h0
        rw [h0, Fin.val_zero] at hval
        omega
      rw [finRotate_apply, Matrix.updateRow_ne hne]
      simp only [H, hankel, Matrix.of_apply, hval]
      congr 1
      omega
  have hdet : (hankel f (g + 1) (n + 1)).det =
      ((Equiv.Perm.sign (finRotate (g + 1)) : ℤ) : ℝ) * (a 0 * H.det) := by
    rw [hmat, Matrix.det_permute, Matrix.det_updateRow_sum, smul_eq_mul]
  have hsign : |((Equiv.Perm.sign (finRotate (g + 1)) : ℤ) : ℝ)| = 1 := by
    rcases Int.units_eq_one_or (Equiv.Perm.sign (finRotate (g + 1))) with h | h <;> simp [h]
  rw [hdet, abs_mul, abs_mul, hsign, one_mul]
  simp [a, abs_div, abs_neg]

/-- Iterating the companion shift:
`|det H_(n₀+r)| = |q_h / q_0|^r |det H_(n₀)|`. -/
theorem hankel_iterate {f q : ℕ → ℝ} {h n₀ : ℕ} (hh : 1 ≤ h) (hq0 : q 0 ≠ 0)
    (hrec : ∀ n, n₀ ≤ n → ∀ i, i < h →
      ∑ j ∈ Finset.range (h + 1), q j * f (n + i + h - j) = 0) :
    ∀ r, |(hankel f h (n₀ + r)).det| = |q h / q 0| ^ r * |(hankel f h n₀).det| := by
  intro r
  induction r with
  | zero => simp
  | succ r ih =>
    rw [← add_assoc, hankel_shift hh hq0 (hrec (n₀ + r) (by omega)), ih, pow_succ]
    ring

/-- Nonsingularity after the numerator transient: for `Q F = P` with
`Q, P` coprime, `Q(0) ≠ 0` and `n + deg Q > deg P`, the Hankel matrix
`H_n` of the coefficients of `F` is nonsingular. -/
theorem hankel_det_ne_zero {Q P : ℝ[X]} {F : PowerSeries ℝ} (hcop : IsCoprime Q P)
    (hq0 : Q.coeff 0 ≠ 0) (hF : (Q : PowerSeries ℝ) * F = P)
    {n : ℕ} (hn : P.natDegree < n + Q.natDegree) :
    (hankel (fun i => PowerSeries.coeff i F) Q.natDegree n).det ≠ 0 := by
  classical
  set h := Q.natDegree with hhdef
  set f : ℕ → ℝ := fun i => PowerSeries.coeff i F with hfdef
  have hrec : ∀ k, h ≤ k → P.natDegree < k →
      ∑ j ∈ Finset.range (h + 1), Q.coeff j * f (k - j) = 0 := by
    intro k hk hkp
    have := coeff_polyMul Q F hk
    rw [hF, Polynomial.coeff_coe, Polynomial.coeff_eq_zero_of_natDegree_lt hkp] at this
    exact this.symm
  intro hdet
  obtain ⟨v, hv0, hv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hdet
  set g : ℕ → ℝ := fun s => ∑ j : Fin h, v j * f (n + s + j) with hgdef
  have hg : ∀ s, g s = 0 := by
    intro s
    induction s using Nat.strong_induction_on with
    | _ s ih =>
      by_cases hs : s < h
      · have := congrFun hv ⟨s, hs⟩
        simp only [Matrix.mulVec, dotProduct, hankel, Matrix.of_apply, Pi.zero_apply] at this
        simp only [hgdef]
        rw [← this]
        exact Finset.sum_congr rfl fun j _ => mul_comm _ _
      · have key : ∑ l ∈ Finset.range (h + 1), Q.coeff l * g (s - l) = 0 := by
          simp only [hgdef, Finset.mul_sum]
          rw [Finset.sum_comm]
          refine Finset.sum_eq_zero fun j _ => ?_
          have := hrec (n + s + j) (by omega) (by omega)
          calc ∑ l ∈ Finset.range (h + 1), Q.coeff l * (v j * f (n + (s - l) + j))
              = v j * ∑ l ∈ Finset.range (h + 1), Q.coeff l * f (n + s + j - l) := by
                rw [Finset.mul_sum]
                refine Finset.sum_congr rfl fun l hl => ?_
                simp only [Finset.mem_range] at hl
                have e : n + (s - l) + j = n + s + j - l := by omega
                rw [e]
                ring
            _ = 0 := by rw [this, mul_zero]
        rw [Finset.sum_range_succ'] at key
        have hrest : ∑ l ∈ Finset.range h, Q.coeff (l + 1) * g (s - (l + 1)) = 0 :=
          Finset.sum_eq_zero fun l hl => by
            simp only [Finset.mem_range] at hl
            rw [ih (s - (l + 1)) (by omega), mul_zero]
        rw [hrest, zero_add, Nat.sub_zero] at key
        exact (mul_eq_zero.mp key).resolve_left hq0
  set T : PowerSeries ℝ := PowerSeries.mk fun s => f (n + s) with hT
  have hQT : ∀ r, h ≤ r → PowerSeries.coeff r ((Q : PowerSeries ℝ) * T) = 0 := by
    intro r hr
    rw [coeff_polyMul Q T hr]
    have := hrec (n + r) (by omega) (by omega)
    rw [← this]
    refine Finset.sum_congr rfl fun l hl => ?_
    simp only [Finset.mem_range] at hl
    rw [hT, PowerSeries.coeff_mk]
    congr 2
    omega
  set N := PowerSeries.trunc h ((Q : PowerSeries ℝ) * T) with hNdef
  have hN : (Q : PowerSeries ℝ) * T = N := eq_coe_trunc hQT
  set W : ℝ[X] := ∑ j : Fin h, C (v j) * X ^ (h - 1 - j) with hWdef
  have hWT : ∀ r, h - 1 ≤ r → PowerSeries.coeff r ((W : PowerSeries ℝ) * T) = 0 := by
    intro r hr
    have hcoe : (W : PowerSeries ℝ) =
        ∑ j : Fin h, PowerSeries.C (v j) * PowerSeries.X ^ (h - 1 - j) := by
      rw [hWdef, ← Polynomial.coeToPowerSeries.ringHom_apply, map_sum]
      simp
    rw [hcoe, Finset.sum_mul, map_sum]
    have hterm : ∀ j : Fin h,
        PowerSeries.coeff r (PowerSeries.C (v j) * PowerSeries.X ^ (h - 1 - j) * T) =
          v j * f (n + (r - (h - 1)) + j) := by
      intro j
      have hj := j.isLt
      rw [mul_assoc, PowerSeries.coeff_C_mul, PowerSeries.coeff_X_pow_mul', hT,
        PowerSeries.coeff_mk, ite_eq_left_of_eq_true _ _ (eq_true (by omega : h - 1 - (j : ℕ) ≤ r))]
      congr 2
      omega
    simp only [hterm]
    exact hg (r - (h - 1))
  set S := PowerSeries.trunc (h - 1) ((W : PowerSeries ℝ) * T) with hSdef
  have hS : (W : PowerSeries ℝ) * T = S := eq_coe_trunc hWT
  have hWN : W * N = Q * S := by
    rw [← Polynomial.coe_inj, Polynomial.coe_mul, Polynomial.coe_mul, ← hN, ← hS]
    ring
  set R := PowerSeries.trunc n F with hRdef
  have hFsplit : F = (R : PowerSeries ℝ) + PowerSeries.X ^ n * T := by
    ext r
    rw [map_add, Polynomial.coeff_coe, PowerSeries.coeff_trunc, PowerSeries.coeff_X_pow_mul',
      hT, PowerSeries.coeff_mk]
    split_ifs with h1 h2 h2
    · omega
    · simp
    · rw [zero_add, show n + (r - n) = r by omega]
    · omega
  have hPQ : P = Q * R + X ^ n * N := by
    rw [← Polynomial.coe_inj, Polynomial.coe_add, Polynomial.coe_mul, Polynomial.coe_mul,
      Polynomial.coe_pow, Polynomial.coe_X, ← hN, ← hF]
    conv_lhs => rw [hFsplit]
    ring
  have hcopN : IsCoprime Q N := by
    rw [hPQ, add_comm] at hcop
    exact (IsCoprime.of_add_mul_left_right hcop).of_mul_right_right
  have hdvd : Q ∣ W := hcopN.dvd_of_dvd_mul_right ⟨S, hWN⟩
  have hW0 : W ≠ 0 := by
    intro hW
    apply hv0
    funext j
    have := congrArg (fun p => Polynomial.coeff p (h - 1 - j)) hW
    simp only [hWdef, Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul_X_pow,
      Polynomial.coeff_zero] at this
    rw [Finset.sum_eq_single j] at this
    · simpa using this
    · intro b _ hb
      refine ite_eq_right_of_eq_false _ _ (eq_false fun hbj => ?_)
      apply hb
      have := b.isLt
      have := j.isLt
      ext
      omega
    · simp
  have hWdeg : W.natDegree ≤ h - 1 := by
    apply Polynomial.natDegree_sum_le_of_forall_le
    intro j _
    exact (Polynomial.natDegree_C_mul_X_pow_le _ _).trans (by omega)
  have := Polynomial.natDegree_le_of_dvd hdvd hW0
  have h1 : 1 ≤ h := by
    by_contra h0
    exact hv0 (funext fun j => absurd j.isLt (by omega))
  omega

/-! Determinant bounds from the binary prefix -/

/-- Row divisibility and Hadamard: if the entries of a nonsingular
`H_n` lie in a positive binary-ratio prefix, then
`∏ f_(n+i) ≤ |det H_n| ≤ ∏ f_(n+i) 2^(h(h-1)/2) h^(h/2)`, the
exponent `h(h-1)/2` written `∑_(j<h) j`. -/
theorem hankel_bounds {f : ℕ → ℝ} {K h n : ℕ}
    (hpos : ∀ i, i < K → 0 < f i)
    (hrat : ∀ i d, i + d < K → ∃ e ≤ d, f (i + d) = f i * 2 ^ e)
    (hn : n + 2 * h ≤ K + 1) (hdet : (hankel f h n).det ≠ 0) :
    ∏ i : Fin h, f (n + i) ≤ |(hankel f h n).det| ∧
      |(hankel f h n).det| ≤
        (∏ i : Fin h, f (n + i)) * (2 ^ (∑ j : Fin h, (j : ℕ)) * Real.sqrt h ^ h) := by
  classical
  have hex : ∀ i j : Fin h, ∃ e ≤ (j : ℕ), f (n + i + j) = f (n + i) * 2 ^ e := fun i j =>
    hrat (n + i) j (by have := i.isLt; have := j.isLt; omega)
  choose e he hfe using hex
  set D := ∏ i : Fin h, f (n + i) with hD
  have hDpos : 0 < D := Finset.prod_pos fun i _ => hpos _ (by have := i.isLt; omega)
  set Mz : Matrix (Fin h) (Fin h) ℤ := Matrix.of fun i j => 2 ^ e i j with hMz
  set N : Matrix (Fin h) (Fin h) ℝ := Matrix.of fun i j => (2 : ℝ) ^ e i j / 2 ^ (j : ℕ)
    with hN
  have hH1 : hankel f h n =
      Matrix.diagonal (fun i : Fin h => f (n + i)) * (Int.castRingHom ℝ).mapMatrix Mz := by
    ext i j
    simp [hankel, Matrix.diagonal_mul, hMz, hfe]
  have hM : (Int.castRingHom ℝ).mapMatrix Mz =
      N * Matrix.diagonal (fun j : Fin h => (2 : ℝ) ^ (j : ℕ)) := by
    ext i j
    simp [Matrix.mul_diagonal, hN, hMz]
  have hdetH : (hankel f h n).det = D * ((Mz.det : ℤ) : ℝ) := by
    rw [hH1, Matrix.det_mul, Matrix.det_diagonal, ← RingHom.map_det]
    rfl
  have hdetM : ((Mz.det : ℤ) : ℝ) = N.det * 2 ^ (∑ j : Fin h, (j : ℕ)) := by
    rw [← eq_intCast (Int.castRingHom ℝ), RingHom.map_det, hM, Matrix.det_mul,
      Matrix.det_diagonal, Finset.prod_pow_eq_pow_sum]
  have hMz0 : Mz.det ≠ 0 := by
    intro h0
    apply hdet
    rw [hdetH, h0]
    simp
  have hNle : |N.det| ≤ Real.sqrt h ^ h := by
    apply abs_det_le_sqrt_pow
    intro i j
    simp only [hN, Matrix.of_apply]
    rw [abs_of_nonneg (by positivity), div_le_one (by positivity)]
    exact pow_le_pow_right₀ (by norm_num) (he i j)
  constructor
  · rw [hdetH, abs_mul, abs_of_pos hDpos]
    have : (1 : ℝ) ≤ |((Mz.det : ℤ) : ℝ)| := by
      rw [← Int.cast_abs]
      exact_mod_cast Int.one_le_abs hMz0
    nlinarith
  · rw [hdetH, abs_mul, abs_of_pos hDpos, hdetM, abs_mul,
      abs_of_pos (by positivity : (0 : ℝ) < 2 ^ (∑ j : Fin h, (j : ℕ)))]
    apply mul_le_mul_of_nonneg_left _ hDpos.le
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_left hNle (by positivity)

/-- The quotient of the row products at `n + m` and `n` lies between
`1` and `2^(mh)`. -/
theorem rowProd_bounds {f : ℕ → ℝ} {K h n m : ℕ}
    (hpos : ∀ i, i < K → 0 < f i)
    (hrat : ∀ i d, i + d < K → ∃ e ≤ d, f (i + d) = f i * 2 ^ e)
    (hn : n + m + h ≤ K) :
    ∏ i : Fin h, f (n + i) ≤ ∏ i : Fin h, f (n + m + i) ∧
      ∏ i : Fin h, f (n + m + i) ≤ 2 ^ (m * h) * ∏ i : Fin h, f (n + i) := by
  have hex : ∀ i : Fin h, ∃ e ≤ m, f (n + m + i) = f (n + i) * 2 ^ e := by
    intro i
    obtain ⟨e, he, hfe⟩ := hrat (n + i) m (by have := i.isLt; omega)
    exact ⟨e, he, by rw [← hfe]; congr 1; omega⟩
  constructor
  · apply Finset.prod_le_prod₀ (fun i _ => (hpos _ (by have := i.isLt; omega)).le)
    intro i _
    obtain ⟨e, _, hfe⟩ := hex i
    rw [hfe]
    have := hpos (n + i) (by have := i.isLt; omega)
    have : (1 : ℝ) ≤ 2 ^ e := one_le_pow₀ (by norm_num)
    nlinarith
  · calc ∏ i : Fin h, f (n + m + i) ≤ ∏ i : Fin h, (2 ^ m * f (n + i)) := by
          apply Finset.prod_le_prod₀ (fun i _ => (hpos _ (by have := i.isLt; omega)).le)
          intro i _
          obtain ⟨e, he, hfe⟩ := hex i
          rw [hfe]
          have := hpos (n + i) (by have := i.isLt; omega)
          have : (2 : ℝ) ^ e ≤ 2 ^ m := pow_le_pow_right₀ (by norm_num) he
          nlinarith
      _ = 2 ^ (m * h) * ∏ i : Fin h, f (n + i) := by
          rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin,
            ← pow_mul]

/-! The product formula for the zeros -/

/-- The product of the moduli of the zeros is positive, and
`|q_0| = |q_h| ∏ |zeta_j|`. -/
theorem root_prod {Q : ℤ[X]} (hq0 : Q.eval 0 ≠ 0) :
    0 < rootModProd Q ∧ |(Q.coeff 0 : ℝ)| = |(Q.leadingCoeff : ℝ)| * rootModProd Q := by
  set Qc := Q.map (Int.castRingHom ℂ) with hQc
  have hinj : Function.Injective (Int.castRingHom ℂ) := Int.cast_injective
  have hsplit := Polynomial.C_leadingCoeff_mul_prod_multiset_X_sub_C
    (IsAlgClosed.card_roots_eq_natDegree (p := Qc))
  have heval := congrArg (Polynomial.eval 0) hsplit
  rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_multiset_prod,
    Multiset.map_map] at heval
  have hfun : (Polynomial.eval 0 ∘ fun a : ℂ => X - C a) = fun a => -a := by
    funext a
    simp
  rw [hfun, Multiset.prod_map_neg] at heval
  have hnorm : ∀ s : Multiset ℂ, ‖s.prod‖ = (s.map fun z => ‖z‖).prod := by
    intro s
    induction s using Multiset.induction_on with
    | empty => simp
    | cons a s ih => simp [ih]
  have hlc : Qc.leadingCoeff = (Q.leadingCoeff : ℂ) :=
    Polynomial.leadingCoeff_map_of_injective hinj Q
  have hev : Qc.eval 0 = (Q.coeff 0 : ℂ) := by
    simp [hQc, Polynomial.eval_map, Polynomial.coeff_zero_eq_eval_zero]
  have key : |(Q.coeff 0 : ℝ)| = |(Q.leadingCoeff : ℝ)| * rootModProd Q := by
    have := congrArg norm heval
    rw [norm_mul, norm_mul, norm_pow, norm_neg, norm_one, one_pow, one_mul, hnorm, hlc,
      hev] at this
    simpa [rootModProd, zeros, Complex.norm_intCast] using this.symm
  refine ⟨?_, key⟩
  have hnn : 0 ≤ rootModProd Q := by
    apply Multiset.prod_nonneg
    intro a ha
    obtain ⟨z, _, rfl⟩ := Multiset.mem_map.mp ha
    exact norm_nonneg z
  have hq : 0 < |(Q.coeff 0 : ℝ)| := by
    rw [Polynomial.coeff_zero_eq_eval_zero]
    exact abs_pos.mpr (by exact_mod_cast hq0)
  rcases hnn.lt_or_eq with h | h
  · exact h
  · rw [← h, mul_zero] at key
    linarith

/-! The pole-product bound -/

/-- The pole-product bound (4) and its normalization. -/
theorem pole_bound {P Q : ℤ[X]} {K : ℕ} {c : ℕ → ℝ} (H : Contact P Q K c) :
    poleProductBound P Q K := by
  obtain ⟨hcop, hq0, hh, hK, hc0, hrat, hdiv⟩ := H
  set h := Q.natDegree with hhdef
  set p := P.natDegree with hpdef
  set t := tIndex P Q with htdef
  set m := mIndex P Q K with hmdef
  have ht : t = p + 1 - h := rfl
  have hm : m = K - t - 2 * h + 1 := rfl
  set Qr := Q.map (Int.castRingHom ℝ) with hQr
  set Pr := P.map (Int.castRingHom ℝ) with hPr
  have hinj : Function.Injective (Int.castRingHom ℝ) := Int.cast_injective
  have hQdeg : Qr.natDegree = h := Polynomial.natDegree_map_eq_of_injective hinj Q
  have hPdeg : Pr.natDegree = p := Polynomial.natDegree_map_eq_of_injective hinj P
  have hQcoeff : ∀ j, Qr.coeff j = (Q.coeff j : ℝ) := fun j => by simp [hQr]
  have hq0' : Q.coeff 0 ≠ 0 := by rwa [Polynomial.coeff_zero_eq_eval_zero]
  have hQr0 : Qr.coeff 0 ≠ 0 := by rw [hQcoeff]; exact_mod_cast hq0'
  have hcopR : IsCoprime Qr Pr := by
    have := hcop.map (Polynomial.mapRingHom (algebraMap ℚ ℝ))
    simp only [Polynomial.coe_mapRingHom, Polynomial.map_map] at this
    have hc : (algebraMap ℚ ℝ).comp (Int.castRingHom ℚ) = Int.castRingHom ℝ :=
      RingHom.ext_int _ _
    rw [hc] at this
    exact this.symm
  have hQc : PowerSeries.constantCoeff (Qr : PowerSeries ℝ) ≠ 0 := by
    rwa [Polynomial.constantCoeff_coe]
  set F : PowerSeries ℝ := (Pr : PowerSeries ℝ) * (Qr : PowerSeries ℝ)⁻¹ with hFdef
  have hF : (Qr : PowerSeries ℝ) * F = Pr := by
    rw [hFdef, mul_comm, mul_assoc, PowerSeries.inv_mul_cancel _ hQc, mul_one]
  set f : ℕ → ℝ := fun i => PowerSeries.coeff i F with hfdef
  have hfc : ∀ i, i < K → f i = c i := by
    obtain ⟨D, hD⟩ := hdiv
    set Cp : ℝ[X] := ∑ i ∈ Finset.range K, C (c i) * X ^ i with hCp
    have h1 : (Qr : PowerSeries ℝ) * ((Cp : PowerSeries ℝ) - F) = PowerSeries.X ^ K * (D : PowerSeries ℝ) := by
      rw [mul_sub, hF, ← Polynomial.coe_mul, ← Polynomial.coe_sub, hD, Polynomial.coe_mul,
        Polynomial.coe_pow, Polynomial.coe_X]
    have hG : (Cp : PowerSeries ℝ) - F = PowerSeries.X ^ K * ((Qr : PowerSeries ℝ)⁻¹ * (D : PowerSeries ℝ)) := by
      calc (Cp : PowerSeries ℝ) - F =
            (Qr : PowerSeries ℝ)⁻¹ * ((Qr : PowerSeries ℝ) * ((Cp : PowerSeries ℝ) - F)) := by
            rw [← mul_assoc, PowerSeries.inv_mul_cancel _ hQc, one_mul]
        _ = _ := by rw [h1]; ring
    intro i hi
    have := congrArg (PowerSeries.coeff i) hG
    rw [map_sub, PowerSeries.coeff_X_pow_mul'] at this
    simp only [show ¬ K ≤ i by omega, ↓reduceIte, Polynomial.coeff_coe] at this
    have hCi : Cp.coeff i = c i := by
      simp only [hCp, Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul_X_pow]
      rw [Finset.sum_eq_single i]
      · simp
      · intro b _ hb
        simp [Ne.symm hb]
      · intro hi'
        simp only [Finset.mem_range] at hi'
        omega
    rw [hCi, sub_eq_zero] at this
    exact this.symm
  have hfpos : ∀ i, i < K → 0 < f i := fun i hi => by
    rw [hfc i hi]
    exact binary_pos hc0 hrat i hi
  have hfrat : ∀ i d, i + d < K → ∃ e ≤ d, f (i + d) = f i * 2 ^ e := by
    intro i d hid
    obtain ⟨e, he, hce⟩ := binary_ratio hc0 hrat i d hid
    exact ⟨e, he, by rw [hfc _ hid, hfc _ (by omega), hce]⟩
  have hrec : ∀ n, t ≤ n → ∀ i, i < h →
      ∑ j ∈ Finset.range (h + 1), Qr.coeff j * f (n + i + h - j) = 0 := by
    intro n hn i hi
    have := coeff_polyMul Qr F (k := n + i + h) (by rw [hQdeg]; omega)
    rw [hF, Polynomial.coeff_coe,
      Polynomial.coeff_eq_zero_of_natDegree_lt (by rw [hPdeg]; omega), hQdeg] at this
    exact this.symm
  have hiter := hankel_iterate (f := f) (q := Qr.coeff) (n₀ := t) hh hQr0 hrec m
  have hdet0 := hankel_det_ne_zero hcopR hQr0 hF (n := t) (by rw [hPdeg, hQdeg]; omega)
  rw [hQdeg] at hdet0
  have hqh : Qr.coeff h ≠ 0 := by
    rw [hQcoeff]
    have : Q.coeff h ≠ 0 := by
      rw [hhdef, ← Polynomial.leadingCoeff]
      intro h0
      rw [Polynomial.leadingCoeff_eq_zero] at h0
      rw [h0] at hq0
      simp at hq0
    exact_mod_cast this
  have hdetm : (hankel f h (t + m)).det ≠ 0 := by
    intro h0
    rw [h0, abs_zero] at hiter
    have : |Qr.coeff h / Qr.coeff 0| ^ m * |(hankel f h t).det| ≠ 0 := by
      apply mul_ne_zero (pow_ne_zero _ (abs_ne_zero.mpr (div_ne_zero hqh hQr0)))
      exact abs_ne_zero.mpr hdet0
    exact this hiter.symm
  obtain ⟨hlt, hut⟩ := hankel_bounds hfpos hfrat (n := t) (by omega) hdet0
  obtain ⟨hlm, hum⟩ := hankel_bounds hfpos hfrat (n := t + m) (by omega) hdetm
  obtain ⟨hr1, hr2⟩ := rowProd_bounds hfpos hfrat (h := h) (n := t) (m := m) (by omega)
  obtain ⟨hRpos, hRq⟩ := root_prod hq0
  set R := rootModProd Q with hRdef
  set S := ∑ j : Fin h, (j : ℕ) with hSdef
  set B : ℝ := 2 ^ S * Real.sqrt h ^ h with hBdef
  set Dt := |(hankel f h t).det| with hDt
  set Dm := |(hankel f h (t + m)).det| with hDm
  set Pt := ∏ i : Fin h, f (t + i) with hPt
  set Pm := ∏ i : Fin h, f (t + m + i) with hPm
  have hPtpos : 0 < Pt := Finset.prod_pos fun i _ => hfpos _ (by have := i.isLt; omega)
  have hDtpos : 0 < Dt := lt_of_lt_of_le hPtpos hlt
  have hBpos : 0 < B := by positivity
  have hA : |Qr.coeff h / Qr.coeff 0| = R⁻¹ := by
    rw [hQcoeff, hQcoeff, abs_div, hRq, Polynomial.leadingCoeff, ← hhdef]
    have : |(Q.coeff h : ℝ)| ≠ 0 := by
      rw [← hQcoeff]
      exact abs_ne_zero.mpr hqh
    field_simp
  rw [hA, inv_pow] at hiter
  have hRm : 0 < R ^ m := pow_pos hRpos m
  -- `R^m ≤ B`
  have hup : R ^ m ≤ B := by
    have h1 : Dt * 1 ≤ Dt * ((R ^ m)⁻¹ * B) := by
      calc Dt * 1 = Dt := mul_one _
        _ ≤ Pt * B := hut
        _ ≤ Pm * B := mul_le_mul_of_nonneg_right hr1 hBpos.le
        _ ≤ Dm * B := mul_le_mul_of_nonneg_right hlm hBpos.le
        _ = Dt * ((R ^ m)⁻¹ * B) := by rw [hiter]; ring
    have h2 := le_of_mul_le_mul_left h1 hDtpos
    rw [inv_mul_eq_div, le_div_iff₀ hRm, one_mul] at h2
    exact h2
  -- `1 ≤ R^m 2^(mh) B`
  have hlo : 1 ≤ R ^ m * (2 ^ (m * h) * B) := by
    have h1 : Dt * (R ^ m)⁻¹ ≤ Dt * (2 ^ (m * h) * B) := by
      calc Dt * (R ^ m)⁻¹ = Dm := by rw [hiter]; ring
        _ ≤ Pm * B := hum
        _ ≤ 2 ^ (m * h) * Pt * B := mul_le_mul_of_nonneg_right hr2 hBpos.le
        _ ≤ 2 ^ (m * h) * Dt * B := by
          apply mul_le_mul_of_nonneg_right _ hBpos.le
          exact mul_le_mul_of_nonneg_left hlt (by positivity)
        _ = Dt * (2 ^ (m * h) * B) := by ring
    have h2 := le_of_mul_le_mul_left h1 hDtpos
    rw [inv_le_iff_one_le_mul₀ hRm] at h2
    linarith
  -- logarithms
  have hhpos : (0 : ℝ) < h := by exact_mod_cast hh
  have hmpos : (0 : ℝ) < m := by
    have : 1 ≤ m := by omega
    exact_mod_cast this
  set L := Real.logb 2 R with hLdef
  set lh := Real.logb 2 (h : ℝ) with hlhdef
  have hS2 : (S : ℝ) * 2 = h * (h - 1) := by
    have := Finset.sum_range_id_mul_two h
    rw [← Fin.sum_univ_eq_sum_range] at this
    rw [hSdef]
    have hcast : ((∑ j : Fin h, (j : ℕ) : ℕ) : ℝ) * 2 = ((h * (h - 1) : ℕ) : ℝ) := by
      exact_mod_cast this
    rw [hcast]
    push_cast [Nat.cast_sub hh]
    ring
  have hlogB : Real.logb 2 B = S + h * (lh / 2) := by
    rw [hBdef, Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
      Real.logb_self_eq_one one_lt_two, Real.sqrt_eq_rpow,
      Real.logb_rpow_eq_mul_logb_of_pos hhpos]
    ring
  have hlog1 : (m : ℝ) * L ≤ S + h * (lh / 2) := by
    rw [← hlogB, hLdef, ← Real.logb_pow]
    exact (Real.logb_le_logb one_lt_two hRm hBpos).mpr hup
  have hlog2 : 0 ≤ (m : ℝ) * L + ((m * h : ℕ) : ℝ) + (S + h * (lh / 2)) := by
    have := Real.logb_nonneg one_lt_two hlo
    rw [Real.logb_mul hRm.ne' (by positivity), Real.logb_mul (by positivity) hBpos.ne',
      Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one one_lt_two, hlogB] at this
    rw [hLdef]
    linarith
  push_cast at hlog2
  have hRpow : R ^ ((1 : ℝ) / h) = (2 : ℝ) ^ (L / h) := by
    rw [hLdef]
    conv_lhs => rw [← Real.rpow_logb (by norm_num : (0 : ℝ) < 2) (by norm_num) hRpos]
    rw [← Real.rpow_mul (by norm_num)]
    ring_nf
  have hμ : (0 : ℝ) < 2 * m := by positivity
  have heta : eta P Q K = ((h : ℝ) - 1 + lh) / (2 * m) := rfl
  unfold poleProductBound
  rw [hRpow, heta, Real.rpow_le_rpow_left_iff one_lt_two, Real.rpow_le_rpow_left_iff one_lt_two]
  constructor
  · have e : (-(2 * (m : ℝ)) - ((h : ℝ) - 1 + lh)) / (2 * m) = -1 - ((h : ℝ) - 1 + lh) / (2 * m) := by
      rw [sub_div, neg_div, div_self hμ.ne']
    rw [← e, div_le_div_iff₀ hμ hhpos]
    nlinarith
  · rw [div_le_div_iff₀ hhpos hμ]
    nlinarith

/-! Poles of one modulus -/

/-- `n^2 ≤ 2^(n+2)`, which gives `log_2 h ≤ h/2 + 1`. -/
theorem sq_le_two_pow_add_two (n : ℕ) : n ^ 2 ≤ 2 ^ (n + 2) := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    have h1 : n < 2 ^ n := Nat.lt_two_pow_self
    have h2 : 2 ^ (n + 1 + 2) = 2 * 2 ^ (n + 2) := by ring
    have h3 : 2 ^ (n + 2) = 4 * 2 ^ n := by ring
    rw [h2]
    nlinarith

/-- The same-modulus consequence. -/
theorem same_modulus {P Q : ℤ[X]} {K : ℕ} {c : ℕ → ℝ} (H : Contact P Q K c) :
    sameModulusBound P Q K := by
  have hpb := pole_bound H
  obtain ⟨_, hq0, hh, hK, -, -, -⟩ := H
  intro hsame hδ hKδ z hz
  set h := Q.natDegree with hhdef
  set p := P.natDegree with hpdef
  set δ := max p h with hδdef
  set ρ := ‖z‖ with hρdef
  have hcard : (zeros Q).card = h := by
    simp only [zeros]
    rw [IsAlgClosed.card_roots_eq_natDegree,
      Polynomial.natDegree_map_eq_of_injective Int.cast_injective]
  have hprod : rootModProd Q = ρ ^ h := by
    simp only [rootModProd]
    rw [Multiset.map_congr rfl (fun w hw => hsame w hw z hz), Multiset.map_const',
      Multiset.prod_replicate, hcard]
  have hρ : rootModProd Q ^ ((1 : ℝ) / h) = ρ := by
    rw [hprod, one_div, Real.pow_rpow_inv_natCast (norm_nonneg _) (by omega)]
  have hδR : (2 : ℝ) ^ 24 ≤ δ := by exact_mod_cast hδ
  have hδpos : (0 : ℝ) < δ := lt_of_lt_of_le (by norm_num) hδR
  have hlog24 : (24 : ℝ) ≤ Real.logb 2 δ := by
    have := (Real.logb_le_logb one_lt_two (by norm_num) hδpos).mpr hδR
    rw [Real.logb_pow, Real.logb_self_eq_one one_lt_two] at this
    norm_num at this
    linarith
  have hK3 : 3 * δ ≤ K := by
    have : (3 * δ : ℝ) ≤ K := by
      have := mul_le_mul_of_nonneg_left hlog24 (by positivity : (0 : ℝ) ≤ δ / 8)
      linarith
    exact_mod_cast this
  have hmδ : δ ≤ mIndex P Q K := by
    have h1 := le_max_left p h
    have h2 := le_max_right p h
    have h3 := max_choice p h
    unfold mIndex tIndex
    omega
  have hhpos : (0 : ℝ) < h := by exact_mod_cast hh
  have hlh : Real.logb 2 h ≤ h / 2 + 1 := by
    have h1 : ((h ^ 2 : ℕ) : ℝ) ≤ ((2 ^ (h + 2) : ℕ) : ℝ) := by
      exact_mod_cast sq_le_two_pow_add_two h
    push_cast at h1
    have := (Real.logb_le_logb one_lt_two (by positivity) (by positivity)).mpr h1
    rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one one_lt_two] at this
    push_cast at this
    linarith
  have hhδ : (h : ℝ) ≤ δ := by exact_mod_cast le_max_right p h
  have hmR : (δ : ℝ) ≤ mIndex P Q K := by exact_mod_cast hmδ
  have heta : eta P Q K ≤ 3 / 4 := by
    unfold eta
    rw [div_le_iff₀ (by linarith)]
    linarith
  have h1 : (2 : ℝ) ^ (-(7 / 4 : ℝ)) ≤ ρ := by
    rw [← hρ]
    refine le_trans ?_ hpb.1
    apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
    linarith
  have h2 : (9 / 32 : ℝ) < (2 : ℝ) ^ (-(7 / 4 : ℝ)) := by
    have e : ((2 : ℝ) ^ (-(7 / 4 : ℝ))) ^ 4 = 1 / 128 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      rw [show (-(7 / 4 : ℝ)) * ((4 : ℕ) : ℝ) = ((-7 : ℤ) : ℝ) by push_cast; ring,
        Real.rpow_intCast]
      norm_num
    apply lt_of_pow_lt_pow_left₀ 4 (by positivity)
    rw [e]
    norm_num
  have h3 : (δ : ℝ) ^ (-(1 / 4 : ℝ)) ≤ 1 / 64 := by
    have h64 : (64 : ℝ) ≤ (δ : ℝ) ^ (1 / 4 : ℝ) := by
      have := Real.rpow_le_rpow (by norm_num) hδR (by norm_num : (0 : ℝ) ≤ 1 / 4)
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)] at this
      rw [show ((24 : ℕ) : ℝ) * (1 / 4) = ((6 : ℕ) : ℝ) by norm_num, Real.rpow_natCast] at this
      linarith
    rw [Real.rpow_neg hδpos.le]
    calc ((δ : ℝ) ^ (1 / 4 : ℝ))⁻¹ ≤ (64 : ℝ)⁻¹ := inv_anti₀ (by norm_num) h64
      _ = 1 / 64 := by norm_num
  linarith

/-- L857: the pole-product bound and its same-modulus consequence. -/
theorem claim : statement := fun _P _Q _K _c H => ⟨pole_bound H, same_modulus H⟩

end Collatz.L857
