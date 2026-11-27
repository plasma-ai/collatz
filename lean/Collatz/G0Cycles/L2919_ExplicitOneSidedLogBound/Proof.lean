/-
Collatz/G0Cycles/L2919_ExplicitOneSidedLogBound/Proof.lean -- proof of
claim L2919.

Wiki claim: wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound (see
Statement.lean for the statement transcription; the card's _proof.md page
and its lcm.md page carry the prose proof this module renders).

Proof route:

* Rational logarithms: `log 3`, `log 5`, `log 7`, `log 13` are bracketed
  from Mathlib's `log 2` bounds and the truncated series of `log (1 - x)`
  (`log_one_sub_bounds`); every other logarithm is a smooth ratio away
  (`log_le_ratio`, `ratio_le_log`, `log_eq_smooth`).
* The least common multiple (lcm.md): Chebyshev's identity
  `log N! = sum Lambda(d) floor(N/d)` gives `psi(N) <= B(N) + psi(N/6)` for
  the kernel `N! (N/30)! / ((N/2)! (N/3)! (N/5)!)` (`psiN_le`); the
  elementary factorial bounds with floors (`log_factorial_floor_upper`,
  `_lower`) give `B(M) <= c M + 5 (log (M+1) + 1)` (`chebB_le`); five
  iterations and Mathlib's crude tail bound give
  `log lcm(1..N) < (28/25) N` for `N >= 34816` (`log_lcmUpto_lt`).
* The integral construction: with `P = 2048 K`, `U = x (70 - x)` and
  `F_P = (1176-U)^(1014K) (1200-U)^(1024K) (1225-U)^(1034K) / U^(P+1)`,
  the triple binomial expansion (`expand_triple`) writes `F_P` as a sum
  of `T U^(k-P-1)`; `U^i` integrates as a polynomial (`polyAnt`) and
  `U^(-(n+1))` through `t = x/(70-x)` (`negAnt`), so that
  `M int F_P = B + a log(t(b)/t(a))` with `M = 70 lcm(1..P) 2^(1054K) 3^(10K)`
  (`bigM_integral`); the 2-, 3-, 5-, 7-adic content
  `58800^(P-k) | Q T` (`dvd_QT`), the endpoint powers `12^n t^e`
  (`twelve_pow_mem`) and `lcm(1..P)/e` make `B` and `a` integers
  (`term_decomp`, `logCoef_mem`).
* The residue: `a = lcm(1..P) Q S / 4900^P`, where `S` is the coefficient
  of `s^P` in `N(s) (1-s)^(-P)` with
  `N(s) = prod (c_i (1-s)^2 + 4900 s)^(r_i)` (`coeff_nPol_wSer`); all
  coefficients are nonnegative, so `S > 0` (`sT_pos`), and the binomial
  bound at `s = 5/19` gives `S <= N(5/19) / ((5/19)^P (14/19)^(P-1))`
  (`sT_le`), whence `a < exp(6P)` (`logCoef_lt`).
* The integrals: in `z = (x-35)^2`, `F_P = g(z)^K / (1225 - z)`; tangent
  lines of the concave logarithms and a chord for `log (1225 - z)` bound
  `log g` on `[0,25]` and `[25,49]` (`phi1_le`, `phi2_le`), and
  monotonicity bounds it below on a short interval (`phi_low_ge`); this
  gives `0 <= I1 < 2 I2` (`integral_ratio`) and
  `M I2 exp(9P/7) < 5/42` (`bigM_integral_two_lt`).
* `claim` takes `P = 2048 ceil((7/9) log n / 2048)`: the integer
  `J = c B1 - n B2` satisfies `J + a Lambda = M (c I1 - n I2)`, which lies
  in `(-5/42, 0)`, so `J <= -1` and `a Lambda > 37/42`; with
  `a < exp(6P)` and `6P < (14/3) log n + 12288` this is the bound.
-/
import Collatz.G0Cycles.L2919_ExplicitOneSidedLogBound.Statement
import Mathlib

open Real Finset

namespace Collatz.L2919

/-! Rational logarithm bounds -/

theorem log_le_ratio {q s : ℝ} (hq : 0 < q) (hs : 0 < s) :
    Real.log q ≤ Real.log s + (q / s - 1) := by
  have := Real.log_le_sub_one_of_pos (div_pos hq hs)
  rw [Real.log_div hq.ne' hs.ne'] at this; linarith

theorem ratio_le_log {q s : ℝ} (hq : 0 < q) (hs : 0 < s) :
    Real.log s + (1 - s / q) ≤ Real.log q := by
  have := Real.one_sub_inv_le_log_of_pos (div_pos hq hs)
  rw [Real.log_div hq.ne' hs.ne', inv_div] at this; linarith

theorem log_one_sub_bounds {x : ℝ} (hx : |x| < 1) (n : ℕ) :
    -(∑ i ∈ range n, x ^ (i + 1) / (i + 1)) - |x| ^ (n + 1) / (1 - |x|) ≤ Real.log (1 - x) ∧
      Real.log (1 - x) ≤ -(∑ i ∈ range n, x ^ (i + 1) / (i + 1)) + |x| ^ (n + 1) / (1 - |x|) := by
  have := abs_le.mp (Real.abs_log_sub_add_sum_range_le hx n)
  constructor <;> linarith [this.1, this.2]

theorem log_two_bounds : 0.6931471803 < Real.log 2 ∧ Real.log 2 < 0.6931471808 :=
  ⟨Real.log_two_gt_d9, Real.log_two_lt_d9⟩

theorem log_three_bounds : 1.0986122882 < Real.log 3 ∧ Real.log 3 < 1.0986122891 := by
  have h := log_one_sub_bounds (x := 7153 / 531441) (by rw [abs_of_pos (by norm_num)]; norm_num) 4
  have he : Real.log (1 - 7153 / 531441) = 19 * Real.log 2 - 12 * Real.log 3 := by
    rw [show (1:ℝ) - 7153 / 531441 = 2 ^ 19 / 3 ^ 12 by norm_num,
      Real.log_div (by norm_num) (by norm_num), Real.log_pow, Real.log_pow]
    push_cast; ring
  rw [he, abs_of_pos (by norm_num : (0:ℝ) < 7153 / 531441)] at h
  norm_num [Finset.sum_range_succ] at h
  have h2 := log_two_bounds
  constructor <;> linarith [h.1, h.2, h2.1, h2.2]

theorem log_five_bounds : 1.6094379093 < Real.log 5 ∧ Real.log 5 < 1.6094379156 := by
  have h := log_one_sub_bounds (x := 1 / 81) (by rw [abs_of_pos (by norm_num)]; norm_num) 4
  have he : Real.log (1 - 1 / 81) = 4 * Real.log 2 + Real.log 5 - 4 * Real.log 3 := by
    rw [show (1:ℝ) - 1 / 81 = 2 ^ 4 * 5 / 3 ^ 4 by norm_num,
      Real.log_div (by norm_num) (by norm_num), Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow, Real.log_pow]
    push_cast; ring
  rw [he, abs_of_pos (by norm_num : (0:ℝ) < 1 / 81)] at h
  norm_num [Finset.sum_range_succ] at h
  have h2 := log_two_bounds
  have h3 := log_three_bounds
  constructor <;> linarith [h.1, h.2, h2.1, h2.2, h3.1, h3.2]

theorem log_seven_bounds : 1.9459101470 < Real.log 7 ∧ Real.log 7 < 1.9459101511 := by
  have h := log_one_sub_bounds (x := 1 / 2401) (by rw [abs_of_pos (by norm_num)]; norm_num) 3
  have he : Real.log (1 - 1 / 2401) =
      5 * Real.log 2 + Real.log 3 + 2 * Real.log 5 - 4 * Real.log 7 := by
    rw [show (1:ℝ) - 1 / 2401 = 2 ^ 5 * 3 * 5 ^ 2 / 7 ^ 4 by norm_num,
      Real.log_div (by norm_num) (by norm_num), Real.log_mul (by norm_num) (by norm_num),
      Real.log_mul (by norm_num) (by norm_num), Real.log_pow, Real.log_pow, Real.log_pow]
    push_cast; ring
  rw [he, abs_of_pos (by norm_num : (0:ℝ) < 1 / 2401)] at h
  norm_num [Finset.sum_range_succ] at h
  have h2 := log_two_bounds
  have h3 := log_three_bounds
  have h5 := log_five_bounds
  constructor <;> linarith [h.1, h.2, h2.1, h2.2, h3.1, h3.2, h5.1, h5.2]

theorem log_thirteen_bounds : 2.5649493558 < Real.log 13 ∧ Real.log 13 < 2.5649493591 := by
  have h := log_one_sub_bounds (x := 1 / 169) (by rw [abs_of_pos (by norm_num)]; norm_num) 4
  have he : Real.log (1 - 1 / 169) =
      3 * Real.log 2 + Real.log 3 + Real.log 7 - 2 * Real.log 13 := by
    rw [show (1:ℝ) - 1 / 169 = 2 ^ 3 * 3 * 7 / 13 ^ 2 by norm_num,
      Real.log_div (by norm_num) (by norm_num), Real.log_mul (by norm_num) (by norm_num),
      Real.log_mul (by norm_num) (by norm_num), Real.log_pow, Real.log_pow]
    push_cast; ring
  rw [he, abs_of_pos (by norm_num : (0:ℝ) < 1 / 169)] at h
  norm_num [Finset.sum_range_succ] at h
  have h2 := log_two_bounds
  have h3 := log_three_bounds
  have h7 := log_seven_bounds
  constructor <;> linarith [h.1, h.2, h2.1, h2.2, h3.1, h3.2, h7.1, h7.2]

/-- Logarithm of a monomial `2^a 3^b 5^c 7^d 13^e` (integer exponents). -/
theorem log_smooth (a b c d e : ℤ) :
    Real.log ((2:ℝ) ^ a * 3 ^ b * 5 ^ c * 7 ^ d * 13 ^ e) =
      a * Real.log 2 + b * Real.log 3 + c * Real.log 5 + d * Real.log 7 + e * Real.log 13 := by
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_zpow, Real.log_zpow, Real.log_zpow, Real.log_zpow, Real.log_zpow]

theorem log_eq_smooth {s : ℝ} (a b c d e : ℤ)
    (hs : s = (2:ℝ) ^ a * 3 ^ b * 5 ^ c * 7 ^ d * 13 ^ e) :
    Real.log s =
      a * Real.log 2 + b * Real.log 3 + c * Real.log 5 + d * Real.log 7 + e * Real.log 13 := by
  rw [hs, log_smooth]

theorem chord_log {A B θ : ℝ} (hA : 0 < A) (hB : 0 < B) (h0 : 0 ≤ θ) (h1 : θ ≤ 1) :
    (1 - θ) * Real.log A + θ * Real.log B ≤ Real.log ((1 - θ) * A + θ * B) := by
  have := (strictConcaveOn_log_Ioi.concaveOn).2 (Set.mem_Ioi.2 hA) (Set.mem_Ioi.2 hB)
    (by linarith : 0 ≤ 1 - θ) h0 (by ring)
  simpa [smul_eq_mul] using this

theorem log_1225_ge : 7.1106961 ≤ Real.log 1225 := by
  rw [log_eq_smooth 0 0 2 2 0 (by norm_num)]
  linarith [log_five_bounds.1, log_seven_bounds.1]

theorem log_1200_ge : 7.0900768 ≤ Real.log 1200 := by
  rw [log_eq_smooth 4 1 2 0 0 (by norm_num)]
  linarith [log_two_bounds.1, log_three_bounds.1, log_five_bounds.1]

theorem log_1176_ge : 7.0698741 ≤ Real.log 1176 := by
  rw [log_eq_smooth 3 1 0 2 0 (by norm_num)]
  linarith [log_two_bounds.1, log_three_bounds.1, log_seven_bounds.1]

/-- The exponent bound on `0 < z < 25` (the interval `35 < x < 40`). -/
theorem phi1_le {z : ℝ} (h0 : 0 < z) (h25 : z < 25) :
    1014 * Real.log (49 - z) + 1024 * Real.log (25 - z) + 1034 * Real.log z
      - 2048 * Real.log (1225 - z) ≤ -56729 / 10 := by
  have t1 := log_le_ratio (q := 49 - z) (s := 9571 / 250) (by linarith) (by norm_num)
  have t2 := log_le_ratio (q := 25 - z) (s := 3571 / 250) (by linarith) (by norm_num)
  have t3 := log_le_ratio (q := z) (s := 2679 / 250) h0 (by norm_num)
  have u1 := log_le_ratio (q := 9571 / 250) (s := 1225 / 32) (by norm_num) (by norm_num)
  have u2 := log_le_ratio (q := 3571 / 250) (s := 100 / 7) (by norm_num) (by norm_num)
  have u3 := log_le_ratio (q := 2679 / 250) (s := 75 / 7) (by norm_num) (by norm_num)
  rw [log_eq_smooth (s := 1225 / 32) (-5) 0 2 2 0 (by norm_num)] at u1
  rw [log_eq_smooth (s := 100 / 7) 2 0 2 (-1) 0 (by norm_num)] at u2
  rw [log_eq_smooth (s := 75 / 7) 0 1 2 (-1) 0 (by norm_num)] at u3
  have ch := chord_log (A := 1225) (B := 1200) (θ := z / 25) (by norm_num) (by norm_num)
    (by positivity) (by linarith)
  rw [show (1 - z / 25) * 1225 + z / 25 * 1200 = 1225 - z by ring] at ch
  have p1 := mul_nonneg (show 0 ≤ 1 - z / 25 by linarith) (sub_nonneg.2 log_1225_ge)
  have p2 := mul_nonneg (show 0 ≤ z / 25 by positivity) (sub_nonneg.2 log_1200_ge)
  norm_num at u1 u2 u3
  linarith [log_two_bounds.1, log_two_bounds.2, log_five_bounds.1, log_five_bounds.2,
    log_seven_bounds.1, log_seven_bounds.2, log_three_bounds.1, log_three_bounds.2]

/-- The exponent bound on `25 < z < 49` (the interval `40 < x < 42`). -/
theorem phi2_le {z : ℝ} (h25 : 25 < z) (h49 : z < 49) :
    1014 * Real.log (49 - z) + 1024 * Real.log (z - 25) + 1034 * Real.log z
      - 2048 * Real.log (1225 - z) ≤ -5670 := by
  have t1 := log_le_ratio (q := 49 - z) (s := 10) (by linarith) (by norm_num)
  have t2 := log_le_ratio (q := z - 25) (s := 14) (by linarith) (by norm_num)
  have t3 := log_le_ratio (q := z) (s := 39) (by linarith) (by norm_num)
  rw [log_eq_smooth (s := 10) 1 0 1 0 0 (by norm_num)] at t1
  rw [log_eq_smooth (s := 14) 1 0 0 1 0 (by norm_num)] at t2
  rw [log_eq_smooth (s := 39) 0 1 0 0 1 (by norm_num)] at t3
  have ch := chord_log (A := 1200) (B := 1176) (θ := (z - 25) / 24) (by norm_num) (by norm_num)
    (by linarith) (by linarith)
  rw [show (1 - (z - 25) / 24) * 1200 + (z - 25) / 24 * 1176 = 1225 - z by ring] at ch
  have p1 := mul_nonneg (show 0 ≤ 1 - (z - 25) / 24 by linarith) (sub_nonneg.2 log_1200_ge)
  have p2 := mul_nonneg (show 0 ≤ (z - 25) / 24 by linarith) (sub_nonneg.2 log_1176_ge)
  linarith [log_two_bounds.1, log_two_bounds.2, log_five_bounds.1, log_five_bounds.2,
    log_seven_bounds.1, log_seven_bounds.2, log_three_bounds.1, log_three_bounds.2,
    log_thirteen_bounds.1, log_thirteen_bounds.2]

/-- The exponent bound at the endpoints of the short interval near the second maximum. -/
theorem phi_low_ge :
    -56715 / 10 ≤ 1014 * Real.log (49 - 1560001 / 40000) + 1024 * Real.log (3899877601 / 100000000 - 25)
      + 1034 * Real.log (3899877601 / 100000000) - 2048 * Real.log (1225 - 3899877601 / 100000000) := by
  have t1 := ratio_le_log (q := 49 - 1560001 / 40000) (s := 10) (by norm_num) (by norm_num)
  have t2 := ratio_le_log (q := 3899877601 / 100000000 - 25) (s := 14) (by norm_num) (by norm_num)
  have t3 := ratio_le_log (q := 3899877601 / 100000000) (s := 39) (by norm_num) (by norm_num)
  have t4 := log_le_ratio (q := 1225 - 3899877601 / 100000000) (s := 1183) (by norm_num)
    (by norm_num)
  rw [log_eq_smooth (s := 10) 1 0 1 0 0 (by norm_num)] at t1
  rw [log_eq_smooth (s := 14) 1 0 0 1 0 (by norm_num)] at t2
  rw [log_eq_smooth (s := 39) 0 1 0 0 1 (by norm_num)] at t3
  rw [log_eq_smooth (s := 1183) 0 0 0 1 2 (by norm_num)] at t4
  norm_num at t1 t2 t3 t4 ⊢
  linarith [log_two_bounds.1, log_two_bounds.2, log_five_bounds.1, log_five_bounds.2,
    log_seven_bounds.1, log_seven_bounds.2, log_three_bounds.1, log_three_bounds.2,
    log_thirteen_bounds.1, log_thirteen_bounds.2]

/-! The least-common-multiple bound -/

theorem prod_Ioc_zero_eq_factorial (N : ℕ) : ∏ m ∈ Ioc 0 N, m = N.factorial := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [← Finset.insert_Ioc_right_eq_Ioc_add_one (Nat.zero_le N),
      Finset.prod_insert (by simp), ih, Nat.factorial_succ]

open ArithmeticFunction in
/-- Chebyshev's identity `log N! = Σ_{d ≤ N} Λ(d) ⌊N/d⌋`. -/
theorem log_factorial_eq_sum (N : ℕ) :
    Real.log (N.factorial : ℝ) = ∑ d ∈ Ioc 0 N, Λ d * ((N / d : ℕ) : ℝ) := by
  rw [← prod_Ioc_zero_eq_factorial, Nat.cast_prod,
    Real.log_prod (fun m hm => by simp at hm; exact_mod_cast (by omega : m ≠ 0))]
  simp_rw [← vonMangoldt_sum]
  rw [Finset.sum_comm' (t' := Ioc 0 N) (s' := fun d => (Ioc 0 N).filter (d ∣ ·))]
  · refine Finset.sum_congr rfl fun d _ => ?_
    rw [Finset.sum_const, nsmul_eq_mul, Nat.Ioc_filter_dvd_card_eq_div, mul_comm]
  · intro m d
    simp only [mem_Ioc, Nat.mem_divisors, mem_filter]
    constructor
    · rintro ⟨⟨h0, hN⟩, hdm, hm0⟩
      have := Nat.le_of_dvd (by omega) hdm
      exact ⟨⟨⟨h0, hN⟩, hdm⟩, Nat.pos_of_dvd_of_pos hdm h0, by omega⟩
    · rintro ⟨⟨⟨h0, hN⟩, hdm⟩, hd0, hdN⟩
      exact ⟨⟨h0, hN⟩, hdm, by omega⟩

open ArithmeticFunction in
theorem log_factorial_div_eq_sum (N k : ℕ) :
    Real.log ((N / k).factorial : ℝ) = ∑ d ∈ Ioc 0 N, Λ d * (((N / d) / k : ℕ) : ℝ) := by
  rw [log_factorial_eq_sum]
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp
  refine Finset.sum_subset (Finset.Ioc_subset_Ioc_right (Nat.div_le_self N k)) ?_ |>.trans ?_
  · intro d hd hnd
    simp only [mem_Ioc, not_and, not_le] at hd hnd
    have : N / k / d = 0 := Nat.div_eq_of_lt (hnd hd.1)
    simp [this]
  · refine Finset.sum_congr rfl fun d _ => ?_
    rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, Nat.mul_comm k d]

/-- The Chebyshev weight `h(y) = y - y/2 - y/3 - y/5 + y/30` is nonnegative. -/
theorem kernel_nonneg (y : ℕ) : y / 2 + y / 3 + y / 5 ≤ y + y / 30 := by omega

theorem kernel_one (y : ℕ) (h1 : 1 ≤ y) (h5 : y ≤ 5) : y / 2 + y / 3 + y / 5 + 1 ≤ y + y / 30 := by
  omega

/-- `B(N) = log N! - log (N/2)! - log (N/3)! - log (N/5)! + log (N/30)!`. -/
noncomputable def chebB (N : ℕ) : ℝ :=
  Real.log (N.factorial : ℝ) - Real.log ((N / 2).factorial : ℝ) - Real.log ((N / 3).factorial : ℝ)
    - Real.log ((N / 5).factorial : ℝ) + Real.log ((N / 30).factorial : ℝ)

/-- The sum of `Λ` up to `N`. -/
noncomputable def psiN (N : ℕ) : ℝ := ∑ d ∈ Ioc 0 N, ArithmeticFunction.vonMangoldt d

open ArithmeticFunction in
theorem psiN_le (N : ℕ) : psiN N ≤ chebB N + psiN (N / 6) := by
  have hB : chebB N = ∑ d ∈ Ioc 0 N, Λ d * (((N / d : ℕ) : ℝ) - ((N / d / 2 : ℕ) : ℝ)
      - ((N / d / 3 : ℕ) : ℝ) - ((N / d / 5 : ℕ) : ℝ) + ((N / d / 30 : ℕ) : ℝ)) := by
    unfold chebB
    rw [log_factorial_eq_sum, log_factorial_div_eq_sum N 2, log_factorial_div_eq_sum N 3,
      log_factorial_div_eq_sum N 5, log_factorial_div_eq_sum N 30]
    simp only [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun d _ => by ring
  have h6 : psiN (N / 6) = ∑ d ∈ Ioc 0 N, if d ≤ N / 6 then Λ d else 0 := by
    unfold psiN
    rw [Finset.sum_ite, Finset.sum_const_zero, add_zero]
    congr 1
    ext d; simp only [mem_Ioc, mem_filter]; omega
  rw [hB, h6, psiN, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun d hd => ?_
  simp only [mem_Ioc] at hd
  have hΛ : 0 ≤ Λ d := vonMangoldt_nonneg
  set y := N / d with hy
  split_ifs with h
  · have hk := kernel_nonneg y
    have : (0:ℝ) ≤ ((y : ℕ) : ℝ) - ((y / 2 : ℕ) : ℝ) - ((y / 3 : ℕ) : ℝ) - ((y / 5 : ℕ) : ℝ)
        + ((y / 30 : ℕ) : ℝ) := by
      have : ((y / 2 + y / 3 + y / 5 : ℕ) : ℝ) ≤ ((y + y / 30 : ℕ) : ℝ) := by exact_mod_cast hk
      push_cast at this; linarith
    nlinarith
  · have h1 : 1 ≤ y := by rw [hy]; exact (Nat.one_le_div_iff hd.1).2 hd.2
    have h5 : y ≤ 5 := by
      rw [hy]; push Not at h
      have : N < 6 * d := by
        by_contra hc; push Not at hc
        exact absurd ((Nat.le_div_iff_mul_le (by norm_num)).2 (by linarith)) (not_le.2 h)
      exact Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hd.1).2 (by linarith))
    have hk := kernel_one y h1 h5
    have : ((y / 2 + y / 3 + y / 5 + 1 : ℕ) : ℝ) ≤ ((y + y / 30 : ℕ) : ℝ) := by exact_mod_cast hk
    push_cast at this
    nlinarith

/-! Factorial bounds -/

theorem log_factorial_lower (m : ℕ) (hm : 1 ≤ m) :
    (m : ℝ) * Real.log m - m + 1 ≤ Real.log (m.factorial : ℝ) := by
  induction m, hm using Nat.le_induction with
  | base => simp
  | succ m hm ih =>
    rw [Nat.factorial_succ, Nat.cast_mul, Real.log_mul (by positivity) (by positivity)]
    have hm0 : (0:ℝ) < m := by exact_mod_cast hm
    have key : (m : ℝ) * Real.log ((m + 1 : ℝ) / m) ≤ 1 := by
      have := Real.log_le_sub_one_of_pos (show (0:ℝ) < (m + 1) / m by positivity)
      have h2 : (m : ℝ) * (((m:ℝ) + 1) / m - 1) = 1 := by field_simp; ring
      nlinarith
    rw [Real.log_div (by positivity) hm0.ne'] at key
    push_cast
    nlinarith

theorem log_factorial_upper (m : ℕ) (hm : 1 ≤ m) :
    Real.log (m.factorial : ℝ) ≤ (m : ℝ) * Real.log m - m + 1 + Real.log m := by
  induction m, hm using Nat.le_induction with
  | base => simp
  | succ m hm ih =>
    rw [Nat.factorial_succ, Nat.cast_mul, Real.log_mul (by positivity) (by positivity)]
    have hm0 : (0:ℝ) < m := by exact_mod_cast hm
    have key : 1 ≤ ((m : ℝ) + 1) * Real.log ((m + 1 : ℝ) / m) := by
      have := Real.one_sub_inv_le_log_of_pos (show (0:ℝ) < (m + 1) / m by positivity)
      have h2 : ((m : ℝ) + 1) * (1 - (((m:ℝ) + 1) / m)⁻¹) = 1 := by field_simp; ring
      nlinarith
    rw [Real.log_div (by positivity) hm0.ne'] at key
    push_cast
    nlinarith

/-- `F(y) = y log y - y`. -/
noncomputable def stirF (y : ℝ) : ℝ := y * Real.log y - y

theorem stirF_add_one_nonneg (y : ℝ) (hy : 0 ≤ y) : 0 ≤ stirF y + 1 := by
  unfold stirF
  rcases hy.eq_or_lt with rfl | hy
  · simp
  have := Real.one_sub_inv_le_log_of_pos hy
  have : y * (1 - y⁻¹) = y - 1 := by field_simp
  nlinarith

/-- Upper bound for `log ⌊y⌋!`. -/
theorem log_factorial_floor_upper (m : ℕ) (y : ℝ) (hm : (m : ℝ) ≤ y) (hy : y < m + 1) :
    Real.log (m.factorial : ℝ) ≤ stirF y + Real.log (y + 1) + 1 := by
  have hy0 : 0 ≤ y := le_trans (Nat.cast_nonneg m) hm
  have hl : 0 ≤ Real.log (y + 1) := Real.log_nonneg (by linarith)
  rcases Nat.eq_zero_or_pos m with rfl | hm1
  · simp; linarith [stirF_add_one_nonneg y hy0]
  have hm1' : (1:ℝ) ≤ m := by exact_mod_cast hm1
  have h1 := log_factorial_upper m hm1
  -- F monotone: m log m - m ≤ y log y - y
  have hmono : (m : ℝ) * Real.log m - m ≤ stirF y := by
    unfold stirF
    have hm0 : (0:ℝ) < m := by linarith
    have hyp : (0:ℝ) < y := by linarith
    have hl1 := Real.one_sub_inv_le_log_of_pos (show (0:ℝ) < y / m by positivity)
    rw [Real.log_div (by linarith) hm0.ne'] at hl1
    have hlm : 0 ≤ Real.log m := Real.log_nonneg hm1'
    have : y * (1 - (y / m)⁻¹) = y - m := by field_simp
    nlinarith
  have hlog : Real.log m ≤ Real.log (y + 1) :=
    Real.log_le_log (by linarith) (by linarith)
  linarith

/-- Lower bound for `log ⌊y⌋!`. -/
theorem log_factorial_floor_lower (m : ℕ) (y : ℝ) (hm : (m : ℝ) ≤ y) (hy : y < m + 1) :
    stirF y - Real.log (y + 1) - 1 ≤ Real.log (m.factorial : ℝ) := by
  have hy0 : 0 ≤ y := le_trans (Nat.cast_nonneg m) hm
  have hl : 0 ≤ Real.log (y + 1) := Real.log_nonneg (by linarith)
  rcases Nat.eq_zero_or_pos m with rfl | hm1
  · simp only [CharP.cast_eq_zero, zero_add] at hy
    simp only [Nat.factorial_zero, Nat.cast_one, Real.log_one]
    unfold stirF
    rcases hy0.eq_or_lt with h | h
    · subst h; simp
    have : Real.log y ≤ 0 := Real.log_nonpos hy0 hy.le
    nlinarith
  have hm1' : (1:ℝ) ≤ m := by exact_mod_cast hm1
  have h1 := log_factorial_lower m hm1
  have hm0 : (0:ℝ) < m := by linarith
  have hyp : 0 < y := by linarith
  -- F(y) - F(m) ≤ log (y+1)
  have hdiff : stirF y - ((m : ℝ) * Real.log m - m) ≤ Real.log (y + 1) := by
    unfold stirF
    have hl1 := Real.log_le_sub_one_of_pos (show (0:ℝ) < y / m by positivity)
    rw [Real.log_div hyp.ne' hm0.ne'] at hl1
    have hly : 0 ≤ Real.log y := Real.log_nonneg (by linarith)
    have hly1 : Real.log y ≤ Real.log (y + 1) := Real.log_le_log hyp (by linarith)
    have : (m : ℝ) * (y / m - 1) = y - m := by field_simp
    -- y log y - m log m - (y - m) = m (log y - log m) + (y - m) log y - (y - m)
    have hym : y - m < 1 := by linarith
    have hym0 : 0 ≤ y - m := by linarith
    nlinarith [mul_le_mul_of_nonneg_left hl1 hm0.le, mul_le_mul_of_nonneg_right hym.le hly]
  linarith

/-- Chebyshev's constant `c = (7/15) log 2 + (3/10) log 3 + (1/6) log 5`. -/
noncomputable def chebC : ℝ := 7 / 15 * Real.log 2 + 3 / 10 * Real.log 3 + 1 / 6 * Real.log 5

theorem nat_div_cast_bounds (M d : ℕ) (hd : 0 < d) :
    ((M / d : ℕ) : ℝ) ≤ (M : ℝ) / d ∧ (M : ℝ) / d < ((M / d : ℕ) : ℝ) + 1 := by
  refine ⟨Nat.cast_div_le, ?_⟩
  have hd' : (0:ℝ) < d := by exact_mod_cast hd
  rw [div_lt_iff₀ hd']
  have h1 := Nat.div_add_mod M d
  have h2 := Nat.mod_lt M hd
  have : (M : ℝ) = d * (M / d : ℕ) + (M % d : ℕ) := by exact_mod_cast h1.symm
  have h3 : ((M % d : ℕ) : ℝ) < d := by exact_mod_cast h2
  nlinarith

theorem stirF_combo (M : ℝ) (hM : 0 < M) :
    stirF M + stirF (M / 30) - stirF (M / 2) - stirF (M / 3) - stirF (M / 5) = chebC * M := by
  unfold stirF chebC
  rw [Real.log_div hM.ne' (by norm_num), Real.log_div hM.ne' (by norm_num),
    Real.log_div hM.ne' (by norm_num), Real.log_div hM.ne' (by norm_num)]
  rw [show (30:ℝ) = 2 * 3 * 5 by norm_num, Real.log_mul (by norm_num) (by norm_num),
    Real.log_mul (by norm_num) (by norm_num)]
  ring

theorem chebB_le (M : ℕ) : chebB M ≤ chebC * M + 5 * (Real.log (M + 1) + 1) := by
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp [chebB]
  have hM' : (0:ℝ) < M := by exact_mod_cast hM
  have e : ∀ d : ℝ, 1 ≤ d → Real.log ((M:ℝ) / d + 1) ≤ Real.log (M + 1) := by
    intro d hd
    apply Real.log_le_log (by positivity)
    have : (M:ℝ) / d ≤ M := div_le_self hM'.le hd
    linarith
  have f1 := log_factorial_floor_upper M (M : ℝ) le_rfl (by linarith)
  obtain ⟨a2, b2⟩ := nat_div_cast_bounds M 2 (by norm_num)
  obtain ⟨a3, b3⟩ := nat_div_cast_bounds M 3 (by norm_num)
  obtain ⟨a5, b5⟩ := nat_div_cast_bounds M 5 (by norm_num)
  obtain ⟨a30, b30⟩ := nat_div_cast_bounds M 30 (by norm_num)
  push_cast at a2 b2 a3 b3 a5 b5 a30 b30
  have f2 := log_factorial_floor_lower (M / 2) ((M : ℝ) / 2) a2 b2
  have f3 := log_factorial_floor_lower (M / 3) ((M : ℝ) / 3) a3 b3
  have f5 := log_factorial_floor_lower (M / 5) ((M : ℝ) / 5) a5 b5
  have f30 := log_factorial_floor_upper (M / 30) ((M : ℝ) / 30) a30 b30
  have e2 := e 2 (by norm_num)
  have e3 := e 3 (by norm_num)
  have e5 := e 5 (by norm_num)
  have e30 := e 30 (by norm_num)
  have hc := stirF_combo M hM'
  unfold chebB
  linarith

theorem psiN_eq_psi (k : ℕ) : psiN k = Chebyshev.psi k := by
  simp [psiN, Chebyshev.psi]

theorem psiN_le_iter (N : ℕ) :
    psiN N ≤ chebB N + chebB (N / 6) + chebB (N / 36) + chebB (N / 216) + chebB (N / 1296)
      + psiN (N / 7776) := by
  have h1 := psiN_le N
  have h2 := psiN_le (N / 6)
  have h3 := psiN_le (N / 36)
  have h4 := psiN_le (N / 216)
  have h5 := psiN_le (N / 1296)
  rw [Nat.div_div_eq_div_mul] at h2 h3 h4 h5
  norm_num at h2 h3 h4 h5
  linarith

theorem chebC_bounds : 0 ≤ chebC ∧ chebC ≤ 0.9212921 := by
  unfold chebC
  constructor <;> linarith [log_two_bounds.1, log_two_bounds.2, log_three_bounds.1,
    log_three_bounds.2, log_five_bounds.1, log_five_bounds.2]

/-- The explicit least-common-multiple bound `log lcm(1,...,N) < (28/25) N`, `N ≥ 34816`. -/
theorem log_lcmUpto_lt (N : ℕ) (hN : 34816 ≤ N) :
    Real.log (N.lcmUpto : ℝ) < 28 / 25 * N := by
  rw [← Chebyshev.psi_eq_log_lcmUpto, ← psiN_eq_psi]
  have hN' : (34816:ℝ) ≤ N := by exact_mod_cast hN
  have hit := psiN_le_iter N
  have hc := chebC_bounds
  -- the tail
  have htail : psiN (N / 7776) ≤ (Real.log 4 + 4) * ((N / 7776 : ℕ) : ℝ) := by
    rw [psiN_eq_psi]; exact Chebyshev.psi_le_const_mul_self (Nat.cast_nonneg _)
  have hl4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4:ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; push_cast; ring
  -- each level
  have lev : ∀ d : ℕ, 0 < d → chebB (N / d) ≤ 0.9212921 * ((N : ℝ) / d) + 5 * (Real.log (N + 1) + 1) := by
    intro d hd
    have h := chebB_le (N / d)
    have hk := (nat_div_cast_bounds N d hd).1
    have hk0 : (0:ℝ) ≤ ((N / d : ℕ) : ℝ) := Nat.cast_nonneg _
    have hlog : Real.log (((N / d : ℕ) : ℝ) + 1) ≤ Real.log (N + 1) := by
      apply Real.log_le_log (by positivity)
      have : ((N / d : ℕ) : ℝ) ≤ N := by exact_mod_cast Nat.div_le_self N d
      linarith
    have h1 : chebC * ((N / d : ℕ) : ℝ) ≤ 0.9212921 * ((N / d : ℕ) : ℝ) :=
      mul_le_mul_of_nonneg_right hc.2 hk0
    nlinarith
  have l1 := lev 1 (by norm_num)
  have l6 := lev 6 (by norm_num)
  have l36 := lev 36 (by norm_num)
  have l216 := lev 216 (by norm_num)
  have l1296 := lev 1296 (by norm_num)
  rw [Nat.div_one] at l1
  have hk5 := (nat_div_cast_bounds N 7776 (by norm_num)).1
  have hk50 : (0:ℝ) ≤ ((N / 7776 : ℕ) : ℝ) := Nat.cast_nonneg _
  have ht2 : (Real.log 4 + 4) * ((N / 7776 : ℕ) : ℝ) ≤ 5.3863 * ((N / 7776 : ℕ) : ℝ) := by
    apply mul_le_mul_of_nonneg_right _ hk50
    linarith [log_two_bounds.2]
  -- the logarithm of `N + 1`
  have hlN := log_le_ratio (q := (N : ℝ) + 1) (s := 34817) (by positivity) (by norm_num)
  have hl0 := log_le_ratio (q := 34817) (s := 32768) (by norm_num) (by norm_num)
  rw [log_eq_smooth (s := 32768) 15 0 0 0 0 (by norm_num)] at hl0
  push_cast at hk5 l1 l6 l36 l216 l1296
  norm_num at hl0
  linarith [log_two_bounds.2]

/-! The three-factor integrand, its expansion and its antiderivative -/

/-- The coefficient of `U^(j1+j2+j3)` in `(1176-U)^(1014K) (1200-U)^(1024K) (1225-U)^(1034K)`. -/
def coefT (K j1 j2 j3 : ℕ) : ℤ :=
  (-1) ^ (j1 + j2 + j3) *
    ((Nat.choose (1014 * K) j1 * Nat.choose (1024 * K) j2 * Nat.choose (1034 * K) j3 : ℕ) : ℤ) *
    (1176 ^ (1014 * K - j1) * 1200 ^ (1024 * K - j2) * 1225 ^ (1034 * K - j3))

theorem expand_one {R : Type*} [CommRing R] (c : R) (r : ℕ) (A B : R) :
    (c * B - A) ^ r = ∑ j ∈ range (r + 1),
      ((-1) ^ j * (r.choose j : R) * c ^ (r - j)) * A ^ j * B ^ (r - j) := by
  rw [sub_eq_neg_add, add_pow]
  refine sum_congr rfl fun j _ => ?_
  rw [neg_pow, mul_pow]
  ring

theorem expand_triple {R : Type*} [CommRing R] (K : ℕ) (A B : R) :
    ((1176 : R) * B - A) ^ (1014 * K) * ((1200 : R) * B - A) ^ (1024 * K) *
        ((1225 : R) * B - A) ^ (1034 * K) =
      ∑ j1 ∈ range (1014 * K + 1), ∑ j2 ∈ range (1024 * K + 1), ∑ j3 ∈ range (1034 * K + 1),
        (coefT K j1 j2 j3 : R) * A ^ (j1 + j2 + j3) *
          B ^ ((1014 * K - j1) + (1024 * K - j2) + (1034 * K - j3)) := by
  rw [expand_one, expand_one, expand_one, mul_assoc, Finset.sum_mul_sum, Finset.sum_mul]
  simp_rw [Finset.mul_sum]
  refine sum_congr rfl fun j1 _ => sum_congr rfl fun j2 _ => sum_congr rfl fun j3 _ => ?_
  simp only [coefT]
  push_cast
  ring

/-- `U(x) = x (70 - x)`. -/
def uU (x : ℝ) : ℝ := x * (70 - x)

/-- The numerator `(1176-U)^(1014K) (1200-U)^(1024K) (1225-U)^(1034K)`. -/
noncomputable def numer (K : ℕ) (x : ℝ) : ℝ :=
  (1176 - uU x) ^ (1014 * K) * (1200 - uU x) ^ (1024 * K) * (1225 - uU x) ^ (1034 * K)

/-- The integrand `F_P(x) = N(x) / U(x)^(P+1)`, `P = 2048 K`. -/
noncomputable def fP (K : ℕ) (x : ℝ) : ℝ := numer K x / uU x ^ (2048 * K + 1)

/-- Antiderivative of `U^i`. -/
noncomputable def polyAnt (i : ℕ) (x : ℝ) : ℝ :=
  ∑ j ∈ range (i + 1), ((i.choose j : ℝ) * 70 ^ (i - j) * (-1) ^ j) *
    (x ^ (i + j + 1) / ((i + j + 1 : ℕ) : ℝ))

theorem hasDerivAt_polyAnt (i : ℕ) (x : ℝ) : HasDerivAt (polyAnt i) (uU x ^ i) x := by
  have h : HasDerivAt (polyAnt i)
      (∑ j ∈ range (i + 1), ((i.choose j : ℝ) * 70 ^ (i - j) * (-1) ^ j) * x ^ (i + j)) x := by
    unfold polyAnt
    apply HasDerivAt.fun_sum
    intro j _
    apply HasDerivAt.const_mul
    have := (hasDerivAt_pow (i + j + 1) x).div_const ((i + j + 1 : ℕ) : ℝ)
    convert this using 1
    rw [Nat.add_sub_cancel]
    field_simp
  convert h using 1
  unfold uU
  rw [mul_pow, sub_eq_neg_add, add_pow, Finset.mul_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [neg_pow]
  ring

/-- `t(x) = x / (70 - x)`. -/
noncomputable def tT (x : ℝ) : ℝ := x / (70 - x)

/-- `Φ(e, t) = log t` for `e = 0`, and `t^e / e` otherwise. -/
noncomputable def phiE (e : ℤ) (t : ℝ) : ℝ := if e = 0 then Real.log t else t ^ e / e

/-- Antiderivative of `U^(-(n+1))`, through the substitution `t = x / (70 - x)`. -/
noncomputable def negAnt (n : ℕ) (x : ℝ) : ℝ :=
  (∑ j ∈ range (2 * n + 1), ((2 * n).choose j : ℝ) * phiE ((j : ℤ) - n) (tT x)) /
    70 ^ (2 * n + 1)

theorem hasDerivAt_tT {x : ℝ} (h70 : x < 70) : HasDerivAt tT (70 / (70 - x) ^ 2) x := by
  have h := (hasDerivAt_id' x).div ((hasDerivAt_id' x).const_sub (70:ℝ))
    (by linarith : (70:ℝ) - x ≠ 0)
  exact h.congr_deriv (by ring)

theorem hasDerivAt_phiE (e : ℤ) {x : ℝ} (h0 : 0 < x) (h70 : x < 70) :
    HasDerivAt (fun y => phiE e (tT y)) (tT x ^ (e - 1) * (70 / (70 - x) ^ 2)) x := by
  have ht : tT x ≠ 0 := by unfold tT; exact div_ne_zero h0.ne' (by linarith)
  unfold phiE
  by_cases he : e = 0
  · simp only [he, ite_true]
    have := (hasDerivAt_tT h70).log ht
    convert this using 1
    simp; ring
  · simp only [he, ite_false]
    have hd := ((hasDerivAt_zpow e (tT x) (Or.inl ht)).comp x (hasDerivAt_tT h70)).div_const
      (e : ℝ)
    have he' : (e : ℝ) ≠ 0 := by exact_mod_cast he
    exact hd.congr_deriv (by field_simp)

theorem sum_choose_zpow (n : ℕ) {t : ℝ} (ht : t ≠ 0) :
    ∑ j ∈ range (2 * n + 1), ((2 * n).choose j : ℝ) * t ^ (((j : ℤ) - n) - 1) =
      (1 + t) ^ (2 * n) / t ^ (n + 1) := by
  rw [show (1 + t) = t + 1 by ring, add_pow, Finset.sum_div]
  refine sum_congr rfl fun j _ => ?_
  rw [show ((j : ℤ) - n) - 1 = (j : ℤ) - ((n + 1 : ℕ) : ℤ) by push_cast; ring,
    zpow_sub₀ ht, zpow_natCast, zpow_natCast]
  simp
  ring

theorem hasDerivAt_negAnt (n : ℕ) {x : ℝ} (h0 : 0 < x) (h70 : x < 70) :
    HasDerivAt (negAnt n) (1 / uU x ^ (n + 1)) x := by
  have ht : tT x ≠ 0 := by unfold tT; exact div_ne_zero h0.ne' (by linarith)
  have h : HasDerivAt (negAnt n)
      ((∑ j ∈ range (2 * n + 1), ((2 * n).choose j : ℝ) *
        (tT x ^ (((j : ℤ) - n) - 1) * (70 / (70 - x) ^ 2))) / 70 ^ (2 * n + 1)) x := by
    unfold negAnt
    apply HasDerivAt.div_const
    apply HasDerivAt.fun_sum
    intro j _
    exact (hasDerivAt_phiE _ h0 h70).const_mul _
  convert h using 1
  simp_rw [← mul_assoc]
  rw [← Finset.sum_mul, sum_choose_zpow n ht]
  have h70' : (70 - x) ≠ 0 := by linarith
  unfold tT uU
  rw [show 1 + x / (70 - x) = 70 / (70 - x) by field_simp; ring, div_pow, div_pow, mul_pow]
  field_simp
  ring

/-- The antiderivative of `U^k / U^(P+1)`. -/
noncomputable def antK (K k : ℕ) (x : ℝ) : ℝ :=
  if k ≤ 2048 * K then negAnt (2048 * K - k) x else polyAnt (k - (2048 * K + 1)) x

theorem hasDerivAt_antK (K k : ℕ) {x : ℝ} (h0 : 0 < x) (h70 : x < 70) :
    HasDerivAt (antK K k) (uU x ^ k / uU x ^ (2048 * K + 1)) x := by
  have hu : uU x ≠ 0 := by unfold uU; exact mul_ne_zero h0.ne' (by linarith)
  unfold antK
  split_ifs with hk
  · convert hasDerivAt_negAnt (2048 * K - k) h0 h70 using 1
    rw [show 2048 * K + 1 = k + (2048 * K - k + 1) by omega, pow_add]
    field_simp
  · convert hasDerivAt_polyAnt (k - (2048 * K + 1)) x using 1
    have hk' : uU x ^ k = uU x ^ (2048 * K + 1) * uU x ^ (k - (2048 * K + 1)) := by
      rw [← pow_add]; congr 1; omega
    rw [hk']
    field_simp

/-- The total antiderivative of `F_P`. -/
noncomputable def antTot (K : ℕ) (x : ℝ) : ℝ :=
  ∑ j1 ∈ range (1014 * K + 1), ∑ j2 ∈ range (1024 * K + 1), ∑ j3 ∈ range (1034 * K + 1),
    (coefT K j1 j2 j3 : ℝ) * antK K (j1 + j2 + j3) x

theorem hasDerivAt_antTot (K : ℕ) {x : ℝ} (h0 : 0 < x) (h70 : x < 70) :
    HasDerivAt (antTot K) (fP K x) x := by
  have h : HasDerivAt (antTot K)
      (∑ j1 ∈ range (1014 * K + 1), ∑ j2 ∈ range (1024 * K + 1), ∑ j3 ∈ range (1034 * K + 1),
        (coefT K j1 j2 j3 : ℝ) * (uU x ^ (j1 + j2 + j3) / uU x ^ (2048 * K + 1))) x := by
    unfold antTot
    apply HasDerivAt.fun_sum; intro j1 _
    apply HasDerivAt.fun_sum; intro j2 _
    apply HasDerivAt.fun_sum; intro j3 _
    exact (hasDerivAt_antK K _ h0 h70).const_mul _
  convert h using 1
  unfold fP numer
  have := expand_triple (R := ℝ) K (uU x) 1
  simp only [mul_one, one_pow] at this
  rw [this]
  simp only [Finset.sum_div]
  refine sum_congr rfl fun j1 _ => sum_congr rfl fun j2 _ => sum_congr rfl fun j3 _ => ?_
  ring

/-! Integrality -/

/-- The integers inside `ℝ`, as a subring. -/
def intR : Subring ℝ := (Int.castRingHom ℝ).range

theorem intCast_mem_intR (z : ℤ) : (z : ℝ) ∈ intR := ⟨z, rfl⟩

theorem exists_int_of_mem_intR {x : ℝ} (h : x ∈ intR) : ∃ z : ℤ, x = z := by
  obtain ⟨z, hz⟩ := h
  exact ⟨z, hz.symm⟩

theorem div_mem_intR {z d : ℤ} (h : d ∣ z) : (z : ℝ) / d ∈ intR := by
  obtain ⟨c, rfl⟩ := h
  rcases eq_or_ne d 0 with rfl | hd
  · simp only [Int.cast_zero, div_zero]; exact intR.zero_mem
  · push_cast
    rw [mul_div_cancel_left₀ _ (by exact_mod_cast hd)]
    exact intCast_mem_intR c

/-- The 2-, 3-, 5- and 7-adic content: `58800^(P-k)` divides `Q` times the coefficient. -/
theorem dvd_QT (K j1 j2 j3 : ℕ) (h1 : j1 ≤ 1014 * K) (h2 : j2 ≤ 1024 * K) (h3 : j3 ≤ 1034 * K)
    (hk : j1 + j2 + j3 ≤ 2048 * K) :
    58800 ^ (2048 * K - (j1 + j2 + j3)) ∣
      2 ^ (1054 * K) * 3 ^ (10 * K) *
        (1176 ^ (1014 * K - j1) * 1200 ^ (1024 * K - j2) * 1225 ^ (1034 * K - j3)) := by
  set n := 2048 * K - (j1 + j2 + j3) with hn
  set a1 := 1014 * K - j1 with ha1
  set a2 := 1024 * K - j2 with ha2
  set a3 := 1034 * K - j3 with ha3
  have e0 : (58800:ℕ) ^ n = 2 ^ (4 * n) * 3 ^ n * 5 ^ (2 * n) * 7 ^ (2 * n) := by
    rw [show (58800:ℕ) = 2 ^ 4 * 3 * 5 ^ 2 * 7 ^ 2 by norm_num, mul_pow, mul_pow, mul_pow,
      ← pow_mul, ← pow_mul, ← pow_mul]
  have e1 : (1176:ℕ) ^ a1 = 2 ^ (3 * a1) * 3 ^ a1 * 7 ^ (2 * a1) := by
    rw [show (1176:ℕ) = 2 ^ 3 * 3 * 7 ^ 2 by norm_num, mul_pow, mul_pow, ← pow_mul, ← pow_mul]
  have e2 : (1200:ℕ) ^ a2 = 2 ^ (4 * a2) * 3 ^ a2 * 5 ^ (2 * a2) := by
    rw [show (1200:ℕ) = 2 ^ 4 * 3 * 5 ^ 2 by norm_num, mul_pow, mul_pow, ← pow_mul, ← pow_mul]
  have e3 : (1225:ℕ) ^ a3 = 5 ^ (2 * a3) * 7 ^ (2 * a3) := by
    rw [show (1225:ℕ) = 5 ^ 2 * 7 ^ 2 by norm_num, mul_pow, ← pow_mul, ← pow_mul]
  have e4 : 2 ^ (1054 * K) * 3 ^ (10 * K) *
      (2 ^ (3 * a1) * 3 ^ a1 * 7 ^ (2 * a1) * (2 ^ (4 * a2) * 3 ^ a2 * 5 ^ (2 * a2)) *
        (5 ^ (2 * a3) * 7 ^ (2 * a3))) =
      2 ^ (1054 * K + 3 * a1 + 4 * a2) * 3 ^ (10 * K + a1 + a2) * 5 ^ (2 * a2 + 2 * a3) *
        7 ^ (2 * a1 + 2 * a3) := by
    simp only [pow_add]; ring
  rw [e0, e1, e2, e3, e4]
  refine mul_dvd_mul (mul_dvd_mul (mul_dvd_mul (pow_dvd_pow 2 ?_) (pow_dvd_pow 3 ?_))
    (pow_dvd_pow 5 ?_)) (pow_dvd_pow 7 ?_) <;> omega

theorem dvd_QT_coef (K j1 j2 j3 : ℕ) (h1 : j1 ≤ 1014 * K) (h2 : j2 ≤ 1024 * K)
    (h3 : j3 ≤ 1034 * K) (hk : j1 + j2 + j3 ≤ 2048 * K) :
    (58800 : ℤ) ^ (2048 * K - (j1 + j2 + j3)) ∣ 2 ^ (1054 * K) * 3 ^ (10 * K) * coefT K j1 j2 j3 := by
  have h := dvd_QT K j1 j2 j3 h1 h2 h3 hk
  have h' : ((58800 ^ (2048 * K - (j1 + j2 + j3)) : ℕ) : ℤ) ∣
      ((2 ^ (1054 * K) * 3 ^ (10 * K) *
        (1176 ^ (1014 * K - j1) * 1200 ^ (1024 * K - j2) * 1225 ^ (1034 * K - j3)) : ℕ) : ℤ) :=
    Int.natCast_dvd_natCast.mpr h
  push_cast at h'
  unfold coefT
  have : (2:ℤ) ^ (1054 * K) * 3 ^ (10 * K) *
      ((-1) ^ (j1 + j2 + j3) *
        ((Nat.choose (1014 * K) j1 * Nat.choose (1024 * K) j2 * Nat.choose (1034 * K) j3 : ℕ) : ℤ) *
        (1176 ^ (1014 * K - j1) * 1200 ^ (1024 * K - j2) * 1225 ^ (1034 * K - j3))) =
      ((-1) ^ (j1 + j2 + j3) *
        ((Nat.choose (1014 * K) j1 * Nat.choose (1024 * K) j2 * Nat.choose (1034 * K) j3 : ℕ) : ℤ)) *
        (2 ^ (1054 * K) * 3 ^ (10 * K) *
          (1176 ^ (1014 * K - j1) * 1200 ^ (1024 * K - j2) * 1225 ^ (1034 * K - j3))) := by ring
  rw [this]
  exact Dvd.dvd.mul_left h' _

theorem twelve_pow_mem_nat (n m : ℕ) (hm : m ≤ n) {p q q' : ℕ} (hq : q * q' = 12) :
    (12:ℝ) ^ n * ((p:ℝ) / q) ^ m ∈ intR := by
  obtain ⟨d, rfl⟩ : ∃ d, n = m + d := ⟨n - m, by omega⟩
  have hq0 : (q:ℝ) ≠ 0 := by
    have : q ≠ 0 := by rintro rfl; simp at hq
    exact_mod_cast this
  have h12 : (12:ℝ) = q * q' := by exact_mod_cast hq.symm
  have : (12:ℝ) ^ (m + d) * ((p:ℝ) / q) ^ m = (((12 ^ d * q' ^ m * p ^ m : ℕ) : ℤ) : ℝ) := by
    push_cast
    rw [h12, div_pow]
    field_simp
    ring
  rw [this]; exact intCast_mem_intR _

theorem twelve_pow_mem (n : ℕ) {p q p' q' : ℕ} (hp : p * p' = 12) (hq : q * q' = 12) (e : ℤ)
    (he : |e| ≤ n) : (12:ℝ) ^ n * ((p:ℝ) / q) ^ e ∈ intR := by
  rcases le_or_gt 0 e with h | h
  · obtain ⟨m, rfl⟩ := Int.eq_ofNat_of_zero_le h
    have hm : m ≤ n := by
      rw [abs_of_nonneg h] at he; exact_mod_cast he
    rw [zpow_natCast]
    exact twelve_pow_mem_nat n m hm hq
  · obtain ⟨m, hm⟩ := Int.exists_eq_neg_ofNat h.le
    subst hm
    have hm : m ≤ n := by
      rw [abs_of_neg h] at he; simp at he; exact_mod_cast he
    rw [zpow_neg, zpow_natCast, ← inv_pow, inv_div]
    exact twelve_pow_mem_nat n m hm hp

/-- Endpoints `x` with `t(x) = p/q`, `p` and `q` dividing `12`. -/
def GoodEnd (x : ℝ) : Prop :=
  ∃ p q p' q' : ℕ, tT x = p / q ∧ p * p' = 12 ∧ q * q' = 12

theorem goodEnd_35 : GoodEnd 35 := ⟨1, 1, 12, 12, by norm_num [tT], rfl, rfl⟩
theorem goodEnd_40 : GoodEnd 40 := ⟨4, 3, 3, 4, by norm_num [tT], rfl, rfl⟩
theorem goodEnd_42 : GoodEnd 42 := ⟨3, 2, 4, 6, by norm_num [tT], rfl, rfl⟩

theorem lcm_div_mem {D n : ℕ} (hD : ∀ m, 1 ≤ m → m ≤ n → m ∣ D) (e : ℤ) (he0 : e ≠ 0)
    (he : |e| ≤ n) : (D : ℝ) / (e : ℝ) ∈ intR := by
  have h1 : 1 ≤ e.natAbs := Int.natAbs_pos.mpr he0
  have h2 : e.natAbs ≤ n := by have := Int.natCast_natAbs e; omega
  have hd : e.natAbs ∣ D := hD _ h1 h2
  have : e ∣ (D : ℤ) := Int.natAbs_dvd.mp (Int.natCast_dvd_natCast.mpr hd)
  have h := div_mem_intR this
  push_cast at h
  exact h

theorem lcmUpto_dvd {P m : ℕ} (h1 : 1 ≤ m) (hm : m ≤ P) : m ∣ P.lcmUpto :=
  Finset.dvd_lcm (s := Finset.Icc 1 P) (f := id) (Finset.mem_Icc.2 ⟨h1, hm⟩)

theorem polyAnt_mem (P i : ℕ) (hi : 2 * i + 1 ≤ P) (a b : ℕ) :
    (P.lcmUpto : ℝ) * (polyAnt i b - polyAnt i a) ∈ intR := by
  unfold polyAnt
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  refine intR.sum_mem fun j hj => ?_
  have hj' : j ≤ i := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
  obtain ⟨q, hq⟩ : (i + j + 1) ∣ P.lcmUpto := lcmUpto_dvd (by omega) (by omega)
  have hne : ((i + j + 1 : ℕ) : ℝ) ≠ 0 := by positivity
  have hq' : (P.lcmUpto : ℝ) = ((i + j + 1 : ℕ) : ℝ) * q := by exact_mod_cast hq
  have : (P.lcmUpto : ℝ) * ((i.choose j : ℝ) * 70 ^ (i - j) * (-1) ^ j *
        ((b : ℝ) ^ (i + j + 1) / ((i + j + 1 : ℕ) : ℝ)) -
      (i.choose j : ℝ) * 70 ^ (i - j) * (-1) ^ j *
        ((a : ℝ) ^ (i + j + 1) / ((i + j + 1 : ℕ) : ℝ))) =
      (((i.choose j : ℤ) * 70 ^ (i - j) * (-1) ^ j * ((b : ℤ) ^ (i + j + 1) - (a : ℤ) ^ (i + j + 1)) *
        (q : ℤ) : ℤ) : ℝ) := by
    rw [hq']
    push_cast
    field_simp
  rw [this]; exact intCast_mem_intR _

/-- The decomposition of the `U^(-(n+1))` integral: an integer plus a multiple of a logarithm. -/
theorem negAnt_decomp (n D : ℕ) (hD : ∀ m, 1 ≤ m → m ≤ n → m ∣ D) (w : ℤ) {a b : ℝ}
    (ha : GoodEnd a) (hb : GoodEnd b) :
    (70 * D * 58800 ^ n * w : ℝ) * (negAnt n b - negAnt n a) -
      (70 * D * 58800 ^ n * w : ℝ) * ((2 * n).choose n : ℝ) / 70 ^ (2 * n + 1) *
        (Real.log (tT b) - Real.log (tT a)) ∈ intR := by
  obtain ⟨pa, qa, pa', qa', hta, hpa, hqa⟩ := ha
  obtain ⟨pb, qb, pb', qb', htb, hpb, hqb⟩ := hb
  have hn : n ∈ range (2 * n + 1) := Finset.mem_range.mpr (by omega)
  unfold negAnt
  rw [← sub_div, ← Finset.sum_sub_distrib, ← Finset.add_sum_erase _ _ hn]
  simp only [sub_self, phiE, ite_true]
  have hsplit : ∀ X : ℝ, (70 * D * 58800 ^ n * w : ℝ) *
      ((((2 * n).choose n : ℝ) * Real.log (tT b) - ((2 * n).choose n : ℝ) * Real.log (tT a) + X)
        / 70 ^ (2 * n + 1)) -
      (70 * D * 58800 ^ n * w : ℝ) * ((2 * n).choose n : ℝ) / 70 ^ (2 * n + 1) *
        (Real.log (tT b) - Real.log (tT a)) = (70 * D * 58800 ^ n * w : ℝ) * X / 70 ^ (2 * n + 1) := by
    intro X; field_simp; ring
  rw [hsplit, Finset.mul_sum, Finset.sum_div]
  refine intR.sum_mem fun j hj => ?_
  have hjn : j ≠ n := Finset.ne_of_mem_erase hj
  have hj2 : j < 2 * n + 1 := Finset.mem_range.mp (Finset.mem_of_mem_erase hj)
  have he0 : ((j : ℤ) - n) ≠ 0 := by omega
  have he : |((j : ℤ) - n)| ≤ n := by rw [abs_le]; constructor <;> omega
  simp only [he0, ite_false]
  have hmb := twelve_pow_mem n hpb hqb _ he
  have hma := twelve_pow_mem n hpa hqa _ he
  have hmd := lcm_div_mem hD _ he0 he
  rw [← htb] at hmb
  rw [← hta] at hma
  have he' : (((j : ℤ) - n : ℤ) : ℝ) ≠ 0 := by exact_mod_cast he0
  have key : (70 * D * 58800 ^ n * w : ℝ) *
      (((2 * n).choose j : ℝ) * (tT b ^ ((j : ℤ) - n) / (((j : ℤ) - n : ℤ) : ℝ)) -
        ((2 * n).choose j : ℝ) * (tT a ^ ((j : ℤ) - n) / (((j : ℤ) - n : ℤ) : ℝ))) /
        70 ^ (2 * n + 1) =
      (w : ℝ) * ((2 * n).choose j : ℝ) *
        ((12:ℝ) ^ n * tT b ^ ((j : ℤ) - n) - (12:ℝ) ^ n * tT a ^ ((j : ℤ) - n)) *
        ((D : ℝ) / (((j : ℤ) - n : ℤ) : ℝ)) := by
    rw [show (58800:ℝ) ^ n = 70 ^ (2 * n) * 12 ^ n by
      rw [pow_mul, ← mul_pow]; norm_num]
    field_simp
    ring
  push_cast at key ⊢
  rw [key]
  refine intR.mul_mem (intR.mul_mem (intR.mul_mem (intCast_mem_intR w) ?_)
    (intR.sub_mem hmb hma)) ?_
  · exact_mod_cast intCast_mem_intR ((2 * n).choose j : ℤ)
  · push_cast at hmd; exact hmd

/-- `Q = 2^(1054K) 3^(10K)`. -/
def qQ (K : ℕ) : ℕ := 2 ^ (1054 * K) * 3 ^ (10 * K)

/-- `M = 70 lcm(1,...,P) Q`, `P = 2048 K`. -/
noncomputable def bigM (K : ℕ) : ℝ := 70 * ((2048 * K).lcmUpto : ℝ) * (qQ K : ℝ)

/-- The coefficient `a` of the logarithm in `M ∫ F_P`. -/
noncomputable def logCoef (K : ℕ) : ℝ :=
  ∑ j1 ∈ range (1014 * K + 1), ∑ j2 ∈ range (1024 * K + 1), ∑ j3 ∈ range (1034 * K + 1),
    if j1 + j2 + j3 ≤ 2048 * K then
      bigM K * (coefT K j1 j2 j3 : ℝ) *
        ((2 * (2048 * K - (j1 + j2 + j3))).choose (2048 * K - (j1 + j2 + j3)) : ℝ) /
          70 ^ (2 * (2048 * K - (j1 + j2 + j3)) + 1)
    else 0

theorem bigM_coef_eq (K j1 j2 j3 : ℕ) (h1 : j1 ≤ 1014 * K) (h2 : j2 ≤ 1024 * K)
    (h3 : j3 ≤ 1034 * K) (hk : j1 + j2 + j3 ≤ 2048 * K) :
    ∃ w : ℤ, bigM K * (coefT K j1 j2 j3 : ℝ) =
      70 * ((2048 * K).lcmUpto : ℝ) * 58800 ^ (2048 * K - (j1 + j2 + j3)) * w := by
  obtain ⟨w, hw⟩ := dvd_QT_coef K j1 j2 j3 h1 h2 h3 hk
  refine ⟨w, ?_⟩
  have hw' : ((2 ^ (1054 * K) * 3 ^ (10 * K) * coefT K j1 j2 j3 : ℤ) : ℝ) =
      ((58800 ^ (2048 * K - (j1 + j2 + j3)) * w : ℤ) : ℝ) := by rw [hw]
  push_cast at hw'
  unfold bigM qQ
  push_cast
  rw [mul_assoc, hw']
  ring

theorem term_decomp (K j1 j2 j3 : ℕ) (h1 : j1 ≤ 1014 * K) (h2 : j2 ≤ 1024 * K)
    (h3 : j3 ≤ 1034 * K) {a b : ℕ} (ha : GoodEnd a) (hb : GoodEnd b) :
    bigM K * (coefT K j1 j2 j3 : ℝ) * (antK K (j1 + j2 + j3) b - antK K (j1 + j2 + j3) a) -
      (if j1 + j2 + j3 ≤ 2048 * K then
        bigM K * (coefT K j1 j2 j3 : ℝ) *
          ((2 * (2048 * K - (j1 + j2 + j3))).choose (2048 * K - (j1 + j2 + j3)) : ℝ) /
            70 ^ (2 * (2048 * K - (j1 + j2 + j3)) + 1)
      else 0) * (Real.log (tT b) - Real.log (tT a)) ∈ intR := by
  unfold antK
  split_ifs with hk
  · obtain ⟨w, hw⟩ := bigM_coef_eq K j1 j2 j3 h1 h2 h3 hk
    rw [hw]
    exact negAnt_decomp _ _ (fun m hm1 hm => lcmUpto_dvd hm1 (by omega)) w ha hb
  · rw [zero_mul, sub_zero]
    have hi : 2 * (j1 + j2 + j3 - (2048 * K + 1)) + 1 ≤ 2048 * K := by omega
    have hp := polyAnt_mem (2048 * K) _ hi a b
    have : bigM K * (coefT K j1 j2 j3 : ℝ) *
        (polyAnt (j1 + j2 + j3 - (2048 * K + 1)) b - polyAnt (j1 + j2 + j3 - (2048 * K + 1)) a) =
        (70 * (qQ K : ℝ) * (coefT K j1 j2 j3 : ℝ)) *
          (((2048 * K).lcmUpto : ℝ) *
            (polyAnt (j1 + j2 + j3 - (2048 * K + 1)) b - polyAnt (j1 + j2 + j3 - (2048 * K + 1)) a)) := by
      unfold bigM; ring
    rw [this]
    refine intR.mul_mem ?_ hp
    exact_mod_cast intCast_mem_intR (70 * (qQ K : ℤ) * coefT K j1 j2 j3)

theorem continuousOn_fP (K : ℕ) {a b : ℝ} (ha : 0 < a) (hb : b < 70) :
    ContinuousOn (fP K) (Set.Icc a b) := by
  unfold fP numer uU
  refine ContinuousOn.div (Continuous.continuousOn (by fun_prop))
    (Continuous.continuousOn (by fun_prop)) fun x hx => ?_
  have : x * (70 - x) ≠ 0 := mul_ne_zero (by linarith [hx.1]) (by linarith [hx.2])
  exact pow_ne_zero _ this

theorem integral_fP (K : ℕ) {a b : ℝ} (ha : 0 < a) (hab : a ≤ b) (hb : b < 70) :
    ∫ x in a..b, fP K x = antTot K b - antTot K a := by
  apply intervalIntegral.integral_eq_sub_of_hasDerivAt
  · intro x hx
    rw [Set.uIcc_of_le hab] at hx
    exact hasDerivAt_antTot K (by linarith [hx.1]) (by linarith [hx.2])
  · exact (continuousOn_fP K ha hb).intervalIntegrable_of_Icc hab

/-- `M ∫_a^b F_P = B + a (log t(b) - log t(a))` with `B` an integer. -/
theorem bigM_integral (K : ℕ) {a b : ℕ} (ha0 : 0 < a) (hab : a ≤ b) (hb : b < 70)
    (ha : GoodEnd a) (hb' : GoodEnd b) :
    ∃ B : ℤ, bigM K * ∫ x in (a:ℝ)..(b:ℝ), fP K x =
      B + logCoef K * (Real.log (tT b) - Real.log (tT a)) := by
  rw [integral_fP K (by exact_mod_cast ha0) (by exact_mod_cast hab) (by exact_mod_cast hb)]
  have hmem : bigM K * (antTot K b - antTot K a) -
      logCoef K * (Real.log (tT b) - Real.log (tT a)) ∈ intR := by
    unfold antTot logCoef
    simp only [← Finset.sum_sub_distrib, Finset.mul_sum, Finset.sum_mul, ← mul_sub]
    refine intR.sum_mem fun j1 hj1 => intR.sum_mem fun j2 hj2 => intR.sum_mem fun j3 hj3 => ?_
    have := term_decomp K j1 j2 j3 (Nat.lt_succ_iff.mp (Finset.mem_range.mp hj1))
      (Nat.lt_succ_iff.mp (Finset.mem_range.mp hj2)) (Nat.lt_succ_iff.mp (Finset.mem_range.mp hj3))
      ha hb'
    convert this using 2
    ring
  obtain ⟨B, hB⟩ := exists_int_of_mem_intR hmem
  exact ⟨B, by linarith⟩

theorem logCoef_mem (K : ℕ) : logCoef K ∈ intR := by
  unfold logCoef
  refine intR.sum_mem fun j1 hj1 => intR.sum_mem fun j2 hj2 => intR.sum_mem fun j3 hj3 => ?_
  split_ifs with hk
  · obtain ⟨w, hw⟩ := bigM_coef_eq K j1 j2 j3 (Nat.lt_succ_iff.mp (Finset.mem_range.mp hj1))
      (Nat.lt_succ_iff.mp (Finset.mem_range.mp hj2)) (Nat.lt_succ_iff.mp (Finset.mem_range.mp hj3)) hk
    rw [hw]
    set n := 2048 * K - (j1 + j2 + j3)
    have : 70 * ((2048 * K).lcmUpto : ℝ) * 58800 ^ n * (w : ℝ) * ((2 * n).choose n : ℝ) /
        70 ^ (2 * n + 1) =
        ((((2048 * K).lcmUpto : ℤ) * w * 12 ^ n * ((2 * n).choose n : ℤ) : ℤ) : ℝ) := by
      push_cast
      rw [show (58800:ℝ) ^ n = 70 ^ (2 * n) * 12 ^ n by rw [pow_mul, ← mul_pow]; norm_num]
      field_simp
      ring
    rw [this]; exact intCast_mem_intR _
  · exact intR.zero_mem

/-! The logarithm coefficient as a power-series coefficient: its sign and size -/

/-- The integer `S` with `a = D Q S / 4900^P`. -/
def sT (K : ℕ) : ℤ :=
  ∑ j1 ∈ range (1014 * K + 1), ∑ j2 ∈ range (1024 * K + 1), ∑ j3 ∈ range (1034 * K + 1),
    if j1 + j2 + j3 ≤ 2048 * K then
      coefT K j1 j2 j3 * 4900 ^ (j1 + j2 + j3) *
        ((2 * (2048 * K - (j1 + j2 + j3))).choose (2048 * K - (j1 + j2 + j3)) : ℤ)
    else 0

theorem logCoef_eq (K : ℕ) :
    logCoef K = ((2048 * K).lcmUpto : ℝ) * (qQ K : ℝ) / 4900 ^ (2048 * K) * (sT K : ℝ) := by
  unfold logCoef sT bigM
  push_cast
  simp only [Finset.mul_sum]
  refine sum_congr rfl fun j1 _ => sum_congr rfl fun j2 _ => sum_congr rfl fun j3 _ => ?_
  split_ifs with hk
  · set n := 2048 * K - (j1 + j2 + j3)
    have e1 : (4900:ℝ) ^ (2048 * K) = 4900 ^ n * 4900 ^ (j1 + j2 + j3) := by
      rw [← pow_add]; congr 1; omega
    have e2 : (70:ℝ) ^ (2 * n + 1) = 70 * 4900 ^ n := by
      rw [pow_succ, pow_mul]; norm_num; ring
    rw [e1, e2]
    field_simp
  · simp

/-- The numerator polynomial in the variable `s = -t`. -/
noncomputable def nPol (K : ℕ) : Polynomial ℤ :=
  (1176 * (1 - Polynomial.X) ^ 2 + 4900 * Polynomial.X) ^ (1014 * K) *
    (1200 * (1 - Polynomial.X) ^ 2 + 4900 * Polynomial.X) ^ (1024 * K) *
    (1225 * (1 - Polynomial.X) ^ 2 + 4900 * Polynomial.X) ^ (1034 * K)

/-- The truncation-free series `(1 - s)^(-P)`. -/
noncomputable def wSer (K : ℕ) : PowerSeries ℤ :=
  PowerSeries.mk fun n => ((2048 * K - 1 + n).choose (2048 * K - 1) : ℤ)

theorem wSer_mul (K : ℕ) (hK : 1 ≤ K) : (1 - PowerSeries.X) ^ (2048 * K) * wSer K = 1 := by
  have h := PowerSeries.mk_add_choose_mul_one_sub_pow_eq_one ℤ (2048 * K - 1)
  rw [show 2048 * K - 1 + 1 = 2048 * K by omega] at h
  rw [mul_comm]; exact h

theorem coeff_one_sub_X_pow_two_mul (n : ℕ) :
    PowerSeries.coeff n ((1 - PowerSeries.X : PowerSeries ℤ) ^ (2 * n)) =
      (-1) ^ n * ((2 * n).choose n : ℤ) := by
  have h0 : ((Polynomial.X + Polynomial.C (-1 : ℤ) : Polynomial ℤ) : PowerSeries ℤ) =
      PowerSeries.X - 1 := by
    rw [Polynomial.coe_add, Polynomial.coe_X, Polynomial.coe_C, map_neg, map_one, sub_eq_add_neg]
  have h1 : ((1 - PowerSeries.X : PowerSeries ℤ) ^ (2 * n)) =
      (((Polynomial.X + Polynomial.C (-1 : ℤ)) ^ (2 * n) : Polynomial ℤ) : PowerSeries ℤ) := by
    rw [Polynomial.coe_pow, h0, pow_mul, pow_mul]
    congr 1
    ring
  rw [h1, Polynomial.coeff_coe, Polynomial.coeff_X_add_C_pow,
    show 2 * n - n = n by omega]

theorem coe_nPol (K : ℕ) : ((nPol K : Polynomial ℤ) : PowerSeries ℤ) =
    ((1176 : PowerSeries ℤ) * (1 - PowerSeries.X) ^ 2 - (-4900 * PowerSeries.X)) ^ (1014 * K) *
      ((1200 : PowerSeries ℤ) * (1 - PowerSeries.X) ^ 2 - (-4900 * PowerSeries.X)) ^ (1024 * K) *
      ((1225 : PowerSeries ℤ) * (1 - PowerSeries.X) ^ 2 - (-4900 * PowerSeries.X)) ^ (1034 * K) := by
  rw [← Polynomial.coeToPowerSeries.ringHom_apply]
  simp only [nPol, map_mul, map_pow, map_add, map_sub, map_one, map_ofNat,
    Polynomial.coeToPowerSeries.ringHom_apply, Polynomial.coe_X, sub_neg_eq_add, neg_mul]

theorem psC_eq (z : ℤ) : PowerSeries.C z = (z : PowerSeries ℤ) := by
  simp

theorem coeff_nPol_wSer (K : ℕ) (hK : 1 ≤ K) :
    PowerSeries.coeff (2048 * K) ((nPol K : PowerSeries ℤ) * wSer K) = sT K := by
  rw [coe_nPol, expand_triple, Finset.sum_mul, map_sum]
  unfold sT
  refine sum_congr rfl fun j1 hj1 => ?_
  rw [Finset.sum_mul, map_sum]
  refine sum_congr rfl fun j2 hj2 => ?_
  rw [Finset.sum_mul, map_sum]
  refine sum_congr rfl fun j3 hj3 => ?_
  have h1 := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj1)
  have h2 := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj2)
  have h3 := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj3)
  set k := j1 + j2 + j3 with hk
  set m := (1014 * K - j1) + (1024 * K - j2) + (1034 * K - j3) with hm
  have e : ((coefT K j1 j2 j3 : PowerSeries ℤ) * (-4900 * PowerSeries.X) ^ k *
      ((1 - PowerSeries.X) ^ 2) ^ m) * wSer K =
      PowerSeries.X ^ k * (PowerSeries.C (coefT K j1 j2 j3 * (-4900) ^ k) *
        ((1 - PowerSeries.X) ^ (2 * m) * wSer K)) := by
    rw [← pow_mul, psC_eq]
    push_cast
    ring
  rw [e, PowerSeries.coeff_X_pow_mul', PowerSeries.coeff_C_mul]
  split_ifs with hkP
  · set n := 2048 * K - k with hn
    have e2 : (1 - PowerSeries.X : PowerSeries ℤ) ^ (2 * m) * wSer K =
        (1 - PowerSeries.X) ^ (2 * n) := by
      rw [show 2 * m = 2 * n + 2048 * K by omega, pow_add, mul_assoc, wSer_mul K hK, mul_one]
    rw [e2, coeff_one_sub_X_pow_two_mul]
    have e3 : (-4900 : ℤ) ^ k * (-1) ^ n = 4900 ^ k := by
      rw [neg_pow, mul_comm ((-1:ℤ) ^ k), mul_assoc, ← pow_add,
        show k + n = 2 * (1024 * K) by omega, pow_mul]
      norm_num
    calc coefT K j1 j2 j3 * (-4900) ^ k * ((-1) ^ n * ((2 * n).choose n : ℤ))
        = coefT K j1 j2 j3 * ((-4900) ^ k * (-1) ^ n) * ((2 * n).choose n : ℤ) := by ring
      _ = _ := by rw [e3]
  · rfl

theorem coeff_nPol_wSer_eq_sum (K : ℕ) :
    PowerSeries.coeff (2048 * K) ((nPol K : PowerSeries ℤ) * wSer K) =
      ∑ i ∈ range (2048 * K + 1),
        (nPol K).coeff i * ((2048 * K - 1 + (2048 * K - i)).choose (2048 * K - 1) : ℤ) := by
  rw [PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [Polynomial.coeff_coe, wSer, PowerSeries.coeff_mk]

/-- Polynomials with nonnegative coefficients. -/
def NonnegCoeff (p : Polynomial ℤ) : Prop := ∀ i, 0 ≤ p.coeff i

theorem NonnegCoeff.mul {p q : Polynomial ℤ} (hp : NonnegCoeff p) (hq : NonnegCoeff q) :
    NonnegCoeff (p * q) := fun i => by
  rw [Polynomial.coeff_mul]
  exact Finset.sum_nonneg fun x _ => mul_nonneg (hp _) (hq _)

theorem NonnegCoeff.pow {p : Polynomial ℤ} (hp : NonnegCoeff p) (n : ℕ) :
    NonnegCoeff (p ^ n) := by
  induction n with
  | zero => intro i; rw [pow_zero, Polynomial.coeff_one]; split_ifs <;> norm_num
  | succ n ih => rw [pow_succ]; exact ih.mul hp

theorem nonnegCoeff_quad (a b c : ℤ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    NonnegCoeff (Polynomial.C a * Polynomial.X ^ 2 + Polynomial.C b * Polynomial.X + Polynomial.C c) :=
  fun i => by
    simp only [Polynomial.coeff_add, Polynomial.coeff_C_mul, Polynomial.coeff_X_pow,
      Polynomial.coeff_X, Polynomial.coeff_C]
    split_ifs <;> simp <;> omega

theorem nonnegCoeff_nPol (K : ℕ) : NonnegCoeff (nPol K) := by
  have q : ∀ c : ℤ, 0 ≤ c → 2 * c ≤ 4900 →
      NonnegCoeff (Polynomial.C c * (1 - Polynomial.X) ^ 2 + 4900 * Polynomial.X) := by
    intro c hc hc'
    have e : (Polynomial.C c * (1 - Polynomial.X) ^ 2 + 4900 * Polynomial.X) =
        Polynomial.C c * Polynomial.X ^ 2 + Polynomial.C (4900 - 2 * c) * Polynomial.X +
          Polynomial.C c := by
      rw [map_sub, map_mul, map_ofNat, map_ofNat]; ring
    rw [e]; exact nonnegCoeff_quad _ _ _ hc (by omega) hc
  unfold nPol
  have h1 := q 1176 (by norm_num) (by norm_num)
  have h2 := q 1200 (by norm_num) (by norm_num)
  have h3 := q 1225 (by norm_num) (by norm_num)
  rw [map_ofNat] at h1 h2 h3
  exact ((h1.pow _).mul (h2.pow _)).mul (h3.pow _)

theorem sT_pos (K : ℕ) (hK : 1 ≤ K) : 0 < sT K := by
  rw [← coeff_nPol_wSer K hK, coeff_nPol_wSer_eq_sum]
  have hn := nonnegCoeff_nPol K
  have h0 : 0 < (nPol K).coeff 0 := by
    rw [Polynomial.coeff_zero_eq_eval_zero]
    simp [nPol]
  have hc : 0 < (((2048 * K - 1 + (2048 * K - 0)).choose (2048 * K - 1) : ℕ) : ℤ) := by
    exact_mod_cast Nat.choose_pos (by omega)
  calc (0:ℤ) < (nPol K).coeff 0 * ((2048 * K - 1 + (2048 * K - 0)).choose (2048 * K - 1) : ℤ) :=
        mul_pos h0 hc
    _ ≤ _ := Finset.single_le_sum (f := fun i =>
        (nPol K).coeff i * ((2048 * K - 1 + (2048 * K - i)).choose (2048 * K - 1) : ℤ))
        (fun i _ => mul_nonneg (hn i) (Nat.cast_nonneg _)) (Finset.mem_range.mpr (by omega))

theorem choose_mul_pow_le_one (a b : ℕ) {σ : ℝ} (h0 : 0 ≤ σ) (h1 : σ ≤ 1) :
    ((a + b).choose a : ℝ) * σ ^ b * (1 - σ) ^ a ≤ 1 := by
  have h := add_pow σ (1 - σ) (a + b)
  rw [add_sub_cancel, one_pow] at h
  have hb : b ∈ range (a + b + 1) := Finset.mem_range.mpr (by omega)
  have := Finset.single_le_sum (f := fun m => σ ^ m * (1 - σ) ^ (a + b - m) * ((a + b).choose m : ℝ))
    (fun m _ => by have : 0 ≤ 1 - σ := by linarith
                   positivity) hb
  rw [show a + b - b = a by omega] at this
  rw [Nat.choose_symm_add]
  linarith

/-- The Cauchy-type bound at `s = 5/19`. -/
theorem sT_le (K : ℕ) (hK : 1 ≤ K) :
    (sT K : ℝ) * (5 / 19) ^ (2048 * K) * (14 / 19) ^ (2048 * K - 1) ≤
      ((1176:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19)) ^ (1014 * K) *
        ((1200:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19)) ^ (1024 * K) *
        ((1225:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19)) ^ (1034 * K) := by
  set σ : ℝ := 5 / 19 with hσ
  have hev : (nPol K).eval₂ (Int.castRingHom ℝ) σ =
      ((1176:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19)) ^ (1014 * K) *
        ((1200:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19)) ^ (1024 * K) *
        ((1225:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19)) ^ (1034 * K) := by
    simp only [nPol, Polynomial.eval₂_mul, Polynomial.eval₂_pow, Polynomial.eval₂_add,
      Polynomial.eval₂_sub, Polynomial.eval₂_one, Polynomial.eval₂_X, Polynomial.eval₂_ofNat]
    rw [hσ]; norm_num
  rw [← hev, Polynomial.eval₂_eq_sum_range' _ (n := (nPol K).natDegree + 2048 * K + 1) (by omega)]
  have hn := nonnegCoeff_nPol K
  rw [← coeff_nPol_wSer K hK, coeff_nPol_wSer_eq_sum]
  push_cast
  rw [Finset.sum_mul, Finset.sum_mul]
  calc ∑ i ∈ range (2048 * K + 1), ((nPol K).coeff i : ℝ) *
          ((2048 * K - 1 + (2048 * K - i)).choose (2048 * K - 1) : ℝ) * σ ^ (2048 * K) *
          (14 / 19) ^ (2048 * K - 1)
      ≤ ∑ i ∈ range (2048 * K + 1), ((nPol K).coeff i : ℝ) * σ ^ i := by
        refine Finset.sum_le_sum fun i hi => ?_
        have hi' : i ≤ 2048 * K := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
        have hc : (0:ℝ) ≤ ((nPol K).coeff i : ℝ) := by exact_mod_cast hn i
        have hb := choose_mul_pow_le_one (2048 * K - 1) (2048 * K - i)
          (σ := σ) (by norm_num) (by norm_num)
        rw [show 1 - σ = 14 / 19 by norm_num] at hb
        have hs : σ ^ (2048 * K) = σ ^ i * σ ^ (2048 * K - i) := by
          rw [← pow_add]; congr 1; omega
        rw [hs]
        have hsi : 0 ≤ σ ^ i := by positivity
        calc ((nPol K).coeff i : ℝ) *
              ((2048 * K - 1 + (2048 * K - i)).choose (2048 * K - 1) : ℝ) *
              (σ ^ i * σ ^ (2048 * K - i)) * (14 / 19) ^ (2048 * K - 1)
            = ((nPol K).coeff i : ℝ) * σ ^ i *
              (((2048 * K - 1 + (2048 * K - i)).choose (2048 * K - 1) : ℝ) *
                σ ^ (2048 * K - i) * (14 / 19) ^ (2048 * K - 1)) := by ring
          _ ≤ ((nPol K).coeff i : ℝ) * σ ^ i * 1 :=
              mul_le_mul_of_nonneg_left hb (mul_nonneg hc hsi)
          _ = _ := mul_one _
    _ ≤ ∑ i ∈ range ((nPol K).natDegree + 2048 * K + 1),
          (Int.castRingHom ℝ) ((nPol K).coeff i) * σ ^ i := by
        simp only [eq_intCast]
        exact Finset.sum_le_sum_of_subset_of_nonneg
          (Finset.range_subset_range.mpr (by omega))
          (fun i _ _ => mul_nonneg (by exact_mod_cast hn i) (by positivity))

/-! Real bounds for the integrand -/

/-- The `K`-th root of the integrand's numerator over `U^P`, in `z = (x - 35)^2`. -/
noncomputable def gZ (z : ℝ) : ℝ :=
  (z - 49) ^ 1014 * (z - 25) ^ 1024 * z ^ 1034 / (1225 - z) ^ 2048

theorem fP_eq_gZ (K : ℕ) (x : ℝ) :
    fP K x = gZ ((x - 35) ^ 2) ^ K / (1225 - (x - 35) ^ 2) := by
  have h1 : 1176 - uU x = (x - 35) ^ 2 - 49 := by unfold uU; ring
  have h2 : 1200 - uU x = (x - 35) ^ 2 - 25 := by unfold uU; ring
  have h3 : 1225 - uU x = (x - 35) ^ 2 := by unfold uU; ring
  have h4 : uU x = 1225 - (x - 35) ^ 2 := by unfold uU; ring
  have key : ∀ z : ℝ, (z - 49) ^ (1014 * K) * (z - 25) ^ (1024 * K) * z ^ (1034 * K) /
      (1225 - z) ^ (2048 * K + 1) = gZ z ^ K / (1225 - z) := by
    intro z
    unfold gZ
    rw [div_pow, mul_pow, mul_pow, ← pow_mul, ← pow_mul, ← pow_mul, ← pow_mul, pow_succ, div_div]
  unfold fP numer
  rw [h1, h2, h3, h4]
  exact key _

theorem log_gZ_eq {A B C D : ℝ} (hA : 0 < A) (hB : 0 < B) (hC : 0 < C) (hD : 0 < D) :
    Real.log (A ^ 1014 * B ^ 1024 * C ^ 1034 / D ^ 2048) =
      1014 * Real.log A + 1024 * Real.log B + 1034 * Real.log C - 2048 * Real.log D := by
  rw [Real.log_div (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow, Real.log_pow,
    Real.log_pow]
  push_cast; ring

theorem gZ_nonneg {z : ℝ} (h0 : 0 ≤ z) (h49 : z ≤ 49) : 0 ≤ gZ z := by
  unfold gZ
  have : 0 < 1225 - z := by linarith
  exact div_nonneg (mul_nonneg (mul_nonneg (Even.pow_nonneg ⟨507, by norm_num⟩ _)
    (Even.pow_nonneg ⟨512, by norm_num⟩ _)) (pow_nonneg h0 _)) (by positivity)

theorem gZ_le_one {z : ℝ} (h0 : 0 ≤ z) (h25 : z ≤ 25) : gZ z ≤ Real.exp (-56729 / 10) := by
  rcases h0.eq_or_lt with rfl | h0
  · unfold gZ
    rw [zero_pow (by norm_num : 1034 ≠ 0), mul_zero, zero_div]; positivity
  rcases h25.eq_or_lt with rfl | h25
  · unfold gZ
    rw [sub_self, zero_pow (by norm_num : 1024 ≠ 0), mul_zero, zero_mul, zero_div]; positivity
  have e : gZ z = (49 - z) ^ 1014 * (25 - z) ^ 1024 * z ^ 1034 / (1225 - z) ^ 2048 := by
    unfold gZ
    rw [show z - 49 = -(49 - z) by ring, show z - 25 = -(25 - z) by ring,
      Even.neg_pow ⟨507, by norm_num⟩, Even.neg_pow ⟨512, by norm_num⟩]
  rw [e]
  have hpos : 0 < (49 - z) ^ 1014 * (25 - z) ^ 1024 * z ^ 1034 / (1225 - z) ^ 2048 := by
    have h1 : 0 < 49 - z := by linarith
    have h2 : 0 < 25 - z := by linarith
    have h4 : 0 < 1225 - z := by linarith
    exact div_pos (mul_pos (mul_pos (pow_pos h1 _) (pow_pos h2 _)) (pow_pos h0 _)) (pow_pos h4 _)
  rw [← Real.log_le_iff_le_exp hpos, log_gZ_eq (by linarith) (by linarith) h0 (by linarith)]
  exact phi1_le h0 h25

theorem gZ_le_two {z : ℝ} (h25 : 25 ≤ z) (h49 : z ≤ 49) : gZ z ≤ Real.exp (-5670) := by
  rcases h25.eq_or_lt with rfl | h25
  · unfold gZ
    rw [sub_self, zero_pow (by norm_num : 1024 ≠ 0), mul_zero, zero_mul, zero_div]; positivity
  rcases h49.eq_or_lt with rfl | h49
  · unfold gZ
    rw [sub_self, zero_pow (by norm_num : 1014 ≠ 0), zero_mul, zero_mul, zero_div]; positivity
  have e : gZ z = (49 - z) ^ 1014 * (z - 25) ^ 1024 * z ^ 1034 / (1225 - z) ^ 2048 := by
    unfold gZ
    rw [show z - 49 = -(49 - z) by ring, Even.neg_pow ⟨507, by norm_num⟩]
  rw [e]
  have hpos : 0 < (49 - z) ^ 1014 * (z - 25) ^ 1024 * z ^ 1034 / (1225 - z) ^ 2048 := by
    have h1 : 0 < 49 - z := by linarith
    have h2 : 0 < z - 25 := by linarith
    have h3 : 0 < z := by linarith
    have h4 : 0 < 1225 - z := by linarith
    exact div_pos (mul_pos (mul_pos (pow_pos h1 _) (pow_pos h2 _)) (pow_pos h3 _)) (pow_pos h4 _)
  rw [← Real.log_le_iff_le_exp hpos, log_gZ_eq (by linarith) (by linarith) (by linarith)
    (by linarith)]
  exact phi2_le h25 h49

theorem gZ_ge_low {z : ℝ} (ha : 3899877601 / 100000000 ≤ z) (hb : z ≤ 1560001 / 40000) :
    Real.exp (-56715 / 10) ≤ gZ z := by
  have e : gZ z = (49 - z) ^ 1014 * (z - 25) ^ 1024 * z ^ 1034 / (1225 - z) ^ 2048 := by
    unfold gZ
    rw [show z - 49 = -(49 - z) by ring, Even.neg_pow ⟨507, by norm_num⟩]
  rw [e]
  have hlow : Real.exp (-56715 / 10) ≤
      (49 - 1560001 / 40000) ^ 1014 * (3899877601 / 100000000 - 25) ^ 1024 *
        (3899877601 / 100000000) ^ 1034 / (1225 - 3899877601 / 100000000) ^ 2048 := by
    have hpos : (0:ℝ) < (49 - 1560001 / 40000) ^ 1014 * (3899877601 / 100000000 - 25) ^ 1024 *
        (3899877601 / 100000000) ^ 1034 / (1225 - 3899877601 / 100000000) ^ 2048 :=
      div_pos (mul_pos (mul_pos (pow_pos (by norm_num) _) (pow_pos (by norm_num) _))
        (pow_pos (by norm_num) _)) (pow_pos (by norm_num) _)
    rw [← Real.exp_log hpos, Real.exp_le_exp, log_gZ_eq (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)]
    exact phi_low_ge
  refine hlow.trans ?_
  have n1 : 0 ≤ 49 - z := by linarith
  have n2 : 0 ≤ z - 25 := by linarith
  have n3 : 0 ≤ z := by linarith
  apply div_le_div₀ (mul_nonneg (mul_nonneg (pow_nonneg n1 _) (pow_nonneg n2 _)) (pow_nonneg n3 _))
    (mul_le_mul (mul_le_mul (pow_le_pow_left₀ (by norm_num) (by linarith) _)
      (pow_le_pow_left₀ (by norm_num) (by linarith) _) (pow_nonneg (by norm_num) _)
      (pow_nonneg n1 _))
      (pow_le_pow_left₀ (by norm_num) ha _) (pow_nonneg (by norm_num) _)
      (mul_nonneg (pow_nonneg n1 _) (pow_nonneg n2 _)))
    (pow_pos (by linarith) _)
    (pow_le_pow_left₀ (by linarith) (by linarith) _)

/-! Bounds for the two integrals -/

theorem fP_nonneg (K : ℕ) {x : ℝ} (h35 : 35 ≤ x) (h42 : x ≤ 42) : 0 ≤ fP K x := by
  rw [fP_eq_gZ]
  have hz : (x - 35) ^ 2 ≤ 49 := by nlinarith
  have := gZ_nonneg (sq_nonneg (x - 35)) hz
  have : 0 < 1225 - (x - 35) ^ 2 := by linarith
  positivity

theorem fP_le_one (K : ℕ) {x : ℝ} (h35 : 35 ≤ x) (h40 : x ≤ 40) :
    fP K x ≤ Real.exp (-56729 / 10) ^ K / 1200 := by
  rw [fP_eq_gZ]
  have hz : (x - 35) ^ 2 ≤ 25 := by nlinarith
  have h0 := gZ_nonneg (sq_nonneg (x - 35)) (by linarith)
  have h1 := gZ_le_one (sq_nonneg (x - 35)) hz
  apply div_le_div₀ (by positivity) (pow_le_pow_left₀ h0 h1 _) (by norm_num) (by linarith)

theorem fP_le_two (K : ℕ) {x : ℝ} (h40 : 40 ≤ x) (h42 : x ≤ 42) :
    fP K x ≤ Real.exp (-5670) ^ K / 1176 := by
  rw [fP_eq_gZ]
  have hz : (x - 35) ^ 2 ≤ 49 := by nlinarith
  have hz' : 25 ≤ (x - 35) ^ 2 := by nlinarith
  have h0 := gZ_nonneg (sq_nonneg (x - 35)) hz
  have h1 := gZ_le_two hz' hz
  apply div_le_div₀ (by positivity) (pow_le_pow_left₀ h0 h1 _) (by norm_num) (by linarith)

theorem fP_ge_low (K : ℕ) {x : ℝ} (ha : 35 + 62449 / 10000 ≤ x) (hb : x ≤ 35 + 6245 / 1000) :
    Real.exp (-56715 / 10) ^ K / 1225 ≤ fP K x := by
  rw [fP_eq_gZ]
  have hza : 3899877601 / 100000000 ≤ (x - 35) ^ 2 := by nlinarith
  have hzb : (x - 35) ^ 2 ≤ 1560001 / 40000 := by nlinarith
  have h1 := gZ_ge_low hza hzb
  apply div_le_div₀ (pow_nonneg ((Real.exp_pos _).le.trans h1) _)
    (pow_le_pow_left₀ (by positivity) h1 _) (by nlinarith) (by nlinarith)

theorem integral_one_bounds (K : ℕ) :
    0 ≤ ∫ x in (35:ℝ)..40, fP K x ∧
      ∫ x in (35:ℝ)..40, fP K x ≤ 5 * (Real.exp (-56729 / 10) ^ K / 1200) := by
  have hint : IntervalIntegrable (fP K) MeasureTheory.volume 35 40 :=
    (continuousOn_fP K (a := 35) (b := 40) (by norm_num) (by norm_num)).intervalIntegrable_of_Icc
    (by norm_num)
  constructor
  · exact intervalIntegral.integral_nonneg (by norm_num) fun x hx => fP_nonneg K hx.1 (by linarith [hx.2])
  · have := intervalIntegral.integral_mono_on (by norm_num) hint (continuous_const.intervalIntegrable _ _)
      (fun x hx => fP_le_one K hx.1 hx.2)
    rw [intervalIntegral.integral_const, smul_eq_mul] at this
    norm_num at this ⊢
    linarith

theorem integral_two_bounds (K : ℕ) :
    Real.exp (-56715 / 10) ^ K / 1225 / 10000 ≤ ∫ x in (40:ℝ)..42, fP K x ∧
      ∫ x in (40:ℝ)..42, fP K x ≤ 2 * (Real.exp (-5670) ^ K / 1176) := by
  have hint : IntervalIntegrable (fP K) MeasureTheory.volume 40 42 :=
    (continuousOn_fP K (a := 40) (b := 42) (by norm_num) (by norm_num)).intervalIntegrable_of_Icc
    (by norm_num)
  constructor
  · have hsub : ∫ x in (35 + 62449 / 10000 : ℝ)..(35 + 6245 / 1000), fP K x ≤
        ∫ x in (40:ℝ)..42, fP K x := by
      apply intervalIntegral.integral_mono_interval (by norm_num) (by norm_num) (by norm_num)
      · rw [Filter.EventuallyLE, MeasureTheory.ae_restrict_iff' measurableSet_Ioc]
        exact Filter.Eventually.of_forall fun x hx => fP_nonneg K (by linarith [hx.1]) hx.2
      · exact hint
    have hint' : IntervalIntegrable (fP K) MeasureTheory.volume (35 + 62449 / 10000)
        (35 + 6245 / 1000) := (continuousOn_fP K (a := 35 + 62449 / 10000) (b := 35 + 6245 / 1000)
      (by norm_num) (by norm_num)).intervalIntegrable_of_Icc (by norm_num)
    have := intervalIntegral.integral_mono_on (by norm_num) (continuous_const.intervalIntegrable _ _) hint'
      (fun x hx => fP_ge_low K hx.1 hx.2)
    rw [intervalIntegral.integral_const, smul_eq_mul] at this
    have e : (35 + 6245 / 1000 - (35 + 62449 / 10000) : ℝ) = 1 / 10000 := by norm_num
    rw [e] at this
    linarith
  · have := intervalIntegral.integral_mono_on (by norm_num) hint (continuous_const.intervalIntegrable _ _)
      (fun x hx => fP_le_two K hx.1 hx.2)
    rw [intervalIntegral.integral_const, smul_eq_mul] at this
    norm_num at this ⊢
    linarith

/-! Assembly -/

theorem log_R_le :
    1054 * Real.log 2 + 10 * Real.log 3 + 1014 * Real.log 3551 + 1024 * Real.log 3575
      + 1034 * Real.log 3600 - 2048 * Real.log 2375 ≤ 9958 := by
  have t1 := log_le_ratio (q := 3551) (s := 3600) (by norm_num) (by norm_num)
  have t2 := log_le_ratio (q := 3575) (s := 3600) (by norm_num) (by norm_num)
  have t3 := ratio_le_log (q := 2375) (s := 2400) (by norm_num) (by norm_num)
  have e1 := log_eq_smooth (s := 3600) 4 2 2 0 0 (by norm_num)
  have e2 := log_eq_smooth (s := 2400) 5 1 2 0 0 (by norm_num)
  push_cast at e1 e2
  norm_num at t1 t2 t3
  linarith [log_two_bounds.1, log_two_bounds.2, log_three_bounds.1, log_three_bounds.2,
    log_five_bounds.1, log_five_bounds.2]

theorem qQ_eq_exp (K : ℕ) :
    (qQ K : ℝ) = Real.exp (K * (1054 * Real.log 2 + 10 * Real.log 3)) := by
  unfold qQ
  push_cast
  rw [mul_add, Real.exp_add, show (K:ℝ) * (1054 * Real.log 2) = ((1054 * K : ℕ) : ℝ) * Real.log 2 by
      push_cast; ring,
    show (K:ℝ) * (10 * Real.log 3) = ((10 * K : ℕ) : ℝ) * Real.log 3 by push_cast; ring,
    Real.exp_nat_mul, Real.exp_nat_mul, Real.exp_log (by norm_num), Real.exp_log (by norm_num)]

theorem lcm_lt_exp (K : ℕ) (hK : 17 ≤ K) :
    ((2048 * K).lcmUpto : ℝ) < Real.exp (28 / 25 * (2048 * K)) := by
  have h := log_lcmUpto_lt (2048 * K) (by omega)
  have hpos : (0:ℝ) < ((2048 * K).lcmUpto : ℝ) := by exact_mod_cast Nat.lcmUpto_pos _
  rw [Real.log_lt_iff_lt_exp hpos] at h
  push_cast at h
  exact h

/-- The exponent of the bound for `a`. -/
theorem logCoef_exponent_le :
    1054 * Real.log 2 + 10 * Real.log 3
      + 1014 * Real.log ((1176:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19))
      + 1024 * Real.log ((1200:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19))
      + 1034 * Real.log ((1225:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19))
      - 2048 * Real.log 4900 - 2048 * Real.log (5 / 19) - 2048 * Real.log (14 / 19) ≤ 9994 := by
  have e1 : ((1176:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19)) = 14 ^ 2 * 3551 / 19 ^ 2 := by norm_num
  have e2 : ((1200:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19)) = 14 ^ 2 * 3575 / 19 ^ 2 := by norm_num
  have e3 : ((1225:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19)) = 14 ^ 2 * 3600 / 19 ^ 2 := by norm_num
  have l : ∀ q : ℝ, 0 < q → Real.log (14 ^ 2 * q / 19 ^ 2) =
      2 * Real.log 2 + 2 * Real.log 7 + Real.log q - 2 * Real.log 19 := by
    intro q hq
    rw [Real.log_div (by positivity) (by positivity), Real.log_mul (by positivity) hq.ne',
      Real.log_pow, Real.log_pow, show (14:ℝ) = 2 * 7 by norm_num,
      Real.log_mul (by norm_num) (by norm_num)]
    push_cast; ring
  rw [e1, e2, e3, l _ (by norm_num), l _ (by norm_num), l _ (by norm_num),
    Real.log_div (by norm_num) (by norm_num), Real.log_div (by norm_num) (by norm_num)]
  have h4900 := log_eq_smooth (s := 4900) 2 0 2 2 0 (by norm_num)
  have h14 := log_eq_smooth (s := 14) 1 0 0 1 0 (by norm_num)
  have t19 := ratio_le_log (q := 19) (s := 20) (by norm_num) (by norm_num)
  have h20 := log_eq_smooth (s := 20) 2 0 1 0 0 (by norm_num)
  have hR := log_R_le
  have t3 := ratio_le_log (q := 2375) (s := 2400) (by norm_num) (by norm_num)
  have e2400 := log_eq_smooth (s := 2400) 5 1 2 0 0 (by norm_num)
  have h2375 : Real.log 2375 = 3 * Real.log 5 + Real.log 19 := by
    rw [show (2375:ℝ) = 5 ^ 3 * 19 by norm_num, Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]; push_cast; ring
  push_cast at h4900 h14 h20 e2400
  norm_num at t19 t3
  linarith [log_two_bounds.1, log_two_bounds.2, log_three_bounds.1, log_three_bounds.2,
    log_five_bounds.1, log_five_bounds.2, log_seven_bounds.1, log_seven_bounds.2]

/-- `a < exp(6P)`. -/
theorem logCoef_lt (K : ℕ) (hK : 17 ≤ K) : logCoef K < Real.exp (6 * (2048 * K)) := by
  have hK1 : 1 ≤ K := by omega
  set D : ℝ := ((2048 * K).lcmUpto : ℝ) with hD
  have hD0 : 0 < D := by rw [hD]; exact_mod_cast Nat.lcmUpto_pos _
  have hDlt : D < Real.exp (28 / 25 * (2048 * K)) := lcm_lt_exp K hK
  have hs := sT_le K hK1
  set A1 : ℝ := (1176:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19) with hA1
  set A2 : ℝ := (1200:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19) with hA2
  set A3 : ℝ := (1225:ℝ) * (14 / 19) ^ 2 + 4900 * (5 / 19) with hA3
  have hA1p : 0 < A1 := by rw [hA1]; norm_num
  have hA2p : 0 < A2 := by rw [hA2]; norm_num
  have hA3p : 0 < A3 := by rw [hA3]; norm_num
  have hden : 0 < (5 / 19 : ℝ) ^ (2048 * K) * (14 / 19) ^ (2048 * K - 1) := by positivity
  have hsT : (sT K : ℝ) ≤ A1 ^ (1014 * K) * A2 ^ (1024 * K) * A3 ^ (1034 * K) /
      ((5 / 19 : ℝ) ^ (2048 * K) * (14 / 19) ^ (2048 * K - 1)) := by
    rw [le_div_iff₀ hden]; linarith
  set E : ℝ := (qQ K : ℝ) / 4900 ^ (2048 * K) *
    (A1 ^ (1014 * K) * A2 ^ (1024 * K) * A3 ^ (1034 * K) /
      ((5 / 19 : ℝ) ^ (2048 * K) * (14 / 19) ^ (2048 * K - 1))) with hE
  have hEpos : 0 < E := by
    rw [hE]; unfold qQ; positivity
  have hle : logCoef K ≤ D * E := by
    rw [logCoef_eq, hE, ← hD]
    have : 0 ≤ D * (qQ K : ℝ) / 4900 ^ (2048 * K) := by unfold qQ; positivity
    calc D * (qQ K : ℝ) / 4900 ^ (2048 * K) * (sT K : ℝ)
        ≤ D * (qQ K : ℝ) / 4900 ^ (2048 * K) *
          (A1 ^ (1014 * K) * A2 ^ (1024 * K) * A3 ^ (1034 * K) /
            ((5 / 19 : ℝ) ^ (2048 * K) * (14 / 19) ^ (2048 * K - 1))) :=
          mul_le_mul_of_nonneg_left hsT this
      _ = _ := by ring
  have hEexp : E = Real.exp (K * (1054 * Real.log 2 + 10 * Real.log 3)
      + K * (1014 * Real.log A1 + 1024 * Real.log A2 + 1034 * Real.log A3)
      - 2048 * K * Real.log 4900 - 2048 * K * Real.log (5 / 19)
      - (2048 * K - 1) * Real.log (14 / 19)) := by
    have hQp : (0:ℝ) < (qQ K : ℝ) := by unfold qQ; positivity
    have hlogE : Real.log E = K * (1054 * Real.log 2 + 10 * Real.log 3)
        + K * (1014 * Real.log A1 + 1024 * Real.log A2 + 1034 * Real.log A3)
        - 2048 * K * Real.log 4900 - 2048 * K * Real.log (5 / 19)
        - (2048 * K - 1) * Real.log (14 / 19) := by
      rw [hE, Real.log_mul (by positivity) (by positivity),
        Real.log_div (by positivity) (by positivity), Real.log_div (by positivity) (by positivity),
        Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
        Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow, Real.log_pow,
        Real.log_pow, Real.log_pow, Real.log_pow, qQ_eq_exp, Real.log_exp]
      push_cast [Nat.cast_sub (show 1 ≤ 2048 * K by omega)]
      ring
    rw [← hlogE, Real.exp_log hEpos]
  have hexp := logCoef_exponent_le
  have hl1419 : Real.log (14 / 19) < 0 := Real.log_neg (by norm_num) (by norm_num)
  have hK0 : (0:ℝ) ≤ K := Nat.cast_nonneg K
  calc logCoef K ≤ D * E := hle
    _ < Real.exp (28 / 25 * (2048 * K)) * E := mul_lt_mul_of_pos_right hDlt hEpos
    _ ≤ Real.exp (6 * (2048 * K)) := by
        rw [hEexp, ← Real.exp_add, Real.exp_le_exp]
        have := mul_le_mul_of_nonneg_left hexp hK0
        nlinarith

theorem bigM_pos (K : ℕ) : 0 < bigM K := by
  unfold bigM qQ
  have := Nat.lcmUpto_pos (2048 * K)
  positivity

/-- `I1 < 2 I2`. -/
theorem integral_ratio (K : ℕ) (hK : 17 ≤ K) :
    ∫ x in (35:ℝ)..40, fP K x < 2 * ∫ x in (40:ℝ)..42, fP K x := by
  obtain ⟨_, h1⟩ := integral_one_bounds K
  obtain ⟨h2, _⟩ := integral_two_bounds K
  have e : Real.exp (-56715 / 10) = Real.exp (-56729 / 10) * Real.exp (7 / 5) := by
    rw [← Real.exp_add]; norm_num
  have h75 : (2:ℝ) ≤ Real.exp (7 / 5) := by linarith [Real.add_one_le_exp (7 / 5 : ℝ)]
  have hpow : (2:ℝ) ^ 17 ≤ Real.exp (7 / 5) ^ K :=
    (pow_le_pow_left₀ (by norm_num) h75 17).trans (pow_le_pow_right₀ (by linarith) hK)
  rw [e, mul_pow] at h2
  have hE1 : 0 < Real.exp (-56729 / 10) ^ K := by positivity
  have := mul_le_mul_of_nonneg_left hpow hE1.le
  norm_num at this
  linarith

/-- `n M I2 < 5/42` once `n ≤ exp(9P/7)`. -/
theorem bigM_integral_two_lt (K : ℕ) (hK : 17 ≤ K) :
    bigM K * (∫ x in (40:ℝ)..42, fP K x) * Real.exp (9 / 7 * (2048 * K)) < 5 / 42 := by
  obtain ⟨hlo, hup⟩ := integral_two_bounds K
  have hI2 : 0 ≤ ∫ x in (40:ℝ)..42, fP K x := le_trans (by positivity) hlo
  have hM := bigM_pos K
  set D : ℝ := ((2048 * K).lcmUpto : ℝ) with hD
  have hD0 : 0 < D := by rw [hD]; exact_mod_cast Nat.lcmUpto_pos _
  have hDlt : D < Real.exp (28 / 25 * (2048 * K)) := lcm_lt_exp K hK
  have hE2 : Real.exp (-5670) ^ K = Real.exp (K * (-5670)) := (Real.exp_nat_mul _ _).symm
  have hexp : 28 / 25 * (2048 * (K:ℝ)) + K * (1054 * Real.log 2 + 10 * Real.log 3)
      + K * (-5670) + 9 / 7 * (2048 * K) ≤ 0 := by
    have hc : 28 / 25 * 2048 + (1054 * Real.log 2 + 10 * Real.log 3) - 5670 + 9 / 7 * 2048 ≤ 0 := by
      linarith [log_two_bounds.2, log_three_bounds.2]
    have hK0 : (0:ℝ) ≤ K := Nat.cast_nonneg K
    nlinarith
  calc bigM K * (∫ x in (40:ℝ)..42, fP K x) * Real.exp (9 / 7 * (2048 * K))
      ≤ bigM K * (2 * (Real.exp (-5670) ^ K / 1176)) * Real.exp (9 / 7 * (2048 * K)) := by
        gcongr
    _ = 5 / 42 * D * (Real.exp (K * (1054 * Real.log 2 + 10 * Real.log 3)) *
          Real.exp (K * (-5670)) * Real.exp (9 / 7 * (2048 * K))) := by
        rw [hE2]; unfold bigM; rw [qQ_eq_exp, ← hD]; ring
    _ < 5 / 42 * Real.exp (28 / 25 * (2048 * K)) *
          (Real.exp (K * (1054 * Real.log 2 + 10 * Real.log 3)) *
          Real.exp (K * (-5670)) * Real.exp (9 / 7 * (2048 * K))) := by
        gcongr
    _ ≤ 5 / 42 := by
        rw [mul_assoc, ← Real.exp_add, ← Real.exp_add, ← Real.exp_add]
        have : Real.exp (28 / 25 * (2048 * (K:ℝ)) + (K * (1054 * Real.log 2 + 10 * Real.log 3)
            + K * (-5670) + 9 / 7 * (2048 * K))) ≤ 1 := by
          rw [Real.exp_le_one_iff]; linarith
        linarith

/-- The data of one choice of `P = 2048 K`. -/
theorem core (K : ℕ) (hK : 17 ≤ K) :
    ∃ a B1 B2 : ℤ, 0 < a ∧ (a : ℝ) < Real.exp (6 * (2048 * K)) ∧
      0 ≤ ∫ x in (35:ℝ)..40, fP K x ∧
      ∫ x in (35:ℝ)..40, fP K x < 2 * ∫ x in (40:ℝ)..42, fP K x ∧
      bigM K * ∫ x in (35:ℝ)..40, fP K x = B1 + a * Real.log (4 / 3) ∧
      bigM K * ∫ x in (40:ℝ)..42, fP K x = B2 + a * Real.log (9 / 8) ∧
      bigM K * (∫ x in (40:ℝ)..42, fP K x) * Real.exp (9 / 7 * (2048 * K)) < 5 / 42 ∧
      0 < bigM K := by
  obtain ⟨a, ha⟩ := exists_int_of_mem_intR (logCoef_mem K)
  obtain ⟨B1, hB1⟩ := bigM_integral K (a := 35) (b := 40) (by norm_num) (by norm_num) (by norm_num)
    goodEnd_35 goodEnd_40
  obtain ⟨B2, hB2⟩ := bigM_integral K (a := 40) (b := 42) (by norm_num) (by norm_num) (by norm_num)
    goodEnd_40 goodEnd_42
  have t35 : tT ((35 : ℕ) : ℝ) = 1 := by norm_num [tT]
  have t40 : tT ((40 : ℕ) : ℝ) = 4 / 3 := by norm_num [tT]
  have t42 : tT ((42 : ℕ) : ℝ) = 3 / 2 := by norm_num [tT]
  rw [t35, t40, Real.log_one, sub_zero] at hB1
  rw [t40, t42, ← Real.log_div (by norm_num) (by norm_num)] at hB2
  norm_num at hB1 hB2
  have hpos : 0 < logCoef K := by
    rw [logCoef_eq]
    have := sT_pos K (by omega)
    have h1 : (0:ℝ) < (sT K : ℝ) := by exact_mod_cast this
    have h2 := Nat.lcmUpto_pos (2048 * K)
    unfold qQ
    positivity
  refine ⟨a, B1, B2, ?_, ?_, (integral_one_bounds K).1, integral_ratio K hK, ?_, ?_,
    bigM_integral_two_lt K hK, bigM_pos K⟩
  · have : (0:ℝ) < a := by rw [← ha]; exact hpos
    exact_mod_cast this
  · rw [← ha]; exact logCoef_lt K hK
  · rw [hB1, ha]
  · rw [hB2, ha]

theorem claim : statement := by
  intro n c hn hc hcn hΛ
  have hn' : ((2:ℤ) ^ 65536 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  push_cast at hn'
  have hnpos : (0:ℝ) < n := lt_of_lt_of_le (by positivity) hn'
  set L := Real.log n with hLdef
  have hL : 65536 * Real.log 2 ≤ L := by
    have := Real.log_le_log (by positivity) hn'
    rw [Real.log_pow] at this
    push_cast at this
    exact this
  have hl2 := log_two_bounds.1
  have hL0 : 0 ≤ 7 / 9 * L / 2048 := by
    have : 0 ≤ L := by linarith
    positivity
  set K := ⌈7 / 9 * L / 2048⌉₊ with hKdef
  have hK1 : 7 / 9 * L / 2048 ≤ K := Nat.le_ceil _
  have hK2 : (K : ℝ) < 7 / 9 * L / 2048 + 1 := Nat.ceil_lt_add_one hL0
  have hK17 : 17 ≤ K := by
    have : (17:ℝ) < 7 / 9 * L / 2048 := by linarith
    exact (Nat.lt_ceil.mpr (by exact_mod_cast this)).le
  obtain ⟨a, B1, B2, ha, haexp, hI1, hI12, hB1, hB2, hMI2, hM⟩ := core K hK17
  set I1 := ∫ x in (35:ℝ)..40, fP K x
  set I2 := ∫ x in (40:ℝ)..42, fP K x
  have hε : bigM K * ((c : ℝ) * I1 - n * I2) = ((c * B1 - n * B2 : ℤ) : ℝ) + a * linForm n c := by
    unfold linForm
    push_cast
    linear_combination (c : ℝ) * hB1 - (n : ℝ) * hB2
  have hc' : (0:ℝ) < c := by exact_mod_cast hc
  have hεneg : bigM K * ((c : ℝ) * I1 - n * I2) < 0 := by
    have h1 : (c : ℝ) * I1 ≤ (n / 2) * I1 := mul_le_mul_of_nonneg_right hcn.le hI1
    have h2 : (n / 2 : ℝ) * I1 < n * I2 := by
      have := mul_lt_mul_of_pos_left hI12 (by positivity : (0:ℝ) < n / 2)
      linarith
    exact mul_neg_of_pos_of_neg hM (by linarith)
  have hnle : (n : ℝ) ≤ Real.exp (9 / 7 * (2048 * K)) := by
    rw [← Real.exp_log hnpos, Real.exp_le_exp, ← hLdef]
    linarith
  have hI2 : 0 ≤ I2 := by linarith
  have hεlow : -(5 / 42 : ℝ) < bigM K * ((c : ℝ) * I1 - n * I2) := by
    have h1 : 0 ≤ (c : ℝ) * I1 := mul_nonneg hc'.le hI1
    have h2 : bigM K * I2 * n ≤ bigM K * I2 * Real.exp (9 / 7 * (2048 * K)) :=
      mul_le_mul_of_nonneg_left hnle (mul_nonneg hM.le hI2)
    nlinarith
  have ha' : (0:ℝ) < a := by exact_mod_cast ha
  have haΛ : 0 < (a : ℝ) * linForm n c := mul_pos ha' hΛ
  have hJ : c * B1 - n * B2 ≤ -1 := by
    have : ((c * B1 - n * B2 : ℤ) : ℝ) < 0 := by linarith
    have : c * B1 - n * B2 < 0 := by exact_mod_cast this
    omega
  have hJ' : ((c * B1 - n * B2 : ℤ) : ℝ) ≤ -1 := by exact_mod_cast hJ
  have h37 : (37 / 42 : ℝ) < a * linForm n c := by linarith
  have hΛa : (37 / 42 : ℝ) / a < linForm n c := by
    rw [div_lt_iff₀ ha']; linarith
  have hinv : Real.exp (-(6 * (2048 * K))) < 1 / (a : ℝ) := by
    rw [Real.exp_neg, ← one_div]
    exact one_div_lt_one_div_of_lt ha' haexp
  have hP : 6 * (2048 * (K:ℝ)) < 14 / 3 * L + 12288 := by linarith
  have hrpow : (n : ℝ) ^ (-(14 / 3 : ℝ)) = Real.exp (L * (-(14 / 3))) := by
    rw [Real.rpow_def_of_pos hnpos]
  have hfin : Real.exp (-12288) * (n : ℝ) ^ (-(14 / 3 : ℝ)) < Real.exp (-(6 * (2048 * K))) := by
    rw [hrpow, ← Real.exp_add, Real.exp_lt_exp]
    linarith
  calc (37 / 42 : ℝ) * Real.exp (-12288) * (n : ℝ) ^ (-(14 / 3 : ℝ))
      = 37 / 42 * (Real.exp (-12288) * (n : ℝ) ^ (-(14 / 3 : ℝ))) := by ring
    _ < 37 / 42 * (1 / (a : ℝ)) := by
        have := hfin.trans hinv
        linarith
    _ = 37 / 42 / a := by ring
    _ < linForm n c := hΛa

end Collatz.L2919
