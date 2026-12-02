/-
Collatz/G1Tower/L3444_ParameterPolynomialSuppliers/Proof.lean -- proof of
claim L3444.

Wiki claim: wiki/theory/g1_tower/L3444_parameter_polynomial_suppliers (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The bank: splitting the reset bank into even and odd indices identifies
  its terms with the two exponent sequences of `F`, so `F(h) = -2187 rho`
  (`sparse`, `f_split`, `bank_even`, `bank_odd`, `bank_sum`).
* Approximants: Siegel's lemma gives a bounded integer coefficient vector
  for `Q`, truncating `Q F` gives `P`, and when both vanish at `h` Gauss's
  lemma divides out `6561 X - 256` keeping the cancellation and the bounds
  (`small_vector`, `basic_approx`, `divisorPoly`, `divisor_primitive`,
  `cancel_divisor`, `normalized_approx`).
* Precision and margin: clearing denominators gives the integers, the
  2-adic tail bound gives precision `8 L`, and
  `K <= 2^(33 + 25 floor(sqrt L))` gives the diverging margin; primitive
  division keeps it since `2^(v_2 g) <= |g|` (`scaled`, `scaled_height`,
  `prec_of_norm`, `suppliers`, `primitive`, `K_bound`, `height_bound`,
  `margins`).
* Irrationality and control: the digit recurrence telescopes to `-2187` in
  the 2-adic numbers while its real sum is positive, which rules out a
  rational value; for `D > 20` the cleared control evaluation is divisible
  by `2^(8 L)` and smaller in absolute value, so it vanishes (`digit_tel`,
  `digit_padic`, `digit_real`, `not_rational`, `control_size`,
  `control_pairs`).
-/
import Collatz.G1Tower.L3444_ParameterPolynomialSuppliers.Statement

open Polynomial Finset Filter
open scoped Topology BigOperators

namespace Collatz.L3444
open Collatz Collatz.L3444
noncomputable section
set_option maxHeartbeats 800000

private def term {R S : Type*} [CommRing R] [CommRing S] (φ : R →+* S) (x : S)
    (s : PowerSeries R) (i : ℕ) : S := φ (PowerSeries.coeff i s) * x ^ i

private noncomputable def value {R S : Type*} [CommRing R] [NormedCommRing S]
    (φ : R →+* S) (x : S) (s : PowerSeries R) := ∑' i, term φ x s i

private theorem value_mul {R S : Type*} [CommRing R] [NormedCommRing S] [CompleteSpace S]
    (φ : R →+* S) (x : S) (f g : PowerSeries R)
    (hf : Summable fun i => ‖term φ x f i‖) (hg : Summable fun i => ‖term φ x g i‖) :
    value φ x (f * g) = value φ x f * value φ x g := by
  unfold value
  rw [tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hf hg]
  apply tsum_congr
  intro n
  simp only [term, PowerSeries.coeff_mul, map_sum, map_mul, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro ij hij
  have hij' : ij.1 + ij.2 = n := by simpa using hij
  rw [← hij', pow_add]
  ring

private theorem poly_sumNorm {R S : Type*} [CommRing R] [NormedCommRing S]
    (φ : R →+* S) (x : S) (p : R[X]) :
    Summable fun i => ‖term φ x (p : PowerSeries R) i‖ := by
  apply summable_of_ne_finset_zero (s := p.support)
  intro i hi
  simp [term, Polynomial.notMem_support_iff.mp hi]

private theorem value_poly {R S : Type*} [CommRing R] [NormedCommRing S]
    (φ : R →+* S) (x : S) (p : R[X]) : value φ x (p : PowerSeries R) = p.eval₂ φ x := by
  rw [value, tsum_eq_sum (s := p.support), eval₂_eq_sum]
  · simp [term, Polynomial.sum]
  · intro i hi
    simp [term, Polynomial.notMem_support_iff.mp hi]

private abbrev hh : ℚ_[2] := (hPar : ℚ_[2])

private theorem norm_h : ‖hh‖ = (2 : ℝ)⁻¹ ^ 8 := by
  have h1 : ‖(6561 : ℚ_[2])‖ = 1 := Padic.norm_natCast_eq_one_iff.mpr (by decide : Nat.Coprime 2 6561)
  have h2 : ‖(2 : ℚ_[2])‖ = (2 : ℝ)⁻¹ := Padic.norm_p
  have he : hh = (2 : ℚ_[2]) ^ 8 / 6561 := by norm_num [hh, hPar]
  rw [he, norm_div, norm_pow, h1, h2, div_one]

private theorem int_sumNorm (c : ℕ → ℤ) :
    Summable fun i => ‖(c i : ℚ_[2]) * hh ^ i‖ := by
  apply Summable.of_nonneg_of_le (fun _ => norm_nonneg _) _ (summable_geometric_of_lt_one
    (norm_nonneg hh) (by rw [norm_h]; norm_num))
  intro i
  rw [norm_mul, norm_pow]
  exact mul_le_of_le_one_left (by positivity) (Padic.norm_int_le_one _)

private abbrev evalTwo := value (Int.castRingHom ℚ_[2]) hh

private theorem evalTwo_poly (p : ℤ[X]) : evalTwo (p : PowerSeries ℤ) = (aeval hPar p : ℚ) := by
  rw [evalTwo, value_poly, aeval_def]
  exact (p.hom_eval₂ (algebraMap ℤ ℚ) (Rat.castHom ℚ_[2]) hPar).symm

private theorem evalTwo_sub (f g : PowerSeries ℤ) : evalTwo (f - g) = evalTwo f - evalTwo g := by
  simp only [evalTwo, value, term, map_sub, sub_mul, Int.coe_castRingHom]
  exact (int_sumNorm _).of_norm.tsum_sub (int_sumNorm _).of_norm

private theorem cancel_norm (L : ℕ) (p q : ℤ[X]) (s : PowerSeries ℤ)
    (hd : PowerSeries.X ^ L ∣ (q : PowerSeries ℤ) * s - (p : PowerSeries ℤ)) :
    ‖((aeval hPar q : ℚ) : ℚ_[2]) * evalTwo s - ((aeval hPar p : ℚ) : ℚ_[2])‖ ≤
      (2 : ℝ) ^ (-(8 * L : ℕ) : ℤ) := by
  have hm : evalTwo ((q : PowerSeries ℤ) * s) = evalTwo (q : PowerSeries ℤ) * evalTwo s :=
    value_mul _ _ _ _ (int_sumNorm _) (int_sumNorm _)
  rw [← evalTwo_poly, ← evalTwo_poly, ← hm, ← evalTwo_sub]
  unfold evalTwo value
  apply IsUltrametricDist.norm_tsum_le_of_forall_le
  intro i
  by_cases hi : i < L
  · simp [term, PowerSeries.X_pow_dvd_iff.mp hd i hi, le_of_lt (zpow_pos (by norm_num : (0:ℝ)<2) _)]
  · simp only [term, Int.coe_castRingHom, norm_mul, norm_pow]
    calc
      _ ≤ ‖hh‖ ^ i := mul_le_of_le_one_left (by positivity) (Padic.norm_int_le_one _)
      _ ≤ ‖hh‖ ^ L := pow_le_pow_of_le_one (norm_nonneg _) (by rw [norm_h]; norm_num) (by omega)
      _ = _ := by rw [norm_h, ← pow_mul, zpow_neg, zpow_natCast, inv_pow]

private theorem digit_bounds (j : ℕ) : 0 ≤ digitC j ∧ digitC j ≤ 255 := by
  unfold digitC
  omega

private theorem digit_step (j : ℕ) : 256 * digitU (j+1) = 6561 * (digitU j - digitC j) := by
  rw [digitU, digitC]
  apply Int.mul_ediv_cancel'
  have : 256 ∣ digitU j - digitU j % 256 := by omega
  exact dvd_mul_of_dvd_right this _

private theorem digit_tel (n : ℕ) :
    ∑ j ∈ range n, (digitC j : ℚ_[2]) * hh ^ j = -2187 - (digitU n : ℚ_[2]) * hh ^ n := by
  induction n with
  | zero => simp [digitU]
  | succ n ih =>
    have he : (256 : ℚ_[2]) * digitU (n+1) = 6561 * ((digitU n : ℚ_[2]) - digitC n) := by
      exact_mod_cast digit_step n
    have hs : (digitU (n+1) : ℚ_[2]) * hh = digitU n - digitC n := by
      norm_num [hh, hPar]
      linear_combination he / 6561
    rw [sum_range_succ, ih, pow_succ']
    linear_combination (hh ^ n) * hs

private theorem digit_padic : HasSum (fun j => (digitC j : ℚ_[2]) * hh ^ j) (-2187) := by
  rw [hasSum_iff_tendsto_nat_of_summable_norm (int_sumNorm _)]
  simp_rw [digit_tel]
  have hz : Tendsto (fun n => (digitU n : ℚ_[2]) * hh ^ n) atTop (𝓝 0) := by
    apply squeeze_zero_norm (fun n => ?_) (tendsto_pow_atTop_nhds_zero_of_lt_one (norm_nonneg hh)
      (by rw [norm_h]; norm_num))
    rw [norm_mul, norm_pow]
    exact mul_le_of_le_one_left (by positivity) (Padic.norm_int_le_one _)
  simpa using (tendsto_const_nhds (x := (-2187 : ℚ_[2]))).sub hz

private theorem digit_real_norm : Summable fun i => ‖(digitC i : ℝ) * (hPar : ℝ) ^ i‖ := by
  have hh0 : 0 ≤ (hPar : ℝ) := by norm_num [hPar]
  apply Summable.of_nonneg_of_le (fun _ => norm_nonneg _) _
    ((summable_geometric_of_lt_one hh0 (by norm_num [hPar])).mul_left 255)
  intro i
  have hd : (0 : ℝ) ≤ digitC i := by exact_mod_cast (digit_bounds i).1
  rw [Real.norm_eq_abs, abs_of_nonneg (by positivity)]
  gcongr
  exact_mod_cast (digit_bounds i).2

private theorem digit_real : ∃ v : ℝ, HasSum (fun j => (digitC j : ℝ) * (hPar : ℝ)^j) v ∧ 0 < v := by
  refine ⟨_, digit_real_norm.of_norm.hasSum, digit_real_norm.of_norm.tsum_pos ?_ 0 ?_⟩
  · intro i
    exact mul_nonneg (by exact_mod_cast (digit_bounds i).1) (pow_nonneg (by norm_num [hPar]) _)
  · norm_num [digitC, digitU]

private abbrev dRat := PowerSeries.map (Int.castRingHom ℚ) digitSeries

private theorem digit_identity {S : Type*} [NormedField S] [CharZero S] [CompleteSpace S]
    (p q : ℚ[X]) (he : (q : PowerSeries ℚ) * dRat = (p : PowerSeries ℚ)) (v : S)
    (hn : Summable fun i => ‖(digitC i : S) * (hPar : S) ^ i‖)
    (hv : HasSum (fun i => (digitC i : S) * (hPar : S) ^ i) v) :
    (↑(q.eval hPar) : S) * v = (↑(p.eval hPar) : S) := by
  let φ := Rat.castHom S
  have ht (i : ℕ) : term φ (φ hPar) dRat i = (digitC i : S) * (hPar : S) ^ i := by
    simp [term, φ, dRat, digitSeries]
  have h := congrArg (value φ (φ hPar)) he
  rw [value_mul _ _ _ _ (poly_sumNorm ..) (by simpa only [ht] using hn), value_poly,
    value_poly, eval₂_at_apply, eval₂_at_apply] at h
  have hs : value φ (φ hPar) dRat = v := by simp only [value, ht, hv.tsum_eq]
  rw [hs] at h
  simpa [φ] using h

private theorem not_rational_aux (p q : ℚ[X]) (hq : q ≠ 0)
    (he : (q : PowerSeries ℚ) * dRat = (p : PowerSeries ℚ)) : False := by
  have hpval := digit_identity p q he _ (int_sumNorm _) digit_padic
  have hval : q.eval hPar * (-2187) = p.eval hPar := by exact_mod_cast hpval
  obtain ⟨v, hv, hv0⟩ := digit_real
  have hr := digit_identity p q he v digit_real_norm hv
  have hvr : (↑(q.eval hPar) : ℝ) * (-2187) = (↑(p.eval hPar) : ℝ) := by exact_mod_cast hval
  have hz : (↑(q.eval hPar) : ℝ) * (v + 2187) = 0 := by linarith
  have hqz : q.eval hPar = 0 := by exact_mod_cast (mul_eq_zero.mp hz).resolve_right (by linarith)
  have hpz : p.eval hPar = 0 := by simpa [hqz] using hval.symm
  obtain ⟨p', hp'⟩ := dvd_iff_isRoot.mpr (show p.IsRoot hPar from hpz)
  obtain ⟨q', hq'⟩ := dvd_iff_isRoot.mpr (show q.IsRoot hPar from hqz)
  have hq'0 : q' ≠ 0 := by rintro rfl; simp [hq'] at hq
  have hx : (X - C hPar : ℚ[X]) ≠ 0 := X_sub_C_ne_zero _
  apply not_rational_aux p' q' hq'0
  rw [hp', hq', Polynomial.coe_mul, Polynomial.coe_mul, mul_assoc] at he
  exact mul_left_cancel₀ (Polynomial.coe_eq_zero_iff.not.mpr hx) he
termination_by q.natDegree
decreasing_by rw [hq', natDegree_mul hx hq'0, natDegree_X_sub_C]; omega

private theorem not_rational : ¬ ∃ p q : ℚ[X], q ≠ 0 ∧
    (q : PowerSeries ℚ) * dRat = (p : PowerSeries ℚ) := by
  rintro ⟨p, q, hq, he⟩
  exact not_rational_aux p q hq he

private def eA (k : ℕ) := k ^ 2 + 2*k
private def eB (k : ℕ) := k ^ 2 + 3*k + 1

private theorem eA_mono : StrictMono eA := strictMono_nat_of_lt_succ (fun k => by
  dsimp [eA]; nlinarith)
private theorem eB_mono : StrictMono eB := strictMono_nat_of_lt_succ (fun k => by
  dsimp [eB]; nlinarith)

private def sparse (t : ℕ → ℕ) (a : ℤ) (n : ℕ) : ℤ :=
  ∑ k ∈ range (n+1), if t k = n then a * 6^k else 0

private theorem sparse_image (t : ℕ → ℕ) (ht : StrictMono t) (a : ℤ) (k : ℕ) :
    sparse t a (t k) = a * 6^k := by
  unfold sparse
  rw [sum_eq_single k]
  · simp
  · intro j hj hne
    simp [ht.injective.ne hne]
  · exact fun h => False.elim (h (mem_range.mpr (Nat.lt_succ_of_le (ht.id_le k))))

private theorem sparse_off (t : ℕ → ℕ) (a : ℤ) (n : ℕ) (hn : n ∉ Set.range t) :
    sparse t a n = 0 := by
  exact sum_eq_zero fun k _ => by simp [show t k ≠ n from fun he => hn ⟨k, he⟩]

private theorem f_split (n : ℕ) : fCoef n = sparse eA 9 n + sparse eB 8 n := by
  unfold fCoef sparse eA eB
  rw [sum_add_distrib]

private theorem sparse_bound (t : ℕ → ℕ) (ht : StrictMono t) (hl : ∀ k, k^2 ≤ t k)
    (a : ℤ) (ha : 0 ≤ a) {n L : ℕ} (hn : n ≤ L) :
    |sparse t a n| ≤ a * 6 ^ L.sqrt := by
  by_cases h : n ∈ Set.range t
  · obtain ⟨k, rfl⟩ := h
    rw [sparse_image _ ht, abs_of_nonneg (by positivity)]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num) (Nat.le_sqrt'.mpr ((hl k).trans hn))) ha
  · rw [sparse_off _ _ _ h, abs_zero]
    positivity

private theorem f_bound (D n : ℕ) (hn : n ≤ degL D) : |fCoef n| ≤ (cL D : ℤ) := by
  rw [f_split]
  calc
    _ ≤ |sparse eA 9 n| + |sparse eB 8 n| := abs_add_le .. 
    _ ≤ 9 * 6^(degL D).sqrt + 8 * 6^(degL D).sqrt := add_le_add
      (sparse_bound _ eA_mono (fun k => by dsimp [eA]; omega) _ (by norm_num) hn)
      (sparse_bound _ eB_mono (fun k => by dsimp [eB]; omega) _ (by norm_num) hn)
    _ = _ := by push_cast [cL]; ring

private theorem bit_sum (j : ℕ) : L3435.bitSum resetBit j = (j+1)/2 := by
  induction j with
  | zero => simp [L3435.bitSum]
  | succ j ih =>
    unfold L3435.bitSum at *
    rw [sum_Icc_succ_top (by omega), ih]
    unfold resetBit
    omega

private theorem bank_even (k : ℕ) :
    (9 * 6^k : ℚ) * hPar ^ eA k = 9 * L3435.coef resetBit (2*k) := by
  have ht : L3435.expT resetBit (2*k) = k + 8*eA k := by
    simp [L3435.expT, bit_sum, eA, Nat.mul_add_div]; ring
  have hu : L3435.expU resetBit (2*k) + k = 8*eA k := by
    simp [L3435.expU, bit_sum, eA, Nat.mul_add_div]; ring
  have h3 : (3:ℚ)^L3435.expU resetBit (2*k) * 3^k = 3^(8*eA k) := by rw [← pow_add, hu]
  rw [L3435.coef, ht, pow_add, show hPar = (2:ℚ)^8 / 3^8 by norm_num [hPar], div_pow,
    ← pow_mul, ← pow_mul, show (6:ℚ)=2*3 by norm_num, mul_pow]
  field_simp
  linear_combination h3

private theorem bank_odd (k : ℕ) :
    (8 * 6^k : ℚ) * hPar ^ eB k = 9 * L3435.coef resetBit (2*k+1) := by
  have hb : L3435.bitSum resetBit (2*k+1) = k+1 := by rw [bit_sum]; omega
  have ht : L3435.expT resetBit (2*k+1) = k + 8*eB k + 3 := by
    simp [L3435.expT, hb, eB]; ring
  have hu : L3435.expU resetBit (2*k+1) + k = 8*eB k + 2 := by
    simp [L3435.expU, hb, eB]; ring
  have h3 : (3:ℚ)^L3435.expU resetBit (2*k+1) * 3^k = 3^(8*eB k) * 9 := by
    rw [← pow_add, hu, pow_add]; norm_num
  rw [L3435.coef, ht, pow_add, pow_add, show hPar = (2:ℚ)^8 / 3^8 by norm_num [hPar], div_pow,
    ← pow_mul, ← pow_mul, show (6:ℚ)=2*3 by norm_num, mul_pow]
  field_simp
  linear_combination 8 * h3

private def sparseVal (t : ℕ → ℕ) (a : ℤ) := ∑' n, (sparse t a n : ℚ_[2]) * hh ^ n

private theorem sparse_sum (t : ℕ → ℕ) (ht : StrictMono t) (a : ℤ) :
    HasSum (fun k => ((a * 6^k : ℤ) : ℚ_[2]) * hh ^ t k) (sparseVal t a) := by
  let f (n : ℕ) := (sparse t a n : ℚ_[2]) * hh ^ n
  have hf : HasSum f (sparseVal t a) := (int_sumNorm _).of_norm.hasSum
  have h0 (n) (hn : n ∉ Set.range t) : f n = 0 := by simp [f, sparse_off t a n hn]
  simpa [Function.comp_def, f, sparse_image t ht] using (ht.injective.hasSum_iff h0).mpr hf

private theorem bank_sum : HasSum (fun n => (fCoef n : ℚ_[2]) * hh ^ n) (-2187 * rho) := by
  have he (k : ℕ) : ((9 * 6^k : ℤ) : ℚ_[2]) * hh ^ eA k =
      9 * (L3435.coef resetBit (2*k) : ℚ_[2]) := by exact_mod_cast bank_even k
  have ho (k : ℕ) : ((8 * 6^k : ℤ) : ℚ_[2]) * hh ^ eB k =
      9 * (L3435.coef resetBit (2*k+1) : ℚ_[2]) := by exact_mod_cast bank_odd k
  have hE := sparse_sum eA eA_mono 9
  have hO := sparse_sum eB eB_mono 8
  simp_rw [he] at hE
  simp_rw [ho] at hO
  have hb := HasSum.even_add_odd (f := fun j => 9 * (L3435.coef resetBit j : ℚ_[2])) hE hO
  have hb' : 9 * L3435.bank resetBit = sparseVal eA 9 + sparseVal eB 8 := by
    simpa [L3435.bank, tsum_mul_left] using hb.tsum_eq
  have hsum := (int_sumNorm (sparse eA 9)).of_norm.hasSum.add
    (int_sumNorm (sparse eB 8)).of_norm.hasSum
  change HasSum _ (sparseVal eA 9 + sparseVal eB 8) at hsum
  rw [← hb'] at hsum
  convert hsum using 1
  · funext n
    rw [f_split, Int.cast_add, add_mul]
  · unfold rho
    ring

private def entry (k j : ℕ) : ℤ := if j ≤ k then fCoef (k-j) else 0

private theorem entry_bound (D k j : ℕ) (hk : k ≤ degL D) : |entry k j| ≤ (cL D : ℤ) := by
  unfold entry
  split_ifs
  · exact f_bound _ _ (by omega)
  · simp

private theorem coeff_ofFn_mul {n : ℕ} (v : Fin n → ℤ) (k : ℕ) :
    PowerSeries.coeff k ((ofFn n v : PowerSeries ℤ) * fSeries) =
      ∑ j : Fin n, entry k j * v j := by
  rw [← Polynomial.coeToPowerSeries.ringHom_apply, ofFn_eq_sum_monomial, map_sum,
    Finset.sum_mul, map_sum]
  apply sum_congr rfl
  intro j _
  rw [← C_mul_X_pow_eq_monomial, coeToPowerSeries.ringHom_apply, Polynomial.coe_mul, Polynomial.coe_pow]
  simp only [Polynomial.coe_C, Polynomial.coe_X, mul_assoc,
    PowerSeries.coeff_C_mul, PowerSeries.coeff_X_pow_mul', fSeries, PowerSeries.coeff_mk, entry]
  ring

private def Approx (D : ℕ) (p q : ℤ[X]) : Prop :=
  p.natDegree ≤ D ∧ q.natDegree ≤ D ∧ q ≠ 0 ∧
  PowerSeries.X ^ degL D ∣ (q : PowerSeries ℤ) * fSeries - (p : PowerSeries ℤ) ∧
  ∀ i, |p.coeff i| ≤ (normK D : ℤ) ∧ |q.coeff i| ≤ (normK D : ℤ)

private theorem cL_pos (D : ℕ) : 0 < cL D := by unfold cL; positivity
private theorem normK_pos (D : ℕ) : 0 < normK D := by
  unfold normK boxB
  have := cL_pos D
  positivity

section
attribute [local instance] Matrix.seminormedAddCommGroup

private theorem small_vector {m n C₀ : ℕ} (hm : 0 < m) (hmn : m < n) (hdim : 5*m ≤ 4*n)
    (hc : 1 ≤ C₀) (A : Matrix (Fin m) (Fin n) ℤ) (hA : ∀ i j, |A i j| ≤ (C₀ : ℤ)) :
    ∃ v : Fin n → ℤ, v ≠ 0 ∧ A.mulVec v = 0 ∧ ∀ j, |v j| ≤ ((2*n*C₀+1 : ℤ)^4) := by
  obtain ⟨v, hv, hav, hsize⟩ := Int.Matrix.exists_ne_zero_int_vec_norm_le A
    (by simpa using hmn) (by simpa using hm)
  simp only [Fintype.card_fin] at hsize
  have ha : ‖A‖ ≤ (C₀ : ℝ) := by
    apply (Matrix.norm_le_iff (by positivity)).mpr
    intro i j
    rw [Int.norm_eq_abs, ← Int.cast_abs]
    exact_mod_cast hA i j
  have hmnr : (m:ℝ) < n := by exact_mod_cast hmn
  have hdimr : 5*(m:ℝ) ≤ 4*n := by exact_mod_cast hdim
  have hbase : (1:ℝ) ≤ n * max 1 ‖A‖ :=
    one_le_mul_of_one_le_of_one_le (by exact_mod_cast (show 1 ≤ n by omega)) (le_max_left ..)
  have hpow : (m : ℝ) / (n - m) ≤ 4 := (div_le_iff₀ (by linarith)).mpr (by linarith)
  have hl : (n : ℝ) * max 1 ‖A‖ ≤ 2*n*C₀+1 := by
    have hmax : max 1 ‖A‖ ≤ (C₀:ℝ) := max_le (by exact_mod_cast hc) ha
    calc
      _ ≤ n * (C₀ : ℝ) := by gcongr
      _ ≤ _ := by nlinarith [show (0:ℝ) ≤ n*C₀ by positivity]
  refine ⟨v,hv,hav,fun j => ?_⟩
  have hj : ‖v j‖ ≤ (2*(n:ℝ)*C₀+1)^4 := calc
    _ ≤ ‖v‖ := norm_le_pi_norm v j
    _ ≤ _ := hsize
    _ ≤ ((n:ℝ)*max 1 ‖A‖)^(4:ℝ) := Real.rpow_le_rpow_of_exponent_le hbase hpow
    _ = ((n:ℝ)*max 1 ‖A‖)^(4:ℕ) := Real.rpow_natCast ..
    _ ≤ _ := pow_le_pow_left₀ (by positivity) hl _
  rw [Int.norm_eq_abs, ← Int.cast_abs] at hj
  exact_mod_cast hj
end

private theorem basic_approx (D : ℕ) (hD : 1 ≤ D) : ∃ p q, Approx D p q := by
  let n := D+1
  let m := max 1 (degL D - n)
  let A : Matrix (Fin m) (Fin n) ℤ := fun i j => entry (n+i) j
  have hL : D < degL D := by unfold degL; omega
  have hm : 0 < m := by dsimp [m]; omega
  have hmn : m < n := by dsimp [m,n,degL]; omega
  have hdim : 5*m ≤ 4*n := by dsimp [m,n,degL]; omega
  have hA (i : Fin m) (j : Fin n) : |A i j| ≤ (cL D : ℤ) := by
    apply entry_bound
    have hi := i.isLt
    dsimp [m,n] at *
    omega
  obtain ⟨v,hv,hav,hb⟩ := small_vector hm hmn hdim (cL_pos D) A hA
  have hb' (j) : |v j| ≤ (boxB D : ℤ) := by simpa [boxB, n] using hb j
  let q := ofFn n v
  let p := PowerSeries.trunc n ((q : PowerSeries ℤ)*fSeries)
  have hqn : q.natDegree ≤ D := Nat.le_of_lt_succ (ofFn_natDegree_lt (by dsimp [n]; omega) v)
  have hpn : p.natDegree ≤ D := Nat.le_of_lt_succ (PowerSeries.natDegree_trunc_lt _ D)
  have hk : (boxB D : ℤ) ≤ normK D := by
    have hnc : 1 ≤ (D+1)*cL D := Nat.one_le_iff_ne_zero.mpr (by have := cL_pos D; positivity)
    exact_mod_cast (Nat.le_mul_of_pos_left (boxB D) hnc)
  refine ⟨p,q,hpn,hqn,fun hz => hv ((injective_ofFn n) (by simpa [q] using hz)), ?_, ?_⟩
  · apply PowerSeries.X_pow_dvd_iff.mpr
    intro k hkL
    rw [map_sub, Polynomial.coeff_coe, show p = _ from rfl, PowerSeries.coeff_trunc]
    split_ifs with hkn
    · simp
    · let i : Fin m := ⟨k-n, by dsimp [m]; omega⟩
      have hi : n + i.val = k := by dsimp [i]; omega
      have he := congrFun hav i
      change ∑ j : Fin n, entry (n+i.val) j * v j = 0 at he
      simpa [q, coeff_ofFn_mul, hi] using he
  · intro k
    constructor
    · rw [show p = _ from rfl, PowerSeries.coeff_trunc]
      split_ifs with hkn
      · rw [show q = _ from rfl, coeff_ofFn_mul]
        calc
          _ ≤ ∑ j : Fin n, |entry k j * v j| := Finset.abs_sum_le_sum_abs .. 
          _ ≤ ∑ _j : Fin n, (cL D : ℤ) * boxB D := by
            gcongr with j
            rw [abs_mul]
            exact mul_le_mul (entry_bound _ _ _ (by dsimp [n] at hkn; omega)) (hb' j)
              (abs_nonneg _) (by positivity)
          _ = _ := by simp [normK,n]; ring
      · simp
    · by_cases hk' : k < n
      · simpa [q,hk'] using (hb' ⟨k,hk'⟩).trans hk
      · simp [q, ofFn_coeff_eq_zero_of_ge v (Nat.le_of_not_gt hk')]

private def divisorPoly : ℤ[X] := C 6561 * X - C 256

private theorem divisor_degree : divisorPoly.natDegree = 1 := by
  rw [divisorPoly, natDegree_sub_C, natDegree_C_mul_X _ (by norm_num)]

private theorem divisor_nonzero : divisorPoly ≠ 0 := by
  intro h
  simpa [h] using divisor_degree

private theorem divisor_primitive : divisorPoly.IsPrimitive := by
  apply isPrimitive_iff_isUnit_of_C_dvd.mpr
  intro r hr
  have h := (C_dvd_iff_dvd_coeff _ _).mp hr
  have hc : IsCoprime (-256:ℤ) 6561 := ⟨2486,97,by norm_num⟩
  apply hc.isUnit_of_dvd'
  · simpa [divisorPoly,coeff_sub,coeff_C_mul_X] using h 0
  · simpa [divisorPoly,coeff_sub,coeff_C_mul_X] using h 1

private theorem divisor_dvd (p : ℤ[X]) (h : aeval hPar p = 0) : divisorPoly ∣ p := by
  apply divisor_primitive.dvd_of_fraction_map_dvd_fraction_map (K := ℚ)
  have hr : (p.map (algebraMap ℤ ℚ)).IsRoot hPar := by
    simpa only [IsRoot, ← eval₂_eq_eval_map, ← aeval_def] using h
  apply dvd_trans _ (dvd_iff_isRoot.mpr hr)
  use C (1 / 6561 : ℚ)
  ext i
  simp only [coeff_sub, coeff_X, coeff_C, coeff_mul_C, coeff_map, divisorPoly, coeff_C_mul_X]
  split_ifs <;> subst_vars <;> norm_num [hPar] at *

private theorem bound_quotient (p : ℤ[X]) (K : ℤ) (hK : 0 ≤ K)
    (h : ∀ i, |(divisorPoly * p).coeff i| ≤ K) (i : ℕ) : |p.coeff i| ≤ K := by
  by_cases hi : p.natDegree < i
  · simpa [coeff_eq_zero_of_natDegree_lt hi] using hK
  have hnext := bound_quotient p K hK h (i+1)
  have hv := h (i+1)
  rw [divisorPoly, sub_mul, mul_assoc, coeff_sub, coeff_C_mul, coeff_C_mul, coeff_X_mul] at hv
  rw [abs_le] at hnext hv ⊢
  omega
termination_by p.natDegree+1-i
decreasing_by omega

private theorem cancel_divisor {s : PowerSeries ℤ} {L : ℕ}
    (hd : PowerSeries.X ^ L ∣ (divisorPoly : PowerSeries ℤ)*s) : PowerSeries.X ^ L ∣ s := by
  have h0 : (divisorPoly : PowerSeries ℤ).order = 0 := le_antisymm
    (by simpa using PowerSeries.order_le (φ := (divisorPoly : PowerSeries ℤ)) 0
          (by norm_num [divisorPoly,coeff_sub,coeff_C_mul_X])) bot_le
  have h := PowerSeries.nat_le_order _ L (PowerSeries.X_pow_dvd_iff.mp hd)
  rw [PowerSeries.order_mul, h0, zero_add] at h
  exact PowerSeries.X_pow_dvd_iff.mpr fun i hi => PowerSeries.coeff_of_lt_order i
    (lt_of_lt_of_le (by exact_mod_cast hi) h)

private theorem normalized_approx (D : ℕ) (p q : ℤ[X]) (ha : Approx D p q) :
    ∃ P Q : ℤ[X], Approx D P Q ∧ (aeval hPar P ≠ 0 ∨ aeval hPar Q ≠ 0) := by
  by_cases hval : aeval hPar p ≠ 0 ∨ aeval hPar q ≠ 0
  · exact ⟨p,q,ha,hval⟩
  push Not at hval
  obtain ⟨p',hp'⟩ := divisor_dvd p hval.1
  obtain ⟨q',hq'⟩ := divisor_dvd q hval.2
  obtain ⟨hpd,hqd,hq0,hd,hb⟩ := ha
  have hq'0 : q' ≠ 0 := by rintro rfl; simp [hq'] at hq0
  have hdq : q.natDegree = 1 + q'.natDegree := by
    rw [hq', natDegree_mul divisor_nonzero hq'0, divisor_degree]
  have hp'd : p'.natDegree ≤ D := by
    by_cases hp0 : p' = 0
    · simp [hp0]
    · rw [hp', natDegree_mul divisor_nonzero hp0, divisor_degree] at hpd
      omega
  apply normalized_approx D p' q'
  refine ⟨hp'd, by omega, hq'0, cancel_divisor ?_, fun i => ⟨?_, ?_⟩⟩
  · simpa only [hp',hq',Polynomial.coe_mul,mul_sub,mul_assoc] using hd
  · exact bound_quotient _ _ (by positivity) (fun j => hp' ▸ (hb j).1) i
  · exact bound_quotient _ _ (by positivity) (fun j => hq' ▸ (hb j).2) i
termination_by q.natDegree
decreasing_by omega

private def scaled (D : ℕ) (p : ℤ[X]) : ℤ :=
  ∑ i ∈ range (D+1), p.coeff i * 256 ^ i * 6561 ^ (D-i)

private theorem scaled_eq (D : ℕ) (p : ℤ[X]) (hp : p.natDegree ≤ D) :
    (scaled D p : ℚ) = 6561 ^ D * aeval hPar p := by
  rw [scaled, Int.cast_sum, aeval_def, eval₂_eq_sum_range' _ (by omega : p.natDegree < D+1), mul_sum]
  apply sum_congr rfl
  intro i hi
  have he : 6561 ^ D = (6561 : ℚ) ^ (D-i) * 6561 ^ i := by
    rw [← pow_add, Nat.sub_add_cancel (by simpa using hi : i ≤ D)]
  push_cast
  rw [he, hPar, div_pow]
  simp only [eq_intCast]
  field_simp

private theorem eval_height (p : ℤ[X]) (K : ℤ) (hK : 0 ≤ K) (hb : ∀ i, |p.coeff i| ≤ K) :
    |aeval hPar p| ≤ (3/2 : ℚ) * K := by
  have hpar0 : (0:ℚ) ≤ hPar := by norm_num [hPar]
  rw [aeval_def, eval₂_eq_sum_range]
  calc
    _ ≤ ∑ i ∈ range (p.natDegree + 1), |(algebraMap ℤ ℚ) (p.coeff i) * hPar ^ i| :=
      Finset.abs_sum_le_sum_abs .. 
    _ ≤ ∑ i ∈ range (p.natDegree + 1), (K:ℚ) * hPar ^ i := by
      apply sum_le_sum
      intro i _
      rw [abs_mul, abs_of_nonneg (pow_nonneg hpar0 _)]
      apply mul_le_mul_of_nonneg_right _ (pow_nonneg hpar0 _)
      change |(p.coeff i : ℚ)| ≤ (K : ℚ)
      exact_mod_cast hb i
    _ = (K:ℚ) * ∑ i ∈ range (p.natDegree + 1), hPar ^ i := (mul_sum ..).symm
    _ ≤ K * (3/2:ℚ) := by
      apply mul_le_mul_of_nonneg_left _ (by exact_mod_cast hK)
      have hg := geom_sum_mul_neg hPar (p.natDegree+1)
      have hz := pow_nonneg hpar0 (p.natDegree+1)
      rw [show 1-hPar = (6305/6561:ℚ) by norm_num [hPar]] at hg
      linarith only [hg,hz]
    _ = _ := mul_comm .. 

private theorem scaled_height (D : ℕ) (p q : ℤ[X]) (K : ℤ) (hk : 0 < K)
    (hp : p.natDegree ≤ D) (hq : q.natDegree ≤ D)
    (hb : ∀ i, |p.coeff i| ≤ K ∧ |q.coeff i| ≤ K) :
    |scaled D p| + 2187 * |scaled D q| < 2^12*K*6561^D := by
  have bound (r : ℤ[X]) (hr : r.natDegree ≤ D) (hc : ∀ i, |r.coeff i| ≤ K) :
      |(scaled D r : ℚ)| ≤ (3/2) * K * 6561^D := by
    rw [scaled_eq _ _ hr, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (6561 : ℚ)^D), mul_comm]
    exact mul_le_mul_of_nonneg_right (eval_height _ _ hk.le hc) (by positivity)
  have hb₁ := bound p hp (fun i => (hb i).1)
  have hb₂ := bound q hq (fun i => (hb i).2)
  have hz : 0 < (K : ℚ) * 6561 ^ D := by positivity
  exact_mod_cast (show |(scaled D p : ℚ)| + 2187 * |(scaled D q : ℚ)| < 2^12*(K:ℚ)*6561^D by
    linarith)

private theorem scaled_norm (D L : ℕ) (p q : ℤ[X]) (s : PowerSeries ℤ)
    (hp : p.natDegree ≤ D) (hq : q.natDegree ≤ D)
    (hd : PowerSeries.X ^ L ∣ (q : PowerSeries ℤ)*s - (p : PowerSeries ℤ)) :
    ‖(scaled D q : ℚ_[2]) * evalTwo s - (scaled D p : ℚ_[2])‖ ≤ (2:ℝ)^(-(8*L:ℕ):ℤ) := by
  have he (r : ℤ[X]) (hr : r.natDegree ≤ D) :
      (scaled D r : ℚ_[2]) = 6561 ^ D * ((aeval hPar r : ℚ) : ℚ_[2]) := by
    exact_mod_cast scaled_eq D r hr
  rw [he _ hq, he _ hp, mul_assoc, ← mul_sub, norm_mul]
  have hc : ‖(6561:ℚ_[2])^D‖ ≤ 1 := by exact_mod_cast Padic.norm_int_le_one (p:=2) ((6561:ℤ)^D)
  exact (mul_le_of_le_one_left (norm_nonneg _) hc).trans (cancel_norm _ _ _ _ hd)

private theorem prec_of_norm {x : ℚ_[2]} {k : ℤ} (h : ‖x‖ ≤ (2:ℝ)^(-k)) :
    PrecAtLeast x k := by
  by_cases hx : x = 0
  · exact Or.inl hx
  · right
    rw [Padic.norm_eq_zpow_neg_valuation hx] at h
    change (2:ℝ)^(-x.valuation) ≤ 2^(-k) at h
    exact neg_le_neg_iff.mp ((zpow_le_zpow_iff_right₀ (by norm_num : 1 < (2:ℝ))).mp h)

private theorem suppliers (D : ℕ) (hD : 1 ≤ D) : ∃ P Q a b, IsSupplier D P Q a b := by
  obtain ⟨p₀,q₀,ha⟩ := basic_approx D hD
  obtain ⟨p,q,⟨hp,hq,hq0,hd,hb⟩,hv⟩ := normalized_approx D p₀ q₀ ha
  refine ⟨p,q,scaled D p,9*scaled D q,hp,hq,hq0,hd,hb,hv,scaled_eq _ _ hp, ?_, ?_, ?_⟩
  · rw [Int.cast_mul,scaled_eq _ _ hq]; push_cast; ring
  · apply prec_of_norm
    have h := scaled_norm D _ p q fSeries hp hq hd
    have hF : evalTwo fSeries = -2187 * rho := by
      simpa [evalTwo, value, term, fSeries] using bank_sum.tsum_eq
    convert h using 1
    rw [hF, ← norm_neg]
    congr 1
    push_cast
    ring
  · have h := scaled_height D p q (normK D) (by exact_mod_cast normK_pos D) hp hq hb
    rw [abs_mul]
    norm_num at *
    linarith

private theorem control_size (D : ℕ) (hD : 20 < D) :
    (2:ℤ)^12 * 2^D * 6561^D ≤ 2^(8*degL D) := by
  apply le_of_pow_le_pow_left₀ (by decide : 4 ≠ 0) (by positivity)
  calc
    _ = (2:ℤ)^(48+4*D) * (6561^4)^D := by
      simp only [mul_pow, ← pow_mul, pow_add, Nat.mul_comm D 4]
    _ ≤ (2:ℤ)^(48+4*D) * (2^51)^D := by gcongr; norm_num
    _ = 2^(48+55*D) := by rw [← pow_mul, ← pow_add]; ring_nf
    _ ≤ 2^(8*degL D*4) := pow_le_pow_right₀ (by norm_num) (by unfold degL; omega)
    _ = _ := pow_mul .. 

private theorem control_pairs (D : ℕ) (hD : 20 < D) (p q : ℤ[X])
    (hp : p.natDegree ≤ D) (hq : q.natDegree ≤ D)
    (hd : PowerSeries.X ^ degL D ∣ (q : PowerSeries ℤ)*digitSeries - (p : PowerSeries ℤ))
    (hb : ∀ i, |p.coeff i| ≤ 2^D ∧ |q.coeff i| ≤ 2^D) :
    aeval hPar p + 2187 * aeval hPar q = 0 := by
  let z := scaled D p + 2187 * scaled D q
  have hn := scaled_norm D _ _ _ _ hp hq hd
  have hC : evalTwo digitSeries = -2187 := by
    simpa [evalTwo, value, term, digitSeries] using digit_padic.tsum_eq
  have hnz : ‖(z : ℚ_[2])‖ ≤ (2:ℝ)^(-(8*degL D:ℕ):ℤ) := by
    convert hn using 1
    rw [hC, ← norm_neg]
    congr 1
    push_cast [z]
    ring
  have hdiv := (Padic.norm_int_le_pow_iff_dvd z (8*degL D)).mp hnz
  have hs : |z| < 2^(8*degL D) := calc
    _ ≤ |scaled D p| + 2187 * |scaled D q| := by simpa [z,abs_mul] using
          (abs_add_le (scaled D p) (2187*scaled D q))
    _ < _ := scaled_height _ _ _ _ (by positivity) hp hq hb
    _ ≤ _ := control_size D hD
  have hz : z = 0 := by
    by_contra h
    exact hs.not_ge (Int.le_of_dvd (abs_pos.mpr h) ((dvd_abs ..).mpr hdiv))
  have hzq : (scaled D p : ℚ) + 2187 * (scaled D q : ℚ) = 0 := by exact_mod_cast hz
  rw [scaled_eq _ _ hp, scaled_eq _ _ hq] at hzq
  apply (mul_eq_zero.mp (show 6561 ^ D * (aeval hPar p + 2187 * aeval hPar q) = 0 by
    linear_combination hzq)).resolve_left (by positivity)

private theorem supplier_positive {D : ℕ} {p q : ℤ[X]} {a b : ℤ} (hs : IsSupplier D p q a b) :
    0 < |a| + 243 * |b| := by
  obtain ⟨_,_,_,_,_,hv,ha,hb,_,_⟩ := hs
  rcases hv with hx | hx
  · have h : a ≠ 0 := fun hz => hx (by simpa [hz] using ha.symm)
    linarith only [abs_pos.mpr h, abs_nonneg b]
  · have h : b ≠ 0 := fun hz => hx (by simpa [hz] using hb.symm)
    linarith only [abs_pos.mpr h, abs_nonneg a]

private theorem primitive {D : ℕ} {p q : ℤ[X]} {a b : ℤ} (hs : IsSupplier D p q a b) :
    PrimitiveMargin D a b := by
  have height := supplier_positive hs
  obtain ⟨_,_,_,_,_,_,_,_,hprec,_⟩ := hs
  intro g a' b' _ ha hb
  have he : |a| + 243*|b| = |g| * (|a'| + 243*|b'|) := by rw [ha,hb,abs_mul,abs_mul]; ring
  have hg : g ≠ 0 := by intro hz; simp [he,hz] at height
  have hg' : (g:ℚ_[2]) ≠ 0 := by exact_mod_cast hg
  have hp' : 0 < |a'| + 243*|b'| :=
    pos_of_mul_pos_right (he ▸ height) (abs_nonneg g)
  constructor
  · let w := (a' : ℚ_[2]) + 243 * b' * rho
    have he' : (a : ℚ_[2]) + 243 * b * rho = (g:ℚ_[2]) * w := by
      simp only [ha,hb,Int.cast_mul,w]; ring
    by_cases hw : w = 0
    · exact Or.inl hw
    · right
      rcases hprec with hz | hz
      · exact False.elim ((mul_ne_zero hg' hw) (he' ▸ hz))
      · rw [he',Padic.valuation_mul hg' hw,Padic.valuation_intCast] at hz
        change _ ≤ Padic.valuation w
        omega
  · have hd : (2:ℤ)^padicValInt 2 g ≤ |g| :=
      Int.le_of_dvd (abs_pos.mpr hg) ((dvd_abs ..).mpr (padicValInt_dvd _))
    have hlog := Real.logb_le_logb_of_le (by norm_num : 1 < (2:ℝ))
      (by positivity : 0 < (2:ℝ)^padicValInt 2 g)
      (by exact_mod_cast hd : (2:ℝ)^padicValInt 2 g ≤ (↑|g|:ℝ))
    rw [Real.logb_pow,Real.logb_self_eq_one (by norm_num),mul_one] at hlog
    rw [he,Int.cast_mul,Real.logb_mul (by exact_mod_cast (abs_pos.mpr hg).ne')
      (by exact_mod_cast hp'.ne')]
    linarith

private theorem K_bound (D : ℕ) : normK D ≤ 2^(33 + 25*(degL D).sqrt) := by
  let s := (degL D).sqrt
  have hn : D+1 ≤ (2:ℕ)^(2*s) := calc
    _ ≤ degL D := by unfold degL; omega
    _ ≤ (s+1)^2 := (Nat.lt_succ_sqrt' _).le
    _ ≤ (2^s)^2 := Nat.pow_le_pow_left (show s+1 ≤ 2^s from Nat.lt_two_pow_self) _
    _ = _ := by rw [← pow_mul,Nat.mul_comm]
  have hc : cL D ≤ 2^(5+3*s) := calc
    17*6^s ≤ 2^5*(2^3)^s := by gcongr <;> norm_num
    _ = _ := by rw [pow_add,pow_mul]
  have hnc : (D+1)*cL D ≤ 2^(5+5*s) := calc
    _ ≤ 2^(2*s)*2^(5+3*s) := Nat.mul_le_mul hn hc
    _ = _ := by rw [← pow_add]; congr 1; omega
  have hbox : 2*(D+1)*cL D+1 ≤ 2^(7+5*s) := by
    rw [show 7+5*s = 2+(5+5*s) by omega,pow_add]
    have hpos : 1 ≤ 2^(5+5*s) := Nat.one_le_pow _ _ (by decide)
    nlinarith only [hnc,hpos]
  calc
    normK D ≤ 2^(5+5*s)*(2^(7+5*s))^4 := Nat.mul_le_mul hnc (Nat.pow_le_pow_left hbox _)
    _ = _ := by rw [← pow_mul,← pow_add]; change 2^_ = 2^(33+25*s); congr 1; omega

private theorem height_bound (D : ℕ) :
    2^12 * normK D * 6561^D ≤ (2 : ℕ)^(45+25*(degL D).sqrt+13*D) := calc
  _ ≤ 2^12 * 2^(33+25*(degL D).sqrt) * (2^13)^D :=
    Nat.mul_le_mul (Nat.mul_le_mul_left _ (K_bound _)) (Nat.pow_le_pow_left (by decide) _)
  _ = _ := by rw [← pow_mul,← pow_add,← pow_add]; congr 1; omega

private theorem margins (M : ℝ) : ∃ D₀ : ℕ, ∀ D : ℕ, D₀ ≤ D → ∀ p q : ℤ[X], ∀ a b : ℤ,
    IsSupplier D p q a b → M ≤ 8*(degL D : ℝ) - Real.logb 2 ((|a| + 243*|b| : ℤ) : ℝ) := by
  obtain ⟨D₀,h₀⟩ := exists_nat_ge (2*M+1400)
  refine ⟨D₀, fun D hD p q a b hs => ?_⟩
  have hh := supplier_positive hs
  obtain ⟨_,_,_,_,_,_,_,_,_,hb⟩ := hs
  let s := (degL D).sqrt
  have hsize : |a| + 243*|b| ≤ (2:ℤ)^(45+25*s+13*D) :=
    hb.le.trans (by exact_mod_cast height_bound D)
  have hlog := Real.logb_le_logb_of_le (by norm_num : 1 < (2:ℝ))
    (by exact_mod_cast hh : 0 < ((|a|+243*|b|:ℤ):ℝ))
    (by exact_mod_cast hsize : ((|a|+243*|b|:ℤ):ℝ) ≤ (2:ℝ)^(45+25*s+13*D))
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at hlog
  push_cast at hlog
  have h1 : 14*(D:ℝ) ≤ 8*(degL D:ℝ) := by exact_mod_cast (show 14*D ≤ 8*degL D by unfold degL; omega)
  have h2 : (degL D : ℝ) ≤ 2*D+1 := by exact_mod_cast (show degL D ≤ 2*D+1 by unfold degL; omega)
  have h3 : (s:ℝ)^2 ≤ degL D := by exact_mod_cast Nat.sqrt_le' (degL D)
  have h4 : (D₀:ℝ) ≤ D := by exact_mod_cast hD
  push_cast
  nlinarith only [h₀,h1,h2,h3,h4,hlog,sq_nonneg ((s:ℝ)-50)]

end

/-- Claim L3444. -/
theorem claim : statement :=
  ⟨bank_sum, suppliers, fun _ _ _ _ _ _ hs => primitive hs, margins,
    digit_bounds, not_rational, digit_padic, digit_real, control_pairs⟩

end Collatz.L3444
