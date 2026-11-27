/-
Collatz/G2Divergence/L4350_ArbitraryProfileIntegralAlignment/Proof.lean -- proof of
claim L4350.

Wiki claim: wiki/theory/g2_divergence/L4350_arbitrary_profile_integral_alignment
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* One orbit: the branch identity `2 z_(t+1) = 3^epsilon_t z_t + (1 - epsilon_t)`
  (`two_z_succ`) and the monotone, 1-Lipschitz odd count (`oddCount_mono`,
  `oddCount_le_add`).
* The clock: each local count moves by `epsilon` (`localCount_succ`), so the
  maximum moves by 0 or 1 and `P_s` is 1 or 3 (`clock_mono`, `clock_succ_le`,
  `clockStep_cases`); overlapping windows of one tape give the spread bound
  `Omega_s <= O_i(s) + T` (`count_spread`, `clock_le_localCount_add`).
* Transport: `3^epsilon lambda_(i,s+1) = P_s lambda_(i,s)` (`lam_mul_three_pow`)
  and summation of the branch identity (`transport_eq`).
* Exact valuation: vanishing defects give
  `2^m N_m = (prod_(s<m) P_s) N_0` (`pow_mul_alignN`), the product is odd and
  an odd `delta_m` makes `N_m` odd (`alignN_odd`), so `v_2(N_0) = m`
  (`exact_valuation`).
* Prefix and content: `lambda_(i,0) = 1` and the deposit expansion give
  `2^T N_0 = A x_0 + (A+B)` (`prefix_identity`); the deposit recursion gives
  `E_t >= 0` and `3^O(t) + E_t <= 3^t` (`deposit_bounds`), hence
  `|A| + |B| <= 2^T W` (`abs_coef_le`, `weight_cast`); `gcd(A,A+B) = gcd(A,B)`,
  the valuation of `g = 2^e h` and the logarithms finish
  (`primitive_height`).
* Hankel supply: adding the `mu` column to the first `m + 1` `gamma` columns
  turns the constraint rows into a matrix congruent modulo 2 to the parity
  Hankel matrix (`supplyMat_zmod`), so its determinant is odd; its adjugate
  column is an integral vector with zero first `m` defects and odd
  `delta_m = det` (`defect_supply`, `hankel_supply`).
* Normal orders over a field: `D_h != 0` is injectivity of the Hankel system
  (`hank_ne_zero_iff`); at a normal order the recurrence exists
  (`exists_recurrence`), and the first nonzero residual `e_J` makes `J + 1`
  normal, by the anti-triangular residual rows (`hank_succ_ne_zero`). With a
  last normal order one recurrence holds everywhere
  (`recurrence_of_bounded`), and over a finite field the sequence is
  eventually periodic (`eventually_periodic`).
* Cofinality: equal infinite parity tapes force equal seeds
  (`two_pow_dvd_of_eps`, `eq_of_eps`), so an eventually periodic parity tape
  repeats an orbit value and bounds the orbit (`orbit_bounded`); an unbounded
  orbit therefore has cofinal odd parity Hankel determinants
  (`hank_eps`, `hankel_cofinal_holds`).
-/
import Collatz.G2Divergence.L4350_ArbitraryProfileIntegralAlignment.Statement

namespace Collatz.L4350

open Finset

/-! ## One orbit -/

theorem orbit_succ (x0 t : ℕ) : orbit x0 (t + 1) = collatzT (orbit x0 t) := by
  unfold orbit
  rw [Function.iterate_succ_apply']

theorem eps_le_one (x0 t : ℕ) : eps x0 t ≤ 1 := by
  unfold eps
  omega

theorem oddCount_succ (x0 t : ℕ) : oddCount x0 (t + 1) = oddCount x0 t + eps x0 t := by
  unfold oddCount
  rw [Finset.sum_range_succ]

theorem oddCount_mono (x0 u d : ℕ) : oddCount x0 u ≤ oddCount x0 (u + d) := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [← add_assoc, oddCount_succ]
    omega

theorem oddCount_le_add (x0 u d : ℕ) : oddCount x0 (u + d) ≤ oddCount x0 u + d := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [← add_assoc, oddCount_succ]
    have := eps_le_one x0 (u + d)
    omega

/-- The shortcut branch identity `2 z_(t+1) = 3^epsilon_t z_t + (1 - epsilon_t)`. -/
theorem two_z_succ (x0 t : ℕ) :
    2 * (z x0 (t + 1) : ℤ) = 3 ^ eps x0 t * (z x0 t : ℤ) + (1 - (eps x0 t : ℤ)) := by
  unfold z eps
  rw [orbit_succ]
  unfold collatzT
  by_cases hx : orbit x0 t % 2 = 0
  · simp only [hx, ↓reduceIte, pow_zero, one_mul]
    push_cast
    omega
  · have h1 : orbit x0 t % 2 = 1 := by omega
    simp only [h1, one_ne_zero, ↓reduceIte, pow_one]
    push_cast
    omega

/-! ## The clock -/

section Clock

variable (x0 n : ℕ) (t : Fin (n + 1) → ℕ)

theorem localCount_succ (i : Fin (n + 1)) (s : ℕ) :
    localCount x0 n t i (s + 1) = localCount x0 n t i s + eps x0 (t i + s) := by
  unfold localCount
  rw [← add_assoc, oddCount_succ]
  have := oddCount_mono x0 (t i) s
  omega

theorem localCount_le_clock (i : Fin (n + 1)) (s : ℕ) :
    localCount x0 n t i s ≤ clock x0 n t s :=
  Finset.le_sup (f := fun i => localCount x0 n t i s) (Finset.mem_univ i)

theorem clock_mono (s : ℕ) : clock x0 n t s ≤ clock x0 n t (s + 1) :=
  Finset.sup_le fun i _ => by
    have h := localCount_le_clock x0 n t i (s + 1)
    rw [localCount_succ] at h
    omega

theorem clock_succ_le (s : ℕ) : clock x0 n t (s + 1) ≤ clock x0 n t s + 1 :=
  Finset.sup_le fun i _ => by
    rw [localCount_succ]
    have := eps_le_one x0 (t i + s)
    have := localCount_le_clock x0 n t i s
    omega

theorem clockStep_cases (s : ℕ) : clockStep x0 n t s = 1 ∨ clockStep x0 n t s = 3 := by
  unfold clockStep
  have h1 := clock_mono x0 n t s
  have h2 := clock_succ_le x0 n t s
  rcases (by omega : clock x0 n t (s + 1) - clock x0 n t s = 0 ∨
      clock x0 n t (s + 1) - clock x0 n t s = 1) with h | h <;>
    rw [h] <;> norm_num

theorem clockStep_odd (s : ℕ) : Odd (clockStep x0 n t s) := by
  rcases clockStep_cases x0 n t s with h | h <;> rw [h] <;> decide

/-- Two windows of length `s` of one tape, both starting in `[0, T]`, have
odd counts differing by at most `T`. -/
theorem count_spread (a b s T : ℕ) (ha : a ≤ T) (hb : b ≤ T) :
    oddCount x0 (b + s) - oddCount x0 b ≤ oddCount x0 (a + s) - oddCount x0 a + T := by
  rcases le_total a b with hab | hab
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hab
    have h1 := oddCount_le_add x0 (a + s) d
    have h2 := oddCount_mono x0 a d
    have h3 := oddCount_mono x0 a s
    have h4 := oddCount_mono x0 (a + d) s
    rw [show a + s + d = a + d + s by ring] at h1
    omega
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hab
    have h1 := oddCount_le_add x0 b d
    have h2 := oddCount_mono x0 (b + s) d
    have h3 := oddCount_mono x0 b s
    have h4 := oddCount_mono x0 (b + d) s
    rw [show b + s + d = b + d + s by ring] at h2
    omega

theorem clock_le_localCount_add (ht : StrictMono t) (i : Fin (n + 1)) (s : ℕ) :
    clock x0 n t s ≤ localCount x0 n t i s + t (Fin.last n) :=
  Finset.sup_le fun j _ =>
    count_spread x0 (t i) (t j) s (t (Fin.last n)) (ht.monotone (Fin.le_last i))
      (ht.monotone (Fin.le_last j))

theorem clockBounds_holds : clockBounds := by
  intro x0 _ n t _ ht s
  refine ⟨⟨clock_mono x0 n t s, clockStep_cases x0 n t s⟩, fun i => ⟨?_, ?_⟩⟩
  · exact localCount_le_clock x0 n t i s
  · have := clock_le_localCount_add x0 n t ht i s
    omega

end Clock

/-! ## Transport -/

section Transport

variable (x0 n : ℕ) (t : Fin (n + 1) → ℕ)

theorem lam_mul_three_pow (i : Fin (n + 1)) (s : ℕ) :
    lam x0 n t i (s + 1) * 3 ^ eps x0 (t i + s) = clockStep x0 n t s * lam x0 n t i s := by
  unfold lam clockStep
  rw [← pow_add, ← pow_add]
  congr 1
  have h1 := localCount_succ x0 n t i s
  have h2 := localCount_le_clock x0 n t i (s + 1)
  have h3 := localCount_le_clock x0 n t i s
  have h4 := clock_mono x0 n t s
  omega

theorem transport_eq (gamma : Fin (n + 1) → ℤ) (mu : ℤ) (s : ℕ) :
    2 * alignN x0 n t gamma mu (s + 1) =
      clockStep x0 n t s * alignN x0 n t gamma mu s + defect x0 n t gamma mu s := by
  have key : ∀ i, 2 * (gamma i * lam x0 n t i (s + 1) * (z x0 (t i + (s + 1)) : ℤ)) =
      clockStep x0 n t s * (gamma i * lam x0 n t i s * (z x0 (t i + s) : ℤ)) +
        gamma i * lam x0 n t i (s + 1) * (1 - (eps x0 (t i + s) : ℤ)) := by
    intro i
    have h1 := two_z_succ x0 (t i + s)
    have h2 := lam_mul_three_pow x0 n t i s
    rw [← add_assoc]
    linear_combination (gamma i * lam x0 n t i (s + 1)) * h1 +
      (gamma i * (z x0 (t i + s) : ℤ)) * h2
  unfold alignN defect
  rw [mul_add, Finset.mul_sum, Finset.sum_congr rfl fun i _ => key i, Finset.sum_add_distrib,
    ← Finset.mul_sum]
  ring

/-! ## Exact valuation -/

theorem not_two_dvd_of_odd {a : ℤ} (h : Odd a) : ¬((2 : ℕ) : ℤ) ∣ a := by
  rintro ⟨k, hk⟩
  obtain ⟨j, hj⟩ := h
  push_cast at hk
  omega

theorem pow_mul_alignN (gamma : Fin (n + 1) → ℤ) (mu : ℤ) (m : ℕ)
    (hm : ∀ s < m, defect x0 n t gamma mu s = 0) :
    ∀ k ≤ m, 2 ^ k * alignN x0 n t gamma mu k =
      (∏ s ∈ range k, clockStep x0 n t s) * alignN x0 n t gamma mu 0 := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ k ih =>
    intro hk
    have h1 := transport_eq x0 n t gamma mu k
    rw [hm k (by omega), add_zero] at h1
    have h2 := ih (by omega)
    rw [pow_succ, Finset.prod_range_succ]
    linear_combination 2 ^ k * h1 + clockStep x0 n t k * h2

theorem prod_clockStep_odd (k : ℕ) : Odd (∏ s ∈ range k, clockStep x0 n t s) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.prod_range_succ]
    exact ih.mul (clockStep_odd x0 n t k)

theorem alignN_odd (gamma : Fin (n + 1) → ℤ) (mu : ℤ) (m : ℕ)
    (hodd : Odd (defect x0 n t gamma mu m)) : Odd (alignN x0 n t gamma mu m) := by
  rcases Int.even_or_odd (alignN x0 n t gamma mu m) with he | ho
  · exfalso
    have h1 : Even (2 * alignN x0 n t gamma mu (m + 1)) := even_two_mul _
    rw [transport_eq] at h1
    have h2 : Even (clockStep x0 n t m * alignN x0 n t gamma mu m) := he.mul_left _
    exact Int.not_even_iff_odd.mpr hodd ((Int.even_add.mp h1).mp h2)
  · exact ho

theorem exact_valuation (gamma : Fin (n + 1) → ℤ) (mu : ℤ) (m : ℕ)
    (hm : ∀ s < m, defect x0 n t gamma mu s = 0) (hodd : Odd (defect x0 n t gamma mu m)) :
    alignN x0 n t gamma mu 0 ≠ 0 ∧ padicValInt 2 (alignN x0 n t gamma mu 0) = m := by
  have hk := pow_mul_alignN x0 n t gamma mu m hm m le_rfl
  have hNm := alignN_odd x0 n t gamma mu m hodd
  have hP := prod_clockStep_odd x0 n t m
  have hNm0 : alignN x0 n t gamma mu m ≠ 0 := by
    rintro h
    rw [h] at hNm
    exact absurd hNm (by decide)
  have hP0 : (∏ s ∈ range m, clockStep x0 n t s) ≠ 0 := by
    rintro h
    rw [h] at hP
    exact absurd hP (by decide)
  have hN0 : alignN x0 n t gamma mu 0 ≠ 0 := by
    rintro h
    rw [h, mul_zero] at hk
    exact mul_ne_zero (pow_ne_zero _ two_ne_zero) hNm0 hk
  refine ⟨hN0, ?_⟩
  have e1 : padicValInt 2 (2 ^ m * alignN x0 n t gamma mu m) = m := by
    rw [padicValInt.mul (pow_ne_zero _ two_ne_zero) hNm0,
      padicValInt.eq_zero_of_not_dvd (not_two_dvd_of_odd hNm)]
    have : ((2 : ℤ) ^ m) = ((2 ^ m : ℕ) : ℤ) := by push_cast; rfl
    rw [this, padicValInt.of_nat, padicValNat.prime_pow, add_zero]
  have e2 : padicValInt 2 ((∏ s ∈ range m, clockStep x0 n t s) * alignN x0 n t gamma mu 0) =
      padicValInt 2 (alignN x0 n t gamma mu 0) := by
    rw [padicValInt.mul hP0 hN0, padicValInt.eq_zero_of_not_dvd (not_two_dvd_of_odd hP), zero_add]
  rw [← e2, ← hk, e1]

end Transport

/-! ## Complete prefix and content -/

section Prefix

variable (x0 n : ℕ) (t : Fin (n + 1) → ℕ)

theorem localCount_zero (i : Fin (n + 1)) : localCount x0 n t i 0 = 0 := by
  simp [localCount]

theorem clock_zero : clock x0 n t 0 = 0 := by
  unfold clock
  simp [localCount_zero]

theorem lam_zero (i : Fin (n + 1)) : lam x0 n t i 0 = 1 := by
  unfold lam
  rw [clock_zero, localCount_zero]
  simp

theorem alignN_zero (gamma : Fin (n + 1) → ℤ) (mu : ℤ) :
    alignN x0 n t gamma mu 0 = ∑ i, gamma i * (z x0 (t i) : ℤ) + mu := by
  unfold alignN
  simp [lam_zero]

theorem le_last (ht : StrictMono t) (i : Fin (n + 1)) : t i ≤ t (Fin.last n) :=
  ht.monotone (Fin.le_last i)

theorem prefix_identity (ht : StrictMono t) (gamma : Fin (n + 1) → ℤ) (mu : ℤ) :
    2 ^ t (Fin.last n) * alignN x0 n t gamma mu 0 =
      coefA x0 n t gamma * x0 + (coefA x0 n t gamma + coefB x0 n t gamma mu) := by
  have hz0 : (z x0 0 : ℤ) = x0 + 1 := by simp [z, orbit]
  have key : ∀ i, 2 ^ t (Fin.last n) * (gamma i * (z x0 (t i) : ℤ)) =
      gamma i * 3 ^ oddCount x0 (t i) * 2 ^ (t (Fin.last n) - t i) * (z x0 0 : ℤ) +
        gamma i * deposit x0 (t i) * 2 ^ (t (Fin.last n) - t i) := by
    intro i
    have hp : (2 : ℤ) ^ t (Fin.last n) = 2 ^ (t (Fin.last n) - t i) * 2 ^ t i := by
      rw [← pow_add, Nat.sub_add_cancel (le_last n t ht i)]
    unfold deposit
    rw [hp]
    ring
  rw [alignN_zero, mul_add, Finset.mul_sum, Finset.sum_congr rfl fun i _ => key i,
    Finset.sum_add_distrib, ← Finset.sum_mul]
  unfold coefA coefB
  rw [hz0]
  ring

theorem deposit_succ (t : ℕ) :
    deposit x0 (t + 1) = 3 ^ eps x0 t * deposit x0 t + 2 ^ t * (1 - (eps x0 t : ℤ)) := by
  unfold deposit
  rw [oddCount_succ]
  linear_combination 2 ^ t * two_z_succ x0 t

/-- The deposit is nonnegative and `3^O(t) + E_t <= 3^t`. -/
theorem deposit_bounds (t : ℕ) :
    0 ≤ deposit x0 t ∧ 3 ^ oddCount x0 t + deposit x0 t ≤ 3 ^ t := by
  induction t with
  | zero => simp [deposit, oddCount]
  | succ t ih =>
    rw [deposit_succ, oddCount_succ]
    have h23 : (2 : ℤ) ^ t ≤ 3 ^ t := pow_le_pow_left₀ (by norm_num) (by norm_num) t
    have hpos : (0 : ℤ) ≤ 2 ^ t := by positivity
    have h3 : (3 : ℤ) ^ (t + 1) = 3 ^ t * 3 := pow_succ 3 t
    rcases (by have := eps_le_one x0 t; omega : eps x0 t = 0 ∨ eps x0 t = 1) with h | h <;>
      rw [h]
    · simp only [pow_zero, one_mul, add_zero, Nat.cast_zero, sub_zero, mul_one]
      constructor <;> linarith
    · simp only [pow_one, Nat.cast_one, sub_self, mul_zero, add_zero, pow_add]
      constructor <;> nlinarith

end Prefix

/-! ## Height accounting -/

section Height

variable (x0 n : ℕ) (t : Fin (n + 1) → ℕ)

theorem abs_coef_le (gamma : Fin (n + 1) → ℤ) (mu : ℤ) :
    |coefA x0 n t gamma| + |coefB x0 n t gamma mu| ≤
      ∑ i, |gamma i| * 3 ^ t i * 2 ^ (t (Fin.last n) - t i) +
        |mu| * 2 ^ t (Fin.last n) := by
  unfold coefA coefB
  have h1 : |∑ i, gamma i * 3 ^ oddCount x0 (t i) * 2 ^ (t (Fin.last n) - t i)| ≤
      ∑ i, |gamma i| * 3 ^ oddCount x0 (t i) * 2 ^ (t (Fin.last n) - t i) := by
    refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq (Finset.sum_congr rfl fun i _ => ?_))
    rw [abs_mul, abs_mul, abs_pow, abs_pow]
    norm_num
  have h2 : |∑ i, gamma i * deposit x0 (t i) * 2 ^ (t (Fin.last n) - t i) +
        mu * 2 ^ t (Fin.last n)| ≤
      ∑ i, |gamma i| * deposit x0 (t i) * 2 ^ (t (Fin.last n) - t i) +
        |mu| * 2 ^ t (Fin.last n) := by
    refine (abs_add_le _ _).trans (add_le_add ?_ (le_of_eq ?_))
    · refine (Finset.abs_sum_le_sum_abs _ _).trans
        (le_of_eq (Finset.sum_congr rfl fun i _ => ?_))
      rw [abs_mul, abs_mul, abs_pow, abs_of_nonneg (deposit_bounds x0 (t i)).1]
      norm_num
    · rw [abs_mul, abs_pow]
      norm_num
  have h3 : ∑ i, |gamma i| * 3 ^ oddCount x0 (t i) * 2 ^ (t (Fin.last n) - t i) +
      ∑ i, |gamma i| * deposit x0 (t i) * 2 ^ (t (Fin.last n) - t i) ≤
      ∑ i, |gamma i| * 3 ^ t i * 2 ^ (t (Fin.last n) - t i) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun i _ => ?_
    have hb := (deposit_bounds x0 (t i)).2
    have hg : 0 ≤ |gamma i| * (2 : ℤ) ^ (t (Fin.last n) - t i) := by positivity
    nlinarith
  linarith

theorem weight_cast (ht : StrictMono t) (gamma : Fin (n + 1) → ℤ) (mu : ℤ) :
    ((∑ i, |gamma i| * 3 ^ t i * 2 ^ (t (Fin.last n) - t i) +
        |mu| * 2 ^ t (Fin.last n) : ℤ) : ℝ) =
      2 ^ t (Fin.last n) * weightW n t gamma mu := by
  unfold weightW
  push_cast
  rw [mul_add, Finset.mul_sum]
  congr 1
  · refine Finset.sum_congr rfl fun i _ => ?_
    have hp : (2 : ℝ) ^ t (Fin.last n) = 2 ^ (t (Fin.last n) - t i) * 2 ^ t i := by
      rw [← pow_add, Nat.sub_add_cancel (le_last n t ht i)]
    rw [hp, div_pow]
    field_simp
  · ring

theorem primitive_height (ht : StrictMono t) (gamma : Fin (n + 1) → ℤ) (mu : ℤ) (m : ℕ)
    (hm : ∀ s < m, defect x0 n t gamma mu s = 0) (hodd : Odd (defect x0 n t gamma mu m))
    (e h : ℕ) (he : gcdAB x0 n t gamma mu = 2 ^ e * h) (hh : Odd h) :
    Int.gcd (primA x0 n t gamma mu) (primB x0 n t gamma mu) = 1 ∧
      primA x0 n t gamma mu * x0 + primB x0 n t gamma mu ≠ 0 ∧
      e ≤ m + t (Fin.last n) ∧
      padicValInt 2 (primA x0 n t gamma mu * x0 + primB x0 n t gamma mu) =
        m + t (Fin.last n) - e ∧
      (m : ℝ) - 1 - Real.logb 2 (weightW n t gamma mu) + Real.logb 2 h ≤
        ((m + t (Fin.last n) - e : ℕ) : ℝ) -
          Real.logb 2 (|(primA x0 n t gamma mu : ℝ)| + |(primB x0 n t gamma mu : ℝ)|) := by
  set A := coefA x0 n t gamma with hA
  set B := coefB x0 n t gamma mu with hB
  set T := t (Fin.last n) with hT
  set g := gcdAB x0 n t gamma mu with hg
  set a := primA x0 n t gamma mu with ha
  set b := primB x0 n t gamma mu with hb
  obtain ⟨hN0, hvN0⟩ := exact_valuation x0 n t gamma mu m hm hodd
  have hpre := prefix_identity x0 n t ht gamma mu
  rw [← hA, ← hB, ← hT] at hpre
  have hgAB : Int.gcd A (A + B) = g := Int.gcd_self_add_right A B
  have hg0 : g ≠ 0 := by
    intro h0
    have h0' : Int.gcd A B = 0 := h0
    rw [Int.gcd_eq_zero_iff] at h0'
    rw [h0'.1, h0'.2] at hpre
    simp only [zero_mul, add_zero] at hpre
    exact mul_ne_zero (pow_ne_zero _ two_ne_zero) hN0 hpre
  have hdA : (g : ℤ) ∣ A := hgAB ▸ Int.gcd_dvd_left A (A + B)
  have hdAB : (g : ℤ) ∣ A + B := hgAB ▸ Int.gcd_dvd_right A (A + B)
  have hAa : A = g * a := (Int.mul_ediv_cancel' hdA).symm
  have hABb : A + B = g * b := (Int.mul_ediv_cancel' hdAB).symm
  have hprim : Int.gcd a b = 1 := by
    have := Int.gcd_div_gcd_div_gcd (i := A) (j := A + B) (by rw [hgAB]; omega)
    rw [hgAB] at this
    exact this
  have hev : (g : ℤ) * (a * x0 + b) = 2 ^ T * alignN x0 n t gamma mu 0 := by
    rw [hpre]
    linear_combination (-(x0 : ℤ)) * hAa - hABb
  have hg0' : (g : ℤ) ≠ 0 := by exact_mod_cast hg0
  have hev0 : a * x0 + b ≠ 0 := by
    intro h0
    rw [h0, mul_zero] at hev
    exact mul_ne_zero (pow_ne_zero _ two_ne_zero) hN0 hev.symm
  -- the valuation
  have hvg : padicValInt 2 (g : ℤ) = e := by
    rw [padicValInt.of_nat, he, padicValNat.mul (pow_ne_zero _ two_ne_zero)
      (by rintro rfl; exact absurd hh (by decide)), padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by rintro ⟨k, rfl⟩; obtain ⟨j, hj⟩ := hh; omega),
      add_zero]
  have hv2 : padicValInt 2 ((2 : ℤ) ^ T * alignN x0 n t gamma mu 0) = T + m := by
    rw [padicValInt.mul (pow_ne_zero _ two_ne_zero) hN0, hvN0]
    have : ((2 : ℤ) ^ T) = ((2 ^ T : ℕ) : ℤ) := by push_cast; rfl
    rw [this, padicValInt.of_nat, padicValNat.prime_pow]
  have hvsum : e + padicValInt 2 (a * x0 + b) = T + m := by
    rw [← hv2, ← hev, padicValInt.mul hg0' hev0, hvg]
  refine ⟨hprim, hev0, by omega, by omega, ?_⟩
  -- the height
  have hab : a ≠ 0 ∨ b ≠ 0 := by
    by_contra hc
    simp only [not_or, not_not] at hc
    rw [hc.1, hc.2] at hev0
    simp at hev0
  have hS : 0 < |(a : ℝ)| + |(b : ℝ)| := by
    rcases hab with h0 | h0
    · have : 0 < |(a : ℝ)| := abs_pos.mpr (by exact_mod_cast h0)
      positivity
    · have : 0 < |(b : ℝ)| := abs_pos.mpr (by exact_mod_cast h0)
      positivity
  have hcoef := abs_coef_le x0 n t gamma mu
  rw [← hA, ← hB, ← hT] at hcoef
  have hcoefR : ((|A| + |B| : ℤ) : ℝ) ≤ 2 ^ T * weightW n t gamma mu := by
    have hw := weight_cast n t ht gamma mu
    rw [← hT] at hw
    rw [← hw]
    exact_mod_cast hcoef
  push_cast at hcoefR
  have hgS : (g : ℝ) * (|(a : ℝ)| + |(b : ℝ)|) ≤ 2 ^ (T + 1) * weightW n t gamma mu := by
    have e1 : (g : ℝ) * (|(a : ℝ)| + |(b : ℝ)|) = |(A : ℝ)| + |((A + B : ℤ) : ℝ)| := by
      rw [hABb, hAa]
      push_cast
      rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ g)]
      ring
    rw [e1, pow_succ]
    push_cast
    have := abs_add_le (A : ℝ) (B : ℝ)
    have := abs_nonneg (B : ℝ)
    linarith
  have hgpos : (0 : ℝ) < g := by exact_mod_cast Nat.pos_of_ne_zero hg0
  have hW : 0 < weightW n t gamma mu := by
    have : 0 < (g : ℝ) * (|(a : ℝ)| + |(b : ℝ)|) := mul_pos hgpos hS
    have h2 : (0 : ℝ) < 2 ^ (T + 1) := by positivity
    nlinarith
  have hhpos : (0 : ℝ) < h := by
    have : h ≠ 0 := by rintro rfl; exact absurd hh (by decide)
    exact_mod_cast Nat.pos_of_ne_zero this
  have hlog := Real.logb_le_logb_of_le (b := 2) (by norm_num) (mul_pos hgpos hS) hgS
  have hgR : (g : ℝ) = 2 ^ e * h := by rw [he]; push_cast; ring
  rw [hgR, Real.logb_mul (by positivity) hS.ne', Real.logb_mul (by positivity) hhpos.ne',
    Real.logb_mul (by positivity) hW.ne', Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)] at hlog
  push_cast at hlog
  rw [Nat.cast_sub (by omega)]
  push_cast
  linarith

end Height

/-! ## The Hankel supply -/

section Supply

theorem odd_iff_zmod_ne_zero (d : ℤ) : Odd d ↔ (d : ZMod 2) ≠ 0 := by
  rw [Ne, ZMod.intCast_zmod_eq_zero_iff_dvd, ← Int.not_even_iff_odd, even_iff_two_dvd]
  norm_num

theorem lam_zmod (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (i : Fin (n + 1)) (s : ℕ) :
    ((lam x0 n t i s : ℤ) : ZMod 2) = 1 := by
  unfold lam
  push_cast
  rw [show (3 : ZMod 2) = 1 by decide, one_pow]

theorem clockStep_zmod (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (s : ℕ) :
    ((clockStep x0 n t s : ℤ) : ZMod 2) = 1 := by
  rcases clockStep_cases x0 n t s with h | h <;> rw [h] <;> decide

variable (x0 n m : ℕ) (hmn : m + 1 ≤ n)

/-- The constraint rows after adding the `mu` column to each of the first
`m + 1` `gamma` columns. -/
def supplyMat : Matrix (Fin (m + 1)) (Fin (m + 1)) ℤ :=
  Matrix.of fun s i =>
    lam x0 n (consecutive n) (Fin.castLE (by omega) i) ((s : ℕ) + 1) *
        (1 - (eps x0 ((i : ℕ) + s) : ℤ)) + (2 - clockStep x0 n (consecutive n) s)

theorem supplyMat_zmod :
    (Int.castRingHom (ZMod 2)).mapMatrix (supplyMat x0 n m hmn) =
      (Int.castRingHom (ZMod 2)).mapMatrix
        (Matrix.of fun i j : Fin (m + 1) => (eps x0 ((i : ℕ) + j) : ℤ)) := by
  ext s i
  simp only [RingHom.mapMatrix_apply, Matrix.map_apply, supplyMat, Matrix.of_apply,
    eq_intCast]
  push_cast
  rw [lam_zmod, clockStep_zmod, add_comm (i : ℕ) (s : ℕ)]
  rcases (by have := eps_le_one x0 ((s : ℕ) + i); omega :
      eps x0 ((s : ℕ) + i) = 0 ∨ eps x0 ((s : ℕ) + i) = 1) with h | h <;>
    rw [h] <;> decide

theorem supplyMat_det_odd (hodd : Odd (hankelDet x0 m)) : Odd (supplyMat x0 n m hmn).det := by
  rw [odd_iff_zmod_ne_zero] at hodd ⊢
  have h1 := RingHom.map_det (Int.castRingHom (ZMod 2)) (supplyMat x0 n m hmn)
  have h2 := RingHom.map_det (Int.castRingHom (ZMod 2))
    (Matrix.of fun i j : Fin (m + 1) => (eps x0 ((i : ℕ) + j) : ℤ))
  rw [supplyMat_zmod] at h1
  simp only [eq_intCast] at h1 h2
  rw [h1, ← h2]
  exact hodd

/-- The supplied coefficients: `gamma` carries the adjugate column of the
transformed rows on the first `m + 1` starts, and `mu` its total. -/
def supplyGamma : Fin (n + 1) → ℤ := fun j =>
  if hj : (j : ℕ) < m + 1 then (supplyMat x0 n m hmn).adjugate ⟨j, hj⟩ (Fin.last m) else 0

def supplyMu : ℤ := ∑ i, (supplyMat x0 n m hmn).adjugate i (Fin.last m)

theorem defect_supply (s : Fin (m + 1)) :
    defect x0 n (consecutive n) (supplyGamma x0 n m hmn) (supplyMu x0 n m hmn) s =
      (supplyMat x0 n m hmn).det * (if s = Fin.last m then 1 else 0) := by
  have hsum : ∑ j, supplyGamma x0 n m hmn j *
        lam x0 n (consecutive n) j ((s : ℕ) + 1) *
          (1 - (eps x0 (consecutive n j + s) : ℤ)) =
      ∑ i : Fin (m + 1), (supplyMat x0 n m hmn).adjugate i (Fin.last m) *
        (lam x0 n (consecutive n) (Fin.castLE (by omega) i) ((s : ℕ) + 1) *
          (1 - (eps x0 ((i : ℕ) + s) : ℤ))) := by
    symm
    refine Fintype.sum_of_injective (Fin.castLE (by omega)) (Fin.castLE_injective _) _ _
      (fun j hj => ?_) (fun i => ?_)
    · have hj' : ¬(j : ℕ) < m + 1 := by
        rintro h
        exact hj ⟨⟨j, h⟩, Fin.ext rfl⟩
      simp [supplyGamma, hj']
    · simp only [supplyGamma, Fin.val_castLE, i.isLt, ↓reduceDIte, consecutive]
      ring
  have hmat := congrFun (congrFun (Matrix.mul_adjugate (supplyMat x0 n m hmn)) s) (Fin.last m)
  rw [Matrix.mul_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul] at hmat
  unfold defect
  rw [hsum, ← hmat, supplyMu, Finset.sum_mul, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [supplyMat, Matrix.of_apply]
  ring

include hmn in
theorem hankel_supply (hodd : Odd (hankelDet x0 m)) :
    ∃ (gamma : Fin (n + 1) → ℤ) (mu : ℤ),
      (∀ s < m, defect x0 n (consecutive n) gamma mu s = 0) ∧
        Odd (defect x0 n (consecutive n) gamma mu m) := by
  refine ⟨supplyGamma x0 n m hmn, supplyMu x0 n m hmn, fun s hs => ?_, ?_⟩
  · have := defect_supply x0 n m hmn ⟨s, by omega⟩
    have hne : (⟨s, by omega⟩ : Fin (m + 1)) ≠ Fin.last m := by
      intro h
      have := congrArg Fin.val h
      simp at this
      omega
    simp only [hne, ↓reduceIte, mul_zero] at this
    exact this
  · have := defect_supply x0 n m hmn (Fin.last m)
    simp only [↓reduceIte, mul_one] at this
    simp only [Fin.val_last] at this
    rw [this]
    exact supplyMat_det_odd x0 n m hmn hodd

end Supply

/-! ## Normal orders over a field -/

section Normal

variable {K : Type} [Field K] (a : ℕ → K)

/-- The leading Hankel determinant `D_h = det (a_(i+j))_(0 ≤ i,j < h)`. -/
def hank (h : ℕ) : K :=
  (Matrix.of fun i j : Fin h => a ((i : ℕ) + j)).det

/-- `D_h ≠ 0` exactly when the order-`h` Hankel system has only the zero
solution, read on vectors indexed by `ℕ`. -/
theorem hank_ne_zero_iff (h : ℕ) :
    hank a h ≠ 0 ↔ ∀ v : ℕ → K, (∀ i < h, ∑ j ∈ range h, a (i + j) * v j = 0) →
      ∀ j < h, v j = 0 := by
  constructor
  · intro hD v hv j hj
    have hw : Matrix.mulVec (Matrix.of fun i j : Fin h => a ((i : ℕ) + j))
        (fun k : Fin h => v k) = 0 := by
      funext i
      simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply]
      rw [Fin.sum_univ_eq_sum_range (fun k => a ((i : ℕ) + k) * v k) h]
      exact hv i i.isLt
    have := congrFun (Matrix.eq_zero_of_mulVec_eq_zero hD hw) ⟨j, hj⟩
    exact this
  · intro hv hD
    obtain ⟨w, hw0, hw⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hD
    apply hw0
    funext k
    have := hv (fun j => if hj : j < h then w ⟨j, hj⟩ else 0) (fun i hi => ?_) k k.isLt
    · simpa using this
    · have hi' := congrFun hw ⟨i, hi⟩
      simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply] at hi'
      rw [← Fin.sum_univ_eq_sum_range (fun k => a (i + k) *
        (if hj : k < h then w ⟨k, hj⟩ else 0)) h]
      simpa using hi'

/-- At a normal order the recurrence coefficients exist. -/
theorem exists_recurrence (h : ℕ) (hD : hank a h ≠ 0) :
    ∃ c : ℕ → K, ∀ j < h, a (j + h) = ∑ k ∈ range h, c k * a (j + k) := by
  set H := Matrix.of fun i j : Fin h => a ((i : ℕ) + j) with hH
  set w := Matrix.mulVec H⁻¹ (fun j : Fin h => a (j + h)) with hw
  have hHw : Matrix.mulVec H w = fun j : Fin h => a (j + h) := by
    rw [hw, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hD),
      Matrix.one_mulVec]
  refine ⟨fun k => if hk : k < h then w ⟨k, hk⟩ else 0, fun j hj => ?_⟩
  have := congrFun hHw ⟨j, hj⟩
  simp only [hH, Matrix.mulVec, dotProduct, Matrix.of_apply] at this
  rw [← this, ← Fin.sum_univ_eq_sum_range (fun k => (if hk : k < h then w ⟨k, hk⟩ else 0) *
    a (j + k)) h]
  simp only [Fin.is_lt, ↓reduceDIte, Fin.eta]
  exact Finset.sum_congr rfl fun k _ => mul_comm _ _

/-- The residual `e_j = a_(j+h) - sum_(k<h) c_k a_(j+k)` of a recurrence. -/
def resid (h : ℕ) (c : ℕ → K) (j : ℕ) : K :=
  a (j + h) - ∑ k ∈ range h, c k * a (j + k)

/-- The first nonzero residual `e_J` (`J ≥ h`) after a normal order `h`
makes `J + 1` a normal order. -/
theorem hank_succ_ne_zero (h : ℕ) (hD : hank a h ≠ 0) (c : ℕ → K) (J : ℕ) (hJ : h ≤ J)
    (hzero : ∀ j < J, resid a h c j = 0) (hne : resid a h c J ≠ 0) :
    hank a (J + 1) ≠ 0 := by
  rw [hank_ne_zero_iff]
  intro v hv
  -- the residual rows
  have hrow : ∀ d, d + h ≤ J → ∑ j ∈ range (J + 1), resid a h c (d + j) * v j = 0 := by
    intro d hd
    simp only [resid, sub_mul, Finset.sum_sub_distrib, Finset.sum_mul]
    rw [Finset.sum_comm]
    have h1 : ∑ j ∈ range (J + 1), a (d + j + h) * v j = 0 := by
      rw [← hv (d + h) (by omega)]
      exact Finset.sum_congr rfl fun j _ => by rw [add_right_comm]
    have h2 : ∀ k ∈ range h, ∑ j ∈ range (J + 1), c k * a (d + j + k) * v j = 0 := by
      intro k hk
      rw [Finset.mem_range] at hk
      rw [← mul_zero (c k), ← hv (d + k) (by omega), Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => by rw [add_right_comm]; ring
    rw [h1, Finset.sum_eq_zero h2, sub_zero]
  -- the top coordinates vanish, from the anti-triangular block
  have htop : ∀ d, d + h ≤ J → v (J - d) = 0 := by
    intro d
    induction d using Nat.strong_induction_on with
    | _ d ih =>
      intro hd
      have := hrow d hd
      rw [Finset.sum_eq_single (J - d)] at this
      · rw [show d + (J - d) = J by omega] at this
        exact (mul_eq_zero.mp this).resolve_left hne
      · intro j hj hjd
        rw [Finset.mem_range] at hj
        rcases Nat.lt_or_gt_of_ne hjd with hlt | hgt
        · rw [hzero (d + j) (by omega), zero_mul]
        · have := ih (J - j) (by omega) (by omega)
          rw [show J - (J - j) = j by omega] at this
          rw [this, mul_zero]
      · intro hn
        exact absurd (Finset.mem_range.mpr (by omega)) hn
  have hhigh : ∀ j, h ≤ j → j < J + 1 → v j = 0 := by
    intro j hj hjJ
    have := htop (J - j) (by omega)
    rwa [show J - (J - j) = j by omega] at this
  -- the leading block
  have hlow : ∀ j < h, v j = 0 := by
    refine (hank_ne_zero_iff a h).mp hD v fun i hi => ?_
    rw [← hv i (by omega)]
    refine Finset.sum_subset (Finset.range_mono (by omega)) fun j hj hjn => ?_
    rw [Finset.mem_range] at hj hjn
    rw [hhigh j (by omega) hj, mul_zero]
  intro j hj
  rcases Nat.lt_or_ge j h with hjh | hjh
  · exact hlow j hjh
  · exact hhigh j hjh hj

/-- If the normal orders are bounded, one recurrence of order `h` holds on the
whole sequence. -/
theorem recurrence_of_bounded (M : ℕ) (hM : ∀ k, M ≤ k → hank a k = 0) :
    ∃ h : ℕ, ∃ c : ℕ → K, ∀ j, a (j + h) = ∑ k ∈ range h, c k * a (j + k) := by
  classical
  set h := Nat.findGreatest (fun k => hank a k ≠ 0) M with hh
  have h0 : hank a 0 ≠ 0 := by
    unfold hank
    rw [Matrix.det_isEmpty]
    exact one_ne_zero
  have hD : hank a h ≠ 0 :=
    Nat.findGreatest_spec (P := fun k => hank a k ≠ 0) (Nat.zero_le M) h0
  have hgt : ∀ k, h < k → hank a k = 0 := by
    intro k hk
    rcases Nat.lt_or_ge k M with hkM | hkM
    · have := Nat.findGreatest_is_greatest (P := fun k => hank a k ≠ 0) hk hkM.le
      simpa using this
    · exact hM k hkM
  obtain ⟨c, hc⟩ := exists_recurrence a h hD
  refine ⟨h, c, fun J => ?_⟩
  have hall : ∀ J, resid a h c J = 0 := by
    intro J
    induction J using Nat.strong_induction_on with
    | _ J ih =>
      by_contra hne
      rcases Nat.lt_or_ge J h with hJ | hJ
      · exact hne (by rw [resid, hc J hJ, sub_self])
      · exact hank_succ_ne_zero a h hD c J hJ ih hne (hgt (J + 1) (by omega))
  have := hall J
  rw [resid, sub_eq_zero] at this
  exact this

/-- A recurrence over a finite field forces eventual periodicity. -/
theorem eventually_periodic [Finite K] (h : ℕ) (c : ℕ → K)
    (hrec : ∀ j, a (j + h) = ∑ k ∈ range h, c k * a (j + k)) :
    ∃ p q : ℕ, p < q ∧ ∀ r, a (p + r) = a (q + r) := by
  have key : ∀ p q : ℕ, (fun k : Fin h => a (p + k)) = (fun k : Fin h => a (q + k)) →
      p < q → ∃ p q : ℕ, p < q ∧ ∀ r, a (p + r) = a (q + r) := by
    intro p q hS hpq
    refine ⟨p, q, hpq, ?_⟩
    have hwin : ∀ r, ∀ k < h, a (p + r + k) = a (q + r + k) := by
      intro r
      induction r with
      | zero =>
        intro k hk
        simpa using congrFun hS ⟨k, hk⟩
      | succ r ih =>
        intro k hk
        rcases Nat.lt_or_ge (k + 1) h with hk1 | hk1
        · have := ih (k + 1) hk1
          rwa [show p + r + (k + 1) = p + (r + 1) + k by ring,
            show q + r + (k + 1) = q + (r + 1) + k by ring] at this
        · have hk' : k + 1 = h := by omega
          rw [show p + (r + 1) + k = (p + r) + h by omega,
            show q + (r + 1) + k = (q + r) + h by omega, hrec, hrec]
          refine Finset.sum_congr rfl fun k' hk' => ?_
          rw [Finset.mem_range] at hk'
          rw [ih k' hk']
    intro r
    rcases Nat.eq_zero_or_pos h with h0 | hpos
    · have h1 := hrec (p + r)
      have h2 := hrec (q + r)
      subst h0
      simp only [add_zero, Finset.range_zero, Finset.sum_empty] at h1 h2
      rw [h1, h2]
    · simpa using hwin r 0 hpos
  obtain ⟨x, y, hxy, hS⟩ :=
    Finite.exists_ne_map_eq_of_infinite (fun j : ℕ => fun k : Fin h => a (j + k))
  rcases Nat.lt_or_gt_of_ne hxy with hlt | hgt
  · exact key x y hS hlt
  · exact key y x hS.symm hgt

end Normal

/-! ## Cofinal normal orders of a divergent orbit -/

section Cofinal

theorem orbit_add (x0 u v : ℕ) : orbit x0 (u + v) = orbit (orbit x0 u) v := by
  unfold orbit
  rw [add_comm, Function.iterate_add_apply]

theorem eps_add (x0 u v : ℕ) : eps x0 (u + v) = eps (orbit x0 u) v := by
  unfold eps
  rw [orbit_add]

/-- Agreeing first `k` parities force agreement modulo `2^k`. -/
theorem two_pow_dvd_of_eps (k : ℕ) :
    ∀ a b : ℕ, (∀ r < k, eps a r = eps b r) → (2 : ℤ) ^ k ∣ (a : ℤ) - b := by
  induction k with
  | zero => intro a b _; simp
  | succ k ih =>
    intro a b hab
    have h0 := hab 0 (by omega)
    simp only [eps, orbit, Function.iterate_zero, id] at h0
    have hT := ih (collatzT a) (collatzT b) fun r hr => by
      have := hab (r + 1) (by omega)
      rw [add_comm, eps_add, eps_add] at this
      simpa [orbit] using this
    obtain ⟨q, hq⟩ := hT
    unfold collatzT at hq
    by_cases ha : a % 2 = 0
    · have hb : b % 2 = 0 := by omega
      simp only [ha, hb, ↓reduceIte] at hq
      refine ⟨q, ?_⟩
      have e1 : ((a / 2 : ℕ) : ℤ) * 2 = a := by omega
      have e2 : ((b / 2 : ℕ) : ℤ) * 2 = b := by omega
      rw [pow_succ]
      linear_combination 2 * hq - e1 + e2
    · have ha1 : a % 2 = 1 := by omega
      have hb1 : b % 2 = 1 := by omega
      simp only [ha1, hb1, one_ne_zero, ↓reduceIte] at hq
      have e1 : (((3 * a + 1) / 2 : ℕ) : ℤ) * 2 = 3 * a + 1 := by omega
      have e2 : (((3 * b + 1) / 2 : ℕ) : ℤ) * 2 = 3 * b + 1 := by omega
      have h3 : (2 : ℤ) ^ (k + 1) ∣ 3 * ((a : ℤ) - b) := ⟨q, by
        rw [pow_succ]
        linear_combination 2 * hq - e1 + e2⟩
      have hcop : IsCoprime ((2 : ℤ) ^ (k + 1)) 3 :=
        IsCoprime.pow_left (Int.isCoprime_iff_gcd_eq_one.mpr (by norm_num))
      exact hcop.dvd_of_dvd_mul_left h3

/-- Two seeds with the same infinite parity tape are equal. -/
theorem eq_of_eps (a b : ℕ) (hab : ∀ r, eps a r = eps b r) : a = b := by
  have hd := two_pow_dvd_of_eps (a + b) a b fun r _ => hab r
  have hlt : |(a : ℤ) - b| < 2 ^ (a + b) := by
    have h1 : ((a + b : ℕ) : ℤ) < 2 ^ (a + b) := by
      exact_mod_cast Nat.lt_two_pow_self
    rw [abs_lt]
    push_cast at h1
    constructor <;> omega
  have := Int.eq_zero_of_abs_lt_dvd hd hlt
  omega

/-- A repeated orbit value bounds the orbit. -/
theorem orbit_bounded (x0 p q : ℕ) (hpq : p < q) (hrep : orbit x0 p = orbit x0 q) :
    ∀ t, orbit x0 t ≤ ∑ u ∈ range q, orbit x0 u := by
  intro t
  induction t using Nat.strong_induction_on with
  | _ t ih =>
    rcases Nat.lt_or_ge t q with htq | htq
    · exact Finset.single_le_sum (fun u _ => Nat.zero_le _) (Finset.mem_range.mpr htq)
    · have : orbit x0 t = orbit x0 (p + (t - q)) := by
        rw [orbit_add, hrep, ← orbit_add, Nat.add_sub_cancel' htq]
      rw [this]
      exact ih _ (by omega)

theorem hank_eps (x0 m : ℕ) :
    hank (fun j => (eps x0 j : ZMod 2)) (m + 1) = ((hankelDet x0 m : ℤ) : ZMod 2) := by
  unfold hank hankelDet
  rw [← eq_intCast (Int.castRingHom (ZMod 2)), RingHom.map_det]
  congr 1

theorem hankel_cofinal_holds : hankelCofinal := by
  intro x0 _ hdiv M
  by_contra hcon
  have hz : ∀ k, M + 1 ≤ k → hank (fun j => (eps x0 j : ZMod 2)) k = 0 := by
    intro k hk
    obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    have hm : ¬Odd (hankelDet x0 m) := fun ho => hcon ⟨m, by omega, ho⟩
    rw [odd_iff_zmod_ne_zero, not_not] at hm
    rw [hank_eps, hm]
  obtain ⟨h, c, hrec⟩ := recurrence_of_bounded _ (M + 1) hz
  obtain ⟨p, q, hpq, hper⟩ := eventually_periodic (fun j => (eps x0 j : ZMod 2)) h c hrec
  have heps : ∀ r, eps (orbit x0 p) r = eps (orbit x0 q) r := by
    intro r
    rw [← eps_add, ← eps_add]
    have := hper r
    have h1 := eps_le_one x0 (p + r)
    have h2 := eps_le_one x0 (q + r)
    rcases (by omega : eps x0 (p + r) = 0 ∨ eps x0 (p + r) = 1) with e1 | e1 <;>
      rcases (by omega : eps x0 (q + r) = 0 ∨ eps x0 (q + r) = 1) with e2 | e2 <;>
      simp only [e1, e2, Nat.cast_zero, Nat.cast_one] at this ⊢ <;>
      exact absurd this (by decide)
  have hrep := eq_of_eps _ _ heps
  obtain ⟨t, ht⟩ := hdiv (∑ u ∈ range q, orbit x0 u)
  exact absurd (orbit_bounded x0 p q hpq hrep t) (by omega)

end Cofinal

theorem claim : statement :=
  ⟨clockBounds_holds,
    fun x0 _ n t _ _ gamma mu s => transport_eq x0 n t gamma mu s,
    fun x0 _ n t _ _ gamma mu m hm hodd => exact_valuation x0 n t gamma mu m hm hodd,
    fun x0 _ n t _ ht gamma mu => prefix_identity x0 n t ht gamma mu,
    fun x0 _ n t _ ht gamma mu m hm hodd e h he hh =>
      primitive_height x0 n t ht gamma mu m hm hodd e h he hh,
    fun x0 _ n m hmn hodd => hankel_supply x0 n m hmn hodd,
    hankel_cofinal_holds⟩

end Collatz.L4350
