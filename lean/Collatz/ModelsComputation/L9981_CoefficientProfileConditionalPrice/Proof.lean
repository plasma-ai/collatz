/-
Collatz/ModelsComputation/L9981_CoefficientProfileConditionalPrice/Proof.lean
-- proof of claim L9981.

Wiki claim: wiki/theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The integral row: for `r_k = 9^D R_k(8/9) = ∑_i c_i 8^i 9^(D-i)` (`rowInt`,
  `cast_rowInt`), `9^(2(D - deg R_k))` divides `r_k` and `8^(ord R_k)` divides
  `r_k` (`three_dvd_rowInt`, `two_dvd_rowInt`).
* The body lies in the kernel of L9978: the exponent identity
  `kM + binom(M+i-k,2) + C_(M+i-k) = binom(M,2) + Mi + C_M + Φ(i-k)`
  (`phiExp_spec`) turns the polynomial identity `TR = 0` evaluated at `q = 8/9`
  into the equations `[X^(M+i)] QF = 0` (`mem_kernel`).
* Integrality and height: L9979 gives the pair at `E_r`; the profile
  inequalities `k^2-k+2 deg R_k <= d^2-d+2 Delta` (`deg_le`, the integer
  rounding of the card's `1/2`) and `(2M+5)k + e_(M-k) + k <= M^2+k^2+6M`
  (`col_exp_le`) give `E_r <= E - 2D + 2 Delta` (`row_price_proof`), so the
  pair at exponent `E - 2D + 2 Delta` is `3^(that difference)` times the L9979
  pair; `ord R_k + Mk >= n^2` (`order_term`) bounds the height.
* Precision: `W_r >= V + 3n(n-1)/2` from `v2(r_k) >= 3 ord R_k >= 3 ceil(n^2 -
  k^2/4)` and the quadratic minimization (`prec_term`, equality at `k = 2n`),
  and `3^t` is a 2-adic unit-bounded factor.
* Surplus: the exact logarithm of the bound (`surplus_le`).
* Payment: with `Delta <= δ n^2` and `log H = o(n^2)` the surplus bound is
  eventually at least a quadratic with positive leading coefficient
  (`paid_proof`).
-/
import Collatz.ModelsComputation.L9981_CoefficientProfileConditionalPrice.Statement
import Collatz.ModelsComputation.L9979_NativeContentOriginalPairPrice.Proof
namespace Collatz.L9981

open Polynomial Filter Asymptotics
open Collatz.L4471 (qBase zPoint prefixCount prefixCount_succ)
open Collatz.L9978 (polyQ polyP exponentE precisionV twoAdicF intRow kernelSet coeff_QF basisCoeff)
open Collatz.L9979 (rowDeg maxL1 normL1 eFun exponentEr precisionW pairA pairB)

/-! ### The integral row `r = 9^D R(8/9)` -/

/-- `r_k = 9^D R_k(8/9) = ∑_i c_i 8^i 9^(D-i)`. -/
def rowInt (D : ℕ) (p : ℤ[X]) : ℤ := ∑ i ∈ Finset.range (D + 1), p.coeff i * 8 ^ i * 9 ^ (D - i)

theorem cast_rowInt (D : ℕ) (p : ℤ[X]) (h : p.natDegree ≤ D) :
    (rowInt D p : ℚ) = 9 ^ D * p.eval₂ (Int.castRingHom ℚ) qBase := by
  rw [Polynomial.eval₂_eq_sum_range' (Int.castRingHom ℚ) (n := D + 1) (by omega), rowInt,
    Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ D := by have := Finset.mem_range.mp hi; omega
  rw [show (9 : ℚ) ^ D = 9 ^ (D - i) * 9 ^ i by rw [← pow_add]; congr 1; omega, qBase]
  simp only [Int.coe_castRingHom]
  rw [div_pow]
  field_simp

theorem three_dvd_rowInt (D : ℕ) (p : ℤ[X]) (h : p.natDegree ≤ D) :
    (3 : ℤ) ^ (2 * (D - p.natDegree)) ∣ rowInt D p := by
  refine Finset.dvd_sum fun i hi => ?_
  by_cases hc : p.coeff i = 0
  · simp [hc]
  · have hid : i ≤ p.natDegree := Polynomial.le_natDegree_of_ne_zero hc
    refine Dvd.dvd.mul_left ?_ _
    rw [show (9 : ℤ) = 3 ^ 2 by norm_num, ← pow_mul]
    exact pow_dvd_pow _ (by omega)

theorem two_dvd_rowInt (D : ℕ) (p : ℤ[X]) :
    (2 : ℤ) ^ (3 * p.natTrailingDegree) ∣ rowInt D p := by
  refine Finset.dvd_sum fun i hi => ?_
  by_cases hc : p.coeff i = 0
  · simp [hc]
  · have hid : p.natTrailingDegree ≤ i := Polynomial.natTrailingDegree_le_of_ne_zero hc
    refine Dvd.dvd.mul_right (Dvd.dvd.mul_left ?_ _) _
    rw [show (8 : ℤ) = 2 ^ 3 by norm_num, ← pow_mul]
    exact pow_dvd_pow _ (by omega)

/-! ### The body lies in the kernel -/

theorem prefixCount_add_le (ε : ℕ → Bool) (a b : ℕ) :
    prefixCount ε (a + b) ≤ prefixCount ε a + b := by
  induction b with
  | zero => simp
  | succ b ih =>
    rw [← add_assoc, prefixCount_succ]
    have : (ε (a + b)).toNat ≤ 1 := by cases ε (a + b) <;> simp
    omega

theorem phiExp_spec (ε : ℕ → Bool) (M i k : ℕ) (hk : k ≤ M) (hi : 1 ≤ i) (hM : 1 ≤ M) :
    k * M + ((M + i - k) * (M + i - k - 1) / 2 + prefixCount ε (M + i - k)) =
      (M * (M - 1) / 2 + M * i + prefixCount ε M) + phiExp ε M ((i : ℤ) - k) := by
  have hCa : (M + ((i : ℤ) - k)).toNat = M + i - k := by omega
  have e1 : 2 * ((M + i - k) * (M + i - k - 1) / 2) = (M + i - k) * (M + i - k - 1) :=
    Nat.two_mul_div_two_of_even (Nat.even_mul_pred_self _)
  have e2 : 2 * (M * (M - 1) / 2) = M * (M - 1) :=
    Nat.two_mul_div_two_of_even (Nat.even_mul_pred_self _)
  have e3 : 2 * (((i : ℤ) - k) * (((i : ℤ) - k) - 1) / 2) = ((i : ℤ) - k) * (((i : ℤ) - k) - 1) :=
    Int.two_mul_ediv_two_of_even (Int.even_mul_pred_self _)
  have hN : 0 ≤ ((i : ℤ) - k) * (((i : ℤ) - k) - 1) / 2 +
      (prefixCount ε (M + i - k) : ℤ) - (prefixCount ε M : ℤ) := by
    generalize (((i : ℤ) - k) * (((i : ℤ) - k) - 1) / 2) = t at *
    rcases le_or_gt k i with hki | hki
    · have h1 : prefixCount ε M ≤ prefixCount ε (M + i - k) := by
        have : M ≤ M + i - k := by omega
        exact Collatz.L9979.prefixCount_mono ε this
      have h2 : (0 : ℤ) ≤ ((i : ℤ) - k) * (((i : ℤ) - k) - 1) := by
        rcases (show (i : ℤ) - k = 0 ∨ 1 ≤ (i : ℤ) - k by omega) with h | h
        · simp [h]
        · nlinarith
      omega
    · have h1 : prefixCount ε M ≤ prefixCount ε (M + i - k) + (k - i) := by
        have := prefixCount_add_le ε (M + i - k) (k - i)
        rwa [show M + i - k + (k - i) = M by omega] at this
      have h2 : (((i : ℤ) - k) * (((i : ℤ) - k) - 1)) ≥ -2 * ((i : ℤ) - k) := by
        have : (i : ℤ) - k ≤ -1 := by omega
        nlinarith
      have h3 : ((k : ℤ) - i) ≤ t := by linarith
      omega
  unfold phiExp
  rw [hCa]
  generalize ((M + i - k) * (M + i - k - 1) / 2 : ℕ) = s at *
  generalize (M * (M - 1) / 2 : ℕ) = m0 at *
  generalize (((i : ℤ) - k) * (((i : ℤ) - k) - 1) / 2) = t at *
  have hM1 : 1 ≤ M + i - k := by omega
  have hc : ((M + i - k : ℕ) : ℤ) = M + ((i : ℤ) - k) := by omega
  have hc1 : ((M + i - k - 1 : ℕ) : ℤ) = M + ((i : ℤ) - k) - 1 := by omega
  have hc2 : ((M - 1 : ℕ) : ℤ) = (M : ℤ) - 1 := by omega
  have e1' : 2 * (s : ℤ) = (M + ((i : ℤ) - k)) * (M + ((i : ℤ) - k) - 1) := by
    have := (by exact_mod_cast e1 : 2 * (s : ℤ) = ((M + i - k : ℕ) : ℤ) * ((M + i - k - 1 : ℕ) : ℤ))
    rwa [hc, hc1] at this
  have e2' : 2 * (m0 : ℤ) = M * ((M : ℤ) - 1) := by
    have := (by exact_mod_cast e2 : 2 * (m0 : ℤ) = (M : ℤ) * ((M - 1 : ℕ) : ℤ))
    rwa [hc2] at this
  have : (s : ℤ) = m0 + M * ((i : ℤ) - k) + t := by nlinarith
  zify
  rw [Int.toNat_of_nonneg hN]
  linear_combination this


theorem mem_kernel (ε : ℕ → Bool) (n Δ : ℕ) (hn : 1 ≤ n) (R : Fin (2 * n + 1) → ℤ[X])
    (hR : inBody ε n Δ R) (r : Fin (2 * n + 1) → ℤ)
    (hr : ∀ k, (r k : ℚ) = 9 ^ rowDeg R * (R k).eval₂ (Int.castRingHom ℚ) qBase) :
    intRow r ∈ kernelSet ε n (8 * n) (2 * n) := by
  intro i hi1 hin
  rw [coeff_QF]
  have hT := congrArg (Polynomial.eval₂ (Int.castRingHom ℚ) qBase) (hR.2 i hi1 hin)
  simp only [Polynomial.eval₂_finsetSum, Polynomial.eval₂_mul, Polynomial.eval₂_X_pow,
    Polynomial.eval₂_zero] at hT
  have hterm : ∀ k : Fin (2 * n + 1), intRow r k * basisCoeff ε (8 * n) k (8 * n + i) =
      qBase ^ (8 * n * (8 * n - 1) / 2 + 8 * n * i + prefixCount ε (8 * n)) * 9 ^ rowDeg R *
        (qBase ^ phiExp ε (8 * n) ((i : ℤ) - k) *
          (R k).eval₂ (Int.castRingHom ℚ) qBase) := by
    intro k
    have hk : (k : ℕ) ≤ 8 * n := by have := k.isLt; omega
    have hki : (k : ℕ) ≤ 8 * n + i := by omega
    rw [basisCoeff, ite_eq_left hki, Collatz.L4471.coeffA, intRow, hr k]
    have := phiExp_spec ε (8 * n) i k hk hi1 (by omega)
    have hp : qBase ^ ((k : ℕ) * (8 * n)) * qBase ^ ((8 * n + i - k) * (8 * n + i - k - 1) / 2 +
        prefixCount ε (8 * n + i - k)) =
        qBase ^ (8 * n * (8 * n - 1) / 2 + 8 * n * i + prefixCount ε (8 * n)) *
          qBase ^ phiExp ε (8 * n) ((i : ℤ) - k) := by
      rw [← pow_add, ← pow_add, this]
    calc _ = 9 ^ rowDeg R * (R k).eval₂ (Int.castRingHom ℚ) qBase *
          (qBase ^ ((k : ℕ) * (8 * n)) * qBase ^ ((8 * n + i - k) * (8 * n + i - k - 1) / 2 +
            prefixCount ε (8 * n + i - k))) := by ring
      _ = _ := by rw [hp]; ring
  rw [Finset.sum_congr rfl fun k _ => hterm k, ← Finset.mul_sum, hT, mul_zero]

/-! ### The surplus bound -/

theorem exponentE_eq (n : ℕ) : exponentE (8 * n) (2 * n) = 68 * n ^ 2 + 46 * n := by
  unfold exponentE
  have : (8 * n) ^ 2 + (2 * n) ^ 2 + 6 * (8 * n) = (68 * n ^ 2 + 46 * n) + 2 * n := by ring
  omega

theorem precisionV_eq (n : ℕ) : precisionV n (8 * n) = 120 * n ^ 2 + 75 * n + 7 := by
  unfold precisionV
  have : 3 * (8 * n) ^ 2 + 6 * (8 * n) * n + 17 * (8 * n) + 14 * n + 14 =
      2 * (120 * n ^ 2 + 75 * n + 7) := by ring
  rw [this, Nat.mul_div_cancel_left _ (by norm_num)]

theorem surplus_le (n Δ H : ℕ) (hn : 1 ≤ n) (hH : 1 ≤ H) :
    surplusBound n Δ (H : ℝ) ≤
      ((precisionV n (8 * n) + 3 * (n * (n - 1)) / 2 : ℕ) : ℝ) -
        Real.logb 2 ((5 * (H : ℚ) * (3 : ℚ) ^ (exponentE (8 * n) (2 * n) + 2 * Δ) *
          qBase ^ (n ^ 2) : ℚ) : ℝ) := by
  have hw : 2 * (3 * (n * (n - 1)) / 2) = 3 * (n * (n - 1)) :=
    Nat.two_mul_div_two_of_even ((Nat.even_mul_pred_self n).mul_left 3)
  have hw' : (2 : ℝ) * ((3 * (n * (n - 1)) / 2 : ℕ) : ℝ) = 3 * ((n : ℝ) * ((n : ℝ) - 1)) := by
    have := congrArg (fun x : ℕ => (x : ℝ)) hw
    simp only [Nat.cast_mul, Nat.cast_ofNat, Nat.cast_pred hn] at this
    exact this
  have hHr : (0 : ℝ) < H := by exact_mod_cast hH
  have h5 : (0 : ℝ) < 5 := by norm_num
  have h3 : (0 : ℝ) < 3 := by norm_num
  have hq : (0 : ℝ) < (8 / 9 : ℝ) := by norm_num
  have hlog : Real.logb 2 ((5 * (H : ℚ) * (3 : ℚ) ^ (exponentE (8 * n) (2 * n) + 2 * Δ) *
      qBase ^ (n ^ 2) : ℚ) : ℝ) = Real.logb 2 5 + Real.logb 2 H +
        ((exponentE (8 * n) (2 * n) + 2 * Δ : ℕ) : ℝ) * Real.logb 2 3 +
        ((n ^ 2 : ℕ) : ℝ) * (3 - 2 * Real.logb 2 3) := by
    push_cast
    simp only [qBase]
    push_cast
    rw [Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
      Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow]
    have h8 : Real.logb 2 (8 / 9 : ℝ) = 3 - 2 * Real.logb 2 3 := by
      rw [Real.logb_div (by norm_num) (by norm_num),
        show (8 : ℝ) = 2 ^ 3 by norm_num, show (9 : ℝ) = 3 ^ 2 by norm_num, Real.logb_pow,
        Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
      push_cast
      ring
    push_cast at h8 ⊢
    rw [h8]
  rw [hlog, Nat.cast_add, precisionV_eq, exponentE_eq]
  push_cast
  unfold surplusBound
  have hw2 : ((3 * (n * (n - 1)) / 2 : ℕ) : ℝ) = 3 / 2 * ((n : ℝ) * ((n : ℝ) - 1)) := by
    linarith
  rw [hw2]
  nlinarith

/-! ### The profile inequalities -/

theorem col_exp_le (ε : ℕ → Bool) (M k : ℕ) (hk : k ≤ M) :
    (2 * M + 5) * k + eFun ε (M - k) + k ≤ M ^ 2 + k ^ 2 + 6 * M := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le' hk
  rw [Nat.add_sub_cancel]
  have hC := Collatz.L9978.prefixCount_le ε j
  unfold eFun
  rcases j with _ | j
  · simp only [Nat.zero_add, mul_zero, Nat.zero_sub] at *
    nlinarith
  · simp only [Nat.add_sub_cancel] at *
    nlinarith

theorem deg_le (n k Δ deg : ℕ) (hdeg : (deg : ℤ) ≤ upperExp n k Δ) :
    k ^ 2 + 2 * deg + 2 * n ≤ 4 * n ^ 2 + k + 2 * Δ := by
  unfold upperExp at hdeg
  have h1 : ((⌊(n : ℚ) ^ 2 + n * k - 3 * (k : ℚ) ^ 2 / 4⌋ : ℤ) : ℚ) ≤
      (n : ℚ) ^ 2 + n * k - 3 * (k : ℚ) ^ 2 / 4 := Int.floor_le _
  generalize ⌊(n : ℚ) ^ 2 + n * k - 3 * (k : ℚ) ^ 2 / 4⌋ = f at *
  have h2 : 4 * f ≤ 4 * (n : ℤ) ^ 2 + 4 * n * k - 3 * (k : ℤ) ^ 2 := by
    have : (4 * f : ℚ) ≤ 4 * (n : ℚ) ^ 2 + 4 * n * k - 3 * (k : ℚ) ^ 2 := by linarith
    exact_mod_cast this
  have h3 : 2 * ((k : ℤ) ^ 2 + 2 * deg + 2 * n - 4 * n ^ 2 - k - 2 * Δ) ≤ 1 := by
    nlinarith [sq_nonneg ((2 * n : ℤ) - k - 1)]
  have : (k : ℤ) ^ 2 + 2 * deg + 2 * n ≤ 4 * n ^ 2 + k + 2 * Δ := by omega
  exact_mod_cast this

theorem prec_term (ε : ℕ → Bool) (n k v ord : ℕ) (hn : 1 ≤ n) (hk : k ≤ 2 * n)
    (hv : 3 * ord ≤ v) (hl : lowerExp n k ≤ ord) :
    precisionV n (8 * n) + 3 * (n * (n - 1)) / 2 ≤ v + 3 * (8 * n) * k +
      3 * Nat.choose (8 * n + n + 1 - k) 2 + 3 * prefixCount ε (8 * n + n + 1 - k) +
        7 * (8 * n + n + 1) := by
  have hl' : 4 * (n : ℤ) ^ 2 - (k : ℤ) ^ 2 ≤ 4 * ord := by
    have h1 : ((n : ℚ) ^ 2 - (k : ℚ) ^ 2 / 4) ≤ (lowerExp n k : ℚ) := Int.le_ceil _
    have h2 : (lowerExp n k : ℚ) ≤ ord := by exact_mod_cast hl
    have : (4 * (n : ℚ) ^ 2 - (k : ℚ) ^ 2) ≤ 4 * ord := by linarith
    exact_mod_cast this
  have hw : 2 * (3 * (n * (n - 1)) / 2) = 3 * (n * (n - 1)) :=
    Nat.two_mul_div_two_of_even ((Nat.even_mul_pred_self n).mul_left 3)
  have hc : 2 * Nat.choose (8 * n + n + 1 - k) 2 =
      (8 * n + n + 1 - k) * (8 * n + n + 1 - k - 1) := by
    rw [Nat.choose_two_right]
    exact Nat.two_mul_div_two_of_even (Nat.even_mul_pred_self _)
  rw [precisionV_eq]
  generalize 3 * (n * (n - 1)) / 2 = w at *
  generalize Nat.choose (8 * n + n + 1 - k) 2 = c at *
  generalize prefixCount ε (8 * n + n + 1 - k) = C at *
  have hs : ((8 * n + n + 1 - k : ℕ) : ℤ) = 9 * n + 1 - k := by omega
  have hs1 : ((8 * n + n + 1 - k - 1 : ℕ) : ℤ) = 9 * n - k := by omega
  have hn1 : ((n - 1 : ℕ) : ℤ) = (n : ℤ) - 1 := by omega
  have hc' : 2 * (c : ℤ) = (9 * n + 1 - k) * (9 * n - k) := by
    rw [← hs, ← hs1]; exact_mod_cast hc
  have hw' : 2 * (w : ℤ) = 3 * ((n : ℤ) * ((n : ℤ) - 1)) := by
    rw [← hn1]; exact_mod_cast hw
  have hkz : (k : ℤ) ≤ 2 * n := by exact_mod_cast hk
  have hv' : 3 * (ord : ℤ) ≤ v := by exact_mod_cast hv
  have hC0 : (0 : ℤ) ≤ C := Int.natCast_nonneg C
  zify
  nlinarith [sq_nonneg ((2 : ℤ) * n - k)]

theorem order_term (n k ord : ℕ) (hk : k ≤ 2 * n) (hl : lowerExp n k ≤ ord) :
    n ^ 2 ≤ ord + 8 * n * k := by
  have hl' : 4 * (n : ℤ) ^ 2 - (k : ℤ) ^ 2 ≤ 4 * ord := by
    have h1 : ((n : ℚ) ^ 2 - (k : ℚ) ^ 2 / 4) ≤ (lowerExp n k : ℚ) := Int.le_ceil _
    have h2 : (lowerExp n k : ℚ) ≤ ord := by exact_mod_cast hl
    have : (4 * (n : ℚ) ^ 2 - (k : ℚ) ^ 2) ≤ 4 * ord := by linarith
    exact_mod_cast this
  have hkz : (k : ℤ) ≤ 2 * n := by exact_mod_cast hk
  have : (n : ℤ) ^ 2 ≤ ord + 8 * n * k := by
    have h0 : (0 : ℤ) ≤ k := Int.natCast_nonneg k
    have h1 : (0 : ℤ) ≤ n := Int.natCast_nonneg n
    nlinarith [mul_nonneg h0 (sub_nonneg.mpr hkz), mul_nonneg h0 h1]
  exact_mod_cast this

/-! ### The row price -/

theorem polyQ_zero (M d : ℕ) : polyQ M d (intRow (0 : Fin (d + 1) → ℤ)) = 0 := by
  simp [polyQ, intRow]

theorem polyP_zero (ε : ℕ → Bool) (M d : ℕ) : polyP ε M d (intRow (0 : Fin (d + 1) → ℤ)) = 0 := by
  rw [Collatz.L9978.polyP, polyQ_zero]
  simp

theorem one_le_maxL1 {d : ℕ} (R : Fin (d + 1) → ℤ[X]) (hR : R ≠ 0) : 1 ≤ maxL1 R := by
  obtain ⟨k, hk⟩ : ∃ k, R k ≠ 0 := by
    by_contra h
    exact hR (funext fun k => by_contra fun hk => h ⟨k, hk⟩)
  have h1 : 1 ≤ normL1 (R k) := by
    unfold normL1
    obtain ⟨i, hi⟩ : (R k).support.Nonempty := Polynomial.support_nonempty.mpr hk
    exact (Nat.pos_of_ne_zero (by simpa using Polynomial.mem_support_iff.mp hi)).trans_le
      (Finset.single_le_sum (f := fun i => ((R k).coeff i).natAbs) (fun _ _ => Nat.zero_le _) hi)
  exact h1.trans (Finset.le_sup (f := fun k => normL1 (R k)) (Finset.mem_univ k))

theorem le_padicValInt_of_dvd (p : ℕ) [Fact p.Prime] (m : ℕ) (c : ℤ) (hc : c ≠ 0)
    (h : (p : ℤ) ^ m ∣ c) : m ≤ padicValInt p c :=
  ((padicValInt_dvd_iff m c).mp h).resolve_left hc

theorem row_price_proof : rowPrice := by
  intro ε n Δ hn R hR hR0
  have hn1 : 1 ≤ n := by omega
  have hdeg : ∀ k, (R k).natDegree ≤ rowDeg R := fun k =>
    Finset.le_sup (f := fun k => (R k).natDegree) (Finset.mem_univ k)
  have hq0 : 0 ≤ qBase := by norm_num [qBase]
  have hq1 : qBase ≤ 1 := by norm_num [qBase]
  have hH1 := one_le_maxL1 R hR0
  have hsurp := surplus_le n Δ (maxL1 R) hn1 hH1
  refine ⟨fun k => rowInt (rowDeg R) (R k), fun k => cast_rowInt _ _ (hdeg k), ?_⟩
  set r : Fin (2 * n + 1) → ℤ := fun k => rowInt (rowDeg R) (R k) with hrdef
  have hr : ∀ k, (r k : ℚ) = 9 ^ rowDeg R * (R k).eval₂ (Int.castRingHom ℚ) qBase :=
    fun k => cast_rowInt _ _ (hdeg k)
  by_cases hr0 : r = 0
  · refine ⟨0, 0, ?_, ?_, ?_, ?_, hsurp⟩
    · simp [pairAtA, hr0, polyP_zero]
    · simp [pairAtB, hr0, polyQ_zero]
    · simp only [Int.cast_zero, abs_zero, max_self]
      positivity
    · simp
  have hker := mem_kernel ε n Δ hn1 R hR r hr
  obtain ⟨⟨a0, b0, ha0, hb0, -, -⟩, htail, hheight⟩ :=
    Collatz.L9979.claim ε n (8 * n) (2 * n) hn1 (by omega) (by omega) r hr0 hker
  have hhe := hheight R hr
  have hne : ∃ k, r k ≠ 0 := by
    by_contra h
    exact hr0 (funext fun k => by_contra fun hk => h ⟨k, hk⟩)
  have hRk : ∀ k, r k ≠ 0 → R k ≠ 0 := fun k hk h0 => hk (by simp [hrdef, rowInt, h0])
  have hlow : ∀ k, R k ≠ 0 → lowerExp n k ≤ (R k).natTrailingDegree := fun k hk =>
    (hR.1 k _ (mt Polynomial.trailingCoeff_eq_zero.mp hk)).1
  have hupp : ∀ k, R k ≠ 0 → ((R k).natDegree : ℤ) ≤ upperExp n k Δ := fun k hk =>
    (hR.1 k _ (Polynomial.leadingCoeff_ne_zero.mpr hk)).2
  -- the exponent
  set e' : ℤ := (exponentE (8 * n) (2 * n) : ℤ) - 2 * (rowDeg R : ℤ) + 2 * (Δ : ℤ) with he'
  have hEr : exponentEr ε (8 * n) (2 * n) r ≤ e' := by
    obtain ⟨k0, hk0⟩ := hne
    refine csSup_le ⟨_, k0, hk0, rfl⟩ ?_
    rintro _ ⟨k, hk, rfl⟩
    have hk8 : (k : ℕ) ≤ 8 * n := by have := k.isLt; omega
    have hA := col_exp_le ε (8 * n) k hk8
    have hdg := deg_le n k Δ (R k).natDegree (hupp k (hRk k hk))
    have hv3 : 2 * (rowDeg R - (R k).natDegree) ≤ padicValInt 3 (r k) :=
      le_padicValInt_of_dvd 3 _ _ hk (three_dvd_rowInt _ _ (hdeg k))
    have hE := exponentE_eq n
    have hD := hdeg k
    zify [hD] at hA hdg hv3 hE
    simp only [he']
    rw [hE]
    push_cast
    nlinarith
  obtain ⟨t, ht⟩ : ∃ t : ℕ, (t : ℤ) = e' - exponentEr ε (8 * n) (2 * n) r :=
    ⟨(e' - exponentEr ε (8 * n) (2 * n) r).toNat, by omega⟩
  have h3 : (3 : ℚ) ^ t * (3 : ℚ) ^ exponentEr ε (8 * n) (2 * n) r = (3 : ℚ) ^ e' := by
    rw [← zpow_natCast, ht, ← zpow_add₀ (by norm_num)]
    congr 1
    ring
  have h3' : (3 : ℚ) ^ t * (3 : ℚ) ^ (exponentEr ε (8 * n) (2 * n) r + 2 * (rowDeg R : ℤ)) =
      (3 : ℚ) ^ (exponentE (8 * n) (2 * n) + 2 * Δ) := by
    rw [← zpow_natCast, ht, ← zpow_add₀ (by norm_num), ← zpow_natCast]
    congr 1
    simp only [he']
    push_cast
    ring
  -- the precision and the order
  have hW : precisionV n (8 * n) + 3 * (n * (n - 1)) / 2 ≤ precisionW ε n (8 * n) (2 * n) r := by
    obtain ⟨k, hk, hkeq⟩ := Nat.sInf_mem (s := (fun k : Fin (2 * n + 1) =>
      padicValInt 2 (r k) + 3 * (8 * n) * (k : ℕ) + 3 * Nat.choose (8 * n + n + 1 - k) 2 +
        3 * prefixCount ε (8 * n + n + 1 - k) + 7 * (8 * n + n + 1)) '' {k | r k ≠ 0})
      (by obtain ⟨k0, hk0⟩ := hne; exact ⟨_, k0, hk0, rfl⟩)
    unfold Collatz.L9979.precisionW
    rw [← hkeq]
    exact prec_term ε n k _ (R k).natTrailingDegree hn1 (by have := k.isLt; omega)
      (le_padicValInt_of_dvd 2 _ _ hk (two_dvd_rowInt _ _)) (hlow k (hRk k hk))
  have hm : n ^ 2 ≤ Collatz.L9979.orderM (8 * n) (2 * n) R := by
    obtain ⟨k, hk, hkeq⟩ := Nat.sInf_mem (s := (fun k : Fin (2 * n + 1) =>
      (R k).natTrailingDegree + 8 * n * (k : ℕ)) '' {k | R k ≠ 0})
      (by obtain ⟨k0, hk0⟩ := hne; exact ⟨_, k0, hRk k0 hk0, rfl⟩)
    unfold Collatz.L9979.orderM
    rw [← hkeq]
    exact order_term n k _ (by have := k.isLt; omega) (hlow k hk)
  have hqm : qBase ^ Collatz.L9979.orderM (8 * n) (2 * n) R ≤ qBase ^ (n ^ 2) :=
    pow_le_pow_of_le_one hq0 hq1 hm
  have h30 : (0 : ℚ) ≤ (3 : ℚ) ^ t := by positivity
  have hbd : ∀ x : ℚ, |x| ≤ 5 * (maxL1 R : ℚ) * (3 : ℚ) ^ (exponentEr ε (8 * n) (2 * n) r +
      2 * (rowDeg R : ℤ)) * qBase ^ Collatz.L9979.orderM (8 * n) (2 * n) R → |(3 : ℚ) ^ t * x| ≤
        5 * (maxL1 R : ℚ) * (3 : ℚ) ^ (exponentE (8 * n) (2 * n) + 2 * Δ) * qBase ^ (n ^ 2) := by
    intro x hx
    rw [abs_mul, abs_of_nonneg h30]
    calc (3 : ℚ) ^ t * |x| ≤ (3 : ℚ) ^ t * (5 * (maxL1 R : ℚ) * (3 : ℚ) ^
          (exponentEr ε (8 * n) (2 * n) r + 2 * (rowDeg R : ℤ)) *
            qBase ^ Collatz.L9979.orderM (8 * n) (2 * n) R) := mul_le_mul_of_nonneg_left hx h30
      _ = 5 * (maxL1 R : ℚ) * ((3 : ℚ) ^ t * (3 : ℚ) ^
          (exponentEr ε (8 * n) (2 * n) r + 2 * (rowDeg R : ℤ))) *
            qBase ^ Collatz.L9979.orderM (8 * n) (2 * n) R := by ring
      _ ≤ _ := by
        rw [h3']
        exact mul_le_mul_of_nonneg_left hqm (by positivity)
  refine ⟨(3 : ℤ) ^ t * a0, (3 : ℤ) ^ t * b0, ?_, ?_, ?_, ?_, hsurp⟩
  · rw [pairAtA, ← h3]
    have := ha0
    rw [Collatz.L9979.pairA] at this
    push_cast
    rw [this]
    ring
  · rw [pairAtB, ← h3]
    have := hb0
    rw [Collatz.L9979.pairB] at this
    push_cast
    rw [this]
    ring
  · refine max_le ?_ ?_
    · push_cast
      rw [ha0]
      exact hbd _ ((le_max_left _ _).trans hhe)
    · push_cast
      rw [hb0]
      exact hbd _ ((le_max_right _ _).trans hhe)
  · have e1 : (((((3 : ℤ) ^ t * b0 : ℤ) : ℚ) : ℚ_[2])) =
        (3 : ℚ_[2]) ^ t * ((pairB ε (8 * n) (2 * n) r : ℚ) : ℚ_[2]) := by
      rw [← hb0]; push_cast; ring
    have e2 : (((((3 : ℤ) ^ t * a0 : ℤ) : ℚ) : ℚ_[2])) =
        (3 : ℚ_[2]) ^ t * ((pairA ε (8 * n) (2 * n) r : ℚ) : ℚ_[2]) := by
      rw [← ha0]; push_cast; ring
    rw [e1, e2]
    calc ‖(3 : ℚ_[2]) ^ t * ((pairB ε (8 * n) (2 * n) r : ℚ) : ℚ_[2]) * twoAdicF ε -
          (3 : ℚ_[2]) ^ t * ((pairA ε (8 * n) (2 * n) r : ℚ) : ℚ_[2])‖
        = ‖(3 : ℚ_[2]) ^ t‖ * ‖((pairB ε (8 * n) (2 * n) r : ℚ) : ℚ_[2]) * twoAdicF ε -
          ((pairA ε (8 * n) (2 * n) r : ℚ) : ℚ_[2])‖ := by
          rw [← norm_mul]; congr 1; ring
      _ ≤ 1 * ((2 ^ precisionW ε n (8 * n) (2 * n) r : ℝ))⁻¹ :=
          mul_le_mul (Collatz.L9978.norm_three_pow_le t) htail (norm_nonneg _) zero_le_one
      _ ≤ _ := by
          rw [one_mul]
          exact inv_anti₀ (by positivity) (pow_le_pow_right₀ (by norm_num) hW)

theorem logb_two_three_pos : 0 < Real.logb 2 3 := Real.logb_pos (by norm_num) (by norm_num)

theorem quad_tendsto (p a k0 : ℝ) (hp : 0 < p) :
    Tendsto (fun n : ℕ => p * (n : ℝ) ^ 2 + a * n + k0) atTop atTop := by
  have h1 : Tendsto (fun n : ℕ => p * (n : ℝ) + a) atTop atTop :=
    tendsto_atTop_add_const_right _ _ ((tendsto_natCast_atTop_atTop).const_mul_atTop hp)
  have h2 : Tendsto (fun n : ℕ => (n : ℝ) * (p * (n : ℝ) + a)) atTop atTop :=
    tendsto_natCast_atTop_atTop.atTop_mul_atTop₀ h1
  have h3 := tendsto_atTop_add_const_right _ k0 h2
  refine h3.congr fun n => ?_
  ring

theorem paid_proof : paid := by
  intro δ hδ Δ H hΔ hH
  have hL := logb_two_three_pos
  set L := Real.logb 2 3 with hLdef
  have hκ : 2 * L * δ < 118.5 - 66 * L := by
    rw [lt_div_iff₀ (by positivity)] at hδ
    linarith
  set κ : ℝ := 118.5 - 66 * L - 2 * L * δ with hκdef
  have hκpos : 0 < κ := by rw [hκdef]; linarith
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hμ : 0 < κ / 4 * Real.log 2 := by positivity
  have hH' := hH.def hμ
  have hbound : ∀ᶠ n : ℕ in atTop, surplusBound n (Δ n) (H n) ≥
      (3 * κ / 4) * (n : ℝ) ^ 2 + (73.5 - 46 * L) * n + (7 - Real.logb 2 5) := by
    filter_upwards [hΔ, hH'] with n hn hn2
    have h1 : |Real.logb 2 (H n)| ≤ κ / 4 * (n : ℝ) ^ 2 := by
      rw [Real.logb, abs_div, abs_of_pos hlog2, div_le_iff₀ hlog2]
      have : ‖Real.log (H n)‖ ≤ κ / 4 * Real.log 2 * ‖(n : ℝ) ^ 2‖ := hn2
      rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_pow, Nat.abs_cast] at this
      nlinarith
    have h2 := (abs_le.mp h1).2
    unfold surplusBound
    have : 2 * (Δ n : ℝ) * L ≤ 2 * L * δ * (n : ℝ) ^ 2 := by nlinarith
    nlinarith
  exact tendsto_atTop_mono' _ hbound (quad_tendsto _ _ _ (by positivity))

theorem claim : statement := ⟨row_price_proof, paid_proof⟩

end Collatz.L9981
