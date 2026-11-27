/-
Collatz/G1Tower/L328_Rhin87EffectiveMeasure/Proof.lean -- proof of claim L328.

Wiki claim: wiki/theory/g1_tower/L328_rhin87_effective_measure (see Statement.lean for the
statement transcription; the card's _proof.md page carries the prose route, which consumes
Rhin's 1987 Proposition as published -- this module does not assume the Proposition and
proves the measure from first principles along Rhin's Pade method).

Proof route:

* The lcm bound `lcm(1, ..., n) * 10^n ≤ 31^n` for every `n`: an exact kernel sweep to
  `n = 1530` and Chebyshev's 30-split above it (`cheb_dvd`, `cheb_fact`, `lcmUpto_bound`).
* Certified logarithms: `ln(9/8)` and `ln(256/243)` from their log series, hence rational
  brackets of `ln 2`, `ln 3` and `L3` to about `10^-92` (`theta_bounds`).
* Small denominators: the convergents of `L3` past `10^43` and the lattice lemma for
  consecutive convergents give the measure for every `q < 10^43` (`chain_spec`,
  `cfList_ok`).
* Rhin's integrals on `[2,3]` and `[3,4]`: `H_m = 4 (x-3) A^m` with
  `A = (x-2)^22 (x-3)^28 (x-4)^18 (5x-12)^4 (17x^2-102x+144)^2 (19x^2-108x+144)^2` and
  `n = 40m+1`; `H_m` lies in `(x, 12)^n` and has degree `≤ 2n` (`H_dvd`, `natDegree_H`),
  so `d_n ∫_a^b H_m(x)/x^(n+1) dx = d_n h_n log(b/a) + integer` (`integral_formula`).
* Analytic bounds: `A(x) ≤ (0.2256 x)^40` on `[2,4]` by a certified subdivision
  (`Ar_le`), the middle coefficient `h_n` by the majorant at `ρ = 141/50`
  (`coeff_H_bound`), and the sign and a lower bound of the integral over `[2,3]`
  (`I1_le`).
* The dichotomy (`core`): for `p/q` in the window `(79/50, 8/5)` and
  `Λ = q ln 3 - p ln 2 = (2q-p) ln(3/2) + (q-p) ln(4/3)`, either the integer combination
  of the two remainders vanishes and `|h_n Λ| ≥ (2q/5) J`, or `1 ≤ 2 d_n |h_n| |Λ|`.
* The least `m ≥ 8` with `q d_n K^m ≤ 1/2` and exact 10th-power comparisons close every
  `q ≥ 10^43` in the window (`large_q`); outside the window Case A closes by the `1/205`
  floors of the certified window (`caseA_holds`, `measure_holds`).
* The CF-denominator control from the measure against `|L3 - p_k/q_k| ≤ 1/(q_k q_(k+1))`
  (`GenContFract.abs_sub_convs_le`), and the consumption arithmetic from
  `2^29403 < 10^7980 360^100 1000002^100 2^53 < 2^29405` (`consumption_holds`).
-/
import Collatz.G1Tower.L328_Rhin87EffectiveMeasure.Statement

namespace Collatz.L328

open Polynomial Finset

section

open Nat Finset

/-! ### The lcm bound: `lcmUpto n * 10 ^ n ≤ 31 ^ n` (Chebyshev's 30-split) -/

/-- The computable running lcm of `1, ..., n`. -/
def lcmTo : ℕ → ℕ
  | 0 => 1
  | n + 1 => Nat.lcm (lcmTo n) (n + 1)

theorem lcmUpto_eq_lcmTo (n : ℕ) : Nat.lcmUpto n = lcmTo n := by
  induction n with
  | zero => simp [Nat.lcmUpto, lcmTo]
  | succ n ih =>
    have hI : Icc 1 (n + 1) = insert (n + 1) (Icc 1 n) := by
      ext x; simp only [mem_Icc, mem_insert]; omega
    rw [lcmTo, ← ih, Nat.lcmUpto, hI, Finset.lcm_insert, Nat.lcmUpto, _root_.lcm_comm]
    rfl

/-- The exact sweep of `lcmTo n * 10 ^ n ≤ 31 ^ n` for `n ≤ N`. -/
def lcmChk : ℕ → Bool
  | 0 => true
  | n + 1 => decide (lcmTo (n + 1) * 10 ^ (n + 1) ≤ 31 ^ (n + 1)) && lcmChk n

theorem lcmChk_spec : ∀ N : ℕ, lcmChk N = true → ∀ n ≤ N, lcmTo n * 10 ^ n ≤ 31 ^ n
  | 0, _, n, hn => by
    rw [Nat.le_zero.mp hn]; simp [lcmTo]
  | N + 1, h, n, hn => by
    simp only [lcmChk, Bool.and_eq_true, decide_eq_true_eq] at h
    rcases Nat.lt_or_ge n (N + 1) with h' | h'
    · exact lcmChk_spec N h.2 n (by omega)
    · rw [show n = N + 1 by omega]; exact h.1

theorem lcmChk_1530 : lcmChk 1530 = true := by decide +kernel

/-- `log p m` as the count of `i ∈ [1, b)` with `p ^ i ≤ m`. -/
theorem log_eq_sum_ite {p m b : ℕ} (hp : 1 < p) (hb : Nat.log p m < b) :
    Nat.log p m = ∑ i ∈ Ico 1 b, if p ^ i ≤ m then 1 else 0 := by
  rw [Finset.sum_ite, sum_const_zero, add_zero, sum_const, smul_eq_mul, mul_one]
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · have h0 : ∀ i, ¬ (p ^ i ≤ 0) := fun i => by
      have := Nat.pow_pos (n := i) (by omega : 0 < p); omega
    rw [Finset.filter_false_of_mem (fun i _ => h0 i)]
    simp
  · have : (Ico 1 b).filter (fun i => p ^ i ≤ m) = Ico 1 (Nat.log p m + 1) := by
      ext i
      simp only [mem_filter, mem_Ico]
      rw [← Nat.le_log_iff_pow_le hp hm.ne']
      omega
    simp [this]

/-- Chebyshev's divisibility: the prime powers in `(5k, 30k]` divide
`(30k)! k! / ((15k)! (10k)! (6k)!)`. -/
theorem cheb_dvd (k : ℕ) :
    Nat.lcmUpto (30 * k) * ((15 * k)! * (10 * k)! * (6 * k)!) ∣
      Nat.lcmUpto (5 * k) * ((30 * k)! * k !) := by
  have h0 : ∀ m, m ! ≠ 0 := fun m => Nat.factorial_ne_zero m
  rw [← Nat.factorization_le_iff_dvd
    (Nat.mul_ne_zero (Nat.lcmUpto_ne_zero _) (by simp [h0]))
    (Nat.mul_ne_zero (Nat.lcmUpto_ne_zero _) (by simp [h0]))]
  intro p
  by_cases hp : p.Prime
  · have hp1 := hp.one_lt
    have hf : ∀ a c : ℕ, a ≠ 0 → c ≠ 0 →
        (a * c).factorization p = a.factorization p + c.factorization p :=
      fun a c ha hc => by rw [Nat.factorization_mul ha hc]; rfl
    rw [hf _ _ (Nat.lcmUpto_ne_zero _) (by simp [h0]),
      hf _ _ (Nat.lcmUpto_ne_zero _) (by simp [h0]),
      hf _ _ (Nat.mul_ne_zero (h0 _) (h0 _)) (h0 _), hf _ _ (h0 _) (h0 _),
      hf _ _ (h0 _) (h0 _), Nat.factorization_lcmUpto _ hp, Nat.factorization_lcmUpto _ hp]
    set b := Nat.log p (30 * k) + 1 with hb
    have hl : ∀ c, c ≤ 30 → Nat.log p (c * k) < b := fun c hc =>
      Nat.lt_succ_of_le (Nat.log_mono_right (by nlinarith))
    have hl1 : Nat.log p k < b := by simpa using hl 1 (by norm_num)
    rw [Nat.factorization_factorial hp (hl 15 (by norm_num)),
      Nat.factorization_factorial hp (hl 10 (by norm_num)),
      Nat.factorization_factorial hp (hl 6 (by norm_num)),
      Nat.factorization_factorial hp (hl 30 le_rfl),
      Nat.factorization_factorial hp hl1,
      log_eq_sum_ite hp1 (hl 30 le_rfl), log_eq_sum_ite hp1 (hl 5 (by norm_num))]
    simp only [← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun i _ => ?_
    have hpi : 0 < p ^ i := Nat.pow_pos (by omega)
    set t := 30 * k / p ^ i with ht
    have e15 : 15 * k / p ^ i = t / 2 := by
      rw [ht, Nat.div_div_eq_div_mul, show 30 * k = 15 * k * 2 by ring,
        Nat.mul_div_mul_right _ _ (by norm_num : 0 < 2)]
    have e10 : 10 * k / p ^ i = t / 3 := by
      rw [ht, Nat.div_div_eq_div_mul, show 30 * k = 10 * k * 3 by ring,
        Nat.mul_div_mul_right _ _ (by norm_num : 0 < 3)]
    have e6 : 6 * k / p ^ i = t / 5 := by
      rw [ht, Nat.div_div_eq_div_mul, show 30 * k = 6 * k * 5 by ring,
        Nat.mul_div_mul_right _ _ (by norm_num : 0 < 5)]
    have e1 : k / p ^ i = t / 30 := by
      rw [ht, Nat.div_div_eq_div_mul, show 30 * k = k * 30 by ring,
        Nat.mul_div_mul_right _ _ (by norm_num : 0 < 30)]
    have i30 : p ^ i ≤ 30 * k ↔ 1 ≤ t := by
      rw [ht, Nat.le_div_iff_mul_le hpi]; omega
    have i5 : p ^ i ≤ 5 * k ↔ 6 ≤ t := by
      rw [ht, Nat.le_div_iff_mul_le hpi]; omega
    rw [e15, e10, e6, e1]
    by_cases a1 : p ^ i ≤ 30 * k <;> by_cases a2 : p ^ i ≤ 5 * k <;>
      simp only [a1, a2, ite_true, ite_false] <;> omega
  · simp [Nat.factorization_eq_zero_of_not_prime _ hp]

/-- The step certificate: `num(k) + P(k) = B den(k)`, `P` with
nonnegative coefficients. -/
theorem cheb_step (k : ℕ) :
    (30 * k + 1).ascFactorial 30 * (k + 1) ≤
      1007769600000 * ((15 * k + 1).ascFactorial 15 * (10 * k + 1).ascFactorial 10 *
        (6 * k + 1).ascFactorial 6) := by
  have h : (30 * k + 1).ascFactorial 30 * (k + 1) + (
      3177900714459468009984491520000000 * k ^ 0 +
      290785107240409175182886436864000000 * k ^ 1 +
      12419458702719507535267975200768000000 * k ^ 2 +
      330653362880734735498806310723584000000 * k ^ 3 +
      6180446966924430173061577318440960000000 * k ^ 4 +
      86570959572973971029140883070529536000000 * k ^ 5 +
      946885764326215904691839535620063232000000 * k ^ 6 +
      8318087893041386887039300908306218496000000 * k ^ 7 +
      59891017575929885517155219869808448000000000 * k ^ 8 +
      358820218756790066545337402111846016000000000 * k ^ 9 +
      1809499833184189805401210756498529280000000000 * k ^ 10 +
      7748748396269493352983804417204816000000000000 * k ^ 11 +
      28367359275835671277319109132202800000000000000 * k ^ 12 +
      89230523446820806941906136815724800000000000000 * k ^ 13 +
      242041980104361394332230104912404000000000000000 * k ^ 14 +
      567519200117390706600100075843419000000000000000 * k ^ 15 +
      1151616197407955613591603575215125000000000000000 * k ^ 16 +
      2022583643951132433399869147793750000000000000000 * k ^ 17 +
      3071217958419346352476694561992500000000000000000 * k ^ 18 +
      4022706317523695955631081917495000000000000000000 * k ^ 19 +
      4528199865922910535037122056250000000000000000000 * k ^ 20 +
      4357319092236641338670762347500000000000000000000 * k ^ 21 +
      3558051396166891374958448475000000000000000000000 * k ^ 22 +
      2441110253620370743110585600000000000000000000000 * k ^ 23 +
      1388343318976136303537737500000000000000000000000 * k ^ 24 +
      642540619320718773045825000000000000000000000000 * k ^ 25 +
      235727858084380910063550000000000000000000000000 * k ^ 26 +
      65930349273304467465900000000000000000000000000 * k ^ 27 +
      13201625005946619075000000000000000000000000000 * k ^ 28 +
      1684875764307877650000000000000000000000000000 * k ^ 29 +
      102945566047324500000000000000000000000000000 * k ^ 30) =
      1007769600000 * ((15 * k + 1).ascFactorial 15 * (10 * k + 1).ascFactorial 10 *
        (6 * k + 1).ascFactorial 6) := by
    simp only [Nat.ascFactorial_succ, Nat.ascFactorial_zero]
    ring
  omega

theorem cheb_fact (k : ℕ) :
    (30 * k)! * k ! ≤ 1007769600000 ^ k * ((15 * k)! * (10 * k)! * (6 * k)!) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have e30 : (30 * (k + 1))! = (30 * k)! * (30 * k + 1).ascFactorial 30 := by
      rw [Nat.factorial_mul_ascFactorial]; ring_nf
    have e15 : (15 * (k + 1))! = (15 * k)! * (15 * k + 1).ascFactorial 15 := by
      rw [Nat.factorial_mul_ascFactorial]; ring_nf
    have e10 : (10 * (k + 1))! = (10 * k)! * (10 * k + 1).ascFactorial 10 := by
      rw [Nat.factorial_mul_ascFactorial]; ring_nf
    have e6 : (6 * (k + 1))! = (6 * k)! * (6 * k + 1).ascFactorial 6 := by
      rw [Nat.factorial_mul_ascFactorial]; ring_nf
    rw [e30, e15, e10, e6, Nat.factorial_succ]
    calc (30 * k)! * (30 * k + 1).ascFactorial 30 * ((k + 1) * k !)
        = ((30 * k)! * k !) * ((30 * k + 1).ascFactorial 30 * (k + 1)) := by ring
      _ ≤ (1007769600000 ^ k * ((15 * k)! * (10 * k)! * (6 * k)!)) *
          (1007769600000 * ((15 * k + 1).ascFactorial 15 * (10 * k + 1).ascFactorial 10 *
            (6 * k + 1).ascFactorial 6)) := Nat.mul_le_mul ih (cheb_step k)
      _ = _ := by ring

theorem cheb_lcm (k : ℕ) :
    Nat.lcmUpto (30 * k) ≤ Nat.lcmUpto (5 * k) * 1007769600000 ^ k := by
  have hF : 0 < (15 * k)! * (10 * k)! * (6 * k)! := by positivity
  have hpos : 0 < Nat.lcmUpto (5 * k) * ((30 * k)! * k !) :=
    Nat.mul_pos (Nat.lcmUpto_pos _) (by positivity)
  have h1 := Nat.le_of_dvd hpos (cheb_dvd k)
  have h2 := Nat.mul_le_mul_left (Nat.lcmUpto (5 * k)) (cheb_fact k)
  have h3 : Nat.lcmUpto (30 * k) * ((15 * k)! * (10 * k)! * (6 * k)!) ≤
      (Nat.lcmUpto (5 * k) * 1007769600000 ^ k) * ((15 * k)! * (10 * k)! * (6 * k)!) := by
    calc _ ≤ _ := h1
      _ ≤ _ := h2
      _ = _ := by ring
  exact Nat.le_of_mul_le_mul_right h3 hF

theorem lcmUpto_mono {m n : ℕ} (h : m ≤ n) : Nat.lcmUpto m ≤ Nat.lcmUpto n :=
  Nat.le_of_dvd (Nat.lcmUpto_pos n)
    (Finset.lcm_mono (Finset.Icc_subset_Icc_right h))

theorem tail_geom : ∀ k : ℕ, 51 ≤ k →
    (1007769600000 * 10 ^ 25) ^ k * 31 ^ 29 ≤ 31 ^ (25 * k) * 10 ^ 29 := by
  intro k hk
  induction k, hk using Nat.le_induction with
  | base => decide +kernel
  | succ k _ ih =>
    rw [pow_succ, show 25 * (k + 1) = 25 * k + 25 by ring, pow_add]
    calc (1007769600000 * 10 ^ 25) ^ k * (1007769600000 * 10 ^ 25) * 31 ^ 29
        = ((1007769600000 * 10 ^ 25) ^ k * 31 ^ 29) * (1007769600000 * 10 ^ 25) := by ring
      _ ≤ (31 ^ (25 * k) * 10 ^ 29) * 31 ^ 25 := Nat.mul_le_mul ih (by norm_num)
      _ = _ := by ring

/-- **The lcm bound**: `lcm(1, ..., n) * 10 ^ n ≤ 31 ^ n` for every `n`. -/
theorem lcmUpto_bound : ∀ n : ℕ, Nat.lcmUpto n * 10 ^ n ≤ 31 ^ n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.lt_or_ge n 1531 with hn | hn
    · rw [lcmUpto_eq_lcmTo]; exact lcmChk_spec 1530 lcmChk_1530 n (by omega)
    · set k := (n + 29) / 30 with hk
      have hk1 : n ≤ 30 * k := by omega
      have hk3 : 51 ≤ k := by omega
      have h5 := ih (5 * k) (by omega)
      have hl := (lcmUpto_mono hk1).trans (cheb_lcm k)
      obtain ⟨r, hr⟩ : ∃ r, n + 29 = 30 * k + r := ⟨n + 29 - 30 * k, by omega⟩
      have ht := tail_geom k hk3
      have h10 : 10 ^ r ≤ 31 ^ r := Nat.pow_le_pow_left (by norm_num) r
      have e1 : 10 ^ n * 10 ^ 29 = 10 ^ (30 * k) * 10 ^ r := by
        rw [← pow_add, ← pow_add, hr]
      have e2 : 31 ^ n * 31 ^ 29 = 31 ^ (30 * k) * 31 ^ r := by
        rw [← pow_add, ← pow_add, hr]
      have key : Nat.lcmUpto n * 10 ^ n * (10 ^ (5 * k) * 10 ^ 29 * 31 ^ 29) ≤
          31 ^ n * (10 ^ (5 * k) * 10 ^ 29 * 31 ^ 29) := by
        calc Nat.lcmUpto n * 10 ^ n * (10 ^ (5 * k) * 10 ^ 29 * 31 ^ 29)
            ≤ (Nat.lcmUpto (5 * k) * 1007769600000 ^ k) * 10 ^ n *
                (10 ^ (5 * k) * 10 ^ 29 * 31 ^ 29) := by gcongr
          _ = (Nat.lcmUpto (5 * k) * 10 ^ (5 * k)) *
                (1007769600000 ^ k * (10 ^ n * 10 ^ 29) * 31 ^ 29) := by ring
          _ ≤ 31 ^ (5 * k) * (1007769600000 ^ k * (10 ^ (30 * k) * 10 ^ r) * 31 ^ 29) := by
              rw [e1]; gcongr
          _ = 31 ^ (5 * k) * 10 ^ (5 * k) * 10 ^ r *
                ((1007769600000 * 10 ^ 25) ^ k * 31 ^ 29) := by
              have e3 : (10 : ℕ) ^ (30 * k) = 10 ^ (5 * k) * (10 ^ 25) ^ k := by
                rw [← pow_mul, ← pow_add]; congr 1; ring
              rw [e3, mul_pow]; ring
          _ ≤ 31 ^ (5 * k) * 10 ^ (5 * k) * 31 ^ r * (31 ^ (25 * k) * 10 ^ 29) := by
              gcongr
          _ = (31 ^ (30 * k) * 31 ^ r) * (10 ^ (5 * k) * 10 ^ 29) := by
              rw [show 30 * k = 5 * k + 25 * k by ring, pow_add]; ring
          _ = 31 ^ n * (10 ^ (5 * k) * 10 ^ 29 * 31 ^ 29) := by rw [← e2]; ring
      exact Nat.le_of_mul_le_mul_right key (by positivity)

end

section

open Finset

/-! ### Certified logarithms and the small-denominator sweep -/

/-- Partial sums `∑_{i<n} x^(i+1)/(i+1)` over `ℚ`. -/
def psum (x : ℚ) : ℕ → ℚ
  | 0 => 0
  | n + 1 => psum x n + x ^ (n + 1) / (n + 1)

theorem psum_cast (x : ℚ) (n : ℕ) :
    ((psum x n : ℚ) : ℝ) = ∑ i ∈ range n, (x : ℝ) ^ (i + 1) / (i + 1) := by
  induction n with
  | zero => simp [psum]
  | succ n ih => rw [psum, sum_range_succ, ← ih]; push_cast; ring

theorem neg_log_bounds (x : ℚ) (hx0 : 0 ≤ x) (hx1 : x < 1) (n : ℕ) :
    ((psum x n - x ^ (n + 1) / (1 - x) : ℚ) : ℝ) ≤ -Real.log (1 - x) ∧
      -Real.log (1 - x) ≤ ((psum x n + x ^ (n + 1) / (1 - x) : ℚ) : ℝ) := by
  have hx0' : (0 : ℝ) ≤ x := by exact_mod_cast hx0
  have hx : |(x : ℝ)| < 1 := by rw [abs_of_nonneg hx0']; exact_mod_cast hx1
  have h := Real.abs_log_sub_add_sum_range_le hx n
  rw [abs_of_nonneg hx0', ← psum_cast, abs_le] at h
  push_cast
  constructor <;> linarith [h.1, h.2]

/-- `log(9/8)` brackets, from 97 terms at `x = 1/9`. -/
def aLo : ℚ := psum (1 / 9) 97 - (1 / 9) ^ 98 / (1 - 1 / 9)
def aHi : ℚ := psum (1 / 9) 97 + (1 / 9) ^ 98 / (1 - 1 / 9)
/-- `log(256/243)` brackets, from 72 terms at `x = 13/256`. -/
def bLo : ℚ := psum (13 / 256) 72 - (13 / 256) ^ 73 / (1 - 13 / 256)
def bHi : ℚ := psum (13 / 256) 72 + (13 / 256) ^ 73 / (1 - 13 / 256)

theorem log_nine_eighths : Real.log (9 / 8) = 2 * Real.log 3 - 3 * Real.log 2 := by
  rw [Real.log_div (by norm_num) (by norm_num), show (9 : ℝ) = 3 ^ 2 by norm_num,
    show (8 : ℝ) = 2 ^ 3 by norm_num, Real.log_pow, Real.log_pow]
  push_cast; ring

theorem log_256_243 : Real.log (256 / 243) = 8 * Real.log 2 - 5 * Real.log 3 := by
  rw [Real.log_div (by norm_num) (by norm_num), show (256 : ℝ) = 2 ^ 8 by norm_num,
    show (243 : ℝ) = 3 ^ 5 by norm_num, Real.log_pow, Real.log_pow]
  push_cast; ring

theorem a_bounds : (aLo : ℝ) ≤ Real.log (9 / 8) ∧ Real.log (9 / 8) ≤ aHi := by
  have h := neg_log_bounds (1 / 9) (by norm_num) (by norm_num) 97
  have e : -Real.log (1 - ((1 / 9 : ℚ) : ℝ)) = Real.log (9 / 8) := by
    rw [← Real.log_inv]; norm_num
  rw [e] at h
  exact ⟨by simpa [aLo] using h.1, by simpa [aHi] using h.2⟩

theorem b_bounds : (bLo : ℝ) ≤ Real.log (256 / 243) ∧ Real.log (256 / 243) ≤ bHi := by
  have h := neg_log_bounds (13 / 256) (by norm_num) (by norm_num) 72
  have e : -Real.log (1 - ((13 / 256 : ℚ) : ℝ)) = Real.log (256 / 243) := by
    rw [← Real.log_inv]; norm_num
  rw [e] at h
  exact ⟨by simpa [bLo] using h.1, by simpa [bHi] using h.2⟩

theorem log2_eq : Real.log 2 = 5 * Real.log (9 / 8) + 2 * Real.log (256 / 243) := by
  rw [log_nine_eighths, log_256_243]; ring

theorem log3_eq : Real.log 3 = 8 * Real.log (9 / 8) + 3 * Real.log (256 / 243) := by
  rw [log_nine_eighths, log_256_243]; ring

/-- Certified rational brackets of `ln 2` and `ln 3`. -/
def l2Lo : ℚ := 5 * aLo + 2 * bLo
def l2Hi : ℚ := 5 * aHi + 2 * bHi
def l3Lo : ℚ := 8 * aLo + 3 * bLo
def l3Hi : ℚ := 8 * aHi + 3 * bHi

theorem log2_bounds : (l2Lo : ℝ) ≤ Real.log 2 ∧ Real.log 2 ≤ l2Hi := by
  obtain ⟨a1, a2⟩ := a_bounds; obtain ⟨b1, b2⟩ := b_bounds
  rw [log2_eq]; simp only [l2Lo, l2Hi]; push_cast
  constructor <;> linarith

theorem log3_bounds : (l3Lo : ℝ) ≤ Real.log 3 ∧ Real.log 3 ≤ l3Hi := by
  obtain ⟨a1, a2⟩ := a_bounds; obtain ⟨b1, b2⟩ := b_bounds
  rw [log3_eq]; simp only [l3Lo, l3Hi]; push_cast
  constructor <;> linarith

theorem l2Lo_pos : (0 : ℚ) < l2Lo := by decide +kernel
theorem l3Lo_pos : (0 : ℚ) < l3Lo := by decide +kernel

/-- Rational brackets of `L3 = log 3 / log 2`. -/
def thLo : ℚ := l3Lo / l2Hi
def thHi : ℚ := l3Hi / l2Lo

theorem theta_bounds : (thLo : ℝ) ≤ Real.logb 2 3 ∧ Real.logb 2 3 ≤ thHi := by
  obtain ⟨h21, h22⟩ := log2_bounds; obtain ⟨h31, h32⟩ := log3_bounds
  have p2 : (0 : ℝ) < l2Lo := by exact_mod_cast l2Lo_pos
  have p3 : (0 : ℝ) < l3Lo := by exact_mod_cast l3Lo_pos
  rw [Real.logb]; simp only [thLo, thHi]; push_cast
  constructor
  · exact div_le_div₀ (by linarith) h31 (by linarith) h22
  · exact div_le_div₀ (by linarith) h32 p2 h21

/-! The lattice lemma for consecutive convergents. -/

theorem abs_add_of_mul_nonneg {u v : ℝ} (h : 0 ≤ u * v) : |u + v| = |u| + |v| := by
  rcases le_total 0 u with hu | hu <;> rcases le_total 0 v with hv | hv
  · rw [abs_of_nonneg hu, abs_of_nonneg hv, abs_of_nonneg (add_nonneg hu hv)]
  · have huv : u * v = 0 := le_antisymm (mul_nonpos_of_nonneg_of_nonpos hu hv) h
    rcases mul_eq_zero.mp huv with h0 | h0 <;> simp [h0]
  · have huv : u * v = 0 := le_antisymm (mul_nonpos_of_nonpos_of_nonneg hu hv) h
    rcases mul_eq_zero.mp huv with h0 | h0 <;> simp [h0]
  · rw [abs_of_nonpos hu, abs_of_nonpos hv, abs_of_nonpos (by linarith)]; ring

theorem lattice (θ : ℝ) (p q p' q' : ℤ) (hdet : p * q' - p' * q = 1 ∨ p * q' - p' * q = -1)
    (hq : 0 < q) (hs : (q * θ - p) * (q' * θ - p') < 0) (P Q : ℤ) (hQ : 0 < Q) (hQq : Q < q') :
    |q * θ - p| ≤ |Q * θ - P| := by
  set e := p * q' - p' * q with he
  have he2 : e * e = 1 := by rcases hdet with h | h <;> rw [h] <;> norm_num
  set a := e * (P * q' - Q * p') with ha
  set b := e * (Q * p - P * q) with hb
  have hP : a * p + b * p' = P := by
    have : a * p + b * p' = e * e * P := by rw [ha, hb, he]; ring
    rw [this, he2, one_mul]
  have hQ' : a * q + b * q' = Q := by
    have : a * q + b * q' = e * e * Q := by rw [ha, hb, he]; ring
    rw [this, he2, one_mul]
  have hq' : 0 < q' := by linarith
  have key : (Q : ℝ) * θ - P = a * (q * θ - p) + b * (q' * θ - p') := by
    rw [← hP, ← hQ']; push_cast; ring
  have hab : a * b ≤ 0 := by
    by_contra hc
    rw [not_le] at hc
    have ha0 : a ≠ 0 := by intro h0; rw [h0, zero_mul] at hc; exact lt_irrefl 0 hc
    rcases lt_or_gt_of_ne ha0 with h1 | h1
    · have : b < 0 := by nlinarith
      nlinarith
    · have : 0 < b := by nlinarith
      nlinarith
  have ha0 : a ≠ 0 := by
    intro h0
    rw [h0, zero_mul, zero_add] at hQ'
    rcases lt_trichotomy b 0 with h1 | h1 | h1
    · nlinarith
    · rw [h1] at hQ'; linarith
    · nlinarith
  have hsame : 0 ≤ ((a : ℝ) * (q * θ - p)) * (b * (q' * θ - p')) := by
    have : ((a : ℝ) * (q * θ - p)) * (b * (q' * θ - p')) =
        ((a * b : ℤ) : ℝ) * ((q * θ - p) * (q' * θ - p')) := by push_cast; ring
    rw [this]
    exact mul_nonneg_of_nonpos_of_nonpos (by exact_mod_cast hab) hs.le
  have ha1 : (1 : ℝ) ≤ |(a : ℝ)| := by
    rw [← Int.cast_abs]; exact_mod_cast Int.one_le_abs ha0
  rw [key, abs_add_of_mul_nonneg hsame, abs_mul]
  nlinarith [abs_nonneg ((q : ℝ) * θ - p), abs_nonneg ((b : ℝ) * (q' * θ - p'))]

/-! The 10th-power conversion of the measure. -/

theorem rpow_tenth (x : ℝ) (hx : 0 ≤ x) (a : ℕ) : (x ^ ((a : ℝ) / 10)) ^ (10 : ℕ) = x ^ a := by
  rw [← Real.rpow_natCast (x ^ _) 10, ← Real.rpow_mul hx]
  rw [show (a : ℝ) / 10 * ((10 : ℕ) : ℝ) = (a : ℕ) by push_cast; ring, Real.rpow_natCast]

theorem rpow_143 (x : ℝ) (hx : 0 < x) :
    x ^ (143 / 10 : ℝ) = x * x ^ ((133 : ℕ) / 10 : ℝ) := by
  rw [show (143 / 10 : ℝ) = 1 + (133 : ℕ) / 10 by norm_num, Real.rpow_add hx, Real.rpow_one]

theorem one_lt_of_pow_ten {y : ℝ} (hy : 0 ≤ y) (h : 1 < y ^ 10) : 1 < y := by
  by_contra hc
  rw [not_lt] at hc
  have := pow_le_one₀ hy hc (n := 10)
  linarith

/-- The measure at `Q` from a lower bound `d ≤ |Q θ - P|` with
`(360 d)^10 Q^133 > 1`. -/
theorem eim_of_delta (θ : ℝ) (P Q : ℤ) (hQ : 1 ≤ Q) (d : ℝ) (hd : 0 < d)
    (hle : d ≤ |(Q : ℝ) * θ - P|) (h10 : 1 < (360 * d) ^ 10 * (Q : ℝ) ^ 133) :
    1 / (360 * (Q : ℝ) ^ (143 / 10 : ℝ)) < |θ - P / Q| := by
  have hQ0 : (0 : ℝ) < Q := by exact_mod_cast (show (0 : ℤ) < Q by omega)
  set y := (Q : ℝ) ^ ((133 : ℕ) / 10 : ℝ) with hy
  have hy0 : 0 ≤ y := Real.rpow_nonneg hQ0.le _
  have hy10 : y ^ 10 = (Q : ℝ) ^ 133 := rpow_tenth _ hQ0.le 133
  have h1 : 1 < 360 * d * y := by
    apply one_lt_of_pow_ten (by positivity)
    rw [mul_pow, hy10]; exact h10
  rw [rpow_143 _ hQ0, ← hy]
  have e : θ - P / Q = ((Q : ℝ) * θ - P) / Q := by field_simp
  rw [e, abs_div, abs_of_pos hQ0, div_lt_div_iff₀ (by positivity) hQ0]
  have h2 : d * (360 * y) ≤ |(Q : ℝ) * θ - P| * (360 * y) :=
    mul_le_mul_of_nonneg_right hle (by positivity)
  nlinarith

/-! The small-denominator sweep over the convergents of `log2 3`. -/

/-- The sign of `q θ - p` certified by the brackets (`0` = undecided). -/
def sgnQ (pq : ℤ × ℤ) : ℤ :=
  if (pq.1 : ℚ) < pq.2 * thLo then 1 else if (pq.2 : ℚ) * thHi < pq.1 then -1 else 0

/-- The certified lower bound of `|q θ - p|`. -/
def delQ (pq : ℤ × ℤ) : ℚ :=
  if (pq.1 : ℚ) < pq.2 * thLo then pq.2 * thLo - pq.1 else pq.1 - pq.2 * thHi

def pairOK (u v : ℤ × ℤ) : Bool :=
  decide (sgnQ u * sgnQ v = -1) &&
    decide (u.1 * v.2 - v.1 * u.2 = 1 ∨ u.1 * v.2 - v.1 * u.2 = -1) && decide (0 < u.2) &&
    decide (1 < (360 * delQ u) ^ 10 * (u.2 : ℚ) ^ 133)

def chainOK : List (ℤ × ℤ) → Bool
  | u :: v :: rest => pairOK u v && chainOK (v :: rest)
  | _ => true

def lastQ : ℤ × ℤ → List (ℤ × ℤ) → ℤ
  | u, [] => u.2
  | _, v :: rest => lastQ v rest

theorem sgnQ_spec (pq : ℤ × ℤ) (hq : 0 < pq.2) (hs : sgnQ pq ≠ 0) :
    (sgnQ pq = 1 → 0 < (pq.2 : ℝ) * Real.logb 2 3 - pq.1) ∧
      (sgnQ pq = -1 → (pq.2 : ℝ) * Real.logb 2 3 - pq.1 < 0) ∧
      (0 < (delQ pq : ℝ)) ∧ ((delQ pq : ℝ) ≤ |(pq.2 : ℝ) * Real.logb 2 3 - pq.1|) := by
  obtain ⟨t1, t2⟩ := theta_bounds
  have hq' : (0 : ℝ) < pq.2 := by exact_mod_cast hq
  unfold sgnQ at hs ⊢; unfold delQ
  split_ifs at hs ⊢ with h1 h2
  · have h1' : (pq.1 : ℝ) < pq.2 * thLo := by exact_mod_cast h1
    have : (pq.2 : ℝ) * thLo ≤ pq.2 * Real.logb 2 3 := by gcongr
    refine ⟨fun _ => by linarith, fun h => by norm_num at h, by push_cast; linarith, ?_⟩
    rw [abs_of_pos (by linarith)]; push_cast; linarith
  · have h2' : (pq.2 : ℝ) * thHi < pq.1 := by exact_mod_cast h2
    have : (pq.2 : ℝ) * Real.logb 2 3 ≤ pq.2 * thHi := by gcongr
    refine ⟨fun h => by norm_num at h, fun _ => by linarith, by push_cast; linarith, ?_⟩
    rw [abs_of_neg (by linarith)]; push_cast; linarith
  · exact absurd rfl hs

theorem pair_spec (u v : ℤ × ℤ) (h : pairOK u v = true) (P Q : ℤ) (hQ1 : u.2 ≤ Q)
    (hQ2 : Q < v.2) :
    1 / (360 * (Q : ℝ) ^ (143 / 10 : ℝ)) < |Real.logb 2 3 - P / Q| := by
  simp only [pairOK, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨hsg, hdet⟩, hq⟩, hm⟩ := h
  have hv : 0 < v.2 := by omega
  have hsu : sgnQ u ≠ 0 := by intro h0; rw [h0] at hsg; norm_num at hsg
  have hsv : sgnQ v ≠ 0 := by intro h0; rw [h0] at hsg; norm_num at hsg
  obtain ⟨u1, u2, u3, u4⟩ := sgnQ_spec u hq hsu
  obtain ⟨v1, v2, _, _⟩ := sgnQ_spec v hv hsv
  have hprod : ((u.2 : ℝ) * Real.logb 2 3 - u.1) * ((v.2 : ℝ) * Real.logb 2 3 - v.1) < 0 := by
    have hu : sgnQ u = 1 ∨ sgnQ u = -1 := by
      unfold sgnQ at hsu ⊢; split_ifs at hsu ⊢ <;> simp_all
    rcases hu with hu | hu
    · have hv' : sgnQ v = -1 := by rw [hu] at hsg; linarith
      exact mul_neg_of_pos_of_neg (u1 hu) (v2 hv')
    · have hv' : sgnQ v = 1 := by rw [hu] at hsg; linarith
      exact mul_neg_of_neg_of_pos (u2 hu) (v1 hv')
  have hlat := lattice (Real.logb 2 3) u.1 u.2 v.1 v.2 hdet hq hprod P Q (by omega) hQ2
  refine eim_of_delta _ P Q (by omega) _ u3 (u4.trans hlat) ?_
  have hm' : (1 : ℝ) < (360 * (delQ u : ℝ)) ^ 10 * (u.2 : ℝ) ^ 133 := by exact_mod_cast hm
  have : (u.2 : ℝ) ^ 133 ≤ (Q : ℝ) ^ 133 := by
    have : (u.2 : ℝ) ≤ Q := by exact_mod_cast hQ1
    gcongr
  calc (1 : ℝ) < _ := hm'
    _ ≤ _ := by gcongr

theorem chain_spec : ∀ (rest : List (ℤ × ℤ)) (u : ℤ × ℤ), chainOK (u :: rest) = true →
    ∀ P Q : ℤ, u.2 ≤ Q → Q < lastQ u rest →
      1 / (360 * (Q : ℝ) ^ (143 / 10 : ℝ)) < |Real.logb 2 3 - P / Q|
  | [], u, _, P, Q, h1, h2 => by simp only [lastQ] at h2; omega
  | v :: rest, u, h, P, Q, h1, h2 => by
    simp only [chainOK, Bool.and_eq_true] at h
    rcases lt_or_ge Q v.2 with hv | hv
    · exact pair_spec u v h.1 P Q h1 hv
    · exact chain_spec rest v h.2 P Q hv (by simpa [lastQ] using h2)

/-- The convergents of `log2 3` from `1/1` past denominator `10^43`. -/
def cfList : List (ℤ × ℤ) := [
  (1, 1),
  (2, 1),
  (3, 2),
  (8, 5),
  (19, 12),
  (65, 41),
  (84, 53),
  (485, 306),
  (1054, 665),
  (24727, 15601),
  (50508, 31867),
  (125743, 79335),
  (176251, 111202),
  (301994, 190537),
  (16785921, 10590737),
  (17087915, 10781274),
  (85137581, 53715833),
  (272500658, 171928773),
  (357638239, 225644606),
  (630138897, 397573379),
  (9809721694, 6189245291),
  (10439860591, 6586818670),
  (103768467013, 65470613321),
  (217976794617, 137528045312),
  (1193652440098, 753110839881),
  (8573543875303, 5409303924479),
  (9767196315401, 6162414764360),
  (18340740190704, 11571718688839),
  (83130157078217, 52449289519716),
  (683381996816440, 431166034846567),
  (766512153894657, 483615324366283),
  (9115015689657667, 5750934602875680),
  (9881527843552324, 6234549927241963),
  (206745572560704147, 130441933147714940),
  (423372672964960618, 267118416222671843),
  (630118245525664765, 397560349370386783),
  (6724555128221608268, 4242721909926539673),
  (7354673373747273033, 4640282259296926456),
  (36143248623210700400, 22803850947114245497),
  (43497921996957973433, 27444133206411171953),
  (79641170620168673833, 50247984153525417450),
  (123139092617126647266, 77692117359936589403),
  (202780263237295321099, 127940101513462006853),
  (325919355854421968365, 205632218873398596256),
  (12261796429850908150604, 7736332199829210068325),
  (49373105075258054570781, 31150961018190238869556),
  (2727782575569043909543559, 1721039188200292347893905),
  (2777155680644301964114340, 1752190149218482586763461),
  (5504938256213345873657899, 3473229337418774934657366),
  (272519130235098249773351391, 171940427682738454384974395),
  (278024068491311595647009290, 175413657020157229319631761),
  (550543198726409845420360681, 347354084702895683704606156),
  (828567267217721441067369971, 522767741723052913024237917),
  (3864812267597295609689840565, 2438425051595107335801557824),
  (4693379534815017050757210536, 2961192793318160248825795741),
  (17944950872042346761961472173, 11322003431549588082278945047),
  (40583281278899710574680154882, 25605199656417336413383685835),
  (139694794708741478486001936819, 88137602400801597322430002552),
  (459667665405124146032685965339, 290018006858822128380673693491),
  (599362460113865624518687902158, 378155609259623725703103696043),
  (3456479965974452268626125476129, 2180796053156940756896192173706),
  (55903041915705101922536695520222, 35270892459770675836042178475339),
  (115262563797384656113699516516573, 72722580972698292428980549124384),
  (401690733307859070263635245069941, 253438635377865553122983825848491),
  (516953297105243726377334761586514, 326161216350563845551964374972875),
  (918644030413102796640970006656455, 579599851728429398674948200821366),
  (1435597327518346523018304768242969, 905761068078993244226912575794241),
  (2354241357931449319659274774899424, 1485360919807422642901860776615607),
  (3789838685449795842677579543142393, 2391121987886415887128773352409848),
  (21303434785180428533047172490611389, 13440970859239502078545727538664847),
  (46396708255810652908771924524365171, 29273063706365420044220228429739542),
  (67700143040991081441819097014976560, 42714034565604922122765955968404389),
  (181796994337792815792410118554318291, 114701132837575264289752140366548320),
  (1522076097743333607781100045449522888, 960323097266207036440783078900790949),
  (10836329678541128070260110436700978507, 6836962813701024519375233692672084963),
  (12358405776284461678041210482150501395, 7797285910967231555816016771572875912),
  (23194735454825589748301320918851479902, 14634248724668256075191250464244960875),
  (58747876685935641174643852319853461199, 37065783360303743706198517700062797662),
  (81942612140761230922945173238704941101, 51700032084971999781389768164307758537),
  (140690488826696872097589025558558402300, 88765815445275743487588285864370556199),
  (504014078620851847215712249914380148001, 317997478420799230244154625757419427134),
  (1652732724689252413744725775301698846303, 1042758250707673434220052163136628837601),
  (2156746803310104260960438025216078994304, 1360755729128472664464206788894048264735),
  (3809479527999356674705163800517777840607, 2403513979836146098684258952030677102336),
  (5966226331309460935665601825733856834911, 3764269708964618763148465740924725367071),
  (9775705859308817610370765626251634675518, 6167783688800764861832724692955402469407),
  (54844755627853548987519429956992030212501, 34603188152968443072312089205701737714106),
  (229154728370723013560448485454219755525522, 144580536300674537151081081515762353325831),
  (513154212369299576108416400865431541263545, 323764260754317517374474252237226444365768),
  (1255463153109322165777281287185082838052612, 792109057809309571900029585990215242057367),
  (3024080518587943907662978975235597217368769, 1907982376372936661174533424217656928480502),
  (49640751450516424688384944890954638315952916, 31319827079776296150692564373472726097745399)]

theorem cfList_ok : chainOK cfList = true := by decide +kernel

end

section

/-- The real evaluation of `A`. -/
def Ar (x : ℝ) : ℝ :=
  (x - 2) ^ 22 * (x - 3) ^ 28 * (x - 4) ^ 18 * (5 * x - 12) ^ 4 *
    (17 * x ^ 2 - 102 * x + 144) ^ 2 * (19 * x ^ 2 - 108 * x + 144) ^ 2

theorem Ar_nonneg (x : ℝ) : 0 ≤ Ar x := by
  unfold Ar; positivity

/-! ### The kernel bound `A(x) ≤ (c x)^40` on `[2, 4]` by subdivision -/

def linMax (a b lo hi : ℚ) : ℚ := max |a * lo + b| |a * hi + b|

def qv (a b c x : ℚ) : ℚ := a * x ^ 2 + b * x + c

def quadMax (a b c lo hi : ℚ) : ℚ :=
  if lo ≤ -b / (2 * a) ∧ -b / (2 * a) ≤ hi then
    max (max |qv a b c lo| |qv a b c hi|) |qv a b c (-b / (2 * a))|
  else max |qv a b c lo| |qv a b c hi|

def bndA (lo hi : ℚ) : ℚ :=
  linMax 1 (-2) lo hi ^ 22 * linMax 1 (-3) lo hi ^ 28 * linMax 1 (-4) lo hi ^ 18 *
    linMax 5 (-12) lo hi ^ 4 * quadMax 17 (-102) 144 lo hi ^ 2 *
    quadMax 19 (-108) 144 lo hi ^ 2

theorem linMax_spec (a b lo hi : ℚ) (x : ℝ) (h1 : (lo : ℝ) ≤ x) (h2 : x ≤ hi) :
    |(a : ℝ) * x + b| ≤ (linMax a b lo hi : ℚ) := by
  unfold linMax
  push_cast
  rw [abs_le]
  rcases le_total 0 (a : ℝ) with ha | ha
  · have e1 : (a : ℝ) * lo ≤ a * x := mul_le_mul_of_nonneg_left h1 ha
    have e2 : (a : ℝ) * x ≤ a * hi := mul_le_mul_of_nonneg_left h2 ha
    constructor
    · have := neg_abs_le ((a : ℝ) * lo + b)
      have := le_max_left |(a : ℝ) * lo + b| |(a : ℝ) * hi + b|
      linarith
    · have := le_abs_self ((a : ℝ) * hi + b)
      have := le_max_right |(a : ℝ) * lo + b| |(a : ℝ) * hi + b|
      linarith
  · have e1 : (a : ℝ) * x ≤ a * lo := mul_le_mul_of_nonpos_left h1 ha
    have e2 : (a : ℝ) * hi ≤ a * x := mul_le_mul_of_nonpos_left h2 ha
    constructor
    · have := neg_abs_le ((a : ℝ) * hi + b)
      have := le_max_right |(a : ℝ) * lo + b| |(a : ℝ) * hi + b|
      linarith
    · have := le_abs_self ((a : ℝ) * lo + b)
      have := le_max_left |(a : ℝ) * lo + b| |(a : ℝ) * hi + b|
      linarith

theorem quadMax_spec (a b c lo hi : ℚ) (ha : 0 < a) (x : ℝ) (h1 : (lo : ℝ) ≤ x)
    (h2 : x ≤ hi) :
    |(a : ℝ) * x ^ 2 + b * x + c| ≤ (quadMax a b c lo hi : ℚ) := by
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  set f : ℝ → ℝ := fun y => (a : ℝ) * y ^ 2 + b * y + c with hf
  have hlo : ∀ y : ℚ, ((qv a b c y : ℚ) : ℝ) = f y := fun y => by simp [qv, hf]
  -- the upper side: f x ≤ max (f lo) (f hi)
  have hup : f x ≤ max (f lo) (f hi) := by
    by_cases hc : (a : ℝ) * (x + lo) + b ≤ 0
    · have : f x - f lo = (x - lo) * ((a : ℝ) * (x + lo) + b) := by simp only [hf]; ring
      have : f x ≤ f lo := by nlinarith
      exact this.trans (le_max_left _ _)
    · have hc' : 0 ≤ (a : ℝ) * (x + hi) + b := by nlinarith
      have : f x - f hi = (x - hi) * ((a : ℝ) * (x + hi) + b) := by simp only [hf]; ring
      have : f x ≤ f hi := by nlinarith
      exact this.trans (le_max_right _ _)
  set v : ℚ := -b / (2 * a) with hv
  have hfv : f v ≤ f x := by
    have : f x - f v = (a : ℝ) * (x - v) ^ 2 := by
      simp only [hf, hv]; push_cast; field_simp; ring
    nlinarith [sq_nonneg (x - v)]
  unfold quadMax
  rw [← hv]
  split_ifs with hin
  · push_cast
    rw [hlo, hlo, hlo, abs_le]
    constructor
    · have := neg_abs_le (f v)
      have := le_max_right (max |f lo| |f hi|) |f v|
      linarith
    · have := le_abs_self (f lo); have := le_abs_self (f hi)
      have := le_max_left (max |f lo| |f hi|) |f v|
      have := le_max_left |f lo| |f hi|; have := le_max_right |f lo| |f hi|
      have hmx : max (f lo) (f hi) ≤ max |f lo| |f hi| := max_le_max (le_abs_self _) (le_abs_self _)
      show f x ≤ _
      linarith
  · push_cast
    rw [hlo, hlo, abs_le]
    have hmx : max (f lo) (f hi) ≤ max |f lo| |f hi| := max_le_max (le_abs_self _) (le_abs_self _)
    refine ⟨?_, by show f x ≤ _; linarith⟩
    -- vertex outside: f monotone on [lo, hi]
    rw [not_and_or, not_le, not_le] at hin
    have hv' : ∀ q : ℚ, ((q : ℚ) : ℝ) = q := fun _ => rfl
    rcases hin with hin | hin
    · have hvr : ((v : ℚ) : ℝ) < lo := by exact_mod_cast hin
      have hvd : (v : ℝ) = -(b : ℝ) / (2 * a) := by simp [hv]
      have : 0 ≤ (a : ℝ) * (x + lo) + b := by
        rw [hvd] at hvr
        rw [div_lt_iff₀ (by linarith)] at hvr
        nlinarith
      have : f x - f lo = (x - lo) * ((a : ℝ) * (x + lo) + b) := by simp only [hf]; ring
      have hfl : f lo ≤ f x := by nlinarith
      have := neg_abs_le (f lo); have := le_max_left |f lo| |f hi|
      show -(max |f lo| |f hi|) ≤ f x
      linarith
    · have hvr : (hi : ℝ) < v := by exact_mod_cast hin
      have hvd : (v : ℝ) = -(b : ℝ) / (2 * a) := by simp [hv]
      have : (a : ℝ) * (x + hi) + b ≤ 0 := by
        rw [hvd] at hvr
        rw [lt_div_iff₀ (by linarith)] at hvr
        nlinarith
      have : f x - f hi = (x - hi) * ((a : ℝ) * (x + hi) + b) := by simp only [hf]; ring
      have hfh : f hi ≤ f x := by nlinarith
      have := neg_abs_le (f hi); have := le_max_right |f lo| |f hi|
      show -(max |f lo| |f hi|) ≤ f x
      linarith

theorem bndA_spec (lo hi : ℚ) (x : ℝ) (h1 : (lo : ℝ) ≤ x) (h2 : x ≤ hi) :
    Ar x ≤ (bndA lo hi : ℚ) := by
  have l1 := linMax_spec 1 (-2) lo hi x h1 h2
  have l2 := linMax_spec 1 (-3) lo hi x h1 h2
  have l3 := linMax_spec 1 (-4) lo hi x h1 h2
  have l4 := linMax_spec 5 (-12) lo hi x h1 h2
  have q5 := quadMax_spec 17 (-102) 144 lo hi (by norm_num) x h1 h2
  have q6 := quadMax_spec 19 (-108) 144 lo hi (by norm_num) x h1 h2
  push_cast at l1 l2 l3 l4 q5 q6
  rw [← abs_of_nonneg (Ar_nonneg x)]
  unfold Ar bndA
  push_cast
  simp only [abs_mul, abs_pow]
  have e1 : |x - 2| = |1 * x + -2| := by ring_nf
  have e2 : |x - 3| = |1 * x + -3| := by ring_nf
  have e3 : |x - 4| = |1 * x + -4| := by ring_nf
  have e4 : |5 * x - 12| = |5 * x + -12| := by ring_nf
  have e5 : |17 * x ^ 2 - 102 * x + 144| = |17 * x ^ 2 + -102 * x + 144| := by ring_nf
  have e6 : |19 * x ^ 2 - 108 * x + 144| = |19 * x ^ 2 + -108 * x + 144| := by ring_nf
  rw [e1, e2, e3, e4, e5, e6]
  gcongr

def chkA (c : ℚ) : List ℚ → Bool
  | lo :: hi :: rest =>
    decide (0 < lo) && decide (lo ≤ hi) && decide (bndA lo hi ≤ (c * lo) ^ 40) &&
      chkA c (hi :: rest)
  | _ => true

def lastE : ℚ → List ℚ → ℚ
  | lo, [] => lo
  | _, hi :: rest => lastE hi rest

theorem chkA_pair (c : ℚ) (hc : 0 < c) (lo hi : ℚ) (h0 : 0 < lo)
    (hb : bndA lo hi ≤ (c * lo) ^ 40) (x : ℝ) (h1 : (lo : ℝ) ≤ x) (h2 : x ≤ hi) :
    Ar x ≤ ((c : ℝ) * x) ^ 40 := by
  have := bndA_spec lo hi x h1 h2
  have hb' : ((bndA lo hi : ℚ) : ℝ) ≤ ((c : ℝ) * lo) ^ 40 := by exact_mod_cast hb
  have hlo : (0 : ℝ) < lo := by exact_mod_cast h0
  have hc' : (0 : ℝ) < c := by exact_mod_cast hc
  calc Ar x ≤ _ := this
    _ ≤ _ := hb'
    _ ≤ _ := by gcongr

theorem chkA_spec (c : ℚ) (hc : 0 < c) : ∀ (rest : List ℚ) (lo hi : ℚ),
    chkA c (lo :: hi :: rest) = true →
    ∀ x : ℝ, (lo : ℝ) ≤ x → x ≤ (lastE hi rest : ℚ) → Ar x ≤ ((c : ℝ) * x) ^ 40
  | [], lo, hi, h, x, h1, h2 => by
    simp only [chkA, Bool.and_eq_true, decide_eq_true_eq] at h
    exact chkA_pair c hc lo hi h.1.1.1 h.1.2 x h1 (by simpa [lastE] using h2)
  | hi' :: rest, lo, hi, h, x, h1, h2 => by
    simp only [chkA, Bool.and_eq_true, decide_eq_true_eq] at h
    rcases le_or_gt x hi with hx | hx
    · exact chkA_pair c hc lo hi h.1.1.1 h.1.2 x h1 hx
    · have hr : chkA c (hi :: hi' :: rest) = true := by
        simp only [chkA, Bool.and_eq_true, decide_eq_true_eq]; exact h.2
      exact chkA_spec c hc rest hi hi' hr x hx.le (by simpa [lastE] using h2)

/-- The subdivision of `[2, 4]`. -/
def gridA : List ℚ := [
  2, 33/16, 67/32, 17/8, 69/32, 139/64, 279/128, 35/16, 281/128, 563/256, 141/64, 565/256,
  283/128, 567/256, 71/32, 569/256, 285/128, 571/256, 143/64, 573/256, 287/128, 9/4, 145/64,
  73/32, 147/64, 295/128, 37/16, 297/128, 149/64, 299/128, 75/32, 151/64, 19/8, 77/32, 39/16,
  157/64, 315/128, 79/32, 633/256, 317/128, 635/256, 159/64, 1273/512, 637/256, 1275/512,
  319/128, 1277/512, 639/256, 1279/512, 2559/1024, 5/2, 2561/1024, 1281/512, 2563/1024,
  641/256, 2565/1024, 1283/512, 2567/1024, 5135/2048, 321/128, 5137/2048, 2569/1024, 5139/2048,
  1285/512, 5141/2048, 2571/1024, 5143/2048, 643/256, 5145/2048, 2573/1024, 5147/2048,
  1287/512, 5149/2048, 2575/1024, 5151/2048, 161/64, 5153/2048, 2577/1024, 5155/2048, 1289/512,
  5157/2048, 2579/1024, 5159/2048, 645/256, 5161/2048, 2581/1024, 5163/2048, 1291/512,
  5165/2048, 2583/1024, 5167/2048, 323/128, 5169/2048, 2585/1024, 5171/2048, 1293/512,
  5173/2048, 2587/1024, 5175/2048, 647/256, 5177/2048, 2589/1024, 5179/2048, 1295/512,
  2591/1024, 81/32, 2593/1024, 1297/512, 2595/1024, 649/256, 2597/1024, 1299/512, 2599/1024,
  325/128, 1301/512, 651/256, 1303/512, 163/64, 1305/512, 653/256, 327/128, 655/256, 41/16,
  657/256, 329/128, 165/64, 331/128, 83/32, 167/64, 21/8, 85/32, 43/16, 11/4, 3, 13/4, 53/16,
  27/8, 109/32, 55/16, 111/32, 7/2, 113/32, 57/16, 115/32, 231/64, 29/8, 233/64, 117/32,
  235/64, 59/16, 119/32, 15/4, 121/32, 61/16, 123/32, 31/8, 63/16, 4]

theorem gridA_ok : chkA (2256 / 10000) gridA = true := by decide +kernel

/-- **The kernel bound**: `A(x) ≤ (0.2256 x)^40` on `[2, 4]`. -/
theorem Ar_le (x : ℝ) (h1 : 2 ≤ x) (h2 : x ≤ 4) : Ar x ≤ ((2256 / 10000 : ℝ) * x) ^ 40 := by
  have := chkA_spec (2256 / 10000) (by norm_num) _ _ _ gridA_ok x
    (by norm_num; exact h1) (by norm_num [lastE]; exact h2)
  simpa using this

end

section

open Polynomial Finset

/-! ### The Pade polynomial `H_m = 4 (x - 3) A^m` -/

/-- Graded divisibility: `p ^ (k - w j)` divides the `j`-th coefficient
whenever `w j < k`. -/
def Gr (p w k : ℕ) (P : ℤ[X]) : Prop :=
  ∀ j, w * j < k → (p : ℤ) ^ (k - w * j) ∣ P.coeff j

theorem Gr.mul {p w k l : ℕ} {P Q : ℤ[X]} (hP : Gr p w k P) (hQ : Gr p w l Q) :
    Gr p w (k + l) (P * Q) := by
  intro j hj
  rw [coeff_mul]
  refine Finset.dvd_sum fun x hx => ?_
  rw [HasAntidiagonal.mem_antidiagonal] at hx
  have hx' : w * x.1 + w * x.2 = w * j := by rw [← mul_add, hx]
  by_cases h1 : w * x.1 < k
  · by_cases h2 : w * x.2 < l
    · have e : k + l - w * j = (k - w * x.1) + (l - w * x.2) := by omega
      rw [e, pow_add]
      exact mul_dvd_mul (hP _ h1) (hQ _ h2)
    · have e : k - w * x.1 ≥ k + l - w * j := by omega
      exact (pow_dvd_pow _ e).trans ((hP _ h1).mul_right _)
  · have h2 : w * x.2 < l := by omega
    have e : l - w * x.2 ≥ k + l - w * j := by omega
    exact (pow_dvd_pow _ e).trans ((hQ _ h2).mul_left _)

theorem Gr.pow {p w k : ℕ} {P : ℤ[X]} (hP : Gr p w k P) (m : ℕ) : Gr p w (k * m) (P ^ m) := by
  induction m with
  | zero => intro j hj; omega
  | succ m ih => rw [pow_succ, mul_add, mul_one]; exact ih.mul hP

theorem Gr.zero {p w : ℕ} (P : ℤ[X]) : Gr p w 0 P := fun j hj => by omega

/-- The linear and quadratic factors. -/
noncomputable def F1 : ℤ[X] := X - C 2
noncomputable def F2 : ℤ[X] := X - C 3
noncomputable def F3 : ℤ[X] := X - C 4
noncomputable def F4 : ℤ[X] := C 5 * X - C 12
noncomputable def F5 : ℤ[X] := C 17 * X ^ 2 - C 102 * X + C 144
noncomputable def F6 : ℤ[X] := C 19 * X ^ 2 - C 108 * X + C 144

/-- `A = (x-2)^22 (x-3)^28 (x-4)^18 (5x-12)^4 (17x^2-102x+144)^2 (19x^2-108x+144)^2`. -/
noncomputable def A : ℤ[X] := F1 ^ 22 * F2 ^ 28 * F3 ^ 18 * F4 ^ 4 * F5 ^ 2 * F6 ^ 2

/-- `H_m = 4 (x - 3) A^m`, of degree `≤ 2n` with `n = 40 m + 1`. -/
noncomputable def H (m : ℕ) : ℤ[X] := C 4 * F2 * A ^ m

theorem natDegree_A : A.natDegree ≤ 80 := by
  have h1 : F1.natDegree ≤ 1 := by unfold F1; compute_degree!
  have h2 : F2.natDegree ≤ 1 := by unfold F2; compute_degree!
  have h3 : F3.natDegree ≤ 1 := by unfold F3; compute_degree!
  have h4 : F4.natDegree ≤ 1 := by unfold F4; compute_degree!
  have h5 : F5.natDegree ≤ 2 := by unfold F5; compute_degree!
  have h6 : F6.natDegree ≤ 2 := by unfold F6; compute_degree!
  unfold A
  exact natDegree_mul_le_of_le (natDegree_mul_le_of_le (natDegree_mul_le_of_le
    (natDegree_mul_le_of_le (natDegree_mul_le_of_le (natDegree_pow_le_of_le 22 h1)
      (natDegree_pow_le_of_le 28 h2)) (natDegree_pow_le_of_le 18 h3))
    (natDegree_pow_le_of_le 4 h4)) (natDegree_pow_le_of_le 2 h5)) (natDegree_pow_le_of_le 2 h6)

theorem natDegree_H (m : ℕ) : (H m).natDegree ≤ 2 * (40 * m + 1) := by
  unfold H
  have h2 : F2.natDegree ≤ 1 := by unfold F2; compute_degree!
  have h := natDegree_mul_le_of_le (natDegree_mul_le_of_le (natDegree_C (4 : ℤ)).le h2)
    (natDegree_pow_le_of_le m natDegree_A)
  omega

theorem Gr2_A : Gr 2 2 80 A := by
  have g1 : Gr 2 2 1 F1 := fun j hj => by
    obtain rfl : j = 0 := by omega
    norm_num [F1]
  have g3 : Gr 2 2 2 F3 := fun j hj => by
    obtain rfl : j = 0 := by omega
    norm_num [F3]
  have g4 : Gr 2 2 2 F4 := fun j hj => by
    obtain rfl : j = 0 := by omega
    norm_num [F4]
  have g5 : Gr 2 2 3 F5 := fun j hj => by
    rcases (show j = 0 ∨ j = 1 by omega) with rfl | rfl
    · norm_num [F5, coeff_X]
    · norm_num [F5, coeff_X]
  have g6 : Gr 2 2 4 F6 := fun j hj => by
    rcases (show j = 0 ∨ j = 1 by omega) with rfl | rfl
    · norm_num [F6, coeff_X]
    · norm_num [F6, coeff_X]
  have := ((((((g1.pow 22).mul ((Gr.zero (p := 2) (w := 2) F2).pow 28)).mul (g3.pow 18)).mul
    (g4.pow 4)).mul (g5.pow 2)).mul (g6.pow 2))
  simpa [A] using this

theorem Gr3_A : Gr 3 1 40 A := by
  have g2 : Gr 3 1 1 F2 := fun j hj => by
    obtain rfl : j = 0 := by omega
    norm_num [F2]
  have g4 : Gr 3 1 1 F4 := fun j hj => by
    obtain rfl : j = 0 := by omega
    norm_num [F4]
  have g5 : Gr 3 1 2 F5 := fun j hj => by
    rcases (show j = 0 ∨ j = 1 by omega) with rfl | rfl
    · norm_num [F5, coeff_X]
    · norm_num [F5, coeff_X]
  have g6 : Gr 3 1 2 F6 := fun j hj => by
    rcases (show j = 0 ∨ j = 1 by omega) with rfl | rfl
    · norm_num [F6, coeff_X]
    · norm_num [F6, coeff_X]
  have := (((((((Gr.zero (p := 3) (w := 1) F1).pow 22).mul (g2.pow 28)).mul
    ((Gr.zero (p := 3) (w := 1) F3).pow 18)).mul (g4.pow 4)).mul (g5.pow 2)).mul (g6.pow 2))
  simpa [A] using this

/-- The ideal condition: `12^(n-j)` divides the `j`-th coefficient of
`H_m` for `j < n = 40 m + 1`. -/
theorem H_dvd (m j : ℕ) (hj : j < 40 * m + 1) :
    (12 : ℤ) ^ (40 * m + 1 - j) ∣ (H m).coeff j := by
  have g2 : Gr 2 2 (2 * (40 * m + 1)) (H m) := by
    have c4 : Gr 2 2 2 (C (4 : ℤ)) := fun j hj => by
      obtain rfl : j = 0 := by omega
      simp
    have := (c4.mul (Gr.zero (p := 2) (w := 2) F2)).mul (Gr2_A.pow m)
    simpa [H, show 2 + 0 + 80 * m = 2 * (40 * m + 1) by ring] using this
  have g3 : Gr 3 1 (40 * m + 1) (H m) := by
    have g2' : Gr 3 1 1 F2 := fun j hj => by
      obtain rfl : j = 0 := by omega
      norm_num [F2]
    have := ((Gr.zero (p := 3) (w := 1) (C (4 : ℤ))).mul g2').mul (Gr3_A.pow m)
    simpa [H, show 0 + 1 + 40 * m = 40 * m + 1 by ring] using this
  have h2 := g2 j (by omega)
  have h3 := g3 j (by omega)
  simp only [Nat.cast_ofNat] at h2 h3
  have e2 : (2 : ℤ) ^ (2 * (40 * m + 1) - 2 * j) = 4 ^ (40 * m + 1 - j) := by
    rw [show 2 * (40 * m + 1) - 2 * j = 2 * (40 * m + 1 - j) by omega, pow_mul]; norm_num
  rw [e2] at h2
  rw [one_mul] at h3
  rw [show (12 : ℤ) = 4 * 3 by norm_num, mul_pow]
  exact IsCoprime.mul_dvd (IsCoprime.pow (by norm_num)) h2 h3

theorem aeval_H (m : ℕ) (x : ℝ) : aeval x (H m) = 4 * (x - 3) * Ar x ^ m := by
  simp only [H, A, F1, F2, F3, F4, F5, F6, Ar, map_mul, map_sub, map_add, map_pow, aeval_X,
    map_ofNat]

/-! The majorant bound on the middle coefficient. -/

/-- Coefficientwise domination `|P_j| ≤ Pt_j`. -/
def Dom (P Pt : ℤ[X]) : Prop := ∀ j, |P.coeff j| ≤ Pt.coeff j

theorem Dom.mul {P Pt Q Qt : ℤ[X]} (hP : Dom P Pt) (hQ : Dom Q Qt) : Dom (P * Q) (Pt * Qt) := by
  intro j
  rw [coeff_mul, coeff_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun x _ => ?_)
  rw [abs_mul]
  exact mul_le_mul (hP _) (hQ _) (abs_nonneg _) ((abs_nonneg _).trans (hP _))

theorem Dom.pow {P Pt : ℤ[X]} (hP : Dom P Pt) (m : ℕ) : Dom (P ^ m) (Pt ^ m) := by
  induction m with
  | zero => intro j; rw [pow_zero, pow_zero]; rcases j with _ | j <;> simp [coeff_one]
  | succ m ih => rw [pow_succ, pow_succ]; exact ih.mul hP

theorem dom_lin (a c : ℤ) (ha : 0 ≤ a) : Dom (C a * X - C c) (C a * X + C |c|) := by
  intro j
  rcases j with _ | _ | j <;>
    simp only [coeff_add, coeff_sub, coeff_C_mul, coeff_X, coeff_C] <;> norm_num [abs_of_nonneg ha]

theorem dom_quad (a b c : ℤ) (ha : 0 ≤ a) (hc : 0 ≤ c) :
    Dom (C a * X ^ 2 - C b * X + C c) (C a * X ^ 2 + C |b| * X + C c) := by
  intro j
  rcases j with _ | _ | _ | j <;>
    simp only [coeff_add, coeff_sub, coeff_C_mul, coeff_X, coeff_C, coeff_X_pow] <;>
    norm_num [abs_of_nonneg ha, abs_of_nonneg hc]

/-- The majorant `Ht_m = 4 (x + 3) At^m`. -/
noncomputable def At : ℤ[X] :=
  (C 1 * X + C 2) ^ 22 * (C 1 * X + C 3) ^ 28 * (C 1 * X + C 4) ^ 18 * (C 5 * X + C 12) ^ 4 *
    (C 17 * X ^ 2 + C 102 * X + C 144) ^ 2 * (C 19 * X ^ 2 + C 108 * X + C 144) ^ 2

noncomputable def Ht (m : ℕ) : ℤ[X] := C 4 * (C 1 * X + C 3) * At ^ m

theorem dom_H (m : ℕ) : Dom (H m) (Ht m) := by
  have d1 : Dom F1 (C 1 * X + C 2) := by
    have := dom_lin 1 2 (by norm_num); simpa [F1] using this
  have d2 : Dom F2 (C 1 * X + C 3) := by
    have := dom_lin 1 3 (by norm_num); simpa [F2] using this
  have d3 : Dom F3 (C 1 * X + C 4) := by
    have := dom_lin 1 4 (by norm_num); simpa [F3] using this
  have d4 : Dom F4 (C 5 * X + C 12) := by
    have := dom_lin 5 12 (by norm_num); simpa [F4] using this
  have d5 : Dom F5 (C 17 * X ^ 2 + C 102 * X + C 144) := by
    have := dom_quad 17 102 144 (by norm_num) (by norm_num); simpa [F5] using this
  have d6 : Dom F6 (C 19 * X ^ 2 + C 108 * X + C 144) := by
    have := dom_quad 19 108 144 (by norm_num) (by norm_num); simpa [F6] using this
  have dC : Dom (C (4 : ℤ)) (C 4) := by
    intro j; rcases j with _ | j <;> simp only [coeff_C] <;> norm_num
  have dA : Dom A At := (((((d1.pow 22).mul (d2.pow 28)).mul (d3.pow 18)).mul (d4.pow 4)).mul
    (d5.pow 2)).mul (d6.pow 2)
  exact (dC.mul d2).mul (dA.pow m)

theorem coeff_le_aeval (P Pt : ℤ[X]) (hD : Dom P Pt) (n : ℕ) (ρ : ℝ) (hρ : 0 ≤ ρ) :
    (|P.coeff n| : ℝ) * ρ ^ n ≤ aeval ρ Pt := by
  have hnn : ∀ i, (0 : ℝ) ≤ Pt.coeff i * ρ ^ i := fun i =>
    mul_nonneg (by exact_mod_cast (abs_nonneg _).trans (hD i)) (pow_nonneg hρ _)
  rw [aeval_eq_sum_range]
  simp only [zsmul_eq_mul]
  have hle : (|P.coeff n| : ℝ) * ρ ^ n ≤ Pt.coeff n * ρ ^ n :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hD n) (pow_nonneg hρ _)
  refine hle.trans ?_
  by_cases hn : n ∈ range (Pt.natDegree + 1)
  · exact Finset.single_le_sum (fun i _ => hnn i) hn
  · rw [mem_range, not_lt] at hn
    rw [coeff_eq_zero_of_natDegree_lt (by omega)]
    simp only [Int.cast_zero, zero_mul]
    exact Finset.sum_nonneg fun i _ => hnn i

/-- The real evaluation of the majorant `At`. -/
def Atr (ρ : ℝ) : ℝ :=
  (ρ + 2) ^ 22 * (ρ + 3) ^ 28 * (ρ + 4) ^ 18 * (5 * ρ + 12) ^ 4 *
    (17 * ρ ^ 2 + 102 * ρ + 144) ^ 2 * (19 * ρ ^ 2 + 108 * ρ + 144) ^ 2

theorem aeval_Ht (m : ℕ) (ρ : ℝ) : aeval ρ (Ht m) = 4 * (ρ + 3) * Atr ρ ^ m := by
  simp only [Ht, At, Atr, map_mul, map_add, map_pow, aeval_X, one_mul, map_ofNat, map_one]

/-- The middle-coefficient bound `|h_n| ρ^n ≤ 4 (ρ + 3) At(ρ)^m`. -/
theorem coeff_H_bound (m : ℕ) (ρ : ℝ) (hρ : 0 ≤ ρ) :
    (|(H m).coeff (40 * m + 1)| : ℝ) * ρ ^ (40 * m + 1) ≤ 4 * (ρ + 3) * Atr ρ ^ m := by
  rw [← aeval_Ht]; exact coeff_le_aeval _ _ (dom_H m) _ ρ hρ

end

section

open Polynomial Finset

/-! ### The integral formula: `d_n ∫_a^b P(x)/x^(n+1) = d_n P_n log(b/a) + integer` -/

theorem integrand_eq (P : ℤ[X]) (n N : ℕ) (hN : P.natDegree < N) (x : ℝ) (hx : x ≠ 0) :
    aeval x P / x ^ (n + 1) = ∑ i ∈ range N, (P.coeff i : ℝ) * x ^ ((i : ℤ) - (n + 1)) := by
  rw [aeval_eq_sum_range' hN, Finset.sum_div]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [zsmul_eq_mul, mul_div_assoc, zpow_sub₀ hx, zpow_natCast]
  norm_cast

theorem integral_sum_form (P : ℤ[X]) (n N : ℕ) (hN : P.natDegree < N) (a b : ℝ) (ha : 0 < a)
    (hb : 0 < b) :
    ∫ x in a..b, aeval x P / x ^ (n + 1) =
      ∑ i ∈ range N, (P.coeff i : ℝ) * ∫ x in a..b, x ^ ((i : ℤ) - (n + 1)) := by
  have h0 : (0 : ℝ) ∉ Set.uIcc a b := Set.notMem_uIcc_of_lt ha hb
  rw [intervalIntegral.integral_congr (g := fun x => ∑ i ∈ range N,
    (P.coeff i : ℝ) * x ^ ((i : ℤ) - (n + 1))) fun x hx =>
      integrand_eq P n N hN x (fun h => h0 (h ▸ hx))]
  rw [intervalIntegral.integral_finsetSum fun i _ =>
    (intervalIntegral.intervalIntegrable_zpow (Or.inr h0)).const_mul _]
  simp only [intervalIntegral.integral_const_mul]

theorem integral_term (n i : ℕ) (a b : ℝ) (ha : 0 < a) (hb : 0 < b) (hi : i ≠ n) :
    ∫ x in a..b, x ^ ((i : ℤ) - (n + 1)) =
      (b ^ ((i : ℤ) - n) - a ^ ((i : ℤ) - n)) / ((i : ℤ) - n : ℤ) := by
  have h0 : (0 : ℝ) ∉ Set.uIcc a b := Set.notMem_uIcc_of_lt ha hb
  rw [integral_zpow (Or.inr ⟨by omega, h0⟩)]
  have e : (i : ℤ) - (n + 1) + 1 = (i : ℤ) - n := by ring
  rw [e]
  push_cast
  ring

theorem integral_log_term (n : ℕ) (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    ∫ x in a..b, x ^ ((n : ℤ) - (n + 1)) = Real.log (b / a) := by
  have e : ∀ x : ℝ, x ^ ((n : ℤ) - (n + 1)) = x⁻¹ := fun x => by
    rw [show (n : ℤ) - (n + 1) = -1 by ring, zpow_neg_one]
  simp only [e]
  exact integral_inv_of_pos ha hb

/-- The integer piece of term `i ≠ n`. -/
def rTerm (P : ℤ[X]) (n a b d i : ℕ) : ℤ :=
  if n < i then P.coeff i * ((b : ℤ) ^ (i - n) - (a : ℤ) ^ (i - n)) * ((d / (i - n) : ℕ) : ℤ)
  else (P.coeff i / 12 ^ (n - i)) * (((12 / a : ℕ) : ℤ) ^ (n - i) - ((12 / b : ℕ) : ℤ) ^ (n - i)) *
    ((d / (n - i) : ℕ) : ℤ)

theorem rTerm_eq (P : ℤ[X]) (n a b d i : ℕ) (hi : i ≠ n) (hi2 : i ≤ 2 * n)
    (hdiv : ∀ j < n, (12 : ℤ) ^ (n - j) ∣ P.coeff j) (ha : 0 < a) (hb : 0 < b)
    (ha12 : a ∣ 12) (hb12 : b ∣ 12) (hd : ∀ k, 1 ≤ k → k ≤ n → k ∣ d) :
    (d : ℝ) * ((P.coeff i : ℝ) * ((b ^ ((i : ℤ) - n) - a ^ ((i : ℤ) - n)) / ((i : ℤ) - n : ℤ))) =
      rTerm P n a b d i := by
  unfold rTerm
  have ha' : (a : ℝ) ≠ 0 := by positivity
  have hb' : (b : ℝ) ≠ 0 := by positivity
  split_ifs with h
  · set k := i - n with hk
    have hk1 : 1 ≤ k := by omega
    obtain ⟨e, he⟩ := hd k hk1 (by omega)
    have ez : (i : ℤ) - n = (k : ℤ) := by omega
    rw [ez, zpow_natCast, zpow_natCast, he, Nat.mul_div_cancel_left _ (by omega)]
    have hk0 : (k : ℝ) ≠ 0 := by positivity
    push_cast
    field_simp
  · have hlt : i < n := by omega
    set k := n - i with hk
    have hk1 : 1 ≤ k := by omega
    obtain ⟨e, he⟩ := hd k hk1 (by omega)
    obtain ⟨c, hc⟩ := hdiv i hlt
    obtain ⟨a', ha'e⟩ := ha12
    obtain ⟨b', hb'e⟩ := hb12
    have ez : (i : ℤ) - n = -(k : ℤ) := by omega
    have hka : 12 / a = a' := by rw [ha'e, Nat.mul_div_cancel_left _ ha]
    have hkb : 12 / b = b' := by rw [hb'e, Nat.mul_div_cancel_left _ hb]
    rw [ez, zpow_neg, zpow_neg, zpow_natCast, zpow_natCast, he,
      Nat.mul_div_cancel_left _ (by omega), hc, Int.mul_ediv_cancel_left _ (by positivity),
      hka, hkb]
    have hk0 : (k : ℝ) ≠ 0 := by positivity
    have ha2 : (a' : ℝ) = 12 / a := by
      rw [eq_div_iff ha']; exact_mod_cast (by rw [ha'e]; ring : a' * a = 12)
    have hb2 : (b' : ℝ) = 12 / b := by
      rw [eq_div_iff hb']; exact_mod_cast (by rw [hb'e]; ring : b' * b = 12)
    push_cast
    rw [ha2, hb2, ← hk, div_pow, div_pow]
    field_simp
    ring

/-- **The integral formula.** -/
theorem integral_formula (P : ℤ[X]) (n : ℕ) (hdeg : P.natDegree ≤ 2 * n)
    (hdiv : ∀ j < n, (12 : ℤ) ^ (n - j) ∣ P.coeff j) (a b : ℕ) (ha : 0 < a) (hb : 0 < b)
    (ha12 : a ∣ 12) (hb12 : b ∣ 12) (d : ℕ) (hd : ∀ k, 1 ≤ k → k ≤ n → k ∣ d) :
    ∃ R : ℤ, (d : ℝ) * ∫ x in (a : ℝ)..b, aeval x P / x ^ (n + 1) =
      d * P.coeff n * Real.log (b / a) + R := by
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  have hb' : (0 : ℝ) < b := by exact_mod_cast hb
  refine ⟨∑ i ∈ (range (2 * n + 1)).erase n, rTerm P n a b d i, ?_⟩
  rw [integral_sum_form P n (2 * n + 1) (by omega) _ _ ha' hb', Finset.mul_sum,
    ← Finset.add_sum_erase _ _ (mem_range.mpr (by omega : n < 2 * n + 1)),
    integral_log_term n _ _ ha' hb']
  push_cast
  congr 1
  · ring
  · refine Finset.sum_congr rfl fun i hi => ?_
    rw [mem_erase, mem_range] at hi
    rw [integral_term n i _ _ ha' hb' hi.1]
    exact rTerm_eq P n a b d i hi.1 (by omega) hdiv ha hb ha12 hb12 hd

end

section

/-! ### Bounds on the two Pade integrals -/

/-- The integrand `H_m(x) / x^(n+1)`, `n = 40 m + 1`. -/
noncomputable def fH (m : ℕ) (x : ℝ) : ℝ := aeval x (H m) / x ^ (40 * m + 1 + 1)

theorem fH_eq (m : ℕ) (x : ℝ) : fH m x = 4 * (x - 3) * Ar x ^ m / x ^ (40 * m + 2) := by
  rw [fH, aeval_H]

theorem fH_int (m : ℕ) (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    IntervalIntegrable (fH m) MeasureTheory.volume a b := by
  apply ContinuousOn.intervalIntegrable
  apply ContinuousOn.div (Polynomial.continuous_aeval (H m)).continuousOn
    (continuous_pow _).continuousOn
  intro x hx
  have : 0 < x := by
    rcases Set.mem_uIcc.mp hx with h | h <;> linarith [h.1, min_le_left a b]
  positivity

theorem fH_abs_le (m : ℕ) (x : ℝ) (h1 : 2 ≤ x) (h2 : x ≤ 4) :
    |fH m x| ≤ ((2256 / 10000 : ℝ) ^ 40) ^ m := by
  rw [fH_eq]
  have hx : 0 < x := by linarith
  have hA := Ar_le x h1 h2
  have hA0 := Ar_nonneg x
  have hc : (0 : ℝ) ≤ 2256 / 10000 := by norm_num
  have e1 : |4 * (x - 3)| ≤ x ^ 2 := by
    rw [abs_le]; constructor <;> nlinarith
  have hpow : Ar x ^ m ≤ ((2256 / 10000 : ℝ) ^ 40) ^ m * (x ^ 40) ^ m := by
    rw [← mul_pow, ← mul_pow]; exact pow_le_pow_left₀ hA0 hA m
  rw [abs_div, abs_mul, abs_of_nonneg (pow_nonneg hA0 m), abs_of_pos (pow_pos hx _),
    div_le_iff₀ (pow_pos hx _)]
  calc |4 * (x - 3)| * Ar x ^ m ≤ x ^ 2 * (((2256 / 10000 : ℝ) ^ 40) ^ m * (x ^ 40) ^ m) :=
        mul_le_mul e1 hpow (by positivity) (by positivity)
    _ = ((2256 / 10000 : ℝ) ^ 40) ^ m * x ^ (40 * m + 2) := by ring

theorem I_abs_le (m : ℕ) (a b : ℝ) (h2a : 2 ≤ a) (hab : a ≤ b) (hb4 : b ≤ 4) (hba : b - a ≤ 1) :
    |∫ x in a..b, fH m x| ≤ ((2256 / 10000 : ℝ) ^ 40) ^ m := by
  have h := intervalIntegral.norm_integral_le_of_norm_le_const (a := a) (b := b) (f := fH m)
    (C := ((2256 / 10000 : ℝ) ^ 40) ^ m) fun x hx => by
      rw [Set.uIoc_of_le hab] at hx
      exact fH_abs_le m x (by linarith [hx.1]) (by linarith [hx.2])
  rw [Real.norm_eq_abs] at h
  refine h.trans ?_
  rw [abs_of_nonneg (by linarith)]
  have : (0 : ℝ) ≤ ((2256 / 10000 : ℝ) ^ 40) ^ m := by positivity
  nlinarith

theorem I2_nonneg (m : ℕ) : 0 ≤ ∫ x in (3 : ℝ)..4, fH m x := by
  apply intervalIntegral.integral_nonneg (by norm_num)
  intro u hu
  rw [fH_eq]
  have := Ar_nonneg u
  have : 0 ≤ u - 3 := by linarith [hu.1]
  have : 0 < u := by linarith [hu.1]
  positivity

/-- The lower-bound window `[α, β] = [1289/512, 645/256]` inside `(2, 3)`. -/
noncomputable def lamA : ℝ :=
  (1289 / 512 - 2) ^ 22 * (3 - 645 / 256) ^ 28 * (4 - 645 / 256) ^ 18 *
    (5 * (1289 / 512) - 12) ^ 4 *
    (17 * (1289 / 512) ^ 2 - 102 * (1289 / 512) + 144) ^ 2 *
    (19 * (1289 / 512) ^ 2 - 108 * (1289 / 512) + 144) ^ 2

theorem lamA_pos : 0 < lamA := by unfold lamA; norm_num

theorem Ar_ge (x : ℝ) (h1 : 1289 / 512 ≤ x) (h2 : x ≤ 645 / 256) : lamA ≤ Ar x := by
  unfold lamA Ar
  have f1 : (1289 / 512 - 2 : ℝ) ^ 22 ≤ (x - 2) ^ 22 :=
    pow_le_pow_left₀ (by norm_num) (by linarith) _
  have f2 : (3 - 645 / 256 : ℝ) ^ 28 ≤ (x - 3) ^ 28 := by
    rw [show (x - 3) ^ 28 = (3 - x) ^ 28 by ring]
    exact pow_le_pow_left₀ (by norm_num) (by linarith) _
  have f3 : (4 - 645 / 256 : ℝ) ^ 18 ≤ (x - 4) ^ 18 := by
    rw [show (x - 4) ^ 18 = (4 - x) ^ 18 by ring]
    exact pow_le_pow_left₀ (by norm_num) (by linarith) _
  have f4 : (5 * (1289 / 512) - 12 : ℝ) ^ 4 ≤ (5 * x - 12) ^ 4 :=
    pow_le_pow_left₀ (by norm_num) (by linarith) _
  have f5 : (17 * (1289 / 512) ^ 2 - 102 * (1289 / 512) + 144 : ℝ) ^ 2 ≤
      (17 * x ^ 2 - 102 * x + 144) ^ 2 := by
    rw [show (17 * x ^ 2 - 102 * x + 144) ^ 2 = (-(17 * x ^ 2 - 102 * x + 144)) ^ 2 by ring,
      show (17 * (1289 / 512) ^ 2 - 102 * (1289 / 512) + 144 : ℝ) ^ 2 =
        (-(17 * (1289 / 512) ^ 2 - 102 * (1289 / 512) + 144)) ^ 2 by ring]
    apply pow_le_pow_left₀ (by norm_num)
    nlinarith
  have f6 : (19 * (1289 / 512) ^ 2 - 108 * (1289 / 512) + 144 : ℝ) ^ 2 ≤
      (19 * x ^ 2 - 108 * x + 144) ^ 2 := by
    rw [show (19 * x ^ 2 - 108 * x + 144) ^ 2 = (-(19 * x ^ 2 - 108 * x + 144)) ^ 2 by ring,
      show (19 * (1289 / 512) ^ 2 - 108 * (1289 / 512) + 144 : ℝ) ^ 2 =
        (-(19 * (1289 / 512) ^ 2 - 108 * (1289 / 512) + 144)) ^ 2 by ring]
    apply pow_le_pow_left₀ (by norm_num)
    nlinarith
  have g1 := mul_le_mul f1 f2 (by positivity) (by positivity)
  have g2 := mul_le_mul g1 f3 (by positivity) (by positivity)
  have g3 := mul_le_mul g2 f4 (by positivity) (by positivity)
  have g4 := mul_le_mul g3 f5 (by positivity) (by positivity)
  exact mul_le_mul g4 f6 (by positivity) (by positivity)

/-- `I_1 = ∫_2^3 f ≤ -(β - α) 4 (3 - β) λ^m / β^(40m+2)`. -/
theorem I1_le (m : ℕ) :
    ∫ x in (2 : ℝ)..3, fH m x ≤
      -((645 / 256 - 1289 / 512) * (4 * (3 - 645 / 256)) * lamA ^ m /
        (645 / 256) ^ (40 * m + 2)) := by
  have i1 := fH_int m 2 (1289 / 512) (by norm_num) (by norm_num)
  have i2 := fH_int m (1289 / 512) (645 / 256) (by norm_num) (by norm_num)
  have i3 := fH_int m (645 / 256) 3 (by norm_num) (by norm_num)
  rw [← intervalIntegral.integral_add_adjacent_intervals (i1.trans i2) i3,
    ← intervalIntegral.integral_add_adjacent_intervals i1 i2]
  have hneg : ∀ u : ℝ, 2 ≤ u → u ≤ 3 → fH m u ≤ 0 := fun u h1 h2 => by
    rw [fH_eq]
    have := Ar_nonneg u
    have : 0 < u := by linarith
    apply div_nonpos_of_nonpos_of_nonneg _ (by positivity)
    exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (by positivity)
  have p1 : ∫ x in (2 : ℝ)..1289 / 512, fH m x ≤ 0 := by
    have := intervalIntegral.integral_mono_on (by norm_num) i1 intervalIntegrable_const
      (fun u hu => hneg u hu.1 (by linarith [hu.2]))
    simpa using this
  have p3 : ∫ x in (645 / 256 : ℝ)..3, fH m x ≤ 0 := by
    have := intervalIntegral.integral_mono_on (by norm_num) i3 intervalIntegrable_const
      (fun u hu => hneg u (by linarith [hu.1]) hu.2)
    simpa using this
  set K := 4 * (3 - 645 / 256) * lamA ^ m / (645 / 256 : ℝ) ^ (40 * m + 2) with hK
  have p2 : ∫ x in (1289 / 512 : ℝ)..645 / 256, fH m x ≤ (645 / 256 - 1289 / 512) * -K := by
    have := intervalIntegral.integral_mono_on (by norm_num) i2
      (intervalIntegrable_const (c := -K)) (fun u hu => by
        rw [fH_eq]
        have hu1 := hu.1; have hu2 := hu.2
        have hu0 : 0 < u := by linarith
        have hA := Ar_ge u hu1 hu2
        have hl := lamA_pos
        have e1 : lamA ^ m ≤ Ar u ^ m := pow_le_pow_left₀ hl.le hA m
        have e2 : u ^ (40 * m + 2) ≤ (645 / 256 : ℝ) ^ (40 * m + 2) :=
          pow_le_pow_left₀ hu0.le hu2 _
        have e3 : (4 * (3 - 645 / 256) : ℝ) ≤ 4 * (3 - u) := by linarith
        show _ ≤ -K
        rw [hK, div_le_iff₀ (by positivity)]
        -- 4 (u - 3) A^m ≤ -(4 (3-β) λ^m / β^N) u^N
        have : 4 * (3 - 645 / 256) * lamA ^ m / (645 / 256 : ℝ) ^ (40 * m + 2) * u ^ (40 * m + 2)
            ≤ 4 * (3 - 645 / 256) * lamA ^ m := by
          rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
          exact mul_le_mul_of_nonneg_left e2 (by positivity)
        have : 4 * (3 - 645 / 256) * lamA ^ m ≤ 4 * (3 - u) * Ar u ^ m :=
          mul_le_mul e3 e1 (by positivity) (by linarith)
        nlinarith)
    simpa using this
  have : (645 / 256 - 1289 / 512 : ℝ) * -K =
      -((645 / 256 - 1289 / 512) * (4 * (3 - 645 / 256)) * lamA ^ m /
        (645 / 256) ^ (40 * m + 2)) := by rw [hK]; ring
  linarith

end

section

/-! ### The Pade dichotomy -/

theorem lcm_dvd (n k : ℕ) (h1 : 1 ≤ k) (h2 : k ≤ n) : k ∣ Nat.lcmUpto n :=
  Finset.dvd_lcm (s := Finset.Icc 1 n) (f := id) (Finset.mem_Icc.mpr ⟨h1, h2⟩)

theorem int_formula_H (m a b : ℕ) (ha : 0 < a) (hb : 0 < b) (ha12 : a ∣ 12) (hb12 : b ∣ 12) :
    ∃ R : ℤ, (Nat.lcmUpto (40 * m + 1) : ℝ) * ∫ x in (a : ℝ)..b, fH m x =
      Nat.lcmUpto (40 * m + 1) * (H m).coeff (40 * m + 1) * Real.log (b / a) + R :=
  integral_formula (H m) (40 * m + 1) (natDegree_H m) (fun j hj => H_dvd m j hj) a b ha hb
    ha12 hb12 _ (lcm_dvd _)

/-- The dichotomy: with `Λ = q ln 3 - p ln 2` and `p/q` in the window, either the integer
`N` is nonzero (`1 ≤ 2 d |h| |Λ|`), or it vanishes and `|h| |Λ| ≥ (2q/5) J`. -/
theorem core (m : ℕ) (p q : ℤ) (hw1 : 79 * q < 50 * p) (hw2 : 5 * p < 8 * q)
    (hsmall : (q : ℝ) * (Nat.lcmUpto (40 * m + 1)) * ((2256 / 10000 : ℝ) ^ 40) ^ m ≤ 1 / 2) :
    1 ≤ 2 * (Nat.lcmUpto (40 * m + 1)) * |((H m).coeff (40 * m + 1) : ℝ)| *
        |q * Real.log 3 - p * Real.log 2| ∨
      2 * q / 5 * ((645 / 256 - 1289 / 512) * (4 * (3 - 645 / 256)) * lamA ^ m /
          (645 / 256) ^ (40 * m + 2)) ≤
        |((H m).coeff (40 * m + 1) : ℝ)| * |q * Real.log 3 - p * Real.log 2| := by
  obtain ⟨R1, hR1⟩ := int_formula_H m 2 3 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  obtain ⟨R2, hR2⟩ := int_formula_H m 3 4 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  push_cast at hR1 hR2
  set d : ℝ := (Nat.lcmUpto (40 * m + 1) : ℝ) with hd
  set hc : ℝ := ((H m).coeff (40 * m + 1) : ℝ) with hhc
  set I1 := ∫ x in (2 : ℝ)..3, fH m x with hI1
  set I2 := ∫ x in (3 : ℝ)..4, fH m x with hI2
  set Kb := ((2256 / 10000 : ℝ) ^ 40) ^ m with hKb
  set J := (645 / 256 - 1289 / 512) * (4 * (3 - 645 / 256)) * lamA ^ m /
    (645 / 256 : ℝ) ^ (40 * m + 2) with hJ
  have hd0 : 0 < d := by rw [hd]; exact_mod_cast Nat.lcmUpto_pos _
  have hJ0 : 0 < J := by rw [hJ]; have := lamA_pos; positivity
  have hI1J : I1 ≤ -J := I1_le m
  have hI2 : 0 ≤ I2 := I2_nonneg m
  have hI1K : |I1| ≤ Kb := I_abs_le m 2 3 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hI2K : |I2| ≤ Kb := I_abs_le m 3 4 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  set u1 : ℤ := 2 * q - p with hu1
  set u2 : ℤ := q - p with hu2
  have hu1p : 2 * q < 5 * u1 := by omega
  have hu2n : u2 < 0 := by omega
  have hsum : (u1 : ℝ) + (-u2 : ℤ) = q := by push_cast [hu1, hu2]; ring
  set Λ := (q : ℝ) * Real.log 3 - p * Real.log 2 with hΛ
  have l32 : Real.log (3 / 2) = Real.log 3 - Real.log 2 := Real.log_div (by norm_num) (by norm_num)
  have l43 : Real.log (4 / 3) = 2 * Real.log 2 - Real.log 3 := by
    rw [Real.log_div (by norm_num) (by norm_num), show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]
    push_cast; ring
  set N : ℤ := u1 * R1 + u2 * R2 with hN
  have key : d * hc * Λ = d * (u1 * I1 + u2 * I2) - N := by
    have e1 : (u1 : ℝ) * Real.log (3 / 2) + u2 * Real.log (4 / 3) = Λ := by
      rw [l32, l43, hΛ, hu1, hu2]; push_cast; ring
    rw [← e1, hN]; push_cast
    linear_combination (-(u1 : ℝ)) * hR1 + (-(u2 : ℝ)) * hR2
  have hu1r : (0 : ℝ) < u1 := by exact_mod_cast (show (0 : ℤ) < u1 by omega)
  have hu2r : (u2 : ℝ) < 0 := by exact_mod_cast hu2n
  by_cases hN0 : N = 0
  · right
    rw [hN0, Int.cast_zero, sub_zero] at key
    have key' : hc * Λ = u1 * I1 + u2 * I2 := by
      have : d * (hc * Λ) = d * (u1 * I1 + u2 * I2) := by rw [← key]; ring
      exact mul_left_cancel₀ hd0.ne' this
    rw [← abs_mul, key']
    have h1 : (u1 : ℝ) * I1 ≤ -(u1 * J) := by nlinarith
    have h2 : (u2 : ℝ) * I2 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hu2r.le hI2
    have h3 : (2 * q / 5 : ℝ) ≤ u1 := by
      have : ((2 * q : ℤ) : ℝ) < ((5 * u1 : ℤ) : ℝ) := by exact_mod_cast hu1p
      push_cast at this; linarith
    have h1' : 0 < (u1 : ℝ) * J := mul_pos hu1r hJ0
    rw [abs_of_nonpos (by linarith)]
    have h4 : 2 * q / 5 * J ≤ (u1 : ℝ) * J := mul_le_mul_of_nonneg_right h3 hJ0.le
    linarith
  · left
    have hN1 : (1 : ℝ) ≤ |(N : ℝ)| := by
      rw [← Int.cast_abs]; exact_mod_cast Int.one_le_abs hN0
    have hb : |(u1 : ℝ) * I1 + u2 * I2| ≤ q * Kb := by
      calc |(u1 : ℝ) * I1 + u2 * I2| ≤ |(u1 : ℝ) * I1| + |(u2 : ℝ) * I2| := abs_add_le _ _
        _ = u1 * |I1| + (-u2 : ℤ) * |I2| := by
            rw [abs_mul, abs_mul, abs_of_pos hu1r, abs_of_neg hu2r]; push_cast; ring
        _ ≤ u1 * Kb + (-u2 : ℤ) * Kb := by
            have : (0 : ℝ) ≤ ((-u2 : ℤ) : ℝ) := by push_cast; linarith
            gcongr
        _ = q * Kb := by rw [← add_mul, hsum]
    have hdq : d * (q * Kb) ≤ 1 / 2 := by
      calc d * (q * Kb) = q * d * Kb := by ring
        _ ≤ 1 / 2 := hsmall
    have : |d * hc * Λ| ≥ 1 / 2 := by
      rw [key]
      have := abs_sub_abs_le_abs_sub (N : ℝ) (d * (u1 * I1 + u2 * I2))
      rw [abs_sub_comm] at this
      have h4 : |d * ((u1 : ℝ) * I1 + u2 * I2)| ≤ d * (q * Kb) := by
        rw [abs_mul, abs_of_pos hd0]; exact mul_le_mul_of_nonneg_left hb hd0.le
      linarith
    rw [abs_mul, abs_mul, abs_of_pos hd0] at this
    linarith

end

section

/-! ### The measure for denominators `q ≥ 10^43` -/

/-- The coefficient bound `Hc(m) = 4 (ρ + 3)/ρ * (At(ρ)/ρ^40)^m` at `ρ = 141/50`. -/
noncomputable def Hc (m : ℕ) : ℝ :=
  4 * (141 / 50 + 3) / (141 / 50) * (Atr (141 / 50) / (141 / 50) ^ 40) ^ m

/-- The lower bound `J(m) = J0 * jj^m` of `-I_1`. -/
noncomputable def Jm (m : ℕ) : ℝ :=
  (645 / 256 - 1289 / 512) * (4 * (3 - 645 / 256)) * lamA ^ m / (645 / 256) ^ (40 * m + 2)

theorem Atr_pos : 0 < Atr (141 / 50) := by unfold Atr; positivity

theorem Hc_pos (m : ℕ) : 0 < Hc m := by unfold Hc; have := Atr_pos; positivity

theorem Jm_pos (m : ℕ) : 0 < Jm m := by unfold Jm; have := lamA_pos; positivity

theorem Hc_form (r a : ℝ) (hr : 0 < r) (m : ℕ) :
    4 * (r + 3) * a ^ m / r ^ (40 * m + 1) = 4 * (r + 3) / r * (a / r ^ 40) ^ m := by
  rw [div_pow, pow_succ, pow_mul]
  have : 0 < (r ^ 40) ^ m := by positivity
  field_simp

theorem coeff_le_Hc (m : ℕ) : |((H m).coeff (40 * m + 1) : ℝ)| ≤ Hc m := by
  have h := coeff_H_bound m (141 / 50) (by norm_num)
  have hp : (0 : ℝ) < (141 / 50) ^ (40 * m + 1) := by positivity
  rw [← le_div_iff₀ hp] at h
  rw [Hc, ← Hc_form _ _ (by norm_num)]
  exact h

theorem E_le : (31 / 10 : ℝ) ^ 40 * (Atr (141 / 50) / (141 / 50) ^ 40) ≤ 7 * 10 ^ 69 := by
  unfold Atr; norm_num

theorem G_le : (31 / 10 : ℝ) ^ 40 * (2256 / 10000) ^ 40 ≤ 62 / 10 ^ 8 := by norm_num

theorem Fq_le : (Atr (141 / 50) / (141 / 50) ^ 40) / (lamA / (645 / 256) ^ 40) ≤ 14 * 10 ^ 75 := by
  unfold Atr lamA; norm_num

theorem c1_le :
    2 * (31 / 10) * (4 * (141 / 50 + 3) / (141 / 50)) * 0.6931471808 / 360 ≤ (1 / 10 : ℝ) := by
  norm_num

theorem c2_le : 4 * (141 / 50 + 3) / (141 / 50) * 0.6931471808 /
    (144 * ((645 / 256 - 1289 / 512) * (4 * (3 - 645 / 256)) / (645 / 256) ^ 2)) ≤ (68 : ℝ) := by
  norm_num

/-- `X(m) = 2 D^(40m+1) Hc(m) l2 / 360 ≤ (1/10) (7·10^69)^m`. -/
theorem X_le (m : ℕ) :
    2 * (31 / 10 : ℝ) ^ (40 * m + 1) * Hc m * 0.6931471808 / 360 ≤ 1 / 10 * (7 * 10 ^ 69) ^ m := by
  have e : 2 * (31 / 10 : ℝ) ^ (40 * m + 1) * Hc m * 0.6931471808 / 360 =
      (2 * (31 / 10) * (4 * (141 / 50 + 3) / (141 / 50)) * 0.6931471808 / 360) *
        ((31 / 10 : ℝ) ^ 40 * (Atr (141 / 50) / (141 / 50) ^ 40)) ^ m := by
    unfold Hc; rw [pow_succ, pow_mul, mul_pow]; ring
  rw [e]
  have h0 : 0 ≤ (31 / 10 : ℝ) ^ 40 * (Atr (141 / 50) / (141 / 50) ^ 40) := by
    have := Atr_pos; positivity
  exact mul_le_mul c1_le (pow_le_pow_left₀ h0 E_le m) (by positivity) (by norm_num)

/-- `Z(m) = Hc(m) l2 / (144 J(m)) ≤ 2 (14·10^75)^m`. -/
theorem Z_form (r a b l J0 : ℝ) (hr : 0 < r) (hb : 0 < b) (hl : 0 < l) (hJ : 0 < J0) (m : ℕ) :
    4 * (r + 3) / r * (a / r ^ 40) ^ m * 0.6931471808 /
      (144 * (J0 * l ^ m / b ^ (40 * m + 2))) =
    (4 * (r + 3) / r * 0.6931471808 / (144 * (J0 / b ^ 2))) *
      ((a / r ^ 40) / (l / b ^ 40)) ^ m := by
  simp only [div_pow, pow_add, pow_mul]
  have : 0 < (r ^ 40) ^ m := by positivity
  have : 0 < (b ^ 40) ^ m := by positivity
  have : 0 < l ^ m := by positivity
  field_simp

theorem Z_le (m : ℕ) : Hc m * 0.6931471808 / (144 * Jm m) ≤ 68 * (14 * 10 ^ 75) ^ m := by
  have e : Hc m * 0.6931471808 / (144 * Jm m) =
      (4 * (141 / 50 + 3) / (141 / 50) * 0.6931471808 /
        (144 * ((645 / 256 - 1289 / 512) * (4 * (3 - 645 / 256)) / (645 / 256) ^ 2))) *
      ((Atr (141 / 50) / (141 / 50) ^ 40) / (lamA / (645 / 256) ^ 40)) ^ m := by
    unfold Hc Jm
    rw [show (645 / 256 - 1289 / 512 : ℝ) * (4 * (3 - 645 / 256)) * lamA ^ m /
        (645 / 256) ^ (40 * m + 2) =
      (645 / 256 - 1289 / 512 : ℝ) * (4 * (3 - 645 / 256)) * lamA ^ m / (645 / 256) ^ (40 * m + 2)
      from rfl]
    rw [show (645 / 256 - 1289 / 512 : ℝ) * (4 * (3 - 645 / 256)) * lamA ^ m =
      ((645 / 256 - 1289 / 512 : ℝ) * (4 * (3 - 645 / 256))) * lamA ^ m by ring]
    exact Z_form _ _ _ _ _ (by norm_num) (by norm_num) lamA_pos (by norm_num) m
  rw [e]
  have h0 : 0 ≤ (Atr (141 / 50) / (141 / 50) ^ 40) / (lamA / (645 / 256) ^ 40) := by
    have := Atr_pos; have := lamA_pos; positivity
  exact mul_le_mul c2_le (pow_le_pow_left₀ h0 Fq_le m) (by positivity) (by norm_num)

/-- `Y(k) = 2 D^(40k+1) K^k ≤ 6.2 (62/10^8)^k`. -/
theorem Y_le (k : ℕ) :
    2 * (31 / 10 : ℝ) ^ (40 * k + 1) * ((2256 / 10000 : ℝ) ^ 40) ^ k ≤
      62 / 10 * (62 / 10 ^ 8) ^ k := by
  have e : 2 * (31 / 10 : ℝ) ^ (40 * k + 1) * ((2256 / 10000 : ℝ) ^ 40) ^ k =
      62 / 10 * ((31 / 10 : ℝ) ^ 40 * (2256 / 10000) ^ 40) ^ k := by
    rw [pow_succ, pow_mul, mul_pow]; ring
  rw [e]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) G_le k) (by norm_num)

theorem geom_nd (a b : ℝ) (t : ℕ) :
    (1 / 10 * a ^ (9 + t)) ^ 10 * (62 / 10 * b ^ (8 + t)) ^ 133 =
      ((1 / 10) ^ 10 * a ^ 90 * (62 / 10) ^ 133 * b ^ 1064) * (a ^ 10 * b ^ 133) ^ t := by ring

theorem geom_dg (a b : ℝ) (t : ℕ) :
    (68 * a ^ (9 + t)) ^ 10 * (62 / 10 * b ^ (8 + t)) ^ 143 =
      (68 ^ 10 * a ^ 90 * (62 / 10) ^ 143 * b ^ 1144) * (a ^ 10 * b ^ 143) ^ t := by ring

theorem nd_base_q :
    ((1 / 10 : ℚ) ^ 10 * (7 * 10 ^ 69) ^ 90 * (62 / 10) ^ 133 * (62 / 10 ^ 8) ^ 1064) ≤ 1 := by
  decide +kernel

theorem nd_base :
    ((1 / 10 : ℝ) ^ 10 * (7 * 10 ^ 69) ^ 90 * (62 / 10) ^ 133 * (62 / 10 ^ 8) ^ 1064) ≤ 1 := by
  have h := (Rat.cast_le (K := ℝ)).mpr nd_base_q
  push_cast at h
  exact h

theorem dg_base_q :
    ((68 : ℚ) ^ 10 * (14 * 10 ^ 75) ^ 90 * (62 / 10) ^ 143 * (62 / 10 ^ 8) ^ 1144) ≤ 1 := by
  decide +kernel

theorem dg_base :
    ((68 : ℝ) ^ 10 * (14 * 10 ^ 75) ^ 90 * (62 / 10) ^ 143 * (62 / 10 ^ 8) ^ 1144) ≤ 1 := by
  have h := (Rat.cast_le (K := ℝ)).mpr dg_base_q
  push_cast at h
  exact h

theorem nd_ratio : ((7 * 10 ^ 69 : ℝ) ^ 10 * (62 / 10 ^ 8) ^ 133) ≤ 1 := by norm_num

theorem dg_ratio : ((14 * 10 ^ 75 : ℝ) ^ 10 * (62 / 10 ^ 8) ^ 143) ≤ 1 := by norm_num

end

section

/-! ### Closing the large-denominator case -/

theorem lt_pow_of_tail (X Y q : ℝ) (N : ℕ) (hN : 0 < N) (hY : 0 < Y) (hqY : 1 < q * Y)
    (hXY : X ^ 10 * Y ^ N ≤ 1) : X ^ 10 < q ^ N := by
  have hYN : 0 < Y ^ N := pow_pos hY N
  have h2 : 1 < (q * Y) ^ N := one_lt_pow₀ hqY hN.ne'
  rw [mul_pow] at h2
  by_contra hc
  rw [not_lt] at hc
  have : q ^ N * Y ^ N ≤ X ^ 10 * Y ^ N := mul_le_mul_of_nonneg_right hc hYN.le
  linarith

theorem nd_close (m : ℕ) (hm : 8 ≤ m) (q : ℝ) (h8 : m = 8 → 10 ^ 43 ≤ q)
    (h9 : 9 ≤ m →
      1 < q * (2 * (31 / 10 : ℝ) ^ (40 * (m - 1) + 1) * ((2256 / 10000 : ℝ) ^ 40) ^ (m - 1))) :
    (2 * (31 / 10 : ℝ) ^ (40 * m + 1) * Hc m * 0.6931471808 / 360) ^ 10 < q ^ 133 := by
  have hX0 : 0 ≤ 2 * (31 / 10 : ℝ) ^ (40 * m + 1) * Hc m * 0.6931471808 / 360 := by
    have := Hc_pos m; positivity
  have hXle := pow_le_pow_left₀ hX0 (X_le m) 10
  rcases Nat.lt_or_ge m 9 with h | h
  · obtain rfl : m = 8 := by omega
    have hq8 := h8 rfl
    calc _ ≤ (1 / 10 * (7 * 10 ^ 69 : ℝ) ^ 8) ^ 10 := hXle
      _ < ((10 : ℝ) ^ 43) ^ 133 := by norm_num
      _ ≤ q ^ 133 := pow_le_pow_left₀ (by positivity) hq8 133
  · obtain ⟨t, rfl⟩ : ∃ t, m = 9 + t := ⟨m - 9, by omega⟩
    have hY := h9 h
    rw [show 9 + t - 1 = 8 + t by omega] at hY
    set Y := 2 * (31 / 10 : ℝ) ^ (40 * (8 + t) + 1) * ((2256 / 10000 : ℝ) ^ 40) ^ (8 + t)
    have hY0 : 0 < Y := by positivity
    refine lt_pow_of_tail _ Y q 133 (by norm_num) hY0 hY ?_
    have hYle := pow_le_pow_left₀ hY0.le (Y_le (8 + t)) 133
    calc _ ≤ (1 / 10 * (7 * 10 ^ 69 : ℝ) ^ (9 + t)) ^ 10 *
          (62 / 10 * (62 / 10 ^ 8) ^ (8 + t)) ^ 133 :=
          mul_le_mul hXle hYle (by positivity) (by positivity)
      _ = _ := geom_nd _ _ t
      _ ≤ 1 * 1 := by
          apply mul_le_mul nd_base (pow_le_one₀ (by positivity) nd_ratio) (by positivity)
            (by norm_num)
      _ = 1 := by norm_num

theorem dg_close (m : ℕ) (hm : 8 ≤ m) (q : ℝ) (h8 : m = 8 → 10 ^ 43 ≤ q)
    (h9 : 9 ≤ m →
      1 < q * (2 * (31 / 10 : ℝ) ^ (40 * (m - 1) + 1) * ((2256 / 10000 : ℝ) ^ 40) ^ (m - 1))) :
    (Hc m * 0.6931471808 / (144 * Jm m)) ^ 10 < q ^ 143 := by
  have hZ0 : 0 ≤ Hc m * 0.6931471808 / (144 * Jm m) := by
    have := Hc_pos m; have := Jm_pos m; positivity
  have hZle := pow_le_pow_left₀ hZ0 (Z_le m) 10
  rcases Nat.lt_or_ge m 9 with h | h
  · obtain rfl : m = 8 := by omega
    have hq8 := h8 rfl
    calc _ ≤ (68 * (14 * 10 ^ 75 : ℝ) ^ 8) ^ 10 := hZle
      _ < ((10 : ℝ) ^ 43) ^ 143 := by norm_num
      _ ≤ q ^ 143 := pow_le_pow_left₀ (by positivity) hq8 143
  · obtain ⟨t, rfl⟩ : ∃ t, m = 9 + t := ⟨m - 9, by omega⟩
    have hY := h9 h
    rw [show 9 + t - 1 = 8 + t by omega] at hY
    set Y := 2 * (31 / 10 : ℝ) ^ (40 * (8 + t) + 1) * ((2256 / 10000 : ℝ) ^ 40) ^ (8 + t)
    have hY0 : 0 < Y := by positivity
    refine lt_pow_of_tail _ Y q 143 (by norm_num) hY0 hY ?_
    have hYle := pow_le_pow_left₀ hY0.le (Y_le (8 + t)) 143
    calc _ ≤ (68 * (14 * 10 ^ 75 : ℝ) ^ (9 + t)) ^ 10 *
          (62 / 10 * (62 / 10 ^ 8) ^ (8 + t)) ^ 143 :=
          mul_le_mul hZle hYle (by positivity) (by positivity)
      _ = _ := geom_dg _ _ t
      _ ≤ 1 * 1 := by
          apply mul_le_mul dg_base (pow_le_one₀ (by positivity) dg_ratio) (by positivity)
            (by norm_num)
      _ = 1 := by norm_num

theorem qL3_sub (p q : ℤ) :
    (q : ℝ) * L3 - p = ((q : ℝ) * Real.log 3 - p * Real.log 2) / Real.log 2 := by
  have : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  rw [L3, Real.logb]; field_simp

/-- **The measure for `q ≥ 10^43` inside the window.** -/
theorem large_q (p q : ℤ) (hq : 10 ^ 43 ≤ q) (hw1 : 79 * q < 50 * p) (hw2 : 5 * p < 8 * q) :
    1 / (360 * (q : ℝ) ^ (143 / 10 : ℝ)) < |L3 - p / q| := by
  classical
  have hq1 : (1 : ℤ) ≤ q := le_trans (by norm_num) hq
  have hq0 : (0 : ℝ) < q := by exact_mod_cast (show (0 : ℤ) < q by omega)
  have hqR : (10 : ℝ) ^ 43 ≤ q := by exact_mod_cast hq
  set Kc := (2256 / 10000 : ℝ) ^ 40 with hKc
  have hr : (31 / 10 : ℝ) ^ 40 * Kc < 1 := lt_of_le_of_lt G_le (by norm_num)
  have hex : ∃ m, 8 ≤ m ∧ (q : ℝ) * (31 / 10) ^ (40 * m + 1) * Kc ^ m ≤ 1 / 2 := by
    obtain ⟨k, hk⟩ :=
      exists_pow_lt_of_lt_one (show (0 : ℝ) < 1 / (2 * q * (31 / 10)) by positivity) hr
    refine ⟨max k 8, le_max_right _ _, ?_⟩
    have e : (q : ℝ) * (31 / 10) ^ (40 * max k 8 + 1) * Kc ^ max k 8 =
        q * (31 / 10) * ((31 / 10) ^ 40 * Kc) ^ max k 8 := by
      rw [pow_succ, pow_mul, mul_pow]; ring
    rw [e]
    have h1 : ((31 / 10 : ℝ) ^ 40 * Kc) ^ max k 8 ≤ ((31 / 10) ^ 40 * Kc) ^ k :=
      pow_le_pow_of_le_one (by positivity) hr.le (le_max_left _ _)
    calc (q : ℝ) * (31 / 10) * ((31 / 10) ^ 40 * Kc) ^ max k 8
        ≤ (q : ℝ) * (31 / 10) * ((31 / 10) ^ 40 * Kc) ^ k :=
          mul_le_mul_of_nonneg_left h1 (by positivity)
      _ ≤ (q : ℝ) * (31 / 10) * (1 / (2 * (q : ℝ) * (31 / 10))) :=
          mul_le_mul_of_nonneg_left hk.le (by positivity)
      _ = 1 / 2 := by field_simp
  set m := Nat.find hex with hmdef
  obtain ⟨hm8, hmsmall⟩ := Nat.find_spec hex
  have hd : (Nat.lcmUpto (40 * m + 1) : ℝ) ≤ (31 / 10) ^ (40 * m + 1) := by
    have h' : (Nat.lcmUpto (40 * m + 1) : ℝ) * 10 ^ (40 * m + 1) ≤ 31 ^ (40 * m + 1) := by
      exact_mod_cast lcmUpto_bound (40 * m + 1)
    rw [div_pow, le_div_iff₀ (by positivity)]; exact h'
  have hsmall : (q : ℝ) * Nat.lcmUpto (40 * m + 1) * Kc ^ m ≤ 1 / 2 :=
    le_trans (by gcongr) hmsmall
  have h8 : m = 8 → (10 : ℝ) ^ 43 ≤ q := fun _ => hqR
  have h9 : 9 ≤ m → 1 < (q : ℝ) * (2 * (31 / 10 : ℝ) ^ (40 * (m - 1) + 1) * Kc ^ (m - 1)) := by
    intro h9
    have hmin := Nat.find_min hex (show m - 1 < m by omega)
    rw [not_and, not_le] at hmin
    have := hmin (by omega)
    nlinarith
  have hl2 : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have hl2p : 0 < Real.log 2 := Real.log_pos (by norm_num)
  set Λ := (q : ℝ) * Real.log 3 - p * Real.log 2 with hΛ
  have hrel : |(q : ℝ) * L3 - p| = |Λ| / Real.log 2 := by
    rw [qL3_sub, abs_div, abs_of_pos hl2p]
  have hHc := coeff_le_Hc m
  have hHc0 := Hc_pos m
  rcases core m p q hw1 hw2 hsmall with hnd | hdg
  · set hc := |((H m).coeff (40 * m + 1) : ℝ)|
    have hD0 : (0 : ℝ) < (31 / 10) ^ (40 * m + 1) := by positivity
    have hΛ1 : 1 ≤ 2 * (31 / 10) ^ (40 * m + 1) * Hc m * |Λ| := by
      calc (1 : ℝ) ≤ _ := hnd
        _ ≤ 2 * (31 / 10) ^ (40 * m + 1) * Hc m * |Λ| := by
            have : (0 : ℝ) ≤ hc := abs_nonneg _
            gcongr
    set X := 2 * (31 / 10 : ℝ) ^ (40 * m + 1) * Hc m * 0.6931471808 / 360 with hX
    have hX0 : 0 < X := by positivity
    refine eim_of_delta L3 p q hq1 (1 / (360 * X)) (by positivity) ?_ ?_
    · rw [hrel, le_div_iff₀ hl2p]
      have : 1 / (360 * X) * Real.log 2 ≤ 1 / (360 * X) * 0.6931471808 :=
        mul_le_mul_of_nonneg_left hl2.le (by positivity)
      have e : 1 / (360 * X) * 0.6931471808 = 1 / (2 * (31 / 10) ^ (40 * m + 1) * Hc m) := by
        rw [hX]; field_simp
      rw [e] at this
      have : 1 / (2 * (31 / 10) ^ (40 * m + 1) * Hc m) ≤ |Λ| := by
        rw [div_le_iff₀ (by positivity)]; linarith
      linarith
    · have hlt := nd_close m hm8 q h8 h9
      rw [← hX] at hlt
      rw [show 360 * (1 / (360 * X)) = 1 / X by field_simp, div_pow, one_pow, one_div,
        ← div_eq_inv_mul, one_lt_div (by positivity)]
      exact hlt
  · set hc := |((H m).coeff (40 * m + 1) : ℝ)|
    have hJ0 := Jm_pos m
    have hΛ1 : 2 * q / 5 * Jm m ≤ Hc m * |Λ| := by
      calc (2 * q / 5 * Jm m : ℝ) ≤ hc * |Λ| := hdg
        _ ≤ Hc m * |Λ| := mul_le_mul_of_nonneg_right hHc (abs_nonneg _)
    set Z := Hc m * 0.6931471808 / (144 * Jm m) with hZ
    have hZ0 : 0 < Z := by positivity
    refine eim_of_delta L3 p q hq1 (q / (360 * Z)) (by positivity) ?_ ?_
    · rw [hrel, le_div_iff₀ hl2p]
      have : q / (360 * Z) * Real.log 2 ≤ q / (360 * Z) * 0.6931471808 :=
        mul_le_mul_of_nonneg_left hl2.le (by positivity)
      have e : (q : ℝ) / (360 * Z) * 0.6931471808 = 2 * q / 5 * Jm m / Hc m := by
        rw [hZ]; field_simp; ring
      rw [e] at this
      have : 2 * q / 5 * Jm m / Hc m ≤ |Λ| := by
        rw [div_le_iff₀ hHc0]; linarith
      linarith
    · have hlt := dg_close m hm8 q h8 h9
      rw [← hZ] at hlt
      rw [show 360 * ((q : ℝ) / (360 * Z)) = q / Z by field_simp, div_pow,
        div_mul_eq_mul_div, ← pow_add, one_lt_div (by positivity)]
      exact hlt

end

section

/-! ### The window, the two cases, and the measure -/

theorem window_rat : (1 / 205 : ℚ) < thLo - 79 / 50 ∧ (1 / 205 : ℚ) < 8 / 5 - thHi := by
  decide +kernel

theorem window_holds : window := by
  obtain ⟨t1, t2⟩ := theta_bounds
  obtain ⟨r1, r2⟩ := window_rat
  have r1' := (Rat.cast_lt (K := ℝ)).mpr r1
  have r2' := (Rat.cast_lt (K := ℝ)).mpr r2
  push_cast at r1' r2'
  unfold window L3
  constructor <;> linarith

theorem rpow_143_ge_one (q : ℤ) (hq : 1 ≤ q) : (1 : ℝ) ≤ (q : ℝ) ^ (143 / 10 : ℝ) :=
  Real.one_le_rpow (by exact_mod_cast hq) (by norm_num)

theorem caseA_holds : caseA := by
  intro p q hq hw
  obtain ⟨w1, w2⟩ := window_holds
  refine ⟨?_, ?_⟩
  · rw [not_and_or, not_lt, not_lt] at hw
    rcases hw with h | h
    · rw [abs_of_pos (by linarith)]; linarith
    · rw [abs_of_neg (by linarith)]; linarith
  · have := rpow_143_ge_one q hq
    rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
    linarith

theorem caseAScope_holds : caseAScope := by
  intro p q hq h hw
  have hq0 : (0 : ℝ) < q := by exact_mod_cast (show (0 : ℤ) < q by omega)
  rcases h with h | h
  · have : (p : ℝ) / q ≤ 0 := div_nonpos_of_nonpos_of_nonneg (by exact_mod_cast h) hq0.le
    linarith [hw.1]
  · subst h
    simp only [Int.cast_one, div_one] at hw
    rcases le_or_gt p 1 with h1 | h1
    · have : (p : ℝ) ≤ 1 := by exact_mod_cast h1
      linarith [hw.1]
    · have : (2 : ℝ) ≤ p := by exact_mod_cast h1
      linarith [hw.2]

theorem window_int (p q : ℤ) (hq : 1 ≤ q) (h1 : (79 / 50 : ℝ) < (p : ℝ) / q)
    (h2 : (p : ℝ) / q < 8 / 5) : 79 * q < 50 * p ∧ 5 * p < 8 * q := by
  have hq0 : (0 : ℝ) < q := by exact_mod_cast (show (0 : ℤ) < q by omega)
  rw [lt_div_iff₀ hq0] at h1
  rw [div_lt_iff₀ hq0] at h2
  constructor
  · have : ((79 * q : ℤ) : ℝ) < ((50 * p : ℤ) : ℝ) := by push_cast; linarith
    exact_mod_cast this
  · have : ((5 * p : ℤ) : ℝ) < ((8 * q : ℤ) : ℝ) := by push_cast; linarith
    exact_mod_cast this

theorem caseB_holds : caseB := by
  intro p q hq h1 h2
  obtain ⟨w1, _⟩ := window_int p q hq h1 h2
  have hp : q < p := by omega
  refine ⟨?_, by omega⟩
  rw [abs_neg, abs_of_pos (by omega : (0 : ℤ) < p), abs_of_pos (by omega : (0 : ℤ) < q)]
  exact max_eq_left hp.le

theorem cfList_head : cfList = (1, 1) :: cfList.tail := rfl

theorem cfList_last : (10 : ℤ) ^ 43 < lastQ (1, 1) cfList.tail := by decide +kernel

/-- **The measure `EIM(14.3, 360, 1)`.** -/
theorem measure_holds : measure := by
  intro p q hq
  by_cases hs : q < 10 ^ 43
  · have hc : chainOK ((1, 1) :: cfList.tail) = true := by rw [← cfList_head]; exact cfList_ok
    exact chain_spec cfList.tail (1, 1) hc p q hq (lt_trans hs cfList_last)
  · rw [not_lt] at hs
    by_cases hw : (79 / 50 : ℝ) < (p : ℝ) / q ∧ (p : ℝ) / q < 8 / 5
    · obtain ⟨w1, w2⟩ := window_int p q hq hw.1 hw.2
      exact large_q p q hs w1 w2
    · obtain ⟨h1, h2⟩ := caseA_holds p q hq hw
      linarith

theorem kappa_holds : kappaBracket := by
  refine ⟨6931471808 / 10 ^ 10, ?_, by norm_num⟩
  have := Real.log_two_lt_d9
  push_cast; norm_num at this ⊢; linarith

/-! ### The CF-denominator control -/

theorem contsAux_int (v : ℝ) : ∀ n, ∃ a b : ℤ,
    (GenContFract.of v).contsAux n = ⟨(a : ℝ), (b : ℝ)⟩
  | 0 => ⟨1, 0, by simp [GenContFract.contsAux]⟩
  | 1 => ⟨⌊v⌋, 1, by rw [GenContFract.first_contAux_eq_h_one, GenContFract.of_h_eq_floor]; simp⟩
  | n + 2 => by
    obtain ⟨a0, b0, h0⟩ := contsAux_int v n
    obtain ⟨a1, b1, h1⟩ := contsAux_int v (n + 1)
    rcases hs : (GenContFract.of v).s.get? n with _ | gp
    · rw [GenContFract.contsAux_stable_step_of_terminated
        (GenContFract.terminatedAt_iff_s_none.mpr hs)]
      exact ⟨a1, b1, h1⟩
    · obtain ⟨ha, z, hz⟩ := GenContFract.of_partNum_eq_one_and_exists_int_partDen_eq hs
      rw [GenContFract.contsAux_recurrence hs h0 h1, ha, hz]
      exact ⟨z * a1 + a0, z * b1 + b0, by push_cast; ring_nf⟩

theorem one_le_dens (v : ℝ) : ∀ k, 1 ≤ (GenContFract.of v).dens k
  | 0 => by rw [GenContFract.zeroth_den_eq_one]
  | k + 1 => (one_le_dens v k).trans GenContFract.of_den_mono

theorem L3_irrational (r : ℚ) : L3 ≠ r := by
  intro h
  have hd : (1 : ℤ) ≤ (r.den : ℤ) := by exact_mod_cast r.pos
  have := measure_holds r.num r.den hd
  rw [h, show ((r.num : ℝ) / ((r.den : ℤ) : ℝ)) = (r : ℝ) by
    push_cast; exact (Rat.cast_def r).symm, sub_self, abs_zero] at this
  have : 0 < 1 / (360 * ((r.den : ℤ) : ℝ) ^ (143 / 10 : ℝ)) := by
    have := rpow_143_ge_one _ hd; positivity
  linarith

theorem cfControl_holds : cfControl := by
  intro k
  have hnt : ¬(GenContFract.of L3).TerminatedAt k := by
    intro ht
    obtain ⟨r, hr⟩ := (GenContFract.terminates_iff_rat L3).mp ⟨k, ht⟩
    exact L3_irrational r hr
  have hb := GenContFract.abs_sub_convs_le hnt
  obtain ⟨a, b, hab⟩ := contsAux_int L3 (k + 1)
  have hnum : (GenContFract.of L3).nums k = a := by
    rw [GenContFract.num_eq_conts_a, GenContFract.nth_cont_eq_succ_nth_contAux, hab]
  have hden : (GenContFract.of L3).dens k = b := by
    rw [GenContFract.den_eq_conts_b, GenContFract.nth_cont_eq_succ_nth_contAux, hab]
  have hb1 : (1 : ℝ) ≤ b := hden ▸ one_le_dens L3 k
  have hbz : (1 : ℤ) ≤ b := by exact_mod_cast hb1
  have hm := measure_holds a b hbz
  rw [GenContFract.conv_eq_num_div_den, hnum, hden] at hb
  set q' := (GenContFract.of L3).dens (k + 1)
  have hq' : 0 < q' := lt_of_lt_of_le one_pos (one_le_dens L3 (k + 1))
  have hb0 : (0 : ℝ) < b := by linarith
  have hlt : 1 / (360 * (b : ℝ) ^ (143 / 10 : ℝ)) < 1 / ((b : ℝ) * q') := lt_of_lt_of_le hm hb
  rw [div_lt_div_iff₀ (by positivity) (by positivity), one_mul, one_mul] at hlt
  rw [hden]
  rw [rpow_143 _ hb0] at hlt
  rw [show ((133 : ℕ) : ℝ) / 10 = (133 / 10 : ℝ) by norm_num] at hlt
  have : (b : ℝ) * q' < (b : ℝ) * (360 * (b : ℝ) ^ (133 / 10 : ℝ)) := by linarith
  exact lt_of_mul_lt_mul_left this hb0.le

/-! ### The consumption arithmetic -/

theorem consumption_eq :
    100 * consumptionRHS (10 ^ 6) (10 ^ 6) =
      Real.logb 2 ((10 ^ 7980 * 360 ^ 100 * 1000002 ^ 100 * 2 ^ 53 : ℕ) : ℝ) := by
  unfold consumptionRHS
  simp only [Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat]
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
    Real.logb_mul (by positivity) (by positivity), show (10 : ℝ) ^ 6 + 2 = 1000002 by norm_num]
  simp only [Real.logb_pow, Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2)]
  push_cast
  ring

theorem consumption_holds : consumption := by
  have e := consumption_eq
  have h1 : (2 : ℕ) ^ 29403 < 10 ^ 7980 * 360 ^ 100 * 1000002 ^ 100 * 2 ^ 53 := by decide +kernel
  have h2 : 10 ^ 7980 * 360 ^ 100 * 1000002 ^ 100 * 2 ^ 53 < (2 : ℕ) ^ 29405 := by decide +kernel
  have l1 : (29403 : ℝ) < 100 * consumptionRHS (10 ^ 6) (10 ^ 6) := by
    rw [e, Real.lt_logb_iff_rpow_lt (by norm_num) (by positivity),
      show (29403 : ℝ) = ((29403 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
    exact_mod_cast h1
  have l2 : 100 * consumptionRHS (10 ^ 6) (10 ^ 6) < 29405 := by
    rw [e, Real.logb_lt_iff_lt_rpow (by norm_num) (by positivity),
      show (29405 : ℝ) = ((29405 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
    exact_mod_cast h2
  clear e h1 h2
  have g1 : (29403 / 100 : ℝ) < consumptionRHS (10 ^ 6) (10 ^ 6) := by
    generalize consumptionRHS (10 ^ 6) (10 ^ 6) = C at l1 ⊢; linarith
  have g2 : consumptionRHS (10 ^ 6) (10 ^ 6) < 29405 / 100 := by
    generalize consumptionRHS (10 ^ 6) (10 ^ 6) = C at l2 ⊢; linarith
  refine ⟨g1, g2, fun X hX => ?_⟩
  have hX0 : (0 : ℝ) < X := lt_of_lt_of_le (by positivity) hX
  have : (295 : ℝ) ≤ Real.logb 2 X := by
    rw [Real.le_logb_iff_rpow_le (by norm_num) hX0,
      show (295 : ℝ) = ((295 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
    exact hX
  have g3 : consumptionRHS (10 ^ 6) (10 ^ 6) < Real.logb 2 X := by
    generalize consumptionRHS (10 ^ 6) (10 ^ 6) = C at g2 ⊢; linarith
  exact g3

/-- **The claim.** -/
theorem claim : statement :=
  ⟨measure_holds, window_holds, caseA_holds, caseAScope_holds, caseB_holds, kappa_holds,
    cfControl_holds, consumption_holds⟩

end

end Collatz.L328
