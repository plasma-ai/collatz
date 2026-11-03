/-
Collatz/G1Tower/L760_ShiftedWrongSignControl/Proof.lean -- proof of
claim L760.

Wiki claim: wiki/theory/g1_tower/L760_shifted_wrong_sign_control (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The finite input (1): the power bracket `2^(a+2) < D < 2^(a+3)`
  (`pow_lower`, `pow_upper`), the sign of `p = D^4 P(q)` (`p_neg_nat`)
  and `j = D^5 Q(q) > N` (`j_gt_N_nat`) are exact natural-number
  comparisons checked by the kernel (`decide +kernel`). The prose
  derives `p < 0` from `p_0 < 0` through `x p = D p_0 - j`; the sign of
  `p` is checked directly instead.
* Floor and interval: `floor_eq_of_bracket` turns the power bracket into
  `floor(d log_2 3) = a + 2`; `q_lower` and `q_upper` give `1/8 < q < 1/4`.
* Contact: `QH - P = z^9 (256 + 384z - 256z^2 - 512z^4)` (`contact`).
* Coprimality: the integer certificate `U P + V Q = 512 = Res(P,Q)`
  (`bezout`) gives `IsCoprime` over `ℚ` (`coprime_rat`).
* Signs: `aeval_P` and `aeval_Q` identify `P(q) = p/D^4` and
  `Q(q) = j/D^5`, so `P(q) < 0 < Q(q)` and `xi = -N p/j > 0`
  (`xi_eq`, `xi_pos`).
* Reduction modulo 3: `p = 16x^4` and `j = -16x^5` modulo `D`
  (`p_mod_D`, `j_mod_D`), so `p`, `j` and `N` are 3-units
  (`xi_unit`); with `x = 2^g 2^d`, `j - 2^g N p` is divisible by `D`
  (`congruence_dvd`), which is the preceding-run congruence
  (`xi_congruence`).
* Denominator: the homogenized certificate `A p + B j = 512 D^8`
  (`bezout_hom`) and `j` coprime to 6 give `gcd(p, j) = 1`
  (`coprime_j_p`); an integral `xi` would force `j ∣ N`, against
  `0 < N < j` (`xi_den`).
-/
import Collatz.G1Tower.L760_ShiftedWrongSignControl.Statement

namespace Collatz.L760

open Polynomial

/-! ### The finite input (1) -/

/-- `2^(a+2) < D`. -/
theorem pow_lower : 2 ^ (a + 2) < D := by decide +kernel

/-- `D < 2^(a+3)`. -/
theorem pow_upper : D < 2 ^ (a + 3) := by decide +kernel

/-- `p = D^4 P(q) < 0`, with the terms of each sign collected. -/
theorem p_neg_nat :
    D ^ 4 + 6 * x ^ 2 * D ^ 2 + 14 * x ^ 3 * D + 16 * x ^ 4 < 8 * x * D ^ 3 := by
  decide +kernel

/-- `j = D^5 Q(q) > N = D - 2^d`, with the terms of each sign collected. -/
theorem j_gt_N_nat :
    10 * x * D ^ 4 + 16 * x ^ 3 * D ^ 2 + 16 * x ^ 5 + D <
      D ^ 5 + 24 * x ^ 2 * D ^ 3 + 16 * x ^ 4 * D + 2 ^ d := by
  decide +kernel

theorem d_pos : 0 < d := by decide

theorem a_eq : a = g + d := by decide

/- The literal exponents stay folded from here on, so that no tactic
tries to evaluate a power of them. -/
attribute [local irreducible] a d

/-! ### Floor and interval -/

/-- A strict power bracket `2^m < 3^n < 2^(m+1)` gives
`floor(n log_2 3) = m`. -/
theorem floor_eq_of_bracket (n m : ℕ) (h₁ : 2 ^ m < 3 ^ n) (h₂ : 3 ^ n < 2 ^ (m + 1)) :
    ⌊(n : ℝ) * Real.logb 2 3⌋ = m := by
  have h₁' : (2 : ℝ) ^ m < (3 : ℝ) ^ n := by exact_mod_cast h₁
  have h₂' : (3 : ℝ) ^ n < (2 : ℝ) ^ (m + 1) := by exact_mod_cast h₂
  have h3 : (0 : ℝ) < 3 ^ n := by positivity
  rw [← Real.logb_pow, Int.floor_eq_iff]
  constructor
  · rw [Int.cast_natCast, Real.le_logb_iff_rpow_le (by norm_num) h3, Real.rpow_natCast]
    exact h₁'.le
  · rw [Real.logb_lt_iff_lt_rpow (by norm_num) h3]
    have : ((m : ℤ) : ℝ) + 1 = ((m + 1 : ℕ) : ℝ) := by push_cast; ring
    rw [this, Real.rpow_natCast]
    exact h₂'

theorem floor_a : (a : ℤ) = ⌊(d : ℝ) * Real.logb 2 3⌋ - 2 := by
  rw [floor_eq_of_bracket d (a + 2) pow_lower pow_upper]
  push_cast
  ring

theorem D_pos : 0 < D := by
  unfold D
  positivity

theorem x_pos : 0 < x := by
  unfold x
  positivity

theorem q_lower : (1 / 8 : ℚ) < q := by
  have h : ((D : ℕ) : ℚ) < 8 * (x : ℚ) := by
    have := pow_upper
    rw [pow_add] at this
    unfold x
    exact_mod_cast (by linarith : D < 2 ^ a * 8).trans_eq (by ring)
  have hD : (0 : ℚ) < D := by exact_mod_cast D_pos
  rw [q, lt_div_iff₀ hD]
  linarith

theorem q_upper : q < 1 / 4 := by
  have h : 4 * (x : ℚ) < ((D : ℕ) : ℚ) := by
    have := pow_lower
    rw [pow_add] at this
    unfold x
    exact_mod_cast (by linarith : 2 ^ a * 4 < D).trans_eq' (by ring)
  have hD : (0 : ℚ) < D := by exact_mod_cast D_pos
  rw [q, div_lt_iff₀ hD]
  linarith

/-! ### Contact -/

theorem contact : X ^ 9 ∣ Q * H - P :=
  ⟨256 + 384 * X - 256 * X ^ 2 - 512 * X ^ 4, by unfold P Q H; ring⟩

/-! ### Coprimality -/

/-- The integer Bezout certificate `U P + V Q = 512`. -/
theorem bezout :
    (-87042048 + 282656768 * X - 180211712 * X ^ 2 + 175693824 * X ^ 3 -
          206225408 * X ^ 4 : ℤ[X]) * P +
        (87042560 - 108567552 * X - 210978816 * X ^ 2 - 206225408 * X ^ 3) * Q =
      512 := by
  unfold P Q
  ring

theorem coprime_rat : IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)) := by
  set U : ℤ[X] := -87042048 + 282656768 * X - 180211712 * X ^ 2 + 175693824 * X ^ 3 -
    206225408 * X ^ 4
  set V : ℤ[X] := 87042560 - 108567552 * X - 210978816 * X ^ 2 - 206225408 * X ^ 3
  have h := congrArg (Polynomial.map (Int.castRingHom ℚ)) bezout
  simp only [Polynomial.map_add, Polynomial.map_mul] at h
  refine ⟨C (1 / 512) * U.map (Int.castRingHom ℚ), C (1 / 512) * V.map (Int.castRingHom ℚ), ?_⟩
  calc C (1 / 512) * U.map (Int.castRingHom ℚ) * P.map (Int.castRingHom ℚ) +
        C (1 / 512) * V.map (Int.castRingHom ℚ) * Q.map (Int.castRingHom ℚ)
      = C (1 / 512) * (U.map (Int.castRingHom ℚ) * P.map (Int.castRingHom ℚ) +
          V.map (Int.castRingHom ℚ) * Q.map (Int.castRingHom ℚ)) := by ring
    _ = C (1 / 512) * 512 := by
        rw [h, Polynomial.map_ofNat]
    _ = 1 := by
        rw [← map_ofNat C 512, ← C_mul]
        norm_num

/-! ### Signs -/

/-- `p = D^4 P(q)`. -/
def pI : ℤ :=
  (D : ℤ) ^ 4 - 8 * x * D ^ 3 + 6 * x ^ 2 * D ^ 2 + 14 * x ^ 3 * D + 16 * x ^ 4

/-- `j = D^5 Q(q)`. -/
def jI : ℤ :=
  (D : ℤ) ^ 5 - 10 * x * D ^ 4 + 24 * x ^ 2 * D ^ 3 - 16 * x ^ 3 * D ^ 2 +
    16 * x ^ 4 * D - 16 * x ^ 5

theorem N_cast : (N : ℤ) = D - 2 ^ d := by
  have h : 2 ^ d ≤ D := Nat.pow_le_pow_left (by norm_num) d
  unfold N
  push_cast [h]
  ring

theorem N_pos : 0 < (N : ℤ) := by
  have h : 2 ^ d < D := Nat.pow_lt_pow_left (by norm_num) d_pos.ne'
  rw [N_cast]
  have : ((2 ^ d : ℕ) : ℤ) < (D : ℤ) := by exact_mod_cast h
  push_cast at this
  linarith

theorem pI_neg : pI < 0 := by
  have h : ((D ^ 4 + 6 * x ^ 2 * D ^ 2 + 14 * x ^ 3 * D + 16 * x ^ 4 : ℕ) : ℤ) <
      ((8 * x * D ^ 3 : ℕ) : ℤ) := by exact_mod_cast p_neg_nat
  push_cast at h
  unfold pI
  linarith

theorem N_lt_jI : (N : ℤ) < jI := by
  have h : ((10 * x * D ^ 4 + 16 * x ^ 3 * D ^ 2 + 16 * x ^ 5 + D : ℕ) : ℤ) <
      ((D ^ 5 + 24 * x ^ 2 * D ^ 3 + 16 * x ^ 4 * D + 2 ^ d : ℕ) : ℤ) := by
    exact_mod_cast j_gt_N_nat
  push_cast at h
  rw [N_cast]
  unfold jI
  linarith

theorem jI_pos : 0 < jI := N_pos.trans N_lt_jI

theorem aeval_P : aeval q P = (pI : ℚ) / (D : ℚ) ^ 4 := by
  have hD : (D : ℚ) ≠ 0 := by exact_mod_cast D_pos.ne'
  simp only [P, pI, q, map_add, map_sub, map_mul, map_pow, map_one, map_ofNat, aeval_X]
  field_simp
  push_cast
  ring

theorem aeval_Q : aeval q Q = (jI : ℚ) / (D : ℚ) ^ 5 := by
  have hD : (D : ℚ) ≠ 0 := by exact_mod_cast D_pos.ne'
  simp only [Q, jI, q, map_add, map_sub, map_mul, map_pow, map_one, map_ofNat, aeval_X]
  field_simp
  push_cast
  ring

theorem aeval_P_neg : aeval q P < 0 := by
  rw [aeval_P]
  have hD : (0 : ℚ) < D := by exact_mod_cast D_pos
  have hp : (pI : ℚ) < 0 := by exact_mod_cast pI_neg
  exact div_neg_of_neg_of_pos hp (by positivity)

theorem aeval_Q_pos : 0 < aeval q Q := by
  rw [aeval_Q]
  have hD : (0 : ℚ) < D := by exact_mod_cast D_pos
  have hj : (0 : ℚ) < jI := by exact_mod_cast jI_pos
  positivity

theorem xi_eq : xi = ((-(N : ℤ) * pI : ℤ) : ℚ) / (jI : ℚ) := by
  have hD : (D : ℚ) ≠ 0 := by exact_mod_cast D_pos.ne'
  have hj : (jI : ℚ) ≠ 0 := by exact_mod_cast jI_pos.ne'
  rw [xi, aeval_P, aeval_Q]
  field_simp
  push_cast
  ring

theorem xi_pos : 0 < xi := by
  rw [xi_eq]
  have hN : (0 : ℚ) < N := by exact_mod_cast N_pos
  have hp : (pI : ℚ) < 0 := by exact_mod_cast pI_neg
  have hj : (0 : ℚ) < jI := by exact_mod_cast jI_pos
  push_cast
  apply div_pos _ hj
  nlinarith [mul_pos hN (neg_pos.mpr hp)]

/-! ### Reduction modulo 3 -/

theorem D_cast : (D : ℤ) = 3 ^ d := by
  rw [D, Nat.cast_pow, Nat.cast_ofNat]

theorem x_cast : (x : ℤ) = 2 ^ a := by
  rw [x, Nat.cast_pow, Nat.cast_ofNat]

theorem three_dvd_D : (3 : ℤ) ∣ D := by
  rw [D_cast]
  exact dvd_pow_self 3 d_pos.ne'

theorem not_three_dvd_two_pow (k : ℕ) : ¬ (3 : ℤ) ∣ 2 ^ k := by
  intro h
  have := Int.prime_three.dvd_of_dvd_pow h
  omega

theorem p_mod_D : (D : ℤ) ∣ pI - 16 * x ^ 4 :=
  ⟨(D : ℤ) ^ 3 - 8 * x * D ^ 2 + 6 * x ^ 2 * D + 14 * x ^ 3, by unfold pI; ring⟩

theorem j_mod_D : (D : ℤ) ∣ jI + 16 * x ^ 5 :=
  ⟨(D : ℤ) ^ 4 - 10 * x * D ^ 3 + 24 * x ^ 2 * D ^ 2 - 16 * x ^ 3 * D + 16 * x ^ 4,
    by unfold jI; ring⟩

theorem not_three_dvd_pI : ¬ (3 : ℤ) ∣ pI := by
  intro h
  have h1 : (3 : ℤ) ∣ 16 * x ^ 4 := by
    have := (dvd_sub h (three_dvd_D.trans p_mod_D))
    simpa using this
  apply not_three_dvd_two_pow (4 + a * 4)
  rw [pow_add, pow_mul, ← x_cast]
  simpa using h1

theorem not_three_dvd_jI : ¬ (3 : ℤ) ∣ jI := by
  intro h
  have h1 : (3 : ℤ) ∣ 16 * x ^ 5 := by
    have := (dvd_sub (three_dvd_D.trans j_mod_D) h)
    simpa using this
  apply not_three_dvd_two_pow (4 + a * 5)
  rw [pow_add, pow_mul, ← x_cast]
  simpa using h1

theorem not_three_dvd_N : ¬ (3 : ℤ) ∣ N := by
  intro h
  apply not_three_dvd_two_pow d
  have := dvd_sub three_dvd_D h
  rw [N_cast] at this
  simpa using this

theorem xi_unit : padicValRat 3 xi = 0 := by
  have hNp : (-(N : ℤ) * pI) ≠ 0 :=
    mul_ne_zero (neg_ne_zero.mpr N_pos.ne') pI_neg.ne
  have hj : jI ≠ 0 := jI_pos.ne'
  rw [xi_eq, padicValRat.div (by exact_mod_cast hNp) (by exact_mod_cast hj),
    padicValRat.of_int, padicValRat.of_int]
  have h1 : ¬ ((3 : ℕ) : ℤ) ∣ (-(N : ℤ) * pI) := by
    intro h
    rcases (Int.prime_three.dvd_mul).mp (by simpa using h) with h' | h'
    · exact not_three_dvd_N (by simpa using h')
    · exact not_three_dvd_pI h'
  have h2 : ¬ ((3 : ℕ) : ℤ) ∣ jI := by simpa using not_three_dvd_jI
  rw [padicValInt.eq_zero_of_not_dvd h1, padicValInt.eq_zero_of_not_dvd h2]
  rfl

/-- With `x = s t`, `j - s (D - t) p` is divisible by `D`: the leading
terms `-16 x^5` and `s t 16 x^4` cancel. -/
theorem congruence_identity (Dz s t : ℤ) :
    Dz ∣ (Dz ^ 5 - 10 * (s * t) * Dz ^ 4 + 24 * (s * t) ^ 2 * Dz ^ 3 -
        16 * (s * t) ^ 3 * Dz ^ 2 + 16 * (s * t) ^ 4 * Dz - 16 * (s * t) ^ 5) -
      s * (Dz - t) * (Dz ^ 4 - 8 * (s * t) * Dz ^ 3 + 6 * (s * t) ^ 2 * Dz ^ 2 +
        14 * (s * t) ^ 3 * Dz + 16 * (s * t) ^ 4) :=
  ⟨Dz ^ 4 * (1 - s) + Dz ^ 3 * (8 * s ^ 2 * t - 9 * s * t) +
      Dz ^ 2 * (-6 * s ^ 3 * t ^ 2 + 16 * s ^ 2 * t ^ 2) +
      Dz * (-14 * s ^ 4 * t ^ 3 - 10 * s ^ 3 * t ^ 3) - 16 * s ^ 5 * t ^ 4 +
      30 * s ^ 4 * t ^ 4, by ring⟩

theorem congruence_dvd : (3 : ℤ) ^ d ∣ jI - 2 ^ g * N * pI := by
  have hx : (x : ℤ) = 2 ^ g * 2 ^ d := by rw [x_cast, a_eq, pow_add]
  have h := congruence_identity (D : ℤ) (2 ^ g) (2 ^ d)
  rw [← hx, ← N_cast] at h
  rw [← D_cast]
  unfold jI pI
  convert h using 1

theorem xi_congruence : ZeroModThreePow d ((2 : ℚ) ^ g * xi + 1) := by
  have hj : (jI : ℚ) ≠ 0 := by exact_mod_cast jI_pos.ne'
  have he : (2 : ℚ) ^ g * xi + 1 = ((jI - 2 ^ g * N * pI : ℤ) : ℚ) / (jI : ℚ) := by
    rw [xi_eq]
    field_simp
    push_cast
    ring
  rw [ZeroModThreePow, he]
  by_cases h0 : jI - 2 ^ g * N * pI = 0
  · left
    rw [h0]
    simp
  · right
    rw [padicValRat.div (by exact_mod_cast h0) hj, padicValRat.of_int, padicValRat.of_int,
      padicValInt.eq_zero_of_not_dvd (z := jI) (by simpa using not_three_dvd_jI), Nat.cast_zero,
      sub_zero]
    have := (padicValInt_dvd_iff (p := 3) d (jI - 2 ^ g * N * pI)).mp
      (by simpa using congruence_dvd)
    rcases this with h | h
    · exact absurd h h0
    · exact_mod_cast h

/-! ### Denominator -/

/-- The homogenized certificate `A p + B j = 512 D^8`. -/
theorem bezout_hom :
    ((-87042048) * (D : ℤ) ^ 4 + 282656768 * D ^ 3 * x - 180211712 * D ^ 2 * x ^ 2 +
          175693824 * D * x ^ 3 - 206225408 * x ^ 4) * pI +
        (87042560 * (D : ℤ) ^ 3 - 108567552 * D ^ 2 * x - 210978816 * D * x ^ 2 -
          206225408 * x ^ 3) * jI =
      2 ^ 9 * ((D : ℤ) ^ 8) := by
  unfold pI jI
  ring

theorem jI_odd : ¬ (2 : ℤ) ∣ jI := by
  intro h
  have h1 : (2 : ℤ) ∣ (D : ℤ) ^ 5 := by
    have h' : (2 : ℤ) ∣ jI - (D : ℤ) ^ 5 :=
      ⟨-5 * x * D ^ 4 + 12 * x ^ 2 * D ^ 3 - 8 * x ^ 3 * D ^ 2 + 8 * x ^ 4 * D - 8 * x ^ 5,
        by unfold jI; ring⟩
    simpa using dvd_sub h h'
  have h2 : (2 : ℤ) ∣ 3 ^ d := by
    rw [← D_cast]
    exact Int.prime_two.dvd_of_dvd_pow h1
  have := Int.prime_two.dvd_of_dvd_pow h2
  omega

theorem coprime_j_p : IsCoprime jI pI := by
  have h2 : IsCoprime jI (2 ^ 9) :=
    ((Int.prime_two.coprime_iff_not_dvd.mpr jI_odd).pow_left).symm
  have h3 : IsCoprime jI ((D : ℤ) ^ 8) := by
    rw [D_cast, ← pow_mul]
    exact ((Int.prime_three.coprime_iff_not_dvd.mpr not_three_dvd_jI).pow_left).symm
  obtain ⟨u, v, huv⟩ := h2.mul_right h3
  rw [← bezout_hom] at huv
  exact ⟨u + v * (87042560 * (D : ℤ) ^ 3 - 108567552 * D ^ 2 * x - 210978816 * D * x ^ 2 -
      206225408 * x ^ 3), v * ((-87042048) * (D : ℤ) ^ 4 + 282656768 * D ^ 3 * x -
      180211712 * D ^ 2 * x ^ 2 + 175693824 * D * x ^ 3 - 206225408 * x ^ 4),
    by rw [← huv]; ring⟩

theorem xi_den : 1 < xi.den := by
  rcases Nat.lt_or_ge 1 xi.den with h | h
  · exact h
  exfalso
  have h1 : xi.den = 1 := le_antisymm h xi.den_pos
  have he := Rat.coe_int_num_of_den_eq_one h1
  have hj : (jI : ℚ) ≠ 0 := by exact_mod_cast jI_pos.ne'
  have he' : (xi.num : ℚ) * jI = ((-(N : ℤ) * pI : ℤ) : ℚ) := by
    rw [he, xi_eq, div_mul_cancel₀ _ hj]
  have hz : xi.num * jI = -(N : ℤ) * pI := by exact_mod_cast he'
  have hdvd : jI ∣ N * pI := ⟨-xi.num, by linarith⟩
  have := Int.le_of_dvd N_pos (coprime_j_p.dvd_of_dvd_mul_right hdvd)
  linarith [N_lt_jI]

theorem claim : statement :=
  ⟨floor_a, q_lower, q_upper, contact, coprime_rat, aeval_P_neg, aeval_Q_pos, xi_pos,
    xi_unit, xi_congruence, xi_den⟩

end Collatz.L760
