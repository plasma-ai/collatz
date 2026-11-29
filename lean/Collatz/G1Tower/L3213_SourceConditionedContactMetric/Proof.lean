/-
Collatz/G1Tower/L3213_SourceConditionedContactMetric/Proof.lean -- proof of
claim L3213.

Wiki claim: wiki/theory/g1_tower/L3213_source_conditioned_contact_metric
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Basic facts: positive definiteness of `G^-1` and `E^t G^-1 E`, injectivity
  of `E`, the inverse-metric projection `K = G^-1 - G^-1 E H0 E^t G^-1`
  with `E^t K = 0`, `K^t = K`, `K G K = K`, `K G k = k` on `ker E^t`.
* Quotient metrics: `baseMetric_quotient` (Pythagoras around the least-cost
  vector `Q z`, `Q = G^-1 E H0`), `innovation_eq` (`S = Delta^t K Delta`),
  `innovation_posDef` (positive definiteness from the independence of the
  contact conditions on `ker E^t`), `fullMetric_quotient` (the minimizer
  `Q z - K Delta S^-1 R z`).
* Operator comparison in two dimensions: `two_dim` (with the polynomial
  inequality `poly_upper`) compares `tr(G_old^-1 M)` with the quadratic form
  in both directions by splitting along a `G_old`-orthogonal basis;
  `operator_part` gets the least `C2` from closedness of the admissible set.
* Triangular elimination: Mathlib's LDL factorization is normalized to unit
  diagonal (`exists_ldl`, with `d_pos_of_ldl`); `correction_formula` expands
  the correction trace as the innovation sum for any such factorization.
* The `l1` bound by Cauchy-Schwarz (`lift_bound`), and the empty contact set
  (`empty_contacts`); `claim` assembles the parts.
-/
import Collatz.G1Tower.L3213_SourceConditionedContactMetric.Statement
import Mathlib.Analysis.Matrix.LDL
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Algebra.Order.Chebyshev

open Matrix

namespace Collatz.L3213

lemma bil {a b : Type} [Fintype a] [Fintype b] (A : Matrix a b ℝ) (x : b → ℝ) (y : a → ℝ) :
    y ⬝ᵥ (A *ᵥ x) = x ⬝ᵥ (Aᵀ *ᵥ y) := by
  rw [dotProduct_mulVec, ← mulVec_transpose, dotProduct_comm]

lemma symm_of_posDef {k : ℕ} {M : Matrix (Fin k) (Fin k) ℝ} (hM : M.PosDef) : Mᵀ = M := by
  have := hM.1
  simpa [Matrix.IsHermitian, conjTranspose_eq_transpose_of_trivial] using this

lemma mul_inv_of_posDef {k : ℕ} {M : Matrix (Fin k) (Fin k) ℝ} (hM : M.PosDef) :
    M * M⁻¹ = 1 :=
  Matrix.mul_nonsing_inv _ ((Matrix.isUnit_iff_isUnit_det _).mp hM.isUnit)

lemma inv_mul_of_posDef {k : ℕ} {M : Matrix (Fin k) (Fin k) ℝ} (hM : M.PosDef) :
    M⁻¹ * M = 1 :=
  Matrix.nonsing_inv_mul _ ((Matrix.isUnit_iff_isUnit_det _).mp hM.isUnit)

lemma injective_of_linearIndependent {n : ℕ} {E : Matrix (Fin n) (Fin 2) ℝ}
    (hE : LinearIndependent ℝ Eᵀ) : Function.Injective E.mulVec := by
  intro x y hxy
  have h0 : E *ᵥ (x - y) = 0 := by rw [mulVec_sub, hxy, sub_self]
  have h1 : ∑ j, (x - y) j • Eᵀ j = 0 := by
    funext i
    have := congrFun h0 i
    simpa [mulVec, dotProduct, Finset.sum_apply, mul_comm] using this
  have := Fintype.linearIndependent_iff.mp hE _ h1
  funext j
  have := this j
  simp at this
  linarith

lemma cross_form {a b c : Type} [Fintype a] [Fintype b] [Fintype c] (A : Matrix a b ℝ)
    (x : b → ℝ) (M : Matrix a c ℝ) (v : c → ℝ) :
    (A *ᵥ x) ⬝ᵥ (M *ᵥ v) = x ⬝ᵥ ((Aᵀ * M) *ᵥ v) := by
  rw [dotProduct_comm, bil, ← mulVec_mulVec, dotProduct_comm]

lemma quad_form {a b : Type} [Fintype a] [Fintype b] (A : Matrix a b ℝ) (x : b → ℝ)
    (M : Matrix a a ℝ) :
    (A *ᵥ x) ⬝ᵥ (M *ᵥ (A *ᵥ x)) = x ⬝ᵥ ((Aᵀ * M * A) *ᵥ x) := by
  rw [cross_form, mulVec_mulVec]

lemma quad_add {k : ℕ} {M : Matrix (Fin k) (Fin k) ℝ} (hM : Mᵀ = M) (a j : Fin k → ℝ) :
    (a + j) ⬝ᵥ M *ᵥ (a + j) =
      a ⬝ᵥ M *ᵥ a + 2 * (a ⬝ᵥ M *ᵥ j) + j ⬝ᵥ M *ᵥ j := by
  have h := bil M a j
  rw [hM] at h
  simp only [mulVec_add, dotProduct_add, add_dotProduct]
  linarith

section Basic

variable {n : ℕ} {G : Matrix (Fin n) (Fin n) ℝ} {E : Matrix (Fin n) (Fin 2) ℝ}

lemma gram_posDef (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) :
    (Eᵀ * G⁻¹ * E).PosDef := by
  have := hG.inv.conjTranspose_mul_mul_same (B := E) (injective_of_linearIndependent hE)
  simpa [conjTranspose_eq_transpose_of_trivial] using this

lemma baseMetric_posDef (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) :
    (baseMetric G E).PosDef :=
  (gram_posDef hG hE).inv

/-- `Q = G^-1 E H0`, the least-cost lift of the evidence vector. -/
noncomputable def Q (G : Matrix (Fin n) (Fin n) ℝ) (E : Matrix (Fin n) (Fin 2) ℝ) :
    Matrix (Fin n) (Fin 2) ℝ :=
  G⁻¹ * E * baseMetric G E

/-- `K = G^-1 - G^-1 E H0 E^t G^-1`, the inverse-metric projection onto `ker E^t`. -/
noncomputable def K (G : Matrix (Fin n) (Fin n) ℝ) (E : Matrix (Fin n) (Fin 2) ℝ) :
    Matrix (Fin n) (Fin n) ℝ :=
  G⁻¹ - Q G E * Eᵀ * G⁻¹

lemma gi_symm (hG : G.PosDef) : G⁻¹ᵀ = G⁻¹ := symm_of_posDef hG.inv

lemma G_gi_cancel (hG : G.PosDef) {k : ℕ} (X : Matrix (Fin n) (Fin k) ℝ) :
    G * (G⁻¹ * X) = X := by
  rw [← Matrix.mul_assoc, mul_inv_of_posDef hG, Matrix.one_mul]

lemma gi_G_cancel (hG : G.PosDef) {k : ℕ} (X : Matrix (Fin n) (Fin k) ℝ) :
    G⁻¹ * (G * X) = X := by
  rw [← Matrix.mul_assoc, inv_mul_of_posDef hG, Matrix.one_mul]

lemma Et_Q (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) : Eᵀ * Q G E = 1 := by
  have h := mul_inv_of_posDef (gram_posDef hG hE)
  unfold Q baseMetric
  rw [← Matrix.mul_assoc, ← Matrix.mul_assoc]
  exact h

lemma Q_transpose (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) :
    (Q G E)ᵀ = baseMetric G E * Eᵀ * G⁻¹ := by
  unfold Q
  rw [transpose_mul, transpose_mul, symm_of_posDef (baseMetric_posDef hG hE), gi_symm hG,
    Matrix.mul_assoc]

lemma Qt_G (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) :
    (Q G E)ᵀ * G = baseMetric G E * Eᵀ := by
  rw [Q_transpose hG hE, Matrix.mul_assoc, Matrix.mul_assoc, inv_mul_of_posDef hG,
    Matrix.mul_one]

lemma Qt_G_Q (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) :
    (Q G E)ᵀ * G * Q G E = baseMetric G E := by
  rw [Qt_G hG hE, Matrix.mul_assoc, Et_Q hG hE, Matrix.mul_one]

lemma K_transpose (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) : (K G E)ᵀ = K G E := by
  unfold K
  rw [transpose_sub, transpose_mul, transpose_mul, transpose_transpose, Q_transpose hG hE,
    gi_symm hG]
  simp only [Q, Matrix.mul_assoc]

lemma Et_K (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) : Eᵀ * K G E = 0 := by
  unfold K
  rw [Matrix.mul_sub, ← Matrix.mul_assoc Eᵀ (Q G E * Eᵀ), ← Matrix.mul_assoc Eᵀ (Q G E),
    Et_Q hG hE, Matrix.one_mul, sub_self]

lemma K_G (hG : G.PosDef) : K G E * G = 1 - Q G E * Eᵀ := by
  unfold K
  rw [Matrix.sub_mul, Matrix.mul_assoc, Matrix.mul_assoc, inv_mul_of_posDef hG, Matrix.mul_one]

lemma K_G_K (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) : K G E * G * K G E = K G E := by
  rw [K_G hG, Matrix.sub_mul, Matrix.one_mul, Matrix.mul_assoc, Et_K hG hE, Matrix.mul_zero,
    sub_zero]

lemma K_G_kernel (hG : G.PosDef) {j : Fin n → ℝ} (hj : Eᵀ *ᵥ j = 0) :
    K G E *ᵥ (G *ᵥ j) = j := by
  rw [mulVec_mulVec, K_G hG, sub_mulVec, one_mulVec,
    ← mulVec_mulVec, hj]
  simp

lemma baseMetric_quotient (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) :
    IsQuotientMetric G E (fun _ => True) (baseMetric G E) := by
  intro z
  constructor
  · refine ⟨Q G E *ᵥ z, ?_, trivial, ?_⟩
    · rw [mulVec_mulVec, Et_Q hG hE, one_mulVec]
    · rw [quad_form, Qt_G_Q hG hE]
  · rintro x ⟨c, hc, -, rfl⟩
    have hj : Eᵀ *ᵥ (c - Q G E *ᵥ z) = 0 := by
      rw [mulVec_sub, hc, mulVec_mulVec, Et_Q hG hE, one_mulVec, sub_self]
    have hsplit : c = Q G E *ᵥ z + (c - Q G E *ᵥ z) := by abel
    have hcross : (Q G E *ᵥ z) ⬝ᵥ G *ᵥ (c - Q G E *ᵥ z) = 0 := by
      rw [cross_form, Qt_G hG hE, ← mulVec_mulVec, hj]
      simp
    have hnn := hG.posSemidef.dotProduct_mulVec_nonneg (c - Q G E *ᵥ z)
    rw [star_trivial] at hnn
    rw [hsplit, quad_add (symm_of_posDef hG), hcross, quad_form, Qt_G_Q hG hE]
    simp only [mul_zero, add_zero]
    linarith

end Basic

section Contacts

variable {n m : ℕ} {G : Matrix (Fin n) (Fin n) ℝ} {E : Matrix (Fin n) (Fin 2) ℝ}
  {Δ : Matrix (Fin n) (Fin m) ℝ}

lemma contactRows_eq (G : Matrix (Fin n) (Fin n) ℝ) (E : Matrix (Fin n) (Fin 2) ℝ)
    (Δ : Matrix (Fin n) (Fin m) ℝ) : contactRows G E Δ = Δᵀ * Q G E := by
  unfold contactRows Q
  rw [Matrix.mul_assoc, Matrix.mul_assoc, Matrix.mul_assoc]

lemma innovation_eq (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) :
    innovation G E Δ = Δᵀ * K G E * Δ := by
  have hH := mul_inv_of_posDef (baseMetric_posDef hG hE)
  have hc : ∀ {k : ℕ} (X : Matrix (Fin 2) (Fin k) ℝ),
      baseMetric G E * ((baseMetric G E)⁻¹ * X) = X := fun X => by
    rw [← Matrix.mul_assoc, hH, Matrix.one_mul]
  unfold innovation K
  rw [contactRows_eq, transpose_mul, Q_transpose hG hE]
  unfold Q
  simp only [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_assoc, hc, transpose_transpose]

lemma innovation_symm (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) :
    (innovation G E Δ)ᵀ = innovation G E Δ := by
  rw [innovation_eq hG hE, transpose_mul, transpose_mul, K_transpose hG hE, transpose_transpose,
    Matrix.mul_assoc]

lemma innovation_posDef (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ)
    (hΔ : ContactIndependent E Δ) : (innovation G E Δ).PosDef := by
  refine Matrix.PosDef.of_dotProduct_mulVec_pos ?_ ?_
  · simpa [Matrix.IsHermitian, conjTranspose_eq_transpose_of_trivial] using
      innovation_symm hG hE
  · intro a ha
    rw [star_trivial, innovation_eq hG hE]
    have e1 : a ⬝ᵥ ((Δᵀ * K G E * Δ) *ᵥ a) = (Δ *ᵥ a) ⬝ᵥ (K G E *ᵥ (Δ *ᵥ a)) :=
      (quad_form Δ a (K G E)).symm
    have e2 : (K G E *ᵥ (Δ *ᵥ a)) ⬝ᵥ G *ᵥ (K G E *ᵥ (Δ *ᵥ a)) =
        (Δ *ᵥ a) ⬝ᵥ (K G E *ᵥ (Δ *ᵥ a)) := by
      rw [quad_form, K_transpose hG hE, K_G_K hG hE]
    rw [e1, ← e2]
    by_cases hKu : K G E *ᵥ (Δ *ᵥ a) = 0
    · exfalso
      apply ha
      apply hΔ a
      intro k hk
      rw [← K_G_kernel hG hk, bil, K_transpose hG hE, hKu]
      simp
    · simpa using hG.dotProduct_mulVec_pos hKu

lemma fullMetric_quotient (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ)
    (hΔ : ContactIndependent E Δ) :
    IsQuotientMetric G E (fun c => Δᵀ *ᵥ c = 0) (fullMetric G E Δ) := by
  intro z
  have hS := innovation_posDef hG hE hΔ
  have hSS : innovation G E Δ * (innovation G E Δ)⁻¹ = 1 := mul_inv_of_posDef hS
  have hSK : Δᵀ * K G E * Δ = innovation G E Δ := (innovation_eq hG hE).symm
  have hKs := K_transpose hG hE
  set w : Fin m → ℝ := (innovation G E Δ)⁻¹ *ᵥ (contactRows G E Δ *ᵥ z) with hw
  have hSw : innovation G E Δ *ᵥ w = contactRows G E Δ *ᵥ z := by
    rw [hw, mulVec_mulVec, hSS, one_mulVec]
  set cs : Fin n → ℝ := Q G E *ᵥ z + (-(K G E)) *ᵥ (Δ *ᵥ w) with hcs
  have hE1 : Eᵀ *ᵥ cs = z := by
    rw [hcs, mulVec_add, mulVec_mulVec, Et_Q hG hE, one_mulVec, mulVec_mulVec, Matrix.mul_neg,
      Et_K hG hE]
    simp
  have hE2 : Δᵀ *ᵥ cs = 0 := by
    rw [hcs, mulVec_add, mulVec_mulVec, ← contactRows_eq, mulVec_mulVec, Matrix.mul_neg,
      neg_mulVec, mulVec_mulVec, hSK, hSw]
    simp
  have hcross : (Q G E *ᵥ z) ⬝ᵥ G *ᵥ ((-(K G E)) *ᵥ (Δ *ᵥ w)) = 0 := by
    rw [mulVec_mulVec, cross_form, ← Matrix.mul_assoc, Qt_G hG hE, Matrix.mul_neg,
      Matrix.mul_assoc (baseMetric G E), Et_K hG hE]
    simp
  have hj : ((-(K G E)) *ᵥ (Δ *ᵥ w)) ⬝ᵥ G *ᵥ ((-(K G E)) *ᵥ (Δ *ᵥ w)) =
      w ⬝ᵥ (contactRows G E Δ *ᵥ z) := by
    rw [quad_form, transpose_neg, hKs]
    simp only [Matrix.neg_mul, Matrix.mul_neg, neg_neg]
    rw [K_G_K hG hE, quad_form, hSK, hSw]
  have hwR : w ⬝ᵥ (contactRows G E Δ *ᵥ z) =
      z ⬝ᵥ ((contactRows G E Δ)ᵀ * (innovation G E Δ)⁻¹ * contactRows G E Δ) *ᵥ z := by
    rw [bil, hw, mulVec_mulVec, mulVec_mulVec]
  have hcost : cs ⬝ᵥ G *ᵥ cs = z ⬝ᵥ fullMetric G E Δ *ᵥ z := by
    rw [hcs, quad_add (symm_of_posDef hG), hcross, hj, quad_form, Qt_G_Q hG hE, hwR,
      fullMetric, add_mulVec, dotProduct_add]
    simp
  constructor
  · exact ⟨cs, hE1, hE2, hcost.symm⟩
  · rintro x ⟨c, hc, hΔc, rfl⟩
    have hΔc : Δᵀ *ᵥ c = 0 := hΔc
    have hEj : Eᵀ *ᵥ (c - cs) = 0 := by rw [mulVec_sub, hc, hE1, sub_self]
    have hΔj : Δᵀ *ᵥ (c - cs) = 0 := by rw [mulVec_sub, hΔc, hE2, sub_self]
    have hsplit : c = cs + (c - cs) := by abel
    have hc1 : (Q G E *ᵥ z) ⬝ᵥ G *ᵥ (c - cs) = 0 := by
      rw [cross_form, Qt_G hG hE, ← mulVec_mulVec, hEj]
      simp
    have hc2 : ((-(K G E)) *ᵥ (Δ *ᵥ w)) ⬝ᵥ G *ᵥ (c - cs) = 0 := by
      rw [cross_form, ← mulVec_mulVec, transpose_neg, hKs, neg_mulVec, K_G_kernel hG hEj,
        dotProduct_neg, dotProduct_comm, bil, hΔj]
      simp
    have hcs0 : cs ⬝ᵥ G *ᵥ (c - cs) = 0 := by
      rw [hcs, add_dotProduct, hc1, hc2, add_zero]
    have hnn := hG.posSemidef.dotProduct_mulVec_nonneg (c - cs)
    rw [star_trivial] at hnn
    rw [hsplit, quad_add (symm_of_posDef hG), hcs0, hcost]
    linarith


lemma fullMetric_posDef (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ)
    (hΔ : ContactIndependent E Δ) : (fullMetric G E Δ).PosDef := by
  have hS := innovation_posDef hG hE hΔ
  have := hS.inv.posSemidef.conjTranspose_mul_mul_same (contactRows G E Δ)
  simp only [conjTranspose_eq_transpose_of_trivial] at this
  exact (baseMetric_posDef hG hE).add_posSemidef this


end Contacts

section TwoDim

lemma qf2 (A : Matrix (Fin 2) (Fin 2) ℝ) (h : A 1 0 = A 0 1) (w : Fin 2 → ℝ) :
    w ⬝ᵥ A *ᵥ w = A 0 0 * w 0 ^ 2 + 2 * A 0 1 * w 0 * w 1 + A 1 1 * w 1 ^ 2 := by
  simp only [dotProduct, mulVec, Fin.sum_univ_two, h]
  ring

lemma poly_upper (p q r a b d x y : ℝ) (hp : 0 < p) (ha : 0 < a) (hd : 0 ≤ a * d - b ^ 2) :
    (a * x ^ 2 + 2 * b * x * y + d * y ^ 2) * (p * r - q ^ 2) ≤
      (r * a - 2 * q * b + p * d) * (p * x ^ 2 + 2 * q * x * y + r * y ^ 2) := by
  have e : p ^ 2 * a * ((r * a - 2 * q * b + p * d) * (p * x ^ 2 + 2 * q * x * y + r * y ^ 2) -
      (a * x ^ 2 + 2 * b * x * y + d * y ^ 2) * (p * r - q ^ 2)) =
      (a * ((p * r - q ^ 2) * y) - (p * b - q * a) * (p * x + q * y)) ^ 2 +
        p ^ 2 * (a * d - b ^ 2) * (p * x + q * y) ^ 2 := by ring
  have h0 : 0 ≤ p ^ 2 * a * ((r * a - 2 * q * b + p * d) * (p * x ^ 2 + 2 * q * x * y + r * y ^ 2) -
      (a * x ^ 2 + 2 * b * x * y + d * y ^ 2) * (p * r - q ^ 2)) := by
    rw [e]; positivity
  have hpa : 0 < p ^ 2 * a := by positivity
  have := (mul_nonneg_iff_of_pos_left hpa).mp h0
  linarith

lemma two_dim {Gd M : Matrix (Fin 2) (Fin 2) ℝ} (hG : Gd.PosDef) (hM : M.PosDef) :
    (∀ w : Fin 2 → ℝ, w ⬝ᵥ M *ᵥ w ≤ trace (Gd⁻¹ * M) * (w ⬝ᵥ Gd *ᵥ w)) ∧
    ∀ c : ℝ, (∀ w : Fin 2 → ℝ, w ⬝ᵥ M *ᵥ w ≤ c * (w ⬝ᵥ Gd *ᵥ w)) →
      trace (Gd⁻¹ * M) ≤ 2 * c := by
  have hGs : Gd 1 0 = Gd 0 1 := by
    have := congrFun (congrFun (symm_of_posDef hG) 1) 0
    simpa using this.symm
  have hMs : M 1 0 = M 0 1 := by
    have := congrFun (congrFun (symm_of_posDef hM) 1) 0
    simpa using this.symm
  have hp : 0 < Gd 0 0 := hG.diag_pos
  have ha : 0 < M 0 0 := hM.diag_pos
  have hΔ : 0 < Gd 0 0 * Gd 1 1 - Gd 0 1 ^ 2 := by
    have := hG.det_pos
    rw [det_fin_two, hGs] at this
    nlinarith
  have hdet : 0 < M 0 0 * M 1 1 - M 0 1 ^ 2 := by
    have := hM.det_pos
    rw [det_fin_two, hMs] at this
    nlinarith
  have hτ : trace (Gd⁻¹ * M) =
      (Gd 1 1 * M 0 0 - 2 * Gd 0 1 * M 0 1 + Gd 0 0 * M 1 1) / (Gd 0 0 * Gd 1 1 - Gd 0 1 ^ 2) := by
    have hdet : Gd.det = Gd 0 0 * Gd 1 1 - Gd 0 1 ^ 2 := by rw [det_fin_two, hGs]; ring
    have hinv : Gd⁻¹ = (Gd 0 0 * Gd 1 1 - Gd 0 1 ^ 2)⁻¹ •
        !![Gd 1 1, -Gd 0 1; -Gd 0 1, Gd 0 0] := by
      rw [inv_def, Ring.inverse_eq_inv', hdet, adjugate_fin_two, hGs]
    rw [hinv, trace_fin_two]
    simp only [Matrix.smul_apply, Matrix.mul_apply, Fin.sum_univ_two, Matrix.of_apply,
      Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.empty_val',
      Matrix.cons_val_fin_one, smul_eq_mul, hMs]
    field_simp
    ring
  refine ⟨fun w => ?_, fun c hc => ?_⟩
  · rw [hτ, qf2 Gd hGs, qf2 M hMs, div_mul_eq_mul_div, le_div_iff₀ hΔ]
    exact poly_upper _ _ _ _ _ _ _ _ hp ha hdet.le
  · have h1 := hc ![1, 0]
    have h2 := hc ![-Gd 0 1, Gd 0 0]
    rw [qf2 Gd hGs, qf2 M hMs] at h1 h2
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at h1 h2
    rw [hτ, div_le_iff₀ hΔ]
    have h3 : Gd 0 0 * (Gd 1 1 * M 0 0 - 2 * Gd 0 1 * M 0 1 + Gd 0 0 * M 1 1) ≤
        Gd 0 0 * (2 * c * (Gd 0 0 * Gd 1 1 - Gd 0 1 ^ 2)) := by
      nlinarith [mul_le_mul_of_nonneg_left h1 hΔ.le]
    exact le_of_mul_le_mul_left h3 hp

end TwoDim

section LDL

variable {m : ℕ}

lemma isLowerTriangular_of_unit {L : Matrix (Fin m) (Fin m) ℝ} (hL : IsUnitLower L) :
    Matrix.IsLowerTriangular L := fun i j hij => hL.2 i j (by simpa using hij)

lemma isUnit_of_unitLower {L : Matrix (Fin m) (Fin m) ℝ} (hL : IsUnitLower L) : IsUnit L := by
  rw [isUnit_iff_isUnit_det, det_of_isLowerTriangular L (isLowerTriangular_of_unit hL)]
  simp [hL.1]

lemma d_pos_of_ldl {S L : Matrix (Fin m) (Fin m) ℝ} {d : Fin m → ℝ} (hS : S.PosDef)
    (hL : IsUnitLower L) (h : S = L * diagonal d * Lᵀ) (i : Fin m) : 0 < d i := by
  have hLu := isUnit_of_unitLower hL
  have hdet : IsUnit L.det := (isUnit_iff_isUnit_det L).mp hLu
  have hB : IsUnit (L⁻¹)ᵀ := by
    rw [isUnit_iff_isUnit_det, det_transpose, ← isUnit_iff_isUnit_det]
    exact isUnit_nonsing_inv_iff.mpr hLu
  have hP := hS.conjTranspose_mul_mul_same (B := (L⁻¹)ᵀ) (mulVec_injective_iff_isUnit.mpr hB)
  have hinv : L⁻¹ * L = 1 := nonsing_inv_mul L hdet
  have hinvT : Lᵀ * (L⁻¹)ᵀ = 1 := by rw [← transpose_mul, hinv, transpose_one]
  have : ((L⁻¹)ᵀ)ᴴ * S * (L⁻¹)ᵀ = diagonal d := by
    rw [conjTranspose_eq_transpose_of_trivial, transpose_transpose, h]
    calc L⁻¹ * (L * diagonal d * Lᵀ) * (L⁻¹)ᵀ
        = (L⁻¹ * L) * diagonal d * (Lᵀ * (L⁻¹)ᵀ) := by simp only [Matrix.mul_assoc]
      _ = diagonal d := by rw [hinv, hinvT, Matrix.one_mul, Matrix.mul_one]
  rw [this] at hP
  simpa using hP.diag_pos (i := i)

lemma exists_ldl {S : Matrix (Fin m) (Fin m) ℝ} (hS : S.PosDef) :
    ∃ (L : Matrix (Fin m) (Fin m) ℝ) (d : Fin m → ℝ),
      IsUnitLower L ∧ (∀ i, 0 < d i) ∧ S = L * diagonal d * Lᵀ := by
  have hLow : (LDL.lower hS).IsLowerTriangular := LDL.isLowerTriangular_lower hS
  have hfac : LDL.lower hS * LDL.diag hS * (LDL.lower hS)ᴴ = S := LDL.lower_conj_diag hS
  have hunit0 : IsUnit (LDL.lower hS) := by
    unfold LDL.lower
    exact isUnit_nonsing_inv_iff.mpr (isUnit_of_invertible (LDL.lowerInv hS))
  have hdiag : ∀ i, LDL.lower hS i i ≠ 0 := by
    intro i
    have := (isUnit_iff_isUnit_det _).mp hunit0
    rw [det_of_isLowerTriangular _ hLow] at this
    exact Finset.prod_ne_zero_iff.mp this.ne_zero i (Finset.mem_univ _)
  have hLu : IsUnitLower (LDL.lower hS * diagonal (fun i => (LDL.lower hS i i)⁻¹)) := by
    refine ⟨fun i => ?_, fun i j hij => ?_⟩
    · simp [mul_diagonal, hdiag i]
    · have : LDL.lower hS i j = 0 := hLow (by simpa using hij)
      simp [mul_diagonal, this]
  have hS' : S = (LDL.lower hS * diagonal (fun i => (LDL.lower hS i i)⁻¹)) *
      diagonal (fun i => (LDL.lower hS i i) ^ 2 * LDL.diagEntries hS i) *
        (LDL.lower hS * diagonal (fun i => (LDL.lower hS i i)⁻¹))ᵀ := by
    have h1 : S = LDL.lower hS * diagonal (LDL.diagEntries hS) * (LDL.lower hS)ᵀ := by
      rw [← conjTranspose_eq_transpose_of_trivial]
      exact hfac.symm
    have hmid : diagonal (fun i => (LDL.lower hS i i)⁻¹) *
        diagonal (fun i => (LDL.lower hS i i) ^ 2 * LDL.diagEntries hS i) *
          diagonal (fun i => (LDL.lower hS i i)⁻¹) = diagonal (LDL.diagEntries hS) := by
      rw [diagonal_mul_diagonal, diagonal_mul_diagonal]
      congr 1
      funext i
      have := hdiag i
      field_simp
    rw [transpose_mul, diagonal_transpose]
    calc S = LDL.lower hS * diagonal (LDL.diagEntries hS) * (LDL.lower hS)ᵀ := h1
      _ = LDL.lower hS * (diagonal (fun i => (LDL.lower hS i i)⁻¹) *
        diagonal (fun i => (LDL.lower hS i i) ^ 2 * LDL.diagEntries hS i) *
          diagonal (fun i => (LDL.lower hS i i)⁻¹)) * (LDL.lower hS)ᵀ := by rw [hmid]
      _ = _ := by simp only [Matrix.mul_assoc]
  exact ⟨_, _, hLu, d_pos_of_ldl hS hLu hS', hS'⟩

lemma row_quad {k : ℕ} (Z : Matrix (Fin k) (Fin 2) ℝ) (Gi : Matrix (Fin 2) (Fin 2) ℝ)
    (i : Fin k) : (Z * Gi * Zᵀ) i i = Z i ⬝ᵥ Gi *ᵥ Z i := by
  simp only [mul_apply, dotProduct, mulVec, transpose_apply, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
  ring

lemma correction_formula {n m : ℕ} {G : Matrix (Fin n) (Fin n) ℝ} {E : Matrix (Fin n) (Fin 2) ℝ}
    {Δ : Matrix (Fin n) (Fin m) ℝ} (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ)
    (hΔ : ContactIndependent E Δ) (Gold Y : Matrix (Fin 2) (Fin 2) ℝ)
    {L : Matrix (Fin m) (Fin m) ℝ} {d : Fin m → ℝ} (hL : IsUnitLower L)
    (h : innovation G E Δ = L * diagonal d * Lᵀ) :
    correctionTrace G E Δ Gold Y =
      ∑ i, ((L⁻¹ * contactRows G E Δ * Y) i ⬝ᵥ
        Gold⁻¹ *ᵥ (L⁻¹ * contactRows G E Δ * Y) i) / d i := by
  have hS := innovation_posDef hG hE hΔ
  have hd : ∀ i, 0 < d i := d_pos_of_ldl hS hL h
  have hLu := isUnit_of_unitLower hL
  have hdet : IsUnit L.det := (isUnit_iff_isUnit_det L).mp hLu
  have hinv : L⁻¹ * L = 1 := nonsing_inv_mul L hdet
  have hinv' : L * L⁻¹ = 1 := mul_nonsing_inv L hdet
  have hinvT : Lᵀ * (L⁻¹)ᵀ = 1 := by rw [← transpose_mul, hinv, transpose_one]
  have hDD : diagonal d * diagonal (fun i => (d i)⁻¹) = 1 := by
    rw [diagonal_mul_diagonal, ← diagonal_one]
    congr 1
    funext i
    simp [(hd i).ne']
  have hSinv : (innovation G E Δ)⁻¹ = (L⁻¹)ᵀ * diagonal (fun i => (d i)⁻¹) * L⁻¹ := by
    apply inv_eq_right_inv
    rw [h]
    calc L * diagonal d * Lᵀ * ((L⁻¹)ᵀ * diagonal (fun i => (d i)⁻¹) * L⁻¹)
        = L * (diagonal d * (Lᵀ * (L⁻¹)ᵀ) * diagonal (fun i => (d i)⁻¹)) * L⁻¹ := by
          simp only [Matrix.mul_assoc]
      _ = 1 := by rw [hinvT, Matrix.mul_one, hDD, Matrix.mul_one, hinv']
  have hdiff : fullMetric G E Δ - baseMetric G E =
      (contactRows G E Δ)ᵀ * (innovation G E Δ)⁻¹ * contactRows G E Δ := by
    rw [fullMetric, add_sub_cancel_left]
  have hZ : Gold⁻¹ * Yᵀ * (fullMetric G E Δ - baseMetric G E) * Y =
      Gold⁻¹ * ((L⁻¹ * contactRows G E Δ * Y)ᵀ * diagonal (fun i => (d i)⁻¹) *
        (L⁻¹ * contactRows G E Δ * Y)) := by
    rw [hdiff, hSinv]
    simp only [transpose_mul, Matrix.mul_assoc]
  unfold correctionTrace
  generalize L⁻¹ * contactRows G E Δ * Y = Z at hZ ⊢
  have htr : trace (Gold⁻¹ * (Zᵀ * diagonal (fun i => (d i)⁻¹) * Z)) =
      trace (Z * Gold⁻¹ * Zᵀ * diagonal (fun i => (d i)⁻¹)) := by
    rw [show Gold⁻¹ * (Zᵀ * diagonal (fun i => (d i)⁻¹) * Z) =
      (Gold⁻¹ * Zᵀ * diagonal (fun i => (d i)⁻¹)) * Z by simp only [Matrix.mul_assoc],
      trace_mul_comm]
    simp only [Matrix.mul_assoc]
  rw [hZ, htr, trace]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [diag_apply, mul_diagonal, row_quad]
  rw [div_eq_mul_inv]

end LDL

section Operator

variable {n m : ℕ} {G : Matrix (Fin n) (Fin n) ℝ} {E : Matrix (Fin n) (Fin 2) ℝ}
  {Δ : Matrix (Fin n) (Fin m) ℝ}

lemma conj_posDef (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) (hΔ : ContactIndependent E Δ)
    {Y : Matrix (Fin 2) (Fin 2) ℝ} (hY : IsUnit Y.det) :
    (Yᵀ * fullMetric G E Δ * Y).PosDef := by
  have hYu : IsUnit Y := (isUnit_iff_isUnit_det Y).mpr hY
  have := (fullMetric_posDef hG hE hΔ).conjTranspose_mul_mul_same (B := Y)
    (mulVec_injective_iff_isUnit.mpr hYu)
  simpa [conjTranspose_eq_transpose_of_trivial] using this

lemma tau_eq (G : Matrix (Fin n) (Fin n) ℝ) (E : Matrix (Fin n) (Fin 2) ℝ)
    (Δ : Matrix (Fin n) (Fin m) ℝ) (Gold Y : Matrix (Fin 2) (Fin 2) ℝ) :
    tau G E Δ Gold Y = trace (Gold⁻¹ * (Yᵀ * fullMetric G E Δ * Y)) := by
  unfold tau
  simp only [Matrix.mul_assoc]

lemma tau_pos (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) (hΔ : ContactIndependent E Δ)
    {Gold Y : Matrix (Fin 2) (Fin 2) ℝ} (hGold : Gold.PosDef) (hY : IsUnit Y.det) :
    0 < tau G E Δ Gold Y := by
  have hM := conj_posDef hG hE hΔ hY
  have h1 := (two_dim hGold hM).1 ![1, 0]
  have hne : (![1, 0] : Fin 2 → ℝ) ≠ 0 := fun h => by simpa using congrFun h 0
  have h2 := hM.dotProduct_mulVec_pos hne
  have h3 := hGold.dotProduct_mulVec_pos hne
  rw [star_trivial] at h2 h3
  rw [tau_eq]
  by_contra hneg
  replace hneg := not_lt.mp hneg
  nlinarith [mul_nonpos_of_nonpos_of_nonneg hneg h3.le]

lemma operator_part (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) (hΔ : ContactIndependent E Δ)
    {Gold Y : Matrix (Fin 2) (Fin 2) ℝ} (hGold : Gold.PosDef) (hY : IsUnit Y.det) :
    ∃ C2 : ℝ,
      IsLeast {C : ℝ | 0 ≤ C ∧ ∀ w : Fin 2 → ℝ,
        (Y *ᵥ w) ⬝ᵥ fullMetric G E Δ *ᵥ (Y *ᵥ w) ≤ C ^ 2 * (w ⬝ᵥ Gold *ᵥ w)} C2 ∧
      C2 ^ 2 ≤ tau G E Δ Gold Y ∧ tau G E Δ Gold Y ≤ 2 * C2 ^ 2 := by
  have hM := conj_posDef hG hE hΔ hY
  have hτ := tau_pos hG hE hΔ hGold hY
  have hset : {C : ℝ | 0 ≤ C ∧ ∀ w : Fin 2 → ℝ,
      (Y *ᵥ w) ⬝ᵥ fullMetric G E Δ *ᵥ (Y *ᵥ w) ≤ C ^ 2 * (w ⬝ᵥ Gold *ᵥ w)} =
      {C : ℝ | 0 ≤ C ∧ ∀ w : Fin 2 → ℝ,
        w ⬝ᵥ (Yᵀ * fullMetric G E Δ * Y) *ᵥ w ≤ C ^ 2 * (w ⬝ᵥ Gold *ᵥ w)} := by
    ext C
    simp only [Set.mem_ofPred_eq, quad_form]
  rw [hset]
  obtain ⟨hup, hlow⟩ := two_dim hGold hM
  rw [← tau_eq] at hup hlow
  set T : Set ℝ := {C : ℝ | 0 ≤ C ∧ ∀ w : Fin 2 → ℝ,
    w ⬝ᵥ (Yᵀ * fullMetric G E Δ * Y) *ᵥ w ≤ C ^ 2 * (w ⬝ᵥ Gold *ᵥ w)} with hT
  have hmem : Real.sqrt (tau G E Δ Gold Y) ∈ T := by
    refine ⟨Real.sqrt_nonneg _, fun w => ?_⟩
    rw [Real.sq_sqrt hτ.le]
    exact hup w
  have hclosed : IsClosed T := by
    have : IsClosed {C : ℝ | ∀ w : Fin 2 → ℝ,
        w ⬝ᵥ (Yᵀ * fullMetric G E Δ * Y) *ᵥ w ≤ C ^ 2 * (w ⬝ᵥ Gold *ᵥ w)} := by
      rw [Set.ofPred_forall]
      exact isClosed_iInter fun w => isClosed_le continuous_const (by fun_prop)
    exact isClosed_Ici.inter this
  have hbdd : BddBelow T := ⟨0, fun C hC => hC.1⟩
  have hinf : sInf T ∈ T := hclosed.csInf_mem ⟨_, hmem⟩ hbdd
  refine ⟨sInf T, ⟨hinf, fun C hC => csInf_le hbdd hC⟩, ?_, ?_⟩
  · have hle : sInf T ≤ Real.sqrt (tau G E Δ Gold Y) := csInf_le hbdd hmem
    calc sInf T ^ 2 ≤ Real.sqrt (tau G E Δ Gold Y) ^ 2 := pow_le_pow_left₀ hinf.1 hle 2
      _ = tau G E Δ Gold Y := Real.sq_sqrt hτ.le
  · exact hlow _ hinf.2

lemma lift_bound (hG : G.PosDef) (hE : LinearIndependent ℝ Eᵀ) (hΔ : ContactIndependent E Δ)
    {Gold Y : Matrix (Fin 2) (Fin 2) ℝ} (hGold : Gold.PosDef) (hY : IsUnit Y.det)
    (p : ℕ) (W : Matrix (Fin p) (Fin 2) ℝ) (hW : Wᵀ * W = fullMetric G E Δ)
    (g : (Fin 2 → ℝ) → ℝ) (hg : ∀ w, 0 ≤ g w ∧ w ⬝ᵥ Gold *ᵥ w ≤ g w ^ 2) (w : Fin 2 → ℝ) :
    ∑ i, |(W *ᵥ (Y *ᵥ w)) i| ≤ Real.sqrt (p * tau G E Δ Gold Y) * g w := by
  have hM := conj_posDef hG hE hΔ hY
  have hτ := tau_pos hG hE hΔ hGold hY
  have hup := (two_dim hGold hM).1 w
  rw [← tau_eq] at hup
  set v : Fin p → ℝ := W *ᵥ (Y *ᵥ w) with hv
  have hvv : ∑ i, v i ^ 2 = w ⬝ᵥ (Yᵀ * fullMetric G E Δ * Y) *ᵥ w := by
    rw [← quad_form Y w, ← hW, ← mulVec_mulVec, ← bil]
    simp [hv, dotProduct, sq]
  have h1 : (∑ i, |v i|) ^ 2 ≤ p * ∑ i, |v i| ^ 2 := by
    simpa using sq_sum_le_card_mul_sum_sq (s := Finset.univ) (f := fun i => |v i|)
  simp only [sq_abs] at h1
  have h2 : w ⬝ᵥ (Yᵀ * fullMetric G E Δ * Y) *ᵥ w ≤ tau G E Δ Gold Y * g w ^ 2 :=
    hup.trans (mul_le_mul_of_nonneg_left (hg w).2 hτ.le)
  have h3 : (∑ i, |v i|) ^ 2 ≤ (p * tau G E Δ Gold Y) * g w ^ 2 := by
    rw [hvv] at h1
    nlinarith [(Nat.cast_nonneg p : (0 : ℝ) ≤ p)]
  have hpτ : 0 ≤ (p : ℝ) * tau G E Δ Gold Y := mul_nonneg (Nat.cast_nonneg p) hτ.le
  calc ∑ i, |v i| = Real.sqrt ((∑ i, |v i|) ^ 2) :=
        (Real.sqrt_sq (Finset.sum_nonneg fun i _ => abs_nonneg _)).symm
    _ ≤ Real.sqrt ((p * tau G E Δ Gold Y) * g w ^ 2) := Real.sqrt_le_sqrt h3
    _ = Real.sqrt (p * tau G E Δ Gold Y) * g w := by
        rw [Real.sqrt_mul hpτ, Real.sqrt_sq (hg w).1]

end Operator

lemma empty_contacts {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ) (E : Matrix (Fin n) (Fin 2) ℝ)
    (Δ : Matrix (Fin n) (Fin 0) ℝ) (Gold Y : Matrix (Fin 2) (Fin 2) ℝ) :
    correctionTrace G E Δ Gold Y = 0 := by
  have h0 : ∀ (A : Matrix (Fin 2) (Fin 0) ℝ) (B : Matrix (Fin 0) (Fin 2) ℝ), A * B = 0 := by
    intro A B
    ext i j
    simp [mul_apply]
  unfold correctionTrace
  rw [fullMetric, add_sub_cancel_left, h0]
  simp

theorem claim : statement := by
  refine ⟨fun n m G E Δ hG hE hΔ => ⟨baseMetric_quotient hG hE, innovation_posDef hG hE hΔ,
    fullMetric_quotient hG hE hΔ, fun Gold Y hGold hY => ⟨operator_part hG hE hΔ hGold hY,
    exists_ldl (innovation_posDef hG hE hΔ),
    fun L d hL h => correction_formula hG hE hΔ Gold Y hL h,
    fun p W hW g hg w => lift_bound hG hE hΔ hGold hY p W hW g hg w⟩⟩,
    fun n G E Δ Gold Y => empty_contacts G E Δ Gold Y⟩

end Collatz.L3213
