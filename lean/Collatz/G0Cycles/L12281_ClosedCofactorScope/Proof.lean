/-
Collatz/G0Cycles/L12281_ClosedCofactorScope/Proof.lean -- proof of claim
L12281.

Wiki claim: wiki/theory/g0_cycles/L12281_closed_cofactor_scope (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Closing row: with `t_j = 2^(B_j) x_j` the labels satisfy
  `t_(j+1) = mu t_j + c 2^(B_j)`, hence `t_j = mu^j x_0 + ...` and the
  specified `x_0` closes (`labels_length`).
* Cofactor identity: Horner recursion for `T` and `S`, telescoped by
  induction (`cofactor_identity`).
* Integrality: the coefficients of `T` are the `t_j`; descending
  induction over the labels uses that `mu` is odd (`labels_int`).
* Quotient: `R/(X - mu)` is `Z/DZ` through the evaluation at `mu`.
* Norms: the multiplication matrix of `T` on the power basis is a
  diagonal conjugate of a column shift of the lag matrix, and the norm of
  `X - mu` is read off the characteristic polynomial of `X`.
* Field case: `X^K - 2^A` is irreducible for coprime `A, K` through the
  degree of a root of `Y^K - 2`.
* Counterexample: explicit labels, and a kernel vector modulo `7` and
  `233` of the multiplication matrix of `S`.
-/
import Collatz.G0Cycles.L12281_ClosedCofactorScope.Statement
import Mathlib.GroupTheory.Perm.Fin
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.FieldTheory.KummerPolynomial
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Tactic.NormNum.Prime
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv

namespace Collatz.L12281

open Polynomial

/-! Closing row -/

theorem prefixSum_zero (w : List ℕ) : prefixSum w 0 = 0 := by
  simp [prefixSum]

theorem prefixSum_length (w : List ℕ) : prefixSum w w.length = w.sum := by
  simp [prefixSum]

theorem prefixSum_succ (w : List ℕ) {j : ℕ} (hj : j < w.length) :
    prefixSum w (j + 1) = prefixSum w j + w.getD j 0 := by
  rw [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hj]
  simp [prefixSum, List.sum_take_succ _ _ hj]

/-- `t_j = 2^(B_j) x_j`. -/
noncomputable def tt (mu c : ℤ) (w : List ℕ) (j : ℕ) : ℚ :=
  (2 : ℚ) ^ prefixSum w j * labels mu c w j

theorem tt_zero (mu c : ℤ) (w : List ℕ) : tt mu c w 0 = labels mu c w 0 := by
  simp [tt, prefixSum_zero]

theorem tt_succ (mu c : ℤ) (w : List ℕ) {j : ℕ} (hj : j < w.length) :
    tt mu c w (j + 1) = mu * tt mu c w j + c * 2 ^ prefixSum w j := by
  have h2 : (2 : ℚ) ^ w.getD j 0 ≠ 0 := by positivity
  have h : (2 : ℚ) ^ w.getD j 0 * labels mu c w (j + 1) = mu * labels mu c w j + c := by
    simp only [labels]
    field_simp
  unfold tt
  rw [prefixSum_succ w hj, pow_add]
  linear_combination (2 : ℚ) ^ prefixSum w j * h

theorem tt_closed (mu c : ℤ) (w : List ℕ) :
    ∀ j, j ≤ w.length → tt mu c w j
      = (mu : ℚ) ^ j * labels mu c w 0
        + c * ∑ i ∈ Finset.range j, (mu : ℚ) ^ (j - 1 - i) * 2 ^ prefixSum w i := by
  intro j
  induction j with
  | zero => intro _; simp [tt_zero]
  | succ j ih =>
    intro hj
    rw [tt_succ mu c w (by omega), ih (by omega), Finset.sum_range_succ, pow_succ]
    have : ∑ i ∈ Finset.range j, (mu : ℚ) ^ (j + 1 - 1 - i) * 2 ^ prefixSum w i
        = mu * ∑ i ∈ Finset.range j, (mu : ℚ) ^ (j - 1 - i) * 2 ^ prefixSum w i := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i hi => ?_
      have hi := Finset.mem_range.mp hi
      rw [show j + 1 - 1 - i = (j - 1 - i) + 1 by omega, pow_succ]
      ring
    rw [this]
    simp
    ring

theorem eval_numerator (mu c : ℤ) (w : List ℕ) :
    (((numerator c w).eval mu : ℤ) : ℚ)
      = c * ∑ i ∈ Finset.range w.length, (mu : ℚ) ^ (w.length - 1 - i) * 2 ^ prefixSum w i := by
  simp only [numerator, eval_mul, eval_C, eval_finsetSum, eval_pow, eval_X]
  push_cast
  congr 1
  exact Finset.sum_congr rfl fun i _ => by ring

theorem denom_cast (mu : ℤ) (w : List ℕ) :
    (denom mu w : ℚ) = 2 ^ w.sum - (mu : ℚ) ^ w.length := by
  simp [denom]

theorem labels_length (mu c : ℤ) (w : List ℕ) (hD : denom mu w ≠ 0) :
    labels mu c w w.length = labels mu c w 0 := by
  have hD' : (denom mu w : ℚ) ≠ 0 := by exact_mod_cast hD
  have h0 : (((numerator c w).eval mu : ℤ) : ℚ) = denom mu w * labels mu c w 0 := by
    simp only [labels]
    field_simp
  have h := tt_closed mu c w w.length le_rfl
  rw [← eval_numerator, h0, denom_cast] at h
  unfold tt at h
  rw [prefixSum_length] at h
  have h2 : (2 : ℚ) ^ w.sum ≠ 0 := by positivity
  apply mul_left_cancel₀ h2
  linear_combination h

/-! Cofactor identity -/

theorem horner (f : ℕ → ℚ) (n : ℕ) :
    ∑ j ∈ Finset.range (n + 1), C (f j) * (X : ℚ[X]) ^ (n + 1 - 1 - j)
      = X * ∑ j ∈ Finset.range n, C (f j) * (X : ℚ[X]) ^ (n - 1 - j) + C (f n) := by
  rw [Finset.sum_range_succ, Finset.mul_sum]
  simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, mul_one]
  congr 1
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi := Finset.mem_range.mp hi
  rw [show n - i = (n - 1 - i) + 1 by omega, pow_succ]
  ring

theorem cofactor_identity_aux (mu c : ℤ) (w : List ℕ) :
    ∀ m, m + 1 ≤ w.length →
      (X - C (mu : ℚ)) * ∑ j ∈ Finset.range (m + 1), C (tt mu c w j) * (X : ℚ[X]) ^ (m + 1 - 1 - j)
        = C (tt mu c w 0) * X ^ (m + 1)
          + X * ∑ j ∈ Finset.range m, C (c * (2 : ℚ) ^ prefixSum w j) * (X : ℚ[X]) ^ (m - 1 - j)
          - C ((mu : ℚ) * tt mu c w m) := by
  intro m
  induction m with
  | zero =>
    intro _
    simp only [zero_add, Finset.sum_range_one, Nat.sub_self, pow_zero, mul_one, Finset.range_zero,
      Finset.sum_empty, mul_zero, pow_one, map_mul]
    ring
  | succ m ih =>
    intro hm
    rw [horner (tt mu c w) (m + 1), horner (fun j => c * (2 : ℚ) ^ prefixSum w j) m]
    have h := tt_succ mu c w (show m < w.length by omega)
    have h' := congrArg (C : ℚ →+* ℚ[X]) h
    simp only [map_add, map_mul] at h'
    have ih' := ih (by omega)
    simp only [map_mul] at ih' h' ⊢
    linear_combination (X : ℚ[X]) * ih' + X * h'

theorem length_pos (mu : ℤ) (w : List ℕ) (hD : denom mu w ≠ 0) : 0 < w.length := by
  rcases w with _ | ⟨a, w⟩
  · simp [denom] at hD
  · simp

theorem map_numerator (c : ℤ) (w : List ℕ) :
    (numerator c w).map (Int.castRingHom ℚ)
      = ∑ j ∈ Finset.range w.length,
          C (c * (2 : ℚ) ^ prefixSum w j) * (X : ℚ[X]) ^ (w.length - 1 - j) := by
  simp only [numerator, Polynomial.map_mul, Polynomial.map_sum, Polynomial.map_pow, map_C,
    Polynomial.map_X, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [eq_intCast, Int.cast_pow, Int.cast_ofNat, map_mul]
  ring

theorem cofactor_identity (mu c : ℤ) (w : List ℕ) (hD : denom mu w ≠ 0) :
    (X - C (mu : ℚ)) * cofactor mu c w
      = (numerator c w).map (Int.castRingHom ℚ)
        + C (labels mu c w 0) * (X ^ w.length - C ((2 : ℚ) ^ w.sum)) := by
  obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero (length_pos mu w hD).ne'
  have key := cofactor_identity_aux mu c w m (by omega)
  have hcof : cofactor mu c w
      = ∑ j ∈ Finset.range (m + 1), C (tt mu c w j) * (X : ℚ[X]) ^ (m + 1 - 1 - j) := by
    simp only [cofactor, tt, hm]
  have hnum := map_numerator c w
  rw [hm] at hnum
  rw [horner (fun j => c * (2 : ℚ) ^ prefixSum w j) m] at hnum
  have hcl := tt_succ mu c w (show m < w.length by omega)
  have hK := labels_length mu c w hD
  have hA : tt mu c w (m + 1) = 2 ^ w.sum * labels mu c w 0 := by
    have h := hK
    rw [hm] at h
    rw [← prefixSum_length w, hm]
    simp only [tt, h]
  have hm' : w.length = m + 1 := hm
  rw [hcof, key, hnum, hm', tt_zero]
  have h3 : (mu : ℚ) * tt mu c w m + c * 2 ^ prefixSum w m = 2 ^ w.sum * labels mu c w 0 := by
    rw [← hA, hcl]
  have h4 := congrArg (C : ℚ →+* ℚ[X]) h3
  simp only [map_add, map_mul] at h4 ⊢
  linear_combination (-1 : ℚ[X]) * h4

/-! Integrality criterion -/

theorem coeff_cofactor (mu c : ℤ) (w : List ℕ) (n : ℕ) :
    (cofactor mu c w).coeff n
      = if n < w.length then tt mu c w (w.length - 1 - n) else 0 := by
  simp only [cofactor, finsetSum_coeff, coeff_C_mul_X_pow]
  split_ifs with hn
  · rw [Finset.sum_eq_single (w.length - 1 - n)]
    · rw [if_pos (by omega)]
      rfl
    · intro j hj hne
      rw [if_neg]
      have := Finset.mem_range.mp hj
      omega
    · intro h
      exact absurd (Finset.mem_range.mpr (by omega)) h
  · refine Finset.sum_eq_zero fun j hj => ?_
    have := Finset.mem_range.mp hj
    rw [if_neg]
    omega

theorem int_of_odd (mu : ℤ) (hmu : Odd mu) (r : ℚ) (n : ℕ)
    (h1 : ∃ z : ℤ, r * 2 ^ n = z) (h2 : ∃ z : ℤ, (mu : ℚ) * r = z) : ∃ z : ℤ, r = z := by
  obtain ⟨a, ha⟩ := h1
  obtain ⟨b, hb⟩ := h2
  have hab : mu * a = 2 ^ n * b := by
    have : ((mu * a : ℤ) : ℚ) = ((2 ^ n * b : ℤ) : ℚ) := by
      push_cast
      rw [← ha, ← hb]
      ring
    exact_mod_cast this
  obtain ⟨k, hk⟩ := hmu
  have hcop : IsCoprime ((2 : ℤ) ^ n) mu :=
    IsCoprime.pow_left ⟨-k, 1, by rw [hk]; ring⟩
  have hdvd : (2 : ℤ) ^ n ∣ a := by
    refine hcop.dvd_of_dvd_mul_right ⟨b, ?_⟩
    rw [mul_comm]
    exact hab
  obtain ⟨z, hz⟩ := hdvd
  refine ⟨z, ?_⟩
  have h2n : (2 : ℚ) ^ n ≠ 0 := by positivity
  apply mul_right_cancel₀ h2n
  rw [ha, hz]
  push_cast
  ring

theorem labels_int (mu c : ℤ) (w : List ℕ) (hmu : Odd mu) (hD : denom mu w ≠ 0)
    (h0 : ∃ z : ℤ, labels mu c w 0 = z) (ht : ∀ j < w.length, ∃ z : ℤ, tt mu c w j = z) :
    ∀ d, d ≤ w.length → ∃ z : ℤ, labels mu c w (w.length - d) = z := by
  intro d
  induction d with
  | zero =>
    intro _
    rw [Nat.sub_zero, labels_length mu c w hD]
    exact h0
  | succ d ih =>
    intro hd
    obtain ⟨z1, hz1⟩ := ih (by omega)
    have hj : w.length - (d + 1) < w.length := by omega
    have hrec := tt_succ mu c w hj
    have hlab : (2 : ℚ) ^ w.getD (w.length - (d + 1)) 0 * labels mu c w (w.length - (d + 1) + 1)
        = mu * labels mu c w (w.length - (d + 1)) + c := by
      simp only [labels]
      field_simp
    rw [show w.length - (d + 1) + 1 = w.length - d by omega, hz1] at hlab
    obtain ⟨z2, hz2⟩ := ht _ hj
    refine int_of_odd mu hmu _ (prefixSum w (w.length - (d + 1))) ⟨z2, ?_⟩
      ⟨2 ^ w.getD (w.length - (d + 1)) 0 * z1 - c, ?_⟩
    · rw [← hz2]
      simp only [tt]
      ring
    · push_cast
      linear_combination -hlab

theorem integral_iff (mu c : ℤ) (w : List ℕ) (hmu : Odd mu) (hD : denom mu w ≠ 0) :
    (∀ n : ℕ, ∃ z : ℤ, (cofactor mu c w).coeff n = z) ↔
      ∀ j < w.length, ∃ z : ℤ, labels mu c w j = z := by
  constructor
  · intro h
    have ht : ∀ j < w.length, ∃ z : ℤ, tt mu c w j = z := by
      intro j hj
      obtain ⟨z, hz⟩ := h (w.length - 1 - j)
      rw [coeff_cofactor, if_pos (by omega), show w.length - 1 - (w.length - 1 - j) = j by omega]
        at hz
      exact ⟨z, hz⟩
    have h0 : ∃ z : ℤ, labels mu c w 0 = z := by
      obtain ⟨z, hz⟩ := ht 0 (length_pos mu w hD)
      exact ⟨z, by rw [← tt_zero]; exact hz⟩
    intro j hj
    have := labels_int mu c w hmu hD h0 ht (w.length - j) (by omega)
    rwa [show w.length - (w.length - j) = j by omega] at this
  · intro h n
    rw [coeff_cofactor]
    split_ifs with hn
    · obtain ⟨z, hz⟩ := h (w.length - 1 - n) (by omega)
      exact ⟨2 ^ prefixSum w (w.length - 1 - n) * z, by simp [tt, hz]⟩
    · exact ⟨0, by simp⟩

/-! The quotient `R / (X - mu)` -/

theorem quotient_equiv (mu : ℤ) (w : List ℕ) :
    Nonempty (AdjoinRoot (relationZ w) ⧸ Ideal.span {AdjoinRoot.mk (relationZ w) (X - C mu)}
      ≃+* ℤ ⧸ Ideal.span {denom mu w}) := by
  set g := relationZ w with hg
  set J : Ideal (AdjoinRoot g) := Ideal.span {AdjoinRoot.mk g (X - C mu)} with hJ
  set I : Ideal ℤ := Ideal.span {denom mu w} with hI
  have hDI : ((denom mu w : ℤ) : ℤ ⧸ I) = 0 := by
    rw [← eq_intCast (Ideal.Quotient.mk I)]
    exact Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.subset_span rfl)
  -- the map `R/J → Z/D`
  have hlift : eval₂ (Int.castRingHom (ℤ ⧸ I)) ((mu : ℤ) : ℤ ⧸ I) g = 0 := by
    simp only [hg, relationZ, eval₂_sub, eval₂_pow, eval₂_X, eval₂_C, Int.coe_castRingHom,
      Int.cast_pow, Int.cast_ofNat]
    have := hDI
    simp only [denom, Int.cast_sub, Int.cast_pow, Int.cast_ofNat] at this
    linear_combination (-1 : ℤ ⧸ I) * this
  let F0 : AdjoinRoot g →+* ℤ ⧸ I :=
    AdjoinRoot.lift (Int.castRingHom (ℤ ⧸ I)) ((mu : ℤ) : ℤ ⧸ I) hlift
  have hF0 : ∀ z : ℤ, F0 (algebraMap ℤ (AdjoinRoot g) z) = (z : ℤ ⧸ I) := by
    intro z
    simp [F0, eq_intCast]
  have hFJ : J ≤ RingHom.ker F0 := by
    rw [hJ, Ideal.span_le]
    rintro _ rfl
    simp [F0, AdjoinRoot.lift_root, AdjoinRoot.mk_X]
  let F : AdjoinRoot g ⧸ J →+* ℤ ⧸ I := Ideal.Quotient.lift J F0 (fun a ha => hFJ ha)
  -- the map `Z/D → R/J`
  have hXJ : Ideal.Quotient.mk J (AdjoinRoot.root g) = Ideal.Quotient.mk J (algebraMap ℤ _ mu) := by
    rw [Ideal.Quotient.eq]
    refine Ideal.subset_span ?_
    simp [AdjoinRoot.mk_X]
  have hDJ : Ideal.Quotient.mk J (algebraMap ℤ (AdjoinRoot g) (denom mu w)) = 0 := by
    have h1 : (AdjoinRoot.root g) ^ w.length = algebraMap ℤ (AdjoinRoot g) (2 ^ w.sum) := by
      have := AdjoinRoot.eval₂_root g
      simp only [hg, relationZ, eval₂_sub, eval₂_pow, eval₂_X, eval₂_C, sub_eq_zero] at this
      rw [AdjoinRoot.algebraMap_eq]
      exact this
    have h2 := congrArg (Ideal.Quotient.mk J) h1
    rw [map_pow, hXJ, ← map_pow] at h2
    simp only [denom, map_sub, map_pow, map_intCast, eq_intCast] at h2 ⊢
    push_cast at h2 ⊢
    linear_combination (-1 : AdjoinRoot g ⧸ J) * h2
  let G : ℤ ⧸ I →+* AdjoinRoot g ⧸ J :=
    Ideal.Quotient.lift I ((Ideal.Quotient.mk J).comp (algebraMap ℤ (AdjoinRoot g)))
      (fun a ha => by
        obtain ⟨k, rfl⟩ := Ideal.mem_span_singleton.mp ha
        simp only [RingHom.comp_apply, map_mul, hDJ, zero_mul])
  refine ⟨RingEquiv.ofRingHom F G ?_ ?_⟩
  · refine Ideal.Quotient.ringHom_ext (RingHom.ext_int _ _)
  · refine Ideal.Quotient.ringHom_ext (AdjoinRoot.ringHom_ext (RingHom.ext_int _ _) ?_)
    simp [F, G, F0, hXJ]

/-! Multiplication matrices on the power basis -/

section Norm

variable {K : ℕ} (a : ℚ)

theorem monic_rel [NeZero K] : (X ^ K - C a : ℚ[X]).Monic := monic_X_pow_sub_C a (NeZero.ne K)

theorem natDegree_rel [NeZero K] : (X ^ K - C a : ℚ[X]).natDegree = K := natDegree_X_pow_sub_C

noncomputable def relBasis [NeZero K] : Module.Basis (Fin K) ℚ (AdjoinRoot (X ^ K - C a : ℚ[X])) :=
  (AdjoinRoot.powerBasis' (monic_rel a)).basis.reindex (finCongr (natDegree_rel a))

theorem relBasis_apply [NeZero K] (i : Fin K) :
    relBasis a i = AdjoinRoot.root (X ^ K - C a : ℚ[X]) ^ (i : ℕ) := by
  simp [relBasis, Module.Basis.reindex_apply, PowerBasis.coe_basis]
  rfl

theorem root_pow_card :
    AdjoinRoot.root (X ^ K - C a : ℚ[X]) ^ K = algebraMap ℚ _ a := by
  have := AdjoinRoot.eval₂_root (X ^ K - C a : ℚ[X])
  simp only [eval₂_sub, eval₂_pow, eval₂_X, eval₂_C, sub_eq_zero] at this
  rw [AdjoinRoot.algebraMap_eq]
  exact this

theorem root_pow_eq (n : ℕ) :
    AdjoinRoot.root (X ^ K - C a : ℚ[X]) ^ n
      = algebraMap ℚ _ (a ^ (n / K)) * AdjoinRoot.root (X ^ K - C a : ℚ[X]) ^ (n % K) := by
  conv_lhs => rw [← Nat.div_add_mod n K, pow_add, pow_mul, root_pow_card]
  rw [map_pow]

theorem div_eq_ite [NeZero K] (m j : Fin K) :
    ((m : ℕ) + j) / K = if ((m + j : Fin K) : ℕ) < j then 1 else 0 := by
  have hm := m.isLt
  have hj := j.isLt
  rw [Fin.val_add]
  by_cases h : (m : ℕ) + j < K
  · rw [Nat.div_eq_of_lt h, Nat.mod_eq_of_lt h, if_neg (by omega)]
  · have h1 : ((m : ℕ) + j) / K = 1 := by
      apply Nat.div_eq_of_lt_le <;> omega
    have h2 : ((m : ℕ) + j) % K = (m + j) - K := by
      rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
    rw [h1, h2, if_pos (by omega)]

/-- The class of `sum_{m<K} τ_m X^m` times `root^j` in the basis. -/
theorem mk_mul_root_pow [NeZero K] (τ : ℕ → ℚ) (j : Fin K) :
    AdjoinRoot.mk (X ^ K - C a : ℚ[X]) (∑ m ∈ Finset.range K, C (τ m) * X ^ m)
        * AdjoinRoot.root (X ^ K - C a : ℚ[X]) ^ (j : ℕ)
      = ∑ i : Fin K, (τ ((i - j : Fin K) : ℕ) * a ^ (if (i : ℕ) < j then 1 else 0)) •
          AdjoinRoot.root (X ^ K - C a : ℚ[X]) ^ (i : ℕ) := by
  set u := AdjoinRoot.root (X ^ K - C a : ℚ[X]) with hu
  have h1 : AdjoinRoot.mk (X ^ K - C a : ℚ[X]) (∑ m ∈ Finset.range K, C (τ m) * X ^ m)
      = ∑ m : Fin K, algebraMap ℚ _ (τ m) * u ^ (m : ℕ) := by
    rw [map_sum, ← Fin.sum_univ_eq_sum_range (fun m => AdjoinRoot.mk (X ^ K - C a : ℚ[X]) (C (τ m) * X ^ m))]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [map_mul, AdjoinRoot.mk_C, map_pow, AdjoinRoot.mk_X]
    rfl
  rw [h1, Finset.sum_mul]
  have h2 : ∀ m : Fin K, algebraMap ℚ _ (τ m) * u ^ (m : ℕ) * u ^ (j : ℕ)
      = (fun i : Fin K => (τ ((i - j : Fin K) : ℕ) * a ^ (if (i : ℕ) < j then 1 else 0)) •
          u ^ (i : ℕ)) (m + j) := by
    intro m
    simp only [add_sub_cancel_right]
    rw [mul_assoc, ← pow_add, root_pow_eq, ← div_eq_ite, Fin.val_add, Algebra.smul_def, map_mul]
    simp only [hu]
    ring
  rw [Finset.sum_congr rfl fun m _ => h2 m]
  exact Equiv.sum_comp (Equiv.addRight j) (fun i : Fin K => (τ ((i - j : Fin K) : ℕ) * a ^ (if (i : ℕ) < j then 1 else 0)) • u ^ (i : ℕ))

theorem norm_eq_det [NeZero K] (f : ℚ[X]) (hf : f.natDegree < K) :
    Algebra.norm ℚ (AdjoinRoot.mk (X ^ K - C a : ℚ[X]) f)
      = (Matrix.of fun i j : Fin K =>
          f.coeff ((i - j : Fin K) : ℕ) * a ^ (if (i : ℕ) < j then 1 else 0)).det := by
  rw [Algebra.norm_eq_matrix_det (relBasis a)]
  congr 1
  ext i j
  rw [Algebra.leftMulMatrix_eq_repr_mul, relBasis_apply]
  have hf' : f = ∑ m ∈ Finset.range K, C (f.coeff m) * X ^ m := by
    refine (as_sum_range' f K hf).trans (Finset.sum_congr rfl fun i _ => ?_)
    rw [C_mul_X_pow_eq_monomial]
  conv_lhs => rw [hf']
  rw [mk_mul_root_pow a (fun m => f.coeff m) j]
  simp_rw [← relBasis_apply]
  rw [Module.Basis.repr_sum_self]
  rfl

theorem norm_X_sub [NeZero K] (b : ℚ) :
    Algebra.norm ℚ (AdjoinRoot.mk (X ^ K - C a : ℚ[X]) (X - C b)) = (-1) ^ K * (b ^ K - a) := by
  set pb := AdjoinRoot.powerBasis' (monic_rel (K := K) a) with hpb
  have hchar : (Algebra.leftMulMatrix pb.basis pb.gen).charpoly = X ^ K - C a := by
    rw [charpoly_leftMulMatrix, hpb, AdjoinRoot.powerBasis'_gen,
      AdjoinRoot.minpoly_root (monic_rel (K := K) a).ne_zero, (monic_rel (K := K) a).leadingCoeff]
    simp
  rw [Algebra.norm_eq_matrix_det pb.basis]
  have h1 : AdjoinRoot.mk (X ^ K - C a : ℚ[X]) (X - C b) = pb.gen - algebraMap ℚ _ b := by
    rw [map_sub, AdjoinRoot.mk_X, AdjoinRoot.mk_C]
    rfl
  rw [h1, map_sub, AlgHom.commutes]
  have h2 := Matrix.eval_charpoly (Algebra.leftMulMatrix pb.basis pb.gen) b
  rw [hchar] at h2
  have h3 : (Algebra.leftMulMatrix pb.basis pb.gen
        - algebraMap ℚ (Matrix (Fin pb.dim) (Fin pb.dim) ℚ) b)
      = -(Matrix.scalar (Fin pb.dim) b - Algebra.leftMulMatrix pb.basis pb.gen) := by
    rw [neg_sub]
    rfl
  rw [h3, Matrix.det_neg, ← h2]
  simp [hpb]

end Norm

/-! The weighted circulant and the lag matrix -/

theorem val_sub_fin {K : ℕ} (i j : Fin K) :
    ((i - j : Fin K) : ℕ) = if (j : ℕ) ≤ i then (i : ℕ) - j else K + i - j := by
  split_ifs with h
  · exact Fin.coe_sub_iff_le.mpr h
  · exact Fin.coe_sub_iff_lt.mpr (by omega)

theorem mod_idx {K : ℕ} (s r : ℕ) (hs : s < K) (hr : r < K) :
    (s + K - r) % K = if r ≤ s then s - r else K + s - r := by
  split_ifs with h
  · rw [show s + K - r = (s - r) + K by omega, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
  · rw [show K + s - r = s + K - r by omega]
    exact Nat.mod_eq_of_lt (by omega)

theorem finRotate_symm_val (n : ℕ) (j : Fin (n + 1)) :
    (((finRotate (n + 1)).symm j : Fin (n + 1)) : ℕ) = if (j : ℕ) = 0 then n else (j : ℕ) - 1 := by
  set x := (finRotate (n + 1)).symm j with hx
  have hj : j = x + 1 := by
    rw [← finRotate_succ_apply]
    simp [x]
  rw [hj, Fin.val_add_one]
  by_cases h : x = Fin.last n
  · simp [h]
  · have : (x : ℕ) < n := by
      have := Fin.val_lt_last h
      simpa using this
    simp [h]

theorem det_lag (n : ℕ) (θ : ℝ) (hθ : θ ≠ 0) (t : ℕ → ℝ) :
    (Matrix.of fun i j : Fin (n + 1) =>
        t (n - ((i - j : Fin (n + 1)) : ℕ)) * (θ ^ (n + 1)) ^ (if (i : ℕ) < j then 1 else 0)).det
      = (-1) ^ n * (θ ^ (n + 1)) ^ n *
        (Matrix.of fun r s : Fin (n + 1) =>
          t ((s + (n + 1) - r) % (n + 1)) / θ ^ ((s + (n + 1) - r) % (n + 1))).det := by
  set σ := (finRotate (n + 1)).symm with hσ
  set C : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ := Matrix.of fun r s : Fin (n + 1) =>
          t ((s + (n + 1) - r) % (n + 1)) / θ ^ ((s + (n + 1) - r) % (n + 1)) with hC
  have hentry : (Matrix.of fun i j : Fin (n + 1) =>
        t (n - ((i - j : Fin (n + 1)) : ℕ)) * (θ ^ (n + 1)) ^ (if (i : ℕ) < j then 1 else 0))
      = (θ ^ n) • (Matrix.diagonal (fun i : Fin (n + 1) => (θ ^ (i : ℕ))⁻¹)
          * C.submatrix id σ * Matrix.diagonal (fun j : Fin (n + 1) => θ ^ (j : ℕ))) := by
    ext i j
    simp only [Matrix.of_apply, Matrix.smul_apply, Matrix.mul_diagonal, Matrix.diagonal_mul,
      Matrix.submatrix_apply, id, hC, smul_eq_mul]
    have hi := i.isLt
    have hj := j.isLt
    rw [val_sub_fin, hσ, finRotate_symm_val]
    have hi' : (i : ℕ) < n + 1 := hi
    rcases le_or_gt (j : ℕ) i with hle | hlt
    · have hq : ((if (j : ℕ) = 0 then n else (j : ℕ) - 1) + (n + 1) - (i : ℕ)) % (n + 1)
          = n - ((i : ℕ) - j) := by
        by_cases h0 : (j : ℕ) = 0
        · rw [if_pos h0, mod_idx _ _ (by omega) hi', if_pos (by omega)]
          omega
        · rw [if_neg h0, mod_idx _ _ (by omega) hi', if_neg (by omega)]
          omega
      rw [hq, if_pos hle, if_neg (by omega), pow_zero, mul_one]
      have hpow : θ ^ n * θ ^ (j : ℕ) = θ ^ (n - ((i : ℕ) - j)) * θ ^ (i : ℕ) := by
        rw [← pow_add, ← pow_add]
        congr 1
        omega
      have h1 : θ ^ (i : ℕ) ≠ 0 := pow_ne_zero _ hθ
      have h2 : θ ^ (n - ((i : ℕ) - j)) ≠ 0 := pow_ne_zero _ hθ
      field_simp
      linear_combination (-(t (n - ((i : ℕ) - j)))) * hpow
    · have hq : ((if (j : ℕ) = 0 then n else (j : ℕ) - 1) + (n + 1) - (i : ℕ)) % (n + 1)
          = (j : ℕ) - 1 - i := by
        rw [if_neg (by omega), mod_idx _ _ (by omega) hi', if_pos (by omega)]
      rw [hq, if_neg (by omega), if_pos hlt, pow_one]
      have hpow : θ ^ (n + 1) * θ ^ ((j : ℕ) - 1 - i) * θ ^ (i : ℕ) = θ ^ n * θ ^ (j : ℕ) := by
        rw [← pow_add, ← pow_add, ← pow_add]
        congr 1
        omega
      have h1 : θ ^ (i : ℕ) ≠ 0 := pow_ne_zero _ hθ
      have h2 : θ ^ ((j : ℕ) - 1 - i) ≠ 0 := pow_ne_zero _ hθ
      have h3 : n - (n + 1 + (i : ℕ) - j) = (j : ℕ) - 1 - i := by omega
      rw [h3]
      field_simp
      linear_combination (t ((j : ℕ) - 1 - i)) * hpow
  rw [hentry, Matrix.det_smul, Matrix.det_mul, Matrix.det_mul, Matrix.det_diagonal,
    Matrix.det_diagonal, Matrix.det_permute' σ C, hσ, Equiv.Perm.sign_symm, sign_finRotate]
  simp only [Fintype.card_fin, Finset.prod_inv_distrib]
  have : ∏ i : Fin (n + 1), θ ^ (i : ℕ) ≠ 0 := Finset.prod_ne_zero_iff.mpr fun i _ => pow_ne_zero _ hθ
  rw [← pow_mul, mul_comm n (n + 1), pow_mul]
  push_cast
  field_simp

theorem det_lag' (K : ℕ) [NeZero K] (θ : ℝ) (hθ : θ ≠ 0) (t : ℕ → ℝ) :
    (Matrix.of fun i j : Fin K =>
        t (K - 1 - ((i - j : Fin K) : ℕ)) * (θ ^ K) ^ (if (i : ℕ) < j then 1 else 0)).det
      = (-1) ^ (K - 1) * (θ ^ K) ^ (K - 1) *
        (Matrix.of fun r s : Fin K =>
          t ((s + K - r) % K) / θ ^ ((s + K - r) % K)).det := by
  cases K with
  | zero => exact absurd rfl (NeZero.ne 0)
  | succ n => simpa using det_lag n θ hθ t

/-! The norm identities -/

theorem theta_pow (w : List ℕ) (hK : 0 < w.length) : theta w ^ w.length = 2 ^ w.sum := by
  unfold theta
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), div_mul_cancel₀ _ (by exact_mod_cast hK.ne'),
    Real.rpow_natCast]

theorem theta_ne_zero (w : List ℕ) : theta w ≠ 0 := by
  unfold theta
  positivity

theorem natDegree_cofactor_lt (mu c : ℤ) (w : List ℕ) (hK : 0 < w.length) :
    (cofactor mu c w).natDegree < w.length := by
  have : (cofactor mu c w).natDegree ≤ w.length - 1 := by
    rw [natDegree_le_iff_coeff_eq_zero]
    intro n hn
    rw [coeff_cofactor, if_neg (by omega)]
  omega

theorem algNorm_cofactor (mu c : ℤ) (w : List ℕ) (hD : denom mu w ≠ 0) :
    (algNorm w (cofactor mu c w) : ℝ)
      = (-1) ^ (w.length - 1) * 2 ^ (w.sum * (w.length - 1)) * (lagMatrix mu c w).det := by
  have hK := length_pos mu w hD
  have : NeZero w.length := ⟨hK.ne'⟩
  have h1 : algNorm w (cofactor mu c w)
      = (Matrix.of fun i j : Fin w.length =>
          (cofactor mu c w).coeff ((i - j : Fin w.length) : ℕ)
            * ((2 : ℚ) ^ w.sum) ^ (if (i : ℕ) < j then 1 else 0)).det :=
    norm_eq_det ((2 : ℚ) ^ w.sum) (cofactor mu c w) (natDegree_cofactor_lt mu c w hK)
  rw [h1, ← eq_ratCast (Rat.castHom ℝ), RingHom.map_det]
  have h2 := det_lag' w.length (theta w) (theta_ne_zero w)
    (fun j => (2 : ℝ) ^ prefixSum w j * (labels mu c w j : ℝ))
  rw [theta_pow w hK, ← pow_mul] at h2
  have h2' : (Matrix.of fun i j : Fin w.length =>
        (2 : ℝ) ^ prefixSum w (w.length - 1 - ((i - j : Fin w.length) : ℕ))
          * (labels mu c w (w.length - 1 - ((i - j : Fin w.length) : ℕ)) : ℝ)
          * ((2 : ℝ) ^ w.sum) ^ (if (i : ℕ) < j then 1 else 0)).det
      = (-1) ^ (w.length - 1) * 2 ^ (w.sum * (w.length - 1)) * (lagMatrix mu c w).det := h2
  rw [← h2']
  congr 1
  ext i j
  simp only [RingHom.mapMatrix_apply, Matrix.map_apply, Matrix.of_apply, eq_ratCast]
  rw [coeff_cofactor, if_pos (by omega)]
  push_cast
  simp [tt]

theorem algNorm_numerator (mu c : ℤ) (w : List ℕ) (hD : denom mu w ≠ 0) :
    algNorm w ((numerator c w).map (Int.castRingHom ℚ))
      = (-1) ^ w.length * ((mu : ℚ) ^ w.length - 2 ^ w.sum) * algNorm w (cofactor mu c w) := by
  have hK := length_pos mu w hD
  have : NeZero w.length := ⟨hK.ne'⟩
  have hid := cofactor_identity mu c w hD
  have hmk : AdjoinRoot.mk (relationQ w) (X - C (mu : ℚ)) * AdjoinRoot.mk (relationQ w) (cofactor mu c w)
      = AdjoinRoot.mk (relationQ w) ((numerator c w).map (Int.castRingHom ℚ)) := by
    rw [← map_mul, hid, map_add, map_mul]
    have : AdjoinRoot.mk (relationQ w) (X ^ w.length - C ((2 : ℚ) ^ w.sum)) = 0 :=
      AdjoinRoot.mk_self
    rw [this, mul_zero, add_zero]
  unfold algNorm
  rw [← hmk, map_mul]
  congr 1
  exact norm_X_sub ((2 : ℚ) ^ w.sum) (mu : ℚ)

theorem lag_det (mu c : ℤ) (w : List ℕ) (hD : denom mu w ≠ 0) :
    (lagMatrix mu c w).det
      = (algNorm w ((numerator c w).map (Int.castRingHom ℚ)) : ℝ)
        / ((denom mu w : ℝ) * 2 ^ (w.sum * (w.length - 1))) := by
  have hK := length_pos mu w hD
  obtain ⟨n, hn⟩ := Nat.exists_eq_succ_of_ne_zero hK.ne'
  have h1 := algNorm_cofactor mu c w hD
  have h2 := algNorm_numerator mu c w hD
  have hD' : (denom mu w : ℝ) ≠ 0 := by exact_mod_cast hD
  have h3 : (algNorm w ((numerator c w).map (Int.castRingHom ℚ)) : ℝ)
      = (-1) ^ w.length * ((mu : ℝ) ^ w.length - 2 ^ w.sum)
        * ((-1) ^ (w.length - 1) * 2 ^ (w.sum * (w.length - 1)) * (lagMatrix mu c w).det) := by
    rw [← h1, h2]
    push_cast
    ring
  rw [h3]
  have hden : (mu : ℝ) ^ w.length - 2 ^ w.sum = -(denom mu w : ℝ) := by
    simp [denom]
  have hsign : ((-1 : ℝ) ^ w.length * -1 * (-1) ^ (w.length - 1)) = 1 := by
    rw [hn]
    simp only [Nat.succ_sub_one]
    rw [pow_succ]
    have : ((-1 : ℝ) ^ n * (-1) ^ n) = 1 := by
      rw [← pow_add, ← two_mul, pow_mul]
      simp
    linear_combination this
  rw [hden, eq_div_iff (mul_ne_zero hD' (by positivity))]
  linear_combination (-((denom mu w : ℝ) * 2 ^ (w.sum * (w.length - 1))
    * (lagMatrix mu c w).det)) * hsign

/-! The field case -/

theorem irreducible_rel (K A : ℕ) (hK : 0 < K) (hcop : Nat.Coprime A K) :
    Irreducible (X ^ K - C ((2 : ℚ) ^ A) : ℚ[X]) := by
  set a : ℚ := (2 : ℚ) ^ A with ha
  have hne : (X ^ K - C a : ℚ[X]) ≠ 0 := X_pow_sub_C_ne_zero hK a
  have hnu : ¬ IsUnit (X ^ K - C a : ℚ[X]) := by
    rw [Polynomial.isUnit_iff_degree_eq_zero, degree_X_pow_sub_C hK, Nat.cast_eq_zero]
    exact hK.ne'
  obtain ⟨g, hg, hg'⟩ := WfDvdMonoid.exists_irreducible_factor hnu hne
  have hd_pos : 0 < g.natDegree :=
    natDegree_pos_iff_degree_pos.mpr (degree_pos_of_irreducible hg)
  have hd_le : g.natDegree ≤ K := (natDegree_le_of_dvd hg' hne).trans_eq natDegree_X_pow_sub_C
  suffices hd : g.natDegree = K from
    (associated_of_dvd_of_natDegree_le hg' hne
      (by rw [natDegree_X_pow_sub_C, hd])).irreducible hg
  have key : (Algebra.norm ℚ (AdjoinRoot.root g)) ^ K = a ^ g.natDegree := by
    have := eval₂_eq_zero_of_dvd_of_eval₂_eq_zero _ _ hg' (AdjoinRoot.eval₂_root g)
    rw [eval₂_sub, eval₂_pow, eval₂_C, eval₂_X, sub_eq_zero] at this
    rw [← map_pow, this, ← AdjoinRoot.algebraMap_eq, Algebra.norm_algebraMap,
      (AdjoinRoot.powerBasis hg.ne_zero).finrank, AdjoinRoot.powerBasis_dim hg.ne_zero]
  set q := Algebra.norm ℚ (AdjoinRoot.root g) with hq
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hv := congrArg (padicValRat 2) key
  rw [padicValRat.pow q, ha, ← pow_mul, padicValRat.pow (2 : ℚ)] at hv
  have h22 : padicValRat 2 (2 : ℚ) = 1 := by
    simpa using padicValRat.self (p := 2) (by norm_num)
  rw [h22, mul_one] at hv
  have hdvd : K ∣ A * g.natDegree := by
    have : (K : ℤ) ∣ ((A * g.natDegree : ℕ) : ℤ) := ⟨padicValRat 2 q, by
      push_cast
      exact_mod_cast hv.symm⟩
    exact_mod_cast this
  have h2 : K ∣ g.natDegree := hcop.symm.dvd_of_dvd_mul_left hdvd
  exact le_antisymm hd_le (Nat.le_of_dvd hd_pos h2)

theorem field_case (mu : ℤ) (w : List ℕ) (hD : denom mu w ≠ 0) (hcop : Nat.gcd w.sum w.length = 1) :
    Irreducible (relationQ w) ∧ IsField (AdjoinRoot (relationQ w)) := by
  have hirr : Irreducible (relationQ w) := irreducible_rel w.length w.sum (length_pos mu w hD) hcop
  have : Fact (Irreducible (relationQ w)) := ⟨hirr⟩
  exact ⟨hirr, Field.toIsField _⟩

/-! The general interface -/

theorem general : generalPart := by
  intro mu c w hmu hodd hpos hD
  exact ⟨cofactor_identity mu c w hD, integral_iff mu c w hodd hD, quotient_equiv mu w,
    algNorm_cofactor mu c w hD, lag_det mu c w hD, field_case mu w hD⟩

/-! The counterexample -/

theorem coeff_revsum (f : ℕ → ℚ) (K m : ℕ) :
    (∑ j ∈ Finset.range K, C (f j) * (X : ℚ[X]) ^ (K - 1 - j)).coeff m
      = if m < K then f (K - 1 - m) else 0 := by
  simp only [finsetSum_coeff, coeff_C_mul_X_pow]
  split_ifs with hn
  · rw [Finset.sum_eq_single (K - 1 - m)]
    · rw [if_pos (by omega)]
    · intro j hj hne
      rw [if_neg]
      have := Finset.mem_range.mp hj
      omega
    · intro h
      exact absurd (Finset.mem_range.mpr (by omega)) h
  · refine Finset.sum_eq_zero fun j hj => ?_
    have := Finset.mem_range.mp hj
    rw [if_neg]
    omega

theorem coeff_numerator (c : ℤ) (w : List ℕ) (m : ℕ) :
    ((numerator c w).map (Int.castRingHom ℚ)).coeff m
      = if m < w.length then (c : ℚ) * 2 ^ prefixSum w (w.length - 1 - m) else 0 := by
  rw [map_numerator, coeff_revsum (fun j => (c : ℚ) * 2 ^ prefixSum w j)]

theorem natDegree_numerator_lt (c : ℤ) (w : List ℕ) (hK : 0 < w.length) :
    ((numerator c w).map (Int.castRingHom ℚ)).natDegree < w.length := by
  have : ((numerator c w).map (Int.castRingHom ℚ)).natDegree ≤ w.length - 1 := by
    rw [natDegree_le_iff_coeff_eq_zero]
    intro n hn
    rw [coeff_numerator, if_neg (by omega)]
  omega

/-- The integer multiplication matrix of `S` on the power basis at the example word. -/
def exMat : Matrix (Fin 8) (Fin 8) ℤ :=
  Matrix.of fun i j => 2 ^ prefixSum exampleWord (7 - ((i - j : Fin 8) : ℕ))
    * 2 ^ (13 * if (i : ℕ) < j then 1 else 0)

theorem algNorm_ex :
    algNorm exampleWord ((numerator 1 exampleWord).map (Int.castRingHom ℚ))
      = ((exMat.det : ℤ) : ℚ) := by
  have hK : 0 < exampleWord.length := by decide
  have : NeZero exampleWord.length := ⟨hK.ne'⟩
  have h1 : algNorm exampleWord ((numerator 1 exampleWord).map (Int.castRingHom ℚ))
      = (Matrix.of fun i j : Fin exampleWord.length =>
          ((numerator 1 exampleWord).map (Int.castRingHom ℚ)).coeff ((i - j : Fin exampleWord.length) : ℕ)
            * ((2 : ℚ) ^ exampleWord.sum) ^ (if (i : ℕ) < j then 1 else 0)).det :=
    norm_eq_det ((2 : ℚ) ^ exampleWord.sum) _ (natDegree_numerator_lt 1 exampleWord hK)
  rw [h1]
  rw [← eq_intCast (Int.castRingHom ℚ), RingHom.map_det]
  congr 1
  ext i j
  simp only [RingHom.mapMatrix_apply, Matrix.of_apply]
  rw [coeff_numerator, if_pos (Fin.isLt _)]
  have hij : ∀ i j : Fin 8, (1 : ℚ) * 2 ^ prefixSum exampleWord (7 - ((i - j : Fin 8) : ℕ))
      * ((2 : ℚ) ^ 13) ^ (if (i : ℕ) < j then 1 else 0)
      = ((exMat i j : ℤ) : ℚ) := by
    intro i j
    simp only [exMat, Matrix.of_apply]
    push_cast
    rw [pow_mul, one_mul]
  exact hij i j

theorem ker7 :
    ∀ j : Fin 8, ∑ i : Fin 8, (3 : ZMod 7) ^ (i : ℕ) * ((exMat i j : ℤ) : ZMod 7) = 0 := by
  decide +kernel

theorem ker233 :
    ∀ j : Fin 8, ∑ i : Fin 8, (-3 : ZMod 233) ^ (i : ℕ) * ((exMat i j : ℤ) : ZMod 233) = 0 := by
  decide +kernel

theorem dvd_det_of_kernel (M : Matrix (Fin 8) (Fin 8) ℤ) (p : ℕ) [Fact p.Prime] (ν : ZMod p)
    (h : ∀ j : Fin 8, ∑ i : Fin 8, ν ^ (i : ℕ) * ((M i j : ℤ) : ZMod p) = 0) :
    (p : ℤ) ∣ M.det := by
  have h0 : ((M.det : ℤ) : ZMod p) = 0 := by
    have hm : ((Int.castRingHom (ZMod p)).mapMatrix M).det = 0 := by
      rw [← Matrix.det_transpose, ← Matrix.exists_mulVec_eq_zero_iff]
      refine ⟨fun i => ν ^ (i : ℕ), ?_, ?_⟩
      · intro hv
        have := congrFun hv 0
        simp at this
      · rw [Matrix.mulVec_transpose]
        ext j
        simpa [Matrix.vecMul, dotProduct] using h j
    rw [← RingHom.map_det] at hm
    simpa using hm
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h0

theorem denom_dvd_det : denom 3 exampleWord ∣ exMat.det := by
  have : Fact (Nat.Prime 7) := ⟨by norm_num⟩
  have : Fact (Nat.Prime 233) := ⟨by norm_num⟩
  have h7 := dvd_det_of_kernel exMat 7 3 ker7
  have h233 := dvd_det_of_kernel exMat 233 (-3) ker233
  have hD : denom 3 exampleWord = (7 : ℤ) * 233 := by decide
  rw [hD]
  exact IsCoprime.mul_dvd (by norm_num [Int.isCoprime_iff_gcd_eq_one]) (by exact_mod_cast h7)
    (by exact_mod_cast h233)

theorem eval_numerator_ex : (numerator 1 exampleWord).eval 3 = 7553 := by
  simp [numerator, exampleWord, prefixSum, Finset.sum_range_succ]

theorem labels_succ_eq (mu c : ℤ) (w : List ℕ) (j : ℕ) :
    labels mu c w (j + 1) = ((mu : ℚ) * labels mu c w j + c) / 2 ^ (w.getD j 0) := rfl

theorem labels_ex :
    labels 3 1 exampleWord 0 = 1079 / 233 ∧ labels 3 1 exampleWord 1 = 1735 / 233 ∧
    labels 3 1 exampleWord 2 = 2719 / 233 ∧ labels 3 1 exampleWord 3 = 4195 / 233 ∧
    labels 3 1 exampleWord 4 = 6409 / 233 ∧ labels 3 1 exampleWord 5 = 4865 / 233 ∧
    labels 3 1 exampleWord 6 = 3707 / 233 ∧ labels 3 1 exampleWord 7 = 5677 / 233 := by
  have h0 : labels 3 1 exampleWord 0 = 1079 / 233 := by
    simp only [labels, eval_numerator_ex, denom]
    norm_num [exampleWord]
  have h1 : labels 3 1 exampleWord 1 = 1735 / 233 := by
    rw [labels_succ_eq, h0]; norm_num [exampleWord]
  have h2 : labels 3 1 exampleWord 2 = 2719 / 233 := by
    rw [labels_succ_eq, h1]; norm_num [exampleWord]
  have h3 : labels 3 1 exampleWord 3 = 4195 / 233 := by
    rw [labels_succ_eq, h2]; norm_num [exampleWord]
  have h4 : labels 3 1 exampleWord 4 = 6409 / 233 := by
    rw [labels_succ_eq, h3]; norm_num [exampleWord]
  have h5 : labels 3 1 exampleWord 5 = 4865 / 233 := by
    rw [labels_succ_eq, h4]; norm_num [exampleWord]
  have h6 : labels 3 1 exampleWord 6 = 3707 / 233 := by
    rw [labels_succ_eq, h5]; norm_num [exampleWord]
  have h7 : labels 3 1 exampleWord 7 = 5677 / 233 := by
    rw [labels_succ_eq, h6]; norm_num [exampleWord]
  exact ⟨h0, h1, h2, h3, h4, h5, h6, h7⟩

theorem not_repetition :
    ¬ ∃ (v : List ℕ) (d : ℕ), 2 ≤ d ∧ exampleWord = (List.replicate d v).flatten := by
  rintro ⟨v, d, hd, h⟩
  have hs : exampleWord.sum = d * v.sum := by
    rw [h]
    simp [List.sum_flatten]
  have hl : exampleWord.length = d * v.length := by
    rw [h]
    simp [List.length_flatten]
  have h13 : d ∣ 13 := ⟨v.sum, by simpa [exampleWord] using hs⟩
  have h8 : d ∣ 8 := ⟨v.length, by simpa [exampleWord] using hl⟩
  have := Nat.dvd_gcd h13 h8
  norm_num at this
  omega

theorem counterexample_holds : counterexample := by
  obtain ⟨h0, h1, h2, h3, h4, h5, h6, h7⟩ := labels_ex
  have hlen : exampleWord.length = 8 := rfl
  refine ⟨by decide, by decide, ⟨exMat.det, algNorm_ex, denom_dvd_det⟩, ?_, ?_, ?_,
    not_repetition, ?_⟩
  · rw [eval_numerator_ex]
    decide
  · intro j hj
    rw [hlen] at hj
    interval_cases j <;> simp only [h0, h1, h2, h3, h4, h5, h6, h7] <;> norm_num
  · intro h
    obtain ⟨z, hz⟩ := h 0 (by rw [hlen]; norm_num)
    rw [h0] at hz
    have : (z : ℚ) * 233 = 1079 := by rw [← hz]; norm_num
    have : z * 233 = 1079 := by exact_mod_cast this
    omega
  · intro p hp hp8
    rw [hlen] at hp8
    refine ⟨0, by rw [hlen]; norm_num, ?_⟩
    rw [hlen]
    interval_cases p <;> simp only [h0, h1, h2, h3, h4, h5, h6, h7] <;> norm_num

theorem claim : statement := ⟨general, counterexample_holds⟩

end Collatz.L12281
