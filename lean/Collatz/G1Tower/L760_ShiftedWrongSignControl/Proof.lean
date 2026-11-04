/-
Collatz/G1Tower/L760_ShiftedWrongSignControl/Proof.lean -- proof of claim L760.

Wiki claim: wiki/theory/g1_tower/L760_shifted_wrong_sign_control.

Proof route:

* The finite input: with `negp = -D^4 P(q)` and `j = D^5 Q(q)` as
  natural numbers, every large-depth fact is an exact natural-number
  computation checked by the kernel (`decide +kernel`): the power
  bracket `2^(a+2) ≤ D < 2^(a+3)` (`pow_lower`, `pow_upper`), the
  bracket `4x < D < 8x` (`four_x_lt_D`, `D_lt_eight_x`), the signs
  `negp > 0` and `j > 0` (`p_neg_nat`, `j_pos_nat`), `2^d < D`
  (`two_pow_d_lt_D`), the bracket `7 j < N negp < 8 j`
  (`seven_j_lt`, `lt_eight_j`), the 3-units `3 ∤ N negp` and `3 ∤ j`
  (`Np_mod_three`, `j_mod_three`), and `3^d ∣ 2^g N negp + j`
  (`congNum_mod`).
* Floor and interval: the power bracket gives
  `floor(d log_2 3) = a + 2` (`floor_a`); `4x < D < 8x` gives
  `1/8 < q < 1/4`.
* Contact: `QH - P = z^9 (256 + 384z - 256z^2 - 512z^4)` (`contact`).
* Coprimality: an integer Bezout certificate `U P + V Q = 1` gives
  `IsCoprime` over `ℚ` (`coprime_rat`).
* Signs: `aeval_P` and `aeval_Q` identify `P(q) = -negp/D^4` and
  `Q(q) = j/D^5`, so `P(q) < 0 < Q(q)` and `xi = N negp/j > 0`
  (`xi_eq`).
* 3-adic legs: `xi` is a quotient of two 3-units, and
  `2^g xi + 1 = (2^g N negp + j)/j` (`xi_congruence_eq`) has a
  numerator divisible by `3^d` over a 3-unit denominator.
* Denominator: `7 < xi < 8`, so `xi` is not an integer.
-/
import Collatz.G1Tower.L760_ShiftedWrongSignControl.Statement

namespace Collatz.L760

open Polynomial

/-! ### The homogenized evaluations -/

/-- `negp = -D^4 P(q)` as a natural number. -/
def negp : ℕ := 8 * x * D ^ 3 - (D ^ 4 + 6 * x ^ 2 * D ^ 2 + 14 * x ^ 3 * D + 16 * x ^ 4)

/-- `j = D^5 Q(q)` as a natural number. -/
def j : ℕ :=
  D ^ 5 + 24 * x ^ 2 * D ^ 3 + 16 * x ^ 4 * D - (10 * x * D ^ 4 + 16 * x ^ 3 * D ^ 2 + 16 * x ^ 5)

/-- `N negp`, the numerator of `xi` over `j`. -/
def Np : ℕ := N * negp

/-- `2^g N negp + j`, the numerator of `2^g xi + 1` over `j`. -/
def congNum : ℕ := 2 ^ g * N * negp + j

/-! ### The finite input -/

/-- `2^(a+2) ≤ D`. -/
theorem pow_lower : 2 ^ (a + 2) ≤ 3 ^ d := by decide +kernel

/-- `D < 2^(a+3)`. -/
theorem pow_upper : 3 ^ d < 2 ^ (a + 3) := by decide +kernel

/-- `4x < D`. -/
theorem four_x_lt_D : 4 * x < D := by decide +kernel

/-- `D < 8x`. -/
theorem D_lt_eight_x : D < 8 * x := by decide +kernel

/-- `D^4 P(q) < 0`, with the terms of each sign collected. -/
theorem p_neg_nat : D ^ 4 + 6 * x ^ 2 * D ^ 2 + 14 * x ^ 3 * D + 16 * x ^ 4 < 8 * x * D ^ 3 := by
  decide +kernel

/-- `D^5 Q(q) > 0`, with the terms of each sign collected. -/
theorem j_pos_nat : 10 * x * D ^ 4 + 16 * x ^ 3 * D ^ 2 + 16 * x ^ 5 <
    D ^ 5 + 24 * x ^ 2 * D ^ 3 + 16 * x ^ 4 * D := by decide +kernel

/-- `7 j < N negp`. -/
theorem seven_j_lt : 7 * j < Np := by decide +kernel

/-- `N negp < 8 j`. -/
theorem lt_eight_j : Np < 8 * j := by decide +kernel

/-- `3^d ∣ 2^g N negp + j`. -/
theorem congNum_mod : congNum % 3 ^ d = 0 := by decide +kernel

/-- `3 ∤ N negp`. -/
theorem Np_mod_three : Np % 3 ≠ 0 := by decide +kernel

/-- `3 ∤ j`. -/
theorem j_mod_three : j % 3 ≠ 0 := by decide +kernel

/-- `2^d < D`, so `N > 0`. -/
theorem two_pow_d_lt_D : 2 ^ d < D := by decide +kernel

/-! ### Floor and positivity -/

theorem floor_a : (a : ℤ) = ⌊(d : ℝ) * Real.logb 2 3⌋ - 2 := by
  have hL : (d : ℝ) * Real.logb 2 3 = Real.logb 2 ((3 : ℝ) ^ d) := (Real.logb_pow 2 3 d).symm
  have h3 : (0 : ℝ) < (3 : ℝ) ^ d := by positivity
  have hf : ⌊(d : ℝ) * Real.logb 2 3⌋ = ((a + 2 : ℕ) : ℤ) := by
    rw [Int.floor_eq_iff, hL]
    constructor
    · rw [Real.le_logb_iff_rpow_le (by norm_num) h3]
      have : ((((a + 2 : ℕ) : ℤ) : ℝ)) = ((a + 2 : ℕ) : ℝ) := by norm_cast
      rw [this, Real.rpow_natCast]
      exact_mod_cast pow_lower
    · rw [Real.logb_lt_iff_lt_rpow (by norm_num) h3]
      have : ((((a + 2 : ℕ) : ℤ) : ℝ)) + 1 = ((a + 3 : ℕ) : ℝ) := by push_cast; ring
      rw [this, Real.rpow_natCast]
      exact_mod_cast pow_upper
  rw [hf]
  push_cast
  ring

theorem D_pos : (0 : ℚ) < D := by
  have : 0 < D := by unfold D; positivity
  exact_mod_cast this

theorem negp_pos : 0 < negp := Nat.sub_pos_of_lt p_neg_nat

theorem j_pos : 0 < j := Nat.sub_pos_of_lt j_pos_nat

theorem N_pos : 0 < N := Nat.sub_pos_of_lt two_pow_d_lt_D

/-! ### Evaluations -/

theorem aeval_P : aeval q P = -(negp : ℚ) / (D : ℚ) ^ 4 := by
  have hc : (negp : ℚ) = 8 * (x : ℚ) * (D : ℚ) ^ 3 -
      ((D : ℚ) ^ 4 + 6 * (x : ℚ) ^ 2 * (D : ℚ) ^ 2 + 14 * (x : ℚ) ^ 3 * (D : ℚ) +
        16 * (x : ℚ) ^ 4) := by
    unfold negp
    rw [Nat.cast_sub p_neg_nat.le]
    push_cast
    ring
  have hD := D_pos.ne'
  simp only [P, map_sub, map_add, map_mul, map_pow, map_one, map_ofNat, aeval_X]
  rw [hc, q]
  field_simp
  ring

theorem aeval_Q : aeval q Q = (j : ℚ) / (D : ℚ) ^ 5 := by
  have hc : (j : ℚ) =
      (D : ℚ) ^ 5 + 24 * (x : ℚ) ^ 2 * (D : ℚ) ^ 3 + 16 * (x : ℚ) ^ 4 * (D : ℚ) -
        (10 * (x : ℚ) * (D : ℚ) ^ 4 + 16 * (x : ℚ) ^ 3 * (D : ℚ) ^ 2 +
          16 * (x : ℚ) ^ 5) := by
    unfold j
    rw [Nat.cast_sub j_pos_nat.le]
    push_cast
    ring
  have hD := D_pos.ne'
  simp only [Q, map_sub, map_add, map_mul, map_pow, map_one, map_ofNat, aeval_X]
  rw [hc, q]
  field_simp
  ring

/-- `xi = N negp / j`. -/
theorem xi_eq : xi = (Np : ℚ) / (j : ℚ) := by
  have hD := D_pos.ne'
  have hj : (j : ℚ) ≠ 0 := by exact_mod_cast j_pos.ne'
  unfold xi Np
  rw [aeval_P, aeval_Q]
  push_cast
  generalize (D : ℚ) = E at hD ⊢
  generalize (j : ℚ) = F at hj ⊢
  generalize (negp : ℚ) = G
  generalize (N : ℚ) = n
  field_simp

/-- `2^g xi + 1 = (2^g N negp + j) / j`. -/
theorem xi_congruence_eq : (2 : ℚ) ^ g * xi + 1 = (congNum : ℚ) / (j : ℚ) := by
  have hj : (j : ℚ) ≠ 0 := by exact_mod_cast j_pos.ne'
  rw [xi_eq]
  unfold congNum Np
  push_cast
  generalize (j : ℚ) = F at hj ⊢
  generalize (negp : ℚ) = G
  generalize (N : ℚ) = n
  generalize (2 : ℚ) ^ g = t
  field_simp

/-! ### Contact and coprimality -/

/-- `QH - P = z^9 (256 + 384z - 256z^2 - 512z^4)`. -/
theorem contact : X ^ 9 ∣ Q * H - P := by
  refine ⟨256 + 384 * X - 256 * X ^ 2 - 512 * X ^ 4, ?_⟩
  unfold P Q H
  ring

/-- The integer certificate `U P + V Q = 1` gives coprimality over `ℚ`. -/
theorem coprime_rat : IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)) := by
  have h : IsCoprime P Q := by
    refine ⟨-170004 + 552064 * X - 351976 * X ^ 2 + 343152 * X ^ 3 - 402784 * X ^ 4,
      170005 - 212046 * X - 412068 * X ^ 2 - 402784 * X ^ 3, ?_⟩
    unfold P Q
    ring
  exact h.map (Polynomial.mapRingHom (Int.castRingHom ℚ))

theorem claim : statement := by
  have hD := D_pos
  have hj : (0 : ℚ) < j := by exact_mod_cast j_pos
  have hNp : (0 : ℚ) < (Np : ℚ) := by exact_mod_cast Nat.mul_pos N_pos negp_pos
  refine ⟨floor_a, ?_, ?_, contact, coprime_rat, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [q, lt_div_iff₀ hD]
    have : (D : ℚ) < 8 * x := by exact_mod_cast D_lt_eight_x
    linarith
  · rw [q, div_lt_iff₀ hD]
    have : 4 * (x : ℚ) < D := by exact_mod_cast four_x_lt_D
    linarith
  · rw [aeval_P]
    have : (0 : ℚ) < negp := by exact_mod_cast negp_pos
    exact div_neg_of_neg_of_pos (by linarith) (pow_pos hD 4)
  · rw [aeval_Q]
    exact div_pos hj (pow_pos hD 5)
  · rw [xi_eq]
    exact div_pos hNp hj
  · rw [xi_eq, padicValRat.div hNp.ne' hj.ne', padicValRat.of_nat, padicValRat.of_nat,
      padicValNat.eq_zero_of_not_dvd (fun h => Np_mod_three (Nat.mod_eq_zero_of_dvd h)),
      padicValNat.eq_zero_of_not_dvd (fun h => j_mod_three (Nat.mod_eq_zero_of_dvd h))]
    simp
  · right
    have hM : 0 < congNum := by have := j_pos; unfold congNum; omega
    have hMq : (0 : ℚ) < (congNum : ℚ) := by exact_mod_cast hM
    rw [xi_congruence_eq, padicValRat.div hMq.ne' hj.ne', padicValRat.of_nat (n := congNum),
      padicValRat.of_nat (n := j),
      padicValNat.eq_zero_of_not_dvd (fun h => j_mod_three (Nat.mod_eq_zero_of_dvd h))]
    have h9 : 3 ^ d ∣ congNum := Nat.dvd_of_mod_eq_zero congNum_mod
    have := (padicValNat_dvd_iff_le (p := 3) hM.ne').mp h9
    omega
  · by_contra hc
    have h1 : xi.den = 1 := by have := xi.den_pos; omega
    have hn := Rat.coe_int_num_of_den_eq_one h1
    have h7 : (7 : ℚ) < xi := by
      rw [xi_eq, lt_div_iff₀ hj]
      exact_mod_cast seven_j_lt
    have h8 : xi < 8 := by
      rw [xi_eq, div_lt_iff₀ hj]
      exact_mod_cast lt_eight_j
    rw [← hn] at h7 h8
    have a7 : (7 : ℤ) < xi.num := by exact_mod_cast h7
    have a8 : xi.num < 8 := by exact_mod_cast h8
    omega

end Collatz.L760
