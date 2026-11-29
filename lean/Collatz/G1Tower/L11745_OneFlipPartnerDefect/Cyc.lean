/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Cyc.lean -- the reflected partner
and window identities of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* A contact pair splits `Q G = R + X^T S` with `R`, `S` of degree below the grade
  (`contact_decomp`); `Y` is `R + S`, supported below the grade (`Yc_coeff_zero`).
* Reversal of a polynomial supported below `d+1` is `X^d` times its star in the cyclic ring
  (`rev_cyc`); with the autocorrelation identity this gives `partnerIdentity_proof`.
* Cyclic reduction commutes with the shift (`Yc_shift`); comparing coefficients of the reversals
  gives `windowIdentity_proof`.
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Covol

namespace Collatz.L11745

open Polynomial

theorem revPoly_coeff (d : ℕ) (P : ℤ[X]) (i : ℕ) :
    (revPoly d P).coeff i = if i ≤ d then P.coeff (d - i) else 0 := by
  simp only [revPoly, finsetSum_coeff, coeff_C_mul, coeff_X_pow, mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_eq]
  simp [Finset.mem_range]

theorem uu_xinv (k : ℕ) (hk : 1 ≤ k) : uu k * xinv k = 1 := by
  have h1 : 1 ≤ T k := T_pos k hk
  unfold xinv uu
  rw [← pow_succ']
  rw [show T k - 1 + 1 = T k by omega]
  exact uu_pow_T k

theorem xinv_pow_T (k : ℕ) : xinv k ^ T k = 1 := by
  unfold xinv
  rw [← pow_mul, mul_comm, pow_mul]
  rw [show (Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])}) X) = uu k from rfl, uu_pow_T]
  simp

theorem starC_congr (k : ℕ) (P Q : ℤ[X])
    (h : Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])}) P =
      Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])}) Q) : starC k P = starC k Q := by
  have h1 : P - Q ∈ Ideal.span {(X ^ T k - 1 : ℤ[X])} := by
    rw [← Ideal.Quotient.eq]; exact h
  obtain ⟨t, ht⟩ := Ideal.mem_span_singleton.mp h1
  have : starC k (P - Q) = 0 := by
    unfold starC
    rw [ht, map_mul]
    simp [xinv_pow_T]
  unfold starC at this ⊢
  rw [map_sub, sub_eq_zero] at this
  exact this

theorem rev_cyc (k : ℕ) (hk : 1 ≤ k) (d : ℕ) (P : ℤ[X]) (hP : ∀ i, d < i → P.coeff i = 0) :
    Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])}) (revPoly d P) = uu k ^ d * starC k P := by
  have hdeg : P.natDegree < d + 1 := by
    have := natDegree_le_iff_coeff_eq_zero.mpr hP
    omega
  have hP' := as_sum_range' P (d + 1) hdeg
  have hs : starC k P = ∑ j ∈ Finset.range (d + 1), ((P.coeff j : ℤ) : CycRing k) * xinv k ^ j := by
    unfold starC
    conv_lhs => rw [hP']
    simp [map_sum, aeval_monomial]
  have hr : Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])}) (revPoly d P) =
      ∑ i ∈ Finset.range (d + 1), ((P.coeff (d - i) : ℤ) : CycRing k) * uu k ^ i := by
    unfold revPoly
    rw [map_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [map_mul, map_pow]
    simp [uu, C_eq_intCast]
  have hux := uu_xinv k hk
  have hj : ∀ j ∈ Finset.range (d + 1), uu k ^ d * xinv k ^ j = uu k ^ (d - j) := by
    intro j hj
    have hjd : j ≤ d := by have := Finset.mem_range.mp hj; omega
    have h1 : uu k ^ j * xinv k ^ j = 1 := by rw [← mul_pow, hux, one_pow]
    calc uu k ^ d * xinv k ^ j = uu k ^ (d - j) * (uu k ^ j * xinv k ^ j) := by
          rw [← mul_assoc, ← pow_add, Nat.sub_add_cancel hjd]
      _ = uu k ^ (d - j) := by rw [h1, mul_one]
  rw [hr, hs, Finset.mul_sum]
  have e2 : ∑ j ∈ Finset.range (d + 1), uu k ^ d * (((P.coeff j : ℤ) : CycRing k) * xinv k ^ j) =
      ∑ j ∈ Finset.range (d + 1), ((P.coeff j : ℤ) : CycRing k) * uu k ^ (d - j) := by
    refine Finset.sum_congr rfl fun j hj' => ?_
    rw [← hj j hj']; ring
  rw [e2]
  rw [← Finset.sum_range_reflect (fun j => ((P.coeff j : ℤ) : CycRing k) * uu k ^ (d - j)) (d + 1)]
  refine Finset.sum_congr rfl fun i hi => ?_
  have : i ≤ d := by have := Finset.mem_range.mp hi; omega
  simp only [Nat.add_sub_cancel]
  rw [show d - (d - i) = i by omega]

theorem coeff_QG_high (k : ℕ) (α : GaloisField 2 (2 * k)) (n : ℕ) (q : Fin (n + 1) → ℤ) (m : ℕ)
    (hm : n + T k ≤ m) : (L10758.qpoly n q * L10758.G (2 * k) α).coeff m = 0 := by
  rw [coeff_mul]
  refine Finset.sum_eq_zero fun x hx => ?_
  have hx' := Finset.HasAntidiagonal.mem_antidiagonal.mp hx
  by_cases h1 : n + 1 ≤ x.1
  · rw [L10758.qpoly_coeff, dif_neg (by omega), zero_mul]
  · have h2 : T k ≤ x.2 := by omega
    rw [L10758.G_coeff, if_neg (by unfold T at h2; omega), mul_zero]

theorem contact_decomp (k : ℕ) (_hk : 1 ≤ k) (α : GaloisField 2 (2 * k)) (n : ℕ) (hn : n < T k)
    (q : Fin (n + 1) → ℤ) (hq : q ∈ L10758.contactModule (2 * k) α n) :
    ∃ R S : ℤ[X], R.degree < n ∧ S.degree < n ∧
      L10758.qpoly n q * L10758.G (2 * k) α - R = X ^ T k * S ∧
      Yc k α (L10758.qpoly n q) = R + S := by
  obtain ⟨R, hR, S, hS0⟩ := hq
  have hS : L10758.qpoly n q * L10758.G (2 * k) α - R = X ^ T k * S := hS0
  refine ⟨R, S, hR, ?_, hS, ?_⟩
  · rw [degree_lt_iff_coeff_zero]
    intro i hi
    have h1 : (X ^ T k * S).coeff (T k + i) = S.coeff i := by
      rw [coeff_X_pow_mul']; simp
    rw [← h1, ← hS, coeff_sub, coeff_QG_high k α n q (T k + i) (by omega),
      coeff_eq_zero_of_degree_lt (lt_of_lt_of_le hR (by exact_mod_cast (by omega : n ≤ T k + i)))]
    simp
  · have hT0 : 0 < T k := by omega
    have hmon : (X ^ T k - 1 : ℤ[X]).Monic := by
      have := monic_X_pow_sub_C (1 : ℤ) (show T k ≠ 0 by omega)
      simpa using this
    have hSdeg : S.degree < n := by
      rw [degree_lt_iff_coeff_zero]
      intro i hi
      have h1 : (X ^ T k * S).coeff (T k + i) = S.coeff i := by
        rw [coeff_X_pow_mul']; simp
      rw [← h1, ← hS, coeff_sub, coeff_QG_high k α n q (T k + i) (by omega),
        coeff_eq_zero_of_degree_lt (lt_of_lt_of_le hR (by exact_mod_cast (by omega : n ≤ T k + i)))]
      simp
    unfold Yc
    refine (div_modByMonic_unique S (R + S) hmon ⟨?_, ?_⟩).2
    · have : L10758.qpoly n q * L10758.G (2 * k) α = R + X ^ T k * S := by
        rw [← hS]; ring
      rw [this]; ring
    · have h2 : (X ^ T k - 1 : ℤ[X]).degree = T k := by
        have := degree_X_pow_sub_C hT0 (1 : ℤ)
        simpa using this
      rw [h2]
      refine lt_of_le_of_lt (degree_add_le _ _) (max_lt ?_ ?_)
      · exact lt_trans hR (by exact_mod_cast hn)
      · exact lt_trans hSdeg (by exact_mod_cast hn)

theorem mk_Yc (k : ℕ) (α : GaloisField 2 (2 * k)) (P : ℤ[X]) :
    Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])}) (Yc k α P) =
      Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])}) (P * L10758.G (2 * k) α) := by
  have h := modByMonic_add_div (P * L10758.G (2 * k) α) (X ^ T k - 1 : ℤ[X])
  have h0 : Ideal.Quotient.mk (Ideal.span {(X ^ T k - 1 : ℤ[X])}) (X ^ T k - 1) = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.2 (Ideal.subset_span rfl)
  conv_rhs => rw [← h]
  rw [map_add, map_mul, h0, zero_mul, add_zero]
  rfl

theorem starC_Yc (k : ℕ) (α : GaloisField 2 (2 * k)) (P : ℤ[X]) :
    starC k (Yc k α P) = starC k P * starC k (L10758.G (2 * k) α) := by
  rw [starC_congr k _ _ (mk_Yc k α P)]
  unfold starC
  rw [map_mul]

theorem Yc_coeff_zero (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k)) (n : ℕ) (hn : n < T k)
    (q : Fin (n + 1) → ℤ) (hq : q ∈ L10758.contactModule (2 * k) α n) (i : ℕ) (hi : n ≤ i) :
    (Yc k α (L10758.qpoly n q)).coeff i = 0 := by
  obtain ⟨R, S, hR, hS, -, hY⟩ := contact_decomp k hk α n hn q hq
  rw [hY, coeff_add, coeff_eq_zero_of_degree_lt (lt_of_lt_of_le hR (by exact_mod_cast hi)),
    coeff_eq_zero_of_degree_lt (lt_of_lt_of_le hS (by exact_mod_cast hi))]
  simp

theorem partnerIdentity_proof (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k))
    (hα : ∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) : partnerIdentity k α := by
  intro q hq
  have hh1 : 1 ≤ h k := by unfold h; omega
  have hY := Yc_coeff_zero k (by omega) α (h k) (h_lt_T k hk) q hq
  have h1 := rev_cyc k (by omega) (h k - 1) (Yc k α (L10758.qpoly (h k) q))
    (fun i hi => hY i (by omega))
  have h2 := rev_cyc k (by omega) (h k) (L10758.qpoly (h k) q) (fun i hi => by
    rw [L10758.qpoly_coeff, dif_neg (by omega)])
  have hux := uu_xinv k (by omega)
  have hcorr := corrIdentity_proof k hk α hα
  unfold corrIdentity at hcorr
  unfold Tmap
  rw [map_mul, h1, h2, starC_Yc]
  have e : uu k ^ (h k - 1) = xinv k * uu k ^ h k := by
    have : uu k ^ h k = uu k * uu k ^ (h k - 1) := by
      rw [← pow_succ', Nat.sub_add_cancel hh1]
    rw [this, ← mul_assoc, mul_comm (xinv k), hux, one_mul]
  rw [e, ← hcorr]
  ring

theorem Yc_shift (k : ℕ) (hk : 1 ≤ k) (α : GaloisField 2 (2 * k)) (n : ℕ) (hn : n < T k)
    (q : Fin (n + 1) → ℤ) (hq : q ∈ L10758.contactModule (2 * k) α n) (s : ℕ)
    (hs : s + n ≤ T k) :
    Yc k α (X ^ s * L10758.qpoly n q) = X ^ s * Yc k α (L10758.qpoly n q) := by
  obtain ⟨R, S, hR, hS, hRS, hY⟩ := contact_decomp k hk α n hn q hq
  have hT0 : 0 < T k := by omega
  have hmon : (X ^ T k - 1 : ℤ[X]).Monic := by
    have := monic_X_pow_sub_C (1 : ℤ) (show T k ≠ 0 by omega)
    simpa using this
  rw [hY]
  unfold Yc
  refine (div_modByMonic_unique (X ^ s * S) (X ^ s * (R + S)) hmon ⟨?_, ?_⟩).2
  · have : L10758.qpoly n q * L10758.G (2 * k) α = R + X ^ T k * S := by
      rw [← hRS]; ring
    calc X ^ s * (R + S) + (X ^ T k - 1) * (X ^ s * S)
        = X ^ s * (R + X ^ T k * S) := by ring
      _ = X ^ s * L10758.qpoly n q * L10758.G (2 * k) α := by rw [← this]; ring
  · have h2 : (X ^ T k - 1 : ℤ[X]).degree = T k := by
      have := degree_X_pow_sub_C hT0 (1 : ℤ)
      simpa using this
    rw [h2, degree_lt_iff_coeff_zero]
    intro m hm
    rw [coeff_X_pow_mul']
    split_ifs with hsm
    · have h3 : (R + S).coeff (m - s) = 0 := by
        rw [coeff_add, coeff_eq_zero_of_degree_lt (lt_of_lt_of_le hR
          (by exact_mod_cast (by omega : n ≤ m - s))),
          coeff_eq_zero_of_degree_lt (lt_of_lt_of_le hS
          (by exact_mod_cast (by omega : n ≤ m - s)))]
        simp
      exact h3
    · rfl

theorem windowIdentity_proof (k : ℕ) (hk : 3 ≤ k) (α : GaloisField 2 (2 * k)) :
    windowIdentity k α := by
  intro e he j hj q hq
  have hhT := h_lt_T k hk
  obtain ⟨R, S, hR, hS, hRS, hY⟩ := contact_decomp k (by omega) α (h k - e) (by omega) q hq
  have hY0 := Yc_coeff_zero k (by omega) α (h k - e) (by omega) q hq
  have hshift := Yc_shift k (by omega) α (h k - e) (by omega) q hq (e - j) (by omega)
  unfold Tmap
  rw [hshift]
  ext i
  rw [coeff_X_pow_mul', revPoly_coeff, revPoly_coeff, coeff_X_pow_mul']
  set Y := Yc k α (L10758.qpoly (h k - e) q) with hYdef
  split_ifs with a b c d <;>
    first
    | rfl
    | (congr 1; omega)
    | rw [hY0 _ (by omega)]

end Collatz.L11745
