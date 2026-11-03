/-
Collatz/G1Tower/L942_BinaryHankelWeighting/Proof.lean -- proof of claim
L942.

Wiki claim: wiki/theory/g1_tower/L942_binary_hankel_weighting (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Block structure: with `T = alpha z^h`, `Q = R_3(T)` and
  `P = A_h R_1(T) + z R_2(T)` for fixed polynomials `R_1, R_2, R_3`
  in `Y` (`Qpoly_eq`, `Ppoly_eq`); the block coefficient formula
  `coeff_block` gives every coefficient of `P` and `Q`
  (`coeff_Ppoly`, `coeff_Qpoly`), hence `Q(0) = 1`, the degrees
  `15h` and `15h - 1`, and the height `9 alpha^15`.
* The Taylor coefficients (`coeffC_eq`): the three geometric series of
  `F = A_h/(1-T) + z[T^6/(1-T^7) + T^8/(1-T^9)]` satisfy
  `(1 - T) F_A = A_h`, `(1 - T^7) F_7 = z T^6`, `(1 - T^9) F_9 = z T^8`
  (`geo_ps`, `Fa_eq`, `Fk_eq`), so `Q F = P` (`toPS_Q_mul`) with the
  explicit coefficients `fZ` of display (4). The binary transitions and
  the ratio `3` at `62h + 1` are read off `fZ` (`fZ_step`, `fZ_62`).
* Coprimality (`isCoprime_PQ`): at a common complex root, `Q = 0` puts
  `T` at a seventh or ninth root of unity; the surviving term of `P`
  is nonzero off `T = 1`, and at `T = 1` the identity
  `(1 - 2z) A_h = 1 - z - T` (`Asum_identity`) forces `z = -47/32`,
  contradicting `|z|^h = 1/alpha < 1`.
* The state matrix: the remainders `Y^J mod chi_0` are the kernel-decided
  lists `bL` (`bb_bounds`, `bb_25`); the coefficients obey the `chi_h`
  recurrence (`block_rec`, `f_rec`), so `remainder_eval` gives the Krylov
  identity `K Uexp = K_N` (`column_eval`, `K_mul_Uexp`). A Hankel null
  vector propagates by the recurrence to a polynomial `V` with
  `V P = W Q`, and coprimality kills it (`hankel_ker`, `hankel_det`),
  so `U = Uexp` (`stateU_eq`).
* The norms: each weighted entry is `b_i 2^(N-(J-i))` with `|b_i| <= 1`
  (`entry_bound`), at most `15` per column, giving
  `||W U W^(-1)||_F^2 <= 225 h 4^N <= 9^N` (`hankel_facts`); the entry
  `-alpha^25` in column `14h - u - 2`, row `h - 1` gives the unweighted
  failure (`unweighted_failure`).
* The contact lattice: `Q H_M - P = 0 mod z^M` (`QH_dvd`); a contact row
  of degree at most `L` with `L + s < M` satisfies `P B_1 = Q B_0`, so it
  is `g (P, Q)` with `deg g <= L - s` (`exists_g`); integrality of `g`
  follows from `Q(0) = 1` (`int_quot`). This gives the span, the
  saturated basis, the dimension, the comparison (`comparison`, with
  `PQ_bounds` for `1 < P(q)/Q(q) < 2`), and the adjoined rows through
  Gauss's lemma for the primitive `Dz - x` (`adjoin`); `lattice_facts`
  assembles them.
* The coupled-scale family (`family`) and the windows (`windows1`,
  `windows2`) follow the L941 calibration: `Mfam_spec`, the `o`
  hypotheses for `Delta` and `log_2 H`, and `qfam_bounds`.
-/
import Collatz.G1Tower.L942_BinaryHankelWeighting.Statement

open Polynomial Filter Asymptotics

namespace Collatz.L942

noncomputable section

/-! ## The fixed polynomials in `Y` -/

def g7 : ℤ[X] := Gsum 7 X
def g9 : ℤ[X] := Gsum 9 X
def R1 : ℤ[X] := g7 * g9
def R2 : ℤ[X] := X ^ 6 * g9 + X ^ 8 * g7
def R3 : ℤ[X] := g7 * (1 - X ^ 9)

def r1 (k : ℕ) : ℤ := [1, 2, 3, 4, 5, 6, 7, 7, 7, 6, 5, 4, 3, 2, 1].getD k 0
def r2 (k : ℕ) : ℤ := [0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2].getD k 0
def r3 (k : ℕ) : ℤ := [1, 1, 1, 1, 1, 1, 1, 0, 0, -1, -1, -1, -1, -1, -1, -1].getD k 0

lemma coeff_listSum (a : ℕ → ℤ) (n m : ℕ) (ha : ∀ k, n ≤ k → a k = 0) :
    (∑ k ∈ Finset.range n, C (a k) * X ^ k).coeff m = a m := by
  simp only [finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  split_ifs with hm
  · rfl
  · rw [ha m (by simpa using hm)]

lemma R1_eq : R1 = ∑ k ∈ Finset.range 15, C (r1 k) * X ^ k := by
  simp [R1, g7, g9, Gsum, Finset.sum_range_succ, r1]
  ring

lemma R2_eq : R2 = ∑ k ∈ Finset.range 15, C (r2 k) * X ^ k := by
  simp [R2, g7, g9, Gsum, Finset.sum_range_succ, r2]
  ring

lemma R3_eq : R3 = ∑ k ∈ Finset.range 16, C (r3 k) * X ^ k := by
  simp [R3, g7, Gsum, Finset.sum_range_succ, r3]
  ring

lemma r1_eq_zero (k : ℕ) (hk : 15 ≤ k) : r1 k = 0 := by
  unfold r1; rw [List.getD_eq_default]; simpa using hk
lemma r2_eq_zero (k : ℕ) (hk : 15 ≤ k) : r2 k = 0 := by
  unfold r2; rw [List.getD_eq_default]; simpa using hk
lemma r3_eq_zero (k : ℕ) (hk : 16 ≤ k) : r3 k = 0 := by
  unfold r3; rw [List.getD_eq_default]; simpa using hk

lemma coeff_R1 (k : ℕ) : R1.coeff k = r1 k := by
  rw [R1_eq]; exact coeff_listSum r1 15 k r1_eq_zero
lemma coeff_R2 (k : ℕ) : R2.coeff k = r2 k := by
  rw [R2_eq]; exact coeff_listSum r2 15 k r2_eq_zero
lemma coeff_R3 (k : ℕ) : R3.coeff k = r3 k := by
  rw [R3_eq]; exact coeff_listSum r3 16 k r3_eq_zero

lemma r_bounds : ∀ k < 16, |r1 k| ≤ 7 ∧ 0 ≤ r1 k ∧ |r2 k| ≤ 2 ∧ 0 ≤ r2 k ∧ |r3 k| ≤ 1 := by
  decide

/-! ## Block coefficients -/

lemma divmod (h q r : ℕ) (hr : r < h) : (h * q + r) / h = q ∧ (h * q + r) % h = r := by
  have hh : 0 < h := by omega
  constructor
  · rw [Nat.add_comm, Nat.add_mul_div_left _ _ hh, Nat.div_eq_of_lt hr, zero_add]
  · rw [Nat.add_comm, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hr]

lemma Tpoly_pow (h m : ℕ) : Tpoly h ^ m = C ((alpha h : ℤ) ^ m) * X ^ (h * m) := by
  rw [Tpoly, mul_pow, ← C_pow, ← pow_mul]

lemma aeval_Gsum (j : ℕ) (T : ℤ[X]) : aeval T (Gsum j X) = Gsum j T := by
  simp [Gsum, map_sum]

lemma Qpoly_eq (h : ℕ) : Qpoly h = aeval (Tpoly h) R3 := by
  simp [Qpoly, R3, g7, aeval_Gsum]

lemma Ppoly_eq (h : ℕ) : Ppoly h = Apoly h * aeval (Tpoly h) R1 + X * aeval (Tpoly h) R2 := by
  simp [Ppoly, R1, R2, g7, g9, aeval_Gsum]
  ring

/-- The block coefficient formula `(p r(T))_n = p_(n mod h) r_(n / h) alpha^(n/h)`
for `deg p < h`. -/
lemma coeff_block (h : ℕ) (hh : 0 < h) (p r : ℤ[X]) (hp : ∀ i, h ≤ i → p.coeff i = 0) (n : ℕ) :
    (p * aeval (Tpoly h) r).coeff n =
      p.coeff (n % h) * r.coeff (n / h) * (alpha h : ℤ) ^ (n / h) := by
  rw [aeval_eq_sum_range, Finset.mul_sum, finsetSum_coeff]
  have hterm : ∀ m, (p * (r.coeff m • Tpoly h ^ m)).coeff n =
      r.coeff m * (alpha h : ℤ) ^ m * (if h * m ≤ n then p.coeff (n - h * m) else 0) := by
    intro m
    rw [Tpoly_pow, smul_eq_C_mul, show p * (C (r.coeff m) * (C ((alpha h : ℤ) ^ m) * X ^ (h * m)))
        = C (r.coeff m * (alpha h : ℤ) ^ m) * (X ^ (h * m) * p) by rw [C_mul]; ring,
      coeff_C_mul, coeff_X_pow_mul']
  simp only [hterm]
  obtain ⟨q, r', hr', rfl⟩ : ∃ q r', r' < h ∧ n = h * q + r' :=
    ⟨n / h, n % h, Nat.mod_lt _ hh, (Nat.div_add_mod n h).symm⟩
  obtain ⟨hq1, hq2⟩ := divmod h q r' hr'
  rw [hq1, hq2]
  by_cases hq : q ∈ Finset.range (r.natDegree + 1)
  · rw [Finset.sum_eq_single q]
    · rw [ite_eq_left_of_eq_true _ _ (eq_true (show h * q ≤ h * q + r' by omega)), show h * q + r' - h * q = r' by omega]; ring
    · intro m _ hmq
      split_ifs with hm
      · rw [hp _ ?_, mul_zero]
        rcases Nat.lt_or_gt_of_ne hmq with hlt | hgt
        · have : h * (m + 1) ≤ h * q := Nat.mul_le_mul_left h hlt
          rw [Nat.mul_succ] at this; omega
        · have : h * (q + 1) ≤ h * m := Nat.mul_le_mul_left h hgt
          rw [Nat.mul_succ] at this; omega
      · rw [mul_zero]
    · intro hq'; exact absurd hq hq'
  · have : r.coeff q = 0 := by
      apply coeff_eq_zero_of_natDegree_lt; simp at hq; omega
    rw [this, mul_zero, zero_mul]
    apply Finset.sum_eq_zero
    intro m hm
    split_ifs with hm'
    · rw [hp _ ?_, mul_zero]
      have hmq : m < q := by simp at hm hq; omega
      have : h * (m + 1) ≤ h * q := Nat.mul_le_mul_left h hmq
      rw [Nat.mul_succ] at this; omega
    · rw [mul_zero]

/-! ## Coefficients, degrees and heights of `P` and `Q` -/

/-- The coefficients of `A_h`. -/
def aco (h i : ℕ) : ℤ := if i = 0 then 1 else if i = 1 then 1 else if i < h then 2 ^ (i - 1) else 0

lemma coeff_Apoly (h i : ℕ) : (Apoly h).coeff i = aco h i := by
  unfold Apoly aco
  rw [coeff_add, coeff_add, finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  rw [coeff_one, coeff_X]
  simp only [Finset.mem_Ico]
  rcases Nat.lt_or_ge i 2 with hi | hi
  · interval_cases i <;> simp
  · have h0 : i ≠ 0 := by omega
    have h1 : i ≠ 1 := by omega
    have h1' : (1 : ℕ) ≠ i := by omega
    by_cases hih : i < h
    · simp [h0, h1, h1', hi, hih]
    · simp [h0, h1, h1', hih]

lemma aco_zero_of_le (h i : ℕ) (h2 : 2 ≤ h) (hi : h ≤ i) : aco h i = 0 := by
  unfold aco; rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right (by omega)]

lemma aco_bounds (h i : ℕ) (h2 : 2 ≤ h) : 0 ≤ aco h i ∧ aco h i ≤ (alpha h : ℤ) := by
  unfold aco alpha
  push_cast
  split_ifs with h0 h1 h3
  · exact ⟨by norm_num, one_le_pow₀ (by norm_num)⟩
  · exact ⟨by norm_num, one_le_pow₀ (by norm_num)⟩
  · exact ⟨by positivity, pow_le_pow_right₀ (by norm_num) (by omega)⟩
  · exact ⟨le_refl _, by positivity⟩

lemma coeff_Qpoly (h n : ℕ) (hh : 0 < h) :
    (Qpoly h).coeff n = (if n % h = 0 then 1 else 0) * r3 (n / h) * (alpha h : ℤ) ^ (n / h) := by
  rw [Qpoly_eq, ← one_mul (aeval (Tpoly h) R3), coeff_block h hh 1 R3 ?_ n, coeff_R3, coeff_one]
  intro i hi; rw [coeff_one, ite_eq_right (by omega)]

lemma coeff_Ppoly (h n : ℕ) (h2 : 2 ≤ h) :
    (Ppoly h).coeff n = aco h (n % h) * r1 (n / h) * (alpha h : ℤ) ^ (n / h) +
      (if n % h = 1 then 1 else 0) * r2 (n / h) * (alpha h : ℤ) ^ (n / h) := by
  rw [Ppoly_eq, coeff_add, coeff_block h (by omega) _ R1 ?_ n, coeff_block h (by omega) X R2 ?_ n,
    coeff_Apoly h _, coeff_R1, coeff_R2, coeff_X]
  · simp only [eq_comm (a := 1)]
  · intro i hi; rw [coeff_X, ite_eq_right (by omega)]
  · intro i hi; rw [coeff_Apoly h i, aco_zero_of_le h i h2 hi]

lemma alpha_pos (h : ℕ) : 0 < alpha h := by unfold alpha; positivity

lemma alpha_ge (h : ℕ) (h3 : 3 ≤ h) : 4 ≤ alpha h := by
  unfold alpha
  calc 4 = 2 ^ 2 := by norm_num
    _ ≤ 2 ^ (h - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)

lemma Qpoly_eval_zero (h : ℕ) (hh : 0 < h) : (Qpoly h).eval 0 = 1 := by
  rw [← coeff_zero_eq_eval_zero, coeff_Qpoly h 0 hh]
  simp [r3]

lemma natDegree_Qpoly (h : ℕ) (hh : 0 < h) : (Qpoly h).natDegree = 15 * h := by
  apply natDegree_eq_of_le_of_coeff_ne_zero
  · rw [natDegree_le_iff_coeff_eq_zero]
    intro N hN
    rw [coeff_Qpoly h N hh]
    have hN' : 15 * h < N := by exact_mod_cast hN
    obtain ⟨q, r, hr, rfl⟩ : ∃ q r, r < h ∧ N = h * q + r :=
      ⟨N / h, N % h, Nat.mod_lt _ hh, (Nat.div_add_mod N h).symm⟩
    obtain ⟨hq1, hq2⟩ := divmod h q r hr
    rw [hq1, hq2]
    by_cases hq : 16 ≤ q
    · rw [r3_eq_zero q hq]; ring
    · have hq15 : 15 ≤ q := by
        by_contra hc
        have : h * q + r < h * 15 := by
          have : h * (q + 1) ≤ h * 15 := Nat.mul_le_mul_left h (by omega)
          rw [Nat.mul_succ] at this; omega
        omega
      have hq' : q = 15 := by omega
      subst hq'
      rw [ite_eq_right (by omega)]; ring
  · rw [coeff_Qpoly h _ hh, show 15 * h = h * 15 + 0 by ring, (divmod h 15 0 hh).1,
      (divmod h 15 0 hh).2]
    have := alpha_pos h
    simp [r3]
    positivity

lemma natDegree_Ppoly (h : ℕ) (h3 : 3 ≤ h) : (Ppoly h).natDegree = 15 * h - 1 := by
  apply natDegree_eq_of_le_of_coeff_ne_zero
  · rw [natDegree_le_iff_coeff_eq_zero]
    intro N hN
    rw [coeff_Ppoly h N (by omega)]
    have hN' : 15 * h - 1 < N := by exact_mod_cast hN
    obtain ⟨q, r, hr, rfl⟩ : ∃ q r, r < h ∧ N = h * q + r :=
      ⟨N / h, N % h, Nat.mod_lt _ (by omega), (Nat.div_add_mod N h).symm⟩
    obtain ⟨hq1, hq2⟩ := divmod h q r hr
    rw [hq1, hq2]
    have hq15 : 15 ≤ q := by
      by_contra hc
      have : h * (q + 1) ≤ h * 15 := Nat.mul_le_mul_left h (by omega)
      rw [Nat.mul_succ] at this; omega
    rw [r1_eq_zero q hq15, r2_eq_zero q hq15]; ring
  · have hd : 15 * h - 1 = h * 14 + (h - 1) := by
      obtain ⟨k, rfl⟩ : ∃ k, h = k + 3 := ⟨h - 3, by omega⟩
      ring_nf; omega
    rw [coeff_Ppoly h _ (by omega), hd, (divmod h 14 (h - 1) (by omega)).1,
      (divmod h 14 (h - 1) (by omega)).2]
    have := alpha_pos h
    unfold aco
    rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_left (by omega), ite_eq_right (by omega)]
    simp [r1, r2]
    positivity

lemma height_Ppoly (h n : ℕ) (h3 : 3 ≤ h) :
    0 ≤ (Ppoly h).coeff n ∧ (Ppoly h).coeff n ≤ 9 * (alpha h : ℤ) ^ 15 := by
  rw [coeff_Ppoly h n (by omega)]
  set J := n / h
  have ha : (1 : ℤ) ≤ alpha h := by exact_mod_cast alpha_pos h
  obtain ⟨ac0, ac1⟩ := aco_bounds h (n % h) (by omega)
  have hd : (0 : ℤ) ≤ (if n % h = 1 then 1 else 0) ∧ (if n % h = 1 then (1 : ℤ) else 0) ≤ 1 := by
    split_ifs <;> norm_num
  by_cases hJ : 15 ≤ J
  · rw [r1_eq_zero J hJ, r2_eq_zero J hJ]
    refine ⟨by simp, by simp⟩
  · obtain ⟨-, h1a, -, h2a, -⟩ := r_bounds J (by omega)
    have h1b := (abs_le.mp (r_bounds J (by omega)).1).2
    have h2b := (abs_le.mp (r_bounds J (by omega)).2.2.1).2
    have hpJ : (alpha h : ℤ) ^ J ≤ (alpha h : ℤ) ^ 14 := pow_le_pow_right₀ ha (by omega)
    have hp0 : (0 : ℤ) ≤ (alpha h : ℤ) ^ J := by positivity
    refine ⟨by positivity, ?_⟩
    have e1 : aco h (n % h) * r1 J ≤ (alpha h : ℤ) * 7 := mul_le_mul ac1 h1b h1a (by positivity)
    have e2 : (if n % h = 1 then (1 : ℤ) else 0) * r2 J ≤ 2 := by nlinarith
    calc aco h (n % h) * r1 J * (alpha h : ℤ) ^ J +
          (if n % h = 1 then 1 else 0) * r2 J * (alpha h : ℤ) ^ J
        = (aco h (n % h) * r1 J + (if n % h = 1 then 1 else 0) * r2 J) * (alpha h : ℤ) ^ J := by
          ring
      _ ≤ (9 * (alpha h : ℤ)) * (alpha h : ℤ) ^ 14 := by
          apply mul_le_mul _ hpJ hp0 (by positivity); linarith
      _ = 9 * (alpha h : ℤ) ^ 15 := by ring

lemma height_Qpoly (h n : ℕ) (hh : 0 < h) :
    |(Qpoly h).coeff n| ≤ (alpha h : ℤ) ^ 15 := by
  rw [coeff_Qpoly h n hh]
  set J := n / h
  have ha : (1 : ℤ) ≤ alpha h := by exact_mod_cast alpha_pos h
  by_cases hJ : 16 ≤ J
  · rw [r3_eq_zero J hJ]; simp
  · have h3b := (r_bounds J (by omega)).2.2.2.2
    rw [abs_mul, abs_mul, abs_pow]
    have hd : |(if n % h = 0 then (1 : ℤ) else 0)| ≤ 1 := by split_ifs <;> norm_num
    have hpJ : |(alpha h : ℤ)| ^ J ≤ (alpha h : ℤ) ^ 15 := by
      rw [abs_of_pos (by omega)]; exact pow_le_pow_right₀ ha (by omega)
    calc |(if n % h = 0 then (1 : ℤ) else 0)| * |r3 J| * |(alpha h : ℤ)| ^ J
        ≤ 1 * 1 * (alpha h : ℤ) ^ 15 := by
          apply mul_le_mul (mul_le_mul hd h3b (abs_nonneg _) (by norm_num)) hpJ
            (by positivity) (by norm_num)
      _ = (alpha h : ℤ) ^ 15 := by ring

/-! ## The Taylor coefficients of `P / Q` -/

/-- `psi(j) = 1_(j = 6 mod 7) + 1_(j = 8 mod 9)`. -/
def psiZ (x : ℕ) : ℤ := (if x % 7 = 6 then 1 else 0) + (if x % 9 = 8 then 1 else 0)

/-- The explicit coefficients `f_(hq+r) = alpha^q (a_r + 1_(r=1) psi(q))`. -/
def fZ (h n : ℕ) : ℤ :=
  (alpha h : ℤ) ^ (n / h) * (aco h (n % h) + if n % h = 1 then psiZ (n / h) else 0)

/-- Integer polynomials as power series over `K`. -/
def toPS (K : Type*) [CommRing K] : ℤ[X] →+* PowerSeries K :=
  (Polynomial.coeToPowerSeries.ringHom).comp (Polynomial.mapRingHom (Int.castRingHom K))

section PS
variable {K : Type*} [CommRing K]

lemma coeff_toPS (p : ℤ[X]) (n : ℕ) : PowerSeries.coeff n (toPS K p) = (p.coeff n : K) := by
  simp [toPS, Polynomial.coeff_coe]

lemma toPS_X : toPS K X = PowerSeries.X := by simp [toPS]

lemma toPS_Tpoly (h : ℕ) :
    toPS K (Tpoly h) = PowerSeries.C ((alpha h : ℕ) : K) * PowerSeries.X ^ h := by
  rw [Tpoly, map_mul, map_pow]
  congr 1
  · ext n
    rw [coeff_toPS, coeff_C, PowerSeries.coeff_C]
    split_ifs <;> simp
  · simp [toPS]

lemma geo_ps (β : K) (m : ℕ) (g s : ℕ → K)
    (hg : ∀ n, g n = s n + if m ≤ n then β * g (n - m) else 0) :
    (1 - PowerSeries.C β * PowerSeries.X ^ m) * PowerSeries.mk g = PowerSeries.mk s := by
  ext n
  rw [sub_mul, one_mul, map_sub, mul_assoc, PowerSeries.coeff_C_mul, PowerSeries.coeff_X_pow_mul',
    PowerSeries.coeff_mk, PowerSeries.coeff_mk, hg n]
  split_ifs <;> simp

lemma Fa_eq (h : ℕ) (h2 : 2 ≤ h) :
    (1 - toPS K (Tpoly h)) *
      PowerSeries.mk (fun n => ((alpha h : ℕ) : K) ^ (n / h) * (aco h (n % h) : K)) =
      toPS K (Apoly h) := by
  rw [toPS_Tpoly]
  have : toPS K (Apoly h) = PowerSeries.mk (fun n => ((Apoly h).coeff n : K)) := by
    ext n; rw [coeff_toPS, PowerSeries.coeff_mk]
  rw [this]
  apply geo_ps
  intro n
  obtain ⟨q, r, hr, rfl⟩ : ∃ q r, r < h ∧ n = h * q + r :=
    ⟨n / h, n % h, Nat.mod_lt _ (by omega), (Nat.div_add_mod n h).symm⟩
  obtain ⟨hq1, hq2⟩ := divmod h q r hr
  rw [hq1, hq2, coeff_Apoly]
  rcases Nat.eq_zero_or_pos q with hq | hq
  · subst hq
    simp only [mul_zero, zero_add, pow_zero, one_mul]
    rw [ite_eq_right (by omega)]; ring
  · obtain ⟨q', rfl⟩ : ∃ q', q = q' + 1 := ⟨q - 1, by omega⟩
    have he : h * (q' + 1) + r - h = h * q' + r := by rw [Nat.mul_succ]; omega
    have hle : h ≤ h * (q' + 1) + r := by rw [Nat.mul_succ]; omega
    rw [aco_zero_of_le h _ h2 hle, ite_eq_left hle, he,
      (divmod h q' r hr).1, (divmod h q' r hr).2]
    push_cast; ring

lemma Fk_eq (h k e : ℕ) (h2 : 2 ≤ h) (hek : e < k) :
    (1 - toPS K (Tpoly h) ^ k) *
      PowerSeries.mk (fun n => if n % h = 1 ∧ (n / h) % k = e then ((alpha h : ℕ) : K) ^ (n / h)
        else 0) =
      PowerSeries.X * toPS K (Tpoly h) ^ e := by
  rw [toPS_Tpoly, mul_pow, mul_pow, ← map_pow, ← map_pow, ← pow_mul, ← pow_mul]
  have : PowerSeries.X * (PowerSeries.C (((alpha h : ℕ) : K) ^ e) * PowerSeries.X ^ (h * e)) =
      PowerSeries.mk (fun n => if n = h * e + 1 then ((alpha h : ℕ) : K) ^ e else 0) := by
    ext n
    rw [PowerSeries.coeff_mk, mul_left_comm, PowerSeries.coeff_C_mul, ← pow_succ',
      PowerSeries.coeff_X_pow]
    split_ifs <;> simp
  rw [this]
  apply geo_ps
  intro n
  obtain ⟨q, r, hr, rfl⟩ : ∃ q r, r < h ∧ n = h * q + r :=
    ⟨n / h, n % h, Nat.mod_lt _ (by omega), (Nat.div_add_mod n h).symm⟩
  obtain ⟨hq1, hq2⟩ := divmod h q r hr
  rw [hq1, hq2]
  by_cases hq : k ≤ q
  · obtain ⟨q', rfl⟩ : ∃ q', q = q' + k := ⟨q - k, by omega⟩
    have he : h * (q' + k) + r - h * k = h * q' + r := by rw [Nat.mul_add]; omega
    have hne : h * (q' + k) + r ≠ h * e + 1 := by
      intro hc
      have h1 := (divmod h (q' + k) r hr).1
      rw [hc, (divmod h e 1 (by omega)).1] at h1; omega
    rw [ite_eq_right hne, ite_eq_left (show h * k ≤ h * (q' + k) + r by rw [Nat.mul_add]; omega), he, (divmod h q' r hr).1,
      (divmod h q' r hr).2, Nat.add_mod_right]
    split_ifs <;> simp [pow_add]; ring
  · have hlt : ¬ h * k ≤ h * q + r := by
      intro hc
      have := Nat.mul_le_mul_left h (show q + 1 ≤ k by omega)
      rw [Nat.mul_succ] at this; omega
    rw [ite_eq_right hlt, add_zero, Nat.mod_eq_of_lt (by omega)]
    by_cases hc : r = 1 ∧ q = e
    · obtain ⟨rfl, rfl⟩ := hc; simp
    · rw [ite_eq_right hc, ite_eq_right]
      intro he
      have h1 := (divmod h q r hr)
      rw [he, (divmod h e 1 (by omega)).1, (divmod h e 1 (by omega)).2] at h1
      exact hc ⟨h1.2.symm, h1.1.symm⟩

lemma toPS_Q_mul (h : ℕ) (h2 : 2 ≤ h) :
    toPS K (Qpoly h) * PowerSeries.mk (fun n => (fZ h n : K)) = toPS K (Ppoly h) := by
  set t := toPS K (Tpoly h)
  set G7 := ∑ i ∈ Finset.range 7, t ^ i
  set G9 := ∑ i ∈ Finset.range 9, t ^ i
  have hQ : toPS K (Qpoly h) = G7 * (1 - t ^ 9) := by simp [Qpoly, Gsum, map_sum, G7, t]
  have hP : toPS K (Ppoly h) = toPS K (Apoly h) * G7 * G9 + PowerSeries.X * (t ^ 6 * G9 + t ^ 8 * G7) := by
    simp [Ppoly, Gsum, map_sum, G7, G9, t, toPS_X]
  have hF : PowerSeries.mk (fun n => (fZ h n : K)) =
      PowerSeries.mk (fun n => ((alpha h : ℕ) : K) ^ (n / h) * (aco h (n % h) : K)) +
      PowerSeries.mk (fun n => if n % h = 1 ∧ (n / h) % 7 = 6 then ((alpha h : ℕ) : K) ^ (n / h)
        else 0) +
      PowerSeries.mk (fun n => if n % h = 1 ∧ (n / h) % 9 = 8 then ((alpha h : ℕ) : K) ^ (n / h)
        else 0) := by
    ext n
    simp only [map_add, PowerSeries.coeff_mk, fZ, psiZ]
    push_cast
    split_ifs <;> simp_all <;> ring
  have e1 := Fa_eq (K := K) h h2
  have e2 := Fk_eq (K := K) h 7 6 h2 (by norm_num)
  have e3 := Fk_eq (K := K) h 9 8 h2 (by norm_num)
  have g7 : (1 - t) * G7 = 1 - t ^ 7 := mul_neg_geom_sum t 7
  have g9 : (1 - t) * G9 = 1 - t ^ 9 := mul_neg_geom_sum t 9
  rw [hQ, hP, hF, ← g9]
  rw [← g7] at e2
  rw [← g9] at e3
  linear_combination G7 * G9 * e1 + G9 * e2 + G7 * e3

end PS

lemma coeffC_eq (h n : ℕ) (h2 : 2 ≤ h) : coeffC h n = (fZ h n : ℚ) := by
  have hQ0 : PowerSeries.constantCoeff (toPS ℚ (Qpoly h)) ≠ 0 := by
    rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply, coeff_toPS, coeff_zero_eq_eval_zero,
      Qpoly_eval_zero h (by omega)]
    norm_num
  have key : PowerSeries.mk (fun n => (fZ h n : ℚ)) = toPS ℚ (Ppoly h) * (toPS ℚ (Qpoly h))⁻¹ := by
    rw [PowerSeries.eq_mul_inv_iff_mul_eq hQ0, mul_comm]
    exact toPS_Q_mul h h2
  unfold coeffC
  rw [show ((Ppoly h).map (Int.castRingHom ℚ) : PowerSeries ℚ) = toPS ℚ (Ppoly h) from rfl,
    show ((Qpoly h).map (Int.castRingHom ℚ) : PowerSeries ℚ) = toPS ℚ (Qpoly h) from rfl, ← key,
    PowerSeries.coeff_mk]

/-! ## The binary transitions -/

lemma aco_zero (h : ℕ) : aco h 0 = 1 := by simp [aco]
lemma aco_one (h : ℕ) : aco h 1 = 1 := by simp [aco]
lemma aco_mid (h r : ℕ) (hr : 2 ≤ r) (hrh : r < h) : aco h r = 2 ^ (r - 1) := by
  unfold aco; rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_left hrh]

lemma fZ_block (h q r : ℕ) (hr : r < h) :
    fZ h (h * q + r) = (alpha h : ℤ) ^ q * (aco h r + if r = 1 then psiZ q else 0) := by
  unfold fZ; rw [(divmod h q r hr).1, (divmod h q r hr).2]

lemma psi_small : ∀ q < 62, psiZ q = 0 ∨ psiZ q = 1 := by decide
lemma psi_62 : psiZ 62 = 2 := by decide
lemma psi_nonneg (q : ℕ) : 0 ≤ psiZ q := by unfold psiZ; split_ifs <;> norm_num

lemma alpha_eq (h : ℕ) (h1 : 1 ≤ h) : (alpha h : ℤ) = 2 * 2 ^ (h - 2) ∨ h = 1 := by
  rcases Nat.lt_or_ge h 2 with h2 | h2
  · right; omega
  · left; unfold alpha; push_cast
    rw [show h - 1 = (h - 2) + 1 by omega, pow_succ]; ring

lemma fZ_pos (h n : ℕ) (h2 : 2 ≤ h) : 0 < fZ h n := by
  obtain ⟨q, r, hr, rfl⟩ : ∃ q r, r < h ∧ n = h * q + r :=
    ⟨n / h, n % h, Nat.mod_lt _ (by omega), (Nat.div_add_mod n h).symm⟩
  rw [fZ_block h q r hr]
  have ha : (0 : ℤ) < (alpha h : ℤ) ^ q := by have := alpha_pos h; positivity
  apply mul_pos ha
  have hps := psi_nonneg q
  have hac : 1 ≤ aco h r := by
    unfold aco
    split_ifs
    · norm_num
    · norm_num
    · exact one_le_pow₀ (by norm_num)
  split_ifs <;> linarith

lemma fZ_step (h i : ℕ) (h3 : 3 ≤ h) (hi : i < 62 * h) :
    fZ h (i + 1) = fZ h i ∨ fZ h (i + 1) = 2 * fZ h i := by
  obtain ⟨q, r, hr, rfl⟩ : ∃ q r, r < h ∧ i = h * q + r :=
    ⟨i / h, i % h, Nat.mod_lt _ (by omega), (Nat.div_add_mod i h).symm⟩
  have hq : q < 62 := by
    by_contra hc
    have : h * 62 ≤ h * q := Nat.mul_le_mul_left h (by omega)
    omega
  rcases Nat.lt_or_ge r 2 with hr2 | hr2
  · interval_cases r
    · rw [show h * q + 0 + 1 = h * q + 1 by ring, fZ_block h q 1 (by omega),
        fZ_block h q 0 (by omega), aco_zero, aco_one]
      rcases psi_small q hq with hp | hp
      · left; simp [hp]
      · right; simp [hp]; ring
    · rw [show h * q + 1 + 1 = h * q + 2 by ring, fZ_block h q 2 (by omega),
        fZ_block h q 1 (by omega), aco_one, aco_mid h 2 (le_refl _) (by omega)]
      rcases psi_small q hq with hp | hp
      · right; simp [hp]; ring
      · left; simp [hp]
  · rcases Nat.lt_or_ge (r + 1) h with hr1 | hr1
    · right
      rw [show h * q + r + 1 = h * q + (r + 1) by ring, fZ_block h q (r + 1) hr1,
        fZ_block h q r hr, aco_mid h (r + 1) (by omega) hr1, aco_mid h r hr2 hr,
        ite_eq_right (by omega), ite_eq_right (by omega), show r + 1 - 1 = (r - 1) + 1 by omega, pow_succ]
      ring
    · right
      have hrh : r = h - 1 := by omega
      rw [show h * q + r + 1 = h * (q + 1) + 0 by rw [Nat.mul_succ]; omega,
        fZ_block h (q + 1) 0 (by omega), fZ_block h q r hr, aco_zero, aco_mid h r hr2 hr,
        ite_eq_right (by omega), ite_eq_right (by omega), hrh]
      rcases alpha_eq h (by omega) with ha | ha
      · rw [pow_succ, ha, show h - 1 - 1 = h - 2 by omega]; ring
      · omega

lemma fZ_62 (h : ℕ) (h3 : 3 ≤ h) : fZ h (62 * h + 1) = 3 * fZ h (62 * h) := by
  rw [show 62 * h + 1 = h * 62 + 1 by ring, show 62 * h = h * 62 + 0 by ring,
    fZ_block h 62 1 (by omega), fZ_block h 62 0 (by omega), aco_zero, aco_one, psi_62]
  simp; ring

lemma ratio_of_step (a b : ℤ) (ha : 0 < a) (h : b = a ∨ b = 2 * a) :
    (b : ℚ) / a = 1 ∨ (b : ℚ) / a = 2 := by
  have : (a : ℚ) ≠ 0 := by exact_mod_cast ha.ne'
  rcases h with rfl | rfl
  · left; field_simp
  · right; push_cast; field_simp

/-! ## Coprimality -/

lemma Asum_identity {R : Type*} [CommRing R] (z : R) (h : ℕ) (h2 : 2 ≤ h) :
    (1 - 2 * z) * (1 + z + ∑ i ∈ Finset.Ico 2 h, (2 : R) ^ (i - 1) * z ^ i) =
      1 - z - (2 : R) ^ (h - 1) * z ^ h := by
  induction h, h2 using Nat.le_induction with
  | base => simp; ring
  | succ k hk ih =>
    rw [Finset.sum_Ico_succ_top hk, ← add_assoc, mul_add, ih,
      show k + 1 - 1 = (k - 1) + 1 by omega, show k - 1 + 1 = k by omega,
      show k = (k - 1) + 1 by omega]
    simp only [Nat.add_sub_cancel, pow_succ]
    ring

lemma isCoprime_PQ (h : ℕ) (h3 : 3 ≤ h) :
    IsCoprime ((Ppoly h).map (Int.castRingHom ℚ)) ((Qpoly h).map (Int.castRingHom ℚ)) := by
  refine (Polynomial.isCoprime_iff_aeval_ne_zero_of_isAlgClosed ℚ ℂ _ _).mpr ?_
  intro z
  rw [← algebraMap_int_eq, aeval_map_algebraMap, aeval_map_algebraMap]
  by_contra hc
  push Not at hc
  obtain ⟨hP, hQ⟩ := hc
  set t : ℂ := (alpha h : ℂ) * z ^ h with ht
  have hT : aeval z (Tpoly h) = t := by simp [Tpoly, ht]
  have hG : ∀ j, aeval z (Gsum j (Tpoly h)) = ∑ i ∈ Finset.range j, t ^ i := by
    intro j; simp [Gsum, map_sum, hT]
  have hA : aeval z (Apoly h) = 1 + z + ∑ i ∈ Finset.Ico 2 h, (2 : ℂ) ^ (i - 1) * z ^ i := by
    simp [Apoly, map_sum, map_ofNat]
  simp only [Qpoly, Ppoly, map_mul, map_sub, map_one, map_pow, map_add, aeval_X, hG, hA,
    hT] at hP hQ
  set G7 := ∑ i ∈ Finset.range 7, t ^ i
  set G9 := ∑ i ∈ Finset.range 9, t ^ i
  have g7 : (1 - t) * G7 = 1 - t ^ 7 := mul_neg_geom_sum t 7
  have g9 : (1 - t) * G9 = 1 - t ^ 9 := mul_neg_geom_sum t 9
  have ha0 : (alpha h : ℂ) ≠ 0 := by exact_mod_cast (alpha_pos h).ne'
  have G1 : ∀ j, (∑ i ∈ Finset.range j, (1 : ℂ) ^ i) = j := by intro j; simp
  have hz : z ≠ 0 := by
    rintro rfl
    have h0 : t = 0 := by rw [ht]; simp; omega
    have : G7 * (1 - t ^ 9) = 1 := by simp [G7, h0, Finset.sum_range_succ]
    rw [hQ] at this; norm_num at this
  have ht0 : t ≠ 0 := by rw [ht]; exact mul_ne_zero ha0 (pow_ne_zero _ hz)
  rcases mul_eq_zero.mp hQ with h7 | h9
  · -- `G_7(t) = 0`: `t^7 = 1` and `P(z) = z t^6 G_9(t)`
    have t7 : t ^ 7 = 1 := by
      have := g7; rw [h7, mul_zero] at this; linear_combination this
    rw [h7] at hP
    simp only [mul_zero, zero_mul, zero_add, add_zero] at hP
    have h9' : G9 = 0 := by
      rcases mul_eq_zero.mp hP with h | h
      · exact absurd h hz
      · rcases mul_eq_zero.mp h with h | h
        · exact absurd h (pow_ne_zero _ ht0)
        · exact h
    have t9 : t ^ 9 = 1 := by
      have := g9; rw [h9', mul_zero] at this; linear_combination this
    have t1 : t = 1 := by
      have : t * t ^ 27 = (t ^ 7) ^ 4 := by ring
      rw [t7, show t ^ 27 = (t ^ 9) ^ 3 by ring, t9] at this
      simpa using this
    have : G7 = 7 := by simp only [G7, t1, G1]; norm_num
    rw [h7] at this; norm_num at this
  · have t9 : t ^ 9 = 1 := by linear_combination -h9
    by_cases t1 : t = 1
    · -- `t = 1`: `(1 - 2z) P(z) = -z (47 + 32 z)` forces `z = -47/32`, `|z| > 1`
      have hAid := Asum_identity z h (by omega)
      have hG7 : G7 = 7 := by simp only [G7, t1, G1]; norm_num
      have hG9 : G9 = 9 := by simp only [G9, t1, G1]; norm_num
      rw [hG7, hG9, t1] at hP
      have htz : (2 : ℂ) ^ (h - 1) * z ^ h = 1 := by
        rw [← t1, ht]; simp [alpha]
      rw [htz] at hAid
      have hz47 : z * (47 + 32 * z) = 0 := by
        linear_combination 63 * hAid - (1 - 2 * z) * hP
      rcases mul_eq_zero.mp hz47 with h0 | h0
      · exact hz h0
      · have hzv : z = -47 / 32 := by linear_combination h0 / 32
        have hn := congrArg norm htz
        rw [hzv, norm_mul, norm_pow, norm_pow, norm_one] at hn
        have h1 : (1 : ℝ) ≤ ‖(2 : ℂ)‖ ^ (h - 1) := by
          rw [Complex.norm_ofNat]; exact one_le_pow₀ (by norm_num)
        have h2 : ‖(-47 / 32 : ℂ)‖ = 47 / 32 := by
          rw [norm_div, norm_neg, Complex.norm_ofNat, Complex.norm_ofNat]
        rw [h2] at hn
        have h3 : (47 / 32 : ℝ) ≤ (47 / 32) ^ h := by
          calc (47 / 32 : ℝ) = (47 / 32) ^ 1 := by norm_num
            _ ≤ _ := pow_le_pow_right₀ (by norm_num) (by omega)
        nlinarith
    · have h9' : G9 = 0 := by
        have := g9; rw [t9, sub_self] at this
        rcases mul_eq_zero.mp this with h | h
        · exact absurd (by linear_combination -h) t1
        · exact h
      have h7' : G7 ≠ 0 := by
        intro h7
        have t7 : t ^ 7 = 1 := by
          have := g7; rw [h7, mul_zero] at this; linear_combination this
        apply t1
        have : t * t ^ 27 = (t ^ 7) ^ 4 := by ring
        rw [t7, show t ^ 27 = (t ^ 9) ^ 3 by ring, t9] at this
        simpa using this
      rw [h9'] at hP
      simp only [mul_zero, zero_add] at hP
      rcases mul_eq_zero.mp hP with h | h
      · exact hz h
      · rcases mul_eq_zero.mp h with h | h
        · exact ht0 (pow_eq_zero_iff (by norm_num) |>.mp h)
        · exact h7' h

/-! ## Remainders `Y^J mod chi_0` and the `chi_h` recurrence -/

/-- The coefficients of `chi_0 = (Y^7 - 1)(Y^9 - 1)/(Y - 1)`, a monic polynomial of
degree `15`. -/
def chi (k : ℕ) : ℤ := [-1, -1, -1, -1, -1, -1, -1, 0, 0, 1, 1, 1, 1, 1, 1, 1].getD k 0

/-- Multiplication by `Y` modulo `chi_0` on coefficient lists of length `15`. -/
def bstep (l : List ℤ) : List ℤ :=
  (List.range 15).map fun i => (if i = 0 then 0 else l.getD (i - 1) 0) - l.getD 14 0 * chi i

/-- The coefficient list of `Y^J mod chi_0`. -/
def bL : ℕ → List ℤ
  | 0 => [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  | J + 1 => bstep (bL J)

/-- The coefficient `b_i` of `Y^J mod chi_0`. -/
def bb (J i : ℕ) : ℤ := (bL J).getD i 0

lemma bb_bounds : ∀ J < 41, ∀ i < 15, |bb J i| ≤ 1 ∧ (bb J i ≠ 0 → i ≤ J) := by decide +kernel
lemma bb_25 : bb 25 0 = -1 := by decide +kernel
lemma chi_psi : ∀ x < 63, ∑ k ∈ Finset.range 16, chi k * psiZ (x + k) = 0 := by decide +kernel
lemma chi_sum : ∑ k ∈ Finset.range 16, chi k = 0 := by decide +kernel
lemma chi_15 : chi 15 = 1 := by decide

lemma bb_zero (i : ℕ) (hi : i < 15) : bb 0 i = if i = 0 then 1 else 0 := by
  interval_cases i <;> decide

lemma bb_succ (J i : ℕ) (hi : i < 15) :
    bb (J + 1) i = (if i = 0 then 0 else bb J (i - 1)) - bb J 14 * chi i := by
  simp only [bb, bL, bstep]
  rw [List.getD_eq_getElem _ _ (by simpa using hi), List.getElem_map, List.getElem_range]

lemma psi_mod (x k : ℕ) : psiZ (x + k) = psiZ (x % 63 + k) := by
  unfold psiZ
  have h7 : (x + k) % 7 = (x % 63 + k) % 7 := by omega
  have h9 : (x + k) % 9 = (x % 63 + k) % 9 := by omega
  rw [h7, h9]

lemma chi_psi_all (x : ℕ) : ∑ k ∈ Finset.range 16, chi k * psiZ (x + k) = 0 := by
  simp only [psi_mod x]
  exact chi_psi (x % 63) (Nat.mod_lt _ (by norm_num))

/-- If `d` satisfies the `chi_0` recurrence, then `sum_i b_i d_(t+i) = d_(t+J)`. -/
lemma remainder_eval (d : ℕ → ℝ) (hd : ∀ t, ∑ k ∈ Finset.range 16, (chi k : ℝ) * d (t + k) = 0) :
    ∀ J t, ∑ i ∈ Finset.range 15, (bb J i : ℝ) * d (t + i) = d (t + J) := by
  intro J
  induction J with
  | zero =>
    intro t
    rw [Finset.sum_eq_single 0]
    · simp [bb_zero 0 (by norm_num)]
    · intro i hi hi0
      rw [bb_zero i (by simpa using hi), ite_eq_right hi0]; simp
    · intro h0; simp at h0
  | succ J ih =>
    intro t
    have hsum : ∀ i ∈ Finset.range 15, (bb (J + 1) i : ℝ) * d (t + i) =
        (if i = 0 then 0 else (bb J (i - 1) : ℝ) * d (t + i)) -
          (bb J 14 : ℝ) * ((chi i : ℝ) * d (t + i)) := by
      intro i hi
      rw [bb_succ J i (by simpa using hi)]
      split_ifs <;> push_cast <;> ring
    rw [Finset.sum_congr rfl hsum, Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_range_succ']
    have hrec := hd t
    rw [Finset.sum_range_succ] at hrec
    have h15 : (chi 15 : ℝ) = 1 := by exact_mod_cast chi_15
    rw [h15, one_mul] at hrec
    have hshift : ∑ i ∈ Finset.range 14,
        (if i + 1 = 0 then (0 : ℝ) else (bb J (i + 1 - 1) : ℝ) * d (t + (i + 1))) =
        ∑ i ∈ Finset.range 14, (bb J i : ℝ) * d (t + 1 + i) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [ite_eq_right (by omega), Nat.add_sub_cancel, show t + (i + 1) = t + 1 + i by ring]
    rw [hshift, ite_eq_left rfl, add_zero, show t + (J + 1) = t + 1 + J by ring, ← ih (t + 1),
      Finset.sum_range_succ (fun i => (bb J i : ℝ) * d (t + 1 + i)) 14,
      show t + 1 + 14 = t + 15 by ring]
    linear_combination -(bb J 14 : ℝ) * hrec

/-- The block sequence `d_t = f_(p+ht) / alpha^t` satisfies the `chi_0` recurrence. -/
lemma block_rec (h p : ℕ) (hh : 0 < h) (t : ℕ) :
    ∑ k ∈ Finset.range 16, (chi k : ℝ) *
      ((fZ h (p + h * (t + k)) : ℝ) / (alpha h : ℝ) ^ (t + k)) = 0 := by
  obtain ⟨q, r, hr, rfl⟩ : ∃ q r, r < h ∧ p = h * q + r :=
    ⟨p / h, p % h, Nat.mod_lt _ hh, (Nat.div_add_mod p h).symm⟩
  have ha : (alpha h : ℝ) ≠ 0 := by exact_mod_cast (alpha_pos h).ne'
  have hterm : ∀ k, (fZ h (h * q + r + h * (t + k)) : ℝ) / (alpha h : ℝ) ^ (t + k) =
      (alpha h : ℝ) ^ q * (aco h r : ℝ) +
        (alpha h : ℝ) ^ q * (if r = 1 then 1 else 0) * (psiZ (q + t + k) : ℝ) := by
    intro k
    rw [show h * q + r + h * (t + k) = h * (q + t + k) + r by ring, fZ_block h _ r hr]
    field_simp
    push_cast
    rw [pow_add, pow_add]
    split_ifs <;> ring
  rw [Finset.sum_congr rfl (fun k _ => by rw [hterm k])]
  simp only [mul_add, Finset.sum_add_distrib]
  have e1 : ∑ k ∈ Finset.range 16, (chi k : ℝ) * ((alpha h : ℝ) ^ q * (aco h r : ℝ)) = 0 := by
    rw [← Finset.sum_mul]
    have : ∑ k ∈ Finset.range 16, (chi k : ℝ) = 0 := by exact_mod_cast chi_sum
    rw [this, zero_mul]
  have e2 : ∑ k ∈ Finset.range 16, (chi k : ℝ) *
      ((alpha h : ℝ) ^ q * (if r = 1 then 1 else 0) * (psiZ (q + t + k) : ℝ)) = 0 := by
    have : ∑ k ∈ Finset.range 16, (chi k : ℝ) * (psiZ (q + t + k) : ℝ) = 0 := by
      exact_mod_cast chi_psi_all (q + t)
    calc _ = ((alpha h : ℝ) ^ q * (if r = 1 then 1 else 0)) *
          ∑ k ∈ Finset.range 16, (chi k : ℝ) * (psiZ (q + t + k) : ℝ) := by
          rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro k _; ring
      _ = 0 := by rw [this, mul_zero]
  rw [e1, e2, add_zero]

/-- `sum_i b_i alpha^(J-i) f_(p+hi) = f_(p+hJ)`. -/
lemma block_remainder (h p J : ℕ) (hh : 0 < h) :
    ∑ i ∈ Finset.range 15, (bb J i : ℝ) * ((alpha h : ℝ) ^ J / (alpha h : ℝ) ^ i) *
      (fZ h (p + h * i) : ℝ) = (fZ h (p + h * J) : ℝ) := by
  have ha : (alpha h : ℝ) ≠ 0 := by exact_mod_cast (alpha_pos h).ne'
  have key := remainder_eval (fun t => (fZ h (p + h * t) : ℝ) / (alpha h : ℝ) ^ t)
    (fun t => by simpa using block_rec h p hh t) J 0
  simp only [zero_add] at key
  have : ∑ i ∈ Finset.range 15, (bb J i : ℝ) * ((alpha h : ℝ) ^ J / (alpha h : ℝ) ^ i) *
      (fZ h (p + h * i) : ℝ) = (alpha h : ℝ) ^ J *
      ∑ i ∈ Finset.range 15, (bb J i : ℝ) * ((fZ h (p + h * i) : ℝ) / (alpha h : ℝ) ^ i) := by
    rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro i _; field_simp
  rw [this, key]; field_simp

/-- The `chi_h` recurrence of the coefficients. -/
lemma f_rec (h p : ℕ) (hh : 0 < h) :
    ∑ k ∈ Finset.range 16, (chi k : ℝ) * ((fZ h (p + h * k) : ℝ) / (alpha h : ℝ) ^ k) = 0 := by
  simpa using block_rec h p hh 0

/-! ## Contact of `(P, Q)` -/

lemma coeffC_real (h n : ℕ) (h2 : 2 ≤ h) : ((coeffC h n : ℚ) : ℝ) = (fZ h n : ℝ) := by
  rw [coeffC_eq h n h2, Rat.cast_intCast]

lemma coeff_Hpoly (h M m : ℕ) (h2 : 2 ≤ h) :
    (Hpoly h M).coeff m = if m < M then (fZ h m : ℝ) else 0 := by
  unfold Hpoly
  simp only [finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp only [Finset.mem_range, coeffC_real h m h2]

lemma toPS_real (p : ℤ[X]) : toPS ℝ p = ((p.map (Int.castRingHom ℝ) : ℝ[X]) : PowerSeries ℝ) := rfl

/-- `Q H_M - P = 0 mod z^M`. -/
lemma QH_dvd (h M : ℕ) (h2 : 2 ≤ h) : X ^ M ∣ QR h * Hpoly h M - PR h := by
  rw [X_pow_dvd_iff]
  intro n hn
  have key := congrArg (PowerSeries.coeff n) (toPS_Q_mul (K := ℝ) h h2)
  rw [toPS_real, toPS_real, Polynomial.coeff_coe, PowerSeries.coeff_mul] at key
  unfold PR QR
  rw [coeff_sub, coeff_mul, ← key, sub_eq_zero]
  apply Finset.sum_congr rfl
  intro x hx
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hx
  rw [Polynomial.coeff_coe, PowerSeries.coeff_mk, coeff_Hpoly h M x.2 h2, ite_eq_left (by omega)]

/-! ## The state matrix -/

lemma sum_blocks (h m : ℕ) (F : ℕ → ℝ) :
    ∑ l ∈ Finset.range (h * m), F l =
      ∑ a ∈ Finset.range m, ∑ r ∈ Finset.range h, F (h * a + r) := by
  induction m with
  | zero => simp
  | succ m ih => rw [Nat.mul_succ, Finset.sum_range_add, ih, Finset.sum_range_succ]

lemma sum_fin_blocks (h : ℕ) (F : ℕ → ℝ) :
    ∑ l : Fin (15 * h), F l = ∑ a ∈ Finset.range 15, ∑ r ∈ Finset.range h, F (h * a + r) := by
  rw [Fin.sum_univ_eq_sum_range (fun l => F l), mul_comm, sum_blocks]

/-- Column `n` of the explicit state matrix: the coefficients of `X^n mod chi_h`,
`X^(Jh+r) = sum_i b_i alpha^(J-i) X^(ih+r)`. -/
def Ucol (h n l : ℕ) : ℝ :=
  if l % h = n % h then (bb (n / h) (l / h) : ℝ) * ((alpha h : ℝ) ^ (n / h) / (alpha h : ℝ) ^ (l / h))
  else 0

/-- The explicit state matrix. -/
def Uexp (h u : ℕ) : Matrix (Fin (15 * h)) (Fin (15 * h)) ℝ := fun l j => Ucol h (Nexp h u + j) l

lemma Ucol_block (h n a r : ℕ) (hr : r < h) :
    Ucol h n (h * a + r) = if r = n % h then (bb (n / h) a : ℝ) *
      ((alpha h : ℝ) ^ (n / h) / (alpha h : ℝ) ^ a) else 0 := by
  unfold Ucol; rw [(divmod h a r hr).1, (divmod h a r hr).2]

/-- The Krylov identity `sum_l c_(m+l) U_(l,n) = c_(m+n)`. -/
lemma column_eval (h m n : ℕ) (hh : 0 < h) :
    ∑ a ∈ Finset.range 15, ∑ r ∈ Finset.range h, (fZ h (m + (h * a + r)) : ℝ) * Ucol h n (h * a + r) =
      (fZ h (m + n) : ℝ) := by
  have hR : n % h < h := Nat.mod_lt _ hh
  have inner : ∀ a ∈ Finset.range 15, ∑ r ∈ Finset.range h,
      (fZ h (m + (h * a + r)) : ℝ) * Ucol h n (h * a + r) =
      (bb (n / h) a : ℝ) * ((alpha h : ℝ) ^ (n / h) / (alpha h : ℝ) ^ a) *
        (fZ h (m + n % h + h * a) : ℝ) := by
    intro a _
    rw [Finset.sum_eq_single (n % h)]
    · rw [Ucol_block h n a _ hR, ite_eq_left rfl, show m + (h * a + n % h) = m + n % h + h * a by ring]
      ring
    · intro r hr hne
      rw [Ucol_block h n a r (by simpa using hr), ite_eq_right hne, mul_zero]
    · intro hc; exact absurd (Finset.mem_range.mpr hR) hc
  rw [Finset.sum_congr rfl inner, block_remainder h (m + n % h) (n / h) hh,
    show m + n % h + h * (n / h) = m + n by have := Nat.div_add_mod n h; omega]

lemma K_mul_Uexp (h u : ℕ) (h2 : 2 ≤ h) : hankelK h * Uexp h u = hankelKN h u := by
  ext i j
  rw [Matrix.mul_apply]
  simp only [hankelK, hankelKN, Uexp, coeffC_real h _ h2]
  rw [sum_fin_blocks h (fun l => (fZ h (i + l) : ℝ) * Ucol h (Nexp h u + j) l),
    column_eval h i _ (by omega)]
  congr 2
  ring

/-! ## `K` is nonsingular -/

lemma isCoprime_QR_PR (h : ℕ) (h3 : 3 ≤ h) : IsCoprime (QR h) (PR h) := by
  have := (isCoprime_PQ h h3).symm.map (Polynomial.mapRingHom (algebraMap ℚ ℝ))
  rw [Polynomial.coe_mapRingHom, Polynomial.map_map, Polynomial.map_map,
    show (algebraMap ℚ ℝ).comp (Int.castRingHom ℚ) = Int.castRingHom ℝ from
      RingHom.ext_int _ _] at this
  exact this

lemma natDegree_QR (h : ℕ) (hh : 0 < h) : (QR h).natDegree = 15 * h := by
  rw [QR, natDegree_map_eq_of_injective (RingHom.injective_int (Int.castRingHom ℝ)),
    natDegree_Qpoly h hh]

lemma natDegree_PR (h : ℕ) (h3 : 3 ≤ h) : (PR h).natDegree = 15 * h - 1 := by
  rw [PR, natDegree_map_eq_of_injective (RingHom.injective_int (Int.castRingHom ℝ)),
    natDegree_Ppoly h h3]

lemma QR_ne_zero (h : ℕ) (hh : 0 < h) : QR h ≠ 0 := by
  intro h0
  have := natDegree_QR h hh
  rw [h0, natDegree_zero] at this; omega

lemma hankel_ker (h : ℕ) (h3 : 3 ≤ h) (v : Fin (15 * h) → ℝ) (hv : (hankelK h).mulVec v = 0) :
    v = 0 := by
  have hh : 0 < h := by omega
  have h2 : 2 ≤ h := by omega
  set e : ℕ → ℝ := fun m => ∑ l : Fin (15 * h), (fZ h (m + l) : ℝ) * v l with he
  have he0 : ∀ m < 15 * h, e m = 0 := by
    intro m hm
    have := congrFun hv ⟨m, hm⟩
    simpa [Matrix.mulVec, dotProduct, hankelK, coeffC_real h _ h2, he] using this
  have ha : (alpha h : ℝ) ≠ 0 := by exact_mod_cast (alpha_pos h).ne'
  have erec : ∀ m, ∑ k ∈ Finset.range 16, (chi k : ℝ) * (e (m + h * k) / (alpha h : ℝ) ^ k) = 0 := by
    intro m
    simp only [he, Finset.sum_div, Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_eq_zero
    intro l _
    have := f_rec h (m + l) hh
    calc ∑ k ∈ Finset.range 16, (chi k : ℝ) * ((fZ h (m + h * k + l) : ℝ) * v l / (alpha h : ℝ) ^ k)
        = (∑ k ∈ Finset.range 16, (chi k : ℝ) *
            ((fZ h (m + l + h * k) : ℝ) / (alpha h : ℝ) ^ k)) * v l := by
          rw [Finset.sum_mul]; apply Finset.sum_congr rfl; intro k _
          rw [show m + h * k + l = m + l + h * k by ring]; ring
      _ = 0 := by rw [this, zero_mul]
  have eall : ∀ m, e m = 0 := by
    intro m
    induction m using Nat.strong_induction_on with
    | _ m ih =>
      rcases Nat.lt_or_ge m (15 * h) with hm | hm
      · exact he0 m hm
      · obtain ⟨m', rfl⟩ : ∃ m', m = m' + 15 * h := ⟨m - 15 * h, by omega⟩
        have := erec m'
        rw [Finset.sum_range_succ] at this
        have hlow : ∑ k ∈ Finset.range 15, (chi k : ℝ) * (e (m' + h * k) / (alpha h : ℝ) ^ k) = 0 := by
          apply Finset.sum_eq_zero
          intro k hk
          rw [ih (m' + h * k) ?_, zero_div, mul_zero]
          have : h * k < 15 * h := by simp at hk; nlinarith
          omega
        rw [hlow, zero_add, show h * 15 = 15 * h by ring] at this
        have h15 : (chi 15 : ℝ) = 1 := by exact_mod_cast chi_15
        rw [h15, one_mul, div_eq_zero_iff] at this
        rcases this with h0 | h0
        · exact h0
        · exact absurd h0 (pow_ne_zero _ ha)
  -- the polynomial `V = sum_l v_l z^(s-1-l)` satisfies `V P = W Q`
  set V : ℝ[X] := ∑ l : Fin (15 * h), C (v l) * X ^ (15 * h - 1 - l) with hV
  set H := Hpoly h (2 * (15 * h))
  have hVH : ∀ n, (V * H).coeff n = ∑ l : Fin (15 * h), v l *
      (if 15 * h - 1 - l ≤ n then H.coeff (n - (15 * h - 1 - l)) else 0) := by
    intro n
    rw [hV, Finset.sum_mul, finsetSum_coeff]
    apply Finset.sum_congr rfl
    intro l _
    rw [mul_assoc, coeff_C_mul, coeff_X_pow_mul']
  set W : ℝ[X] := ∑ n ∈ Finset.range (15 * h - 1), C ((V * H).coeff n) * X ^ n with hW
  have hWc : ∀ n, W.coeff n = if n < 15 * h - 1 then (V * H).coeff n else 0 := by
    intro n
    rw [hW, finsetSum_coeff]
    simp only [coeff_C_mul_X_pow]
    rw [Finset.sum_ite_eq]
    simp
  have hdvd1 : X ^ (2 * (15 * h)) ∣ V * H - W := by
    rw [X_pow_dvd_iff]
    intro n hn
    rw [coeff_sub, hWc]
    split_ifs with hn'
    · ring
    · rw [hVH, sub_zero]
      rw [← eall (n - (15 * h - 1))]
      apply Finset.sum_congr rfl
      intro l _
      rw [ite_eq_left (by omega), coeff_Hpoly h _ _ h2, ite_eq_left (by omega)]
      rw [mul_comm, show n - (15 * h - 1 - l) = n - (15 * h - 1) + l by omega]
  have hdvd2 : X ^ (2 * (15 * h)) ∣ V * PR h - QR h * W := by
    have e1 := QH_dvd h (2 * (15 * h)) h2
    have : V * PR h - QR h * W = QR h * (V * H - W) - V * (QR h * H - PR h) := by ring
    rw [this]
    exact dvd_sub (dvd_mul_of_dvd_right hdvd1 _) (dvd_mul_of_dvd_right e1 _)
  have hVdeg : V.natDegree ≤ 15 * h - 1 := by
    rw [hV]
    apply natDegree_sum_le_of_forall_le
    intro l _
    exact (natDegree_C_mul_X_pow_le _ _).trans (by omega)
  have hWdeg : W.natDegree ≤ 15 * h - 1 := by
    rw [hW]
    apply natDegree_sum_le_of_forall_le
    intro n hn
    exact (natDegree_C_mul_X_pow_le _ _).trans (by simp at hn; omega)
  have hzero : V * PR h - QR h * W = 0 := by
    by_contra hne
    have hdeg : (V * PR h - QR h * W).natDegree < 2 * (15 * h) := by
      have d1 := natDegree_mul_le (p := V) (q := PR h)
      have d2 := natDegree_mul_le (p := QR h) (q := W)
      have d3 := natDegree_sub_le (V * PR h) (QR h * W)
      rw [natDegree_PR h h3] at d1
      rw [natDegree_QR h hh] at d2
      omega
    have := natDegree_le_of_dvd hdvd2 hne
    rw [natDegree_X_pow] at this
    omega
  have hQV : QR h ∣ V := by
    have : QR h ∣ V * PR h := ⟨W, by linear_combination hzero⟩
    exact (isCoprime_QR_PR h h3).dvd_of_dvd_mul_right this
  have hV0 : V = 0 := by
    apply eq_zero_of_dvd_of_natDegree_lt hQV
    rw [natDegree_QR h hh]; omega
  funext l
  have hc := congrArg (fun p => p.coeff (15 * h - 1 - l)) hV0
  simp only [coeff_zero] at hc
  rw [hV, finsetSum_coeff, Finset.sum_eq_single l] at hc
  · simpa using hc
  · intro l' _ hl'
    rw [coeff_C_mul_X_pow, ite_eq_right]
    intro hc'
    apply hl'
    ext; omega
  · intro hc'; exact absurd (Finset.mem_univ l) hc'

lemma hankel_det (h : ℕ) (h3 : 3 ≤ h) : (hankelK h).det ≠ 0 := by
  intro h0
  obtain ⟨v, hv0, hv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr h0
  exact hv0 (hankel_ker h h3 v hv)

lemma stateU_eq (h u : ℕ) (h3 : 3 ≤ h) : stateU h u = Uexp h u := by
  rw [stateU, ← K_mul_Uexp h u (by omega),
    Matrix.nonsing_inv_mul_cancel_left _ _ (isUnit_iff_ne_zero.mpr (hankel_det h h3))]

/-! ## The weighted and unweighted norms -/

lemma Nexp_eq (h u : ℕ) : Nexp h u = 12 * h + u + 1 := by unfold Nexp; omega

lemma alpha_real (h : ℕ) : (alpha h : ℝ) = (2 : ℝ) ^ (h - 1) := by unfold alpha; push_cast; ring

lemma frob_sq {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) : frob A ^ 2 = ∑ i, ∑ j, A i j ^ 2 := by
  unfold frob
  exact Real.sq_sqrt (Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _)

lemma abs_le_frob {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) (i j : Fin n) : |A i j| ≤ frob A := by
  unfold frob
  rw [← Real.sqrt_sq_eq_abs]
  apply Real.sqrt_le_sqrt
  calc A i j ^ 2 ≤ ∑ j', A i j' ^ 2 :=
        Finset.single_le_sum (f := fun j' => A i j' ^ 2) (fun _ _ => sq_nonneg _) (Finset.mem_univ j)
    _ ≤ ∑ i', ∑ j', A i' j' ^ 2 :=
        Finset.single_le_sum (f := fun i' => ∑ j', A i' j' ^ 2)
          (fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _) (Finset.mem_univ i)

lemma weightW_inv (h : ℕ) :
    (weightW h)⁻¹ = Matrix.diagonal fun i : Fin (15 * h) => ((2 : ℝ) ^ (i : ℕ))⁻¹ := by
  apply Matrix.inv_eq_left_inv
  rw [weightW, Matrix.diagonal_mul_diagonal]
  rw [show (fun i : Fin (15 * h) => ((2 : ℝ) ^ (i : ℕ))⁻¹ * (2 : ℝ) ^ (i : ℕ)) = fun _ => 1 by
    funext i; field_simp]
  exact Matrix.diagonal_one

/-- A weighted entry is at most `2^N`: `2^(ih+r) alpha^(J-i) / 2^j = 2^(N-(J-i))`. -/
lemma entry_bound (h N j J R a : ℕ) (hh : 1 ≤ h) (hJ : h * J + R = N + j) (ha : a ≤ J) (b : ℤ)
    (hb : |b| ≤ 1) :
    ((2 : ℝ) ^ (h * a + R) * ((b : ℝ) * ((alpha h : ℝ) ^ J / (alpha h : ℝ) ^ a)) *
      ((2 : ℝ) ^ j)⁻¹) ^ 2 ≤ (4 : ℝ) ^ N := by
  rw [alpha_real]
  have hexp : (h * a + R) + (h - 1) * J + (J - a) = N + j + (h - 1) * a := by
    obtain ⟨h', rfl⟩ : ∃ h', h = h' + 1 := ⟨h - 1, by omega⟩
    obtain ⟨t, rfl⟩ : ∃ t, J = a + t := ⟨J - a, by omega⟩
    simp only [Nat.add_sub_cancel, Nat.add_sub_cancel_left]
    nlinarith
  set E : ℝ := (2 : ℝ) ^ (h * a + R) * ((2 : ℝ) ^ (h - 1)) ^ J /
    (((2 : ℝ) ^ (h - 1)) ^ a * (2 : ℝ) ^ j) with hE
  have hE2 : E * (2 : ℝ) ^ (J - a) = (2 : ℝ) ^ N := by
    rw [hE, div_mul_eq_mul_div, div_eq_iff (by positivity), ← pow_mul, ← pow_mul, ← pow_add,
      ← pow_add, ← pow_add, ← pow_add, hexp]
    ring_nf
  have hE0 : 0 ≤ E := by positivity
  have hEle : E ≤ (2 : ℝ) ^ N := by
    rw [← hE2]
    exact le_mul_of_one_le_right hE0 (one_le_pow₀ (by norm_num))
  have hb' : |(b : ℝ)| ≤ 1 := by exact_mod_cast hb
  have hrw : (2 : ℝ) ^ (h * a + R) * ((b : ℝ) * (((2 : ℝ) ^ (h - 1)) ^ J / ((2 : ℝ) ^ (h - 1)) ^ a)) *
      ((2 : ℝ) ^ j)⁻¹ = (b : ℝ) * E := by
    rw [hE]; field_simp
  rw [hrw, mul_pow, show (4 : ℝ) ^ N = ((2 : ℝ) ^ N) ^ 2 by rw [← pow_mul, mul_comm, pow_mul]; norm_num]
  have h1 : (b : ℝ) ^ 2 ≤ 1 := by
    rw [← sq_abs]; nlinarith [abs_nonneg (b : ℝ)]
  have h2 : E ^ 2 ≤ ((2 : ℝ) ^ N) ^ 2 := pow_le_pow_left₀ hE0 hEle 2
  nlinarith [sq_nonneg E]

lemma weighted_entry (h u : ℕ) (l j : Fin (15 * h)) :
    (weightW h * Uexp h u * (weightW h)⁻¹) l j =
      (2 : ℝ) ^ (l : ℕ) * Ucol h (Nexp h u + j) l * ((2 : ℝ) ^ (j : ℕ))⁻¹ := by
  rw [weightW_inv, weightW, Matrix.mul_diagonal, Matrix.diagonal_mul]
  rfl

lemma column_bound (h u : ℕ) (h3 : 3 ≤ h) (hu : u ≤ 41) (j : Fin (15 * h)) :
    ∑ l : Fin (15 * h), ((weightW h * Uexp h u * (weightW h)⁻¹) l j) ^ 2 ≤ 15 * (4 : ℝ) ^ Nexp h u := by
  have hh : 0 < h := by omega
  set n := Nexp h u + j with hn
  have hJ41 : n / h < 41 := by
    rw [Nat.div_lt_iff_lt_mul hh]
    have := j.isLt
    rw [hn, Nexp_eq]; omega
  have hR : n % h < h := Nat.mod_lt _ hh
  simp only [weighted_entry]
  rw [sum_fin_blocks h (fun l => ((2 : ℝ) ^ l * Ucol h n l * ((2 : ℝ) ^ (j : ℕ))⁻¹) ^ 2)]
  have inner : ∀ a ∈ Finset.range 15, ∑ r ∈ Finset.range h,
      ((2 : ℝ) ^ (h * a + r) * Ucol h n (h * a + r) * ((2 : ℝ) ^ (j : ℕ))⁻¹) ^ 2 ≤ (4 : ℝ) ^ Nexp h u := by
    intro a ha
    rw [Finset.sum_eq_single (n % h)]
    · rw [Ucol_block h n a _ hR, ite_eq_left rfl]
      have ha15 : a < 15 := by simpa using ha
      obtain ⟨hb1, hb2⟩ := bb_bounds (n / h) hJ41 a ha15
      by_cases hb0 : bb (n / h) a = 0
      · rw [hb0]; simp
      · exact entry_bound h (Nexp h u) j (n / h) (n % h) a (by omega)
          (by rw [← hn]; exact Nat.div_add_mod n h) (hb2 hb0) _ hb1
    · intro r hr hne
      rw [Ucol_block h n a r (by simpa using hr), ite_eq_right hne]; simp
    · intro hc; exact absurd (Finset.mem_range.mpr hR) hc
  calc _ ≤ ∑ a ∈ Finset.range 15, (4 : ℝ) ^ Nexp h u := Finset.sum_le_sum inner
    _ = 15 * (4 : ℝ) ^ Nexp h u := by simp

lemma nine_pow (h u : ℕ) (h3 : 3 ≤ h) :
    225 * (h : ℝ) * (4 : ℝ) ^ Nexp h u ≤ (9 : ℝ) ^ Nexp h u := by
  rw [Nexp_eq]
  set N := 12 * h + u + 1
  have h1 : 225 * h ≤ 2 ^ N := by
    have := Nat.lt_two_pow_self (n := h)
    calc 225 * h ≤ 256 * 2 ^ h := by omega
      _ = 2 ^ (h + 8) := by ring
      _ ≤ 2 ^ N := Nat.pow_le_pow_right (by norm_num) (by omega)
  have h1' : 225 * (h : ℝ) ≤ (2 : ℝ) ^ N := by exact_mod_cast h1
  calc 225 * (h : ℝ) * (4 : ℝ) ^ N ≤ (2 : ℝ) ^ N * (4 : ℝ) ^ N :=
        mul_le_mul_of_nonneg_right h1' (by positivity)
    _ = (8 : ℝ) ^ N := by rw [← mul_pow]; norm_num
    _ ≤ (9 : ℝ) ^ N := pow_le_pow_left₀ (by norm_num) (by norm_num) N

theorem hankel_facts (h u : ℕ) (h3 : 3 ≤ h) (hu : u ≤ 41) : HankelFacts h u := by
  have hsq : frob (weightW h * stateU h u * (weightW h)⁻¹) ^ 2 ≤ 225 * h * (4 : ℝ) ^ Nexp h u := by
    rw [stateU_eq h u h3, frob_sq, Finset.sum_comm]
    calc _ ≤ ∑ j : Fin (15 * h), 15 * (4 : ℝ) ^ Nexp h u :=
          Finset.sum_le_sum fun j _ => column_bound h u h3 hu j
      _ = 225 * h * (4 : ℝ) ^ Nexp h u := by
          rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; push_cast; ring
  have h9 := nine_pow h u h3
  refine ⟨hankel_det h h3, hsq, h9, ?_⟩
  have h0 : 0 ≤ frob (weightW h * stateU h u * (weightW h)⁻¹) := Real.sqrt_nonneg _
  have h33 : ((3 : ℝ) ^ Nexp h u) ^ 2 = (9 : ℝ) ^ Nexp h u := by
    rw [← pow_mul, mul_comm, pow_mul]; norm_num
  have : frob (weightW h * stateU h u * (weightW h)⁻¹) ^ 2 ≤ ((3 : ℝ) ^ Nexp h u) ^ 2 := by
    rw [h33]; exact hsq.trans h9
  exact (pow_le_pow_iff_left₀ h0 (by positivity) (by norm_num)).mp this

theorem unweighted_failure (h u : ℕ) (h3 : 3 ≤ h) (hu : 27 + 2 * u < h) : UnweightedFailure h u := by
  have hh : 0 < h := by omega
  set l0 : Fin (15 * h) := ⟨h - 1, by omega⟩
  set j0 : Fin (15 * h) := ⟨14 * h - u - 2, by omega⟩
  have hentry : stateU h u l0 j0 = -(alpha h : ℝ) ^ 25 := by
    rw [stateU_eq h u h3]
    show Ucol h (Nexp h u + (14 * h - u - 2)) (h - 1) = _
    have hn : Nexp h u + (14 * h - u - 2) = h * 25 + (h - 1) := by rw [Nexp_eq]; omega
    rw [hn]
    unfold Ucol
    rw [(divmod h 25 (h - 1) (by omega)).1, (divmod h 25 (h - 1) (by omega)).2,
      Nat.mod_eq_of_lt (show h - 1 < h by omega), Nat.div_eq_of_lt (show h - 1 < h by omega),
      ite_eq_left rfl, bb_25]
    simp
  have habs : |stateU h u l0 j0| = (alpha h : ℝ) ^ 25 := by
    rw [hentry, abs_neg, abs_of_pos (by have := alpha_pos h; positivity)]
  have h4 : (4 : ℝ) ^ Nexp h u < (alpha h : ℝ) ^ 25 := by
    rw [alpha_real, ← pow_mul, show (4 : ℝ) = 2 ^ 2 by norm_num, ← pow_mul]
    apply pow_lt_pow_right₀ (by norm_num)
    rw [Nexp_eq]; omega
  have hfr : (alpha h : ℝ) ^ 25 ≤ frob (stateU h u) := habs ▸ abs_le_frob _ l0 j0
  refine ⟨⟨l0, j0, habs⟩, h4, h4.trans_le hfr, fun β hβ0 hβ4 => ?_⟩
  calc β ^ Nexp h u ≤ (4 : ℝ) ^ Nexp h u := pow_le_pow_left₀ hβ0 hβ4.le _
    _ < frob (stateU h u) := h4.trans_le hfr

/-! ## The common comparison -/

lemma eval_PQ (h : ℕ) (q : ℝ) :
    (QR h).eval q = (∑ i ∈ Finset.range 7, ((alpha h : ℝ) * q ^ h) ^ i) *
        (1 - ((alpha h : ℝ) * q ^ h) ^ 9) ∧
    (PR h).eval q = (1 + q + ∑ i ∈ Finset.Ico 2 h, (2 : ℝ) ^ (i - 1) * q ^ i) *
        (∑ i ∈ Finset.range 7, ((alpha h : ℝ) * q ^ h) ^ i) *
        (∑ i ∈ Finset.range 9, ((alpha h : ℝ) * q ^ h) ^ i) +
      q * (((alpha h : ℝ) * q ^ h) ^ 6 * (∑ i ∈ Finset.range 9, ((alpha h : ℝ) * q ^ h) ^ i) +
        ((alpha h : ℝ) * q ^ h) ^ 8 * (∑ i ∈ Finset.range 7, ((alpha h : ℝ) * q ^ h) ^ i)) := by
  constructor
  · simp [QR, Qpoly, Gsum, Tpoly, Polynomial.map_sum, eval_finsetSum]
  · simp [PR, Ppoly, Apoly, Gsum, Tpoly, Polynomial.map_sum, eval_finsetSum]

lemma geom_bounds (t : ℝ) (j : ℕ) (hj : 1 ≤ j) (t0 : 0 ≤ t) (t1 : t ≤ 1) :
    1 ≤ ∑ i ∈ Finset.range j, t ^ i ∧ ∑ i ∈ Finset.range j, t ^ i ≤ j := by
  constructor
  · calc (1 : ℝ) = t ^ 0 := by simp
      _ ≤ ∑ i ∈ Finset.range j, t ^ i :=
        Finset.single_le_sum (f := fun i => t ^ i) (fun i _ => by positivity)
          (Finset.mem_range.mpr (by omega))
  · calc ∑ i ∈ Finset.range j, t ^ i ≤ ∑ i ∈ Finset.range j, (1 : ℝ) :=
          Finset.sum_le_sum fun i _ => pow_le_one₀ t0 t1
      _ = j := by simp

/-- At `0 < q < 1/4`: `Q(q) > 0` and `1 < P(q)/Q(q) < 2`. -/
lemma PQ_bounds (h : ℕ) (h3 : 3 ≤ h) (q : ℝ) (hq : 0 < q) (hq4 : q < 1 / 4) :
    0 < (QR h).eval q ∧ 1 < (PR h).eval q / (QR h).eval q ∧
      (PR h).eval q / (QR h).eval q < 2 := by
  obtain ⟨eQ, eP⟩ := eval_PQ h q
  set t := (alpha h : ℝ) * q ^ h with ht
  set G7 := ∑ i ∈ Finset.range 7, t ^ i
  set G9 := ∑ i ∈ Finset.range 9, t ^ i
  set S := ∑ i ∈ Finset.Ico 2 h, (2 : ℝ) ^ (i - 1) * q ^ i
  have t0 : 0 < t := by rw [ht]; have := alpha_pos h; positivity
  have t16 : t ≤ 1 / 16 := by
    rw [ht, alpha_real]
    have hqh : q ^ h ≤ (1 / 4) ^ h := pow_le_pow_left₀ hq.le hq4.le h
    obtain ⟨k, rfl⟩ : ∃ k, h = k + 3 := ⟨h - 3, by omega⟩
    calc (2 : ℝ) ^ (k + 3 - 1) * q ^ (k + 3) ≤ (2 : ℝ) ^ (k + 3 - 1) * (1 / 4) ^ (k + 3) :=
          mul_le_mul_of_nonneg_left hqh (by positivity)
      _ = (1 / 16) * (1 / 2) ^ k := by
          rw [show k + 3 - 1 = k + 2 by omega, pow_add, pow_add]
          rw [show (1 / 4 : ℝ) ^ k = (1 / 2) ^ k * (1 / 2) ^ k by rw [← mul_pow]; norm_num]
          rw [show (2 : ℝ) ^ k = ((1 / 2) ^ k)⁻¹ by rw [one_div, inv_pow, inv_inv]]
          field_simp
          norm_num
      _ ≤ 1 / 16 := by
          have : (1 / 2 : ℝ) ^ k ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
          linarith
  obtain ⟨g7a, g7b⟩ := geom_bounds t 7 (by norm_num) t0.le (by linarith)
  obtain ⟨g9a, g9b⟩ := geom_bounds t 9 (by norm_num) t0.le (by linarith)
  have hS0 : 0 ≤ S := Finset.sum_nonneg fun i _ => by positivity
  have hS : S ≤ 1 / 4 := by
    have hrw : S = (1 / 2) * ∑ i ∈ Finset.Ico 2 h, (2 * q) ^ i := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i hi
      have hi2 : 2 ≤ i := (Finset.mem_Ico.mp hi).1
      rw [mul_pow, show (2 : ℝ) ^ i = 2 * 2 ^ (i - 1) by
        rw [← pow_succ', show i - 1 + 1 = i by omega]]
      ring
    have hg := geom_sum_Ico_le_of_lt_one (m := 2) (n := h) (x := 2 * q) (by positivity)
      (by linarith)
    rw [hrw]
    have h2q : (2 * q) ^ 2 / (1 - 2 * q) ≤ 1 / 2 := by
      rw [div_le_iff₀ (by linarith)]; nlinarith
    linarith
  have hQ : (QR h).eval q = G7 * G9 * (1 - t) := by
    rw [eQ, ← mul_neg_geom_sum t 9]; ring
  have hQpos : 0 < (QR h).eval q := by
    rw [hQ]; apply mul_pos (mul_pos (by linarith) (by linarith)); linarith
  refine ⟨hQpos, ?_, ?_⟩
  · rw [one_lt_div hQpos, eP, hQ]
    have h1 : 0 < G7 * G9 := mul_pos (by linarith) (by linarith)
    have h2 : 0 ≤ q * (t ^ 6 * G9 + t ^ 8 * G7) := by positivity
    nlinarith
  · rw [div_lt_iff₀ hQpos, eP, hQ]
    have h1 : 1 ≤ G7 * G9 := by nlinarith
    have t6 : t ^ 6 ≤ t := pow_le_of_le_one t0.le (by linarith) (by norm_num)
    have t8 : t ^ 8 ≤ t := pow_le_of_le_one t0.le (by linarith) (by norm_num)
    have h2 : q * (t ^ 6 * G9 + t ^ 8 * G7) ≤ 1 / 4 * (t * 9 + t * 7) := by
      apply mul_le_mul hq4.le _ (by positivity) (by norm_num)
      apply add_le_add
      · exact mul_le_mul t6 g9b (by linarith) t0.le
      · exact mul_le_mul t8 g7b (by linarith) t0.le
    have hA : 1 + q + S ≤ 3 / 2 := by linarith
    nlinarith

/-! ## The contact lattice -/

section Lattice
variable (h u L : ℕ)

lemma mem_of_g (h3 : 3 ≤ h) (hL : 15 * h ≤ L) (g : ℝ[X]) (hg : g.natDegree ≤ L - 15 * h) :
    (g * PR h, g * QR h) ∈ kernelK h (42 * h + u) L := by
  refine ⟨?_, ?_, ?_⟩
  · have := natDegree_mul_le (p := g) (q := PR h)
    rw [natDegree_PR h h3] at this; show (g * PR h).natDegree ≤ L; omega
  · have := natDegree_mul_le (p := g) (q := QR h)
    rw [natDegree_QR h (by omega)] at this; show (g * QR h).natDegree ≤ L; omega
  · unfold Contact
    have : g * QR h * Hpoly h (42 * h + u) - g * PR h = g * (QR h * Hpoly h (42 * h + u) - PR h) := by
      ring
    show X ^ (42 * h + u) ∣ g * QR h * Hpoly h (42 * h + u) - g * PR h
    rw [this]
    exact dvd_mul_of_dvd_right (QH_dvd h _ (by omega)) _

lemma exists_g (h3 : 3 ≤ h) (hL : 15 * h ≤ L) (hLM : L + 15 * h < 42 * h + u)
    (R : ℝ[X] × ℝ[X]) (hR : R ∈ kernelK h (42 * h + u) L) :
    ∃ g : ℝ[X], g.natDegree ≤ L - 15 * h ∧ R = (g * PR h, g * QR h) := by
  obtain ⟨h1, h2, h3'⟩ := hR
  have hc : X ^ (42 * h + u) ∣ PR h * R.2 - QR h * R.1 := by
    have e := QH_dvd h (42 * h + u) (by omega)
    have : PR h * R.2 - QR h * R.1 =
        QR h * (R.2 * Hpoly h (42 * h + u) - R.1) - R.2 * (QR h * Hpoly h (42 * h + u) - PR h) := by
      ring
    rw [this]
    exact dvd_sub (dvd_mul_of_dvd_right h3' _) (dvd_mul_of_dvd_right e _)
  have hzero : PR h * R.2 - QR h * R.1 = 0 := by
    by_contra hne
    have d1 := natDegree_mul_le (p := PR h) (q := R.2)
    have d2 := natDegree_mul_le (p := QR h) (q := R.1)
    have d3 := natDegree_sub_le (PR h * R.2) (QR h * R.1)
    rw [natDegree_PR h h3] at d1
    rw [natDegree_QR h (by omega)] at d2
    have := natDegree_le_of_dvd hc hne
    rw [natDegree_X_pow] at this
    omega
  have hdvd : QR h ∣ R.2 :=
    (isCoprime_QR_PR h h3).dvd_of_dvd_mul_left ⟨R.1, by linear_combination hzero⟩
  obtain ⟨g, hg⟩ := hdvd
  have hQ0 := QR_ne_zero h (by omega)
  have h1' : R.1 = g * PR h := by
    have : QR h * (R.1 - g * PR h) = 0 := by rw [hg] at hzero; linear_combination -hzero
    rcases mul_eq_zero.mp this with h0 | h0
    · exact absurd h0 hQ0
    · linear_combination h0
  refine ⟨g, ?_, ?_⟩
  · by_cases hg0 : g = 0
    · rw [hg0]; simp
    · have := natDegree_mul hQ0 hg0
      rw [← hg, natDegree_QR h (by omega)] at this
      omega
  · rw [Prod.ext_iff]; exact ⟨h1', by rw [hg]; ring⟩

lemma pair_sum (n : ℕ) (c : Fin n → ℝ) :
    ∑ j, c j • shiftRow h j = ((∑ j : Fin n, C (c j) * X ^ (j : ℕ)) * PR h,
      (∑ j : Fin n, C (c j) * X ^ (j : ℕ)) * QR h) := by
  rw [Prod.ext_iff]
  simp only [Prod.fst_sum, Prod.snd_sum, Prod.smul_fst, Prod.smul_snd, shiftRow, smul_eq_C_mul,
    Finset.sum_mul]
  constructor <;> apply Finset.sum_congr rfl <;> intro j _ <;> ring

lemma coeff_fin_sum (n : ℕ) (c : Fin n → ℝ) (j : Fin n) :
    (∑ j' : Fin n, C (c j') * X ^ (j' : ℕ)).coeff j = c j := by
  rw [finsetSum_coeff, Finset.sum_eq_single j]
  · simp
  · intro j' _ hj'
    rw [coeff_C_mul_X_pow, ite_eq_right]
    intro hc; exact hj' (Fin.ext hc.symm)
  · intro hc; exact absurd (Finset.mem_univ j) hc

lemma g_as_sum (n : ℕ) (g : ℝ[X]) (hg : g.natDegree < n) :
    g = ∑ j : Fin n, C (g.coeff j) * X ^ (j : ℕ) := by
  conv_lhs => rw [as_sum_range' g n hg]
  rw [← Fin.sum_univ_eq_sum_range (fun i => (monomial i) (g.coeff i)) n]
  apply Finset.sum_congr rfl
  intro j _
  rw [C_mul_X_pow_eq_monomial]

lemma shift_linIndep (hh : 0 < h) : LinearIndependent ℝ (fun j : Fin (L - 15 * h + 1) => shiftRow h j) := by
  rw [Fintype.linearIndependent_iff]
  intro c hc j
  rw [pair_sum, Prod.ext_iff] at hc
  have h2 := hc.2
  simp only [Prod.snd_zero] at h2
  have hG : ∑ j : Fin (L - 15 * h + 1), C (c j) * X ^ (j : ℕ) = 0 :=
    (mul_eq_zero.mp h2).resolve_right (QR_ne_zero h hh)
  have := coeff_fin_sum _ c j
  rw [hG, coeff_zero] at this
  exact this.symm

lemma shift_mem (h3 : 3 ≤ h) (hL : 15 * h ≤ L) (j : ℕ) (hj : j ≤ L - 15 * h) :
    shiftRow h j ∈ kernelK h (42 * h + u) L :=
  mem_of_g h u L h3 hL (X ^ j) (by rw [natDegree_X_pow]; exact hj)

lemma shift_int (j : ℕ) : IsIntRow (shiftRow h j) :=
  ⟨X ^ j * Ppoly h, X ^ j * Qpoly h, by simp [shiftRow, PR, QR]⟩

lemma shift_height (h3 : 3 ≤ h) (j : ℕ) : HeightLE (shiftRow h j) (9 * (alpha h : ℝ) ^ 15) := by
  intro i
  have ha : (1 : ℝ) ≤ (alpha h : ℝ) ^ 15 := one_le_pow₀ (by exact_mod_cast alpha_pos h)
  simp only [shiftRow, coeff_X_pow_mul', PR, QR, coeff_map, eq_intCast]
  split_ifs
  · constructor
    · obtain ⟨p0, p1⟩ := height_Ppoly h (i - j) h3
      rw [abs_of_nonneg (by exact_mod_cast p0)]
      exact_mod_cast p1
    · have := height_Qpoly h (i - j) (by omega)
      have h' : |((Qpoly h).coeff (i - j) : ℝ)| ≤ (alpha h : ℝ) ^ 15 := by exact_mod_cast this
      linarith
  · simp

lemma kernel_eq_span (h3 : 3 ≤ h) (hL : 15 * h ≤ L) (hLM : L + 15 * h < 42 * h + u) :
    kernelK h (42 * h + u) L =
      Submodule.span ℝ (Set.range fun j : Fin (L - 15 * h + 1) => shiftRow h j) := by
  apply le_antisymm
  · intro R hR
    obtain ⟨g, hg, rfl⟩ := exists_g h u L h3 hL hLM R hR
    rw [g_as_sum (L - 15 * h + 1) g (by omega), ← pair_sum]
    exact Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨j, rfl⟩)
  · rw [Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    exact shift_mem h u L h3 hL j (by have := j.isLt; omega)

lemma int_quot (hh : 0 < h) (B : ℤ[X]) (g : ℝ[X]) (hB : B.map (Int.castRingHom ℝ) = g * QR h) :
    ∃ G : ℤ[X], G.map (Int.castRingHom ℝ) = g := by
  have hQ0 : (QR h).coeff 0 = 1 := by
    rw [QR, coeff_map, coeff_zero_eq_eval_zero, Qpoly_eval_zero h hh]; simp
  have key : ∀ n, g.coeff n ∈ Set.range (Int.castRingHom ℝ) := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      choose! z hz using ih
      have hc := congrArg (fun p => p.coeff n) hB
      simp only [coeff_map, coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk,
        Finset.sum_range_succ, Nat.sub_self, hQ0, mul_one] at hc
      refine ⟨B.coeff n - ∑ k ∈ Finset.range n, z k * (Qpoly h).coeff (n - k), ?_⟩
      simp only [eq_intCast, Int.cast_sub, Int.cast_sum, Int.cast_mul] at hc ⊢
      rw [hc]
      have : ∑ k ∈ Finset.range n, ((z k : ℤ) : ℝ) * ((Qpoly h).coeff (n - k) : ℝ) =
          ∑ k ∈ Finset.range n, g.coeff k * (QR h).coeff (n - k) := by
        apply Finset.sum_congr rfl
        intro k hk
        rw [← hz k (Finset.mem_range.mp hk), QR, coeff_map]; simp
      rw [this]; ring
  obtain ⟨G, hG⟩ := (Polynomial.lifts_iff_coeff_lifts g).mpr key
  exact ⟨G, hG⟩

lemma comparison (h3 : 3 ≤ h) (hL : 15 * h ≤ L) (hLM : L + 15 * h < 42 * h + u)
    (q : ℝ) (hq : 0 < q) (hq4 : q < 1 / 4) (R : ℝ[X] × ℝ[X]) (hR : R ∈ kernelK h (42 * h + u) L)
    (hne : R.1.eval q ≠ 0 ∨ R.2.eval q ≠ 0) :
    R.2.eval q ≠ 0 ∧ R.1.eval q / R.2.eval q = (PR h).eval q / (QR h).eval q := by
  obtain ⟨g, -, rfl⟩ := exists_g h u L h3 hL hLM R hR
  have hQ := (PQ_bounds h h3 q hq hq4).1
  simp only [eval_mul] at hne ⊢
  have hg : g.eval q ≠ 0 := by
    rintro hg; rw [hg] at hne; simp at hne
  exact ⟨mul_ne_zero hg hQ.ne', mul_div_mul_left _ _ hg⟩

lemma adjoin (h3 : 3 ≤ h) (hL : 15 * h ≤ L) (hLM : L + 15 * h < 42 * h + u)
    (x D : ℕ) (hD : 0 < D) (hxD : Nat.Coprime x D) (hq : 0 < (x : ℝ) / D) (hq4 : (x : ℝ) / D < 1 / 4)
    (R : ℝ[X] × ℝ[X]) (hR : R ∈ kernelK h (42 * h + u) L) (hint : IsIntRow R)
    (h1 : R.1.eval ((x : ℝ) / D) = 0) (h2 : R.2.eval ((x : ℝ) / D) = 0) :
    ∃ R' ∈ kernelK h (42 * h + u) L, IsIntRow R' ∧
      (C (D : ℝ) * X - C (x : ℝ)) * R'.1 = X * R.1 ∧
      (C (D : ℝ) * X - C (x : ℝ)) * R'.2 = X * R.2 ∧
      (∃ g : ℝ[X], R'.1 = g * PR h ∧ R'.2 = g * QR h) ∧
      ((R'.1.eval ((x : ℝ) / D) ≠ 0 ∨ R'.2.eval ((x : ℝ) / D) ≠ 0) →
        R'.2.eval ((x : ℝ) / D) ≠ 0 ∧
        R'.1.eval ((x : ℝ) / D) / R'.2.eval ((x : ℝ) / D) =
          (PR h).eval ((x : ℝ) / D) / (QR h).eval ((x : ℝ) / D)) := by
  set q : ℝ := (x : ℝ) / D with hqdef
  obtain ⟨g, hgdeg, rfl⟩ := exists_g h u L h3 hL hLM R hR
  obtain ⟨A, B, hAB⟩ := hint
  have hB : B.map (Int.castRingHom ℝ) = g * QR h := (congrArg Prod.snd hAB).symm
  obtain ⟨G, hG⟩ := int_quot h (by omega) B g hB
  have hQpos := (PQ_bounds h h3 q hq hq4).1
  have hgq : g.eval q = 0 := by
    simp only [eval_mul] at h2
    rcases mul_eq_zero.mp h2 with h0 | h0
    · exact h0
    · exact absurd h0 hQpos.ne'
  have hDq : (D : ℚ) ≠ 0 := by exact_mod_cast hD.ne'
  have hGq : (G.map (Int.castRingHom ℚ)).IsRoot ((x : ℚ) / D) := by
    have hcast : (((G.map (Int.castRingHom ℚ)).eval ((x : ℚ) / D) : ℚ) : ℝ) = g.eval q := by
      have e1 : G.map (Int.castRingHom ℝ) = (G.map (Int.castRingHom ℚ)).map (Rat.castHom ℝ) := by
        rw [Polynomial.map_map]; congr 1
      rw [← hG, e1, hqdef, show (x : ℝ) / D = Rat.castHom ℝ ((x : ℚ) / D) by simp,
        Polynomial.eval_map (p := G.map (Int.castRingHom ℚ)), Polynomial.eval₂_at_apply]
      rfl
    rw [IsRoot, ← Rat.cast_eq_zero (α := ℝ), hcast, hgq]
  have hlin : (C (D : ℤ) * X - C (x : ℤ)).map (Int.castRingHom ℚ) =
      C (D : ℚ) * (X - C ((x : ℚ) / D)) := by
    rw [mul_sub, ← C_mul, mul_div_cancel₀ _ hDq]
    simp
  have hdvdQ : (C (D : ℤ) * X - C (x : ℤ)).map (Int.castRingHom ℚ) ∣ G.map (Int.castRingHom ℚ) := by
    rw [hlin]
    exact (isUnit_C.mpr (Ne.isUnit hDq)).mul_left_dvd.mpr (dvd_iff_isRoot.mpr hGq)
  have hprim : (C (D : ℤ) * X - C (x : ℤ)).IsPrimitive := by
    intro r hr
    rw [C_dvd_iff_dvd_coeff] at hr
    have hr1 := hr 1
    have hr0 := hr 0
    simp at hr1 hr0
    have : r.natAbs ∣ Nat.gcd x D :=
      Nat.dvd_gcd (by simpa using Int.natAbs_dvd_natAbs.mpr hr0)
        (by simpa using Int.natAbs_dvd_natAbs.mpr hr1)
    rw [Nat.Coprime.gcd_eq_one hxD, Nat.dvd_one] at this
    exact Int.isUnit_iff_natAbs_eq.mpr this
  obtain ⟨G', hG'⟩ := (IsPrimitive.Int.dvd_iff_map_cast_dvd_map_cast _ _ hprim).mpr hdvdQ
  set g' : ℝ[X] := G'.map (Int.castRingHom ℝ) with hg'
  have hgfac : g = (C (D : ℝ) * X - C (x : ℝ)) * g' := by
    rw [← hG, hG', hg']; simp
  have hdeg' : (X * g').natDegree ≤ L - 15 * h := by
    by_cases h0 : g' = 0
    · rw [h0]; simp
    · rw [natDegree_X_mul h0]
      have hlin0 : C (D : ℝ) * X - C (x : ℝ) ≠ 0 := by
        intro hc
        have := congrArg (fun p => p.coeff 1) hc
        simp at this; omega
      have := natDegree_mul hlin0 h0
      rw [← hgfac, natDegree_sub_C, natDegree_C_mul_X _ (by exact_mod_cast hD.ne')] at this
      omega
  have hmem := mem_of_g h u L h3 hL (X * g') hdeg'
  refine ⟨(X * g' * PR h, X * g' * QR h), hmem,
    ⟨X * G' * Ppoly h, X * G' * Qpoly h, by simp [hg', PR, QR]⟩, ?_, ?_, ⟨X * g', rfl, rfl⟩,
    comparison h u L h3 hL hLM q hq hq4 _ hmem⟩
  · show _ = X * (g * PR h); rw [hgfac]; ring
  · show _ = X * (g * QR h); rw [hgfac]; ring

theorem lattice_facts (h3 : 3 ≤ h) (hL : 15 * h ≤ L) (hLM : L + 15 * h < 42 * h + u) (H : ℝ)
    (hH : 9 * (alpha h : ℝ) ^ 15 ≤ H) : LatticeFacts h u L H := by
  have hspan := kernel_eq_span h u L h3 hL hLM
  have hS : ∀ H' : ℝ, 9 * (alpha h : ℝ) ^ 15 ≤ H' →
      spanS h (42 * h + u) L H' = kernelK h (42 * h + u) L := by
    intro H' hH'
    apply le_antisymm
    · exact Submodule.span_le.mpr fun R hR => hR.1
    · rw [hspan, Submodule.span_le]
      rintro _ ⟨j, rfl⟩
      apply Submodule.subset_span
      refine ⟨shift_mem h u L h3 hL j (by have := j.isLt; omega), shift_int h j, fun i => ?_⟩
      obtain ⟨a1, a2⟩ := shift_height h h3 j i
      exact ⟨a1.trans hH', a2.trans hH'⟩
  have hfin : Module.finrank ℝ (kernelK h (42 * h + u) L) = L - 15 * h + 1 := by
    rw [hspan, finrank_span_eq_card (shift_linIndep h L (by omega)), Fintype.card_fin]
  have hH0 : 0 ≤ H := le_trans (by positivity) hH
  refine ⟨hS H hH, hfin, ?_, ?_, shift_linIndep h L (by omega), hspan, ?_, ?_, ?_⟩
  · intro F V hF h1 h2
    have hFH : 9 * (alpha h : ℝ) ^ 15 ≤ F * H := hH.trans (le_mul_of_one_le_left hH0 hF)
    have hV : V = kernelK h (42 * h + u) L :=
      le_antisymm (h2.trans (hS (F * H) hFH).le) ((hS H hH).ge.trans h1)
    exact ⟨hV, hV ▸ hfin⟩
  · intro j hj
    exact ⟨shift_mem h u L h3 hL j hj, shift_int h j, shift_height h h3 j⟩
  · intro R hR hint
    obtain ⟨g, hg, rfl⟩ := exists_g h u L h3 hL hLM R hR
    obtain ⟨A, B, hAB⟩ := hint
    obtain ⟨G, hG⟩ := int_quot h (by omega) B g (congrArg Prod.snd hAB).symm
    refine ⟨fun j => G.coeff j, ?_⟩
    rw [pair_sum]
    have hcoef : ∀ j : Fin (L - 15 * h + 1), ((G.coeff j : ℤ) : ℝ) = g.coeff j := by
      intro j; rw [← hG, coeff_map]; simp
    simp only [hcoef]
    rw [← g_as_sum (L - 15 * h + 1) g (by omega)]
  · intro q hq hq4
    obtain ⟨-, b1, b2⟩ := PQ_bounds h h3 q hq hq4
    exact ⟨b1, b2, fun R hR hne => comparison h u L h3 hL hLM q hq hq4 R hR hne⟩
  · intro x D hD hxD hq hq4 R hR hint h1 h2
    exact adjoin h u L h3 hL hLM x D hD hxD hq hq4 R hR hint h1 h2

end Lattice

theorem poly_facts (h u : ℕ) (h3 : 3 ≤ h) (hu : u ≤ 41) : PolyFacts h u := by
  have h2 : 2 ≤ h := by omega
  have hratio : ∀ i, i < 62 * h →
      coeffC h (i + 1) / coeffC h i = 1 ∨ coeffC h (i + 1) / coeffC h i = 2 := by
    intro i hi
    rw [coeffC_eq h _ h2, coeffC_eq h _ h2]
    exact ratio_of_step _ _ (fZ_pos h i h2) (fZ_step h i h3 hi)
  refine ⟨isCoprime_PQ h h3, Qpoly_eval_zero h (by omega), natDegree_Qpoly h (by omega),
    natDegree_Ppoly h h3, fun i => ⟨?_, ?_⟩, ?_, fun i hi => hratio i (by omega), hratio, ?_⟩
  · obtain ⟨p0, p1⟩ := height_Ppoly h i h3
    rw [abs_of_nonneg (by exact_mod_cast p0)]
    exact_mod_cast p1
  · have := height_Qpoly h i (by omega)
    have h' : |((Qpoly h).coeff i : ℝ)| ≤ (alpha h : ℝ) ^ 15 := by exact_mod_cast this
    have : (0 : ℝ) ≤ (alpha h : ℝ) ^ 15 := by positivity
    linarith
  · rw [coeffC_eq h 0 h2]
    simp [fZ, aco]
  · rw [coeffC_eq h _ h2, coeffC_eq h _ h2, fZ_62 h h3]
    have : (fZ h (62 * h) : ℚ) ≠ 0 := by exact_mod_cast (fZ_pos h _ h2).ne'
    push_cast; field_simp

theorem part1 (h u : ℕ) (h3 : 3 ≤ h) (hu : u ≤ 41) :
    PolyFacts h u ∧ HankelFacts h u ∧ (27 + 2 * u < h → UnweightedFailure h u) ∧
    ∀ L : ℕ, 15 * h ≤ L → L + 15 * h < 42 * h + u →
      ∀ H : ℝ, 9 * (alpha h : ℝ) ^ 15 ≤ H → LatticeFacts h u L H :=
  ⟨poly_facts h u h3 hu, hankel_facts h u h3 hu, unweighted_failure h u h3,
    fun L hL hLM H hH => lattice_facts h u L h3 hL hLM H hH⟩

/-! ## The coupled-scale family -/

lemma pow_ge_sq (n : ℕ) (hn : 13 ≤ n) : 16 * (n + 6) ^ 2 ≤ 2 ^ n := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n hn ih => rw [pow_succ 2 n]; nlinarith

lemma Mfam_spec (n : ℕ) :
    16 * 2 ^ n ≤ Mfam n * (n + 6) ∧ Mfam n * (n + 6) < 16 * 2 ^ n + (n + 6) := by
  have hpos : (0:ℚ) < (n:ℚ) + 6 := by positivity
  have h1 := Nat.le_ceil ((16 * 2 ^ n : ℚ) / (n + 6))
  have h2 := Nat.ceil_lt_add_one (show (0:ℚ) ≤ (16 * 2 ^ n : ℚ) / (n + 6) by positivity)
  unfold Mfam
  set c := ⌈(16 * 2 ^ n : ℚ) / (n + 6)⌉₊
  rw [div_le_iff₀ hpos] at h1
  have h2' : (c : ℚ) * (n + 6) < 16 * 2 ^ n + (n + 6) := by
    have := (lt_div_iff₀ hpos).mp (show (c:ℚ) - 1 < (16 * 2 ^ n : ℚ) / (n + 6) by linarith)
    linarith [show ((c:ℚ) - 1) * (n + 6) = c * (n + 6) - (n + 6) by ring]
  constructor
  · exact_mod_cast h1
  · exact_mod_cast h2'

lemma Mfam_le (m : ℕ) (hm : 10 ≤ m) : Mfam m ≤ 2 ^ m := by
  obtain ⟨-, h2⟩ := Mfam_spec m
  by_contra hc
  push Not at hc
  have : (2 ^ m + 1) * (m + 6) ≤ Mfam m * (m + 6) := Nat.mul_le_mul_right _ hc
  have h3 : 2 ^ m * 16 ≤ 2 ^ m * (m + 6) := Nat.mul_le_mul (le_refl _) (by omega)
  nlinarith

lemma qfam_bounds (n : ℕ) : 0 < qfam n ∧ qfam n < 1 / 4 := by
  unfold qfam
  set k := Nat.log 2 (3 ^ (n + 6))
  have hk : 2 ^ k ≤ 3 ^ (n + 6) := Nat.pow_log_le_self 2 (by positivity)
  have hk2 : 2 ≤ k := by
    by_contra hc
    have : 3 ^ (n + 6) < 2 ^ (k + 1) := Nat.lt_pow_succ_log_self (by norm_num) _
    have h4 : 2 ^ (k + 1) ≤ 2 ^ 2 := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h5 : 3 ^ 6 ≤ 3 ^ (n + 6) := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hne : 2 ^ k ≠ 3 ^ (n + 6) := by
    intro hc
    have h1 : 2 ^ k % 2 = 0 := by
      rw [show k = (k - 1) + 1 by omega, pow_succ]; simp
    have h2 : 3 ^ (n + 6) % 2 = 1 := by rw [Nat.pow_mod]; simp
    omega
  have h4 : 4 * 2 ^ (k - 2) < 3 ^ (n + 6) := by
    calc 4 * 2 ^ (k - 2) = 2 ^ k := by
          rw [show k = (k - 2) + 2 by omega, pow_add]; norm_num; ring
      _ < _ := lt_of_le_of_ne hk hne
  have h4' : (4:ℝ) * 2 ^ (k - 2) < 3 ^ (n + 6) := by exact_mod_cast h4
  refine ⟨by positivity, ?_⟩
  rw [div_lt_iff₀ (by positivity)]
  linarith

lemma logb23 : 3 / 2 ≤ Real.logb 2 3 := by
  have hl2 : 0 < Real.log 2 := Real.log_pos one_lt_two
  rw [Real.logb, le_div_iff₀ hl2]
  have : Real.log 8 ≤ Real.log 9 := Real.log_le_log (by norm_num) (by norm_num)
  rw [show (8:ℝ) = 2 ^ 3 by norm_num, show (9:ℝ) = 3 ^ 2 by norm_num, Real.log_pow,
    Real.log_pow] at this
  push_cast at this; linarith

theorem family (Δ : ℕ → ℕ) (H : ℕ → ℝ) (hyp : FamilyHyp Δ H) :
    ∀ᶠ n in atTop,
      3 ≤ hfam n ∧ ufam n ≤ 41 ∧ 42 * hfam n + ufam n = Mfam n ∧
      15 * hfam n ≤ Lfam Δ n ∧ Lfam Δ n + 15 * hfam n < Mfam n ∧
      9 * (alpha (hfam n) : ℝ) ^ 15 ≤ H n ∧ 27 + 2 * ufam n < hfam n ∧
      PolyFacts (hfam n) (ufam n) ∧ HankelFacts (hfam n) (ufam n) ∧
      UnweightedFailure (hfam n) (ufam n) ∧
      LatticeFacts (hfam n) (ufam n) (Lfam Δ n) (H n) ∧
      0 < qfam n ∧ qfam n < 1 / 4 ∧
      1 < (PR (hfam n)).eval (qfam n) / (QR (hfam n)).eval (qfam n) ∧
      (PR (hfam n)).eval (qfam n) / (QR (hfam n)).eval (qfam n) < 2 := by
  obtain ⟨hH, hδ, hHo⟩ := hyp
  have hδ' := hδ.bound (show (0:ℝ) < 1 / 64 by norm_num)
  have hHo' := hHo.bound (show (0:ℝ) < 1 / 16 by norm_num)
  filter_upwards [hδ', hHo', eventually_ge_atTop 13] with n hδn hHn hn13
  obtain ⟨hM1, hM2⟩ := Mfam_spec n
  have hsq := pow_ge_sq n hn13
  have hM256 : 256 * (n + 6) ≤ Mfam n := by
    have : 256 * (n + 6) * (n + 6) ≤ Mfam n * (n + 6) := by nlinarith
    exact Nat.le_of_mul_le_mul_right this (by omega)
  have hm0 : (0:ℝ) ≤ (Mfam n : ℝ) := by positivity
  rw [Real.norm_eq_abs, Real.norm_eq_abs, Nat.abs_cast, Nat.abs_cast] at hδn
  have hδnat : 64 * Δ n ≤ Mfam n := by
    have : (64:ℝ) * (Δ n) ≤ Mfam n := by linarith
    exact_mod_cast this
  have hh3 : 3 ≤ hfam n := by unfold hfam; omega
  have hu41 : ufam n ≤ 41 := by unfold ufam hfam; omega
  have hMeq : 42 * hfam n + ufam n = Mfam n := by unfold ufam hfam; omega
  have hsL : 15 * hfam n ≤ Lfam Δ n := by unfold Lfam hfam; omega
  have hLM : Lfam Δ n + 15 * hfam n < Mfam n := by unfold Lfam hfam; omega
  have hhu : 27 + 2 * ufam n < hfam n := by unfold ufam hfam; omega
  -- `9 alpha^15 <= H`
  rw [Real.norm_eq_abs, Real.norm_eq_abs,
    abs_of_nonneg (by positivity : (0:ℝ) ≤ (Mfam n : ℝ) * ((n:ℝ) + 6))] at hHn
  have hlog3 : Real.logb 2 ((3:ℝ) ^ (n + 6)) = ((n:ℝ) + 6) * Real.logb 2 3 := by
    rw [Real.logb_pow]; push_cast; ring
  rw [hlog3] at hHn
  obtain ⟨hH1, -⟩ := abs_le.mp hHn
  have hL3a := logb23
  set lH := Real.logb 2 (H n) with hlH
  have hd19 : (19:ℝ) ≤ (n:ℝ) + 6 := by
    have : (13:ℝ) ≤ n := by exact_mod_cast hn13
    linarith
  have hmd : 0 ≤ (Mfam n : ℝ) * ((n:ℝ) + 6) := by positivity
  have hlH1 : 5 / 16 * ((Mfam n : ℝ) * ((n:ℝ) + 6)) ≤ lH := by
    nlinarith [mul_le_mul_of_nonneg_left hL3a hmd]
  have h15 : (15 * hfam n : ℝ) ≤ Mfam n := by
    have : 15 * hfam n ≤ Mfam n := by unfold hfam; omega
    exact_mod_cast this
  have hpow : 9 * (alpha (hfam n) : ℝ) ^ 15 ≤ (2:ℝ) ^ (15 * hfam n) := by
    rw [alpha_real, ← pow_mul, show 15 * hfam n = (hfam n - 1) * 15 + 15 by omega, pow_add]
    have : (0:ℝ) < 2 ^ ((hfam n - 1) * 15) := by positivity
    norm_num
    nlinarith
  have hHge : (2:ℝ) ^ (15 * hfam n) ≤ H n := by
    rw [← Real.rpow_logb (by norm_num : (0:ℝ) < 2) (by norm_num) (hH n), ← hlH,
      ← Real.rpow_natCast]
    apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
    push_cast
    nlinarith [mul_le_mul_of_nonneg_left hd19 hm0]
  have hHn9 : 9 * (alpha (hfam n) : ℝ) ^ 15 ≤ H n := hpow.trans hHge
  obtain ⟨P1, P2, P3, P4⟩ := part1 (hfam n) (ufam n) hh3 hu41
  obtain ⟨hq0, hq4⟩ := qfam_bounds n
  obtain ⟨-, b1, b2⟩ := PQ_bounds (hfam n) hh3 (qfam n) hq0 hq4
  exact ⟨hh3, hu41, hMeq, hsL, hLM, hHn9, hhu, P1, P2, P3 hhu,
    P4 (Lfam Δ n) hsL (by rw [hMeq]; exact hLM) (H n) hHn9, hq0, hq4, b1, b2⟩

theorem windows1 : ∃ N : ℕ, ∀ m n : ℕ, N ≤ m → m < n → 2 ^ m + (Mfam m - 1) ≤ 2 ^ n := by
  refine ⟨10, fun m n hm hmn => ?_⟩
  have h1 := Mfam_le m hm
  have h2 : 2 ^ (m + 1) ≤ 2 ^ n := Nat.pow_le_pow_right (by norm_num) hmn
  rw [pow_succ] at h2
  omega

theorem windows2 : ∃ w : ℕ → Bool, ∀ᶠ n in atTop,
    ∀ i < Mfam n - 1, w (2 ^ n + i) = transBit (hfam n) i := by
  refine ⟨fun x => transBit (hfam (Nat.log 2 x)) (x - 2 ^ Nat.log 2 x), ?_⟩
  filter_upwards [eventually_ge_atTop 10] with n hn
  intro i hi
  have h1 := Mfam_le n hn
  have hlog : Nat.log 2 (2 ^ n + i) = n := by
    rw [Nat.log_eq_iff (Or.inr ⟨by norm_num, by positivity⟩)]
    constructor
    · omega
    · rw [pow_succ]; omega
  simp only [hlog, Nat.add_sub_cancel_left]

end

/-- The claim: `statement`. -/
theorem claim : statement :=
  ⟨fun h u h3 hu => part1 h u h3 hu, fun Δ H hyp => family Δ H hyp, windows1, windows2⟩

end Collatz.L942
