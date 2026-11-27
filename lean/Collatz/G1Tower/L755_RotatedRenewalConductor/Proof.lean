/-
Collatz/G1Tower/L755_RotatedRenewalConductor/Proof.lean -- proof of claim
L755.

Wiki claim: wiki/theory/g1_tower/L755_rotated_renewal_conductor (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Word algebra: the unshifted coefficients `cz` satisfy `cz (i + p) = 2^h * cz i`
  (`cz_add_per`), the shifted ones are `c_s^(-1) cz (s + i)` (`cSeq_shift`), and
  the polynomial identities of sections 1-2 hold exactly over `ℤ[z]`: the
  period contact (`perDen_contact`), the rotation `c_s z^s A_s + B H_s = A_0`
  (`perNum_rot`, the card's (2)) and `J A_0 = z C + (1 - 2z) B` (`per_id1`,
  the card's (1)); `hPoly_sub` and `perDen_sPoly` give `B S_M = C_s mod z^M`.
* The unique line: over `ℚ[z]/(B)` (`AdjoinRoot`) the renewal numerator
  `C_s` is a unit (`isUnit_mkB_Cq_zero`, from (1) and the geometric series
  `isUnit_mkB_one_sub`, `isUnit_mkB_Cq`), so contact is the relation
  `V C_s - U B = kappa z^M` (`contact_iff`) and the solution space is the
  line spanned by any solution with `kappa ≠ 0` (`line_span`, `rel_zero`).
* The weighted rotation: `exists_V0` and `exists_int_multiple` give an
  integral denominator `W` at phase 0; `exists_weighted_max` picks the index
  maximizing `|W_j| 2^(-j)`, and `rotPoly` rotates `W` to the matching phase
  (`mkB_rotPoly`, `mkB_Cq_rot`, `exists_row_data`), with the cone bound
  `|V_i| <= 2^i V(0)` (`rot_bound`); `exists_integral_row` takes the
  truncation `U`, divides out the joint content (`exists_jointPrimitive`)
  and fixes the orientation.
* The pair `(P, Q)`: joint primitivity (`jointPrimitive_PQ`), coprimality
  from `P B - Q A_s = kappa z^M` evaluated at `1/2` (`row_coprime`), degrees
  (`row_degrees`), contact (`row_dvd`), the cone sum (`cone_bound`) and the
  full-interval relative escape (`escape_bound`).
* The conductor: evaluating the integral identities in `ZMod (2^(h ell) - 1)`
  at `t = 2^(h x)` (`conductor_zmod`) gives `K | P_L (1 - t)(1 - 2t)`; the gcd
  identity `gcd(2^a - 1, 2^b - 1) = 2^gcd(a, b) - 1` (`gcd_one_sub_t`,
  `gcd_one_sub_2t`, `ab_dvd_K`) then yields `D_* | P_L` (`dvd_of_conductor`,
  `conductor_dvd`) and the height bound (`conductor_gt`).
* The cheap period pair (`periodPair_holds`: content one, degrees, height
  `2^h`, relative escape), the window arithmetic of the card's `h`, `ell`
  (`hell_facts`, `win_arith`), the assembly at each `M` (`good_exists`) and
  the logarithmic comparison at `M = ceil(16 * 2^n / (n + 6))` (`scaleM_big`,
  `afford_le`); `claim` composes the two parts.
-/
import Collatz.G1Tower.L755_RotatedRenewalConductor.Statement

open Polynomial

namespace Collatz.L755

/-- The unshifted coefficients. -/
def cz (h ell : ℕ) : ℕ → ℕ := cSeq (perWord h ell 0)

theorem cSeq_pos (b : ℕ → ℕ) (i : ℕ) : 0 < cSeq b i := by
  induction i with
  | zero => simp [cSeq]
  | succ k ih => simp only [cSeq]; positivity

theorem cz_succ (h ell i : ℕ) :
    cz h ell (i + 1) = 2 ^ perWord h ell 0 i * cz h ell i := rfl

theorem cz_zero (h ell : ℕ) : cz h ell 0 = 1 := rfl

theorem cz_pos (h ell i : ℕ) : 0 < cz h ell i := cSeq_pos _ _

theorem cz_mono (h ell : ℕ) : Monotone (cz h ell) := by
  apply monotone_nat_of_le_succ
  intro n
  rw [cz_succ]
  have := cz_pos h ell n
  have h1 : 1 ≤ 2 ^ perWord h ell 0 n := Nat.one_le_two_pow
  nlinarith

theorem perWord_lt (h ell i : ℕ) (hi : i < h) : perWord h ell 0 i = 1 := by
  unfold perWord
  have : (0 + i) % (h + ell) = i := by
    rw [zero_add]; exact Nat.mod_eq_of_lt (by omega)
  simp only [this]
  simp [hi]

theorem perWord_ge (h ell i : ℕ) (hi : i < ell) : perWord h ell 0 (h + i) = 0 := by
  unfold perWord
  have : (0 + (h + i)) % (h + ell) = h + i := by
    rw [zero_add]; exact Nat.mod_eq_of_lt (by omega)
  simp only [this]
  simp

theorem perWord_add_per (h ell s i : ℕ) :
    perWord h ell s (i + (h + ell)) = perWord h ell s i := by
  unfold perWord
  rw [← add_assoc, Nat.add_mod_right]

theorem perWord_shift (h ell s i : ℕ) : perWord h ell s i = perWord h ell 0 (s + i) := by
  simp [perWord]

theorem cz_of_le (h ell : ℕ) : ∀ i, i ≤ h → cz h ell i = 2 ^ i := by
  intro i
  induction i with
  | zero => intro _; rfl
  | succ k ih =>
    intro hk
    rw [cz_succ, ih (by omega), perWord_lt h ell k (by omega)]; ring

theorem cz_h_add (h ell : ℕ) : ∀ i, i ≤ ell → cz h ell (h + i) = 2 ^ h := by
  intro i
  induction i with
  | zero => intro _; rw [add_zero]; exact cz_of_le h ell h le_rfl
  | succ k ih =>
    intro hk
    rw [← add_assoc, cz_succ, ih (by omega), perWord_ge h ell k (by omega)]; ring

theorem cz_per (h ell : ℕ) : cz h ell (h + ell) = 2 ^ h := cz_h_add h ell ell le_rfl

theorem cz_add_per (h ell : ℕ) : ∀ i, cz h ell (i + (h + ell)) = 2 ^ h * cz h ell i := by
  intro i
  induction i with
  | zero => simp [cz_zero, cz_per]
  | succ k ih =>
    rw [show k + 1 + (h + ell) = (k + (h + ell)) + 1 by ring, cz_succ, ih, cz_succ,
      show perWord h ell 0 (k + (h + ell)) = perWord h ell 0 k from perWord_add_per h ell 0 k]
    ring

/-- The shifted coefficients are the unshifted ones divided by `c_s`. -/
theorem cSeq_shift (h ell s i : ℕ) :
    cSeq (perWord h ell s) i * cz h ell s = cz h ell (s + i) := by
  induction i with
  | zero => simp [cSeq]
  | succ k ih =>
    rw [← add_assoc, cz_succ, ← ih, show cSeq (perWord h ell s) (k + 1) =
      2 ^ perWord h ell s k * cSeq (perWord h ell s) k from rfl, perWord_shift]
    ring

theorem cSeq_add_per (h ell s i : ℕ) :
    cSeq (perWord h ell s) (i + (h + ell)) = 2 ^ h * cSeq (perWord h ell s) i := by
  have hs := cz_pos h ell s
  apply Nat.eq_of_mul_eq_mul_right hs
  rw [cSeq_shift, mul_assoc, cSeq_shift, ← add_assoc, cz_add_per]

theorem cSeq_le (h ell s i : ℕ) (hi : i ≤ h + ell) :
    cSeq (perWord h ell s) i ≤ 2 ^ h := by
  have hs := cz_pos h ell s
  apply Nat.le_of_mul_le_mul_right _ hs
  rw [cSeq_shift]
  calc cz h ell (s + i) ≤ cz h ell (s + (h + ell)) := cz_mono h ell (by omega)
    _ = 2 ^ h * cz h ell s := by
      rw [cz_add_per]


theorem coeff_hPoly (b : ℕ → ℕ) (M n : ℕ) :
    (hPoly b M).coeff n = if n < M then (cSeq b n : ℤ) else 0 := by
  unfold hPoly
  rw [finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

theorem coeff_perNum (h ell s n : ℕ) :
    (perNum h ell s).coeff n = if n < h + ell then (cSeq (perWord h ell s) n : ℤ) else 0 :=
  coeff_hPoly _ _ _

theorem hPoly_succ (b : ℕ → ℕ) (M : ℕ) :
    hPoly b (M + 1) = hPoly b M + C (cSeq b M : ℤ) * X ^ M := by
  unfold hPoly
  rw [Finset.sum_range_succ]

theorem sPoly_succ (b : ℕ → ℕ) (M : ℕ) (hM : 1 ≤ M) :
    sPoly b (M + 1) = sPoly b M + C ((2 * cSeq b (M - 1) : ℤ) - cSeq b M) * X ^ M := by
  unfold sPoly
  rw [Finset.sum_Ico_succ_top (by omega)]

/-- `(1 - 2z) H_M = 1 - S_M - 2 c_(M-1) z^M`. -/
theorem hPoly_sub (b : ℕ → ℕ) (M : ℕ) :
    (1 - 2 * X) * hPoly b (M + 1) =
      1 - sPoly b (M + 1) - C (2 * (cSeq b M : ℤ)) * X ^ (M + 1) := by
  induction M with
  | zero =>
    simp [hPoly, sPoly, cSeq]
  | succ k ih =>
    rw [hPoly_succ, sPoly_succ b (k + 1) (by omega), mul_add, ih]
    simp only [Nat.add_sub_cancel]
    have h2 : (C (2 : ℤ) : ℤ[X]) = 2 := by simp
    simp only [C_sub, C_mul, h2]
    ring


theorem perDen_mul_coeff (h ell : ℕ) (H : ℤ[X]) (d : ℕ) :
    (perDen h ell * H).coeff d =
      H.coeff d - 2 ^ h * (if h + ell ≤ d then H.coeff (d - (h + ell)) else 0) := by
  unfold perDen
  rw [sub_mul, one_mul, coeff_sub, mul_assoc, coeff_C_mul, coeff_X_pow_mul']

/-- The period pair has contact of order `M >= p` with the word. -/
theorem perDen_contact (h ell s M : ℕ) :
    X ^ M ∣ perDen h ell * hPoly (perWord h ell s) M - perNum h ell s := by
  rw [X_pow_dvd_iff]
  intro d hd
  rw [coeff_sub, perDen_mul_coeff, coeff_hPoly, coeff_perNum]
  by_cases h1 : h + ell ≤ d
  · rw [if_pos h1, if_pos hd, if_neg (by omega), coeff_hPoly, if_pos (by omega)]
    have := cSeq_add_per h ell s (d - (h + ell))
    rw [Nat.sub_add_cancel h1] at this
    rw [this]
    push_cast
    ring
  · rw [if_neg h1, if_pos hd, if_pos (by omega)]
    ring

/-- The rotation identity `c_s z^s A_s + B H_s = A_0`. -/
theorem perNum_rot (h ell s : ℕ) :
    C (cz h ell s : ℤ) * X ^ s * perNum h ell s + perDen h ell * hPoly (perWord h ell 0) s =
      perNum h ell 0 := by
  have fz_per : ∀ k : ℕ, C (cz h ell (k + (h + ell)) : ℤ) * X ^ (k + (h + ell)) =
      C (2 ^ h : ℤ) * X ^ (h + ell) * (C (cz h ell k : ℤ) * X ^ k) := by
    intro k
    rw [cz_add_per]
    push_cast
    simp only [C_mul, pow_add]
    ring
  have key : ∀ n : ℕ, (∑ i ∈ Finset.range (h + ell), C (cz h ell (n + i) : ℤ) * X ^ (n + i)) +
      perDen h ell * hPoly (perWord h ell 0) n = perNum h ell 0 := by
    intro n
    induction n with
    | zero =>
      simp only [zero_add, hPoly, Finset.sum_range_zero, mul_zero, add_zero, perNum]
      rfl
    | succ k ih =>
      have hs : hPoly (perWord h ell 0) (k + 1) =
          hPoly (perWord h ell 0) k + C (cz h ell k : ℤ) * X ^ k := hPoly_succ _ _
      rw [← ih, hs]
      have e1 := Finset.sum_range_succ' (fun i => C (cz h ell (k + i) : ℤ) * X ^ (k + i)) (h + ell)
      have e2 := Finset.sum_range_succ (fun i => C (cz h ell (k + i) : ℤ) * X ^ (k + i)) (h + ell)
      have e4 : ∑ i ∈ Finset.range (h + ell), C (cz h ell (k + 1 + i) : ℤ) * X ^ (k + 1 + i) =
          ∑ i ∈ Finset.range (h + ell), C (cz h ell (k + (i + 1)) : ℤ) * X ^ (k + (i + 1)) := by
        apply Finset.sum_congr rfl
        intro i _
        rw [show k + 1 + i = k + (i + 1) by ring]
      rw [e4]
      simp only [add_zero] at e1
      have e6 := fz_per k
      unfold perDen
      linear_combination e2 - e1 + e6
  have hs := key s
  have e : C (cz h ell s : ℤ) * X ^ s * perNum h ell s =
      ∑ i ∈ Finset.range (h + ell), C (cz h ell (s + i) : ℤ) * X ^ (s + i) := by
    unfold perNum hPoly
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [← cSeq_shift h ell s i]
    push_cast
    simp only [C_mul, pow_add]
    ring
  rw [e]
  exact hs


/-- `A_0 = sum_(i<h) (2z)^i + 2^h z^h sum_(i<ell) z^i`. -/
theorem perNum_zero_eq (h ell : ℕ) :
    perNum h ell 0 = (∑ i ∈ Finset.range h, (2 * X : ℤ[X]) ^ i) +
      C (2 ^ h : ℤ) * X ^ h * ∑ i ∈ Finset.range ell, (X : ℤ[X]) ^ i := by
  unfold perNum hPoly
  rw [Finset.sum_range_add, Finset.mul_sum]
  congr 1
  · apply Finset.sum_congr rfl
    intro i hi
    rw [Finset.mem_range] at hi
    have : cSeq (perWord h ell 0) i = 2 ^ i := cz_of_le h ell i hi.le
    rw [this]
    push_cast
    simp only [mul_pow, C_pow]
    rw [show (C (2 : ℤ) : ℤ[X]) = 2 by simp]
  · apply Finset.sum_congr rfl
    intro i hi
    rw [Finset.mem_range] at hi
    have : cSeq (perWord h ell 0) (h + i) = 2 ^ h := cz_h_add h ell i hi.le
    rw [this]
    push_cast
    simp only [pow_add]
    ring


/-- The identity `J A_0 = z C + (1 - 2z) B`. -/
theorem per_id1 (h ell : ℕ) :
    (1 - X) * (1 - 2 * X) * perNum h ell 0 =
      X * (1 - C (2 ^ h : ℤ) * X ^ h) + (1 - 2 * X) * perDen h ell := by
  rw [perNum_zero_eq]
  have e1 : (1 - 2 * X : ℤ[X]) * ∑ i ∈ Finset.range h, (2 * X : ℤ[X]) ^ i = 1 - (2 * X) ^ h :=
    mul_neg_geom_sum _ _
  have e2 : (1 - X : ℤ[X]) * ∑ i ∈ Finset.range ell, (X : ℤ[X]) ^ i = 1 - X ^ ell :=
    mul_neg_geom_sum _ _
  have h2 : (C (2 ^ h : ℤ) : ℤ[X]) = 2 ^ h := by simp
  unfold perDen
  rw [h2]
  rw [h2] at *
  linear_combination (1 - X) * e1 + (1 - 2 * X) * 2 ^ h * X ^ h * e2

/-- The period denominator over `ℚ`. -/
noncomputable def Bq (h ell : ℕ) : ℚ[X] := 1 - C ((2 : ℚ) ^ h) * X ^ (h + ell)

/-- The renewal numerator `C_s = B - (1 - 2z) A_s` over `ℚ`. -/
noncomputable def Cq (h ell s : ℕ) : ℚ[X] :=
  Bq h ell - (1 - 2 * X) * (perNum h ell s).map (Int.castRingHom ℚ)

theorem perDen_map (h ell : ℕ) : (perDen h ell).map (Int.castRingHom ℚ) = Bq h ell := by
  unfold perDen Bq
  rw [Polynomial.map_sub, Polynomial.map_one, Polynomial.map_mul, Polynomial.map_C,
    Polynomial.map_pow, Polynomial.map_X]
  simp

theorem degree_Bq (h ell : ℕ) (hp : 0 < h + ell) :
    (Bq h ell).degree = ((h + ell : ℕ) : WithBot ℕ) := by
  unfold Bq
  rw [degree_sub_eq_right_of_degree_lt]
  · rw [degree_C_mul_X_pow _ (by positivity)]
  · rw [degree_C_mul_X_pow _ (by positivity), degree_one]
    exact_mod_cast hp

theorem Bq_ne_zero (h ell : ℕ) (hp : 0 < h + ell) : Bq h ell ≠ 0 := by
  intro h0
  have := degree_Bq h ell hp
  rw [h0, degree_zero] at this
  exact WithBot.bot_ne_coe this

theorem coeff_Bq (h ell n : ℕ) :
    (Bq h ell).coeff n = (if n = 0 then 1 else 0) - (if n = h + ell then (2 : ℚ) ^ h else 0) := by
  unfold Bq
  rw [coeff_sub, coeff_C_mul_X_pow, coeff_one]

theorem Bq_dvd_zero (h ell : ℕ) (hp : 0 < h + ell) (V : ℚ[X]) (hV : V.degree < (h + ell : ℕ))
    (hd : Bq h ell ∣ V) : V = 0 := by
  apply eq_zero_of_dvd_of_degree_lt hd
  rw [degree_Bq h ell hp]
  exact hV

/-- The ring `ℚ[z]/(B)`. -/
abbrev RB (h ell : ℕ) : Type := AdjoinRoot (Bq h ell)

/-- The quotient map. -/
noncomputable def mkB (h ell : ℕ) : ℚ[X] →+* RB h ell := AdjoinRoot.mk (Bq h ell)

theorem mkB_eq_zero (h ell : ℕ) (f : ℚ[X]) : mkB h ell f = 0 ↔ Bq h ell ∣ f :=
  AdjoinRoot.mk_eq_zero

theorem mkB_Bq (h ell : ℕ) : mkB h ell (Bq h ell) = 0 := AdjoinRoot.mk_self

theorem mkB_per (h ell : ℕ) : mkB h ell (C ((2 : ℚ) ^ h) * X ^ (h + ell)) = 1 := by
  have e : C ((2 : ℚ) ^ h) * X ^ (h + ell) = 1 - Bq h ell := by unfold Bq; ring
  rw [e, map_sub, map_one, mkB_Bq, sub_zero]

theorem isUnit_mkB_X (h ell : ℕ) (hp : 0 < h + ell) : IsUnit (mkB h ell X) := by
  refine IsUnit.of_mul_eq_one (mkB h ell (C ((2 : ℚ) ^ h) * X ^ (h + ell - 1))) ?_
  rw [← map_mul, ← mkB_per h ell]
  congr 1
  obtain ⟨k, hk⟩ : ∃ k, h + ell = k + 1 := ⟨h + ell - 1, by omega⟩
  rw [hk]
  simp [pow_succ]
  ring


theorem mkB_Xp (h ell : ℕ) :
    mkB h ell (X ^ (h + ell)) = mkB h ell (C (((2 : ℚ) ^ h)⁻¹)) := by
  have h1 := mkB_per h ell
  have h2 : mkB h ell (C (((2 : ℚ) ^ h)⁻¹)) * mkB h ell (C ((2 : ℚ) ^ h)) = 1 := by
    rw [← map_mul, ← C_mul, inv_mul_cancel₀ (by positivity), C_1, map_one]
  calc mkB h ell (X ^ (h + ell))
      = mkB h ell (C (((2 : ℚ) ^ h)⁻¹)) * (mkB h ell (C ((2 : ℚ) ^ h)) *
          mkB h ell (X ^ (h + ell))) := by rw [← mul_assoc, h2, one_mul]
    _ = mkB h ell (C (((2 : ℚ) ^ h)⁻¹)) := by rw [← map_mul, h1, mul_one]

theorem isUnit_mkB_one_sub (h ell : ℕ) (hh : 1 ≤ h) (hell : 1 ≤ ell) :
    IsUnit (mkB h ell (1 - X ^ ell)) := by
  have hg := geom_sum_mul_neg ((X : ℚ[X]) ^ ell) (h + ell)
  have e1 : mkB h ell (1 - (X ^ ell) ^ (h + ell)) =
      mkB h ell (C (1 - (((2 : ℚ) ^ h)⁻¹) ^ ell)) := by
    rw [← pow_mul, mul_comm, pow_mul, map_sub, map_one, map_pow, mkB_Xp, ← map_pow, ← map_one
      (mkB h ell), ← map_sub, ← map_one (C : ℚ →+* ℚ[X]), ← map_pow, ← map_sub]
  have hne : (1 - (((2 : ℚ) ^ h)⁻¹) ^ ell) ≠ 0 := by
    have h2 : (1 : ℚ) < 2 ^ h := one_lt_pow₀ (by norm_num) (by omega)
    have h3 : ((2 : ℚ) ^ h)⁻¹ < 1 := inv_lt_one_of_one_lt₀ h2
    have h4 : (((2 : ℚ) ^ h)⁻¹) ^ ell < 1 :=
      pow_lt_one₀ (by positivity) h3 (by omega)
    linarith
  have hu : IsUnit (mkB h ell (1 - (X ^ ell) ^ (h + ell))) := by
    rw [e1]
    exact (Polynomial.isUnit_C.2 (isUnit_iff_ne_zero.2 hne)).map _
  rw [← hg, map_mul] at hu
  exact isUnit_of_mul_isUnit_right hu


theorem per_id1_q (h ell : ℕ) :
    (1 - X) * (1 - 2 * X) * (perNum h ell 0).map (Int.castRingHom ℚ) =
      X * (1 - C ((2 : ℚ) ^ h) * X ^ h) + (1 - 2 * X) * Bq h ell := by
  have e := congrArg (Polynomial.map (Int.castRingHom ℚ)) (per_id1 h ell)
  rw [← perDen_map]
  simp only [Polynomial.map_mul, Polynomial.map_sub, Polynomial.map_one, Polynomial.map_add,
    Polynomial.map_X, Polynomial.map_pow, Polynomial.map_ofNat, map_pow, map_ofNat] at e
  have h2 : (C ((2 : ℚ) ^ h) : ℚ[X]) = 2 ^ h := by
    rw [map_pow, map_ofNat C 2]
  rw [h2]
  exact e


theorem Cq_zero_id (h ell : ℕ) :
    (1 - X) * Cq h ell 0 = C ((2 : ℚ) ^ h) * X ^ (h + 1) * (1 - X ^ ell) := by
  have e := per_id1_q h ell
  unfold Cq
  have hB : Bq h ell = 1 - C ((2 : ℚ) ^ h) * X ^ (h + ell) := rfl
  rw [mul_sub, ← mul_assoc, e]
  rw [hB]
  ring

theorem isUnit_mkB_Cq_zero (h ell : ℕ) (hh : 1 ≤ h) (hell : 1 ≤ ell) :
    IsUnit (mkB h ell (Cq h ell 0)) := by
  have hp : 0 < h + ell := by omega
  have hu : IsUnit (mkB h ell ((1 - X) * Cq h ell 0)) := by
    rw [Cq_zero_id, map_mul, map_mul]
    refine ((IsUnit.map _ (Polynomial.isUnit_C.2 (isUnit_iff_ne_zero.2 (by positivity)))).mul ?_).mul
      (isUnit_mkB_one_sub h ell hh hell)
    rw [map_pow]
    exact (isUnit_mkB_X h ell hp).pow _
  rw [map_mul] at hu
  exact isUnit_of_mul_isUnit_right hu


theorem perNum_rot_q (h ell s : ℕ) :
    C ((cz h ell s : ℕ) : ℚ) * X ^ s * (perNum h ell s).map (Int.castRingHom ℚ) +
      Bq h ell * (hPoly (perWord h ell 0) s).map (Int.castRingHom ℚ) =
      (perNum h ell 0).map (Int.castRingHom ℚ) := by
  have e := congrArg (Polynomial.map (Int.castRingHom ℚ)) (perNum_rot h ell s)
  rw [← perDen_map]
  simp only [Polynomial.map_mul, Polynomial.map_add, Polynomial.map_X, Polynomial.map_pow,
    Polynomial.map_C] at e
  simpa using e

theorem mkB_Cq_rot (h ell s : ℕ) :
    mkB h ell (C ((cz h ell s : ℕ) : ℚ) * X ^ s * Cq h ell s) = mkB h ell (Cq h ell 0) := by
  have e := perNum_rot_q h ell s
  unfold mkB
  rw [AdjoinRoot.mk_eq_mk]
  refine ⟨C ((cz h ell s : ℕ) : ℚ) * X ^ s + (1 - 2 * X) *
    (hPoly (perWord h ell 0) s).map (Int.castRingHom ℚ) - 1, ?_⟩
  unfold Cq
  linear_combination (-(1 - 2 * X : ℚ[X])) * e

theorem mem_contactSpace (M L p : ℕ) (S U V : ℚ[X]) :
    (U, V) ∈ contactSpace M L p S ↔ U.degree ≤ L ∧ V.degree < p ∧ (X : ℚ[X]) ^ M ∣ V * S - U :=
  Iff.rfl

/-- The `ℤ[z]` form of the contact of `S_M` with `B S_M ≡ C_s`. -/
theorem perDen_sPoly (h ell s M : ℕ) (hM : 1 ≤ M) :
    X ^ M ∣ perDen h ell * sPoly (perWord h ell s) M -
      (perDen h ell - (1 - 2 * X) * perNum h ell s) := by
  obtain ⟨k, rfl⟩ : ∃ k, M = k + 1 := ⟨M - 1, by omega⟩
  obtain ⟨g, hg⟩ := perDen_contact h ell s (k + 1)
  have e := hPoly_sub (perWord h ell s) k
  have e2 : sPoly (perWord h ell s) (k + 1) = 1 - (1 - 2 * X) * hPoly (perWord h ell s) (k + 1) -
      C (2 * (cSeq (perWord h ell s) k : ℤ)) * X ^ (k + 1) := by
    linear_combination e
  refine ⟨-(1 - 2 * X) * g - perDen h ell * C (2 * (cSeq (perWord h ell s) k : ℤ)), ?_⟩
  rw [e2]
  linear_combination (-(1 - 2 * X : ℤ[X])) * hg

theorem perDen_sPoly_q (h ell s M : ℕ) (hM : 1 ≤ M) :
    (X : ℚ[X]) ^ M ∣ Bq h ell * (sPoly (perWord h ell s) M).map (Int.castRingHom ℚ) - Cq h ell s := by
  have := Polynomial.map_dvd (Int.castRingHom ℚ) (perDen_sPoly h ell s M hM)
  rw [Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_sub, Polynomial.map_mul,
    perDen_map, Polynomial.map_pow, Polynomial.map_X] at this
  unfold Cq
  convert this using 2
  simp


theorem degree_mul_lt_of (V W : ℚ[X]) (a b : ℕ) (hV : V.degree < a) (hW : W.degree ≤ b) :
    (V * W).degree < ((a + b : ℕ) : WithBot ℕ) := by
  by_cases hV0 : V = 0
  · subst hV0
    simp only [zero_mul, degree_zero]
    exact WithBot.bot_lt_coe _
  by_cases hW0 : W = 0
  · subst hW0
    simp only [mul_zero, degree_zero]
    exact WithBot.bot_lt_coe _
  rw [degree_mul, degree_eq_natDegree hV0] at *
  rw [degree_eq_natDegree hW0] at hW ⊢
  norm_cast at *
  omega

theorem degree_mul_le_of (V W : ℚ[X]) (a b : ℕ) (hV : V.degree ≤ a) (hW : W.degree ≤ b) :
    (V * W).degree ≤ ((a + b : ℕ) : WithBot ℕ) := by
  refine (degree_mul_le V W).trans ?_
  rw [Nat.cast_add]
  exact add_le_add hV hW

theorem degree_perNum_lt (h ell s : ℕ) :
    (perNum h ell s).degree < ((h + ell : ℕ) : WithBot ℕ) := by
  rw [degree_lt_iff_coeff_zero]
  intro m hm
  rw [coeff_perNum, if_neg (by omega)]

theorem degree_one_sub_two_X : (1 - 2 * X : ℚ[X]).degree ≤ 1 := by
  compute_degree

theorem degree_perNum_q_le (h ell s : ℕ) :
    ((perNum h ell s).map (Int.castRingHom ℚ)).degree ≤ ((h + ell - 1 : ℕ) : WithBot ℕ) := by
  rw [degree_le_iff_coeff_zero]
  intro m hm
  rw [coeff_map, coeff_perNum, if_neg]
  · simp
  · have : h + ell - 1 < m := by exact_mod_cast hm
    omega

theorem degree_Cq_le (h ell s : ℕ) (hp : 0 < h + ell) :
    (Cq h ell s).degree ≤ ((h + ell : ℕ) : WithBot ℕ) := by
  unfold Cq
  refine (degree_sub_le _ _).trans (max_le (degree_Bq h ell hp).le ?_)
  have h1 := degree_mul_le_of (1 - 2 * X : ℚ[X]) ((perNum h ell s).map (Int.castRingHom ℚ)) 1
    (h + ell - 1) (by simpa using degree_one_sub_two_X) (degree_perNum_q_le h ell s)
  have : (1 + (h + ell - 1) : ℕ) = h + ell := by omega
  rw [this] at h1
  exact h1


theorem eq_C_mul_X_pow_of_dvd (f : ℚ[X]) (M : ℕ) (hd : f.degree ≤ M) (hdvd : (X : ℚ[X]) ^ M ∣ f) :
    f = C (f.coeff M) * X ^ M := by
  ext n
  rw [coeff_C_mul_X_pow]
  rcases lt_trichotomy n M with hn | hn | hn
  · rw [if_neg hn.ne]
    exact X_pow_dvd_iff.1 hdvd n hn
  · rw [if_pos hn, hn]
  · rw [if_neg hn.ne']
    apply coeff_eq_zero_of_degree_lt
    refine lt_of_le_of_lt hd ?_
    exact_mod_cast hn

theorem isCoprime_X_pow_Bq (h ell M : ℕ) (hp : 0 < h + ell) :
    IsCoprime ((X : ℚ[X]) ^ M) (Bq h ell) := by
  have : IsCoprime (X : ℚ[X]) (Bq h ell) := by
    refine ⟨C ((2 : ℚ) ^ h) * X ^ (h + ell - 1), 1, ?_⟩
    obtain ⟨k, hk⟩ : ∃ k, h + ell = k + 1 := ⟨h + ell - 1, by omega⟩
    unfold Bq
    rw [hk]
    simp only [Nat.add_sub_cancel, pow_succ]
    ring
  exact this.pow_left

/-- Contact of `V S_M - U` with `z^M` is the line relation `V C_s - U B = kappa z^M`. -/
theorem contact_iff (h ell s M L : ℕ) (hh : 1 ≤ h) (hell : 1 ≤ ell)
    (hML : L + (h + ell) = M) (h2p : 2 * (h + ell) ≤ M) (U V : ℚ[X])
    (hU : U.degree ≤ L) (hV : V.degree < ((h + ell : ℕ) : WithBot ℕ)) :
    (X : ℚ[X]) ^ M ∣ V * (sPoly (perWord h ell s) M).map (Int.castRingHom ℚ) - U ↔
      ∃ κ : ℚ, V * Cq h ell s - U * Bq h ell = C κ * X ^ M := by
  have hp : 0 < h + ell := by omega
  have S1 := perDen_sPoly_q h ell s M (by omega)
  set S := (sPoly (perWord h ell s) M).map (Int.castRingHom ℚ) with hS
  constructor
  · intro hd
    have h1 : (X : ℚ[X]) ^ M ∣ V * Cq h ell s - U * Bq h ell := by
      have := dvd_sub (dvd_mul_of_dvd_right hd (Bq h ell)) (dvd_mul_of_dvd_right S1 V)
      convert this using 1
      ring
    refine ⟨_, eq_C_mul_X_pow_of_dvd _ M ?_ h1⟩
    refine (degree_sub_le _ _).trans (max_le ?_ ?_)
    · refine (degree_mul_lt_of V (Cq h ell s) (h + ell) (h + ell) hV (degree_Cq_le h ell s hp)).le.trans ?_
      have : h + ell + (h + ell) ≤ M := by omega
      exact_mod_cast this
    · have := degree_mul_le_of U (Bq h ell) L (h + ell) hU (degree_Bq h ell hp).le
      rw [hML] at this
      exact this
  · rintro ⟨κ, hκ⟩
    have h1 : (X : ℚ[X]) ^ M ∣ Bq h ell * (V * S - U) := by
      have : Bq h ell * (V * S - U) = V * (Bq h ell * S - Cq h ell s) + C κ * X ^ M := by
        linear_combination hκ
      rw [this]
      exact dvd_add (dvd_mul_of_dvd_right S1 V) (dvd_mul_left _ _)
    rw [mul_comm] at h1
    exact (isCoprime_X_pow_Bq h ell M hp).dvd_of_dvd_mul_right h1


theorem degree_C_mul_lt' (a : ℚ) (V : ℚ[X]) (n : WithBot ℕ) (hV : V.degree < n) :
    (C a * V).degree < n := by
  by_cases ha : a = 0
  · subst ha
    simp only [map_zero, zero_mul, degree_zero]
    exact lt_of_le_of_lt bot_le (lt_of_le_of_lt bot_le hV) |>.trans_le' bot_le
  · rw [degree_C_mul ha]
    exact hV

theorem rel_zero (h ell s : ℕ) (hp : 0 < h + ell) (hunit : IsUnit (mkB h ell (Cq h ell s)))
    (V U : ℚ[X]) (hV : V.degree < ((h + ell : ℕ) : WithBot ℕ))
    (hrel : V * Cq h ell s - U * Bq h ell = 0) : V = 0 ∧ U = 0 := by
  have h1 : mkB h ell V * mkB h ell (Cq h ell s) = 0 := by
    rw [← map_mul]
    have : V * Cq h ell s = U * Bq h ell := sub_eq_zero.1 hrel
    rw [this, map_mul, mkB_Bq, mul_zero]
  have h2 : mkB h ell V = 0 := hunit.mul_left_eq_zero.1 h1
  have hV0 : V = 0 := Bq_dvd_zero h ell hp V hV ((mkB_eq_zero h ell V).1 h2)
  refine ⟨hV0, ?_⟩
  rw [hV0, zero_mul, zero_sub, neg_eq_zero] at hrel
  exact (mul_eq_zero.1 hrel).resolve_right (Bq_ne_zero h ell hp)

theorem line_span (h ell s M L : ℕ) (hh : 1 ≤ h) (hell : 1 ≤ ell)
    (hML : L + (h + ell) = M) (h2p : 2 * (h + ell) ≤ M)
    (hunit : IsUnit (mkB h ell (Cq h ell s))) (U₀ V₀ : ℚ[X]) (κ₀ : ℚ) (hκ : κ₀ ≠ 0)
    (hU₀ : U₀.degree ≤ L) (hV₀ : V₀.degree < ((h + ell : ℕ) : WithBot ℕ))
    (hrel : V₀ * Cq h ell s - U₀ * Bq h ell = C κ₀ * X ^ M) :
    contactSpace M L (h + ell) ((sPoly (perWord h ell s) M).map (Int.castRingHom ℚ)) =
      Submodule.span ℚ {(U₀, V₀)} := by
  have hp : 0 < h + ell := by omega
  have hmem : (U₀, V₀) ∈ contactSpace M L (h + ell)
      ((sPoly (perWord h ell s) M).map (Int.castRingHom ℚ)) := by
    rw [mem_contactSpace]
    exact ⟨hU₀, hV₀, (contact_iff h ell s M L hh hell hML h2p U₀ V₀ hU₀ hV₀).2 ⟨κ₀, hrel⟩⟩
  apply le_antisymm
  · rintro ⟨U, V⟩ hUV
    rw [mem_contactSpace] at hUV
    obtain ⟨hU, hV, hd⟩ := hUV
    obtain ⟨κ, hκ'⟩ := (contact_iff h ell s M L hh hell hML h2p U V hU hV).1 hd
    have hz : (C κ₀ * V - C κ * V₀) * Cq h ell s - (C κ₀ * U - C κ * U₀) * Bq h ell = 0 := by
      linear_combination (C κ₀) * hκ' - (C κ) * hrel
    obtain ⟨hV1, hU1⟩ := rel_zero h ell s hp hunit _ _
      (lt_of_le_of_lt (degree_sub_le _ _) (max_lt (degree_C_mul_lt' _ _ _ hV)
        (degree_C_mul_lt' _ _ _ hV₀))) hz
    rw [Submodule.mem_span_singleton]
    refine ⟨κ / κ₀, ?_⟩
    have hC : (C κ₀ : ℚ[X]) ≠ 0 := by simpa using hκ
    have e1 : C κ₀ * V = C κ * V₀ := sub_eq_zero.1 hV1
    have e2 : C κ₀ * U = C κ * U₀ := sub_eq_zero.1 hU1
    refine Prod.ext ?_ ?_
    · show (κ / κ₀) • U₀ = U
      rw [smul_eq_C_mul]
      apply mul_left_cancel₀ hC
      rw [e2, ← mul_assoc, ← C_mul, mul_div_cancel₀ _ hκ]
    · show (κ / κ₀) • V₀ = V
      rw [smul_eq_C_mul]
      apply mul_left_cancel₀ hC
      rw [e1, ← mul_assoc, ← C_mul, mul_div_cancel₀ _ hκ]
  · rw [Submodule.span_le]
    simpa using hmem

/-- The weighted rotation of `W` by the phase `s < p`: `2^h z^s W mod B`, written
on the representatives of degree below `p`. -/
noncomputable def rotPoly (h ell s : ℕ) (W : ℤ[X]) : ℤ[X] :=
  ∑ i ∈ Finset.range (h + ell),
    if i + s < h + ell then C (2 ^ h * W.coeff i) * X ^ (i + s)
    else C (W.coeff i) * X ^ (i + s - (h + ell))

theorem coeff_rotPoly (h ell s : ℕ) (hs : s < h + ell) (W : ℤ[X]) (k : ℕ) :
    (rotPoly h ell s W).coeff k =
      if k < h + ell then (if s ≤ k then 2 ^ h * W.coeff (k - s) else W.coeff (k + (h + ell) - s))
      else 0 := by
  unfold rotPoly
  rw [finsetSum_coeff]
  by_cases hk : k < h + ell
  · rw [if_pos hk]
    rw [Finset.sum_eq_single (if s ≤ k then k - s else k + (h + ell) - s)]
    · by_cases hsk : s ≤ k
      · rw [if_pos hsk, if_pos (by omega), coeff_C_mul_X_pow, if_pos (by omega), if_pos hsk]
      · rw [if_neg hsk, if_neg (by omega), coeff_C_mul_X_pow, if_pos (by omega), if_neg hsk]
    · intro i hi hne
      rw [Finset.mem_range] at hi
      split_ifs with h1
      · rw [coeff_C_mul_X_pow, if_neg]
        split_ifs at hne <;> omega
      · rw [coeff_C_mul_X_pow, if_neg]
        split_ifs at hne <;> omega
    · intro hn
      exfalso
      apply hn
      rw [Finset.mem_range]
      split_ifs <;> omega
  · rw [if_neg hk]
    apply Finset.sum_eq_zero
    intro i hi
    rw [Finset.mem_range] at hi
    split_ifs
    · rw [coeff_C_mul_X_pow, if_neg (by omega)]
    · rw [coeff_C_mul_X_pow, if_neg (by omega)]


theorem as_sum_range_C (W : ℤ[X]) (p : ℕ) (hW : W.natDegree < p) :
    W = ∑ i ∈ Finset.range p, C (W.coeff i) * X ^ i := by
  conv_lhs => rw [as_sum_range' W p hW]
  apply Finset.sum_congr rfl
  intro i _
  rw [C_mul_X_pow_eq_monomial]

theorem mkB_rotPoly (h ell s : ℕ) (W : ℤ[X]) (hW : W.natDegree < h + ell) :
    mkB h ell ((rotPoly h ell s W).map (Int.castRingHom ℚ)) =
      mkB h ell (C ((2 : ℚ) ^ h) * X ^ s * W.map (Int.castRingHom ℚ)) := by
  conv_rhs => rw [as_sum_range_C W (h + ell) hW]
  unfold rotPoly
  simp only [Polynomial.map_sum, Finset.mul_sum, map_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mem_range] at hi
  have c1 : (Int.castRingHom ℚ) (2 ^ h * W.coeff i) = 2 ^ h * (W.coeff i : ℚ) := by simp
  have c2 : (Int.castRingHom ℚ) (W.coeff i) = (W.coeff i : ℚ) := by simp
  split_ifs with hlt
  · congr 1
    rw [Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow, Polynomial.map_X,
      Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow, Polynomial.map_X, c1, c2, C_mul,
      pow_add]
    ring
  · have e : C ((2 : ℚ) ^ h) * X ^ s * (C ((W.coeff i : ℤ) : ℚ) * X ^ i) =
        (C ((2 : ℚ) ^ h) * X ^ (h + ell)) *
          (C ((W.coeff i : ℤ) : ℚ) * X ^ (i + s - (h + ell))) := by
      have h3 : s + i = (h + ell) + (i + s - (h + ell)) := by omega
      have h4 : (X : ℚ[X]) ^ s * X ^ i = X ^ (h + ell) * X ^ (i + s - (h + ell)) := by
        rw [← pow_add, ← pow_add, h3]
      linear_combination (C ((2 : ℚ) ^ h) * C ((W.coeff i : ℤ) : ℚ)) * h4
    rw [Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow, Polynomial.map_X,
      Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow, Polynomial.map_X, c2, e,
      map_mul (mkB h ell) (C ((2 : ℚ) ^ h) * X ^ (h + ell)), mkB_per, one_mul]


theorem exists_weighted_max (W : ℤ[X]) (p : ℕ) (hW : W ≠ 0) (hdeg : W.natDegree < p) :
    ∃ j < p, W.coeff j ≠ 0 ∧ ∀ i < p, |W.coeff i| * 2 ^ j ≤ |W.coeff j| * 2 ^ i := by
  have hne : (Finset.range p).Nonempty := ⟨W.natDegree, Finset.mem_range.2 hdeg⟩
  obtain ⟨j, hj, hmax⟩ := Finset.exists_max_image (Finset.range p)
    (fun i => (|W.coeff i| : ℚ) / 2 ^ i) hne
  rw [Finset.mem_range] at hj
  have hlead : W.coeff W.natDegree ≠ 0 := by
    rw [coeff_natDegree]; exact leadingCoeff_ne_zero.2 hW
  have hall : ∀ i < p, |(W.coeff i : ℚ)| * 2 ^ j ≤ |(W.coeff j : ℚ)| * 2 ^ i := by
    intro i hi
    have := hmax i (Finset.mem_range.2 hi)
    rw [div_le_div_iff₀ (by positivity) (by positivity)] at this
    exact this
  refine ⟨j, hj, ?_, ?_⟩
  · intro h0
    have := hall W.natDegree hdeg
    rw [h0] at this
    generalize W.coeff W.natDegree = a at hlead this
    have h1 : (0 : ℚ) < |(a : ℚ)| := by
      have : (a : ℚ) ≠ 0 := by exact_mod_cast hlead
      positivity
    have h2 : (0 : ℚ) < 2 ^ j := by positivity
    simp at this
    nlinarith
  · intro i hi
    exact_mod_cast hall i hi

theorem rot_bound (h ell s j : ℕ) (hs : s < h + ell) (hj : j < h + ell)
    (hsj : (j = 0 ∧ s = 0) ∨ (0 < j ∧ s + j = h + ell)) (W : ℤ[X])
    (hmax : ∀ i < h + ell, |W.coeff i| * 2 ^ j ≤ |W.coeff j| * 2 ^ i) (k : ℕ) :
    |(rotPoly h ell s W).coeff k| ≤ 2 ^ k * |(rotPoly h ell s W).coeff 0| := by
  have hp : 0 < h + ell := by omega
  have hc0 := coeff_rotPoly h ell s hs W 0
  rw [coeff_rotPoly h ell s hs W k]
  rw [if_pos hp] at hc0
  by_cases hk : k < h + ell
  · rw [if_pos hk]
    have h2j : (0 : ℤ) < 2 ^ j := by positivity
    rcases hsj with ⟨rfl, rfl⟩ | ⟨hj0, hsj⟩
    · simp only [Nat.zero_le, if_true, tsub_zero] at hc0 ⊢
      rw [hc0, abs_mul, abs_mul]
      have := hmax k hk
      simp only [pow_zero, mul_one] at this
      have h2h : |(2 : ℤ) ^ h| = 2 ^ h := by simp
      rw [h2h]
      nlinarith [pow_pos (show (0 : ℤ) < 2 by norm_num) h, pow_pos (show (0 : ℤ) < 2 by norm_num) k]
    · have hs0 : ¬ s ≤ 0 := by omega
      rw [if_neg hs0] at hc0
      have hc0' : (rotPoly h ell s W).coeff 0 = W.coeff j := by
        rw [hc0]; congr 1; omega
      rw [hc0']
      by_cases hsk : s ≤ k
      · rw [if_pos hsk, abs_mul]
        have := hmax (k - s) (by omega)
        have h2h : |(2 : ℤ) ^ h| = 2 ^ h := by simp
        rw [h2h]
        have hexp : (2 : ℤ) ^ h * 2 ^ (k - s) ≤ 2 ^ k * 2 ^ j := by
          rw [← pow_add, ← pow_add]
          exact pow_le_pow_right₀ (by norm_num : (1 : ℤ) ≤ 2) (by omega : h + (k - s) ≤ k + j)
        have hW0 : 0 ≤ |W.coeff j| := abs_nonneg _
        have : 2 ^ h * |W.coeff (k - s)| * 2 ^ j ≤ 2 ^ k * |W.coeff j| * 2 ^ j := by
          calc 2 ^ h * |W.coeff (k - s)| * 2 ^ j = 2 ^ h * (|W.coeff (k - s)| * 2 ^ j) := by ring
            _ ≤ 2 ^ h * (|W.coeff j| * 2 ^ (k - s)) := by gcongr
            _ = |W.coeff j| * (2 ^ h * 2 ^ (k - s)) := by ring
            _ ≤ |W.coeff j| * (2 ^ k * 2 ^ j) := by gcongr
            _ = 2 ^ k * |W.coeff j| * 2 ^ j := by ring
        exact le_of_mul_le_mul_right this h2j
      · rw [if_neg hsk]
        have := hmax (k + (h + ell) - s) (by omega)
        have e : k + (h + ell) - s = k + j := by omega
        rw [e] at this ⊢
        have : |W.coeff (k + j)| * 2 ^ j ≤ 2 ^ k * |W.coeff j| * 2 ^ j := by
          calc |W.coeff (k + j)| * 2 ^ j ≤ |W.coeff j| * 2 ^ (k + j) := this
            _ = 2 ^ k * |W.coeff j| * 2 ^ j := by ring
        exact le_of_mul_le_mul_right this h2j
  · rw [if_neg hk, abs_zero]
    positivity

theorem exists_int_multiple (f : ℚ[X]) :
    ∃ (d : ℤ) (g : ℤ[X]), d ≠ 0 ∧ g.map (Int.castRingHom ℚ) = C (d : ℚ) * f := by
  obtain ⟨b, hb, e⟩ := IsLocalization.integerNormalization_spec (nonZeroDivisors ℤ) f
  refine ⟨b, IsLocalization.integerNormalization (nonZeroDivisors ℤ) f,
    nonZeroDivisors.ne_zero hb, ?_⟩
  have : (IsLocalization.integerNormalization (nonZeroDivisors ℤ) f).map (Int.castRingHom ℚ) =
      (IsLocalization.integerNormalization (nonZeroDivisors ℤ) f).map (algebraMap ℤ ℚ) := rfl
  rw [this, e, zsmul_eq_mul]
  simp


theorem exists_V0 (h ell M : ℕ) (hh : 1 ≤ h) (hell : 1 ≤ ell) :
    ∃ V₀ : ℚ[X], V₀.degree < ((h + ell : ℕ) : WithBot ℕ) ∧ V₀ ≠ 0 ∧
      mkB h ell (V₀ * Cq h ell 0) = mkB h ell (X ^ M) := by
  have hp : 0 < h + ell := by omega
  have hu := isUnit_mkB_Cq_zero h ell hh hell
  have hsurj : Function.Surjective (mkB h ell) := AdjoinRoot.mk_surjective
  obtain ⟨g₀, hg₀⟩ := hsurj (((hu.unit⁻¹ : (RB h ell)ˣ) : RB h ell) * mkB h ell (X ^ M))
  have hBne := Bq_ne_zero h ell hp
  have hmk : mkB h ell (g₀ % Bq h ell) = mkB h ell g₀ := by
    have := EuclideanDomain.mod_add_div g₀ (Bq h ell)
    conv_rhs => rw [← this]
    rw [map_add, map_mul, mkB_Bq, zero_mul, add_zero]
  have hrel : mkB h ell ((g₀ % Bq h ell) * Cq h ell 0) = mkB h ell (X ^ M) := by
    rw [map_mul, hmk]
    rw [hg₀]
    have : (((hu.unit⁻¹ : (RB h ell)ˣ) : RB h ell)) * mkB h ell (Cq h ell 0) = 1 := by
      simp
    rw [mul_assoc, mul_comm (mkB h ell (X ^ M)), ← mul_assoc, this, one_mul]
  refine ⟨g₀ % Bq h ell, ?_, ?_, hrel⟩
  · have := degree_mod_lt g₀ hBne
    rwa [degree_Bq h ell hp] at this
  · intro h0
    rw [h0, zero_mul, map_zero] at hrel
    have hd : Bq h ell ∣ X ^ M := (mkB_eq_zero h ell _).1 hrel.symm
    have hU : IsUnit (Bq h ell) := (isCoprime_X_pow_Bq h ell M hp).isUnit_of_dvd' hd dvd_rfl
    have := degree_eq_zero_of_isUnit hU
    rw [degree_Bq h ell hp] at this
    have h2 : (h + ell : ℕ) = 0 := by exact_mod_cast this
    omega


theorem degree_quot_le (h ell M L : ℕ) (hp : 0 < h + ell) (hML : L + (h + ell) = M)
    (F U : ℚ[X]) (hF : F.degree ≤ M) (hFU : F = Bq h ell * U) : U.degree ≤ L := by
  by_cases hU : U = 0
  · rw [hU, degree_zero]; exact bot_le
  have hB := Bq_ne_zero h ell hp
  rw [hFU, degree_mul, degree_Bq h ell hp, degree_eq_natDegree hU] at hF
  rw [degree_eq_natDegree hU]
  have : ((h + ell : ℕ) : WithBot ℕ) + (U.natDegree : WithBot ℕ) =
      ((h + ell + U.natDegree : ℕ) : WithBot ℕ) := by push_cast; rfl
  rw [this] at hF
  have h1 : h + ell + U.natDegree ≤ M := by exact_mod_cast hF
  exact_mod_cast (by omega : U.natDegree ≤ L)

theorem exists_row_data (h ell M L : ℕ) (hh : 1 ≤ h) (hell : 1 ≤ ell)
    (hML : L + (h + ell) = M) (h2p : 2 * (h + ell) ≤ M) :
    ∃ s < h + ell, ∃ V : ℤ[X], V.natDegree < h + ell ∧ 0 < V.coeff 0 ∧
      (∀ k, |V.coeff k| ≤ 2 ^ k * V.coeff 0) ∧
      ∃ (κ : ℚ) (U₀ : ℚ[X]), κ ≠ 0 ∧ U₀.degree ≤ L ∧
        V.map (Int.castRingHom ℚ) * Cq h ell s - U₀ * Bq h ell = C κ * X ^ M := by
  have hp : 0 < h + ell := by omega
  obtain ⟨V₀, hV₀d, hV₀ne, hV₀r⟩ := exists_V0 h ell M hh hell
  obtain ⟨d, W, hd0, hW⟩ := exists_int_multiple V₀
  have hWne : W ≠ 0 := by
    intro h0
    rw [h0, Polynomial.map_zero] at hW
    have : (C (d : ℚ) : ℚ[X]) * V₀ ≠ 0 :=
      mul_ne_zero (by simpa using hd0) hV₀ne
    exact this hW.symm
  have hWdeg : W.natDegree < h + ell := by
    have h1 : (W.map (Int.castRingHom ℚ)).degree = V₀.degree := by
      rw [hW, degree_C_mul]
      exact_mod_cast hd0
    rw [degree_map_eq_of_injective (RingHom.injective_int (Int.castRingHom ℚ))] at h1
    exact (natDegree_lt_iff_degree_lt hWne).2 (h1 ▸ hV₀d)
  obtain ⟨j, hj, hjne, hmax⟩ := exists_weighted_max W (h + ell) hWne hWdeg
  set s : ℕ := if j = 0 then 0 else h + ell - j with hs
  have hs_lt : s < h + ell := by rw [hs]; split_ifs <;> omega
  have hsj : (j = 0 ∧ s = 0) ∨ (0 < j ∧ s + j = h + ell) := by
    rw [hs]; split_ifs with h0
    · exact Or.inl ⟨h0, rfl⟩
    · exact Or.inr ⟨by omega, by omega⟩
  set Vr := rotPoly h ell s W with hVr
  have hbound := rot_bound h ell s j hs_lt hj hsj W hmax
  have hc0 : Vr.coeff 0 ≠ 0 := by
    have := coeff_rotPoly h ell s hs_lt W 0
    rw [if_pos hp] at this
    rw [hVr, this]
    rcases hsj with ⟨hj0, hs0⟩ | ⟨hj0, hsj'⟩
    · rw [hs0]
      simp only [Nat.zero_le, if_true, tsub_zero]
      rw [hj0] at hjne
      exact mul_ne_zero (by positivity) hjne
    · rw [if_neg (by omega)]
      convert hjne using 2
      omega
  have hVrdeg : Vr.natDegree < h + ell := by
    by_contra hcon
    push Not at hcon
    have hlead : Vr.coeff Vr.natDegree ≠ 0 := by
      rw [coeff_natDegree, Ne, leadingCoeff_eq_zero]
      intro hv0
      apply hc0
      rw [hv0, coeff_zero]
    have := coeff_rotPoly h ell s hs_lt W Vr.natDegree
    rw [if_neg (by omega)] at this
    exact hlead (by rw [hVr] at *; exact this)
  -- the relation
  have hcs : (0 : ℚ) < (cz h ell s : ℚ) := by exact_mod_cast cz_pos h ell s
  have hcs0 : ((cz h ell s : ℕ) : ℚ) ≠ 0 := hcs.ne'
  set κ' : ℚ := 2 ^ h * (d : ℚ) / (cz h ell s : ℚ) with hκ'
  have hκ'ne : κ' ≠ 0 := by
    rw [hκ']
    have : (d : ℚ) ≠ 0 := by exact_mod_cast hd0
    positivity
  have hrel1 : mkB h ell (C ((cz h ell s : ℕ) : ℚ) * ((Vr.map (Int.castRingHom ℚ)) * Cq h ell s)) =
      mkB h ell (C ((cz h ell s : ℕ) : ℚ) * (C κ' * X ^ M)) := by
    have e1 : mkB h ell (Vr.map (Int.castRingHom ℚ)) =
        mkB h ell (C ((2 : ℚ) ^ h) * X ^ s * W.map (Int.castRingHom ℚ)) :=
      mkB_rotPoly h ell s W hWdeg
    have e2 := mkB_Cq_rot h ell s
    have e3 : mkB h ell (W.map (Int.castRingHom ℚ) * Cq h ell 0) =
        mkB h ell (C (d : ℚ) * X ^ M) := by
      rw [hW, mul_assoc, map_mul, hV₀r, ← map_mul]
    have e4 : C ((cz h ell s : ℕ) : ℚ) * (C κ' * X ^ M) = C (2 ^ h * (d : ℚ)) * X ^ M := by
      rw [hκ', ← mul_assoc, ← C_mul, mul_div_cancel₀ _ hcs0]
    rw [e4]
    calc mkB h ell (C ((cz h ell s : ℕ) : ℚ) * ((Vr.map (Int.castRingHom ℚ)) * Cq h ell s))
        = mkB h ell (C ((cz h ell s : ℕ) : ℚ)) * mkB h ell (Vr.map (Int.castRingHom ℚ)) *
            mkB h ell (Cq h ell s) := by simp only [map_mul]; ring
      _ = mkB h ell (C ((cz h ell s : ℕ) : ℚ)) *
            mkB h ell (C ((2 : ℚ) ^ h) * X ^ s * W.map (Int.castRingHom ℚ)) *
            mkB h ell (Cq h ell s) := by rw [e1]
      _ = mkB h ell (C ((2 : ℚ) ^ h) * W.map (Int.castRingHom ℚ)) *
            mkB h ell (C ((cz h ell s : ℕ) : ℚ) * X ^ s * Cq h ell s) := by
          simp only [map_mul]; ring
      _ = mkB h ell (C ((2 : ℚ) ^ h) * W.map (Int.castRingHom ℚ)) * mkB h ell (Cq h ell 0) := by
          rw [e2]
      _ = mkB h ell (C ((2 : ℚ) ^ h)) * mkB h ell (W.map (Int.castRingHom ℚ) * Cq h ell 0) := by
          simp only [map_mul]; ring
      _ = mkB h ell (C (2 ^ h * (d : ℚ)) * X ^ M) := by
          rw [e3, ← map_mul, C_mul]
          congr 1
          ring
  have hunit : IsUnit (mkB h ell (C ((cz h ell s : ℕ) : ℚ))) :=
    (Polynomial.isUnit_C.2 (Ne.isUnit hcs0)).map _
  have hrel1' : mkB h ell (C ((cz h ell s : ℕ) : ℚ)) *
        mkB h ell (Vr.map (Int.castRingHom ℚ) * Cq h ell s) =
      mkB h ell (C ((cz h ell s : ℕ) : ℚ)) * mkB h ell (C κ' * X ^ M) := by
    rw [← map_mul, ← map_mul]; exact hrel1
  have hrel2 := (hunit.mul_right_inj).1 hrel1'
  have hdvd : Bq h ell ∣ Vr.map (Int.castRingHom ℚ) * Cq h ell s - C κ' * X ^ M :=
    (AdjoinRoot.mk_eq_mk).1 hrel2
  obtain ⟨U₀, hU₀⟩ := hdvd
  have hVr0 : Vr ≠ 0 := by
    intro h0; apply hc0; rw [h0, coeff_zero]
  have hVrdeg' : Vr.degree < ((h + ell : ℕ) : WithBot ℕ) := (natDegree_lt_iff_degree_lt hVr0).1 hVrdeg
  have hF : (Vr.map (Int.castRingHom ℚ) * Cq h ell s - C κ' * X ^ M).degree ≤ (M : WithBot ℕ) := by
    refine (degree_sub_le _ _).trans (max_le ?_ ?_)
    · have h1 := degree_mul_lt_of (Vr.map (Int.castRingHom ℚ)) (Cq h ell s) (h + ell) (h + ell)
        (lt_of_le_of_lt degree_map_le hVrdeg') (degree_Cq_le h ell s hp)
      refine h1.le.trans ?_
      have : h + ell + (h + ell) ≤ M := by omega
      exact_mod_cast this
    · exact degree_C_mul_X_pow_le M κ'
  have hU₀d := degree_quot_le h ell M L hp hML _ U₀ hF hU₀
  have hsgn := lt_or_gt_of_ne hc0
  rcases hsgn with hneg | hpos
  · refine ⟨s, hs_lt, -Vr, by rwa [natDegree_neg], by rw [coeff_neg]; omega, ?_, -κ', -U₀,
      by simpa using hκ'ne, by rwa [degree_neg], ?_⟩
    · intro k
      rw [coeff_neg, coeff_neg, abs_neg]
      have := hbound k
      rw [abs_of_neg hneg] at this
      linarith
    · rw [Polynomial.map_neg]
      have : (C (-κ') : ℚ[X]) = -C κ' := by simp
      rw [this]
      linear_combination (-1 : ℚ[X]) * hU₀
  · refine ⟨s, hs_lt, Vr, hVrdeg, hpos, ?_, κ', U₀, hκ'ne, hU₀d, ?_⟩
    · intro k
      have := hbound k
      rwa [abs_of_pos hpos] at this
    · linear_combination hU₀

theorem isUnit_mkB_Cq (h ell s : ℕ) (hh : 1 ≤ h) (hell : 1 ≤ ell) :
    IsUnit (mkB h ell (Cq h ell s)) := by
  have h0 := isUnit_mkB_Cq_zero h ell hh hell
  rw [← mkB_Cq_rot h ell s, map_mul] at h0
  exact isUnit_of_mul_isUnit_right h0

theorem coeff_Bq_mul (h ell : ℕ) (F : ℚ[X]) (d : ℕ) :
    (F * Bq h ell).coeff d =
      F.coeff d - 2 ^ h * (if h + ell ≤ d then F.coeff (d - (h + ell)) else 0) := by
  have : F * Bq h ell = F - C ((2 : ℚ) ^ h) * (X ^ (h + ell) * F) := by unfold Bq; ring
  rw [this, coeff_sub, coeff_C_mul, coeff_X_pow_mul']


theorem exists_jointPrimitive (U V : ℤ[X]) (hne : U ≠ 0 ∨ V ≠ 0) :
    ∃ g : ℤ, 0 < g ∧ ∃ U' V' : ℤ[X], U = C g * U' ∧ V = C g * V' ∧ JointPrimitive U' V' := by
  set g : ℕ := Int.gcd U.content V.content with hg
  have hgpos : 0 < g := by
    rw [hg, Nat.pos_iff_ne_zero, Ne, Int.gcd_eq_zero_iff]
    rintro ⟨h1, h2⟩
    rw [content_eq_zero_iff] at h1 h2
    tauto
  have hgU : (g : ℤ) ∣ U.content := Int.gcd_dvd_left _ _
  have hgV : (g : ℤ) ∣ V.content := Int.gcd_dvd_right _ _
  have cU : C (g : ℤ) ∣ U := (dvd_content_iff_C_dvd).1 hgU
  have cV : C (g : ℤ) ∣ V := (dvd_content_iff_C_dvd).1 hgV
  obtain ⟨U', hU'⟩ := cU
  obtain ⟨V', hV'⟩ := cV
  refine ⟨g, by exact_mod_cast hgpos, U', V', hU', hV', ?_⟩
  intro d hdU hdV
  have h1 : (d * g : ℤ) ∣ U.content := by
    rw [dvd_content_iff_C_dvd, hU', C_mul, mul_comm]
    exact mul_dvd_mul_left _ ((C_dvd_iff_dvd_coeff _ _).2 hdU)
  have h2 : (d * g : ℤ) ∣ V.content := by
    rw [dvd_content_iff_C_dvd, hV', C_mul, mul_comm]
    exact mul_dvd_mul_left _ ((C_dvd_iff_dvd_coeff _ _).2 hdV)
  have h3 : (d * g : ℤ) ∣ (g : ℤ) := Int.dvd_coe_gcd h1 h2
  have h4 : d * g ∣ 1 * g := by simpa using h3
  have h5 : d ∣ 1 := (mul_dvd_mul_iff_right (by exact_mod_cast hgpos.ne')).1 h4
  exact isUnit_of_dvd_one h5


theorem coeff_trunc_sum (F : ℤ[X]) (M n : ℕ) :
    (∑ i ∈ Finset.range M, C (F.coeff i) * X ^ i).coeff n = if n < M then F.coeff n else 0 := by
  rw [finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

theorem exists_integral_row (h ell M L : ℕ) (hh : 1 ≤ h) (hell : 1 ≤ ell)
    (hML : L + (h + ell) = M) (h2p : 2 * (h + ell) ≤ M) :
    ∃ s < h + ell, ∃ U V : ℤ[X],
      Module.finrank ℚ (contactSpace M L (h + ell)
        ((sPoly (perWord h ell s) M).map (Int.castRingHom ℚ))) = 1 ∧
      (U.map (Int.castRingHom ℚ), V.map (Int.castRingHom ℚ)) ∈ contactSpace M L (h + ell)
        ((sPoly (perWord h ell s) M).map (Int.castRingHom ℚ)) ∧
      JointPrimitive U V ∧ 0 < V.coeff 0 ∧ (∀ j, |V.coeff j| ≤ 2 ^ j * V.coeff 0) ∧
      V.natDegree < h + ell ∧ U.degree ≤ L ∧ U.coeff L ≠ 0 ∧
      ∃ κ : ℚ, κ ≠ 0 ∧
        V.map (Int.castRingHom ℚ) * Cq h ell s - U.map (Int.castRingHom ℚ) * Bq h ell =
          C κ * X ^ M ∧ κ = 2 ^ h * (U.coeff L : ℚ) := by
  have hp : 0 < h + ell := by omega
  obtain ⟨s, hs, V₁, hV₁d, hV₁0, hV₁b, κ, U₀, hκ, hU₀d, hrel⟩ :=
    exists_row_data h ell M L hh hell hML h2p
  have hunit := isUnit_mkB_Cq h ell s hh hell
  have hV₁d' : (V₁.map (Int.castRingHom ℚ)).degree < ((h + ell : ℕ) : WithBot ℕ) := by
    have hV₁ne : V₁ ≠ 0 := by intro h0; rw [h0, coeff_zero] at hV₁0; exact lt_irrefl _ hV₁0
    exact lt_of_le_of_lt degree_map_le ((natDegree_lt_iff_degree_lt hV₁ne).1 hV₁d)
  have hspan := line_span h ell s M L hh hell hML h2p hunit U₀ _ κ hκ hU₀d hV₁d' hrel
  -- integrality of U₀
  set Sz := sPoly (perWord h ell s) M with hSz
  set Uz : ℤ[X] := ∑ i ∈ Finset.range M, C ((V₁ * Sz).coeff i) * X ^ i with hUz
  have hmem0 : (U₀, V₁.map (Int.castRingHom ℚ)) ∈ contactSpace M L (h + ell)
      (Sz.map (Int.castRingHom ℚ)) := by
    rw [hspan]; exact Submodule.mem_span_singleton_self _
  have hU₀Uz : Uz.map (Int.castRingHom ℚ) = U₀ := by
    rw [mem_contactSpace] at hmem0
    obtain ⟨-, -, hd⟩ := hmem0
    ext n
    rw [coeff_map, hUz, coeff_trunc_sum]
    by_cases hn : n < M
    · rw [if_pos hn]
      have := X_pow_dvd_iff.1 hd n hn
      rw [coeff_sub, ← Polynomial.map_mul, coeff_map] at this
      exact sub_eq_zero.1 this
    · rw [if_neg hn, map_zero]
      symm
      apply coeff_eq_zero_of_degree_lt
      refine lt_of_le_of_lt hU₀d ?_
      have : L < n := by omega
      exact_mod_cast this
  -- joint content
  have hne : Uz ≠ 0 ∨ V₁ ≠ 0 := by
    right; intro h0; rw [h0, coeff_zero] at hV₁0; exact lt_irrefl _ hV₁0
  obtain ⟨g, hg, U, V, hUg, hVg, hprim⟩ := exists_jointPrimitive Uz V₁ hne
  have hgQ : (g : ℚ) ≠ 0 := by exact_mod_cast hg.ne'
  have hVcoeff : ∀ k, V₁.coeff k = g * V.coeff k := by
    intro k; rw [hVg, coeff_C_mul]
  have hUmap : U.map (Int.castRingHom ℚ) = C (1 / (g : ℚ)) * U₀ := by
    rw [← hU₀Uz, hUg, Polynomial.map_mul, Polynomial.map_C, ← mul_assoc, ← C_mul]
    simp [hgQ]
  have hVmap : V.map (Int.castRingHom ℚ) = C (1 / (g : ℚ)) * V₁.map (Int.castRingHom ℚ) := by
    rw [hVg, Polynomial.map_mul, Polynomial.map_C, ← mul_assoc, ← C_mul]
    simp [hgQ]
  have hV0 : 0 < V.coeff 0 := by
    have := hVcoeff 0
    rw [this] at hV₁0
    exact pos_of_mul_pos_right hV₁0 hg.le
  have hline : V.map (Int.castRingHom ℚ) * Cq h ell s - U.map (Int.castRingHom ℚ) * Bq h ell =
      C (κ / g) * X ^ M := by
    have hC : (C (κ / g) : ℚ[X]) = C κ * C (1 / (g : ℚ)) := by
      rw [← C_mul]; congr 1; ring
    rw [hUmap, hVmap, hC]
    linear_combination (C (1 / (g : ℚ))) * hrel
  have hVdeg : V.natDegree < h + ell := by
    have : V₁.natDegree = V.natDegree := by rw [hVg, natDegree_C_mul hg.ne']
    omega
  have hVne : V ≠ 0 := by intro h0; rw [h0, coeff_zero] at hV0; exact lt_irrefl _ hV0
  have hVd' : (V.map (Int.castRingHom ℚ)).degree < ((h + ell : ℕ) : WithBot ℕ) :=
    lt_of_le_of_lt degree_map_le ((natDegree_lt_iff_degree_lt hVne).1 hVdeg)
  have hUd : (U.map (Int.castRingHom ℚ)).degree ≤ L := by
    rw [hUmap]
    rw [degree_C_mul (by simpa using hgQ)]
    exact hU₀d
  have hκg : κ / g ≠ 0 := div_ne_zero hκ hgQ
  have hspan' := line_span h ell s M L hh hell hML h2p hunit _ _ (κ / g) hκg hUd hVd' hline
  have hUdeg : U.degree ≤ L := by
    rw [← degree_map_eq_of_injective (RingHom.injective_int (Int.castRingHom ℚ))]
    exact hUd
  -- the top coefficient of `U`
  have hcoef := congrArg (fun F => F.coeff M) hline
  simp only [coeff_sub, coeff_C_mul_X_pow, if_true] at hcoef
  rw [coeff_Bq_mul] at hcoef
  have hVC : (V.map (Int.castRingHom ℚ) * Cq h ell s).coeff M = 0 := by
    apply coeff_eq_zero_of_degree_lt
    refine lt_of_lt_of_le (degree_mul_lt_of _ _ (h + ell) (h + ell) hVd' (degree_Cq_le h ell s hp)) ?_
    have : h + ell + (h + ell) ≤ M := by omega
    exact_mod_cast this
  have hUM : (U.map (Int.castRingHom ℚ)).coeff M = 0 := by
    apply coeff_eq_zero_of_degree_lt
    refine lt_of_le_of_lt hUd ?_
    have : L < M := by omega
    exact_mod_cast this
  have hML' : M - (h + ell) = L := by omega
  rw [hVC, hUM, if_pos (by omega), hML', coeff_map] at hcoef
  have hUL : κ / g = 2 ^ h * (U.coeff L : ℚ) := by
    simp only [Int.coe_castRingHom] at hcoef
    linarith
  refine ⟨s, hs, U, V, ?_, ?_, hprim, hV0, ?_, hVdeg, hUdeg, ?_, κ / g, hκg, hline, hUL⟩
  · rw [hspan']
    exact finrank_span_singleton (by
      intro h0
      have := congrArg Prod.snd h0
      simp only at this
      apply hVne
      exact (Polynomial.map_injective _ (RingHom.injective_int (Int.castRingHom ℚ))) (by simpa using this))
  · rw [hspan']; exact Submodule.mem_span_singleton_self _
  · intro j
    have := hV₁b j
    rw [hVcoeff j, hVcoeff 0, abs_mul, abs_of_pos hg] at this
    nlinarith
  · intro hUL0
    rw [hUL0] at hUL
    simp at hUL
    rcases hUL with h0 | h0
    · exact hκ h0
    · exact hg.ne' h0

theorem jointPrimitive_PQ (U V : ℤ[X]) (hprim : JointPrimitive U V) :
    JointPrimitive (V - U) ((1 - 2 * X) * V) := by
  intro d hP hQ
  have hV : ∀ k, d ∣ V.coeff k := by
    intro k
    induction k with
    | zero =>
      have := hQ 0
      simpa [sub_mul, coeff_mul_X] using this
    | succ k ih =>
      have := hQ (k + 1)
      have e : ((1 - 2 * X : ℤ[X]) * V).coeff (k + 1) = V.coeff (k + 1) - 2 * V.coeff k := by
        have : (1 - 2 * X : ℤ[X]) * V = V - C 2 * (X * V) := by
          rw [show (2 : ℤ[X]) = C 2 by simp]; ring
        rw [this, coeff_sub, coeff_C_mul, coeff_X_mul]
      rw [e] at this
      have h2 : d ∣ 2 * V.coeff k := Dvd.dvd.mul_left ih 2
      have := dvd_add this h2
      simpa using this
  apply hprim d _ hV
  intro k
  have := dvd_sub (hV k) (hP k)
  simpa using this

theorem isCoprime_X_of_coeff_zero_ne (V : ℚ[X]) (h0 : V.coeff 0 ≠ 0) : IsCoprime X V := by
  obtain ⟨a, ha⟩ := (X_dvd_iff.2 (show (V - C (V.coeff 0)).coeff 0 = 0 by simp))
  refine ⟨-C (1 / V.coeff 0) * a, C (1 / V.coeff 0), ?_⟩
  have h1 : C (1 / V.coeff 0) * C (V.coeff 0) = 1 := by
    rw [← C_mul, one_div, inv_mul_cancel₀ h0, C_1]
  linear_combination (C (1 / V.coeff 0)) * ha + h1


theorem isCoprime_of_eval_ne (P : ℚ[X]) (hP : P.eval (1 / 2 : ℚ) ≠ 0) :
    IsCoprime P (1 - 2 * X) := by
  obtain ⟨q, hq⟩ := dvd_iff_isRoot.2 (show (P - C (P.eval (1 / 2 : ℚ))).IsRoot (1 / 2 : ℚ) by
    simp)
  have h1 : C (1 / P.eval (1 / 2 : ℚ)) * C (P.eval (1 / 2 : ℚ)) = 1 := by
    rw [← C_mul, one_div, inv_mul_cancel₀ hP, C_1]
  refine ⟨C (1 / P.eval (1 / 2 : ℚ)), C (1 / P.eval (1 / 2 : ℚ)) * q * C (1 / 2 : ℚ), ?_⟩
  have c2 : (C (2 : ℚ) : ℚ[X]) = 2 := map_ofNat C 2
  have h2 : C (1 / 2 : ℚ) * 2 = (1 : ℚ[X]) := by
    rw [← c2, ← C_mul]; norm_num
  have h3 : (X - C (1 / 2 : ℚ)) = -(C (1 / 2 : ℚ)) * (1 - 2 * X) := by
    linear_combination (-X) * h2
  linear_combination (C (1 / P.eval (1 / 2 : ℚ))) * hq + h1 +
    (C (1 / P.eval (1 / 2 : ℚ)) * q) * h3


/-- The relation `P B - Q A_s = kappa z^M`. -/
theorem row_PBQ (h ell s M : ℕ) (U V : ℤ[X]) (κ : ℚ)
    (hline : V.map (Int.castRingHom ℚ) * Cq h ell s - U.map (Int.castRingHom ℚ) * Bq h ell =
      C κ * X ^ M) :
    (V.map (Int.castRingHom ℚ) - U.map (Int.castRingHom ℚ)) * Bq h ell -
      (1 - 2 * X) * V.map (Int.castRingHom ℚ) * (perNum h ell s).map (Int.castRingHom ℚ) =
      C κ * X ^ M := by
  unfold Cq at hline
  linear_combination hline

theorem row_coprime (h ell s M : ℕ) (U V : ℤ[X]) (κ : ℚ) (hκ : κ ≠ 0) (hV0 : 0 < V.coeff 0)
    (hline : V.map (Int.castRingHom ℚ) * Cq h ell s - U.map (Int.castRingHom ℚ) * Bq h ell =
      C κ * X ^ M) :
    IsCoprime ((V - U).map (Int.castRingHom ℚ)) (((1 - 2 * X) * V).map (Int.castRingHom ℚ)) := by
  set Vq := V.map (Int.castRingHom ℚ) with hVq
  set Uq := U.map (Int.castRingHom ℚ) with hUq
  have hV0q : Vq.coeff 0 ≠ 0 := by
    rw [hVq, coeff_map]
    have : (V.coeff 0 : ℚ) ≠ 0 := by exact_mod_cast hV0.ne'
    simpa using this
  have h1 : IsCoprime (X ^ M : ℚ[X]) Vq := (isCoprime_X_of_coeff_zero_ne Vq hV0q).pow_left
  obtain ⟨c, d, hcd⟩ := h1
  have hUV : IsCoprime Uq Vq := by
    refine ⟨-(c * C (1 / κ) * Bq h ell), c * C (1 / κ) * Cq h ell s + d, ?_⟩
    have h1k : C (1 / κ) * C κ = (1 : ℚ[X]) := by
      rw [← C_mul, one_div, inv_mul_cancel₀ hκ, C_1]
    linear_combination (c * C (1 / κ)) * hline + (c * X ^ M) * h1k + hcd
  have hPV : IsCoprime (Vq - Uq) Vq := by
    obtain ⟨a, b, hab⟩ := hUV
    exact ⟨-a, a + b, by linear_combination hab⟩
  have hPe : (Vq - Uq) * Bq h ell - (1 - 2 * X) * Vq * (perNum h ell s).map (Int.castRingHom ℚ) =
      C κ * X ^ M := row_PBQ h ell s M U V κ hline
  have hP12 : (Vq - Uq).eval (1 / 2 : ℚ) ≠ 0 := by
    intro h0
    have := congrArg (Polynomial.eval (1 / 2 : ℚ)) hPe
    rw [eval_sub] at h0
    simp only [eval_sub, eval_mul, h0, eval_C, eval_pow, eval_X, eval_one, eval_ofNat] at this
    norm_num at this
    exact hκ this
  have hP2 := isCoprime_of_eval_ne _ hP12
  have : ((1 - 2 * X) * V).map (Int.castRingHom ℚ) = (1 - 2 * X) * Vq := by
    rw [Polynomial.map_mul, Polynomial.map_sub, Polynomial.map_one, Polynomial.map_mul,
      Polynomial.map_ofNat, Polynomial.map_X]
  rw [Polynomial.map_sub, this]
  exact hP2.mul_right hPV

theorem row_degrees (p L : ℕ) (hp : 1 ≤ p) (hpL : p ≤ L) (U V : ℤ[X]) (hVd : V.natDegree < p)
    (hUd : U.degree ≤ L) (hUL : U.coeff L ≠ 0) :
    (V - U).degree = L ∧ ((1 - 2 * X) * V).degree ≤ (p : WithBot ℕ) := by
  constructor
  · apply degree_eq_of_le_of_coeff_ne_zero
    · refine (degree_sub_le _ _).trans (max_le ?_ hUd)
      refine (degree_le_natDegree).trans ?_
      exact_mod_cast (by omega : V.natDegree ≤ L)
    · rw [coeff_sub, coeff_eq_zero_of_natDegree_lt (by omega : V.natDegree < L)]
      simpa using hUL
  · by_cases hV : V = 0
    · simp [hV]
    have h1 : (1 - 2 * X : ℤ[X]).degree ≤ 1 := by compute_degree
    refine (degree_mul_le _ _).trans ?_
    have h2 : V.degree ≤ ((p - 1 : ℕ) : WithBot ℕ) := by
      rw [degree_eq_natDegree hV]
      exact_mod_cast (by omega : V.natDegree ≤ p - 1)
    refine (add_le_add h1 h2).trans ?_
    have : (1 + (p - 1) : ℕ) = p := by omega
    rw [← this]
    simp

theorem row_dvd (h ell s M L : ℕ) (hM : 1 ≤ M) (U V : ℤ[X])
    (hmem : (U.map (Int.castRingHom ℚ), V.map (Int.castRingHom ℚ)) ∈ contactSpace M L (h + ell)
      ((sPoly (perWord h ell s) M).map (Int.castRingHom ℚ))) :
    X ^ M ∣ (1 - 2 * X) * V * hPoly (perWord h ell s) M - (V - U) := by
  rw [mem_contactSpace] at hmem
  obtain ⟨-, -, hd⟩ := hmem
  have h1 : (X : ℤ[X]) ^ M ∣ V * sPoly (perWord h ell s) M - U := by
    rw [X_pow_dvd_iff] at hd ⊢
    intro n hn
    have := hd n hn
    rw [coeff_sub, ← Polynomial.map_mul, coeff_map, coeff_map] at this
    have h2 : ((V * sPoly (perWord h ell s) M).coeff n : ℚ) - (U.coeff n : ℚ) = 0 := by
      simpa using this
    rw [coeff_sub]
    exact_mod_cast sub_eq_zero.1 h2 |> fun h => sub_eq_zero.2 (by exact_mod_cast h)
  obtain ⟨k, rfl⟩ : ∃ k, M = k + 1 := ⟨M - 1, by omega⟩
  obtain ⟨g, hg⟩ := h1
  have e := hPoly_sub (perWord h ell s) k
  refine ⟨-g - V * C (2 * (cSeq (perWord h ell s) k : ℤ)), ?_⟩
  have e2 : (1 - 2 * X : ℤ[X]) * hPoly (perWord h ell s) (k + 1) =
      1 - sPoly (perWord h ell s) (k + 1) - C (2 * (cSeq (perWord h ell s) k : ℤ)) * X ^ (k + 1) := e
  have : (1 - 2 * X : ℤ[X]) * V * hPoly (perWord h ell s) (k + 1) - (V - U) =
      -(V * sPoly (perWord h ell s) (k + 1) - U) - V * C (2 * (cSeq (perWord h ell s) k : ℤ)) * X ^ (k + 1) := by
    linear_combination V * e2
  rw [this, hg]
  ring

theorem coeff_oneSub2X_mul_zero (V : ℤ[X]) : ((1 - 2 * X) * V).coeff 0 = V.coeff 0 := by
  have : (1 - 2 * X : ℤ[X]) * V = V - C 2 * (X * V) := by
    rw [show (2 : ℤ[X]) = C 2 by simp]; ring
  rw [this, coeff_sub, coeff_C_mul]
  simp

theorem coeff_oneSub2X_mul_succ (V : ℤ[X]) (j : ℕ) :
    ((1 - 2 * X) * V).coeff (j + 1) = V.coeff (j + 1) - 2 * V.coeff j := by
  have : (1 - 2 * X : ℤ[X]) * V = V - C 2 * (X * V) := by
    rw [show (2 : ℤ[X]) = C 2 by simp]; ring
  rw [this, coeff_sub, coeff_C_mul, coeff_X_mul]

theorem Q_coeff_bound (V : ℤ[X]) (hV0 : 0 < V.coeff 0)
    (hb : ∀ j, |V.coeff j| ≤ 2 ^ j * V.coeff 0) (j : ℕ) :
    |((1 - 2 * X) * V).coeff j| ≤ 2 ^ (j + 1) * V.coeff 0 := by
  cases j with
  | zero =>
    rw [coeff_oneSub2X_mul_zero]
    rw [abs_of_pos hV0]
    norm_num
    linarith
  | succ j =>
    rw [coeff_oneSub2X_mul_succ]
    have h1 := hb (j + 1)
    have h2 := hb j
    calc |V.coeff (j + 1) - 2 * V.coeff j| ≤ |V.coeff (j + 1)| + |2 * V.coeff j| := abs_sub _ _
      _ = |V.coeff (j + 1)| + 2 * |V.coeff j| := by rw [abs_mul]; norm_num
      _ ≤ 2 ^ (j + 1) * V.coeff 0 + 2 * (2 ^ j * V.coeff 0) := by linarith
      _ = 2 ^ (j + 1 + 1) * V.coeff 0 := by ring

theorem geom_two_seven (N : ℕ) : ∑ j ∈ Finset.Icc 1 N, ((2 : ℝ) / 7) ^ j < 2 / 5 := by
  have : ∀ N : ℕ, ∑ j ∈ Finset.Icc 1 N, ((2 : ℝ) / 7) ^ j = 2 / 5 * (1 - (2 / 7) ^ N) := by
    intro N
    induction N with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_Icc_succ_top (by omega), ih]
      ring
  rw [this]
  have : (0 : ℝ) < (2 / 7) ^ N := by positivity
  linarith

theorem cone_bound (V : ℤ[X]) (hV0 : 0 < V.coeff 0)
    (hb : ∀ j, |V.coeff j| ≤ 2 ^ j * V.coeff 0) :
    ∑ j ∈ Finset.Icc 1 ((1 - 2 * X) * V).natDegree, |(((1 - 2 * X) * V).coeff j : ℝ)| / 7 ^ j <
      4 / 5 * (((1 - 2 * X) * V).coeff 0 : ℝ) := by
  have hV0r : (0 : ℝ) < V.coeff 0 := by exact_mod_cast hV0
  have h1 : ∀ j ∈ Finset.Icc 1 ((1 - 2 * X) * V).natDegree,
      |(((1 - 2 * X) * V).coeff j : ℝ)| / 7 ^ j ≤ 2 * (V.coeff 0 : ℝ) * ((2 : ℝ) / 7) ^ j := by
    intro j _
    have := Q_coeff_bound V hV0 hb j
    have h2 : |(((1 - 2 * X) * V).coeff j : ℝ)| ≤ 2 ^ (j + 1) * (V.coeff 0 : ℝ) := by
      have : ((|((1 - 2 * X) * V).coeff j| : ℤ) : ℝ) ≤ ((2 ^ (j + 1) * V.coeff 0 : ℤ) : ℝ) := by
        exact_mod_cast this
      push_cast at this
      exact this
    rw [div_le_iff₀ (by positivity)]
    calc |(((1 - 2 * X) * V).coeff j : ℝ)| ≤ 2 ^ (j + 1) * (V.coeff 0 : ℝ) := h2
      _ = 2 * (V.coeff 0 : ℝ) * ((2 : ℝ) / 7) ^ j * 7 ^ j := by
        rw [div_pow, mul_assoc, mul_assoc, div_mul_cancel₀ _ (by positivity)]; ring
  have key : ∑ j ∈ Finset.Icc 1 ((1 - 2 * X) * V).natDegree, |(((1 - 2 * X) * V).coeff j : ℝ)| / 7 ^ j <
      4 / 5 * (V.coeff 0 : ℝ) := by
    calc ∑ j ∈ Finset.Icc 1 ((1 - 2 * X) * V).natDegree, |(((1 - 2 * X) * V).coeff j : ℝ)| / 7 ^ j
      ≤ ∑ j ∈ Finset.Icc 1 ((1 - 2 * X) * V).natDegree, 2 * (V.coeff 0 : ℝ) * ((2 : ℝ) / 7) ^ j :=
          Finset.sum_le_sum h1
      _ = 2 * (V.coeff 0 : ℝ) * ∑ j ∈ Finset.Icc 1 ((1 - 2 * X) * V).natDegree, ((2 : ℝ) / 7) ^ j := by
        rw [Finset.mul_sum]
      _ < 2 * (V.coeff 0 : ℝ) * (2 / 5) :=
        mul_lt_mul_of_pos_left (geom_two_seven _) (by positivity)
      _ = 4 / 5 * (V.coeff 0 : ℝ) := by ring
  rw [coeff_oneSub2X_mul_zero]
  exact key

theorem partial_lower (a : ℕ → ℝ) (V0 q : ℝ) (hV0 : 0 < V0) (hq0 : 0 < q) (hq : q ≤ 1 / 4)
    (ha0 : a 0 = V0) (hab : ∀ i, |a i| ≤ 2 ^ i * V0) :
    ∀ n : ℕ, 1 ≤ n → V0 * (1 / 2) ^ (n - 1) ≤ ∑ i ∈ Finset.range n, a i * q ^ i := by
  intro n hn
  induction n, hn using Nat.le_induction with
  | base => simp [ha0]
  | succ n hn ih =>
    rw [Finset.sum_range_succ]
    have h1 : |a n * q ^ n| ≤ V0 * (1 / 2) ^ n := by
      rw [abs_mul, abs_of_pos (pow_pos hq0 n)]
      calc |a n| * q ^ n ≤ (2 ^ n * V0) * q ^ n := by gcongr; exact hab n
        _ = V0 * (2 * q) ^ n := by rw [mul_pow]; ring
        _ ≤ V0 * (1 / 2) ^ n := by
          gcongr
          linarith
    have h2 := neg_abs_le (a n * q ^ n)
    have h3 : V0 * (1 / 2) ^ (n + 1 - 1) = V0 * (1 / 2) ^ (n - 1) - V0 * (1 / 2) ^ n := by
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
      simp only [Nat.add_sub_cancel, pow_succ]
      ring
    rw [h3]
    linarith

theorem four_mul_lt_two_pow (p : ℕ) (hp : 5 ≤ p) : 4 * (p + 1) < 2 ^ p := by
  induction p, hp using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    rw [pow_succ]
    omega


theorem aeval_Q (V : ℤ[X]) (q : ℝ) :
    aeval q ((1 - 2 * X) * V) = (1 - 2 * q) * aeval q V := by
  rw [map_mul, map_sub, map_one, map_mul, aeval_X, map_ofNat]

theorem normHalf_le (p : ℕ) (V : ℤ[X]) (hV0 : 0 < V.coeff 0)
    (hb : ∀ j, |V.coeff j| ≤ 2 ^ j * V.coeff 0) (hQdeg : ((1 - 2 * X) * V).natDegree ≤ p) :
    normHalf ((1 - 2 * X) * V) ≤ 2 * (V.coeff 0 : ℝ) * (p + 1) := by
  unfold normHalf
  have h1 : ∀ i ∈ Finset.range (((1 - 2 * X) * V).natDegree + 1),
      |(((1 - 2 * X) * V).coeff i : ℝ)| * (1 / 2) ^ i ≤ 2 * (V.coeff 0 : ℝ) := by
    intro i _
    have := Q_coeff_bound V hV0 hb i
    have h2 : |(((1 - 2 * X) * V).coeff i : ℝ)| ≤ 2 ^ (i + 1) * (V.coeff 0 : ℝ) := by
      have : ((|((1 - 2 * X) * V).coeff i| : ℤ) : ℝ) ≤ ((2 ^ (i + 1) * V.coeff 0 : ℤ) : ℝ) := by
        exact_mod_cast this
      push_cast at this
      exact this
    calc |(((1 - 2 * X) * V).coeff i : ℝ)| * (1 / 2) ^ i
        ≤ (2 ^ (i + 1) * (V.coeff 0 : ℝ)) * (1 / 2) ^ i := by gcongr
      _ = 2 * (V.coeff 0 : ℝ) := by
        rw [pow_succ, one_div, inv_pow]
        field_simp
  calc ∑ i ∈ Finset.range (((1 - 2 * X) * V).natDegree + 1),
        |(((1 - 2 * X) * V).coeff i : ℝ)| * (1 / 2) ^ i
      ≤ ∑ i ∈ Finset.range (((1 - 2 * X) * V).natDegree + 1), 2 * (V.coeff 0 : ℝ) :=
        Finset.sum_le_sum h1
    _ = (((1 - 2 * X) * V).natDegree + 1 : ℕ) * (2 * (V.coeff 0 : ℝ)) := by simp
    _ ≤ (p + 1 : ℕ) * (2 * (V.coeff 0 : ℝ)) := by
        have : (0 : ℝ) ≤ 2 * (V.coeff 0 : ℝ) := by
          have : (0 : ℝ) < (V.coeff 0 : ℝ) := by exact_mod_cast hV0
          linarith
        gcongr
    _ = 2 * (V.coeff 0 : ℝ) * (p + 1) := by push_cast; ring

theorem escape_bound (p M : ℕ) (hp : 24 ≤ p) (hM : 2 * p ≤ M) (V : ℤ[X]) (hdeg : V.natDegree < p)
    (hV0 : 0 < V.coeff 0) (hb : ∀ j, |V.coeff j| ≤ 2 ^ j * V.coeff 0)
    (hQdeg : ((1 - 2 * X) * V).natDegree ≤ p) (q : ℝ) (hq0 : 0 < q) (hq : q ≤ 1 / 4) :
    RelEscape M q ((1 - 2 * X) * V) := by
  unfold RelEscape
  have hV0r : (0 : ℝ) < V.coeff 0 := by exact_mod_cast hV0
  -- lower bound for V(q)
  have hVq : (V.coeff 0 : ℝ) * (1 / 2) ^ (p - 1) ≤ aeval q V := by
    rw [aeval_eq_sum_range' hdeg]
    have := partial_lower (fun i => (V.coeff i : ℝ)) (V.coeff 0) q hV0r hq0 hq rfl
      (by
        intro i
        have h1 : ((|V.coeff i| : ℤ) : ℝ) ≤ ((2 ^ i * V.coeff 0 : ℤ) : ℝ) := by exact_mod_cast hb i
        push_cast at h1
        exact h1) p (by omega)
    simpa [smul_eq_mul] using this
  have hVpos : 0 < aeval q V := lt_of_lt_of_le (by positivity) hVq
  rw [aeval_Q, abs_of_pos (mul_pos (by linarith) hVpos)]
  have hlow : (V.coeff 0 : ℝ) * (1 / 2) ^ p ≤ (1 - 2 * q) * aeval q V := by
    calc (V.coeff 0 : ℝ) * (1 / 2) ^ p = (1 / 2) * ((V.coeff 0 : ℝ) * (1 / 2) ^ (p - 1)) := by
          obtain ⟨k, rfl⟩ : ∃ k, p = k + 1 := ⟨p - 1, by omega⟩
          simp only [Nat.add_sub_cancel, pow_succ]; ring
      _ ≤ (1 - 2 * q) * aeval q V := by
          apply mul_le_mul (by linarith) hVq (by positivity) (by linarith)
  have hN := normHalf_le p V hV0 hb hQdeg
  have h2q : (2 * q) ^ M / (1 - 2 * q) ≤ 2 * (1 / 2) ^ M := by
    rw [div_le_iff₀ (by linarith)]
    calc (2 * q) ^ M ≤ (1 / 2) ^ M := by gcongr; linarith
      _ ≤ 2 * (1 / 2) ^ M * (1 - 2 * q) := by
        have : (0 : ℝ) < (1 / 2) ^ M := by positivity
        nlinarith
  have hpow : 4 * ((p : ℝ) + 1) < 2 ^ p := by
    have := four_mul_lt_two_pow p (by omega)
    exact_mod_cast this
  have hMp : (1 / 2 : ℝ) ^ M ≤ (1 / 2) ^ p * (1 / 2) ^ p := by
    rw [← pow_add]
    exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
  have hhalf : (0 : ℝ) < (1 / 2) ^ p := by positivity
  have hmul : 4 * ((p : ℝ) + 1) * (1 / 2) ^ p < 1 := by
    have : (1 / 2 : ℝ) ^ p = 1 / 2 ^ p := by rw [one_div, inv_pow, one_div]
    rw [this, mul_one_div, div_lt_one (by positivity)]
    exact hpow
  calc normHalf ((1 - 2 * X) * V) * ((2 * q) ^ M / (1 - 2 * q))
      ≤ (2 * (V.coeff 0 : ℝ) * (p + 1)) * (2 * (1 / 2) ^ M) := by
        apply mul_le_mul hN h2q (div_nonneg (by positivity) (by linarith)) (by positivity)
    _ ≤ (2 * (V.coeff 0 : ℝ) * (p + 1)) * (2 * ((1 / 2) ^ p * (1 / 2) ^ p)) := by
        gcongr
    _ = (V.coeff 0 : ℝ) * (1 / 2) ^ p * (4 * ((p : ℝ) + 1) * (1 / 2) ^ p) := by ring
    _ < (V.coeff 0 : ℝ) * (1 / 2) ^ p * 1 := by
        apply mul_lt_mul_of_pos_left hmul (by positivity)
    _ ≤ (1 - 2 * q) * aeval q V := by linarith

theorem coeff_perDen (h ell n : ℕ) :
    (perDen h ell).coeff n = (if n = 0 then 1 else 0) - (if n = h + ell then 2 ^ h else 0) := by
  unfold perDen
  rw [coeff_sub, coeff_C_mul_X_pow, coeff_one]

theorem degree_perDen (h ell : ℕ) (hp : 0 < h + ell) :
    (perDen h ell).degree = ((h + ell : ℕ) : WithBot ℕ) := by
  unfold perDen
  rw [degree_sub_eq_right_of_degree_lt]
  · rw [degree_C_mul_X_pow _ (by positivity)]
  · rw [degree_C_mul_X_pow _ (by positivity), degree_one]
    exact_mod_cast hp

theorem aeval_perDen (h ell : ℕ) (q : ℝ) :
    aeval q (perDen h ell) = 1 - 2 ^ h * q ^ (h + ell) := by
  unfold perDen
  rw [map_sub, map_one, map_mul, aeval_C, map_pow (aeval q) X, aeval_X]
  simp

theorem normHalf_perDen_le (h ell : ℕ) (hp : 0 < h + ell) :
    normHalf (perDen h ell) ≤ 2 := by
  unfold normHalf
  have hnat : (perDen h ell).natDegree = h + ell :=
    natDegree_eq_of_degree_eq_some (degree_perDen h ell hp)
  rw [hnat]
  have h1 : ∀ i ∈ Finset.range (h + ell + 1),
      |((perDen h ell).coeff i : ℝ)| * (1 / 2) ^ i ≤
        (if i = 0 then (1 : ℝ) else 0) + (if i = h + ell then 2 ^ h * (1 / 2) ^ (h + ell) else 0) := by
    intro i _
    rw [coeff_perDen]
    by_cases h0 : i = 0
    · subst h0
      rw [if_pos rfl, if_neg (by omega), if_pos rfl, if_neg (by omega)]
      simp
    · by_cases hi : i = h + ell
      · subst hi
        rw [if_neg h0, if_pos rfl, if_neg h0, if_pos rfl]
        simp
      · rw [if_neg h0, if_neg hi, if_neg h0, if_neg hi]
        simp
  calc ∑ i ∈ Finset.range (h + ell + 1), |((perDen h ell).coeff i : ℝ)| * (1 / 2) ^ i
      ≤ ∑ i ∈ Finset.range (h + ell + 1),
          ((if i = 0 then (1 : ℝ) else 0) + (if i = h + ell then 2 ^ h * (1 / 2) ^ (h + ell) else 0)) :=
        Finset.sum_le_sum h1
    _ = 1 + 2 ^ h * (1 / 2) ^ (h + ell) := by
        rw [Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.sum_ite_eq']
        simp
    _ ≤ 2 := by
        have : (2 : ℝ) ^ h * (1 / 2) ^ (h + ell) ≤ 1 := by
          rw [pow_add, one_div, inv_pow, inv_pow]
          have h2 : (2 : ℝ) ^ h * ((2 ^ h)⁻¹ * (2 ^ ell)⁻¹) = (2 ^ ell)⁻¹ := by
            field_simp
          rw [h2]
          apply inv_le_one_of_one_le₀
          exact one_le_pow₀ (by norm_num)
        linarith


theorem escape_tail (M : ℕ) (q : ℝ) (hq0 : 0 < q) (hq : q ≤ 1 / 4) :
    (2 * q) ^ M / (1 - 2 * q) ≤ 2 * (1 / 2) ^ M := by
  rw [div_le_iff₀ (by linarith)]
  calc (2 * q) ^ M ≤ (1 / 2) ^ M := by gcongr; linarith
    _ ≤ 2 * (1 / 2) ^ M * (1 - 2 * q) := by
      have : (0 : ℝ) < (1 / 2) ^ M := by positivity
      nlinarith

theorem periodPair_escape (h ell M : ℕ) (hp : 24 ≤ h + ell) (hM : 4 ≤ M) (q : ℝ) (hq0 : 0 < q)
    (hq : q ≤ 1 / 4) : RelEscape M q (perDen h ell) := by
  unfold RelEscape
  rw [aeval_perDen]
  have hN := normHalf_perDen_le h ell (by omega)
  have h1 : (2 : ℝ) ^ h * q ^ (h + ell) ≤ 1 / 2 := by
    calc (2 : ℝ) ^ h * q ^ (h + ell) ≤ 2 ^ h * (1 / 4) ^ (h + ell) := by gcongr
      _ ≤ 2 ^ (h + ell) * (1 / 4) ^ (h + ell) := by
        gcongr
        · norm_num
        · omega
      _ = (1 / 2) ^ (h + ell) := by rw [← mul_pow]; norm_num
      _ ≤ (1 / 2) ^ 1 := pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
      _ = 1 / 2 := by norm_num
  have h2 := escape_tail M q hq0 hq
  have h3 : (1 / 2 : ℝ) ^ M ≤ (1 / 2) ^ 4 :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) hM
  rw [abs_of_pos (by linarith)]
  calc normHalf (perDen h ell) * ((2 * q) ^ M / (1 - 2 * q)) ≤ 2 * (2 * (1 / 2) ^ M) := by
        apply mul_le_mul hN h2 (div_nonneg (by positivity) (by linarith)) (by norm_num)
    _ ≤ 2 * (2 * (1 / 2) ^ 4) := by gcongr
    _ < 1 - 2 ^ h * q ^ (h + ell) := by norm_num; linarith

theorem perNum_coeff_zero (h ell s : ℕ) (hp : 0 < h + ell) : (perNum h ell s).coeff 0 = 1 := by
  rw [coeff_perNum, if_pos hp]
  simp [cSeq]

theorem periodPair_primitive (h ell s : ℕ) (hp : 0 < h + ell) :
    JointPrimitive (perNum h ell s) (perDen h ell) := by
  intro d hd _
  have := hd 0
  rw [perNum_coeff_zero h ell s hp] at this
  exact isUnit_of_dvd_one this

theorem periodPair_degree (h ell s : ℕ) (hp : 0 < h + ell) :
    (perNum h ell s).degree ≤ ((h + ell : ℕ) : WithBot ℕ) ∧
      (perDen h ell).degree ≤ ((h + ell : ℕ) : WithBot ℕ) :=
  ⟨(degree_perNum_lt h ell s).le, (degree_perDen h ell hp).le⟩

theorem periodPair_height (h ell s : ℕ) (hp : 0 < h + ell) :
    jointHeight (perNum h ell s) (perDen h ell) = 2 ^ h := by
  apply le_antisymm
  · apply Finset.sup_le
    intro i _
    apply max_le
    · by_cases hi : i < h + ell
      · rw [coeff_perNum, if_pos hi]
        have := cSeq_le h ell s i hi.le
        simpa using this
      · rw [coeff_perNum, if_neg hi]; simp
    · rw [coeff_perDen]
      have : (1 : ℕ) ≤ 2 ^ h := Nat.one_le_two_pow
      by_cases h0 : i = 0
      · subst h0; rw [if_pos rfl, if_neg (by omega)]; simpa using this
      · by_cases hi : i = h + ell
        · rw [if_neg h0, if_pos hi]; simp
        · rw [if_neg h0, if_neg hi]; simp
  · refine le_trans ?_ (Finset.le_sup (f := fun i => max ((perNum h ell s).coeff i).natAbs
      ((perDen h ell).coeff i).natAbs) (b := h + ell) ?_)
    · refine le_trans ?_ (le_max_right _ _)
      rw [coeff_perDen, if_neg (by omega), if_pos rfl]
      simp
    · rw [Finset.mem_union]
      right
      rw [mem_support_iff, coeff_perDen, if_neg (by omega), if_pos rfl]
      simp

theorem exists_x (h ell : ℕ) (hcop : Nat.Coprime h ell) (hell : 2 ≤ ell) :
    ∃ x : ℕ, Nat.Coprime ell x ∧ ell ∣ h * x + 1 := by
  obtain ⟨m, -, hm⟩ := Nat.exists_mul_mod_eq_one_of_coprime hcop (by omega)
  obtain ⟨k, rfl⟩ : ∃ k, ell = k + 1 := ⟨ell - 1, by omega⟩
  have hq := Nat.div_add_mod (h * m) (k + 1)
  rw [hm] at hq
  set q := h * m / (k + 1)
  have hdvd : (k + 1) ∣ h * (k * m) + 1 := by
    refine ⟨k * q + 1, ?_⟩
    have : h * (k * m) = k * (h * m) := by ring
    rw [this, ← hq]
    ring
  refine ⟨k * m, ?_, hdvd⟩
  apply Nat.Coprime.symm
  rw [Nat.coprime_iff_gcd_eq_one]
  set g := Nat.gcd (k * m) (k + 1)
  have h1 : g ∣ k * m := Nat.gcd_dvd_left _ _
  have h2 : g ∣ k + 1 := Nat.gcd_dvd_right _ _
  have h3 : g ∣ h * (k * m) + 1 := h2.trans hdvd
  have h4 : g ∣ h * (k * m) := Dvd.dvd.mul_left h1 h
  have := (Nat.dvd_add_right h4).1 h3
  exact Nat.dvd_one.1 this


theorem ab_dvd_K (h ell : ℕ) (hcop : Nat.Coprime h ell) :
    (2 ^ h - 1) * (2 ^ ell - 1) ∣ 2 ^ (h * ell) - 1 := by
  have h1 : 2 ^ h - 1 ∣ 2 ^ (h * ell) - 1 := by
    have := Nat.pow_sub_one_gcd_pow_sub_one 2 h (h * ell)
    rw [Nat.gcd_mul_right_right] at this
    rw [← this]
    exact Nat.gcd_dvd_right _ _
  have h2 : 2 ^ ell - 1 ∣ 2 ^ (h * ell) - 1 := by
    have := Nat.pow_sub_one_gcd_pow_sub_one 2 ell (h * ell)
    rw [Nat.gcd_mul_left_right] at this
    rw [← this]
    exact Nat.gcd_dvd_right _ _
  have h3 : Nat.Coprime (2 ^ h - 1) (2 ^ ell - 1) := by
    rw [Nat.coprime_iff_gcd_eq_one, Nat.pow_sub_one_gcd_pow_sub_one]
    rw [Nat.Coprime] at hcop
    rw [hcop]
    norm_num
  exact h3.mul_dvd_of_dvd_of_dvd h1 h2

theorem gcd_one_sub_t (h ell x : ℕ) (hx : Nat.Coprime ell x) :
    Nat.gcd (2 ^ (h * ell) - 1) (2 ^ (h * x) - 1) = 2 ^ h - 1 := by
  rw [Nat.pow_sub_one_gcd_pow_sub_one, Nat.gcd_mul_left, Nat.Coprime] at *
  rw [hx, mul_one]

theorem gcd_one_sub_2t (h ell x : ℕ) (hdx : ell ∣ h * x + 1) :
    Nat.gcd (2 ^ (h * ell) - 1) (2 ^ (h * x + 1) - 1) = 2 ^ ell - 1 := by
  rw [Nat.pow_sub_one_gcd_pow_sub_one]
  congr 1
  have h1 : Nat.Coprime h (h * x + 1) := by simp
  rw [Nat.Coprime.gcd_mul_left_cancel _ h1, Nat.gcd_eq_left hdx]


theorem natAbs_one_sub_pow (e : ℕ) : (1 - 2 ^ e : ℤ).natAbs = 2 ^ e - 1 := by
  have h1 : 1 ≤ 2 ^ e := Nat.one_le_two_pow
  have : (1 - 2 ^ e : ℤ) = -((2 ^ e - 1 : ℕ) : ℤ) := by
    push_cast [Nat.cast_sub h1]; ring
  rw [this, Int.natAbs_neg, Int.natAbs_natCast]

theorem natAbs_one_sub_two_pow (e : ℕ) : (1 - 2 * 2 ^ e : ℤ).natAbs = 2 ^ (e + 1) - 1 := by
  have := natAbs_one_sub_pow (e + 1)
  rw [pow_succ, mul_comm] at this
  exact this

theorem dvd_of_conductor (h ell x : ℕ) (hh : 1 ≤ h) (hell : 2 ≤ ell) (hcop : Nat.Coprime h ell)
    (hx : Nat.Coprime ell x) (hdx : ell ∣ h * x + 1) (P : ℤ)
    (hdiv : ((2 ^ (h * ell) - 1 : ℕ) : ℤ) ∣ P * (1 - 2 ^ (h * x)) * (1 - 2 * 2 ^ (h * x))) :
    ∃ D : ℤ, D * ((2 ^ h - 1) * (2 ^ ell - 1)) = 2 ^ (h * ell) - 1 ∧ D ∣ P := by
  obtain ⟨D, hD⟩ := ab_dvd_K h ell hcop
  have hKcast : (2 ^ (h * ell) - 1 : ℕ) = (2 : ℤ) ^ (h * ell) - 1 := by
    have : 1 ≤ 2 ^ (h * ell) := Nat.one_le_two_pow
    push_cast [Nat.cast_sub this]; ring
  have hacast : (2 ^ h - 1 : ℕ) = (2 : ℤ) ^ h - 1 := by
    have : 1 ≤ 2 ^ h := Nat.one_le_two_pow
    push_cast [Nat.cast_sub this]; ring
  have hbcast : (2 ^ ell - 1 : ℕ) = (2 : ℤ) ^ ell - 1 := by
    have : 1 ≤ 2 ^ ell := Nat.one_le_two_pow
    push_cast [Nat.cast_sub this]; ring
  have hKZ : ((2 : ℤ) ^ (h * ell) - 1) = ((2 : ℤ) ^ h - 1) * ((2 : ℤ) ^ ell - 1) * D := by
    rw [← hKcast, ← hacast, ← hbcast]; exact_mod_cast hD
  refine ⟨D, by rw [hKZ]; ring, ?_⟩
  have hapos : (0 : ℤ) < (2 : ℤ) ^ h - 1 := by
    have : (2 : ℤ) ^ 1 ≤ 2 ^ h := pow_le_pow_right₀ (by norm_num) hh
    linarith
  have hbpos : (0 : ℤ) < (2 : ℤ) ^ ell - 1 := by
    have : (2 : ℤ) ^ 1 ≤ 2 ^ ell := pow_le_pow_right₀ (by norm_num) (by omega)
    linarith
  rw [hKcast] at hdiv
  -- the two gcds
  have g1 : Int.gcd ((2 : ℤ) ^ (h * ell) - 1) (1 - 2 ^ (h * x)) = 2 ^ h - 1 := by
    have := gcd_one_sub_t h ell x hx
    unfold Int.gcd
    rw [natAbs_one_sub_pow]
    rw [← hKcast, Int.natAbs_natCast]
    exact this
  have g2 : Int.gcd ((2 : ℤ) ^ (h * ell) - 1) (1 - 2 * 2 ^ (h * x)) = 2 ^ ell - 1 := by
    have := gcd_one_sub_2t h ell x hdx
    unfold Int.gcd
    rw [natAbs_one_sub_two_pow]
    rw [← hKcast, Int.natAbs_natCast]
    exact this
  -- write X1 = a X1', X2 = b X2'
  obtain ⟨X1, hX1⟩ : ((2 : ℤ) ^ h - 1) ∣ (1 - 2 ^ (h * x)) := by
    have := Int.gcd_dvd_right ((2 : ℤ) ^ (h * ell) - 1) (1 - 2 ^ (h * x))
    rw [g1, hacast] at this
    exact this
  obtain ⟨X2, hX2⟩ : ((2 : ℤ) ^ ell - 1) ∣ (1 - 2 * 2 ^ (h * x)) := by
    have := Int.gcd_dvd_right ((2 : ℤ) ^ (h * ell) - 1) (1 - 2 * 2 ^ (h * x))
    rw [g2, hbcast] at this
    exact this
  have hanat : (((2 : ℤ) ^ h - 1).natAbs) = 2 ^ h - 1 := by
    rw [← hacast, Int.natAbs_natCast]
  have hbnat : (((2 : ℤ) ^ ell - 1).natAbs) = 2 ^ ell - 1 := by
    rw [← hbcast, Int.natAbs_natCast]
  have c1 : IsCoprime (D : ℤ) X1 := by
    have h1 : Int.gcd (((2 : ℤ) ^ h - 1) * (((2 : ℤ) ^ ell - 1) * D)) (((2 : ℤ) ^ h - 1) * X1) =
        2 ^ h - 1 := by
      rw [← hX1, ← g1]
      congr 1
      rw [hKZ]; ring
    rw [Int.gcd_mul_left, hanat] at h1
    have h2 : Int.gcd (((2 : ℤ) ^ ell - 1) * D) X1 = 1 := by
      have hpos : 0 < 2 ^ h - 1 := by
        have : 1 < 2 ^ h := Nat.one_lt_two_pow (by omega)
        omega
      exact (Nat.mul_left_cancel hpos (by rw [mul_one]; exact h1))
    have h3 : IsCoprime (((2 : ℤ) ^ ell - 1) * D) X1 := Int.isCoprime_iff_gcd_eq_one.2 h2
    exact h3.of_mul_left_right
  have c2 : IsCoprime (D : ℤ) X2 := by
    have h1 : Int.gcd (((2 : ℤ) ^ ell - 1) * (((2 : ℤ) ^ h - 1) * D)) (((2 : ℤ) ^ ell - 1) * X2) =
        2 ^ ell - 1 := by
      rw [← hX2, ← g2]
      congr 1
      rw [hKZ]; ring
    rw [Int.gcd_mul_left, hbnat] at h1
    have h2 : Int.gcd (((2 : ℤ) ^ h - 1) * D) X2 = 1 := by
      have hpos : 0 < 2 ^ ell - 1 := by
        have : 1 < 2 ^ ell := Nat.one_lt_two_pow (by omega)
        omega
      exact (Nat.mul_left_cancel hpos (by rw [mul_one]; exact h1))
    have h3 : IsCoprime (((2 : ℤ) ^ h - 1) * D) X2 := Int.isCoprime_iff_gcd_eq_one.2 h2
    exact h3.of_mul_left_right
  -- cancel
  have hdiv2 : ((2 : ℤ) ^ h - 1) * ((2 : ℤ) ^ ell - 1) * D ∣
      P * (((2 : ℤ) ^ h - 1) * X1) * (((2 : ℤ) ^ ell - 1) * X2) := by
    rw [← hKZ, ← hX1, ← hX2]; exact hdiv
  have hdiv3 : (D : ℤ) ∣ P * X1 * X2 := by
    have : ((2 : ℤ) ^ h - 1) * ((2 : ℤ) ^ ell - 1) * D ∣
        ((2 : ℤ) ^ h - 1) * ((2 : ℤ) ^ ell - 1) * (P * X1 * X2) := by
      convert hdiv2 using 1; ring
    exact (mul_dvd_mul_iff_left (mul_pos hapos hbpos).ne').1 this
  exact c1.dvd_of_dvd_mul_right (c2.dvd_of_dvd_mul_right hdiv3)

theorem cSeq_two_pow (b : ℕ → ℕ) (i : ℕ) : ∃ k, cSeq b i = 2 ^ k := by
  induction i with
  | zero => exact ⟨0, rfl⟩
  | succ n ih =>
    obtain ⟨k, hk⟩ := ih
    exact ⟨b n + k, by simp only [cSeq]; rw [hk, pow_add]⟩

theorem row_PBQ_int (h ell s M L : ℕ) (U V : ℤ[X]) (κ : ℚ)
    (hline : V.map (Int.castRingHom ℚ) * Cq h ell s - U.map (Int.castRingHom ℚ) * Bq h ell =
      C κ * X ^ M) (hκ : κ = 2 ^ h * (U.coeff L : ℚ)) :
    (V - U) * perDen h ell - (1 - 2 * X) * V * perNum h ell s =
      C (2 ^ h * U.coeff L) * X ^ M := by
  have e := row_PBQ h ell s M U V κ hline
  apply Polynomial.map_injective (Int.castRingHom ℚ) (RingHom.injective_int _)
  rw [← perDen_map] at e
  simp only [Polynomial.map_mul, Polynomial.map_sub, Polynomial.map_one, Polynomial.map_pow,
    Polynomial.map_X, Polynomial.map_ofNat, Polynomial.map_C]
  rw [e, hκ]
  simp


theorem isUnit_two_zmod (K n : ℕ) (hK : (2 : ZMod K) ^ n = 1) (hn : 1 ≤ n) :
    IsUnit (2 : ZMod K) := by
  refine IsUnit.of_mul_eq_one (2 ^ (n - 1)) ?_
  rw [← pow_succ']
  rw [Nat.sub_add_cancel hn]
  exact hK

theorem per_id1' (h ell : ℕ) :
    (1 - X) * (1 - 2 * X) * perNum h ell 0 =
      X * (1 - 2 ^ h * X ^ h) + (1 - 2 * X) * (1 - 2 ^ h * X ^ (h + ell)) := by
  have := per_id1 h ell
  have h2 : (C (2 ^ h : ℤ) : ℤ[X]) = 2 ^ h := by simp
  unfold perDen at this
  rw [h2] at this
  exact this

theorem conductor_zmod (h ell s M L K x : ℕ) (hh : 1 ≤ h) (hell : 1 ≤ ell)
    (hK : (2 : ZMod K) ^ (h * ell) = 1) (hdx : ell ∣ h * x + 1) (U V : ℤ[X])
    (id11 : (V - U) * (1 - 2 ^ h * X ^ (h + ell)) - (1 - 2 * X) * V * perNum h ell s =
      2 ^ h * C (U.coeff L) * X ^ M) :
    ((((1 - 2 ^ (h * x)) * (1 - 2 * 2 ^ (h * x)) * U.coeff L : ℤ)) : ZMod K) = 0 := by
  set τ : ZMod K := 2 ^ (h * x) with hτ
  have u2 : IsUnit (2 : ZMod K) := isUnit_two_zmod K (h * ell) hK (by nlinarith)
  have F2 : τ ^ ell = 1 := by
    rw [hτ, ← pow_mul, show h * x * ell = h * ell * x by ring, pow_mul, hK, one_pow]
  have F3 : (2 : ZMod K) ^ h * τ ^ h = 1 := by
    obtain ⟨w, hw⟩ := hdx
    rw [hτ, ← pow_mul, ← pow_add, show h + h * x * h = h * (h * x + 1) by ring, hw,
      show h * (ell * w) = h * ell * w by ring, pow_mul, hK, one_pow]
  set ψ : ℤ[X] →+* ZMod K := Polynomial.eval₂RingHom (Int.castRingHom (ZMod K)) τ with hψ
  have hψX : ψ X = τ := by simp [hψ]
  have hψC : ∀ a : ℤ, ψ (C a) = (a : ZMod K) := by intro a; simp [hψ]
  have id1 := congrArg ψ (per_id1' h ell)
  have id2 := congrArg ψ (perNum_rot h ell s)
  have id3 := congrArg ψ id11
  have hB : (1 : ZMod K) - 2 ^ h * τ ^ (h + ell) = 0 := by
    rw [pow_add, ← mul_assoc, F3, one_mul, F2]; simp
  have hC : (1 : ZMod K) - 2 ^ h * τ ^ h = 0 := by rw [F3]; simp
  have hBψ : ψ (perDen h ell) = 0 := by
    rw [perDen, map_sub, map_one, map_mul, hψC, map_pow ψ, hψX]
    push_cast
    exact hB
  simp only [map_mul, map_sub, map_add, map_one, map_pow, map_ofNat, hψX, hψC, map_natCast,
    hB, hC, hBψ] at id1 id2 id3
  obtain ⟨k, hk⟩ := cSeq_two_pow (perWord h ell 0) s
  have hcs : ((cz h ell s : ℕ) : ZMod K) = 2 ^ k := by
    have : cz h ell s = 2 ^ k := hk
    rw [this]; push_cast; rfl
  have hτu : IsUnit τ := u2.pow _
  have hW : IsUnit ((2 : ZMod K) ^ h * τ ^ M * (2 ^ k) * τ ^ s) :=
    ((((u2.pow h).mul (hτu.pow M)).mul (u2.pow k)).mul (hτu.pow s))
  have hJ : (1 - τ) * (1 - 2 * τ) * ψ (perNum h ell 0) = 0 := by rw [id1]; ring
  rw [hcs] at id2
  have hA : (2 : ZMod K) ^ k * τ ^ s * ψ (perNum h ell s) = ψ (perNum h ell 0) := by
    rw [← id2]; ring
  have key : ((2 : ZMod K) ^ h * τ ^ M * (2 ^ k) * τ ^ s) *
      ((1 - τ) * (1 - 2 * τ) * (U.coeff L : ZMod K)) = 0 := by
    calc ((2 : ZMod K) ^ h * τ ^ M * (2 ^ k) * τ ^ s) *
          ((1 - τ) * (1 - 2 * τ) * (U.coeff L : ZMod K))
        = ((1 - τ) * (1 - 2 * τ)) * (2 ^ k * τ ^ s) * (2 ^ h * (U.coeff L : ZMod K) * τ ^ M) := by
          ring
      _ = ((1 - τ) * (1 - 2 * τ)) * (2 ^ k * τ ^ s) *
            (-(1 - 2 * τ) * ψ V * ψ (perNum h ell s)) := by rw [← id3]; ring
      _ = -(1 - 2 * τ) * ψ V * (((1 - τ) * (1 - 2 * τ)) * ((2 ^ k * τ ^ s) * ψ (perNum h ell s))) := by
          ring
      _ = 0 := by rw [hA, hJ]; ring
  have := hW.mul_right_eq_zero.1 key
  push_cast
  rw [← hτ]
  exact this


theorem conductor_dvd (h ell s M L : ℕ) (hh : 1 ≤ h) (hell : 2 ≤ ell) (hcop : Nat.Coprime h ell)
    (U V : ℤ[X])
    (id11 : (V - U) * perDen h ell - (1 - 2 * X) * V * perNum h ell s =
      C (2 ^ h * U.coeff L) * X ^ M) :
    ∃ D : ℤ, D * ((2 ^ h - 1) * (2 ^ ell - 1)) = 2 ^ (h * ell) - 1 ∧ D ∣ U.coeff L := by
  obtain ⟨x, hx, hdx⟩ := exists_x h ell hcop hell
  have hK : (2 : ZMod (2 ^ (h * ell) - 1)) ^ (h * ell) = 1 := by
    have h1 : 1 ≤ 2 ^ (h * ell) := Nat.one_le_two_pow
    have h2 : ((2 ^ (h * ell) - 1 : ℕ) : ZMod (2 ^ (h * ell) - 1)) = 0 := ZMod.natCast_self _
    rw [Nat.cast_sub h1] at h2
    push_cast at h2
    exact sub_eq_zero.1 h2
  have h2 : (2 : ℤ[X]) ^ h = C (2 ^ h : ℤ) := by simp
  have e1 : perDen h ell = 1 - 2 ^ h * X ^ (h + ell) := by unfold perDen; rw [h2]
  have e2 : (C (2 ^ h * U.coeff L) : ℤ[X]) = 2 ^ h * C (U.coeff L) := by rw [C_mul, h2]
  rw [e1, e2] at id11
  have id11' := id11
  have hz := conductor_zmod h ell s M L (2 ^ (h * ell) - 1) x hh (by omega) hK hdx U V id11'
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at hz
  refine dvd_of_conductor h ell x hh hell hcop hx hdx (U.coeff L) ?_
  convert hz using 1
  ring

theorem le_jointHeight (P Q : ℤ[X]) (i : ℕ) (hi : P.coeff i ≠ 0) :
    (P.coeff i).natAbs ≤ jointHeight P Q := by
  unfold jointHeight
  refine le_trans (le_max_left _ ((Q.coeff i).natAbs)) ?_
  exact Finset.le_sup (f := fun i => max (P.coeff i).natAbs (Q.coeff i).natAbs) (b := i)
    (Finset.mem_union_left _ (mem_support_iff.2 hi))

theorem conductor_gt (h ell : ℕ) (hh : 2 ≤ h) (hell : 2 ≤ ell) (D PL : ℤ)
    (hD : D * ((2 ^ h - 1) * (2 ^ ell - 1)) = 2 ^ (h * ell) - 1) (hdvd : D ∣ PL) (hne : PL ≠ 0) :
    2 ^ (h * ell - h - ell) < PL.natAbs := by
  have hp : h + ell ≤ h * ell := by nlinarith
  obtain ⟨N, hN⟩ : ∃ N, h * ell = N + (h + ell) := ⟨h * ell - (h + ell), by omega⟩
  have hNe : h * ell - h - ell = N := by omega
  rw [hNe]
  have hA : (4 : ℤ) ≤ 2 ^ h := by
    calc (4 : ℤ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ h := pow_le_pow_right₀ (by norm_num) hh
  have hB : (4 : ℤ) ≤ 2 ^ ell := by
    calc (4 : ℤ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ ell := pow_le_pow_right₀ (by norm_num) hell
  have hN1 : (1 : ℤ) ≤ 2 ^ N := one_le_pow₀ (by norm_num)
  have hK : (2 : ℤ) ^ (h * ell) = 2 ^ N * (2 ^ h * 2 ^ ell) := by
    rw [hN, pow_add, pow_add]
  have hab : (0 : ℤ) < (2 ^ h - 1) * (2 ^ ell - 1) := by nlinarith
  have hDpos : 0 < D := by
    by_contra hneg
    push Not at hneg
    have : D * ((2 ^ h - 1) * (2 ^ ell - 1)) ≤ 0 := by nlinarith
    have h3 : (1 : ℤ) < 2 ^ (h * ell) := by
      rw [hK]; nlinarith
    linarith
  have hDgt : (2 : ℤ) ^ N < D := by
    by_contra hle
    push Not at hle
    have : D * ((2 ^ h - 1) * (2 ^ ell - 1)) ≤ 2 ^ N * ((2 ^ h - 1) * (2 ^ ell - 1)) :=
      mul_le_mul_of_nonneg_right hle hab.le
    rw [hD, hK] at this
    nlinarith
  have hle : D.natAbs ≤ PL.natAbs := Nat.le_of_dvd (Int.natAbs_pos.2 hne) (Int.natAbs_dvd_natAbs.2 hdvd)
  have : (2 : ℤ) ^ N < (D.natAbs : ℤ) := by rw [Int.natCast_natAbs, abs_of_pos hDpos]; exact hDgt
  have h4 : 2 ^ N < D.natAbs := by exact_mod_cast this
  omega

theorem cop_plus4 (j : ℕ) : Nat.Coprime (2 * j + 1) (2 * j + 1 + 4) := by
  have h2 : Nat.Coprime (2 * j + 1) 2 := by simp
  have h4 : Nat.Coprime (2 * j + 1) 4 := by simpa using h2.pow_right 2
  simpa using h4

/-- Facts on `h, ell` as functions of the period `p`. -/
theorem hell_facts (p : ℕ) (hp : 24 ≤ p) :
    let h := if p % 2 = 1 then (p - 1) / 2 else if p % 4 = 0 then p / 2 - 1 else p / 2 - 2
    2 ≤ h ∧ 2 ≤ p - h ∧ h + (p - h) = p ∧ Nat.Coprime h (p - h) ∧
      p * p ≤ 4 * (h * (p - h)) + 16 := by
  intro h
  by_cases h1 : p % 2 = 1
  · obtain ⟨k, rfl⟩ : ∃ k, p = 2 * k + 1 := ⟨p / 2, by omega⟩
    have hh : h = k := by simp only [h]; rw [if_pos h1]; omega
    rw [hh]
    have : 2 * k + 1 - k = k + 1 := by omega
    rw [this]
    refine ⟨by omega, by omega, by omega, by simp, by nlinarith⟩
  · by_cases h2 : p % 4 = 0
    · obtain ⟨k, rfl⟩ : ∃ k, p = 4 * k := ⟨p / 4, by omega⟩
      have hh : h = 2 * (k - 1) + 1 := by simp only [h]; rw [if_neg h1, if_pos h2]; omega
      rw [hh]
      refine ⟨by omega, by omega, by omega, ?_, ?_⟩
      · have : 4 * k - (2 * (k - 1) + 1) = 2 * (k - 1) + 1 + 2 := by omega
        rw [this]; simp
      · obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
        have : 4 * (m + 1) - (2 * (m + 1 - 1) + 1) = 2 * m + 3 := by omega
        rw [this]
        simp only [Nat.add_sub_cancel]
        nlinarith
    · obtain ⟨k, rfl⟩ : ∃ k, p = 4 * k + 2 := ⟨p / 4, by omega⟩
      have hh : h = 2 * (k - 1) + 1 := by simp only [h]; rw [if_neg h1, if_neg h2]; omega
      rw [hh]
      refine ⟨by omega, by omega, by omega, ?_, ?_⟩
      · have : 4 * k + 2 - (2 * (k - 1) + 1) = 2 * (k - 1) + 1 + 4 := by omega
        rw [this]; exact cop_plus4 _
      · obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
        have : 4 * (m + 1) + 2 - (2 * (m + 1 - 1) + 1) = 2 * m + 5 := by omega
        rw [this]
        simp only [Nat.add_sub_cancel]
        nlinarith

theorem win_arith (M : ℕ) (hM : 64 ≤ M) :
    winL M + winP M = M ∧ 2 * winP M ≤ M ∧ winP M ≤ winL M ∧ 24 ≤ winP M ∧
      3 * M ≤ 8 * winP M ∧ winH M + winEll M = winP M ∧ 2 ≤ winH M ∧ 2 ≤ winEll M ∧
      Nat.Coprime (winH M) (winEll M) ∧
      winP M * winP M ≤ 4 * (winH M * winEll M) + 16 := by
  have hL : winL M + winP M = M := by unfold winP winL; omega
  have h2p : 2 * winP M ≤ M := by unfold winP winL; omega
  have hpL : winP M ≤ winL M := by unfold winP winL; omega
  have h24 : 24 ≤ winP M := by unfold winP winL; omega
  have h38 : 3 * M ≤ 8 * winP M := by unfold winP winL; omega
  obtain ⟨a1, a2, a3, a4, a5⟩ := hell_facts (winP M) h24
  have e : winH M = (if winP M % 2 = 1 then (winP M - 1) / 2
      else if winP M % 4 = 0 then winP M / 2 - 1 else winP M / 2 - 2) := rfl
  have e2 : winEll M = winP M - winH M := rfl
  rw [← e] at a1 a2 a3 a4 a5
  rw [← e2] at a2 a4 a5
  exact ⟨hL, h2p, hpL, h24, h38, a3, a1, a2, a4, a5⟩

theorem periodPair_holds (M s : ℕ) (hM : 64 ≤ M) : PeriodPair M s := by
  obtain ⟨hL, h2p, hpL, h24, h38, hsum, hh, hell, hcop, hpp⟩ := win_arith M hM
  have hp : 0 < winH M + winEll M := by omega
  refine ⟨periodPair_primitive _ _ s hp, ?_, ?_, periodPair_height _ _ s hp, ?_⟩
  · rw [← hsum]; exact (periodPair_degree _ _ s hp).1
  · rw [← hsum]; exact (periodPair_degree _ _ s hp).2
  · intro q hq0 hq
    exact periodPair_escape _ _ M (by omega) (by omega) q hq0 hq

theorem good_exists (M : ℕ) (hM : 64 ≤ M) :
    ∃ s < winP M, (∃ U V P Q : ℤ[X], IsRow M s U V P Q ∧
      (∃ D : ℤ, D * ((2 ^ winH M - 1) * (2 ^ winEll M - 1)) = 2 ^ (winH M * winEll M) - 1 ∧
        D ∣ P.coeff (winL M)) ∧
      P.coeff (winL M) ≠ 0 ∧ 2 ^ (winH M * winEll M - winH M - winEll M) < jointHeight P Q) ∧
      PeriodPair M s := by
  obtain ⟨hL, h2p, hpL, h24, h38, hsum, hh, hell, hcop, hpp⟩ := win_arith M hM
  obtain ⟨s, hs, U, V, hfin, hmem, hprim, hV0, hVb, hVdeg, hUdeg, hUL, κ, hκ, hline, hκU⟩ :=
    exists_integral_row (winH M) (winEll M) M (winL M) (by omega) (by omega)
      (by omega) (by omega)
  rw [hsum] at hs hfin hmem hVdeg
  have hp : 0 < winH M + winEll M := by omega
  have hLp : winH M + winEll M ≤ winL M := by omega
  have hdeg := row_degrees (winP M) (winL M) (by omega) hpL U V hVdeg hUdeg hUL
  have hQdeg' : ((1 - 2 * X) * V).natDegree ≤ winP M := natDegree_le_of_degree_le hdeg.2
  have hid := row_PBQ_int (winH M) (winEll M) s M (winL M) U V κ hline hκU
  obtain ⟨D, hD, hDdvd⟩ := conductor_dvd (winH M) (winEll M) s M (winL M) (by omega) hell hcop U V hid
  have hVL : V.coeff (winL M) = 0 := coeff_eq_zero_of_natDegree_lt (by omega)
  have hPL : (V - U).coeff (winL M) = -U.coeff (winL M) := by rw [coeff_sub, hVL]; ring
  have hPLne : (V - U).coeff (winL M) ≠ 0 := by rw [hPL]; exact neg_ne_zero.2 hUL
  refine ⟨s, hs, ⟨U, V, V - U, (1 - 2 * X) * V, ?_, ⟨D, hD, ?_⟩, hPLne, ?_⟩,
    periodPair_holds M s hM⟩
  · refine ⟨hfin, hmem, hprim, hV0, hVb, rfl, rfl, jointPrimitive_PQ U V hprim, ?_, hdeg.1, hdeg.2, ?_,
      ?_, ?_⟩
    · have := row_coprime (winH M) (winEll M) s M U V κ hκ hV0 hline
      exact this
    · have := row_dvd (winH M) (winEll M) s M (winL M) (by omega) U V (by rw [hsum]; exact hmem)
      exact this
    · exact cone_bound V hV0 hVb
    · intro q hq0 hq
      exact escape_bound (winP M) M h24 h2p V hVdeg hV0 hVb hQdeg' q hq0 hq
  · rw [hPL]; exact (dvd_neg).2 hDdvd
  · have := conductor_gt (winH M) (winEll M) hh hell D _ hD (by rw [hPL]; exact (dvd_neg).2 hDdvd) hPLne
    exact lt_of_lt_of_le this (le_jointHeight _ _ _ hPLne)

theorem two_d_sq (n : ℕ) (hn : 9 ≤ n) : 2 * (n + 6) ^ 2 ≤ 2 ^ n := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    have : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
    rw [this]
    nlinarith

theorem scaleM_big (n : ℕ) (hn : 9 ≤ n) : 32 * (n + 6) ≤ scaleM n := by
  have h1 : (16 * 2 ^ n : ℝ) / (n + 6 : ℕ) ≤ (scaleM n : ℝ) := by
    unfold scaleM scaleD
    exact Nat.le_ceil _
  have h2 : (2 * (n + 6) ^ 2 : ℝ) ≤ 2 ^ n := by exact_mod_cast two_d_sq n hn
  have h3 : (32 * (n + 6 : ℝ)) ≤ (16 * 2 ^ n : ℝ) / (n + 6 : ℕ) := by
    rw [le_div_iff₀ (by positivity)]
    push_cast
    nlinarith
  have : (32 * (n + 6) : ℝ) ≤ (scaleM n : ℝ) := by
    refine h3.trans ?_
    exact h1
  exact_mod_cast this

theorem afford_le (c : ℝ) : ∃ n₀ : ℕ, ∀ n ≥ n₀, 64 ≤ scaleM n ∧
    affordCap c n (scaleM n) ≤
      (2 : ℝ) ^ (winH (scaleM n) * winEll (scaleM n) - winH (scaleM n) - winEll (scaleM n)) := by
  obtain ⟨n₀, hn₀⟩ : ∃ n₀ : ℕ, 9 ≤ n₀ ∧ 200 * (|c| + 2) ≤ 32 * n₀ := by
    refine ⟨max 9 (⌈200 * (|c| + 2) / 32⌉₊), le_max_left _ _, ?_⟩
    have h1 : 200 * (|c| + 2) / 32 ≤ (⌈200 * (|c| + 2) / 32⌉₊ : ℝ) := Nat.le_ceil _
    have h2 : (⌈200 * (|c| + 2) / 32⌉₊ : ℝ) ≤ (max 9 (⌈200 * (|c| + 2) / 32⌉₊) : ℕ) := by
      exact_mod_cast le_max_right _ _
    linarith
  refine ⟨n₀, fun n hn => ?_⟩
  have hn9 : 9 ≤ n := by omega
  have hbig := scaleM_big n hn9
  set M := scaleM n with hMdef
  have hM64 : 64 ≤ M := by omega
  refine ⟨hM64, ?_⟩
  obtain ⟨hL, h2p, hpL, h24, h38, hsum, hh, hell, hcop, hpp⟩ := win_arith M hM64
  set p := winP M with hp
  set h := winH M with hhdef
  set ell := winEll M with helldef
  have hhl : h + ell ≤ h * ell := by nlinarith
  have hE : ((h * ell - h - ell : ℕ) : ℝ) = (h : ℝ) * ell - p := by
    rw [show h * ell - h - ell = h * ell - (h + ell) by omega, Nat.cast_sub hhl]
    push_cast
    rw [← hsum]; push_cast; ring
  have hMr : (200 * (|c| + 2) : ℝ) ≤ 32 * n := by exact_mod_cast hn₀.2 |>.trans (by exact_mod_cast Nat.mul_le_mul_left 32 hn)
  have hMn : (32 * (n + 6) : ℝ) ≤ M := by exact_mod_cast hbig
  have hMc : (200 * (|c| + 2) : ℝ) ≤ M := by nlinarith
  have hdM : ((n + 6 : ℕ) : ℝ) * 32 ≤ M := by push_cast; linarith
  have hpr : (3 : ℝ) * M ≤ 8 * p := by exact_mod_cast h38
  have hppr : (p : ℝ) * p ≤ 4 * ((h : ℝ) * ell) + 16 := by exact_mod_cast hpp
  have hpM : (p : ℝ) ≤ M := by
    have : p ≤ M := by omega
    exact_mod_cast this
  have hEr : 9 * (M : ℝ) ^ 2 / 256 - M - 4 ≤ (h : ℝ) * ell - p := by nlinarith
  -- logs
  have hl2 : (1 / 2 : ℝ) ≤ Real.log 2 := by
    have := Real.log_two_gt_d9; norm_num at this ⊢; linarith
  have hl3 : Real.log 3 ≤ 2 * Real.log 2 := by
    have : Real.log 3 ≤ Real.log 4 := Real.log_le_log (by norm_num) (by norm_num)
    have h4 : Real.log 4 = 2 * Real.log 2 := by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
    linarith
  have hpos : 0 < affordCap c n M := by unfold affordCap; positivity
  rw [← Real.log_le_log_iff hpos (by positivity), Real.log_pow, hE]
  unfold affordCap
  rw [Real.log_mul (by positivity) (Real.exp_pos _).ne', Real.log_rpow (by positivity),
    Real.log_exp, Real.log_pow]
  have hMpos : (0 : ℝ) ≤ M := by positivity
  have hd : (scaleD n : ℝ) = n + 6 := by unfold scaleD; push_cast; ring
  have hd32 : (scaleD n : ℝ) * 32 ≤ M := by rw [hd]; push_cast at hdM; linarith
  have hdpos : (0 : ℝ) ≤ scaleD n := by positivity
  set l := Real.log 2 with hl
  have hlpos : 0 < l := by linarith
  have habs : c * M ≤ |c| * M := mul_le_mul_of_nonneg_right (le_abs_self c) hMpos
  have habs2 : |c| * M ≤ 2 * |c| * l * M := by
    have : (0 : ℝ) ≤ |c| * M := by positivity
    nlinarith
  have step1 : (M : ℝ) / 4 * (scaleD n * Real.log 3) ≤ (M : ℝ) / 4 * (scaleD n * (2 * l)) := by
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    exact mul_le_mul_of_nonneg_left hl3 hdpos
  have step2 : (M : ℝ) / 4 * (scaleD n * (2 * l)) ≤ (M : ℝ) * M / 64 * l := by
    have : (M : ℝ) / 4 * (scaleD n * (2 * l)) = (M : ℝ) * (scaleD n * 32) / 64 * l := by ring
    rw [this]
    have : (M : ℝ) * (scaleD n * 32) ≤ M * M := mul_le_mul_of_nonneg_left hd32 hMpos
    have h3 : (M : ℝ) * (scaleD n * 32) / 64 ≤ M * M / 64 := by linarith
    exact mul_le_mul_of_nonneg_right h3 hlpos.le
  have step3 : (M : ℝ) * M / 64 + 2 * |c| * M ≤ 9 * (M : ℝ) ^ 2 / 256 - M - 4 := by
    have hc0 : 0 ≤ |c| := abs_nonneg c
    nlinarith
  have step4 : ((M : ℝ) * M / 64 + 2 * |c| * M) * l ≤ (9 * (M : ℝ) ^ 2 / 256 - M - 4) * l :=
    mul_le_mul_of_nonneg_right step3 hlpos.le
  have step5 : (9 * (M : ℝ) ^ 2 / 256 - M - 4) * l ≤ ((h : ℝ) * ell - p) * l :=
    mul_le_mul_of_nonneg_right hEr hlpos.le
  nlinarith

theorem good_of_le (M : ℕ) (hM : 64 ≤ M) (T : ℝ)
    (hT : T ≤ (2 : ℝ) ^ (winH M * winEll M - winH M - winEll M)) : Good M T := by
  obtain ⟨s, hs, ⟨U, V, P, Q, hrow, hD, hne, hlt⟩, hper⟩ := good_exists M hM
  refine ⟨s, hs, ⟨U, V, P, Q, hrow, hD, hne, ?_⟩, hper⟩
  have : (2 : ℝ) ^ (winH M * winEll M - winH M - winEll M) < (jointHeight P Q : ℝ) := by
    exact_mod_cast hlt
  exact lt_of_le_of_lt hT this

theorem claim : statement := by
  refine ⟨fun M hM => ?_, fun c => ?_⟩
  · obtain ⟨hL, h2p, hpL, h24, h38, hsum, hh, hell, hcop, hpp⟩ := win_arith M hM
    exact ⟨⟨hcop, hh, hell, hsum⟩, good_of_le M hM _ le_rfl⟩
  · obtain ⟨n₀, hn₀⟩ := afford_le c
    exact ⟨n₀, fun n hn => good_of_le _ (hn₀ n hn).1 _ (hn₀ n hn).2⟩

end Collatz.L755
