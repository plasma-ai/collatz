/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Covol.lean -- the complete pair
lattice covolume of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* The pair lattice `pairModule` is the integer kernel of the contact matrix `Amat` in its
  `Q`-coordinates (`pairEquiv`, `contact_eq_ker`), of rank `R_k` (`pair_rank`).
* For any basis, a unimodular completion gives `det(A A^t) = gram * det(N)^2` with `N` the
  product of `A` and the completion (`det_identity`); the rows of `N` agree modulo two
  (all entries of `A` are odd), so `4^(rho-1)` divides `det(N)^2`, and `det(A A^t)` is at
  most `(2^k+2)^(2 rho)` (`A_quad`, `A_gram_le`). This gives the `Q`-coordinate bound.
* Restoring `R` is the low convolution `Phi1`, of squared norm at most `(h+1)^2`
  (`Phi_quad`); `det_gram_le` bounds the complete pair Gram determinant
  (`gram_split`, `covol_main`) and the logarithm gives `covolPart_proof`.
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Circ
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Lat

namespace Collatz.L11745

open Polynomial Matrix

theorem two_pow_ge (k : ℕ) (hk : 3 ≤ k) : 2 * k + 22 ≤ 2 ^ (2 * k - 1) := by
  induction k, hk using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    have : 2 * (n + 1) - 1 = (2 * n - 1) + 2 := by omega
    rw [this, pow_add]
    omega

theorem c_ge_h (k : ℕ) (hk : 3 ≤ k) : 2 * k + 21 ≤ c k := by
  have h1 := two_pow_ge k hk
  have h2 : c k = 2 ^ (2 * k - 1) - 1 := by
    have e : T k = 2 * c k + 1 := T_eq_two_c k (by omega)
    have e2 : T k = 2 ^ (2 * k) - 1 := rfl
    have e3 : 2 ^ (2 * k) = 2 * 2 ^ (2 * k - 1) := by
      rw [← pow_succ']; congr 1; omega
    omega
  omega

theorem h_lt_T (k : ℕ) (hk : 3 ≤ k) : h k < T k := by
  have := c_ge_h k hk
  have := T_eq_two_c k (by omega)
  unfold h; omega

theorem Rk_add_rho (k : ℕ) (hk : 3 ≤ k) : Rk k + rho k = h k + 1 := by
  have := c_ge_h k hk
  have := T_eq_two_c k (by omega)
  have := h_lt_T k hk
  unfold Rk rho h at *; omega

/-- The integer contact matrix at grade `h`: rows `i = h, ..., T-1`, columns `j = 0, ..., h`,
entries `epsilon_(i-j)`. -/
noncomputable def Amat (k : ℕ) (α : GaloisField 2 (2 * k)) :
    Matrix (Fin (rho k)) (Fin (h k + 1)) ℤ :=
  Matrix.of fun r j => L10758.eps (2 * k) α (h k + r - j)

theorem mem_contact_iff (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (q : Fin (h k + 1) → ℤ) :
    q ∈ L10758.contactModule (2 * k) α (h k) ↔ Amat k α *ᵥ q = 0 := by
  rw [L10758.K_mem_iff (2 * k) α (h k) (h_lt_T k hk) q]
  constructor
  · intro H
    ext r
    have := H (h k + r) (by omega) (by have := r.2; unfold rho T at this; omega)
    simp only [Amat, Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply]
    rw [← this]
    exact Finset.sum_congr rfl fun j _ => mul_comm _ _
  · intro H i hi1 hi2
    have hr : i - h k < rho k := by unfold rho T; omega
    have := congrFun H ⟨i - h k, hr⟩
    simp only [Amat, Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply] at this
    have e : h k + (i - h k) = i := by omega
    simp only [e] at this
    rw [← this]
    exact Finset.sum_congr rfl fun j _ => mul_comm _ _


theorem eF_sub (k : ℕ) (α : GaloisField 2 (2 * k)) [NeZero (T k)] (i j : Fin (T k))
    (hji : j.val ≤ i.val) : eF k α (i - j) = L10758.eps (2 * k) α (i.val - j.val) := by
  unfold eF
  rw [Fin.coe_sub_iff_le.mpr hji]

/-- The vector `y` placed on the rows `h, ..., T-1`. -/
noncomputable def xext (k : ℕ) (y : Fin (rho k) → ℝ) : Fin (T k) → ℝ :=
  fun i => if hi : h k ≤ i.val then y ⟨i.val - h k, by have := i.2; unfold rho; omega⟩ else 0

theorem Aty_eq (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k)) [NeZero (T k)]
    (y : Fin (rho k) → ℝ) (j : Fin (h k + 1)) :
    ∑ r : Fin (rho k), (Amat k α r j : ℝ) * y r =
      ∑ i : Fin (T k), xext k y i *
        (eF k α (i - ⟨j.val, by have := j.2; have := h_lt_T k hk; omega⟩) : ℝ) := by
  set jj : Fin (T k) := ⟨j.val, by have := j.2; have := h_lt_T k hk; omega⟩ with hjj
  have hT : T k = h k + rho k := by unfold rho; have := h_lt_T k hk; omega
  set X : ℕ → ℝ := fun n => if hn : n < rho k then y ⟨n, hn⟩ else 0 with hX
  have e1 : ∀ i : Fin (T k), xext k y i * (eF k α (i - jj) : ℝ) =
      if h k ≤ i.val then X (i.val - h k) * (L10758.eps (2 * k) α (i.val - j.val) : ℝ) else 0 := by
    intro i
    by_cases hi : h k ≤ i.val
    · have hr : i.val - h k < rho k := by have := i.2; unfold rho; omega
      have hji : jj.val ≤ i.val := by have := j.2; simp only [hjj]; omega
      simp only [xext, hi, ↓reduceDIte, ↓reduceIte, hX, hr, eF_sub k α i jj hji]
      rfl
    · simp [xext, hi]
  simp_rw [e1]
  rw [Fin.sum_univ_eq_sum_range (fun n => if h k ≤ n then X (n - h k) *
      (L10758.eps (2 * k) α (n - j.val) : ℝ) else 0) (T k), hT, Finset.sum_range_add]
  have e2 : ∑ n ∈ Finset.range (h k), (if h k ≤ n then X (n - h k) *
      (L10758.eps (2 * k) α (n - j.val) : ℝ) else 0) = 0 := by
    refine Finset.sum_eq_zero fun n hn => ?_
    have := Finset.mem_range.mp hn
    simp [show ¬ (h k ≤ n) by omega]
  rw [e2, zero_add]
  rw [← Fin.sum_univ_eq_sum_range (fun n => if h k ≤ h k + n then X (h k + n - h k) *
      (L10758.eps (2 * k) α (h k + n - j.val) : ℝ) else 0) (rho k)]
  refine Finset.sum_congr rfl fun r _ => ?_
  simp [Amat, hX, r.2]
  ring


theorem xext_sq (k : ℕ) (hk : 3 ≤ k) (y : Fin (rho k) → ℝ) :
    ∑ i : Fin (T k), xext k y i ^ 2 = ∑ r : Fin (rho k), y r ^ 2 := by
  have hT : T k = h k + rho k := by unfold rho; have := h_lt_T k hk; omega
  set X : ℕ → ℝ := fun n => if hn : n < rho k then y ⟨n, hn⟩ else 0 with hX
  have e1 : ∀ i : Fin (T k), xext k y i ^ 2 = if h k ≤ i.val then X (i.val - h k) ^ 2 else 0 := by
    intro i
    by_cases hi : h k ≤ i.val
    · have hr : i.val - h k < rho k := by have := i.2; unfold rho; omega
      simp only [xext, hi, ↓reduceDIte, ↓reduceIte, hX, hr]
    · simp [xext, hi]
  simp_rw [e1]
  rw [Fin.sum_univ_eq_sum_range (fun n => if h k ≤ n then X (n - h k) ^ 2 else 0) (T k), hT,
    Finset.sum_range_add]
  have e2 : ∑ n ∈ Finset.range (h k), (if h k ≤ n then X (n - h k) ^ 2 else 0) = 0 := by
    refine Finset.sum_eq_zero fun n hn => ?_
    have := Finset.mem_range.mp hn
    simp [show ¬ (h k ≤ n) by omega]
  rw [e2, zero_add]
  rw [← Fin.sum_univ_eq_sum_range (fun n => if h k ≤ h k + n then X (h k + n - h k) ^ 2 else 0)
    (rho k)]
  refine Finset.sum_congr rfl fun r _ => ?_
  simp [hX, r.2]

theorem A_quad (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x)
    (y : Fin (rho k) → ℝ) :
    ∑ j : Fin (h k + 1), (∑ r : Fin (rho k), (Amat k α r j : ℝ) * y r) ^ 2 ≤
      ((2 : ℝ) ^ k + 2) ^ 2 * ∑ r, y r ^ 2 := by
  have : NeZero (T k) := ⟨(T_pos k (by omega)).ne'⟩
  have hjT : ∀ j : Fin (h k + 1), j.val < T k := fun j => by
    have := j.2; have := h_lt_T k hk; omega
  have e : ∀ j : Fin (h k + 1), ∑ r : Fin (rho k), (Amat k α r j : ℝ) * y r =
      ∑ i : Fin (T k), xext k y i * (eF k α (i - ⟨j.val, hjT j⟩) : ℝ) :=
    fun j => Aty_eq k hk α y j
  simp_rw [e]
  have h1 := circ_quad k (by omega) α hα (xext k y)
  rw [xext_sq k hk] at h1
  refine le_trans ?_ h1
  set S : Fin (T k) → ℝ := fun j => (∑ i : Fin (T k), xext k y i * (eF k α (i - j) : ℝ)) ^ 2 with hS
  have : ∑ j : Fin (h k + 1), S ⟨j.val, hjT j⟩ ≤ ∑ j : Fin (T k), S j := by
    have hinj : Function.Injective (fun j : Fin (h k + 1) => (⟨j.val, hjT j⟩ : Fin (T k))) :=
      fun a b hab => Fin.ext (by simpa using congrArg Fin.val hab)
    calc ∑ j : Fin (h k + 1), S ⟨j.val, hjT j⟩
        = ∑ j ∈ Finset.univ.image (fun j : Fin (h k + 1) => (⟨j.val, hjT j⟩ : Fin (T k))), S j := by
          rw [Finset.sum_image (fun a _ b _ hab => hinj hab)]
      _ ≤ ∑ j : Fin (T k), S j :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
            (fun j _ _ => sq_nonneg _)
  exact this

theorem A_gram_le (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) :
    ((Amat k α).map (Int.cast : ℤ → ℝ) * ((Amat k α).map (Int.cast : ℤ → ℝ))ᵀ).det ≤
      (((2 : ℝ) ^ k + 2) ^ 2) ^ rho k := by
  have := det_le_of_quad_le (Matrix.posSemidef_self_mul_conjTranspose
    ((Amat k α).map (Int.cast : ℤ → ℝ))) (((2 : ℝ) ^ k + 2) ^ 2) (fun y => by
    rw [Matrix.conjTranspose_eq_transpose_of_trivial, quad_gram]
    have := A_quad k hk α hα y
    simpa [dotProduct, Matrix.mulVec, sq, Matrix.transpose_apply] using this)
  simpa using this


theorem c_eq_b (k : ℕ) (_hk : 3 ≤ k) : L10758.c (2 * k) + 1 + (2 * k + 20) = h k := by
  unfold h c
  omega

theorem A_gram_pos (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) :
    0 < (Amat k α * (Amat k α)ᵀ).det := by
  have hrank := L10758.contactRank_proof (2 * k) (by omega) α hα (2 * k + 20) (by omega) (h k)
    (c_eq_b k hk) (h_lt_T k hk)
  have hA : (Amat k α).map (Int.cast : ℤ → ℚ) = L10758.contactMatrix (2 * k) α (h k) := rfl
  have hr0 : (L10758.contactMatrix (2 * k) α (h k)).rank =
      Fintype.card (Fin (L10758.T (2 * k) - h k)) := by
    unfold L10758.contactRank at hrank
    rw [hrank]
    simp
  have hr : ((Amat k α).map (Int.cast : ℤ → ℚ)).rank = Fintype.card (Fin (rho k)) := by
    rw [hA]; exact hr0
  have hLI : LinearIndependent ℚ ((Amat k α).map (Int.cast : ℤ → ℚ)).row := by
    rw [linearIndependent_iff_card_eq_finrank_span, ← hr, Set.finrank,
      Matrix.rank_eq_finrank_span_row]
  have hpd := Matrix.PosDef.mul_conjTranspose_self ((Amat k α).map (Int.cast : ℤ → ℚ))
    (Matrix.vecMul_injective_iff.mpr hLI)
  have hdet := hpd.det_pos
  rw [Matrix.conjTranspose_eq_transpose_of_trivial] at hdet
  have e : (((Amat k α * (Amat k α)ᵀ).det : ℤ) : ℚ) =
      ((Amat k α).map (Int.cast : ℤ → ℚ) * ((Amat k α).map (Int.cast : ℤ → ℚ))ᵀ).det := by
    have := RingHom.map_det (Int.castRingHom ℚ) (Amat k α * (Amat k α)ᵀ)
    have e2 : (Amat k α * (Amat k α)ᵀ).map (Int.cast : ℤ → ℚ) =
        (Amat k α).map (Int.cast : ℤ → ℚ) * ((Amat k α).map (Int.cast : ℤ → ℚ))ᵀ := by
      rw [← Matrix.transpose_map]; exact Matrix.map_mul (f := Int.castRingHom ℚ)
    simpa [e2] using this
  rw [← e] at hdet
  exact_mod_cast hdet


theorem pairR_coeff (k : ℕ) (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) (i : ℕ) :
    (pairR k v).coeff i = if hi : i < h k then v (Sum.inr ⟨i, hi⟩) else 0 := by
  simp only [pairR, finsetSum_coeff, coeff_C_mul, coeff_X_pow, mul_ite, mul_one, mul_zero]
  split_ifs with hi
  · rw [Finset.sum_eq_single (⟨i, hi⟩ : Fin (h k))]
    · simp
    · intro j _ hj
      have : ¬ (i = (j : ℕ)) := fun e => hj (Fin.ext e.symm)
      simp [this]
    · simp
  · refine Finset.sum_eq_zero fun j _ => ?_
    have : ¬ (i = (j : ℕ)) := by have := j.2; omega
    simp [this]

theorem pairR_degree (k : ℕ) (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) : (pairR k v).degree < h k :=
  degree_sum_fin_lt _

theorem pairQ_eq (k : ℕ) (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) :
    pairQ k v = L10758.qpoly (h k) (fun j => v (Sum.inl j)) := rfl

/-- The `Q`-coordinates of a pair. -/
def piQ (k : ℕ) : (Fin (h k + 1) ⊕ Fin (h k) → ℤ) →ₗ[ℤ] (Fin (h k + 1) → ℤ) :=
  LinearMap.funLeft ℤ ℤ Sum.inl

theorem piQ_apply (k : ℕ) (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) :
    piQ k v = fun j => v (Sum.inl j) := rfl

theorem pair_mem_contact (k : ℕ) (α : GaloisField 2 (2 * k))
    (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) (hv : v ∈ pairModule k α) :
    piQ k v ∈ L10758.contactModule (2 * k) α (h k) :=
  ⟨pairR k v, pairR_degree k v, hv⟩

theorem piQ_injective (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k)) :
    Function.Injective ((piQ k).comp (pairModule k α).subtype) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro v hv
  have hQ : ∀ j, (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) (Sum.inl j) = 0 := fun j => by
    have := congrFun hv j
    simpa [piQ_apply] using this
  have hd : (X ^ T k : ℤ[X]) ∣ pairQ k v * L10758.G (2 * k) α - pairR k v := v.2
  have hq0 : pairQ k v = 0 := by
    simp [pairQ, hQ]
  rw [hq0, zero_mul, zero_sub, dvd_neg] at hd
  have hR0 : pairR k v = 0 := by
    by_contra hne
    have := Polynomial.degree_le_of_dvd hd hne
    rw [degree_X_pow] at this
    have h1 := pairR_degree k v
    have h2 := h_lt_T k hk
    have h3 : ((T k : ℕ) : WithBot ℕ) < ((h k : ℕ) : WithBot ℕ) := lt_of_le_of_lt this h1
    have h4 : T k < h k := by exact_mod_cast h3
    omega
  apply Subtype.ext
  funext a
  rcases a with j | i
  · exact hQ j
  · have := pairR_coeff k v i
    rw [hR0, coeff_zero] at this
    simpa [i.2] using this.symm


theorem piQ_surj (k : ℕ) (α : GaloisField 2 (2 * k)) (q : Fin (h k + 1) → ℤ)
    (hq : q ∈ L10758.contactModule (2 * k) α (h k)) :
    ∃ v : pairModule k α, piQ k (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) = q := by
  obtain ⟨R, hR, hd⟩ := hq
  set v : Fin (h k + 1) ⊕ Fin (h k) → ℤ := Sum.elim q (fun r => R.coeff r) with hv
  have hR' : pairR k v = R := by
    ext i
    rw [pairR_coeff]
    by_cases hi : i < h k
    · simp [hi, hv]
    · rw [dif_neg hi, coeff_eq_zero_of_degree_lt]
      exact lt_of_lt_of_le hR (by exact_mod_cast (by omega : h k ≤ i))
  refine ⟨⟨v, ?_⟩, rfl⟩
  show (X ^ T k : ℤ[X]) ∣ pairQ k v * L10758.G (2 * k) α - pairR k v
  rw [hR']
  exact hd

/-- The pair lattice is isomorphic to the `Q`-coordinate contact lattice. -/
noncomputable def pairEquiv (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k)) :
    pairModule k α ≃ₗ[ℤ] L10758.contactModule (2 * k) α (h k) :=
  LinearEquiv.ofBijective
    (LinearMap.codRestrict (L10758.contactModule (2 * k) α (h k))
      ((piQ k).comp (pairModule k α).subtype) (fun v => pair_mem_contact k α v v.2))
    ⟨fun a b hab => piQ_injective k hk α (congrArg Subtype.val hab),
     fun q => by
       obtain ⟨v, hv⟩ := piQ_surj k α q.1 q.2
       exact ⟨v, Subtype.ext hv⟩⟩

theorem pairEquiv_apply (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k)) (v : pairModule k α) :
    ((pairEquiv k hk α v : L10758.contactModule (2 * k) α (h k)) : Fin (h k + 1) → ℤ) =
      fun j => (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) (Sum.inl j) := rfl

theorem pair_rank (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) :
    Module.finrank ℤ (pairModule k α) = Rk k := by
  rw [(pairEquiv k hk α).finrank_eq]
  have := L10758.kernelRank_proof (2 * k) (by omega) α hα (2 * k + 20) (by omega) (h k)
    (c_eq_b k hk) (h_lt_T k hk)
  unfold L10758.kernelRank at this
  rw [this]
  unfold Rk
  omega

theorem contact_eq_ker (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k)) :
    L10758.contactModule (2 * k) α (h k) = LinearMap.ker (Amat k α).mulVecLin := by
  ext q
  rw [mem_contact_iff k hk α q, LinearMap.mem_ker, Matrix.mulVecLin_apply]

/-- The row-by-row low convolution: `R_r = sum_(j <= r) epsilon_(r-j) q_j`. -/
noncomputable def Phi1 (k : ℕ) (α : GaloisField 2 (2 * k)) :
    Matrix (Fin (h k)) (Fin (h k + 1)) ℤ :=
  Matrix.of fun r j => if j.val ≤ r.val then L10758.eps (2 * k) α (r.val - j.val) else 0

theorem pair_R_eq (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) (hv : v ∈ pairModule k α) (r : Fin (h k)) :
    v (Sum.inr r) = ∑ j : Fin (h k + 1), Phi1 k α r j * v (Sum.inl j) := by
  have hd : (X ^ T k : ℤ[X]) ∣ pairQ k v * L10758.G (2 * k) α - pairR k v := hv
  have hrT : r.val < T k := by have := r.2; have := h_lt_T k hk; omega
  have h1 := (X_pow_dvd_iff.mp hd) r.val hrT
  rw [coeff_sub, pairR_coeff, dif_pos r.2, sub_eq_zero] at h1
  have h2 := L10758.coeff_mul_G (RingHom.id ℤ) (2 * k) α (pairQ k v) r.val hrT
  rw [Polynomial.map_id] at h2
  rw [pairQ_eq] at h2
  simp only [RingHom.id_apply] at h2
  have h3 : v (Sum.inr r) = ∑ x ∈ Finset.range (r.val + 1),
      (L10758.qpoly (h k) (fun j => v (Sum.inl j))).coeff x * L10758.eps (2 * k) α (r.val - x) :=
    h1.symm.trans h2
  refine h3.trans ?_
  have hrh : r.val + 1 ≤ h k + 1 := by have := r.2; omega
  have h4 : ∑ j : Fin (h k + 1), Phi1 k α r j * v (Sum.inl j) =
      ∑ x ∈ Finset.range (h k + 1), (if x ≤ r.val then L10758.eps (2 * k) α (r.val - x) else 0) *
        (L10758.qpoly (h k) (fun j => v (Sum.inl j))).coeff x := by
    rw [← Fin.sum_univ_eq_sum_range (fun x => (if x ≤ r.val then L10758.eps (2 * k) α (r.val - x)
      else 0) * (L10758.qpoly (h k) (fun j => v (Sum.inl j))).coeff x) (h k + 1)]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [Phi1, Matrix.of_apply, L10758.qpoly_coeff, j.2, ↓reduceDIte]
  rw [h4, ← Finset.sum_subset (Finset.range_subset_range.mpr hrh)]
  · refine Finset.sum_congr rfl fun x hx => ?_
    have := Finset.mem_range.mp hx
    simp [show x ≤ r.val by omega, mul_comm]
  · intro x _ hx
    have : ¬ x ≤ r.val := by have := Finset.mem_range.not.mp hx; omega
    simp [this]


theorem eps_sq (r : ℕ) (α : GaloisField 2 r) (j : ℕ) :
    L10758.eps r α j * L10758.eps r α j = 1 := by
  unfold L10758.eps
  rw [← pow_add, ← two_mul, pow_mul]; simp

theorem eps_odd (r : ℕ) (α : GaloisField 2 r) (j : ℕ) : Odd (L10758.eps r α j) :=
  ⟨-(L10758.ub r α j : ℤ), by rw [L10758.eps_eq]; ring⟩

theorem Phi_quad (k : ℕ) (α : GaloisField 2 (2 * k)) (y : Fin (h k + 1) → ℝ) :
    ((Phi1 k α).map (Int.cast : ℤ → ℝ) *ᵥ y) ⬝ᵥ ((Phi1 k α).map (Int.cast : ℤ → ℝ) *ᵥ y) ≤
      (((h k : ℝ) + 1) ^ 2) * (y ⬝ᵥ y) := by
  have hrow : ∀ r : Fin (h k), (((Phi1 k α).map (Int.cast : ℤ → ℝ) *ᵥ y) r) ^ 2 ≤
      ((h k : ℝ) + 1) * (y ⬝ᵥ y) := by
    intro r
    have hcs := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin (h k + 1)))
      (fun j => ((Phi1 k α r j : ℤ) : ℝ)) y
    have hsq : ∀ j, ((Phi1 k α r j : ℤ) : ℝ) ^ 2 ≤ 1 := by
      intro j
      simp only [Phi1, Matrix.of_apply]
      split_ifs
      · have := eps_sq (2 * k) α (r.val - j.val)
        have h' : ((L10758.eps (2 * k) α (r.val - j.val) : ℤ) : ℝ) ^ 2 = 1 := by
          rw [sq]; exact_mod_cast this
        exact h'.le
      · simp
    have h1 : ∑ j, ((Phi1 k α r j : ℤ) : ℝ) ^ 2 ≤ (h k : ℝ) + 1 := by
      calc ∑ j, ((Phi1 k α r j : ℤ) : ℝ) ^ 2 ≤ ∑ _j : Fin (h k + 1), (1 : ℝ) :=
            Finset.sum_le_sum fun j _ => hsq j
        _ = (h k : ℝ) + 1 := by simp
    have h2 : (∑ j, ((Phi1 k α r j : ℤ) : ℝ) * y j) ^ 2 ≤ ((h k : ℝ) + 1) * ∑ j, y j ^ 2 :=
      hcs.trans (mul_le_mul_of_nonneg_right h1 (Finset.sum_nonneg fun j _ => sq_nonneg _))
    simpa [Matrix.mulVec, dotProduct, sq] using h2
  calc _ = ∑ r : Fin (h k), (((Phi1 k α).map (Int.cast : ℤ → ℝ) *ᵥ y) r) ^ 2 := by
        simp [dotProduct, sq]
    _ ≤ ∑ _r : Fin (h k), ((h k : ℝ) + 1) * (y ⬝ᵥ y) := Finset.sum_le_sum fun r _ => hrow r
    _ = (h k : ℝ) * (((h k : ℝ) + 1) * (y ⬝ᵥ y)) := by simp
    _ ≤ (((h k : ℝ) + 1) ^ 2) * (y ⬝ᵥ y) := by
        have : 0 ≤ y ⬝ᵥ y := Finset.sum_nonneg fun i _ => mul_self_nonneg (y i)
        nlinarith [this, sq_nonneg ((h k : ℝ))]

theorem det_gram_posdef {m r : ℕ} (B : Matrix (Fin m) (Fin m ⊕ Fin r) ℤ)
    (F : Matrix (Fin r) (Fin m ⊕ Fin r) ℤ)
    (hV : IsUnit (Matrix.fromRows B F).det) :
    ((B.map (Int.cast : ℤ → ℝ)) * (B.map (Int.cast : ℤ → ℝ))ᵀ).PosDef := by
  have hVr : IsUnit ((Matrix.fromRows B F).map (Int.cast : ℤ → ℝ)) := by
    rw [Matrix.isUnit_iff_isUnit_det]
    have := RingHom.map_det (Int.castRingHom ℝ) (Matrix.fromRows B F)
    simp only [eq_intCast] at this
    have h2 : IsUnit (((Matrix.fromRows B F).det : ℤ) : ℝ) := hV.map (Int.castRingHom ℝ)
    simpa [this] using h2
  have hinj := Matrix.vecMul_injective_iff_isUnit.mpr hVr
  have := Matrix.PosDef.mul_conjTranspose_self (B.map (Int.cast : ℤ → ℝ)) (by
    intro y z hyz
    have h1 : Sum.elim y 0 ᵥ* ((Matrix.fromRows B F).map (Int.cast : ℤ → ℝ)) =
        Sum.elim z 0 ᵥ* ((Matrix.fromRows B F).map (Int.cast : ℤ → ℝ)) := by
      rw [Matrix.fromRows_map, Matrix.sumElim_vecMul_fromRows, Matrix.sumElim_vecMul_fromRows]
      simp [hyz]
    have h2 := hinj h1
    funext i
    exact congrFun h2 (Sum.inl i))
  rwa [Matrix.conjTranspose_eq_transpose_of_trivial] at this


theorem gram_split (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k)) {m : ℕ}
    (b : Fin m → pairModule k α) :
    (Matrix.of fun i j : Fin m => ∑ t, (((b i : pairModule k α) :
        Fin (h k + 1) ⊕ Fin (h k) → ℤ) t : ℝ) * (((b j : pairModule k α) :
        Fin (h k + 1) ⊕ Fin (h k) → ℤ) t : ℝ)) =
      (Matrix.of fun i t => (((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ)
          (Sum.inl t) : ℝ)) * (Matrix.of fun i t => (((b i : pairModule k α) :
          Fin (h k + 1) ⊕ Fin (h k) → ℤ) (Sum.inl t) : ℝ))ᵀ +
      ((Matrix.of fun i t => (((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ)
          (Sum.inl t) : ℝ)) * ((Phi1 k α).map (Int.cast : ℤ → ℝ))ᵀ) *
      ((Matrix.of fun i t => (((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ)
          (Sum.inl t) : ℝ)) * ((Phi1 k α).map (Int.cast : ℤ → ℝ))ᵀ)ᵀ := by
  ext i j
  have hR : ∀ i : Fin m, ∀ r : Fin (h k), (((b i : pairModule k α) :
      Fin (h k + 1) ⊕ Fin (h k) → ℤ) (Sum.inr r) : ℝ) =
      ∑ t, (((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ) (Sum.inl t) : ℝ) *
        ((Phi1 k α r t : ℤ) : ℝ) := by
    intro i r
    have := pair_R_eq k hk α (b i : pairModule k α) (b i).2 r
    rw [this]
    push_cast
    exact Finset.sum_congr rfl fun t _ => mul_comm _ _
  simp only [Matrix.of_apply, Matrix.add_apply, Matrix.mul_apply, Matrix.transpose_apply,
    Matrix.map_apply, Fintype.sum_sum_type]
  congr 1
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [hR i r, hR j r]


theorem two_pow_dvd_det' {n : ℕ} (N : Matrix (Fin n) (Fin n) ℤ)
    (h : ∀ i i' j, 2 ∣ N i j - N i' j) : 2 ^ (n - 1) ∣ N.det := by
  cases n with
  | zero => simp
  | succ r => exact two_pow_dvd_det N (fun i j => h i 0 j)

theorem cast_det_gram {a b : Type} [Fintype a] [Fintype b] [DecidableEq a] (B : Matrix a b ℤ) :
    (((B * Bᵀ).det : ℤ) : ℝ) =
      ((B.map (Int.cast : ℤ → ℝ)) * (B.map (Int.cast : ℤ → ℝ))ᵀ).det := by
  have := RingHom.map_det (Int.castRingHom ℝ) (B * Bᵀ)
  have e2 : (B * Bᵀ).map (Int.cast : ℤ → ℝ) =
      B.map (Int.cast : ℤ → ℝ) * (B.map (Int.cast : ℤ → ℝ))ᵀ := by
    rw [← Matrix.transpose_map]; exact Matrix.map_mul (f := Int.castRingHom ℝ)
  simpa [e2] using this

theorem final_ineq (k : ℕ) (hk : 1 ≤ k) (ρ : ℕ) (hρ : 1 ≤ ρ) (g : ℝ)
    (hg : g * 4 ^ (ρ - 1) ≤ (((2 : ℝ) ^ k + 2) ^ 2) ^ ρ) :
    g ≤ 4 * ((2 : ℝ) ^ (k - 1) + 1) ^ (2 * ρ) := by
  have h2k : (2 : ℝ) ^ k + 2 = 2 * ((2 : ℝ) ^ (k - 1) + 1) := by
    have : (2 : ℝ) ^ k = 2 * 2 ^ (k - 1) := by
      rw [← pow_succ']; congr 1; omega
    rw [this]; ring
  rw [h2k] at hg
  have e1 : (((2 : ℝ) * ((2 : ℝ) ^ (k - 1) + 1)) ^ 2) ^ ρ =
      4 * 4 ^ (ρ - 1) * ((2 : ℝ) ^ (k - 1) + 1) ^ (2 * ρ) := by
    have : (4 : ℝ) ^ ρ = 4 * 4 ^ (ρ - 1) := by
      rw [← pow_succ']; congr 1; omega
    have h5 : (4 : ℝ) ^ ρ = 2 ^ (2 * ρ) := by rw [pow_mul]; norm_num
    rw [← this, h5, ← pow_mul, mul_pow]
  rw [e1] at hg
  have h4 : (0 : ℝ) < 4 ^ (ρ - 1) := by positivity
  have : g * 4 ^ (ρ - 1) ≤ (4 * ((2 : ℝ) ^ (k - 1) + 1) ^ (2 * ρ)) * 4 ^ (ρ - 1) := by
    calc g * 4 ^ (ρ - 1) ≤ _ := hg
      _ = _ := by ring
  exact le_of_mul_le_mul_right this h4


theorem covol_main_aux (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) {m : ℕ} (hm : m = Rk k)
    (b : Module.Basis (Fin m) ℤ (pairModule k α)) :
    gramDet (fun i => ((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ)) ≤
      (1 + ((h k : ℝ) + 1) ^ 2) ^ m * (4 * ((2 : ℝ) ^ (k - 1) + 1) ^ (2 * rho k)) := by
  set b₁ : Module.Basis (Fin m) ℤ (LinearMap.ker (Amat k α).mulVecLin) :=
    (b.map (pairEquiv k hk α)).map (LinearEquiv.ofEq _ _ (contact_eq_ker k hk α)) with hb₁
  have hb₁' : ∀ i, ((b₁ i : LinearMap.ker (Amat k α).mulVecLin) : Fin (h k + 1) → ℤ) =
      fun t => ((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ) (Sum.inl t) := fun i => rfl
  obtain ⟨r, e, f, hunit⟩ := exists_complete (Amat k α) b₁
  have hcard := Fintype.card_congr e
  simp only [Fintype.card_sum, Fintype.card_fin] at hcard
  have hr : r = rho k := by have := Rk_add_rho k hk; omega
  subst hr
  set Bz : Matrix (Fin m) (Fin (h k + 1)) ℤ :=
    Matrix.of fun i t => ((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ) (Sum.inl t)
    with hBz
  set B' : Matrix (Fin m) (Fin m ⊕ Fin (rho k)) ℤ := Bz.submatrix id e with hB'
  set F' : Matrix (Fin (rho k)) (Fin m ⊕ Fin (rho k)) ℤ := Matrix.of fun s c => f s (e c) with hF'
  set A' : Matrix (Fin (rho k)) (Fin m ⊕ Fin (rho k)) ℤ := (Amat k α).submatrix id e with hA'
  have hV : IsUnit (Matrix.fromRows B' F').det := by
    have : Matrix.fromRows B' F' = Matrix.of (fun a c : Fin m ⊕ Fin (rho k) =>
        (Sum.elim (fun i => ((b₁ i : LinearMap.ker (Amat k α).mulVecLin) : Fin (h k + 1) → ℤ)) f a)
          (e c)) := by
      ext a c
      rcases a with i | s
      · simp [Matrix.fromRows_apply_inl, hB', hBz, hb₁']
      · simp [Matrix.fromRows_apply_inr, hF']
    rw [this]; exact hunit
  have hAB : A' * B'ᵀ = 0 := by
    ext i j
    simp only [Matrix.mul_apply, Matrix.transpose_apply, hA', hB', Matrix.submatrix_apply,
      id_eq, Matrix.zero_apply]
    rw [Equiv.sum_comp e (fun t => Amat k α i t * Bz j t)]
    have h0 := (b₁ j).2
    rw [LinearMap.mem_ker, Matrix.mulVecLin_apply] at h0
    have := congrFun h0 i
    simpa [Matrix.mulVec, dotProduct, hb₁', hBz] using this
  have hpd := det_gram_posdef B' F' hV
  have hBB : B' * B'ᵀ = Bz * Bzᵀ := by
    ext i j
    simp only [Matrix.mul_apply, Matrix.transpose_apply, hB', Matrix.submatrix_apply, id_eq]
    exact Equiv.sum_comp e (fun t => Bz i t * Bz j t)
  have hAA : A' * A'ᵀ = Amat k α * (Amat k α)ᵀ := by
    ext i j
    simp only [Matrix.mul_apply, Matrix.transpose_apply, hA', Matrix.submatrix_apply, id_eq]
    exact Equiv.sum_comp e (fun t => Amat k α i t * Amat k α j t)
  have hgzpos : (0 : ℝ) < (((Bz * Bzᵀ).det : ℤ) : ℝ) := by
    have := hpd.det_pos
    rw [← cast_det_gram, hBB] at this
    exact this
  have hgz0 : (B' * B'ᵀ).det ≠ 0 := by
    rw [hBB]; intro h0; rw [h0] at hgzpos; simp at hgzpos
  have hid := det_identity B' F' A' hAB hV hgz0
  rw [hAA, hBB] at hid
  have hN : ∀ i i' j, 2 ∣ (A' * F'ᵀ) i j - (A' * F'ᵀ) i' j := by
    intro i i' j
    simp only [Matrix.mul_apply, Matrix.transpose_apply]
    rw [← Finset.sum_sub_distrib]
    refine Finset.dvd_sum fun c _ => ?_
    rw [← sub_mul]
    refine Dvd.dvd.mul_right ?_ _
    have o1 : Odd (A' i c) := eps_odd _ _ _
    have o2 : Odd (A' i' c) := eps_odd _ _ _
    exact even_iff_two_dvd.mp (o1.sub_odd o2)
  have hdiv := two_pow_dvd_det' (A' * F'ᵀ) hN
  have hdA := A_gram_pos k hk α hα
  have hdN0 : (A' * F'ᵀ).det ≠ 0 := by
    intro h0
    rw [h0] at hid
    simp at hid
    omega
  obtain ⟨q, hq⟩ := hdiv
  have hq0 : q ≠ 0 := by
    intro h0; rw [h0, mul_zero] at hq; exact hdN0 hq
  have hsq : (4 : ℤ) ^ (rho k - 1) ≤ (A' * F'ᵀ).det ^ 2 := by
    rw [hq, mul_pow, show ((2 : ℤ) ^ (rho k - 1)) ^ 2 = 4 ^ (rho k - 1) by
      rw [← pow_mul, mul_comm, pow_mul]; norm_num]
    have : 1 ≤ q ^ 2 := by
      have := Int.one_le_abs hq0
      nlinarith [sq_abs q]
    nlinarith [pow_pos (show (0 : ℤ) < 4 by norm_num) (rho k - 1)]
  have hAreal : (((Amat k α * (Amat k α)ᵀ).det : ℤ) : ℝ) ≤ (((2 : ℝ) ^ k + 2) ^ 2) ^ rho k := by
    rw [cast_det_gram]; exact A_gram_le k hk α hα
  have hmain : (((Bz * Bzᵀ).det : ℤ) : ℝ) * 4 ^ (rho k - 1) ≤ (((2 : ℝ) ^ k + 2) ^ 2) ^ rho k := by
    calc (((Bz * Bzᵀ).det : ℤ) : ℝ) * 4 ^ (rho k - 1)
        ≤ (((Bz * Bzᵀ).det : ℤ) : ℝ) * (((A' * F'ᵀ).det : ℤ) : ℝ) ^ 2 :=
          mul_le_mul_of_nonneg_left (by exact_mod_cast hsq) hgzpos.le
      _ = (((Amat k α * (Amat k α)ᵀ).det : ℤ) : ℝ) := by
          rw [hid]; push_cast; ring
      _ ≤ _ := hAreal
  have hρ1 : 1 ≤ rho k := by have := Rk_add_rho k hk; have := h_lt_T k hk; unfold rho; omega
  have hfin := final_ineq k (by omega) (rho k) hρ1 _ hmain
  have hmap : ∀ B : Matrix (Fin m) (Fin m ⊕ Fin (rho k)) ℤ, ((B * Bᵀ).map (Int.cast : ℤ → ℝ)) =
      B.map (Int.cast : ℤ → ℝ) * (B.map (Int.cast : ℤ → ℝ))ᵀ := fun B => by
    rw [← Matrix.transpose_map]; exact Matrix.map_mul (f := Int.castRingHom ℝ)
  have hmap2 : ((Bz * Bzᵀ).map (Int.cast : ℤ → ℝ)) =
      Bz.map (Int.cast : ℤ → ℝ) * (Bz.map (Int.cast : ℤ → ℝ))ᵀ := by
    rw [← Matrix.transpose_map]; exact Matrix.map_mul (f := Int.castRingHom ℝ)
  have hPD : (Bz.map (Int.cast : ℤ → ℝ) * (Bz.map (Int.cast : ℤ → ℝ))ᵀ).PosDef := by
    rw [← hmap2, ← hBB, hmap]; exact hpd
  have hdet := det_gram_le (Bz.map (Int.cast : ℤ → ℝ)) ((Phi1 k α).map (Int.cast : ℤ → ℝ))
    (((h k : ℝ) + 1) ^ 2) hPD (fun y => Phi_quad k α y)
  have hG := gram_split k hk α b
  have hBzr : (Matrix.of fun i t => (((b i : pairModule k α) :
      Fin (h k + 1) ⊕ Fin (h k) → ℤ) (Sum.inl t) : ℝ)) = Bz.map (Int.cast : ℤ → ℝ) := by
    ext i t; rfl
  rw [hBzr] at hG
  have hgd : gramDet (fun i => ((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ)) =
      (Bz.map (Int.cast : ℤ → ℝ) * (Bz.map (Int.cast : ℤ → ℝ))ᵀ +
        (Bz.map (Int.cast : ℤ → ℝ) * ((Phi1 k α).map (Int.cast : ℤ → ℝ))ᵀ) *
        (Bz.map (Int.cast : ℤ → ℝ) * ((Phi1 k α).map (Int.cast : ℤ → ℝ))ᵀ)ᵀ).det := by
    unfold gramDet
    rw [← hG]
  rw [hgd]
  have hc : (Bz.map (Int.cast : ℤ → ℝ) * (Bz.map (Int.cast : ℤ → ℝ))ᵀ).det =
      (((Bz * Bzᵀ).det : ℤ) : ℝ) := (cast_det_gram Bz).symm
  rw [hc] at hdet
  simp only [Fintype.card_fin] at hdet
  have h1c : (0 : ℝ) ≤ (1 + ((h k : ℝ) + 1) ^ 2) ^ m := by positivity
  calc _ ≤ (1 + ((h k : ℝ) + 1) ^ 2) ^ m * (((Bz * Bzᵀ).det : ℤ) : ℝ) := hdet
    _ ≤ _ := mul_le_mul_of_nonneg_left hfin h1c

theorem covol_main (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x)
    (b : Module.Basis (Fin (Rk k)) ℤ (pairModule k α)) :
    gramDet (fun i => ((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ)) ≤
      (1 + ((h k : ℝ) + 1) ^ 2) ^ Rk k * (4 * ((2 : ℝ) ^ (k - 1) + 1) ^ (2 * rho k)) :=
  covol_main_aux k hk α hα rfl b

theorem covolPart_proof (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) : covolPart k α := by
  refine ⟨pair_rank k hk α hα, fun b => ?_⟩
  have hb := covol_main k hk α hα b
  set gd := gramDet (fun i => ((b i : pairModule k α) : Fin (h k + 1) ⊕ Fin (h k) → ℤ)) with hgd
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hu : (0 : ℝ) < (2 : ℝ) ^ (k - 1) + 1 := by positivity
  have hc : (0 : ℝ) < 1 + ((h k : ℝ) + 1) ^ 2 := by positivity
  have hlu : 0 ≤ Real.logb 2 ((2 : ℝ) ^ (k - 1) + 1) :=
    Real.logb_nonneg (by norm_num) (by have : (1 : ℝ) ≤ 2 ^ (k - 1) := one_le_pow₀ (by norm_num)
                                       linarith)
  have hlc : 0 ≤ Real.logb 2 (1 + ((h k : ℝ) + 1) ^ 2) :=
    Real.logb_nonneg (by norm_num) (by nlinarith [sq_nonneg ((h k : ℝ) + 1)])
  have hB0 : 0 ≤ covolBound k := by
    unfold covolBound
    have : (0 : ℝ) ≤ (rho k : ℝ) * Real.logb 2 ((2 : ℝ) ^ (k - 1) + 1) := by positivity
    have : (0 : ℝ) ≤ (Rk k : ℝ) / 2 * Real.logb 2 (1 + ((h k : ℝ) + 1) ^ 2) := by positivity
    linarith
  by_cases hg : 0 < gd
  · have hsq : 0 < Real.sqrt gd := Real.sqrt_pos.mpr hg
    unfold Real.logb at hB0 ⊢
    have hbd : gd ≤ (1 + ((h k : ℝ) + 1) ^ 2) ^ Rk k * (4 * ((2 : ℝ) ^ (k - 1) + 1) ^ (2 * rho k)) := hb
    have hlog : Real.log gd ≤ Real.log ((1 + ((h k : ℝ) + 1) ^ 2) ^ Rk k *
        (4 * ((2 : ℝ) ^ (k - 1) + 1) ^ (2 * rho k))) := Real.log_le_log hg hbd
    rw [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_mul (by norm_num)
      (by positivity), Real.log_pow] at hlog
    have h4 : Real.log 4 = 2 * Real.log 2 := by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
    rw [h4] at hlog
    rw [Real.log_sqrt hg.le, div_le_iff₀ hl2]
    unfold covolBound Real.logb
    have e : (1 + (rho k : ℝ) * (Real.log ((2 : ℝ) ^ (k - 1) + 1) / Real.log 2) +
        (Rk k : ℝ) / 2 * (Real.log (1 + ((h k : ℝ) + 1) ^ 2) / Real.log 2)) * Real.log 2 =
        Real.log 2 + (rho k : ℝ) * Real.log ((2 : ℝ) ^ (k - 1) + 1) +
          (Rk k : ℝ) / 2 * Real.log (1 + ((h k : ℝ) + 1) ^ 2) := by
      field_simp
    rw [e]
    push_cast at hlog
    linarith
  · have : Real.sqrt gd = 0 := Real.sqrt_eq_zero'.mpr (not_lt.mp hg)
    rw [this, Real.logb_zero]
    exact hB0

end Collatz.L11745
