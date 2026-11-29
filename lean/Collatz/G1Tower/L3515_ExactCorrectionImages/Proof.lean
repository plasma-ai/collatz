/-
Collatz/G1Tower/L3515_ExactCorrectionImages/Proof.lean -- proof of claim L3515.

Wiki claim: wiki/theory/g1_tower/L3515_exact_correction_images (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* `hom p L B = p^L B(2/p)` as an integer for `deg B ≤ L`, additive in `B`
  (`hom_cast_rat`, `hom_cast_ring`); the image of a source is the integer
  polynomial `imgZ` (`sourceImage_eq`).
* Necessity (`imgZ_conditions`): coefficients are multiples of `2^J`
  (`X^J ∣ A_k`); dyadic contact through the evaluation `X ↦ 2 p⁻¹` into
  `ZMod (2^(L+1))` (the numerator error `E` has no terms of degree `≤ L`);
  `R(1)` divisible by `h` because `f ≡ 1 (mod (h, x^(n+1)))` in
  `(ZMod h)⟦x⟧`, `n = L - J`.
* Sufficiency (`exists_source`): realize the nonconstant coefficients with
  `gcd(2^J p^(L-J), 2^L) = 2^J`; the constant discrepancy of the
  preliminary source is divisible by `2^(L+1)` and `h`, which are coprime;
  the source `A_1 += (p x - 2) ∑ β_d x^(L-d)` shifts the constant by
  `2^(L+1) h` (`hom_sub_mul_trunc`, a Gauss-free telescoping evaluation at
  `2/p`).
* The constant polynomials of `I` follow from the module description.
-/
import Collatz.G1Tower.L3515_ExactCorrectionImages.Statement

namespace Collatz.L3515

open Polynomial

/-- `p^L B(2/p)` as an integer, for `deg B ≤ L`. -/
def hom (p L : ℕ) : ℤ[X] →+ ℤ where
  toFun B := ∑ j ∈ Finset.range (L + 1), B.coeff j * 2 ^ j * (p : ℤ) ^ (L - j)
  map_zero' := by simp
  map_add' B C := by simp [Finset.sum_add_distrib, add_mul]

theorem hom_apply (p L : ℕ) (B : ℤ[X]) :
    hom p L B = ∑ j ∈ Finset.range (L + 1), B.coeff j * 2 ^ j * (p : ℤ) ^ (L - j) := rfl

theorem hom_cast_ring {S : Type} [CommRing S] (p L : ℕ) (w : S) (hw : (p : S) * w = 1)
    (B : ℤ[X]) (hB : B.natDegree ≤ L) :
    ((hom p L B : ℤ) : S) = (p : S) ^ L * aeval (2 * w) B := by
  rw [aeval_eq_sum_range' (Nat.lt_succ_of_le hB), hom_apply, Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl fun j hj => ?_
  have hjL : j ≤ L := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
  have hpow : (p : S) ^ L = (p : S) ^ (L - j) * (p : S) ^ j := by
    rw [← pow_add, Nat.sub_add_cancel hjL]
  have h1 : (p : S) ^ j * w ^ j = 1 := by rw [← mul_pow, hw, one_pow]
  simp only [zsmul_eq_mul]
  rw [hpow, mul_pow]
  calc (B.coeff j : S) * 2 ^ j * (p : S) ^ (L - j)
      = (B.coeff j : S) * 2 ^ j * (p : S) ^ (L - j) * ((p : S) ^ j * w ^ j) := by rw [h1, mul_one]
    _ = _ := by ring

theorem hom_cast_rat (p L : ℕ) (hp : p ≠ 0) (B : ℤ[X]) (hB : B.natDegree ≤ L) :
    ((hom p L B : ℤ) : ℚ) = (p : ℚ) ^ L * (B.map (Int.castRingHom ℚ)).eval (2 / (p : ℚ)) := by
  have hw : (p : ℚ) * (p : ℚ)⁻¹ = 1 := mul_inv_cancel₀ (by exact_mod_cast hp)
  rw [hom_cast_ring p L _ hw B hB, aeval_def, eval₂_eq_eval_map]
  simp [div_eq_mul_inv]

theorem natDegree_correctionConst_le (f : PowerSeries ℤ) (L D : ℕ) (A : ℕ → ℤ[X]) :
    (correctionConst f L D A).natDegree ≤ L :=
  Nat.lt_succ_iff.mp (PowerSeries.natDegree_trunc_lt _ _)

/-- The image of a source as an integer polynomial. -/
noncomputable def imgZ (p L D : ℕ) (f : PowerSeries ℤ) (A : ℕ → ℤ[X]) : ℤ[X] :=
  ∑ k ∈ Finset.Icc 1 D, C (hom p L (A k)) * X ^ k - C (hom p L (correctionConst f L D A))

theorem sourceImage_eq (p L J D : ℕ) (hp : p ≠ 0) (f : PowerSeries ℤ) (A : ℕ → ℤ[X])
    (hA : IsSource J L D A) :
    sourceImage p L D f A = (imgZ p L D f A).map (Int.castRingHom ℚ) := by
  unfold sourceImage imgZ
  rw [Polynomial.map_sub, Polynomial.map_sum, mul_sub, Finset.mul_sum]
  congr 1
  · refine Finset.sum_congr rfl fun k hk => ?_
    rw [Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow, Polynomial.map_X, ← mul_assoc,
      ← C_mul, ← hom_cast_rat p L hp _ (hA k hk).2]
    rfl
  · rw [Polynomial.map_C, ← C_mul, ← hom_cast_rat p L hp _ (natDegree_correctionConst_le f L D A)]
    rfl

theorem natDegree_imgZ_le (p L D : ℕ) (f : PowerSeries ℤ) (A : ℕ → ℤ[X]) :
    (imgZ p L D f A).natDegree ≤ D := by
  unfold imgZ
  refine (natDegree_sub_le _ _).trans (max_le ?_ (by simp))
  refine natDegree_sum_le_of_forall_le _ _ fun k hk => ?_
  exact (natDegree_C_mul_X_pow_le _ _).trans (Finset.mem_Icc.mp hk).2

theorem coe_sum_powerSeries {ι : Type} (s : Finset ι) (g : ι → ℤ[X]) :
    ((∑ k ∈ s, g k : ℤ[X]) : PowerSeries ℤ) = ∑ k ∈ s, (g k : PowerSeries ℤ) :=
  map_sum Polynomial.coeToPowerSeries.ringHom _ _

theorem coe_X_pow_dvd {J : ℕ} {B : ℤ[X]} (h : X ^ J ∣ B) :
    (PowerSeries.X : PowerSeries ℤ) ^ J ∣ (B : PowerSeries ℤ) := by
  have := map_dvd Polynomial.coeToPowerSeries.ringHom h
  simpa using this

theorem two_pow_dvd_hom (p L J : ℕ) (B : ℤ[X]) (hB : X ^ J ∣ B) : (2 : ℤ) ^ J ∣ hom p L B := by
  rw [hom_apply]
  refine Finset.dvd_sum fun j _ => ?_
  by_cases hj : j < J
  · rw [X_pow_dvd_iff.mp hB j hj]; simp
  · exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (pow_dvd_pow (2 : ℤ) (not_lt.mp hj)) _) _

theorem X_pow_dvd_correctionConst (J L D : ℕ) (hJL : J ≤ L) (f : PowerSeries ℤ) (A : ℕ → ℤ[X])
    (hA : IsSource J L D A) : X ^ J ∣ correctionConst f L D A := by
  rw [X_pow_dvd_iff]
  intro d hd
  have hd' : d < L + 1 := by omega
  rw [correctionConst, PowerSeries.coeff_trunc]
  simp only [hd', ↓reduceIte]
  have h1 : (PowerSeries.X : PowerSeries ℤ) ^ J ∣
      ∑ k ∈ Finset.Icc 1 D, (A k : PowerSeries ℤ) * f ^ k :=
    Finset.dvd_sum fun k hk => Dvd.dvd.mul_right (coe_X_pow_dvd (hA k hk).1) _
  exact PowerSeries.X_pow_dvd_iff.mp h1 d hd

theorem two_pow_dvd_coeff_imgZ (p L J D : ℕ) (hJL : J ≤ L) (f : PowerSeries ℤ) (A : ℕ → ℤ[X])
    (hA : IsSource J L D A) (k : ℕ) : (2 : ℤ) ^ J ∣ (imgZ p L D f A).coeff k := by
  have : C ((2 : ℤ) ^ J) ∣ imgZ p L D f A := by
    unfold imgZ
    refine dvd_sub (Finset.dvd_sum fun k hk => ?_) ?_
    · exact Dvd.dvd.mul_right (map_dvd C (two_pow_dvd_hom p L J _ (hA k hk).1)) _
    · exact map_dvd C (two_pow_dvd_hom p L J _ (X_pow_dvd_correctionConst J L D hJL f A hA))
  exact (C_dvd_iff_dvd_coeff _ _).mp this k

theorem X_pow_dvd_sub_trunc (n : ℕ) (f : PowerSeries ℤ) :
    (PowerSeries.X : PowerSeries ℤ) ^ n ∣ f - (PowerSeries.trunc n f : PowerSeries ℤ) := by
  rw [PowerSeries.X_pow_dvd_iff]
  intro m hm
  simp [PowerSeries.coeff_trunc, hm]

/-- The numerator error `∑ A_k F^k - [∑ A_k f^k]_(≤L)` has no terms of degree `≤ L`. -/
theorem exists_error (L D : ℕ) (f : PowerSeries ℤ) (A : ℕ → ℤ[X]) :
    ∃ E : ℤ[X], ∑ k ∈ Finset.Icc 1 D, A k * (PowerSeries.trunc (L + 1) f) ^ k -
      correctionConst f L D A = X ^ (L + 1) * E := by
  suffices key : (X : ℤ[X]) ^ (L + 1) ∣ ∑ k ∈ Finset.Icc 1 D, A k *
      (PowerSeries.trunc (L + 1) f) ^ k - correctionConst f L D A from key
  rw [X_pow_dvd_iff]
  intro d hd
  have h1 : (PowerSeries.X : PowerSeries ℤ) ^ (L + 1) ∣
      ∑ k ∈ Finset.Icc 1 D, (A k : PowerSeries ℤ) * f ^ k -
        ∑ k ∈ Finset.Icc 1 D, (A k : PowerSeries ℤ) *
          ((PowerSeries.trunc (L + 1) f : ℤ[X]) : PowerSeries ℤ) ^ k := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.dvd_sum fun k _ => ?_
    rw [← mul_sub]
    exact Dvd.dvd.mul_left ((X_pow_dvd_sub_trunc (L + 1) f).trans (sub_dvd_pow_sub_pow _ _ _)) _
  have h2 := PowerSeries.X_pow_dvd_iff.mp h1 d hd
  rw [coeff_sub, ← Polynomial.coeff_coe, coe_sum_powerSeries]
  simp only [Polynomial.coe_mul, Polynomial.coe_pow] 
  rw [correctionConst, PowerSeries.coeff_trunc]
  simp only [hd, ↓reduceIte, map_sub, map_sum] at h2 ⊢
  omega

theorem aeval_trunc {S : Type} [CommRing S] (L : ℕ) (f : PowerSeries ℤ) (x : S) :
    aeval x (PowerSeries.trunc (L + 1) f) =
      ∑ i ∈ Finset.range (L + 1), ((PowerSeries.coeff i f : ℤ) : S) * x ^ i := by
  rw [aeval_eq_sum_range' (PowerSeries.natDegree_trunc_lt f L)]
  refine Finset.sum_congr rfl fun i hi => ?_
  simp [PowerSeries.coeff_trunc, Finset.mem_range.mp hi]

theorem aeval_int_eval {S : Type} [CommRing S] (R : ℤ[X]) (r : ℤ) :
    ((R.eval r : ℤ) : S) = aeval (r : S) R := by
  rw [aeval_def]
  simp

theorem dyadic_contact (p L J D : ℕ) (hp : Odd p) (f : PowerSeries ℤ) (A : ℕ → ℤ[X])
    (hA : IsSource J L D A) (r : ℤ)
    (hr : (r : ZMod (2 ^ (L + 1))) =
      ∑ i ∈ Finset.range (L + 1), ((PowerSeries.coeff i f : ℤ) : ZMod (2 ^ (L + 1))) *
        (2 * (p : ZMod (2 ^ (L + 1)))⁻¹) ^ i) :
    (2 : ℤ) ^ (L + 1) ∣ (imgZ p L D f A).eval r := by
  have hcop : Nat.Coprime p (2 ^ (L + 1)) := Nat.Coprime.pow_right _ (Nat.coprime_two_right.mpr hp)
  have hw : (p : ZMod (2 ^ (L + 1))) * (p : ZMod (2 ^ (L + 1)))⁻¹ = 1 :=
    ZMod.coe_mul_inv_eq_one p hcop
  set w : ZMod (2 ^ (L + 1)) := (p : ZMod (2 ^ (L + 1)))⁻¹ with hwdef
  obtain ⟨E, hE⟩ := exists_error L D f A
  have hzero : ((2 : ZMod (2 ^ (L + 1)))) ^ (L + 1) = 0 := by
    have := ZMod.natCast_self (2 ^ (L + 1))
    push_cast at this
    exact this
  have key : (((imgZ p L D f A).eval r : ℤ) : ZMod (2 ^ (L + 1))) = 0 := by
    rw [aeval_int_eval, hr, ← aeval_trunc]
    have e1 : aeval (aeval (2 * w) (PowerSeries.trunc (L + 1) f)) (imgZ p L D f A) =
        (p : ZMod (2 ^ (L + 1))) ^ L * aeval (2 * w)
          (∑ k ∈ Finset.Icc 1 D, A k * (PowerSeries.trunc (L + 1) f) ^ k -
            correctionConst f L D A) := by
      simp only [imgZ, map_sub, map_sum, map_mul, map_pow, aeval_C, aeval_X]
      simp only [algebraMap_int_eq, eq_intCast, mul_sub, Finset.mul_sum]
      rw [hom_cast_ring p L w hw _ (natDegree_correctionConst_le f L D A)]
      congr 1
      refine Finset.sum_congr rfl fun k hk => ?_
      rw [hom_cast_ring p L w hw _ (hA k hk).2]
      ring
    rw [e1, hE]
    simp [mul_pow, hzero]
  have := (ZMod.intCast_zmod_eq_zero_iff_dvd _ (2 ^ (L + 1))).mp key
  simpa using this

theorem h_dvd_coeff (L J D : ℕ) (hJL : J < L) (f : PowerSeries ℤ) (hf0 : PowerSeries.coeff 0 f = 1)
    (h : ℤ) (hh : h = (Finset.Icc 1 (L - J)).gcd (fun i => PowerSeries.coeff i f))
    (hpos : 0 < h) (A : ℕ → ℤ[X]) (hA : IsSource J L D A) (j : ℕ) (hj : j ≤ L) :
    h ∣ (∑ k ∈ Finset.Icc 1 D, A k - correctionConst f L D A).coeff j := by
  lift h to ℕ using hpos.le with hn
  set ι : ℤ →+* ZMod hn := Int.castRingHom (ZMod hn) with hι
  set g : PowerSeries (ZMod hn) := PowerSeries.map ι f with hg
  have hg1 : (PowerSeries.X : PowerSeries (ZMod hn)) ^ (L - J + 1) ∣ g - 1 := by
    rw [PowerSeries.X_pow_dvd_iff]
    intro m hm
    rcases Nat.eq_zero_or_pos m with rfl | hm0
    · simp only [hg, map_sub, PowerSeries.coeff_map, hf0, map_one, PowerSeries.coeff_zero_one,
        sub_self]
    · have hd : (hn : ℤ) ∣ PowerSeries.coeff m f := by
        rw [hh]
        exact Finset.gcd_dvd (f := fun i => PowerSeries.coeff i f)
          (Finset.mem_Icc.mpr ⟨hm0, by omega⟩)
      have := (ZMod.intCast_zmod_eq_zero_iff_dvd _ hn).mpr hd
      simp [hg, PowerSeries.coeff_one, hm0.ne', this]
  have hgk : ∀ k : ℕ, (PowerSeries.X : PowerSeries (ZMod hn)) ^ (L - J + 1) ∣ g ^ k - 1 := fun k =>
    hg1.trans (by simpa using sub_dvd_pow_sub_pow g 1 k)
  have hmain : (PowerSeries.X : PowerSeries (ZMod hn)) ^ (L + 1) ∣
      PowerSeries.map ι (∑ k ∈ Finset.Icc 1 D, (A k : PowerSeries ℤ) * f ^ k -
        ((∑ k ∈ Finset.Icc 1 D, A k : ℤ[X]) : PowerSeries ℤ)) := by
    rw [coe_sum_powerSeries, ← Finset.sum_sub_distrib, map_sum]
    refine Finset.dvd_sum fun k hk => ?_
    have e : PowerSeries.map ι ((A k : PowerSeries ℤ) * f ^ k - (A k : PowerSeries ℤ)) =
        PowerSeries.map ι (A k : PowerSeries ℤ) * (g ^ k - 1) := by
      simp [hg, mul_sub]
    rw [e]
    have hX : (PowerSeries.X : PowerSeries (ZMod hn)) ^ J ∣ PowerSeries.map ι (A k : PowerSeries ℤ) := by
      have := map_dvd (PowerSeries.map ι) (coe_X_pow_dvd (hA k hk).1)
      simpa using this
    have := mul_dvd_mul hX (hgk k)
    rwa [← pow_add, show J + (L - J + 1) = L + 1 by omega] at this
  have h0 := PowerSeries.X_pow_dvd_iff.mp hmain j (by omega)
  rw [PowerSeries.coeff_map] at h0
  have hT : (correctionConst f L D A).coeff j =
      PowerSeries.coeff j (∑ k ∈ Finset.Icc 1 D, (A k : PowerSeries ℤ) * f ^ k) := by
    rw [correctionConst, PowerSeries.coeff_trunc]
    simp [Nat.lt_succ_of_le hj]
  rw [coeff_sub, hT]
  have h1 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ hn).mp h0
  rw [map_sub, Polynomial.coeff_coe] at h1
  exact (dvd_sub_comm).mp h1

theorem h_dvd_eval_one (p L J D : ℕ) (hJL : J < L) (f : PowerSeries ℤ)
    (hf0 : PowerSeries.coeff 0 f = 1) (h : ℤ)
    (hh : h = (Finset.Icc 1 (L - J)).gcd (fun i => PowerSeries.coeff i f)) (hpos : 0 < h)
    (A : ℕ → ℤ[X]) (hA : IsSource J L D A) : h ∣ (imgZ p L D f A).eval 1 := by
  have e : (imgZ p L D f A).eval 1 =
      hom p L (∑ k ∈ Finset.Icc 1 D, A k - correctionConst f L D A) := by
    simp [imgZ, eval_finsetSum, map_sum, map_sub]
  rw [e, hom_apply]
  exact Finset.dvd_sum fun j hj => Dvd.dvd.mul_right (Dvd.dvd.mul_right
    (h_dvd_coeff L J D hJL f hf0 h hh hpos A hA j (Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)))
    _) _

/-- Necessity: the image of a source satisfies the three conditions. -/
theorem imgZ_conditions (p L J D : ℕ) (hp : Odd p) (hJL : J < L) (f : PowerSeries ℤ)
    (hf0 : PowerSeries.coeff 0 f = 1) (h : ℤ)
    (hh : h = (Finset.Icc 1 (L - J)).gcd (fun i => PowerSeries.coeff i f)) (hpos : 0 < h)
    (r : ℤ)
    (hr : (r : ZMod (2 ^ (L + 1))) =
      ∑ i ∈ Finset.range (L + 1), ((PowerSeries.coeff i f : ℤ) : ZMod (2 ^ (L + 1))) *
        (2 * (p : ZMod (2 ^ (L + 1)))⁻¹) ^ i)
    (A : ℕ → ℤ[X]) (hA : IsSource J L D A) :
    (imgZ p L D f A).natDegree ≤ D ∧ (∀ k, (2 : ℤ) ^ J ∣ (imgZ p L D f A).coeff k) ∧
      (2 : ℤ) ^ (L + 1) ∣ (imgZ p L D f A).eval r ∧ h ∣ (imgZ p L D f A).eval 1 :=
  ⟨natDegree_imgZ_le p L D f A, two_pow_dvd_coeff_imgZ p L J D hJL.le f A hA,
    dyadic_contact p L J D hp f A hA r hr, h_dvd_eval_one p L J D hJL f hf0 h hh hpos A hA⟩

theorem hom_C_mul_X_pow (p L j : ℕ) (hj : j ≤ L) (a : ℤ) :
    hom p L (C a * X ^ j) = a * 2 ^ j * (p : ℤ) ^ (L - j) := by
  rw [hom_apply]
  simp [coeff_X_pow, Finset.mem_range, Nat.lt_succ_of_le hj]

theorem exists_coeff_source (p L J : ℕ) (hp : Odd p) (hJL : J < L) (m : ℤ) :
    ∃ B : ℤ[X], X ^ J ∣ B ∧ B.natDegree ≤ L ∧ hom p L B = 2 ^ J * m := by
  have hc : IsCoprime ((p : ℤ) ^ (L - J)) (2 ^ (L - J)) :=
    (Int.isCoprime_two_right.mpr ((Int.odd_coe_nat p).mpr hp)).pow
  obtain ⟨u, v, huv⟩ := hc
  refine ⟨C (m * u) * X ^ J + C (m * v) * X ^ L, ?_, ?_, ?_⟩
  · exact dvd_add (dvd_mul_left _ _) (Dvd.dvd.mul_left (pow_dvd_pow X hJL.le) _)
  · exact (natDegree_add_le _ _).trans (max_le
      ((natDegree_C_mul_X_pow_le _ _).trans hJL.le) (natDegree_C_mul_X_pow_le _ _))
  · rw [map_add, hom_C_mul_X_pow p L J hJL.le, hom_C_mul_X_pow p L L le_rfl, Nat.sub_self, pow_zero,
      mul_one]
    have h2 : (2 : ℤ) ^ L = 2 ^ J * 2 ^ (L - J) := by rw [← pow_add]; congr 1; omega
    rw [h2]
    calc m * u * 2 ^ J * (p : ℤ) ^ (L - J) + m * v * (2 ^ J * 2 ^ (L - J))
        = 2 ^ J * m * (u * (p : ℤ) ^ (L - J) + v * 2 ^ (L - J)) := by ring
      _ = 2 ^ J * m := by rw [huv, mul_one]

/-- The linear polynomial `p x - 2`, vanishing at `q = 2 / p`. -/
noncomputable def lin (p : ℕ) : ℤ[X] := C (p : ℤ) * X - C 2

theorem natDegree_lin_le (p : ℕ) : (lin p).natDegree ≤ 1 := by
  unfold lin; compute_degree

theorem hom_lin_mul (p L : ℕ) (hp : p ≠ 0) (G : ℤ[X]) (hG : G.natDegree + 1 ≤ L) :
    hom p L (lin p * G) = 0 := by
  have hdeg : (lin p * G).natDegree ≤ L :=
    (natDegree_mul_le).trans ((add_le_add (natDegree_lin_le p) le_rfl).trans (by omega))
  have h := hom_cast_rat p L hp _ hdeg
  have hq : ((lin p).map (Int.castRingHom ℚ)).eval (2 / (p : ℚ)) = 0 := by
    have : (p : ℚ) ≠ 0 := by exact_mod_cast hp
    simp [lin]
    field_simp
    ring
  rw [Polynomial.map_mul, eval_mul, hq, zero_mul, mul_zero] at h
  exact_mod_cast h

theorem coeff_lin_mul_succ (p : ℕ) (c : PowerSeries ℤ) (j : ℕ) :
    PowerSeries.coeff (j + 1) ((lin p : PowerSeries ℤ) * c) =
      (p : ℤ) * PowerSeries.coeff j c - 2 * PowerSeries.coeff (j + 1) c := by
  have e : (lin p : PowerSeries ℤ) * c = (p : ℤ) • (PowerSeries.X * c) - (2 : ℤ) • c := by
    simp only [lin, sub_mul, mul_assoc, zsmul_eq_mul, Polynomial.coe_sub, Polynomial.coe_mul,
      Polynomial.coe_C, Polynomial.coe_X]
    simp
  rw [e, map_sub, map_zsmul, map_zsmul, PowerSeries.coeff_succ_X_mul]
  simp

theorem coeff_lin_mul_zero (p : ℕ) (c : PowerSeries ℤ) :
    PowerSeries.coeff 0 ((lin p : PowerSeries ℤ) * c) = - (2 * PowerSeries.coeff 0 c) := by
  simp [lin, sub_mul, mul_assoc]

theorem hom_trunc_lin_mul (p L : ℕ) (c : PowerSeries ℤ) :
    hom p L (PowerSeries.trunc (L + 1) ((lin p : PowerSeries ℤ) * c)) =
      -(2 ^ (L + 1) * PowerSeries.coeff L c) := by
  set t : ℕ → ℤ := fun j => PowerSeries.coeff j c * 2 ^ (j + 1) * (p : ℤ) ^ (L - j) with ht
  rw [hom_apply]
  have e1 : ∀ j ∈ Finset.range (L + 1),
      (PowerSeries.trunc (L + 1) ((lin p : PowerSeries ℤ) * c)).coeff j * 2 ^ j * (p : ℤ) ^ (L - j) =
        PowerSeries.coeff j ((lin p : PowerSeries ℤ) * c) * 2 ^ j * (p : ℤ) ^ (L - j) := by
    intro j hj
    rw [PowerSeries.coeff_trunc]
    simp [Finset.mem_range.mp hj]
  rw [Finset.sum_congr rfl e1, Finset.sum_range_succ']
  have e2 : ∀ j ∈ Finset.range L,
      PowerSeries.coeff (j + 1) ((lin p : PowerSeries ℤ) * c) * 2 ^ (j + 1) *
          (p : ℤ) ^ (L - (j + 1)) = t j - t (j + 1) := by
    intro j hj
    have hjL : j + 1 ≤ L := Finset.mem_range.mp hj
    have hp : (p : ℤ) ^ (L - j) = (p : ℤ) * (p : ℤ) ^ (L - (j + 1)) := by
      rw [← pow_succ']; congr 1; omega
    rw [coeff_lin_mul_succ, ht]
    simp only [hp]
    ring
  rw [Finset.sum_congr rfl e2, Finset.sum_range_sub', coeff_lin_mul_zero, ht]
  simp
  ring

theorem trunc_add' (n : ℕ) (a b : PowerSeries ℤ) :
    PowerSeries.trunc n (a + b) = PowerSeries.trunc n a + PowerSeries.trunc n b := by
  ext j
  simp only [coeff_add, PowerSeries.coeff_trunc]
  split_ifs <;> simp

/-- Add `lin p * G` to the source at index `1`. -/
noncomputable def shiftSource (p : ℕ) (A : ℕ → ℤ[X]) (G : ℤ[X]) : ℕ → ℤ[X] :=
  fun k => A k + if k = 1 then lin p * G else 0

theorem isSource_shiftSource (p L J D : ℕ) (A : ℕ → ℤ[X]) (hA : IsSource J L D A) (G : ℤ[X])
    (hG1 : X ^ J ∣ G) (hG2 : G.natDegree + 1 ≤ L) : IsSource J L D (shiftSource p A G) := by
  intro k hk
  unfold shiftSource
  rcases eq_or_ne k 1 with rfl | h1
  · simp only [↓reduceIte]
    refine ⟨dvd_add (hA 1 hk).1 (Dvd.dvd.mul_left hG1 _), ?_⟩
    exact (natDegree_add_le _ _).trans (max_le (hA 1 hk).2
      ((natDegree_mul_le).trans ((add_le_add (natDegree_lin_le p) le_rfl).trans (by omega))))
  · simpa [h1] using hA k hk

theorem imgZ_shiftSource (p L D : ℕ) (hp : p ≠ 0) (hD : 1 ≤ D) (f : PowerSeries ℤ)
    (A : ℕ → ℤ[X]) (G : ℤ[X]) (hG2 : G.natDegree + 1 ≤ L) :
    imgZ p L D f (shiftSource p A G) =
      imgZ p L D f A + C (2 ^ (L + 1) * PowerSeries.coeff L ((G : PowerSeries ℤ) * f)) := by
  have hhom : ∀ k, hom p L (shiftSource p A G k) = hom p L (A k) := by
    intro k
    unfold shiftSource
    by_cases h1 : k = 1
    · simp [h1, hom_lin_mul p L hp G hG2]
    · simp [h1]
  have hcc : correctionConst f L D (shiftSource p A G) =
      correctionConst f L D A + PowerSeries.trunc (L + 1)
        ((lin p : PowerSeries ℤ) * ((G : PowerSeries ℤ) * f)) := by
    unfold correctionConst
    rw [← trunc_add']
    congr 1
    have e : ∀ k ∈ Finset.Icc 1 D, ((shiftSource p A G k : ℤ[X]) : PowerSeries ℤ) * f ^ k =
        (A k : PowerSeries ℤ) * f ^ k +
          if k = 1 then (lin p : PowerSeries ℤ) * ((G : PowerSeries ℤ) * f) else 0 := by
      intro k hk
      unfold shiftSource
      by_cases h1 : k = 1
      · simp [h1, add_mul, mul_assoc]
      · simp [h1]
    rw [Finset.sum_congr rfl e, Finset.sum_add_distrib, Finset.sum_ite_eq' (Finset.Icc 1 D) 1]
    simp [hD]
  unfold imgZ
  rw [hcc, map_add (hom p L), hom_trunc_lin_mul]
  simp only [hhom, map_add, map_neg]
  ring

theorem coeff_imgZ_zero (p L D : ℕ) (f : PowerSeries ℤ) (A : ℕ → ℤ[X]) :
    (imgZ p L D f A).coeff 0 = -hom p L (correctionConst f L D A) := by
  unfold imgZ
  rw [coeff_sub, finsetSum_coeff]
  have : ∀ k ∈ Finset.Icc 1 D, (C (hom p L (A k)) * X ^ k).coeff 0 = 0 := by
    intro k hk
    have h1 : k ≠ 0 := by have := (Finset.mem_Icc.mp hk).1; omega
    rw [coeff_C_mul_X_pow]
    simp [Ne.symm h1]
  rw [Finset.sum_eq_zero this]
  simp

theorem coeff_imgZ_pos (p L D : ℕ) (f : PowerSeries ℤ) (A : ℕ → ℤ[X]) (k : ℕ) (hk : 1 ≤ k) :
    (imgZ p L D f A).coeff k = if k ≤ D then hom p L (A k) else 0 := by
  unfold imgZ
  rw [coeff_sub, finsetSum_coeff]
  simp only [coeff_C_mul_X_pow, coeff_C, Finset.sum_ite_eq, Finset.mem_Icc]
  by_cases hkD : k ≤ D
  · simp [hk, hkD, show k ≠ 0 by omega]
  · simp [hkD, show k ≠ 0 by omega]

theorem exists_bezout (g : ℕ → ℤ) (s : Finset ℕ) :
    ∃ β : ℕ → ℤ, ∑ d ∈ s, β d * g d = s.gcd g := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨fun _ => 0, by simp⟩
  | insert a s ha ih =>
    obtain ⟨β', hβ'⟩ := ih
    refine ⟨fun d => if d = a then Int.gcdA (g a) (s.gcd g) else Int.gcdB (g a) (s.gcd g) * β' d, ?_⟩
    rw [Finset.sum_insert ha, Finset.gcd_insert, ← Int.coe_gcd, Int.gcd_eq_gcd_ab]
    simp only [↓reduceIte]
    have : ∑ x ∈ s, (if x = a then Int.gcdA (g a) (s.gcd g) else
        Int.gcdB (g a) (s.gcd g) * β' x) * g x = Int.gcdB (g a) (s.gcd g) * ∑ x ∈ s, β' x * g x := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun x hx => ?_
      have hxa : x ≠ a := fun h => ha (h ▸ hx)
      simp only [hxa, ↓reduceIte]
      ring
    rw [this, hβ']
    ring

theorem coeff_coe_mul_f (L d : ℕ) (hd : d ≤ L) (a : ℤ) (f : PowerSeries ℤ) :
    PowerSeries.coeff L (((C a * X ^ (L - d) : ℤ[X]) : PowerSeries ℤ) * f) =
      a * PowerSeries.coeff d f := by
  rw [Polynomial.coe_mul, Polynomial.coe_C, Polynomial.coe_pow, Polynomial.coe_X, mul_assoc,
    PowerSeries.coeff_C_mul, PowerSeries.coeff_X_pow_mul']
  simp only [Nat.sub_le, ↓reduceIte, Nat.sub_sub_self hd]

/-- Sufficiency: every `R` satisfying the three conditions is the image of a source. -/
theorem exists_source (p L J D : ℕ) (hp : Odd p) (hD : 1 ≤ D) (hJ : 1 ≤ J) (hJL : J < L)
    (f : PowerSeries ℤ) (hf0 : PowerSeries.coeff 0 f = 1) (h : ℤ)
    (hh : h = (Finset.Icc 1 (L - J)).gcd (fun i => PowerSeries.coeff i f)) (hpos : 0 < h)
    (hodd : Odd h) (r : ℤ)
    (hr : (r : ZMod (2 ^ (L + 1))) =
      ∑ i ∈ Finset.range (L + 1), ((PowerSeries.coeff i f : ℤ) : ZMod (2 ^ (L + 1))) *
        (2 * (p : ZMod (2 ^ (L + 1)))⁻¹) ^ i)
    (R : ℤ[X]) (hR1 : R.natDegree ≤ D) (hR2 : ∀ k, (2 : ℤ) ^ J ∣ R.coeff k)
    (hR3 : (2 : ℤ) ^ (L + 1) ∣ R.eval r) (hR4 : h ∣ R.eval 1) :
    ∃ A : ℕ → ℤ[X], IsSource J L D A ∧ imgZ p L D f A = R := by
  have hp0 : p ≠ 0 := hp.pos.ne'
  choose m hm using hR2
  choose B hB1 hB2 hB3 using fun k => exists_coeff_source p L J hp hJL (m k)
  have hA0 : IsSource J L D B := fun k _ => ⟨hB1 k, hB2 k⟩
  obtain ⟨-, -, hS3, hS4⟩ := imgZ_conditions p L J D hp hJL f hf0 h hh hpos r hr B hA0
  have hdiff : R - imgZ p L D f B = C (R.coeff 0 - (imgZ p L D f B).coeff 0) := by
    ext k
    rcases Nat.eq_zero_or_pos k with rfl | hk
    · simp
    · rw [coeff_sub, coeff_C, coeff_imgZ_pos p L D f B k hk]
      simp only [hk.ne', ↓reduceIte]
      by_cases hkD : k ≤ D
      · simp only [hkD, ↓reduceIte, hB3 k, hm k]
        simp
      · simp only [hkD, ↓reduceIte,
          coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt hR1 (not_le.mp hkD))]
        simp
  set c := R.coeff 0 - (imgZ p L D f B).coeff 0 with hc
  have hc2 : (2 : ℤ) ^ (L + 1) ∣ c := by
    have := congrArg (eval r) hdiff
    rw [eval_sub, eval_C] at this
    rw [← this]
    exact dvd_sub hR3 hS3
  have hc3 : h ∣ c := by
    have := congrArg (eval 1) hdiff
    rw [eval_sub, eval_C] at this
    rw [← this]
    exact dvd_sub hR4 hS4
  have hcop : IsCoprime ((2 : ℤ) ^ (L + 1)) h := (Int.isCoprime_two_left.mpr hodd).pow_left
  obtain ⟨m', hm'⟩ := hcop.mul_dvd hc2 hc3
  obtain ⟨β, hβ⟩ := exists_bezout (fun i => PowerSeries.coeff i f) (Finset.Icc 1 (L - J))
  rw [← hh] at hβ
  set G : ℤ[X] := ∑ d ∈ Finset.Icc 1 (L - J), C (m' * β d) * X ^ (L - d) with hG
  have hG1 : X ^ J ∣ G :=
    Finset.dvd_sum fun d hd => Dvd.dvd.mul_left
      (pow_dvd_pow X (by have := (Finset.mem_Icc.mp hd).2; omega)) _
  have hG2 : G.natDegree + 1 ≤ L := by
    have : G.natDegree ≤ L - 1 := by
      refine natDegree_sum_le_of_forall_le _ _ fun d hd => ?_
      refine (natDegree_C_mul_X_pow_le _ _).trans ?_
      have := (Finset.mem_Icc.mp hd).1
      omega
    omega
  have hGc : PowerSeries.coeff L ((G : PowerSeries ℤ) * f) = m' * h := by
    rw [hG, coe_sum_powerSeries, Finset.sum_mul, map_sum, ← hβ, Finset.mul_sum]
    refine Finset.sum_congr rfl fun d hd => ?_
    rw [coeff_coe_mul_f L d (by have := (Finset.mem_Icc.mp hd).2; omega)]
    ring
  refine ⟨shiftSource p B G, isSource_shiftSource p L J D B hA0 G hG1 hG2, ?_⟩
  rw [imgZ_shiftSource p L D hp0 hD f B G hG2, hGc]
  have e : R = imgZ p L D f B + C c := by rw [← hdiff]; ring
  rw [e]
  congr 2
  rw [hm']
  ring

/-- The module description of `I`. -/
theorem imageModule_eq (p L J D : ℕ) (hp : Odd p) (hD : 1 ≤ D) (hJ : 1 ≤ J) (hJL : J < L)
    (f : PowerSeries ℤ) (hf0 : PowerSeries.coeff 0 f = 1) (h : ℤ)
    (hh : h = (Finset.Icc 1 (L - J)).gcd (fun i => PowerSeries.coeff i f)) (hpos : 0 < h)
    (hodd : Odd h) (r : ℤ)
    (hr : (r : ZMod (2 ^ (L + 1))) =
      ∑ i ∈ Finset.range (L + 1), ((PowerSeries.coeff i f : ℤ) : ZMod (2 ^ (L + 1))) *
        (2 * (p : ZMod (2 ^ (L + 1)))⁻¹) ^ i) :
    imageModule p L J D f =
      {S | ∃ R : ℤ[X], S = R.map (Int.castRingHom ℚ) ∧ R.natDegree ≤ D ∧
        (∀ k, (2 : ℤ) ^ J ∣ R.coeff k) ∧ (2 : ℤ) ^ (L + 1) ∣ R.eval r ∧ h ∣ R.eval 1} := by
  have hp0 : p ≠ 0 := hp.pos.ne'
  ext S
  constructor
  · rintro ⟨A, hA, rfl⟩
    obtain ⟨h1, h2, h3, h4⟩ := imgZ_conditions p L J D hp hJL f hf0 h hh hpos r hr A hA
    exact ⟨imgZ p L D f A, sourceImage_eq p L J D hp0 f A hA, h1, h2, h3, h4⟩
  · rintro ⟨R, rfl, h1, h2, h3, h4⟩
    obtain ⟨A, hA, hAR⟩ := exists_source p L J D hp hD hJ hJL f hf0 h hh hpos hodd r hr R h1 h2 h3 h4
    exact ⟨A, hA, by rw [sourceImage_eq p L J D hp0 f A hA, hAR]⟩

/-- The full claim: the exact description of `I` and of its constant polynomials. -/
theorem claim : statement := by
  intro p L J D f hp3 hp hf0 hD hJ hJL h hh hpos hodd r hr
  have hI := imageModule_eq p L J D hp hD hJ hJL f hf0 h hh hpos hodd r hr
  have hcop : IsCoprime ((2 : ℤ) ^ (L + 1)) h := (Int.isCoprime_two_left.mpr hodd).pow_left
  refine ⟨hI, fun c => ?_⟩
  rw [hI]
  constructor
  · rintro ⟨R, hR, -, -, h3, h4⟩
    have hk : ∀ k, 0 < k → R.coeff k = 0 := by
      intro k hk
      have := congrArg (fun S => S.coeff k) hR
      simp only [coeff_map, coeff_C, hk.ne', ↓reduceIte] at this
      simpa using this.symm
    have hRC : R = C (R.coeff 0) := by
      ext k
      rcases Nat.eq_zero_or_pos k with rfl | hk0
      · simp
      · simp only [hk k hk0, coeff_C, hk0.ne', ↓reduceIte]
    have hc0 : c = (R.coeff 0 : ℚ) := by
      have := congrArg (fun S => S.coeff 0) hR
      simpa using this
    rw [hRC] at h3 h4
    simp only [eval_C] at h3 h4
    obtain ⟨m, hm⟩ := hcop.mul_dvd h3 h4
    exact ⟨m, by rw [hc0, hm]; push_cast; ring⟩
  · rintro ⟨m, rfl⟩
    refine ⟨C (2 ^ (L + 1) * h * m), ?_, by rw [natDegree_C]; exact Nat.zero_le _, ?_,
      by rw [eval_C]; exact dvd_mul_of_dvd_left (dvd_mul_right _ _) _,
      by rw [eval_C]; exact ⟨2 ^ (L + 1) * m, by ring⟩⟩
    · rw [Polynomial.map_C]; congr 1; simp
    intro k
    rw [coeff_C]
    split_ifs
    · exact Dvd.dvd.mul_right (Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) _) _
    · exact dvd_zero _

end Collatz.L3515
