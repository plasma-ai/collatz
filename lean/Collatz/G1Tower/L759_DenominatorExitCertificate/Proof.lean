/-
Collatz/G1Tower/L759_DenominatorExitCertificate/Proof.lean -- proof of
claim L759.

Wiki claim: wiki/theory/g1_tower/L759_denominator_exit_certificate (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The 6-free part: `part6_mul`, `part6_dvd_natAbs`, the coprimality of
  `part6 n` to 2 and 3, `dvd_part6` (a divisor coprime to 6 divides the
  6-free part) and `part6_smooth_mul` (2-3-smooth factors are invisible).
* Integral evaluation: `hom E R K = ∑_{i ≤ K} R_i x^i D^(K-i)` is the
  integer `D^K R(q)` for `K ≥ deg R` (`hom_cast`); `J` is `hom E Q h`,
  so `J = D^h Q(q)` (`J_cast`) and `J ≠ 0` (`J_ne_zero`).
* Cancellation (section 1 of the prose proof, its prime-by-prime
  valuation count carried out at once by divisibility of 6-free parts):
  with `K = h + deg P`, `A = D^K P(q)` and `B = D^K Q(q) = D^(K-h) J`,
  `xi * (D B) = -(N A)`, so `D B = den(xi) t` with `t ∣ N A`
  (`den_mul_dvd`). The evaluated certificate `U(q)P(q) + V(q)Q(q) = m q^s`,
  cleared of denominators (`bezout_int`), shows that every common divisor
  of `A` and `J` coprime to 6 divides `m_[6]` (inequality (1)). Hence
  `J_[6] = den_[6](xi) t_[6]` with
  `t_[6] ∣ gcd(J_[6], N) m_[6]` (`main_dvd`), which gives both lower
  bounds (`denominator_bound`).
* Exit: a bound exceeding `|b|` exceeds every `den_[6](y) ≤ den(y) ≤ |b|`
  (`eventual_exit`).
-/
import Collatz.G1Tower.L759_DenominatorExitCertificate.Statement

namespace Collatz.L759

open Polynomial

/-! ### The 6-free part -/

theorem part6_mul (a b : ℤ) : part6 (a * b) = part6 a * part6 b := by
  simp only [part6, Int.natAbs_mul, Nat.ordCompl_mul]

theorem part6_neg (n : ℤ) : part6 (-n) = part6 n := by
  simp only [part6, Int.natAbs_neg]

theorem part6_dvd_natAbs (n : ℤ) : part6 n ∣ n.natAbs :=
  (Nat.ordCompl_dvd _ 3).trans (Nat.ordCompl_dvd _ 2)

theorem part6_pos {n : ℤ} (hn : n ≠ 0) : 0 < part6 n :=
  Nat.ordCompl_pos 3 (Nat.ordCompl_pos 2 (Int.natAbs_ne_zero.mpr hn)).ne'

theorem part6_le_natAbs {n : ℤ} (hn : n ≠ 0) : part6 n ≤ n.natAbs :=
  Nat.le_of_dvd (Int.natAbs_pos.mpr hn) (part6_dvd_natAbs n)

theorem coprime_two_part6 {n : ℤ} (hn : n ≠ 0) : Nat.Coprime 2 (part6 n) :=
  (Nat.coprime_ordCompl Nat.prime_two (Int.natAbs_ne_zero.mpr hn)).coprime_dvd_right
    (Nat.ordCompl_dvd _ 3)

theorem coprime_three_part6 {n : ℤ} (hn : n ≠ 0) : Nat.Coprime 3 (part6 n) :=
  Nat.coprime_ordCompl Nat.prime_three (Nat.ordCompl_pos 2 (Int.natAbs_ne_zero.mpr hn)).ne'

/-- A divisor of `|n|` coprime to 2 and 3 divides `n_[6]`. -/
theorem dvd_part6 {g : ℕ} {n : ℤ} (h2 : Nat.Coprime g 2) (h3 : Nat.Coprime g 3)
    (hg : g ∣ n.natAbs) : g ∣ part6 n := by
  have hg2 : g ∣ ordCompl[2] n.natAbs := by
    have h := Nat.ordProj_mul_ordCompl_eq_self n.natAbs 2
    rw [← h] at hg
    exact (Nat.Coprime.pow_right _ h2).dvd_of_dvd_mul_left hg
  have h := Nat.ordProj_mul_ordCompl_eq_self (ordCompl[2] n.natAbs) 3
  rw [← h] at hg2
  exact (Nat.Coprime.pow_right _ h3).dvd_of_dvd_mul_left hg2

theorem part6_dvd_of_dvd {a b : ℤ} (h : a ∣ b) : part6 a ∣ part6 b := by
  obtain ⟨c, rfl⟩ := h
  rw [part6_mul]
  exact dvd_mul_right _ _

/-- 2-3-smooth factors do not change the 6-free part. -/
theorem part6_smooth_mul (i j : ℕ) (n : ℤ) : part6 (2 ^ i * 3 ^ j * n) = part6 n := by
  have hs : part6 (2 ^ i * 3 ^ j) = 1 := by
    have hne : (2 : ℤ) ^ i * 3 ^ j ≠ 0 := by positivity
    have hdvd : part6 (2 ^ i * 3 ^ j) ∣ 2 ^ i * 3 ^ j := by
      have := part6_dvd_natAbs ((2 : ℤ) ^ i * 3 ^ j)
      simpa [Int.natAbs_mul, Int.natAbs_pow] using this
    have hcop : Nat.Coprime (part6 (2 ^ i * 3 ^ j)) (2 ^ i * 3 ^ j) :=
      Nat.Coprime.mul_right ((coprime_two_part6 hne).symm.pow_right _)
        ((coprime_three_part6 hne).symm.pow_right _)
    exact Nat.Coprime.eq_one_of_dvd hcop hdvd
  rw [part6_mul, hs, one_mul]

/-! ### Integral evaluation -/

/-- `D^K R(q)` as the integer `∑_{i ≤ K} R_i x^i D^(K-i)`. -/
noncomputable def hom (E : CertData) (R : ℤ[X]) (K : ℕ) : ℤ :=
  ∑ i ∈ Finset.range (K + 1), R.coeff i * (E.x : ℤ) ^ i * (E.D : ℤ) ^ (K - i)

theorem D_pos (E : CertData) : 0 < E.D := by
  unfold CertData.D; positivity

theorem q_mul_D (E : CertData) : E.q * E.D = E.x := by
  have hD : (E.D : ℚ) ≠ 0 := by exact_mod_cast (D_pos E).ne'
  unfold CertData.q; field_simp

theorem hom_cast (E : CertData) (R : ℤ[X]) {K : ℕ} (hK : R.natDegree ≤ K) :
    (hom E R K : ℚ) = (E.D : ℚ) ^ K * aeval E.q R := by
  have hD : (E.D : ℚ) ≠ 0 := by exact_mod_cast (D_pos E).ne'
  rw [aeval_eq_sum_range' (Nat.lt_succ_of_le hK), Finset.mul_sum, hom]
  push_cast
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ K := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
  have hsplit : (E.D : ℚ) ^ K = (E.D : ℚ) ^ (K - i) * (E.D : ℚ) ^ i := by
    rw [← pow_add, Nat.sub_add_cancel hi']
  rw [zsmul_eq_mul, hsplit, CertData.q, div_pow]
  field_simp

/-- `J = D^h Q(q)` in `ℚ`. -/
theorem J_cast (E : CertData) : (E.J : ℚ) = (E.D : ℚ) ^ E.h * aeval E.q E.Q :=
  hom_cast E E.Q le_rfl

theorem J_ne_zero (E : CertData) (hQ : aeval E.q E.Q ≠ 0) : E.J ≠ 0 := by
  have hD : (E.D : ℚ) ≠ 0 := by exact_mod_cast (D_pos E).ne'
  have hJ := J_cast E
  intro h0
  rw [h0, Int.cast_zero] at hJ
  exact hQ ((mul_eq_zero.mp hJ.symm).resolve_left (pow_ne_zero _ hD))

theorem N_pos (E : CertData) (hd : 1 ≤ E.d) : 0 < E.N := by
  unfold CertData.N CertData.D
  have := Nat.pow_lt_pow_left (show 2 < 3 by norm_num) (show E.d ≠ 0 by omega)
  omega

/-! ### Cancellation -/

/-- If `r B = A` with integers `A, B`, then `B = den(r) t` with `t ∣ A`. -/
theorem den_mul_dvd {r : ℚ} {A B : ℤ} (h : r * B = A) :
    ∃ t : ℤ, B = r.den * t ∧ t ∣ A := by
  have hden : (r.den : ℚ) ≠ 0 := by exact_mod_cast r.den_nz
  have hnum : r.num * B = A * r.den := by
    have h' := h
    rw [← Rat.num_div_den r] at h'
    field_simp at h'
    rw [mul_comm A]
    exact_mod_cast h'
  have hdvd : (r.den : ℤ) ∣ B := by
    refine Int.dvd_of_dvd_mul_right_of_gcd_one (b := r.num) ⟨A, ?_⟩ ?_
    · rw [hnum]; ring
    · rw [Int.gcd_comm]
      exact r.reduced
  obtain ⟨t, rfl⟩ := hdvd
  refine ⟨t, rfl, r.num, ?_⟩
  have hd : (r.den : ℤ) ≠ 0 := by exact_mod_cast r.den_nz
  apply mul_left_cancel₀ hd
  linear_combination -hnum

/-- The evaluated certificate `U(q)P(q) + V(q)Q(q) = m q^s`, cleared of
denominators. -/
theorem bezout_int (E : CertData) (hB : E.U * E.P + E.V * E.Q = C E.m * X ^ E.s) {K : ℕ}
    (hP : E.P.natDegree ≤ K) (hQ : E.Q.natDegree ≤ K) :
    hom E E.U E.U.natDegree * hom E E.P K * (E.D : ℤ) ^ (E.V.natDegree + E.s) +
        hom E E.V E.V.natDegree * hom E E.Q K * (E.D : ℤ) ^ (E.U.natDegree + E.s) =
      E.m * (E.x : ℤ) ^ E.s * (E.D : ℤ) ^ (E.U.natDegree + E.V.natDegree + K) := by
  have hev := congrArg (aeval E.q) hB
  simp only [map_add, map_mul, aeval_X, map_pow] at hev
  have hC : aeval E.q (C E.m) = (E.m : ℚ) := by simp
  rw [hC] at hev
  have hx := q_mul_D E
  have h : ((hom E E.U E.U.natDegree * hom E E.P K * (E.D : ℤ) ^ (E.V.natDegree + E.s) +
        hom E E.V E.V.natDegree * hom E E.Q K * (E.D : ℤ) ^ (E.U.natDegree + E.s) : ℤ) : ℚ) =
      ((E.m * (E.x : ℤ) ^ E.s * (E.D : ℤ) ^ (E.U.natDegree + E.V.natDegree + K) : ℤ) : ℚ) := by
    push_cast
    rw [hom_cast E E.U le_rfl, hom_cast E E.P hP, hom_cast E E.V le_rfl, hom_cast E E.Q hQ, ← hx]
    linear_combination (E.D : ℚ) ^ (E.U.natDegree + E.V.natDegree + K + E.s) * hev
  exact_mod_cast h

/-- The core divisibility `J_[6] ∣ den_[6](xi) · m_[6] · gcd(J_[6], N)`. -/
theorem main_dvd (E : CertData) (hE : E.Admissible) :
    part6 E.J ∣ part6 (E.xi.den : ℤ) * (part6 E.m * Nat.gcd (part6 E.J) E.N) := by
  obtain ⟨_hd, _ha, hQ, _hm, hB⟩ := hE
  have hD : (E.D : ℚ) ≠ 0 := by exact_mod_cast (D_pos E).ne'
  have hPK : E.P.natDegree ≤ E.h + E.P.natDegree := Nat.le_add_left _ _
  have hQK : E.Q.natDegree ≤ E.h + E.P.natDegree := Nat.le_add_right _ _
  have hA := hom_cast E E.P hPK
  have hBq := hom_cast E E.Q hQK
  have hJ := J_cast E
  have hJ0 : E.J ≠ 0 := J_ne_zero E hQ
  -- `B = D^(deg P) J`
  have hBJ : hom E E.Q (E.h + E.P.natDegree) = (E.D : ℤ) ^ E.P.natDegree * E.J := by
    have h : (hom E E.Q (E.h + E.P.natDegree) : ℚ) = (((E.D : ℤ) ^ E.P.natDegree * E.J : ℤ) : ℚ) := by
      push_cast
      rw [hBq, hJ, pow_add]
      ring
    exact_mod_cast h
  -- `xi · (D B) = -(N A)`
  have hxi : E.xi * (((E.D : ℤ) * hom E E.Q (E.h + E.P.natDegree) : ℤ) : ℚ) =
      ((-((E.N : ℤ) * hom E E.P (E.h + E.P.natDegree)) : ℤ) : ℚ) := by
    push_cast
    rw [CertData.xi, hBq, hA]
    field_simp
  obtain ⟨t, hDB, ht⟩ := den_mul_dvd hxi
  -- `J_[6] = den_[6](xi) t_[6]`
  have hJ6 : part6 E.J = part6 (E.xi.den : ℤ) * part6 t := by
    have h1 : (E.D : ℤ) * hom E E.Q (E.h + E.P.natDegree) =
        2 ^ 0 * 3 ^ (E.d * (1 + E.P.natDegree)) * E.J := by
      rw [hBJ, CertData.D, pow_mul]
      push_cast
      ring
    rw [← part6_mul, ← hDB, h1, part6_smooth_mul]
  -- every common divisor of `A` and `J` coprime to 6 divides `m_[6]`
  have hg : Nat.gcd (part6 (hom E E.P (E.h + E.P.natDegree))) (part6 E.J) ∣ part6 E.m := by
    set g := Nat.gcd (part6 (hom E E.P (E.h + E.P.natDegree))) (part6 E.J)
    have hg2 : Nat.Coprime g 2 :=
      Nat.Coprime.coprime_dvd_left (Nat.gcd_dvd_right _ _) (coprime_two_part6 hJ0).symm
    have hg3 : Nat.Coprime g 3 :=
      Nat.Coprime.coprime_dvd_left (Nat.gcd_dvd_right _ _) (coprime_three_part6 hJ0).symm
    have hgA : (g : ℤ) ∣ hom E E.P (E.h + E.P.natDegree) :=
      Int.ofNat_dvd_left.mpr ((Nat.gcd_dvd_left _ _).trans (part6_dvd_natAbs _))
    have hgJ : (g : ℤ) ∣ E.J :=
      Int.ofNat_dvd_left.mpr ((Nat.gcd_dvd_right _ _).trans (part6_dvd_natAbs _))
    have hgB : (g : ℤ) ∣ hom E E.Q (E.h + E.P.natDegree) := by
      rw [hBJ]; exact dvd_mul_of_dvd_right hgJ _
    have hgm : (g : ℤ) ∣ 2 ^ (E.a * E.s) *
        3 ^ (E.d * (E.U.natDegree + E.V.natDegree + (E.h + E.P.natDegree))) * E.m := by
      have h := bezout_int E hB hPK hQK
      have h' : E.m * (E.x : ℤ) ^ E.s * (E.D : ℤ) ^ (E.U.natDegree + E.V.natDegree +
          (E.h + E.P.natDegree)) = 2 ^ (E.a * E.s) *
          3 ^ (E.d * (E.U.natDegree + E.V.natDegree + (E.h + E.P.natDegree))) * E.m := by
        rw [CertData.x, CertData.D, pow_mul, pow_mul]
        push_cast
        ring
      rw [← h', ← h]
      exact dvd_add (dvd_mul_of_dvd_left (dvd_mul_of_dvd_right hgA _) _)
        (dvd_mul_of_dvd_left (dvd_mul_of_dvd_right hgB _) _)
    have := dvd_part6 hg2 hg3 (Int.ofNat_dvd_left.mp hgm)
    rwa [part6_smooth_mul] at this
  -- `t_[6] ∣ gcd(J_[6], N) m_[6]`
  have ht6 : part6 t ∣ Nat.gcd (part6 E.J) E.N * part6 E.m := by
    have h1 : part6 t ∣ part6 (E.N : ℤ) * part6 (hom E E.P (E.h + E.P.natDegree)) := by
      have := part6_dvd_of_dvd ht
      rwa [part6_neg, part6_mul] at this
    have htJ : part6 t ∣ part6 E.J := by
      rw [hJ6]; exact dvd_mul_left _ _
    obtain ⟨k₁, k₂, hk₁, hk₂, hk⟩ := Nat.dvd_mul.mp h1
    have hkt₁ : k₁ ∣ part6 t := by rw [← hk]; exact dvd_mul_right _ _
    have hkt₂ : k₂ ∣ part6 t := by rw [← hk]; exact dvd_mul_left _ _
    rw [← hk]
    refine Nat.mul_dvd_mul (Nat.dvd_gcd (hkt₁.trans htJ) ?_) ?_
    · exact hk₁.trans (by simpa using part6_dvd_natAbs (E.N : ℤ))
    · exact (Nat.dvd_gcd hk₂ (hkt₂.trans htJ)).trans hg
  calc part6 E.J = part6 (E.xi.den : ℤ) * part6 t := hJ6
    _ ∣ part6 (E.xi.den : ℤ) * (Nat.gcd (part6 E.J) E.N * part6 E.m) :=
      Nat.mul_dvd_mul_left _ ht6
    _ = part6 (E.xi.den : ℤ) * (part6 E.m * Nat.gcd (part6 E.J) E.N) := by ring

/-! ### The two lower bounds and the exit -/

theorem denominator_bound : denominatorBound := by
  intro E hE
  have hJ0 : E.J ≠ 0 := J_ne_zero E hE.2.2.1
  have hJ6 : 0 < part6 E.J := part6_pos hJ0
  have hm6 : 0 < part6 E.m := part6_pos hE.2.2.2.1
  have hden6 : 0 < part6 (E.xi.den : ℤ) := part6_pos (by exact_mod_cast E.xi.den_nz)
  have hg : 0 < Nat.gcd (part6 E.J) E.N := Nat.gcd_pos_of_pos_left _ hJ6
  have hgN : Nat.gcd (part6 E.J) E.N ≤ E.N := Nat.gcd_le_right _ (N_pos E hE.1)
  have hle : part6 E.J ≤ part6 (E.xi.den : ℤ) * (part6 E.m * Nat.gcd (part6 E.J) E.N) :=
    Nat.le_of_dvd (by positivity) (main_dvd E hE)
  have hb : E.bound ≤ (part6 E.xi.den : ℚ) := by
    unfold CertData.bound
    rw [div_le_iff₀ (by positivity)]
    exact_mod_cast hle
  refine ⟨J_cast E, hJ0, hb, le_trans ?_ hb⟩
  unfold CertData.weakBound CertData.bound
  apply div_le_div_of_nonneg_left (by positivity) (by positivity)
  exact mul_le_mul_of_nonneg_left (by exact_mod_cast hgN) (by positivity)

theorem eventual_exit : eventualExit := by
  intro E hE hlim b hb
  obtain ⟨K, hK⟩ :=
    Filter.eventually_atTop.mp (Filter.tendsto_atTop.mp hlim ((b.natAbs : ℚ) + 1))
  refine ⟨K, fun k hk y hy hxy => ?_⟩
  have h1 := hK k hk
  have h2 := (denominator_bound (E k) (hE k)).2.2.1
  rw [hxy] at h2
  have h3 : part6 (y.den : ℤ) ≤ b.natAbs := by
    have h4 := part6_le_natAbs (n := (y.den : ℤ)) (by exact_mod_cast y.den_nz)
    have hy' : y.den ∣ b.natAbs := Int.ofNat_dvd_left.mp hy
    exact h4.trans (by simpa using Nat.le_of_dvd (Int.natAbs_pos.mpr hb) hy')
  have h5 : (part6 (y.den : ℤ) : ℚ) ≤ b.natAbs := by exact_mod_cast h3
  linarith

theorem claim : statement :=
  ⟨denominator_bound, eventual_exit⟩

end Collatz.L759
