/-
Collatz/G1Tower/L3444_ParameterPolynomialSuppliers/Proof.lean -- proof of
claim L3444.

Wiki claim: wiki/theory/g1_tower/L3444_parameter_polynomial_suppliers (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Series evaluation: a finite combination of shifted convergent series
  converges to the polynomial value times the series value (`hasSum_conv`,
  `coeff_polyMul`), and in `ℚ_2` the tail past the cancellation order has
  norm at most `2^(-8L)` (`tail_bound`, `good_tail`); the integer
  evaluations `evalInt` carry the height bound (`abs_evalInt_le`).
* Coefficient count: the pigeonhole box `small_kernel` on the `m = L - D - 1`
  integral constraints with entries bounded by `C_L` (`fCoef_bound`,
  `box_card`, `exists_good`).
* Common zero: if `P(h) = Q(h) = 0`, the primitive `6561 X - 256` divides
  both by Gauss's lemma, and division keeps the cancellation order and the
  coefficient bound (`linR_dvd`, `coeff_bound_div`, `good_step`,
  `exists_nonvanishing`); `supplier_exists` assembles the pair.
* The reset bank: the exponents of `F` interleave the two exponent
  sequences strictly, so `F(h) = 9 f` termwise (`eIdx`, `term_identity`,
  `F_hasSum`).
* Margin: primitive division and the logarithmic estimate
  (`primitive_margin`, `margin_aux`, `margin_tendsto`).
* Bounded-digit control: telescoping gives `C(h) = -2187` dyadically
  (`digit_telescope`, `digit_hasSum_padic`), the real value is positive,
  nonrationality follows by evaluating a reduced rational representation
  at `h` in both fields (`digit_not_rational`), and for `D > 20` the
  integer evaluation vanishes (`control_numeric`, `control_pairs`).
-/
import Collatz.G1Tower.L3444_ParameterPolynomialSuppliers.Statement

namespace Collatz.L3444

open Polynomial

/-- Shift lemma. -/
theorem hasSum_shift_mul {𝕜 : Type} [NormedField 𝕜] (i : ℕ) (c : 𝕜) (g : ℕ → 𝕜) (x V : 𝕜)
    (hg : HasSum (fun n => g n * x ^ n) V) :
    HasSum (fun n => c * (if i ≤ n then g (n - i) else 0) * x ^ n) (c * x ^ i * V) := by
  rw [← hasSum_nat_add_iff' i]
  have h1 : ∀ n ∈ Finset.range i, c * (if i ≤ n then g (n - i) else 0) * x ^ n = 0 := by
    intro n hn
    have : ¬ i ≤ n := by simpa using hn
    simp [this]
  rw [Finset.sum_eq_zero h1, sub_zero]
  have := hg.mul_left (c * x ^ i)
  convert this using 1
  funext n
  simp only [show i ≤ n + i by omega, ite_true, Nat.add_sub_cancel]
  ring

theorem hasSum_conv {𝕜 : Type} [NormedField 𝕜] (N : ℕ) (q : ℕ → 𝕜) (g : ℕ → 𝕜) (x V : 𝕜)
    (hg : HasSum (fun n => g n * x ^ n) V) :
    HasSum (fun n => (∑ i ∈ Finset.range N, q i * (if i ≤ n then g (n - i) else 0)) * x ^ n)
      ((∑ i ∈ Finset.range N, q i * x ^ i) * V) := by
  have := hasSum_sum (s := Finset.range N)
    (f := fun i n => q i * (if i ≤ n then g (n - i) else 0) * x ^ n)
    (a := fun i => q i * x ^ i * V) (fun i _ => hasSum_shift_mul i (q i) g x V hg)
  rw [← Finset.sum_mul] at this
  convert this using 2
  rw [Finset.sum_mul]

theorem coeff_polyMul {R : Type} [CommSemiring R] (Q : R[X]) (g : ℕ → R) (N : ℕ)
    (hN : Q.natDegree < N) (n : ℕ) :
    PowerSeries.coeff n ((Q : PowerSeries R) * PowerSeries.mk g) =
      ∑ i ∈ Finset.range N, Q.coeff i * (if i ≤ n then g (n - i) else 0) := by
  rw [PowerSeries.coeff_mul]
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp only [Polynomial.coeff_coe, PowerSeries.coeff_mk]
  have h3 : ∑ i ∈ Finset.range (n + 1), Q.coeff i * g (n - i) =
      ∑ i ∈ Finset.range (n + 1), Q.coeff i * (if i ≤ n then g (n - i) else 0) := by
    apply Finset.sum_congr rfl
    intro i hi
    have : i ≤ n := by simpa [Nat.lt_succ_iff] using hi
    simp [this]
  rw [h3]
  have e1 : ∑ i ∈ Finset.range N, Q.coeff i * (if i ≤ n then g (n - i) else 0) =
      ∑ i ∈ Finset.range (N + n + 1), Q.coeff i * (if i ≤ n then g (n - i) else 0) := by
    apply Finset.sum_subset
    · intro i hi; simp at hi ⊢; omega
    · intro i _ hi
      have : N ≤ i := by simpa using hi
      rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)]; simp
  have e2 : ∑ i ∈ Finset.range (n + 1), Q.coeff i * (if i ≤ n then g (n - i) else 0) =
      ∑ i ∈ Finset.range (N + n + 1), Q.coeff i * (if i ≤ n then g (n - i) else 0) := by
    apply Finset.sum_subset
    · intro i hi; simp at hi ⊢; omega
    · intro i _ hi
      have : ¬ i ≤ n := by simpa [Nat.lt_succ_iff] using hi
      simp [this]
  rw [e1, e2]



theorem norm_hPar : ‖(hPar : ℚ_[2])‖ = ((2 : ℝ) ^ 8)⁻¹ := by
  have h1 : (hPar : ℚ_[2]) = (2 : ℚ_[2]) ^ 8 / (3 : ℚ_[2]) ^ 8 := by
    unfold hPar; push_cast; norm_num
  have h3 : ‖(3 : ℚ_[2])‖ = 1 := by
    have := Padic.norm_natCast_eq_one_iff (p := 2) (n := 3)
    simpa using this.2 (by norm_num)
  have h2 : ‖(2 : ℚ_[2])‖ = 2⁻¹ := by
    have := Padic.norm_p (p := 2)
    simpa using this
  rw [h1, norm_div, norm_pow, norm_pow, h3, h2]
  simp

theorem norm_hPar_pow (n : ℕ) : ‖(hPar : ℚ_[2]) ^ n‖ = ((2 : ℝ) ^ (8 * n))⁻¹ := by
  rw [norm_pow, norm_hPar, inv_pow, pow_mul]

/-- tail bound -/
theorem tail_bound (D L : ℕ) (g : ℕ → ℤ) (V : ℚ_[2])
    (hV : HasSum (fun n => (g n : ℚ_[2]) * (hPar : ℚ_[2]) ^ n) V) (p q : ℕ → ℤ)
    (hp : ∀ n, D < n → p n = 0)
    (hconv : ∀ n < L, ∑ i ∈ Finset.range (D + 1), q i * (if i ≤ n then g (n - i) else 0) = p n) :
    ‖(∑ i ∈ Finset.range (D + 1), (p i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i) -
        (∑ i ∈ Finset.range (D + 1), (q i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i) * V‖ ≤
      ((2 : ℝ) ^ (8 * L))⁻¹ := by
  have h1 := hasSum_conv (D + 1) (fun i => (q i : ℚ_[2])) (fun n => (g n : ℚ_[2]))
    (hPar : ℚ_[2]) V hV
  have h2 : HasSum (fun n => (p n : ℚ_[2]) * (hPar : ℚ_[2]) ^ n)
      (∑ i ∈ Finset.range (D + 1), (p i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i) := by
    apply hasSum_sum_of_ne_finset_zero
    intro n hn
    have : D < n := by simpa using hn
    simp [hp n this]
  have h3 := h2.sub h1
  rw [← h3.tsum_eq]
  apply IsUltrametricDist.norm_tsum_le_of_forall_le_of_nonneg (by positivity)
  intro n
  by_cases hn : n < L
  · have hc : (∑ i ∈ Finset.range (D + 1), (q i : ℚ_[2]) *
        (if i ≤ n then (g (n - i) : ℚ_[2]) else 0)) = (p n : ℚ_[2]) := by
      rw [← hconv n hn]; push_cast; rfl
    rw [hc, sub_self, norm_zero]; positivity
  · rw [← sub_mul, norm_mul, norm_hPar_pow]
    have hint : ∀ z : ℤ, ‖(z : ℚ_[2])‖ ≤ 1 := fun z => Padic.norm_int_le_one z
    have hz : ‖(p n : ℚ_[2]) - ∑ i ∈ Finset.range (D + 1), (q i : ℚ_[2]) *
        (if i ≤ n then (g (n - i) : ℚ_[2]) else 0)‖ ≤ 1 := by
      have : (p n : ℚ_[2]) - ∑ i ∈ Finset.range (D + 1), (q i : ℚ_[2]) *
          (if i ≤ n then (g (n - i) : ℚ_[2]) else 0) =
          ((p n - ∑ i ∈ Finset.range (D + 1), q i * (if i ≤ n then g (n - i) else 0) : ℤ) : ℚ_[2]) := by
        push_cast; rfl
      rw [this]; exact hint _
    calc _ ≤ 1 * ((2 : ℝ) ^ (8 * n))⁻¹ := by
          apply mul_le_mul hz le_rfl (by positivity) (by norm_num)
      _ ≤ _ := by
          rw [one_mul]
          apply inv_anti₀ (by positivity)
          exact pow_le_pow_right₀ (by norm_num) (by omega)


/-- Integer evaluation `6561^D P(h)`. -/
def evalInt (P : ℤ[X]) (D : ℕ) : ℤ :=
  ∑ i ∈ Finset.range (D + 1), P.coeff i * 256 ^ i * 6561 ^ (D - i)

theorem evalInt_cast (P : ℤ[X]) (D : ℕ) (hD : P.natDegree ≤ D) :
    ((evalInt P D : ℤ) : ℚ) = 6561 ^ D * aeval hPar P := by
  rw [aeval_eq_sum_range' (Nat.lt_succ_of_le hD)]
  unfold evalInt
  push_cast
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  have hi' : i ≤ D := by simpa [Nat.lt_succ_iff] using hi
  simp only [zsmul_eq_mul, hPar]
  have : (6561 : ℚ) ^ D = 6561 ^ i * 6561 ^ (D - i) := by
    rw [← pow_add]; congr 1; omega
  rw [this, div_pow]
  field_simp

theorem evalInt_cast2 (P : ℤ[X]) (D : ℕ) :
    ((evalInt P D : ℤ) : ℚ_[2]) = 6561 ^ D * ∑ i ∈ Finset.range (D + 1),
      (P.coeff i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i := by
  unfold evalInt
  push_cast
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  have hi' : i ≤ D := by simpa [Nat.lt_succ_iff] using hi
  have h6 : (6561 : ℚ_[2]) ≠ 0 := by
    intro h
    have := congrArg (fun x : ℚ_[2] => ‖x‖) h
    have h3 : ‖(3 : ℚ_[2])‖ = 1 := by
      have := Padic.norm_natCast_eq_one_iff (p := 2) (n := 3)
      simpa using this.2 (by norm_num)
    have h2 : ‖(6561 : ℚ_[2])‖ = 1 := by
      have : (6561 : ℚ_[2]) = 3 ^ 8 := by norm_num
      rw [this, norm_pow, h3]; simp
    simp [h2] at this
  have : (6561 : ℚ_[2]) ^ D = 6561 ^ i * 6561 ^ (D - i) := by
    rw [← pow_add]; congr 1; omega
  have hh : (hPar : ℚ_[2]) = 256 / 6561 := by unfold hPar; push_cast; norm_num
  rw [this, hh, div_pow]
  field_simp

theorem geom_identity (D : ℕ) :
    6305 * ∑ i ∈ Finset.range (D + 1), (256 : ℤ) ^ i * 6561 ^ (D - i) + 256 ^ (D + 1) =
      6561 ^ (D + 1) := by
  induction D with
  | zero => norm_num
  | succ D ih =>
    have hS : ∑ i ∈ Finset.range (D + 1 + 1), (256 : ℤ) ^ i * 6561 ^ (D + 1 - i) =
        6561 * ∑ i ∈ Finset.range (D + 1), (256 : ℤ) ^ i * 6561 ^ (D - i) + 256 ^ (D + 1) := by
      rw [Finset.sum_range_succ, Finset.mul_sum]
      congr 1
      · apply Finset.sum_congr rfl
        intro i hi
        have hi' : i ≤ D := by simpa [Nat.lt_succ_iff] using hi
        rw [show D + 1 - i = (D - i) + 1 by omega]
        ring
      · simp
    rw [hS]
    have : 6305 * (6561 * ∑ i ∈ Finset.range (D + 1), (256 : ℤ) ^ i * 6561 ^ (D - i) +
        256 ^ (D + 1)) + 256 ^ (D + 1 + 1) =
        6561 * (6305 * ∑ i ∈ Finset.range (D + 1), (256 : ℤ) ^ i * 6561 ^ (D - i) +
        256 ^ (D + 1)) := by ring
    rw [this, ih]; ring

theorem abs_evalInt_le (P : ℤ[X]) (D : ℕ) (M : ℤ) (hM : ∀ i, |P.coeff i| ≤ M) :
    6305 * |evalInt P D| ≤ M * 6561 ^ (D + 1) := by
  have h0 : 0 ≤ M := le_trans (abs_nonneg _) (hM 0)
  have h1 : |evalInt P D| ≤ M * ∑ i ∈ Finset.range (D + 1), (256 : ℤ) ^ i * 6561 ^ (D - i) := by
    unfold evalInt
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : (0:ℤ) ≤ 256 ^ i),
      abs_of_nonneg (by positivity : (0:ℤ) ≤ 6561 ^ (D - i))]
    have := hM i
    have hp : (0:ℤ) ≤ 256 ^ i * 6561 ^ (D - i) := by positivity
    nlinarith
  have h2 := geom_identity D
  have h3 : (0:ℤ) ≤ 256 ^ (D + 1) := by positivity
  calc 6305 * |evalInt P D| ≤ 6305 * (M * ∑ i ∈ Finset.range (D + 1), (256 : ℤ) ^ i * 6561 ^ (D - i)) := by
        linarith
    _ = M * (6305 * ∑ i ∈ Finset.range (D + 1), (256 : ℤ) ^ i * 6561 ^ (D - i)) := by ring
    _ ≤ M * 6561 ^ (D + 1) := by
        apply mul_le_mul_of_nonneg_left _ h0
        linarith

theorem small_kernel (n m c B : ℕ) (E : Fin m → Fin n → ℤ) (hE : ∀ i j, |E i j| ≤ c)
    (hcard : (2 * (n * c * B) + 1) ^ m < (B + 1) ^ n) :
    ∃ v : Fin n → ℤ, v ≠ 0 ∧ (∀ j, |v j| ≤ B) ∧ ∀ i, ∑ j, E i j * v j = 0 := by
  classical
  let s : Finset (Fin n → ℤ) := Fintype.piFinset (fun _ => Finset.Icc (0 : ℤ) B)
  let t : Finset (Fin m → ℤ) :=
    Fintype.piFinset (fun _ => Finset.Icc (-((n * c * B : ℕ) : ℤ)) ((n * c * B : ℕ) : ℤ))
  have hs : s.card = (B + 1) ^ n := by
    simp [s, Fintype.card_piFinset]
  have ht : t.card = (2 * (n * c * B) + 1) ^ m := by
    simp only [t, Fintype.card_piFinset, Int.card_Icc, Finset.prod_const, Finset.card_univ,
      Fintype.card_fin]
    congr 1
    omega
  let f : (Fin n → ℤ) → (Fin m → ℤ) := fun x i => ∑ j, E i j * x j
  have hmaps : ∀ x ∈ s, f x ∈ t := by
    intro x hx
    simp only [s, Fintype.mem_piFinset, Finset.mem_Icc] at hx
    simp only [t, Fintype.mem_piFinset, Finset.mem_Icc, f]
    intro i
    have hb : |∑ j, E i j * x j| ≤ ((n * c * B : ℕ) : ℤ) := by
      refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
      calc ∑ j, |E i j * x j| ≤ ∑ _j : Fin n, ((c * B : ℕ) : ℤ) := by
            apply Finset.sum_le_sum
            intro j _
            rw [abs_mul, abs_of_nonneg (hx j).1]
            push_cast
            exact mul_le_mul (hE i j) (hx j).2 (hx j).1 (by positivity)
        _ = ((n * c * B : ℕ) : ℤ) := by simp [mul_assoc]
    exact abs_le.mp hb
  have hlt : t.card < s.card := by rw [hs, ht]; exact hcard
  obtain ⟨x, hx, y, hy, hne, hxy⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hlt hmaps
  refine ⟨x - y, sub_ne_zero.mpr hne, ?_, ?_⟩
  · intro j
    simp only [s, Fintype.mem_piFinset, Finset.mem_Icc] at hx hy
    simp only [Pi.sub_apply]
    rw [abs_le]
    constructor <;> linarith [(hx j).1, (hx j).2, (hy j).1, (hy j).2]
  · intro i
    have := congrFun hxy i
    simp only [f] at this
    simp only [Pi.sub_apply, mul_sub, Finset.sum_sub_distrib, this, sub_self]

/-- The linear polynomial `6561 X - 256` vanishing at `h`. -/
noncomputable def linR : ℤ[X] := C 6561 * X - C 256

theorem linR_primitive : linR.IsPrimitive := by
  intro r hr
  have h1 : r ∣ linR.coeff 1 := (Polynomial.C_dvd_iff_dvd_coeff _ _).mp hr 1
  have h0 : r ∣ linR.coeff 0 := (Polynomial.C_dvd_iff_dvd_coeff _ _).mp hr 0
  simp [linR, coeff_X] at h1 h0
  have hc : IsCoprime (6561 : ℤ) 256 := Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num)
  exact hc.isUnit_of_dvd' h1 h0

theorem linR_dvd (P : ℤ[X]) (h : aeval hPar P = 0) : linR ∣ P := by
  rw [Polynomial.IsPrimitive.Int.dvd_iff_map_cast_dvd_map_cast _ _ linR_primitive]
  have hR : linR.map (Int.castRingHom ℚ) = C 6561 * (X - C hPar) := by
    simp only [linR, Polynomial.map_sub, Polynomial.map_mul, map_C, Polynomial.map_X, hPar]
    simp only [eq_intCast, Int.cast_ofNat]
    rw [mul_sub, ← C_mul]
    norm_num
  rw [hR]
  rw [Polynomial.C_mul_dvd (by norm_num)]
  rw [Polynomial.dvd_iff_isRoot]
  rw [Polynomial.IsRoot]
  rw [aeval_def, eval₂_eq_eval_map] at h
  simpa using h

theorem linR_natDegree : linR.natDegree = 1 := by
  unfold linR
  rw [sub_eq_add_neg, ← C_neg]
  exact natDegree_linear (by norm_num)

theorem linR_ne_zero : linR ≠ 0 := by
  intro h; have := linR_natDegree; rw [h] at this; simp at this

theorem coeff_linR_mul (C' : ℤ[X]) (i : ℕ) :
    (linR * C').coeff (i + 1) = 6561 * C'.coeff i - 256 * C'.coeff (i + 1) := by
  unfold linR
  rw [sub_mul, coeff_sub, mul_assoc, coeff_C_mul, coeff_X_mul, coeff_C_mul]

theorem coeff_linR_mul_zero (C' : ℤ[X]) :
    (linR * C').coeff 0 = - 256 * C'.coeff 0 := by
  unfold linR
  rw [sub_mul, coeff_sub, mul_assoc, coeff_C_mul, coeff_C_mul]
  simp

theorem coeff_bound_div (K : ℤ) (hK : 0 ≤ K) (C' C : ℤ[X]) (h : linR * C' = C)
    (hC : ∀ i, |C.coeff i| ≤ K) : ∀ i, |C'.coeff i| ≤ K := by
  have key : ∀ t i, C'.natDegree + 1 ≤ i + t → |C'.coeff i| ≤ K := by
    intro t
    induction t with
    | zero =>
      intro i hi
      rw [coeff_eq_zero_of_natDegree_lt (by omega)]; simpa using hK
    | succ t ih =>
      intro i hi
      have h1 := ih (i + 1) (by omega)
      have h2 := hC (i + 1)
      rw [← h, coeff_linR_mul] at h2
      rw [abs_le] at h1 h2 ⊢
      constructor <;> nlinarith [h1.1, h1.2, h2.1, h2.2]
  intro i
  exact key (C'.natDegree + 1) i (by omega)

theorem series_cancel (S : ℕ → ℤ) (L : ℕ)
    (h : ∀ k < L, (6561 * (if k = 0 then 0 else S (k - 1)) - 256 * S k) = 0) :
    ∀ k < L, S k = 0 := by
  intro k
  induction k with
  | zero => intro hk; have := h 0 hk; simp at this; omega
  | succ k ih =>
    intro hk
    have h1 := h (k + 1) hk
    have h2 := ih (by omega)
    simp at h1
    rw [h2] at h1
    omega


theorem coeff_linR_ps (S : PowerSeries ℤ) (k : ℕ) :
    PowerSeries.coeff k ((linR : PowerSeries ℤ) * S) =
      6561 * (if k = 0 then 0 else PowerSeries.coeff (k - 1) S) - 256 * PowerSeries.coeff k S := by
  have h : (linR : PowerSeries ℤ) = PowerSeries.C 6561 * PowerSeries.X - PowerSeries.C 256 := by
    unfold linR
    rw [Polynomial.coe_sub, Polynomial.coe_mul, Polynomial.coe_C, Polynomial.coe_C,
      Polynomial.coe_X]
  rw [h, sub_mul, map_sub, mul_assoc, PowerSeries.coeff_C_mul, PowerSeries.coeff_C_mul]
  cases k with
  | zero => simp
  | succ k => simp [PowerSeries.coeff_succ_X_mul]

/-- The parameter pairs of the coefficient count. -/
def Good (g : ℕ → ℤ) (D L K : ℕ) (P Q : ℤ[X]) : Prop :=
  P.natDegree ≤ D ∧ Q.natDegree ≤ D ∧ Q ≠ 0 ∧
  (∀ k < L, PowerSeries.coeff k
    ((Q : PowerSeries ℤ) * PowerSeries.mk g - (P : PowerSeries ℤ)) = 0) ∧
  (∀ i, |P.coeff i| ≤ K ∧ |Q.coeff i| ≤ K)

theorem good_step (g : ℕ → ℤ) (D L K : ℕ) (P Q : ℤ[X]) (hg : Good g D L K P Q)
    (hP : aeval hPar P = 0) (hQ : aeval hPar Q = 0) :
    ∃ P' Q' : ℤ[X], Good g D L K P' Q' ∧ Q'.natDegree < Q.natDegree := by
  obtain ⟨hPd, hQd, hQ0, hser, hcoef⟩ := hg
  obtain ⟨P', hP'⟩ := linR_dvd P hP
  obtain ⟨Q', hQ'⟩ := linR_dvd Q hQ
  have hQ'0 : Q' ≠ 0 := by
    rintro rfl; apply hQ0; rw [hQ']; simp
  have hQdeg : Q.natDegree = 1 + Q'.natDegree := by
    rw [hQ', natDegree_mul linR_ne_zero hQ'0, linR_natDegree]
  refine ⟨P', Q', ⟨?_, by omega, hQ'0, ?_, ?_⟩, by omega⟩
  · by_cases h0 : P' = 0
    · simp [h0]
    · have : P.natDegree = 1 + P'.natDegree := by
        rw [hP', natDegree_mul linR_ne_zero h0, linR_natDegree]
      omega
  · have hs : ∀ k < L, PowerSeries.coeff k ((linR : PowerSeries ℤ) *
        ((Q' : PowerSeries ℤ) * PowerSeries.mk g - (P' : PowerSeries ℤ))) = 0 := by
      intro k hk
      have := hser k hk
      rw [hP', hQ'] at this
      simpa [Polynomial.coe_mul, mul_sub, mul_assoc] using this
    apply series_cancel (fun k => PowerSeries.coeff k
      ((Q' : PowerSeries ℤ) * PowerSeries.mk g - (P' : PowerSeries ℤ))) L
    intro k hk
    have := hs k hk
    rw [coeff_linR_ps] at this
    simpa using this
  · intro i
    exact ⟨coeff_bound_div K (by positivity) P' P hP'.symm (fun i => (hcoef i).1) i,
      coeff_bound_div K (by positivity) Q' Q hQ'.symm (fun i => (hcoef i).2) i⟩

theorem exists_nonvanishing (g : ℕ → ℤ) (D L K : ℕ) :
    ∀ d : ℕ, ∀ P Q : ℤ[X], Good g D L K P Q → Q.natDegree ≤ d →
      ∃ P' Q' : ℤ[X], Good g D L K P' Q' ∧ (aeval hPar P' ≠ 0 ∨ aeval hPar Q' ≠ 0) := by
  intro d
  induction d with
  | zero =>
    intro P Q hg hd
    by_cases h : aeval hPar P = 0 ∧ aeval hPar Q = 0
    · exfalso
      obtain ⟨Q', hQ'⟩ := linR_dvd Q h.2
      have hQ'0 : Q' ≠ 0 := by
        rintro rfl; apply hg.2.2.1; rw [hQ']; simp
      have : Q.natDegree = 1 + Q'.natDegree := by
        rw [hQ', natDegree_mul linR_ne_zero hQ'0, linR_natDegree]
      omega
    · exact ⟨P, Q, hg, by tauto⟩
  | succ d ih =>
    intro P Q hg hd
    by_cases h : aeval hPar P = 0 ∧ aeval hPar Q = 0
    · obtain ⟨P', Q', hg', hlt⟩ := good_step g D L K P Q hg h.1 h.2
      exact ih P' Q' hg' (by omega)
    · exact ⟨P, Q, hg, by tauto⟩

theorem sum_ite_inj (e : ℕ → ℕ) (hinj : Function.Injective e) (hle : ∀ k, k ≤ e k)
    (w : ℕ → ℤ) (t : ℕ) :
    ∑ k ∈ Finset.range (t + 1), (if e k = t then w k else 0) = 0 ∨
      ∃ k, e k = t ∧ ∑ k ∈ Finset.range (t + 1), (if e k = t then w k else 0) = w k := by
  by_cases h : ∃ k, e k = t
  · obtain ⟨k0, hk0⟩ := h
    right
    refine ⟨k0, hk0, ?_⟩
    rw [Finset.sum_eq_single_of_mem k0 (by have := hle k0; simp; omega)]
    · simp [hk0]
    · intro k _ hk
      have : e k ≠ t := fun h => hk (hinj (h.trans hk0.symm))
      simp [this]
  · left
    apply Finset.sum_eq_zero
    intro k _
    have : e k ≠ t := fun h' => h ⟨k, h'⟩
    simp [this]

theorem no_cross_even (k k' : ℕ) : k' ^ 2 + 3 * k' + 1 ≠ k ^ 2 + 2 * k := by
  rcases lt_or_ge k' k with h | h
  · nlinarith
  · nlinarith

theorem no_cross_odd (k k' : ℕ) : k' ^ 2 + 2 * k' ≠ k ^ 2 + 3 * k + 1 := by
  rcases le_or_gt k' k with h | h
  · nlinarith
  · nlinarith

theorem fCoef_eq_add (n : ℕ) :
    fCoef n = (∑ k ∈ Finset.range (n + 1), (if k ^ 2 + 2 * k = n then 9 * 6 ^ k else 0)) +
      ∑ k ∈ Finset.range (n + 1), (if k ^ 2 + 3 * k + 1 = n then 8 * 6 ^ k else 0) := by
  unfold fCoef
  rw [Finset.sum_add_distrib]

theorem inj_even : Function.Injective (fun k : ℕ => k ^ 2 + 2 * k) := by
  intro a b h
  simp only at h
  nlinarith [sq_nonneg ((a : ℤ) - b)]

theorem inj_odd : Function.Injective (fun k : ℕ => k ^ 2 + 3 * k + 1) := by
  intro a b h
  simp only at h
  by_contra hne
  rcases lt_or_gt_of_ne hne with h1 | h1 <;> nlinarith

theorem fCoef_even (k : ℕ) : fCoef (k ^ 2 + 2 * k) = 9 * 6 ^ k := by
  rw [fCoef_eq_add]
  have h1 : ∑ j ∈ Finset.range (k ^ 2 + 2 * k + 1),
      (if j ^ 2 + 3 * j + 1 = k ^ 2 + 2 * k then (8 : ℤ) * 6 ^ j else 0) = 0 := by
    apply Finset.sum_eq_zero
    intro j _
    simp [no_cross_even k j]
  have h2 := sum_ite_inj (fun k : ℕ => k ^ 2 + 2 * k) inj_even (fun k => by show k ≤ k ^ 2 + 2 * k; nlinarith)
    (fun k => (9 : ℤ) * 6 ^ k) (k ^ 2 + 2 * k)
  rw [h1, add_zero]
  rcases h2 with h2 | ⟨k', hk', h2⟩
  · exfalso
    have : (k ^ 2 + 2 * k = k ^ 2 + 2 * k) := rfl
    rw [Finset.sum_eq_single_of_mem k (by simp; nlinarith)] at h2
    · simp at h2
    · intro j _ hj
      have : ¬ (j ^ 2 + 2 * j = k ^ 2 + 2 * k) := fun h => hj (inj_even h)
      simp [this]
  · have := inj_even hk'
    rw [h2, this]

theorem fCoef_odd (k : ℕ) : fCoef (k ^ 2 + 3 * k + 1) = 8 * 6 ^ k := by
  rw [fCoef_eq_add]
  have h1 : ∑ j ∈ Finset.range (k ^ 2 + 3 * k + 1 + 1),
      (if j ^ 2 + 2 * j = k ^ 2 + 3 * k + 1 then (9 : ℤ) * 6 ^ j else 0) = 0 := by
    apply Finset.sum_eq_zero
    intro j _
    simp [no_cross_odd k j]
  have h2 := sum_ite_inj (fun k : ℕ => k ^ 2 + 3 * k + 1) inj_odd (fun k => by show k ≤ k ^ 2 + 3 * k + 1; nlinarith)
    (fun k => (8 : ℤ) * 6 ^ k) (k ^ 2 + 3 * k + 1)
  rw [h1, zero_add]
  rcases h2 with h2 | ⟨k', hk', h2⟩
  · exfalso
    rw [Finset.sum_eq_single_of_mem k (by simp; nlinarith)] at h2
    · simp at h2
    · intro j _ hj
      have : ¬ (j ^ 2 + 3 * j + 1 = k ^ 2 + 3 * k + 1) := fun h => hj (inj_odd h)
      simp only [this, ↓reduceIte]
  · have := inj_odd hk'
    rw [h2, this]

theorem fCoef_bound (t s : ℕ) (hts : t < (s + 1) ^ 2) : 0 ≤ fCoef t ∧ fCoef t ≤ 17 * 6 ^ s := by
  rw [fCoef_eq_add]
  have hA := sum_ite_inj (fun k : ℕ => k ^ 2 + 2 * k) inj_even (fun k => by show k ≤ k ^ 2 + 2 * k; nlinarith)
    (fun k => (9 : ℤ) * 6 ^ k) t
  have hB := sum_ite_inj (fun k : ℕ => k ^ 2 + 3 * k + 1) inj_odd
    (fun k => by show k ≤ k ^ 2 + 3 * k + 1; nlinarith) (fun k => (8 : ℤ) * 6 ^ k) t
  have h6 : ∀ k, k ≤ s → (6 : ℤ) ^ k ≤ 6 ^ s := fun k hk => pow_le_pow_right₀ (by norm_num) hk
  have hA' : 0 ≤ (∑ k ∈ Finset.range (t + 1), (if k ^ 2 + 2 * k = t then (9 : ℤ) * 6 ^ k else 0)) ∧
      (∑ k ∈ Finset.range (t + 1), (if k ^ 2 + 2 * k = t then (9 : ℤ) * 6 ^ k else 0)) ≤
        9 * 6 ^ s := by
    rcases hA with h | ⟨k, hk, h⟩
    · rw [h]; constructor <;> positivity
    · rw [h]
      have : k ≤ s := by
        by_contra hc
        push Not at hc
        have : (s + 1) ^ 2 ≤ k ^ 2 := by nlinarith
        have hk : k ^ 2 + 2 * k = t := hk
        nlinarith
      constructor
      · positivity
      · have := h6 k this; linarith
  have hB' : 0 ≤ (∑ k ∈ Finset.range (t + 1), (if k ^ 2 + 3 * k + 1 = t then (8 : ℤ) * 6 ^ k else 0)) ∧
      (∑ k ∈ Finset.range (t + 1), (if k ^ 2 + 3 * k + 1 = t then (8 : ℤ) * 6 ^ k else 0)) ≤
        8 * 6 ^ s := by
    rcases hB with h | ⟨k, hk, h⟩
    · rw [h]; constructor <;> positivity
    · rw [h]
      have : k ≤ s := by
        by_contra hc
        push Not at hc
        have : (s + 1) ^ 2 ≤ k ^ 2 := by nlinarith
        have hk : k ^ 2 + 3 * k + 1 = t := hk
        nlinarith
      constructor
      · positivity
      · have := h6 k this; linarith
  constructor <;> linarith [hA'.1, hA'.2, hB'.1, hB'.2]

theorem fCoef_le_cL (D t : ℕ) (ht : t < degL D) : |fCoef t| ≤ (cL D : ℤ) := by
  have h := fCoef_bound t (Nat.sqrt (degL D)) (lt_trans ht (Nat.lt_succ_sqrt' (degL D)))
  rw [abs_of_nonneg h.1]
  unfold cL
  push_cast
  exact h.2

theorem degL_ge (D : ℕ) : D + 1 ≤ degL D := by
  unfold degL; omega

theorem degL_five (D : ℕ) : 5 * (degL D - D - 1) ≤ 4 * D := by
  unfold degL; omega

theorem box_card (D : ℕ) :
    (2 * ((D + 1) * cL D * boxB D) + 1) ^ (degL D - D - 1) < (boxB D + 1) ^ (D + 1) := by
  have hc : 1 ≤ cL D := by
    unfold cL; exact Nat.one_le_iff_ne_zero.mpr (by positivity)
  set A := 2 * (D + 1) * cL D + 1 with hA
  have hA1 : 1 ≤ A := by omega
  have hB : boxB D = A ^ 4 := rfl
  have hB1 : 1 ≤ boxB D := by rw [hB]; exact Nat.one_le_pow _ _ (by omega)
  have h1 : 2 * ((D + 1) * cL D * boxB D) + 1 ≤ A * boxB D := by
    have : A * boxB D = 2 * ((D + 1) * cL D * boxB D) + boxB D := by
      rw [hA]; ring
    omega
  calc (2 * ((D + 1) * cL D * boxB D) + 1) ^ (degL D - D - 1)
      ≤ (A * boxB D) ^ (degL D - D - 1) := Nat.pow_le_pow_left h1 _
    _ = A ^ (5 * (degL D - D - 1)) := by rw [mul_pow, hB, ← pow_mul, ← pow_add]; ring_nf
    _ ≤ A ^ (4 * (D + 1)) := Nat.pow_le_pow_right hA1 (by have := degL_five D; omega)
    _ = (boxB D) ^ (D + 1) := by rw [hB, ← pow_mul]
    _ < (boxB D + 1) ^ (D + 1) := Nat.pow_lt_pow_left (by omega) (by omega)

theorem exists_good (D : ℕ) (hD : 1 ≤ D) :
    ∃ P Q : ℤ[X], Good fCoef D (degL D) (normK D) P Q := by
  have hL := degL_ge D
  let E : Fin (degL D - D - 1) → Fin (D + 1) → ℤ := fun i j => fCoef (D + 1 + i - j)
  have hE : ∀ i j, |E i j| ≤ ((cL D : ℕ) : ℤ) := by
    intro i j
    apply fCoef_le_cL
    have := i.2
    have := j.2
    omega
  obtain ⟨v, hv0, hvB, hvE⟩ :=
    small_kernel (D + 1) (degL D - D - 1) (cL D) (boxB D) E hE (box_card D)
  let q : ℕ → ℤ := fun j => if h : j < D + 1 then v ⟨j, h⟩ else 0
  have hqz : ∀ i, D + 1 ≤ i → q i = 0 := by
    intro i hi; simp [q]; omega
  have hqv : ∀ j : Fin (D + 1), q j = v j := by
    intro j
    show (if h : (j : ℕ) < D + 1 then v ⟨j, h⟩ else 0) = v j
    simp only [j.2, ↓reduceDIte]
  have hqB : ∀ i, |q i| ≤ (boxB D : ℤ) := by
    intro i
    by_cases h : i < D + 1
    · have := hvB ⟨i, h⟩
      show |(if h : i < D + 1 then v ⟨i, h⟩ else 0)| ≤ _
      simp only [h, ↓reduceDIte]; exact this
    · rw [hqz i (by omega)]; simp
  let cv : ℕ → ℤ := fun i =>
    ∑ j ∈ Finset.range (D + 1), q j * (if j ≤ i then fCoef (i - j) else 0)
  let Q : ℤ[X] := ∑ j ∈ Finset.range (D + 1), C (q j) * X ^ j
  let P : ℤ[X] := ∑ i ∈ Finset.range (D + 1), C (cv i) * X ^ i
  have hQc : ∀ i, Q.coeff i = q i := by
    intro i
    simp only [Q, finsetSum_coeff, coeff_C_mul_X_pow]
    rw [Finset.sum_ite_eq]
    by_cases h : i ∈ Finset.range (D + 1)
    · simp [h]
    · simp only [h, ↓reduceIte]
      rw [hqz i (by simpa using h)]
  have hPc : ∀ i, P.coeff i = if i < D + 1 then cv i else 0 := by
    intro i
    simp only [P, finsetSum_coeff, coeff_C_mul_X_pow]
    rw [Finset.sum_ite_eq]
    simp
  have hQdeg : Q.natDegree ≤ D := by
    rw [natDegree_le_iff_coeff_eq_zero]
    intro i hi
    rw [hQc]; exact hqz i (by omega)
  have hPdeg : P.natDegree ≤ D := by
    rw [natDegree_le_iff_coeff_eq_zero]
    intro i hi
    rw [hPc]; simp; omega
  have hQ0 : Q ≠ 0 := by
    intro h
    apply hv0
    funext j
    have := hQc j
    rw [h, coeff_zero, hqv] at this
    simpa using this.symm
  have hprod : ∀ k, PowerSeries.coeff k ((Q : PowerSeries ℤ) * PowerSeries.mk fCoef) = cv k := by
    intro k
    rw [coeff_polyMul Q fCoef (D + 1) (by omega)]
    apply Finset.sum_congr rfl
    intro j _
    rw [hQc]
  refine ⟨P, Q, hPdeg, hQdeg, hQ0, ?_, ?_⟩
  · intro k hk
    rw [map_sub, hprod, Polynomial.coeff_coe, hPc]
    by_cases hkD : k < D + 1
    · simp [hkD]
    · simp only [hkD, ↓reduceIte, sub_zero]
      have hsum := hvE ⟨k - D - 1, by omega⟩
      have h1 : ∑ j : Fin (D + 1), E ⟨k - D - 1, by omega⟩ j * v j =
          ∑ j ∈ Finset.range (D + 1), fCoef (k - j) * q j := by
        rw [← Fin.sum_univ_eq_sum_range (fun j => fCoef (k - j) * q j) (D + 1)]
        apply Finset.sum_congr rfl
        intro j _
        simp only [E, hqv]
        congr 3
        omega
      rw [h1] at hsum
      unfold cv
      rw [← hsum]
      apply Finset.sum_congr rfl
      intro j hj
      have : j ≤ k := by simp at hj; omega
      simp [this, mul_comm]
  · intro i
    have hK : (boxB D : ℤ) ≤ (normK D : ℤ) := by
      have hc : 1 ≤ cL D := by
        unfold cL; exact Nat.one_le_iff_ne_zero.mpr (by positivity)
      unfold normK
      have : boxB D ≤ (D + 1) * cL D * boxB D := by
        have : 1 ≤ (D + 1) * cL D := Nat.mul_pos (by omega) (by omega)
        nlinarith
      exact_mod_cast this
    constructor
    · rw [hPc]
      by_cases hi : i < D + 1
      · simp only [hi, ↓reduceIte]
        unfold cv
        refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
        calc ∑ j ∈ Finset.range (D + 1), |q j * (if j ≤ i then fCoef (i - j) else 0)|
            ≤ ∑ _j ∈ Finset.range (D + 1), ((boxB D : ℕ) : ℤ) * ((cL D : ℕ) : ℤ) := by
              apply Finset.sum_le_sum
              intro j _
              rw [abs_mul]
              apply mul_le_mul (hqB j) _ (abs_nonneg _) (by positivity)
              split_ifs with h
              · exact fCoef_le_cL D _ (by omega)
              · simp
          _ = (normK D : ℤ) := by
              simp [normK]; ring
      · simp only [hi, ↓reduceIte]; simp
    · rw [hQc]; exact (hqB i).trans hK

theorem good_tail (g : ℕ → ℤ) (V : ℚ_[2])
    (hV : HasSum (fun n => (g n : ℚ_[2]) * (hPar : ℚ_[2]) ^ n) V) (D L : ℕ) (P Q : ℤ[X])
    (hPd : P.natDegree ≤ D) (hQd : Q.natDegree ≤ D)
    (hser : ∀ k < L, PowerSeries.coeff k
      ((Q : PowerSeries ℤ) * PowerSeries.mk g - (P : PowerSeries ℤ)) = 0) :
    ‖(∑ i ∈ Finset.range (D + 1), (P.coeff i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i) -
        (∑ i ∈ Finset.range (D + 1), (Q.coeff i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i) * V‖ ≤
      ((2 : ℝ) ^ (8 * L))⁻¹ := by
  apply tail_bound D L g V hV P.coeff Q.coeff
  · intro n hn; exact coeff_eq_zero_of_natDegree_lt (by omega)
  · intro n hn
    have := hser n hn
    rw [map_sub, Polynomial.coeff_coe, coeff_polyMul Q g (D + 1) (by omega)] at this
    linarith

theorem bitSum_reset (j : ℕ) : L3435.bitSum resetBit j = (j + 1) / 2 := by
  induction j with
  | zero => simp [L3435.bitSum]
  | succ j ih =>
    unfold L3435.bitSum at ih ⊢
    rw [Finset.sum_Icc_succ_top (by omega), ih]
    unfold resetBit
    omega

theorem norm_two_pow_div_three_pow (T U : ℕ) :
    ‖((2 : ℚ_[2]) ^ T / (3 : ℚ_[2]) ^ U)‖ = ((2 : ℝ) ^ T)⁻¹ := by
  have h3 : ‖(3 : ℚ_[2])‖ = 1 := by
    have := Padic.norm_natCast_eq_one_iff (p := 2) (n := 3)
    simpa using this.2 (by norm_num)
  have h2 : ‖(2 : ℚ_[2])‖ = 2⁻¹ := by
    have := Padic.norm_p (p := 2)
    simpa using this
  rw [norm_div, norm_pow, norm_pow, h3, h2]
  simp

theorem coef_summable : Summable (fun j => (L3435.coef resetBit j : ℚ_[2])) := by
  apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
  rw [Nat.cofinite_eq_atTop, tendsto_zero_iff_norm_tendsto_zero]
  have hle : ∀ j, ‖(L3435.coef resetBit j : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ j := by
    intro j
    have : (L3435.coef resetBit j : ℚ_[2]) =
        (2 : ℚ_[2]) ^ L3435.expT resetBit j / (3 : ℚ_[2]) ^ L3435.expU resetBit j := by
      unfold L3435.coef; push_cast; rfl
    rw [this, norm_two_pow_div_three_pow, one_div, inv_pow]
    apply inv_anti₀ (by positivity)
    apply pow_le_pow_right₀ (by norm_num)
    unfold L3435.expT
    nlinarith
  exact squeeze_zero (fun j => norm_nonneg _) hle
    (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num))

theorem bank_hasSum :
    HasSum (fun j => (L3435.coef resetBit j : ℚ_[2])) (L3435.bank resetBit) :=
  coef_summable.hasSum

/-- The exponent of the `j`-th term of `F`: `k^2 + 2k` for `j = 2k` and `k^2 + 3k + 1` for
`j = 2k + 1`. -/
def eIdx (j : ℕ) : ℕ :=
  (j / 2) ^ 2 + 2 * (j / 2) + (j % 2) * (j / 2 + 1)

theorem eIdx_even (k : ℕ) : eIdx (2 * k) = k ^ 2 + 2 * k := by
  unfold eIdx
  have h1 : 2 * k / 2 = k := by omega
  have h2 : 2 * k % 2 = 0 := by omega
  rw [h1, h2]; ring

theorem eIdx_odd (k : ℕ) : eIdx (2 * k + 1) = k ^ 2 + 3 * k + 1 := by
  unfold eIdx
  have h1 : (2 * k + 1) / 2 = k := by omega
  have h2 : (2 * k + 1) % 2 = 1 := by omega
  rw [h1, h2]; ring

theorem eIdx_injective : Function.Injective eIdx := by
  intro j j' h
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' j <;> obtain ⟨k', rfl | rfl⟩ := Nat.even_or_odd' j'
  · rw [eIdx_even, eIdx_even] at h; rw [inj_even h]
  · rw [eIdx_even, eIdx_odd] at h; exact absurd h.symm (no_cross_even k k')
  · rw [eIdx_odd, eIdx_even] at h; exact absurd h (no_cross_even k' k)
  · rw [eIdx_odd, eIdx_odd] at h; rw [inj_odd h]

theorem fCoef_eIdx (j : ℕ) :
    fCoef (eIdx j) = if j % 2 = 0 then 9 * 6 ^ (j / 2) else 8 * 6 ^ (j / 2) := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' j
  · rw [eIdx_even, fCoef_even]; simp
  · rw [eIdx_odd, fCoef_odd]
    have : (2 * k + 1) % 2 = 1 := by omega
    have h2 : (2 * k + 1) / 2 = k := by omega
    simp [this, h2]

theorem fCoef_off (n : ℕ) (h : n ∉ Set.range eIdx) : fCoef n = 0 := by
  rw [fCoef_eq_add]
  have h1 : ∀ k, k ^ 2 + 2 * k ≠ n := by
    intro k hk; apply h; exact ⟨2 * k, by rw [eIdx_even, hk]⟩
  have h2 : ∀ k, k ^ 2 + 3 * k + 1 ≠ n := by
    intro k hk; apply h; exact ⟨2 * k + 1, by rw [eIdx_odd, hk]⟩
  rw [Finset.sum_eq_zero (fun k _ => by simp [h1 k]),
    Finset.sum_eq_zero (fun k _ => by simp [h2 k]), add_zero]

theorem term_identity (j : ℕ) :
    (fCoef (eIdx j) : ℚ) * hPar ^ (eIdx j) = 9 * L3435.coef resetBit j := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' j
  · rw [eIdx_even, fCoef_even]
    unfold L3435.coef L3435.expT L3435.expU
    rw [bitSum_reset]
    have h1 : 2 * (2 * k) ^ 2 + 8 * (2 * k) + (2 * k + 1) / 2 = 8 * k ^ 2 + 17 * k := by
      have : (2 * k + 1) / 2 = k := by omega
      rw [this]; ring
    have h2 : 2 * (2 * k) ^ 2 + 7 * (2 * k) + (2 * k + 1) / 2 = 8 * k ^ 2 + 15 * k := by
      have : (2 * k + 1) / 2 = k := by omega
      rw [this]; ring
    rw [h1, h2]
    unfold hPar
    have e1 : (256 : ℚ) = 2 ^ 8 := by norm_num
    have e2 : (6561 : ℚ) = 3 ^ 8 := by norm_num
    have e3 : (6 : ℚ) = 2 * 3 := by norm_num
    push_cast
    rw [e1, e2, e3, mul_pow, div_pow, ← pow_mul, ← pow_mul]
    field_simp
    ring
  · rw [eIdx_odd, fCoef_odd]
    unfold L3435.coef L3435.expT L3435.expU
    rw [bitSum_reset]
    have h1 : 2 * (2 * k + 1) ^ 2 + 8 * (2 * k + 1) + (2 * k + 1 + 1) / 2 =
        8 * k ^ 2 + 25 * k + 11 := by
      have : (2 * k + 1 + 1) / 2 = k + 1 := by omega
      rw [this]; ring
    have h2 : 2 * (2 * k + 1) ^ 2 + 7 * (2 * k + 1) + (2 * k + 1 + 1) / 2 =
        8 * k ^ 2 + 23 * k + 10 := by
      have : (2 * k + 1 + 1) / 2 = k + 1 := by omega
      rw [this]; ring
    rw [h1, h2]
    unfold hPar
    have e1 : (256 : ℚ) = 2 ^ 8 := by norm_num
    have e2 : (6561 : ℚ) = 3 ^ 8 := by norm_num
    have e3 : (6 : ℚ) = 2 * 3 := by norm_num
    push_cast
    rw [e1, e2, e3, mul_pow, div_pow, ← pow_mul, ← pow_mul]
    field_simp
    ring

theorem F_hasSum :
    HasSum (fun n => (fCoef n : ℚ_[2]) * (hPar : ℚ_[2]) ^ n) (-2187 * rho) := by
  have h1 : HasSum (fun j => (fCoef (eIdx j) : ℚ_[2]) * (hPar : ℚ_[2]) ^ (eIdx j))
      (9 * L3435.bank resetBit) := by
    have := bank_hasSum.mul_left 9
    convert this using 2 with j
    have := term_identity j
    have h := congrArg (fun x : ℚ => (x : ℚ_[2])) this
    simpa using h
  have h2 := (eIdx_injective.hasSum_iff (f := fun n => (fCoef n : ℚ_[2]) * (hPar : ℚ_[2]) ^ n)
    (a := 9 * L3435.bank resetBit) (by
      intro n hn
      simp [fCoef_off n hn])).mp h1
  convert h2 using 1
  unfold rho
  have : (243 : ℚ_[2]) ≠ 0 := by norm_num
  field_simp
  ring

theorem prec_of_norm (x : ℚ_[2]) (k : ℕ) (h : ‖x‖ ≤ ((2 : ℝ) ^ k)⁻¹) :
    PrecAtLeast x (k : ℤ) := by
  by_cases hx : x = 0
  · exact Or.inl hx
  · right
    rw [Padic.norm_eq_zpow_neg_valuation hx] at h
    have h2 : (2 : ℝ) ^ (-x.valuation) ≤ (2 : ℝ) ^ (-(k : ℤ)) := by
      rw [zpow_neg (2 : ℝ) (k : ℤ), zpow_natCast]; simpa using h
    have := (zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℝ) < 2)).mp h2
    omega

theorem normK_pos (D : ℕ) : 0 < (normK D : ℤ) := by
  unfold normK cL boxB
  positivity

theorem supplier_height (D : ℕ) (P Q : ℤ[X]) (hP : ∀ i, |P.coeff i| ≤ (normK D : ℤ))
    (hQ : ∀ i, |Q.coeff i| ≤ (normK D : ℤ)) :
    |evalInt P D| + 243 * |9 * evalInt Q D| < 2 ^ 12 * (normK D : ℤ) * 6561 ^ D := by
  have h1 := abs_evalInt_le P D (normK D) hP
  have h2 := abs_evalInt_le Q D (normK D) hQ
  have hK := normK_pos D
  have hX : 0 < (normK D : ℤ) * 6561 ^ D := by positivity
  rw [abs_mul, show |(9 : ℤ)| = 9 by norm_num]
  have h3 : (normK D : ℤ) * 6561 ^ (D + 1) = 6561 * ((normK D : ℤ) * 6561 ^ D) := by ring
  have h4 : (2 : ℤ) ^ 12 * (normK D : ℤ) * 6561 ^ D = 4096 * ((normK D : ℤ) * 6561 ^ D) := by ring
  rw [h4]
  rw [h3] at h1 h2
  nlinarith

theorem supplier_exists (D : ℕ) (hD : 1 ≤ D) : ∃ P Q : ℤ[X], ∃ a b : ℤ, IsSupplier D P Q a b := by
  obtain ⟨P0, Q0, hg0⟩ := exists_good D hD
  obtain ⟨P, Q, hg, hnz⟩ := exists_nonvanishing fCoef D (degL D) (normK D) Q0.natDegree P0 Q0 hg0 le_rfl
  obtain ⟨hPd, hQd, hQ0, hser, hcoef⟩ := hg
  refine ⟨P, Q, evalInt P D, 9 * evalInt Q D, hPd, hQd, hQ0, ?_, hcoef, hnz,
    evalInt_cast P D hPd, ?_, ?_, supplier_height D P Q (fun i => (hcoef i).1)
      (fun i => (hcoef i).2)⟩
  · rw [PowerSeries.X_pow_dvd_iff]
    exact hser
  · push_cast
    rw [evalInt_cast Q D hQd]; ring
  · have ht := good_tail fCoef (-2187 * rho) F_hasSum D (degL D) P Q hPd hQd hser
    have h6 : ‖(6561 : ℚ_[2]) ^ D‖ = 1 := by
      have h3 : ‖(3 : ℚ_[2])‖ = 1 := by
        have := Padic.norm_natCast_eq_one_iff (p := 2) (n := 3)
        simpa using this.2 (by norm_num)
      have : (6561 : ℚ_[2]) = 3 ^ 8 := by norm_num
      rw [this, ← pow_mul, norm_pow, h3]; simp
    have heq : ((evalInt P D : ℤ) : ℚ_[2]) + 243 * ((9 * evalInt Q D : ℤ) : ℚ_[2]) * rho =
        (6561 : ℚ_[2]) ^ D * ((∑ i ∈ Finset.range (D + 1), (P.coeff i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i) -
          (∑ i ∈ Finset.range (D + 1), (Q.coeff i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i) *
            (-2187 * rho)) := by
      rw [evalInt_cast2 P D]
      push_cast
      rw [evalInt_cast2 Q D]
      ring
    apply prec_of_norm
    rw [heq, norm_mul, h6, one_mul]
    exact ht

theorem supplier_ab_ne (D : ℕ) (P Q : ℤ[X]) (a b : ℤ) (h : IsSupplier D P Q a b) :
    a ≠ 0 ∨ b ≠ 0 := by
  obtain ⟨_, _, _, _, _, hnz, ha, hb, _⟩ := h
  by_contra hc
  push Not at hc
  obtain ⟨rfl, rfl⟩ := hc
  have h6 : (6561 : ℚ) ^ D ≠ 0 := by positivity
  simp only [Int.cast_zero] at ha hb
  have h1 : aeval hPar P = 0 := by
    rcases mul_eq_zero.mp ha.symm with h | h
    · exact absurd h h6
    · exact h
  have h2 : aeval hPar Q = 0 := by
    have : (9 : ℚ) * 6561 ^ D ≠ 0 := by positivity
    rcases mul_eq_zero.mp hb.symm with h | h
    · exact absurd h this
    · exact h
  tauto

theorem primitive_margin (D : ℕ) (P Q : ℤ[X]) (a b : ℤ) (h : IsSupplier D P Q a b) :
    PrimitiveMargin D a b := by
  intro g a' b' hg ha hb
  have hab := supplier_ab_ne D P Q a b h
  have hgpos : 0 < g := by
    rw [hg]
    exact_mod_cast Int.gcd_pos_iff.mpr (by tauto)
  have hg0 : (g : ℚ_[2]) ≠ 0 := by exact_mod_cast hgpos.ne'
  have hx : (a : ℚ_[2]) + 243 * b * rho = g * ((a' : ℚ_[2]) + 243 * b' * rho) := by
    rw [ha, hb]; push_cast; ring
  have hHpos : 0 < |a| + 243 * |b| := by
    rcases hab with h1 | h1
    · have := abs_pos.mpr h1; positivity
    · have := abs_pos.mpr h1; positivity
  have hH : |a| + 243 * |b| = g * (|a'| + 243 * |b'|) := by
    rw [ha, hb, abs_mul, abs_mul, abs_of_pos hgpos]; ring
  have hH'pos : 0 < |a'| + 243 * |b'| := by
    by_contra hc
    push Not at hc
    have : g * (|a'| + 243 * |b'|) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hgpos.le hc
    omega
  constructor
  · have hp := h.2.2.2.2.2.2.2.2.1
    unfold PrecAtLeast at hp ⊢
    rcases hp with hp | hp
    · left
      rw [hp] at hx
      rcases mul_eq_zero.mp hx.symm with h1 | h1
      · exact absurd h1 hg0
      · exact h1
    · by_cases hz : (a' : ℚ_[2]) + 243 * b' * rho = 0
      · exact Or.inl hz
      · right
        have hv := Padic.valuation_mul hg0 hz
        rw [← hx, Padic.valuation_intCast] at hv
        omega
  · have hv : (padicValInt 2 g : ℝ) ≤ Real.logb 2 (g : ℝ) := by
      rw [Real.le_logb_iff_rpow_le (by norm_num) (by exact_mod_cast hgpos)]
      have : (2 : ℤ) ^ padicValInt 2 g ≤ g := Int.le_of_dvd hgpos (by
        exact_mod_cast padicValInt_dvd (p := 2) g)
      rw [Real.rpow_natCast]
      exact_mod_cast this
    have hlog : Real.logb 2 ((|a| + 243 * |b| : ℤ) : ℝ) =
        Real.logb 2 (g : ℝ) + Real.logb 2 ((|a'| + 243 * |b'| : ℤ) : ℝ) := by
      have hr : (0 : ℝ) < ((|a'| + 243 * |b'| : ℤ) : ℝ) := by exact_mod_cast hH'pos
      rw [hH, Int.cast_mul, Real.logb_mul (by exact_mod_cast hgpos.ne') hr.ne']
    rw [hlog]
    linarith

theorem logb_two_pow_le (x : ℝ) (hx : 0 < x) (k m : ℕ) (h : x ^ k ≤ 2 ^ m) (hk : 0 < k) :
    Real.logb 2 x ≤ (m : ℝ) / k := by
  have h1 : Real.logb 2 (x ^ k) ≤ Real.logb 2 (2 ^ m) :=
    Real.logb_le_logb_of_le (by norm_num) (by positivity) h
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at h1
  rw [le_div_iff₀ (by exact_mod_cast hk)]
  linarith

theorem logb_two_le_linear (y : ℝ) (hy : 0 < y) : Real.logb 2 y ≤ y / 44 + 6 := by
  have hl2 : (0.6931471803 : ℝ) < Real.log 2 := Real.log_two_gt_d9
  have h1 := Real.log_le_sub_one_of_pos (show 0 < y / 64 by positivity)
  rw [Real.log_div hy.ne' (by norm_num)] at h1
  have h64 : Real.log 64 = 6 * Real.log 2 := by
    rw [show (64 : ℝ) = 2 ^ 6 by norm_num, Real.log_pow]; norm_num
  rw [h64] at h1
  unfold Real.logb
  rw [div_le_iff₀ (by linarith)]
  nlinarith

theorem normK_le (D : ℕ) :
    (normK D : ℝ) ≤ 81 * (17 * 6 ^ Nat.sqrt (degL D) * ((D : ℝ) + 1)) ^ 5 := by
  have hc : 1 ≤ cL D := by
    unfold cL; exact Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hnc : 1 ≤ (D + 1) * cL D := Nat.mul_pos (by omega) (by omega)
  have h1 : boxB D ≤ 81 * ((D + 1) * cL D) ^ 4 := by
    unfold boxB
    have : 2 * (D + 1) * cL D + 1 ≤ 3 * ((D + 1) * cL D) := by nlinarith
    calc (2 * (D + 1) * cL D + 1) ^ 4 ≤ (3 * ((D + 1) * cL D)) ^ 4 := Nat.pow_le_pow_left this 4
      _ = 81 * ((D + 1) * cL D) ^ 4 := by ring
  have h2 : normK D ≤ 81 * ((D + 1) * cL D) ^ 5 := by
    unfold normK
    calc (D + 1) * cL D * boxB D ≤ (D + 1) * cL D * (81 * ((D + 1) * cL D) ^ 4) :=
          Nat.mul_le_mul_left _ h1
      _ = 81 * ((D + 1) * cL D) ^ 5 := by ring
  have h3 : (normK D : ℝ) ≤ 81 * (((D : ℝ) + 1) * (cL D : ℝ)) ^ 5 := by
    have := (Nat.cast_le (α := ℝ)).mpr h2
    push_cast at this
    linarith
  have h4 : (cL D : ℝ) = 17 * 6 ^ Nat.sqrt (degL D) := by unfold cL; push_cast; ring
  rw [h4] at h3
  calc (normK D : ℝ) ≤ _ := h3
    _ = _ := by ring

theorem logb_normK_le (D : ℕ) :
    Real.logb 2 (normK D : ℝ) ≤
      7 + 5 * (((D : ℝ) + 1) / 44 + 6) + 5 * 5 + 5 * ((Nat.sqrt (degL D) : ℝ) * (13 / 5)) := by
  have hK : (0 : ℝ) < normK D := by exact_mod_cast normK_pos D
  have h1 := Real.logb_le_logb_of_le (b := 2) (by norm_num) hK (normK_le D)
  refine h1.trans ?_
  have hD : (0 : ℝ) < (D : ℝ) + 1 := by positivity
  have e1 : Real.logb 2 (81 * (17 * 6 ^ Nat.sqrt (degL D) * ((D : ℝ) + 1)) ^ 5) =
      Real.logb 2 81 + 5 * (Real.logb 2 17 + (Nat.sqrt (degL D) : ℝ) * Real.logb 2 6 +
        Real.logb 2 ((D : ℝ) + 1)) := by
    rw [Real.logb_mul (by norm_num) (by positivity), Real.logb_pow,
      Real.logb_mul (by positivity) hD.ne', Real.logb_mul (by norm_num) (by positivity),
      Real.logb_pow]
    push_cast; ring
  rw [e1]
  have a81 : Real.logb 2 81 ≤ 7 := by
    have := logb_two_pow_le 81 (by norm_num) 1 7 (by norm_num) (by norm_num)
    simpa using this
  have a17 : Real.logb 2 17 ≤ 5 := by
    have := logb_two_pow_le 17 (by norm_num) 1 5 (by norm_num) (by norm_num)
    simpa using this
  have a6 : Real.logb 2 6 ≤ 13 / 5 := logb_two_pow_le 6 (by norm_num) 5 13 (by norm_num) (by norm_num)
  have aD := logb_two_le_linear ((D : ℝ) + 1) hD
  have hs : (0 : ℝ) ≤ (Nat.sqrt (degL D) : ℝ) := by positivity
  nlinarith

theorem logb_6561_le : Real.logb 2 (6561 : ℝ) ≤ 64 / 5 :=
  logb_two_pow_le 6561 (by norm_num) 5 64 (by norm_num) (by norm_num)

theorem sqrt_degL_le (D : ℕ) (hD : 5 ≤ D) : (Nat.sqrt (degL D) : ℝ) ≤ (D : ℝ) / 40 + 20 := by
  have h1 : Nat.sqrt (degL D) * Nat.sqrt (degL D) ≤ degL D := Nat.sqrt_le (degL D)
  have h2 : degL D ≤ 2 * D := by unfold degL; omega
  have h3 : ((Nat.sqrt (degL D) : ℝ)) * (Nat.sqrt (degL D) : ℝ) ≤ 2 * (D : ℝ) := by
    have : Nat.sqrt (degL D) * Nat.sqrt (degL D) ≤ 2 * D := by omega
    exact_mod_cast this
  nlinarith [sq_nonneg ((Nat.sqrt (degL D) : ℝ) - 40)]

theorem eight_L_ge (D : ℕ) : (72 : ℝ) / 5 * D ≤ 8 * (degL D : ℝ) := by
  have : 9 * D + 1 ≤ 5 * degL D := by unfold degL; omega
  have h : (9 * (D : ℝ) + 1) ≤ 5 * (degL D : ℝ) := by exact_mod_cast this
  linarith

theorem margin_aux (M : ℝ) : ∃ D₀ : ℕ, ∀ D : ℕ, D₀ ≤ D →
    M + Real.logb 2 (((2 : ℝ) ^ 12 * (normK D : ℝ) * 6561 ^ D)) ≤ 8 * (degL D : ℝ) := by
  refine ⟨⌈400 + |M|⌉₊ + 5, fun D hD => ?_⟩
  have hD5 : 5 ≤ D := by omega
  have hDM : 400 + |M| ≤ (D : ℝ) := by
    have h1 : 400 + |M| ≤ (⌈400 + |M|⌉₊ : ℝ) := Nat.le_ceil _
    have h2 : (⌈400 + |M|⌉₊ : ℝ) + 5 ≤ (D : ℝ) := by exact_mod_cast hD
    linarith
  have hK : (0 : ℝ) < normK D := by exact_mod_cast normK_pos D
  have hlog : Real.logb 2 ((2 : ℝ) ^ 12 * (normK D : ℝ) * 6561 ^ D) =
      12 + Real.logb 2 (normK D : ℝ) + D * Real.logb 2 6561 := by
    rw [Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) hK.ne',
      Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
    push_cast; ring
  rw [hlog]
  have h1 := logb_normK_le D
  have h2 := sqrt_degL_le D hD5
  have h3 := eight_L_ge D
  have h4 := logb_6561_le
  have hD0 : (0 : ℝ) ≤ D := by positivity
  have hM := neg_abs_le M
  have hM' := le_abs_self M
  nlinarith [mul_le_mul_of_nonneg_left h4 hD0]

theorem margin_tendsto (M : ℝ) : ∃ D₀ : ℕ, ∀ D : ℕ, D₀ ≤ D → ∀ P Q : ℤ[X], ∀ a b : ℤ,
    IsSupplier D P Q a b →
      M ≤ (8 * (degL D : ℝ)) - Real.logb 2 ((|a| + 243 * |b| : ℤ) : ℝ) := by
  obtain ⟨D₀, hD₀⟩ := margin_aux M
  refine ⟨D₀, fun D hD P Q a b h => ?_⟩
  have hab := supplier_ab_ne D P Q a b h
  have hHpos : 0 < |a| + 243 * |b| := by
    rcases hab with h1 | h1
    · have := abs_pos.mpr h1; positivity
    · have := abs_pos.mpr h1; positivity
  have hlt : (|a| + 243 * |b| : ℤ) < 2 ^ 12 * (normK D : ℤ) * 6561 ^ D := h.2.2.2.2.2.2.2.2.2
  have hlt' : (((|a| + 243 * |b| : ℤ)) : ℝ) < 2 ^ 12 * (normK D : ℝ) * 6561 ^ D := by
    exact_mod_cast hlt
  have h1 : Real.logb 2 ((|a| + 243 * |b| : ℤ) : ℝ) ≤
      Real.logb 2 ((2 : ℝ) ^ 12 * (normK D : ℝ) * 6561 ^ D) :=
    Real.logb_le_logb_of_le (by norm_num) (by exact_mod_cast hHpos) hlt'.le
  have := hD₀ D hD
  linarith

theorem digitC_range (j : ℕ) : 0 ≤ digitC j ∧ digitC j ≤ 255 := by
  unfold digitC
  constructor
  · exact Int.emod_nonneg _ (by norm_num)
  · have := Int.emod_lt_of_pos (digitU j) (show (0 : ℤ) < 256 by norm_num)
    omega

theorem digitC_zero : digitC 0 = 117 := by
  unfold digitC digitU
  norm_num

theorem digit_rec (j : ℕ) : (digitU j : ℚ) = digitC j + hPar * digitU (j + 1) := by
  obtain ⟨w, hw⟩ : (256 : ℤ) ∣ digitU j - digitC j :=
    Int.dvd_self_sub_emod
  have h1 : digitU (j + 1) = 6561 * w := by
    show 6561 * (digitU j - digitU j % 256) / 256 = 6561 * w
    have : digitU j - digitU j % 256 = 256 * w := hw
    rw [this]
    omega
  have h2 : (digitU j : ℚ) - digitC j = 256 * w := by exact_mod_cast hw
  rw [h1]
  unfold hPar
  push_cast
  linarith [show (256 / 6561 : ℚ) * (6561 * w) = 256 * w by ring]

theorem digit_telescope (N : ℕ) :
    ∑ j ∈ Finset.range N, (digitC j : ℚ) * hPar ^ j + hPar ^ N * digitU N = -2187 := by
  induction N with
  | zero => simp [digitU]
  | succ N ih =>
    rw [Finset.sum_range_succ, ← ih, digit_rec N]
    ring

theorem digit_hasSum_padic :
    HasSum (fun j => (digitC j : ℚ_[2]) * (hPar : ℚ_[2]) ^ j) (-2187) := by
  have hnorm : ∀ j, ‖(digitC j : ℚ_[2]) * (hPar : ℚ_[2]) ^ j‖ ≤ ((2 : ℝ) ^ (8 * j))⁻¹ := by
    intro j
    rw [norm_mul, norm_hPar_pow]
    calc ‖(digitC j : ℚ_[2])‖ * ((2 : ℝ) ^ (8 * j))⁻¹ ≤ 1 * ((2 : ℝ) ^ (8 * j))⁻¹ :=
          mul_le_mul_of_nonneg_right (Padic.norm_int_le_one _) (by positivity)
      _ = _ := one_mul _
  have hsum : Summable (fun j => (digitC j : ℚ_[2]) * (hPar : ℚ_[2]) ^ j) := by
    apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
    rw [Nat.cofinite_eq_atTop, tendsto_zero_iff_norm_tendsto_zero]
    have hle : ∀ j, ‖(digitC j : ℚ_[2]) * (hPar : ℚ_[2]) ^ j‖ ≤ (1 / 2 : ℝ) ^ j := by
      intro j
      refine (hnorm j).trans ?_
      rw [one_div, inv_pow]
      apply inv_anti₀ (by positivity)
      apply pow_le_pow_right₀ (by norm_num)
      omega
    exact squeeze_zero (fun j => norm_nonneg _) hle
      (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num))
  rw [hsum.hasSum_iff_tendsto_nat]
  have hpart : ∀ N, ∑ j ∈ Finset.range N, (digitC j : ℚ_[2]) * (hPar : ℚ_[2]) ^ j =
      -2187 - (hPar : ℚ_[2]) ^ N * digitU N := by
    intro N
    have := digit_telescope N
    have h := congrArg (fun x : ℚ => (x : ℚ_[2])) this
    simp only [Rat.cast_add, Rat.cast_sum, Rat.cast_mul, Rat.cast_pow, Rat.cast_intCast,
      Rat.cast_neg, Rat.cast_ofNat] at h
    linear_combination h
  simp_rw [hpart]
  have : Filter.Tendsto (fun N : ℕ => (hPar : ℚ_[2]) ^ N * (digitU N : ℚ_[2])) Filter.atTop
      (nhds 0) := by
    rw [tendsto_zero_iff_norm_tendsto_zero]
    have hle : ∀ N : ℕ, ‖(hPar : ℚ_[2]) ^ N * (digitU N : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ N := by
      intro N
      rw [norm_mul, norm_hPar_pow]
      calc ((2 : ℝ) ^ (8 * N))⁻¹ * ‖(digitU N : ℚ_[2])‖ ≤ ((2 : ℝ) ^ (8 * N))⁻¹ * 1 :=
            mul_le_mul_of_nonneg_left (Padic.norm_int_le_one _) (by positivity)
        _ ≤ _ := by
          rw [mul_one, one_div, inv_pow]
          apply inv_anti₀ (by positivity)
          apply pow_le_pow_right₀ (by norm_num)
          omega
    exact squeeze_zero (fun j => norm_nonneg _) hle
      (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num))
  simpa using (tendsto_const_nhds (x := (-2187 : ℚ_[2]))).sub this

theorem digit_hasSum_real : ∃ v : ℝ,
    HasSum (fun j => (digitC j : ℝ) * (hPar : ℝ) ^ j) v ∧ 0 < v := by
  have hh0 : (0 : ℝ) ≤ (hPar : ℝ) := by unfold hPar; norm_num
  have hh1 : (hPar : ℝ) < 1 := by unfold hPar; norm_num
  have hs : Summable (fun j => (digitC j : ℝ) * (hPar : ℝ) ^ j) := by
    apply Summable.of_nonneg_of_le (f := fun j => 255 * (hPar : ℝ) ^ j)
    · intro j
      have := (digitC_range j).1
      positivity
    · intro j
      have h2 : (digitC j : ℝ) ≤ 255 := by exact_mod_cast (digitC_range j).2
      exact mul_le_mul_of_nonneg_right h2 (by positivity)
    · exact (summable_geometric_of_lt_one hh0 hh1).mul_left 255
  refine ⟨_, hs.hasSum, ?_⟩
  have := le_hasSum hs.hasSum 0 (fun j _ => by
    have := (digitC_range j).1
    have : (0 : ℝ) ≤ digitC j := by exact_mod_cast this
    positivity)
  have h0 : (digitC 0 : ℝ) * (hPar : ℝ) ^ 0 = 117 := by rw [digitC_zero]; norm_num
  rw [h0] at this
  linarith

theorem gcd_split (p q : ℚ[X]) (hq : q ≠ 0) :
    ∃ d p1 q1 : ℚ[X], d ≠ 0 ∧ p = d * p1 ∧ q = d * q1 ∧ IsCoprime p1 q1 := by
  set d := EuclideanDomain.gcd p q with hd
  have hd0 : d ≠ 0 := by
    intro h
    have := EuclideanDomain.gcd_dvd_right p q
    rw [← hd, h] at this
    exact hq (zero_dvd_iff.mp this)
  obtain ⟨p1, hp1⟩ := EuclideanDomain.gcd_dvd_left p q
  obtain ⟨q1, hq1⟩ := EuclideanDomain.gcd_dvd_right p q
  refine ⟨d, p1, q1, hd0, hp1, hq1, ?_⟩
  have hb : d = p * EuclideanDomain.gcdA p q + q * EuclideanDomain.gcdB p q :=
    EuclideanDomain.gcd_eq_gcd_ab p q
  have hp1' : p = d * p1 := hp1
  have hq1' : q = d * q1 := hq1
  refine ⟨EuclideanDomain.gcdA p q, EuclideanDomain.gcdB p q, ?_⟩
  apply mul_left_cancel₀ hd0
  calc d * (EuclideanDomain.gcdA p q * p1 + EuclideanDomain.gcdB p q * q1)
      = EuclideanDomain.gcdA p q * (d * p1) + EuclideanDomain.gcdB p q * (d * q1) := by ring
    _ = EuclideanDomain.gcdA p q * p + EuclideanDomain.gcdB p q * q := by rw [← hp1', ← hq1']
    _ = d * 1 := by rw [mul_one, hb]; ring

theorem eval_rel {𝕜 : Type} [NormedField 𝕜] [CharZero 𝕜] (p1 q1 : ℚ[X]) (g : ℕ → ℤ)
    (hconv : ∀ n, ∑ i ∈ Finset.range (q1.natDegree + 1),
      q1.coeff i * (if i ≤ n then (g (n - i) : ℚ) else 0) = p1.coeff n)
    (x V : 𝕜) (hg : HasSum (fun n => (g n : 𝕜) * x ^ n) V) :
    (p1.eval₂ (Rat.castHom 𝕜) x) = (q1.eval₂ (Rat.castHom 𝕜) x) * V := by
  have h1 := hasSum_conv (q1.natDegree + 1) (fun i => (q1.coeff i : 𝕜)) (fun n => (g n : 𝕜)) x V hg
  have h2 : HasSum (fun n => (p1.coeff n : 𝕜) * x ^ n) (p1.eval₂ (Rat.castHom 𝕜) x) := by
    rw [Polynomial.eval₂_eq_sum_range]
    apply hasSum_sum_of_ne_finset_zero
    intro n hn
    have : p1.natDegree < n := by simpa using hn
    simp [coeff_eq_zero_of_natDegree_lt this]
  have h3 : (∑ i ∈ Finset.range (q1.natDegree + 1), (q1.coeff i : 𝕜) * x ^ i) =
      q1.eval₂ (Rat.castHom 𝕜) x := by
    rw [Polynomial.eval₂_eq_sum_range]
    simp
  rw [h3] at h1
  have h4 : (fun n => (∑ i ∈ Finset.range (q1.natDegree + 1),
      (q1.coeff i : 𝕜) * (if i ≤ n then (g (n - i) : 𝕜) else 0)) * x ^ n) =
      fun n => (p1.coeff n : 𝕜) * x ^ n := by
    funext n
    have := congrArg (fun r : ℚ => (r : 𝕜)) (hconv n)
    simp only [Rat.cast_sum, Rat.cast_mul] at this
    rw [← this]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    split_ifs <;> simp
  rw [h4] at h1
  exact h2.unique h1

theorem digit_not_rational :
    ¬ ∃ p q : ℚ[X], q ≠ 0 ∧
      (q : PowerSeries ℚ) * PowerSeries.map (Int.castRingHom ℚ) digitSeries = (p : PowerSeries ℚ) := by
  rintro ⟨p, q, hq, h⟩
  obtain ⟨d, p1, q1, hd, rfl, rfl, hcop⟩ := gcd_split p q hq
  have hd' : (d : PowerSeries ℚ) ≠ 0 := by
    intro h0; exact hd (Polynomial.coe_eq_zero_iff.mp h0)
  have h1 : (q1 : PowerSeries ℚ) * PowerSeries.map (Int.castRingHom ℚ) digitSeries =
      (p1 : PowerSeries ℚ) := by
    apply mul_left_cancel₀ hd'
    have h' := h
    simp only [Polynomial.coe_mul] at h'
    rw [← mul_assoc]
    exact h'
  have hmap : PowerSeries.map (Int.castRingHom ℚ) digitSeries =
      PowerSeries.mk (fun n => (digitC n : ℚ)) := by
    ext n; simp [digitSeries]
  rw [hmap] at h1
  have hconv : ∀ n, ∑ i ∈ Finset.range (q1.natDegree + 1),
      q1.coeff i * (if i ≤ n then (digitC (n - i) : ℚ) else 0) = p1.coeff n := by
    intro n
    have := congrArg (PowerSeries.coeff n) h1
    rw [coeff_polyMul q1 (fun n => (digitC n : ℚ)) (q1.natDegree + 1) (by omega),
      Polynomial.coeff_coe] at this
    exact this
  obtain ⟨v, hv, hvpos⟩ := digit_hasSum_real
  have hR := eval_rel (𝕜 := ℝ) p1 q1 digitC hconv (hPar : ℝ) v hv
  have hP := eval_rel (𝕜 := ℚ_[2]) p1 q1 digitC hconv (hPar : ℚ_[2]) (-2187) digit_hasSum_padic
  have hr1 : ∀ r : ℚ[X], r.eval₂ (Rat.castHom ℝ) (hPar : ℝ) = ((r.eval hPar : ℚ) : ℝ) := by
    intro r
    rw [Polynomial.eval₂_eq_sum_range, Polynomial.eval_eq_sum_range]
    push_cast; rfl
  have hr2 : ∀ r : ℚ[X], r.eval₂ (Rat.castHom ℚ_[2]) (hPar : ℚ_[2]) = ((r.eval hPar : ℚ) : ℚ_[2]) := by
    intro r
    rw [Polynomial.eval₂_eq_sum_range, Polynomial.eval_eq_sum_range]
    push_cast; rfl
  rw [hr1, hr1] at hR
  rw [hr2, hr2] at hP
  have hQ2 : p1.eval hPar = -2187 * q1.eval hPar := by
    have : ((p1.eval hPar : ℚ) : ℚ_[2]) = ((-2187 * q1.eval hPar : ℚ) : ℚ_[2]) := by
      rw [hP]; push_cast; ring
    exact_mod_cast this
  have hR2 : ((p1.eval hPar : ℚ) : ℝ) = ((q1.eval hPar : ℚ) : ℝ) * v := hR
  rw [hQ2] at hR2
  push_cast at hR2
  have ha : q1.eval hPar = 0 := by
    have : ((q1.eval hPar : ℚ) : ℝ) * (v + 2187) = 0 := by linarith
    rcases mul_eq_zero.mp this with h0 | h0
    · exact_mod_cast h0
    · linarith
  have hb : p1.eval hPar = 0 := by rw [hQ2, ha]; ring
  obtain ⟨u, w, huw⟩ := hcop
  have := congrArg (Polynomial.eval hPar) huw
  simp [hb, ha] at this

theorem control_numeric (D : ℕ) (hD : 20 < D) :
    2188 * 2 ^ D * 6561 ^ (D + 1) < 6305 * 2 ^ (8 * degL D) := by
  have hL : 72 * D + 8 ≤ 40 * degL D := by unfold degL; omega
  apply lt_of_pow_lt_pow_left₀ 5 (by positivity)
  have h1 : (6561 : ℕ) ^ 5 ≤ 2 ^ 64 := by norm_num
  have h2 : (2188 : ℕ) ^ 5 * 6561 ^ 5 < 6305 ^ 5 * 2 ^ 71 := by norm_num
  generalize hu : (6561 : ℕ) = u at h1 h2 ⊢
  generalize ht : (2 : ℕ) = t at h1 h2 ⊢
  calc (2188 * t ^ D * u ^ (D + 1)) ^ 5
      = 2188 ^ 5 * u ^ 5 * t ^ (5 * D) * (u ^ 5) ^ D := by ring
    _ ≤ 2188 ^ 5 * u ^ 5 * t ^ (5 * D) * (t ^ 64) ^ D := by
        apply Nat.mul_le_mul_left
        exact Nat.pow_le_pow_left h1 D
    _ = 2188 ^ 5 * u ^ 5 * t ^ (69 * D) := by ring
    _ < 6305 ^ 5 * t ^ 71 * t ^ (69 * D) := by
        apply Nat.mul_lt_mul_of_pos_right h2 (by rw [← ht]; positivity)
    _ = 6305 ^ 5 * t ^ (69 * D + 71) := by ring
    _ ≤ 6305 ^ 5 * t ^ (40 * degL D) := by
        apply Nat.mul_le_mul_left
        exact Nat.pow_le_pow_right (by rw [← ht]; norm_num) (by omega)
    _ = (6305 * t ^ (8 * degL D)) ^ 5 := by ring

theorem control_pairs (D : ℕ) (hD : 20 < D) (P Q : ℤ[X]) (hPd : P.natDegree ≤ D)
    (hQd : Q.natDegree ≤ D)
    (hser : (PowerSeries.X : PowerSeries ℤ) ^ degL D ∣
      (Q : PowerSeries ℤ) * digitSeries - (P : PowerSeries ℤ))
    (hcoef : ∀ i, |P.coeff i| ≤ 2 ^ D ∧ |Q.coeff i| ≤ 2 ^ D) :
    aeval hPar P + 2187 * aeval hPar Q = 0 := by
  rw [PowerSeries.X_pow_dvd_iff] at hser
  have ht := good_tail digitC (-2187) digit_hasSum_padic D (degL D) P Q hPd hQd hser
  set N : ℤ := evalInt P D + 2187 * evalInt Q D with hN
  have h6 : ‖(6561 : ℚ_[2]) ^ D‖ = 1 := by
    have h3 : ‖(3 : ℚ_[2])‖ = 1 := by
      have := Padic.norm_natCast_eq_one_iff (p := 2) (n := 3)
      simpa using this.2 (by norm_num)
    have : (6561 : ℚ_[2]) = 3 ^ 8 := by norm_num
    rw [this, ← pow_mul, norm_pow, h3]; simp
  have heq : (N : ℚ_[2]) =
      (6561 : ℚ_[2]) ^ D * ((∑ i ∈ Finset.range (D + 1), (P.coeff i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i) -
        (∑ i ∈ Finset.range (D + 1), (Q.coeff i : ℚ_[2]) * (hPar : ℚ_[2]) ^ i) * (-2187)) := by
    rw [hN]
    push_cast
    rw [evalInt_cast2 P D, evalInt_cast2 Q D]
    ring
  have hdvd : (2 : ℤ) ^ (8 * degL D) ∣ N := by
    have := (Padic.norm_int_le_pow_iff_dvd (p := 2) N (8 * degL D)).mp (by
      rw [heq, norm_mul, h6, one_mul]
      refine ht.trans (le_of_eq ?_)
      rw [zpow_neg, zpow_natCast]; simp)
    simpa using this
  have hbound : |N| < (2 : ℤ) ^ (8 * degL D) := by
    have h1 := abs_evalInt_le P D ((2 : ℤ) ^ D) (fun i => (hcoef i).1)
    have h2 := abs_evalInt_le Q D ((2 : ℤ) ^ D) (fun i => (hcoef i).2)
    have hn := control_numeric D hD
    have hn' : (2188 : ℤ) * 2 ^ D * 6561 ^ (D + 1) < 6305 * 2 ^ (8 * degL D) := by
      exact_mod_cast hn
    have h3 : |N| ≤ |evalInt P D| + 2187 * |evalInt Q D| := by
      rw [hN]
      refine (abs_add_le _ _).trans ?_
      rw [abs_mul]; simp
    have h4 : (0 : ℤ) < 6561 ^ (D + 1) := by positivity
    nlinarith
  have hN0 : N = 0 := Int.eq_zero_of_abs_lt_dvd hdvd hbound
  have h7 : ((N : ℤ) : ℚ) = 6561 ^ D * (aeval hPar P + 2187 * aeval hPar Q) := by
    rw [hN]
    push_cast
    rw [evalInt_cast P D hPd, evalInt_cast Q D hQd]
    ring
  rw [hN0] at h7
  have h8 : (6561 : ℚ) ^ D ≠ 0 := by positivity
  simp only [Int.cast_zero] at h7
  rcases mul_eq_zero.mp h7.symm with h | h
  · exact absurd h h8
  · exact h

theorem claim : statement :=
  ⟨F_hasSum, fun D hD => supplier_exists D hD,
    fun D _ P Q a b h => primitive_margin D P Q a b h, margin_tendsto,
    digitC_range, digit_not_rational, digit_hasSum_padic, digit_hasSum_real,
    fun D hD P Q hPd hQd hser hcoef => control_pairs D hD P Q hPd hQd hser hcoef⟩

end Collatz.L3444
