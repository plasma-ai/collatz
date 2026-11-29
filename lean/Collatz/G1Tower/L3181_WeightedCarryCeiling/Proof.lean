/-
Collatz/G1Tower/L3181_WeightedCarryCeiling/Proof.lean -- proof of claim
L3181.

Wiki claim: wiki/theory/g1_tower/L3181_weighted_carry_ceiling (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit calculus: `odd_infinite` (a positive orbit has infinitely many
  odd steps, so `oddTime` is the `Nat.nth` enumeration) and
  `stepTime_eq` (`t_j = j + E_j` is the `j`-th odd time) identify the
  card's times; with `u_t = 2^t y_t` the two step rules are
  `u_succ_odd` and `u_succ_even`.
* Telescoping: `u_between` sums the even run between consecutive odd
  steps, giving `A_zero` and `A_succ` for `A_j = 2^(t_j) y_(t_j)`, hence
  `A_j = 3^j (Y + f_(<=j)(2/3))` cleared of denominators (`A_eq`) and the
  domination `3 A_j <= A_(j+1)` from `c_j >= 0` (`three_A_le`,
  `pow_three_A_le`).
* Convolution: `trunc_sum` and `lam_eq` expand `B = [Pf]_(<=n)` and give
  the integer `Lambda = sum_i p_i 2^i A_(n-i)`; `Lint_bound` and
  `Lint_le` bound it by `D A_n / 3^n`.
* Product bound: `u_prod` writes `u_t` as `3^k Y` times the product of
  `1 + 1/y_s` over the even steps; for distinct states `prod_bound`
  bounds the product by `(m+2)/2`, giving `A_le`, and `two_pow_le_A`
  gives `2^(t_n+1) <= A_n`.
* Valuation and ceiling: `lam_val` turns a finite valuation of the
  nonzero integer `Lambda` into `2^v <= |Lambda|`; `ceil_bound`
  (with `pow4_le`) gives `t_n + 1 <= K (n+1)` from the second bound, and
  `margin_le` bounds the margin `nu - log_2 D - log_2 (n+1)` by a
  constant, which rules out the cofinal sequence in `claim`.
-/
import Collatz.G1Tower.L3181_WeightedCarryCeiling.Statement

namespace Collatz.L3181

open Polynomial

theorem orbit_succ (x₀ t : ℕ) : orbit x₀ (t + 1) = collatzT (orbit x₀ t) := by
  simp only [orbit, Function.iterate_succ_apply']

theorem orbit_pos {x₀ : ℕ} (hx : 0 < x₀) (t : ℕ) : 0 < orbit x₀ t := by
  induction t with
  | zero => simpa [orbit] using hx
  | succ t ih =>
    rw [orbit_succ]
    unfold collatzT
    split_ifs <;> omega

theorem y_ge_two {x₀ : ℕ} (hx : 0 < x₀) (t : ℕ) : 2 ≤ y x₀ t := by
  have := orbit_pos hx t
  unfold y; omega

theorem odd_exists {x₀ : ℕ} (hx : 0 < x₀) (t : ℕ) : ∃ s, t ≤ s ∧ Odd (orbit x₀ s) := by
  have key : ∀ m, ∀ t, orbit x₀ t = m → ∃ s, t ≤ s ∧ Odd (orbit x₀ s) := by
    intro m
    induction m using Nat.strong_induction_on with
    | _ m ih =>
      intro t ht
      by_cases hodd : Odd (orbit x₀ t)
      · exact ⟨t, le_rfl, hodd⟩
      · have hev : orbit x₀ t % 2 = 0 := by
          rcases Nat.even_or_odd (orbit x₀ t) with h | h
          · exact Nat.even_iff.mp h
          · exact absurd h hodd
        have hpos := orbit_pos hx t
        have h1 : orbit x₀ (t + 1) = orbit x₀ t / 2 := by
          rw [orbit_succ]; simp [collatzT, hev]
        obtain ⟨s, hs, hs'⟩ := ih (orbit x₀ (t + 1)) (by omega) (t + 1) rfl
        exact ⟨s, by omega, hs'⟩
  exact key _ t rfl

theorem odd_infinite {x₀ : ℕ} (hx : 0 < x₀) :
    {t | Odd (orbit x₀ t)}.Infinite := by
  apply Set.infinite_of_forall_exists_gt
  intro a
  obtain ⟨s, hs, hs'⟩ := odd_exists hx (a + 1)
  exact ⟨s, hs', by omega⟩

theorem oddTime_mem {x₀ : ℕ} (hx : 0 < x₀) (j : ℕ) : Odd (orbit x₀ (oddTime x₀ j)) :=
  Nat.nth_mem_of_infinite (odd_infinite hx) j

theorem oddTime_strictMono {x₀ : ℕ} (hx : 0 < x₀) : StrictMono (oddTime x₀) :=
  Nat.nth_strictMono (odd_infinite hx)

theorem count_oddTime {x₀ : ℕ} (hx : 0 < x₀) (j : ℕ) :
    Nat.count (fun t => Odd (orbit x₀ t)) (oddTime x₀ j) = j :=
  Nat.count_nth_of_infinite (odd_infinite hx) j

/-- Every odd time below `oddTime j` is an earlier odd time. -/
theorem odd_lt_oddTime {x₀ : ℕ} (hx : 0 < x₀) {j s : ℕ} (hs : s < oddTime x₀ j)
    (ho : Odd (orbit x₀ s)) : ∃ c, c < j ∧ s = oddTime x₀ c := by
  refine ⟨Nat.count (fun t => Odd (orbit x₀ t)) s, ?_, (Nat.nth_count (p := fun t => Odd (orbit x₀ t)) ho).symm⟩
  have h : oddTime x₀ (Nat.count (fun t => Odd (orbit x₀ t)) s) < oddTime x₀ j := by
    rw [oddTime, Nat.nth_count (p := fun t => Odd (orbit x₀ t)) ho]; exact hs
  exact (oddTime_strictMono hx).lt_iff_lt.mp h

theorem stepTime_eq {x₀ : ℕ} (hx : 0 < x₀) (j : ℕ) : stepTime x₀ j = oddTime x₀ j := by
  unfold stepTime evenCount
  have h1 := count_oddTime hx j
  rw [Nat.count_eq_card_filter_range] at h1
  have h2 := Finset.card_filter_add_card_filter_not (s := Finset.range (oddTime x₀ j))
    (fun t => Odd (orbit x₀ t))
  have h3 : (Finset.range (oddTime x₀ j)).filter (fun t => Even (orbit x₀ t)) =
      (Finset.range (oddTime x₀ j)).filter (fun t => ¬ Odd (orbit x₀ t)) := by
    apply Finset.filter_congr
    intro t _
    exact (Nat.not_odd_iff_even).symm
  rw [h3]
  simp only [Finset.card_range] at h2
  omega

/-- `u_t = 2^t y_t`. -/
def u (x₀ t : ℕ) : ℕ := 2 ^ t * y x₀ t

theorem u_succ_odd {x₀ t : ℕ} (h : Odd (orbit x₀ t)) : u x₀ (t + 1) = 3 * u x₀ t := by
  obtain ⟨m, hm⟩ := h
  have h1 : orbit x₀ (t + 1) = 3 * m + 2 := by
    rw [orbit_succ, hm]; unfold collatzT
    have : (2 * m + 1) % 2 = 1 := by omega
    split_ifs with h <;> omega
  unfold u y
  rw [h1, hm, pow_succ]; ring

theorem u_succ_even {x₀ t : ℕ} (h : Even (orbit x₀ t)) :
    u x₀ (t + 1) = u x₀ t + 2 ^ t := by
  obtain ⟨m, hm⟩ := h
  have h1 : orbit x₀ (t + 1) = m := by
    rw [orbit_succ, hm]; unfold collatzT
    split_ifs with h <;> omega
  unfold u y
  rw [h1, hm, pow_succ]; ring

theorem u_between {x₀ : ℕ} (a : ℕ) : ∀ d : ℕ, (∀ s, a ≤ s → s < a + d → Even (orbit x₀ s)) →
    u x₀ (a + d) + 2 ^ a = u x₀ a + 2 ^ (a + d) := by
  intro d
  induction d with
  | zero => intro _; simp
  | succ d ih =>
    intro h
    have h1 := ih (fun s hs hs' => h s hs (by omega))
    rw [← add_assoc, u_succ_even (h (a + d) (by omega) (by omega))]
    rw [pow_succ]; omega

/-- `A_j = 2^(t_j) y_(t_j)`. -/
noncomputable def A (x₀ j : ℕ) : ℕ := u x₀ (oddTime x₀ j)

theorem even_of_not_odd {x₀ : ℕ} {s : ℕ} (h : ¬ Odd (orbit x₀ s)) : Even (orbit x₀ s) :=
  Nat.not_odd_iff_even.mp h

theorem A_zero {x₀ : ℕ} (hx : 0 < x₀) : (A x₀ 0 : ℤ) = (x₀ : ℤ) + 1 + carry x₀ 0 := by
  have h := u_between (x₀ := x₀) 0 (oddTime x₀ 0) (by
    intro s _ hs
    apply even_of_not_odd
    intro ho
    obtain ⟨c, hc, _⟩ := odd_lt_oddTime hx (j := 0) (by omega) ho
    omega)
  have hst : oddTime x₀ 0 = evenCount x₀ 0 := by
    have := stepTime_eq hx 0
    unfold stepTime at this
    omega
  have hu0 : u x₀ 0 = x₀ + 1 := by simp [u, y, orbit]
  rw [zero_add, hu0, hst] at h
  unfold A
  rw [hst]
  unfold carry
  have h' : ((u x₀ (evenCount x₀ 0) : ℕ) : ℤ) + 1 = (x₀ : ℤ) + 1 + 2 ^ evenCount x₀ 0 := by
    simpa using congrArg (fun n : ℕ => (n : ℤ)) h
  simp only [↓reduceIte]
  linarith

theorem A_succ {x₀ : ℕ} (hx : 0 < x₀) (j : ℕ) :
    (A x₀ (j + 1) : ℤ) = 3 * A x₀ j + 2 ^ (j + 1) * carry x₀ (j + 1) := by
  have hlt : oddTime x₀ j < oddTime x₀ (j + 1) := oddTime_strictMono hx (by omega)
  have h := u_between (x₀ := x₀) (oddTime x₀ j + 1)
    (oddTime x₀ (j + 1) - (oddTime x₀ j + 1)) (by
      intro s hs hs'
      apply even_of_not_odd
      intro ho
      obtain ⟨c, hc, hc'⟩ := odd_lt_oddTime hx (j := j + 1) (by omega) ho
      have : c ≤ j := by omega
      have := (oddTime_strictMono hx).monotone this
      omega)
  have e : oddTime x₀ j + 1 + (oddTime x₀ (j + 1) - (oddTime x₀ j + 1)) =
      oddTime x₀ (j + 1) := by omega
  rw [e, u_succ_odd (oddTime_mem hx j)] at h
  have s0 := stepTime_eq hx j
  have s1 := stepTime_eq hx (j + 1)
  unfold stepTime at s0 s1
  have h' : ((u x₀ (oddTime x₀ (j + 1)) : ℕ) : ℤ) + 2 ^ (oddTime x₀ j + 1) =
      3 * (u x₀ (oddTime x₀ j) : ℤ) + 2 ^ (oddTime x₀ (j + 1)) := by
    exact_mod_cast h
  unfold A carry
  simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte, Nat.add_sub_cancel]
  have p1 : (2 : ℤ) ^ (oddTime x₀ (j + 1)) = 2 ^ (j + 1) * 2 ^ evenCount x₀ (j + 1) := by
    rw [← s1, pow_add]
  have p0 : (2 : ℤ) ^ (oddTime x₀ j + 1) = 2 ^ (j + 1) * 2 ^ evenCount x₀ j := by
    rw [← s0, ← pow_add]; ring_nf
  rw [p1, p0] at h'
  linarith

theorem evenCount_mono {x₀ : ℕ} (hx : 0 < x₀) : Monotone (evenCount x₀) := by
  apply monotone_nat_of_le_succ
  intro j
  have h0 := stepTime_eq hx j
  have h1 := stepTime_eq hx (j + 1)
  have := oddTime_strictMono hx (show j < j + 1 by omega)
  unfold stepTime at h0 h1
  omega

theorem carry_nonneg {x₀ : ℕ} (hx : 0 < x₀) (j : ℕ) : 0 ≤ carry x₀ j := by
  unfold carry
  split_ifs with h
  · have : (1 : ℤ) ≤ 2 ^ evenCount x₀ j := one_le_pow₀ (by norm_num)
    linarith
  · have : (2 : ℤ) ^ evenCount x₀ (j - 1) ≤ 2 ^ evenCount x₀ j :=
      pow_le_pow_right₀ (by norm_num) (evenCount_mono hx (by omega))
    linarith

theorem three_A_le {x₀ : ℕ} (hx : 0 < x₀) (j : ℕ) : 3 * A x₀ j ≤ A x₀ (j + 1) := by
  have h := A_succ hx j
  have h1 : (0 : ℤ) ≤ 2 ^ (j + 1) * carry x₀ (j + 1) :=
    mul_nonneg (by positivity) (carry_nonneg hx _)
  have : (3 * A x₀ j : ℤ) ≤ A x₀ (j + 1) := by linarith
  exact_mod_cast this

theorem pow_three_A_le {x₀ : ℕ} (hx : 0 < x₀) (n : ℕ) :
    ∀ i, i ≤ n → 3 ^ i * A x₀ (n - i) ≤ A x₀ n := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    have h1 := ih (by omega)
    have h2 := three_A_le hx (n - (i + 1))
    have e : n - (i + 1) + 1 = n - i := by omega
    rw [e] at h2
    calc 3 ^ (i + 1) * A x₀ (n - (i + 1)) = 3 ^ i * (3 * A x₀ (n - (i + 1))) := by ring
      _ ≤ 3 ^ i * A x₀ (n - i) := Nat.mul_le_mul_left _ h2
      _ ≤ A x₀ n := h1

/-- `F_k = ∑_(j ≤ k) 3^(k-j) 2^j c_j`. -/
noncomputable def F (x₀ k : ℕ) : ℤ := ∑ j ∈ Finset.range (k + 1), 3 ^ (k - j) * 2 ^ j * carry x₀ j

theorem A_eq {x₀ : ℕ} (hx : 0 < x₀) (k : ℕ) :
    (A x₀ k : ℤ) = 3 ^ k * ((x₀ : ℤ) + 1) + F x₀ k := by
  induction k with
  | zero => rw [A_zero hx]; simp [F]
  | succ k ih =>
    rw [A_succ hx, ih]
    have : F x₀ (k + 1) = 3 * F x₀ k + 2 ^ (k + 1) * carry x₀ (k + 1) := by
      unfold F
      rw [Finset.sum_range_succ, Finset.mul_sum]
      simp only [Nat.sub_self, pow_zero, one_mul]
      congr 1
      apply Finset.sum_congr rfl
      intro j hj
      have : k + 1 - j = (k - j) + 1 := by
        have := Finset.mem_range.mp hj; omega
      rw [this, pow_succ]; ring
    rw [this]; ring

theorem eval_third (n : ℕ) (Q : ℤ[X]) (hQ : Q.natDegree < n + 1) :
    3 ^ n * (Q.map (Int.castRingHom ℚ)).eval (2 / 3) =
      ((∑ i ∈ Finset.range (n + 1), Q.coeff i * 2 ^ i * 3 ^ (n - i) : ℤ) : ℚ) := by
  rw [Polynomial.eval_eq_sum_range' (n := n + 1)
    (lt_of_le_of_lt (Polynomial.natDegree_map_le) hQ)]
  push_cast
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  have hi' : i ≤ n := by have := Finset.mem_range.mp hi; omega
  rw [Polynomial.coeff_map]
  have : (3 : ℚ) ^ n = 3 ^ (n - i) * 3 ^ i := by rw [← pow_add]; congr 1; omega
  rw [this, div_pow]
  simp only [eq_intCast]
  field_simp

theorem coeff_truncB (x₀ n : ℕ) (P : ℤ[X]) (m : ℕ) :
    (truncB x₀ n P).coeff m = if m < n + 1 then
      ∑ ij ∈ Finset.HasAntidiagonal.antidiagonal m, P.coeff ij.1 * carry x₀ ij.2 else 0 := by
  unfold truncB
  rw [PowerSeries.coeff_trunc, PowerSeries.coeff_mul]
  simp [carrySeries]

theorem sum_swap (n : ℕ) (h : ℕ → ℕ → ℤ) :
    ∑ m ∈ Finset.range (n + 1), ∑ i ∈ Finset.range (m + 1), h i (m - i) =
      ∑ i ∈ Finset.range (n + 1), ∑ j ∈ Finset.range (n - i + 1), h i j := by
  rw [Finset.sum_comm' (t' := Finset.range (n + 1)) (s' := fun i => Finset.Ico i (n + 1))
    (by
      intro m i
      simp only [Finset.mem_range, Finset.mem_Ico]
      omega)]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.sum_Ico_eq_sum_range]
  have : n + 1 - i = n - i + 1 := by have := Finset.mem_range.mp hi; omega
  rw [this]
  apply Finset.sum_congr rfl
  intro j _
  simp

theorem trunc_sum (x₀ n : ℕ) (P : ℤ[X]) :
    ∑ m ∈ Finset.range (n + 1), (truncB x₀ n P).coeff m * 2 ^ m * 3 ^ (n - m) =
      ∑ i ∈ Finset.range (n + 1), P.coeff i * 2 ^ i * F x₀ (n - i) := by
  have e1 : ∀ m ∈ Finset.range (n + 1), (truncB x₀ n P).coeff m * 2 ^ m * 3 ^ (n - m) =
      ∑ i ∈ Finset.range (m + 1),
        (fun i j => P.coeff i * carry x₀ j * 2 ^ (i + j) * 3 ^ (n - (i + j))) i (m - i) := by
    intro m hm
    rw [coeff_truncB]
    simp only [Finset.mem_range.mp hm, ↓reduceIte]
    rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk, Finset.sum_mul, Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i hi
    have : i + (m - i) = m := by have := Finset.mem_range.mp hi; omega
    simp only [this]
  rw [Finset.sum_congr rfl e1, sum_swap n (fun i j => P.coeff i * carry x₀ j * 2 ^ (i + j) *
    3 ^ (n - (i + j)))]
  apply Finset.sum_congr rfl
  intro i hi
  unfold F
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j hj
  have : n - (i + j) = n - i - j := by omega
  rw [this, pow_add]; ring

theorem lam_eq {x₀ : ℕ} (hx : 0 < x₀) (n : ℕ) (P : ℤ[X]) (hP : P.natDegree ≤ n) :
    lam x₀ n P = ((∑ i ∈ Finset.range (n + 1), P.coeff i * 2 ^ i * (A x₀ (n - i) : ℤ) : ℤ) : ℚ) := by
  have h1 := eval_third n P (by omega)
  have h2 := eval_third n (truncB x₀ n P) (by
    unfold truncB; exact PowerSeries.natDegree_trunc_lt _ _)
  unfold lam
  rw [mul_add, ← mul_assoc, mul_comm (3 ^ n : ℚ), mul_assoc, h1, h2, trunc_sum]
  have : ∀ i ∈ Finset.range (n + 1), P.coeff i * 2 ^ i * (A x₀ (n - i) : ℤ) =
      ((x₀ : ℤ) + 1) * (P.coeff i * 2 ^ i * 3 ^ (n - i)) + P.coeff i * 2 ^ i * F x₀ (n - i) := by
    intro i _
    rw [A_eq hx]; ring
  rw [Finset.sum_congr rfl this, Finset.sum_add_distrib, ← Finset.mul_sum]
  push_cast
  ring

/-- The integer `Lambda`. -/
noncomputable def Lint (x₀ n : ℕ) (P : ℤ[X]) : ℤ :=
  ∑ i ∈ Finset.range (n + 1), P.coeff i * 2 ^ i * (A x₀ (n - i) : ℤ)

theorem Lint_bound {x₀ : ℕ} (hx : 0 < x₀) (n : ℕ) (P : ℤ[X]) :
    3 ^ n * |Lint x₀ n P| ≤ dnorm n P * A x₀ n := by
  unfold Lint dnorm
  calc (3 : ℤ) ^ n * |∑ i ∈ Finset.range (n + 1), P.coeff i * 2 ^ i * (A x₀ (n - i) : ℤ)|
      ≤ 3 ^ n * ∑ i ∈ Finset.range (n + 1), |P.coeff i * 2 ^ i * (A x₀ (n - i) : ℤ)| :=
        mul_le_mul_of_nonneg_left (Finset.abs_sum_le_sum_abs _ _) (by positivity)
    _ = ∑ i ∈ Finset.range (n + 1), 3 ^ n * |P.coeff i * 2 ^ i * (A x₀ (n - i) : ℤ)| :=
        Finset.mul_sum _ _ _
    _ ≤ ∑ i ∈ Finset.range (n + 1), |P.coeff i| * 2 ^ i * 3 ^ (n - i) * (A x₀ n : ℤ) := by
        apply Finset.sum_le_sum
        intro i hi
        have hi' : i ≤ n := by have := Finset.mem_range.mp hi; omega
        have h1 : ((3 ^ i * A x₀ (n - i) : ℕ) : ℤ) ≤ (A x₀ n : ℤ) := by
          exact_mod_cast pow_three_A_le hx n i hi'
        push_cast at h1
        have h2 : (0 : ℤ) ≤ |P.coeff i| * 2 ^ i * 3 ^ (n - i) := by positivity
        have h3 : (3 : ℤ) ^ n = 3 ^ (n - i) * 3 ^ i := by rw [← pow_add]; congr 1; omega
        have h4 : |P.coeff i * 2 ^ i * (A x₀ (n - i) : ℤ)| =
            |P.coeff i| * 2 ^ i * (A x₀ (n - i) : ℤ) := by
          rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : (0 : ℤ) ≤ 2 ^ i),
            abs_of_nonneg (by positivity : (0 : ℤ) ≤ (A x₀ (n - i) : ℤ))]
        rw [h4, h3]
        calc (3 : ℤ) ^ (n - i) * 3 ^ i * (|P.coeff i| * 2 ^ i * (A x₀ (n - i) : ℤ))
            = |P.coeff i| * 2 ^ i * 3 ^ (n - i) * (3 ^ i * (A x₀ (n - i) : ℤ)) := by ring
          _ ≤ |P.coeff i| * 2 ^ i * 3 ^ (n - i) * (A x₀ n : ℤ) :=
            mul_le_mul_of_nonneg_left h1 h2
    _ = (∑ i ∈ Finset.range (n + 1), |P.coeff i| * 2 ^ i * 3 ^ (n - i)) * (A x₀ n : ℤ) :=
        (Finset.sum_mul _ _ _).symm

theorem prod_bound (S : Finset ℕ) (hS : ∀ z ∈ S, 2 ≤ z) :
    ∏ z ∈ S, (1 + 1 / (z : ℚ)) ≤ ((S.card : ℚ) + 2) / 2 := by
  induction S using Finset.induction_on_max with
  | empty => simp
  | insert a s hlt ih =>
    have has : a ∉ s := fun h => lt_irrefl _ (hlt a h)
    have hs : ∀ z ∈ s, 2 ≤ z := fun z hz => hS z (Finset.mem_insert_of_mem hz)
    have ha : 2 ≤ a := hS a (Finset.mem_insert_self _ _)
    have hsub : s ⊆ Finset.Ico 2 a := by
      intro z hz
      exact Finset.mem_Ico.mpr ⟨hs z hz, hlt z hz⟩
    have hcard : s.card ≤ a - 2 := by
      have := Finset.card_le_card hsub
      simpa using this
    have hca : (s.card : ℚ) + 2 ≤ a := by
      have : s.card + 2 ≤ a := by omega
      exact_mod_cast this
    rw [Finset.prod_insert has, Finset.card_insert_of_notMem has]
    have ih' := ih hs
    have hpos : (0 : ℚ) < (s.card : ℚ) + 2 := by positivity
    have hapos : (0 : ℚ) < a := by linarith
    have h1 : 1 + 1 / (a : ℚ) ≤ 1 + 1 / ((s.card : ℚ) + 2) := by
      have : 1 / (a : ℚ) ≤ 1 / ((s.card : ℚ) + 2) :=
        one_div_le_one_div_of_le hpos hca
      linarith
    have h0 : (0 : ℚ) ≤ ∏ z ∈ s, (1 + 1 / (z : ℚ)) :=
      Finset.prod_nonneg (fun z _ => by positivity)
    calc (1 + 1 / (a : ℚ)) * ∏ z ∈ s, (1 + 1 / (z : ℚ))
        ≤ (1 + 1 / ((s.card : ℚ) + 2)) * (((s.card : ℚ) + 2) / 2) :=
          mul_le_mul h1 ih' h0 (by positivity)
      _ = (((s.card + 1 : ℕ) : ℚ) + 2) / 2 := by
          push_cast; field_simp; ring

theorem u_prod {x₀ : ℕ} (t : ℕ) :
    (u x₀ t : ℚ) = 3 ^ (Nat.count (fun s => Odd (orbit x₀ s)) t) * ((x₀ : ℚ) + 1) *
      ∏ s ∈ (Finset.range t).filter (fun s => Even (orbit x₀ s)), (1 + 1 / (y x₀ s : ℚ)) := by
  induction t with
  | zero =>
    rw [Nat.count_zero, Finset.range_zero, Finset.filter_empty, Finset.prod_empty]
    simp [u, y, orbit]
  | succ t ih =>
    rw [Nat.count_succ, Finset.range_add_one]
    rcases Nat.even_or_odd (orbit x₀ t) with he | ho
    · have hno : ¬ Odd (orbit x₀ t) := Nat.not_odd_iff_even.mpr he
      rw [Finset.filter_insert]
      simp only [he, hno, ↓reduceIte, add_zero]
      rw [Finset.prod_insert (by simp), u_succ_even he]
      push_cast
      have hy : (y x₀ t : ℚ) ≠ 0 := by unfold y; positivity
      have hu : (u x₀ t : ℚ) = 2 ^ t * y x₀ t := by simp [u]
      have e : (3 : ℚ) ^ (Nat.count (fun s => Odd (orbit x₀ s)) t) * ((x₀ : ℚ) + 1) *
          ((1 + 1 / (y x₀ t : ℚ)) * ∏ s ∈ (Finset.range t).filter
            (fun s => Even (orbit x₀ s)), (1 + 1 / (y x₀ s : ℚ))) =
          (1 + 1 / (y x₀ t : ℚ)) * (u x₀ t : ℚ) := by rw [ih]; ring
      rw [e, hu]
      field_simp
    · have hne : ¬ Even (orbit x₀ t) := Nat.not_even_iff_odd.mpr ho
      rw [Finset.filter_insert]
      simp only [hne, ho, ↓reduceIte]
      rw [u_succ_odd ho]
      push_cast
      rw [ih]; ring

theorem A_le {x₀ : ℕ} (hx : 0 < x₀) (n : ℕ)
    (hinj : Set.InjOn (y x₀) (Set.Iic (stepTime x₀ n))) :
    A x₀ n ≤ 3 ^ n * (x₀ + 1) * (stepTime x₀ n + 1) := by
  have hT := stepTime_eq hx n
  have h := u_prod (x₀ := x₀) (oddTime x₀ n)
  rw [count_oddTime hx n] at h
  set S := (Finset.range (oddTime x₀ n)).filter (fun s => Even (orbit x₀ s)) with hS
  have hinjS : Set.InjOn (y x₀) (S : Set ℕ) := by
    apply hinj.mono
    intro s hs
    have := Finset.mem_range.mp (Finset.mem_filter.mp hs).1
    simp only [Set.mem_Iic]; omega
  have hprod : ∏ s ∈ S, (1 + 1 / (y x₀ s : ℚ)) =
      ∏ z ∈ S.image (y x₀), (1 + 1 / (z : ℚ)) := by
    rw [Finset.prod_image hinjS]
  have hcard : (S.image (y x₀)).card = evenCount x₀ n := by
    rw [Finset.card_image_of_injOn hinjS]; rfl
  have hb := prod_bound (S.image (y x₀)) (by
    intro z hz
    obtain ⟨s, _, rfl⟩ := Finset.mem_image.mp hz
    exact y_ge_two hx s)
  rw [hcard, ← hprod] at hb
  have hm : evenCount x₀ n ≤ stepTime x₀ n := by unfold stepTime; omega
  have hm' : ((evenCount x₀ n : ℕ) : ℚ) ≤ (stepTime x₀ n : ℚ) := by exact_mod_cast hm
  have hpos : (0 : ℚ) ≤ 3 ^ n * ((x₀ : ℚ) + 1) := by positivity
  have : (A x₀ n : ℚ) ≤ 3 ^ n * ((x₀ : ℚ) + 1) * ((stepTime x₀ n : ℚ) + 1) := by
    unfold A
    rw [h]
    have h2 : ∏ s ∈ S, (1 + 1 / (y x₀ s : ℚ)) ≤ (stepTime x₀ n : ℚ) + 1 := by
      have : (0 : ℚ) ≤ evenCount x₀ n := by positivity
      linarith
    exact mul_le_mul_of_nonneg_left h2 hpos
  exact_mod_cast this

theorem two_pow_le_A {x₀ : ℕ} (hx : 0 < x₀) (n : ℕ) : 2 ^ (stepTime x₀ n + 1) ≤ A x₀ n := by
  have hT := stepTime_eq hx n
  have h2 := y_ge_two hx (oddTime x₀ n)
  unfold A u
  rw [hT, pow_succ]
  exact Nat.mul_le_mul_left _ h2

theorem Lint_le {x₀ : ℕ} (hx : 0 < x₀) (n : ℕ) (P : ℤ[X])
    (hinj : Set.InjOn (y x₀) (Set.Iic (stepTime x₀ n))) :
    |Lint x₀ n P| ≤ dnorm n P * ((x₀ : ℤ) + 1) * ((stepTime x₀ n : ℤ) + 1) := by
  have h1 := Lint_bound hx n P
  have h2 : (A x₀ n : ℤ) ≤ 3 ^ n * ((x₀ : ℤ) + 1) * ((stepTime x₀ n : ℤ) + 1) := by
    exact_mod_cast A_le hx n hinj
  have hD : 0 ≤ dnorm n P := by unfold dnorm; positivity
  have h3 : (3 : ℤ) ^ n * |Lint x₀ n P| ≤
      3 ^ n * (dnorm n P * ((x₀ : ℤ) + 1) * ((stepTime x₀ n : ℤ) + 1)) := by
    calc (3 : ℤ) ^ n * |Lint x₀ n P| ≤ dnorm n P * A x₀ n := h1
      _ ≤ dnorm n P * (3 ^ n * ((x₀ : ℤ) + 1) * ((stepTime x₀ n : ℤ) + 1)) :=
          mul_le_mul_of_nonneg_left h2 hD
      _ = _ := by ring
  exact le_of_mul_le_mul_left h3 (by positivity)

theorem lam_val {x₀ : ℕ} (hx : 0 < x₀) (n : ℕ) (P : ℤ[X]) (hP : P.natDegree ≤ n)
    (hinj : Set.InjOn (y x₀) (Set.Iic (stepTime x₀ n))) (hne : lam x₀ n P ≠ 0) :
    ∃ v : ℕ, padicValRat 2 (lam x₀ n P) = v ∧
      (2 : ℝ) ^ v ≤ (dnorm n P : ℝ) * ((x₀ : ℝ) + 1) * ((stepTime x₀ n : ℝ) + 1) := by
  have hl := lam_eq hx n P hP
  have hL : Lint x₀ n P ≠ 0 := by
    intro h; apply hne; rw [hl]; unfold Lint at h; rw [h]; simp
  refine ⟨padicValNat 2 (Lint x₀ n P).natAbs, ?_, ?_⟩
  · rw [hl]
    change padicValRat 2 ((Lint x₀ n P : ℤ) : ℚ) = _
    rw [padicValRat.of_int]
    rfl
  · have hdvd : 2 ^ padicValNat 2 (Lint x₀ n P).natAbs ∣ (Lint x₀ n P).natAbs :=
      pow_padicValNat_dvd
    have hle : 2 ^ padicValNat 2 (Lint x₀ n P).natAbs ≤ (Lint x₀ n P).natAbs :=
      Nat.le_of_dvd (Int.natAbs_pos.mpr hL) hdvd
    have h1 : (2 : ℤ) ^ padicValNat 2 (Lint x₀ n P).natAbs ≤ |Lint x₀ n P| := by
      rw [Int.abs_eq_natAbs]; exact_mod_cast hle
    have h2 := h1.trans (Lint_le hx n P hinj)
    exact_mod_cast h2

theorem pow4_le_aux (s : ℕ) (hs : 6 ≤ s) : s ^ 4 ≤ 2 ^ (s + 8) := by
  induction s, hs using Nat.le_induction with
  | base => norm_num
  | succ s hs ih =>
    have h1 : (s + 1) ^ 4 ≤ 2 * s ^ 4 := by
      have a1 : 6 * s ^ 3 ≤ s ^ 4 := by
        have := Nat.mul_le_mul_right (s ^ 3) hs
        calc 6 * s ^ 3 ≤ s * s ^ 3 := this
          _ = s ^ 4 := by ring
      have a2 : 6 * s ^ 2 ≤ s ^ 3 := by
        have := Nat.mul_le_mul_right (s ^ 2) hs
        calc 6 * s ^ 2 ≤ s * s ^ 2 := this
          _ = s ^ 3 := by ring
      have a3 : 6 * s ≤ s ^ 2 := by
        have := Nat.mul_le_mul_right s hs
        calc 6 * s ≤ s * s := this
          _ = s ^ 2 := by ring
      nlinarith
    calc (s + 1) ^ 4 ≤ 2 * s ^ 4 := h1
      _ ≤ 2 * 2 ^ (s + 8) := by omega
      _ = 2 ^ (s + 1 + 8) := by ring

theorem pow4_le (s : ℕ) : s ^ 4 ≤ 2 ^ (s + 8) := by
  rcases le_or_gt 6 s with hs | hs
  · exact pow4_le_aux s hs
  · interval_cases s <;> norm_num

theorem ceil_bound (Y : ℕ) :
    ∃ K : ℕ, ∀ n s : ℕ, 2 ^ s ≤ 3 ^ n * Y * s → s ≤ K * (n + 1) := by
  refine ⟨8 + 4 * (Nat.log 2 Y + 1), ?_⟩
  intro n s h
  have hY : Y < 2 ^ (Nat.log 2 Y + 1) := Nat.lt_pow_succ_log_self (by norm_num) Y
  have h4 : (2 ^ s) ^ 4 ≤ (3 ^ n * Y * s) ^ 4 := Nat.pow_le_pow_left h 4
  have h5 : (3 ^ n * Y * s) ^ 4 = 3 ^ (4 * n) * Y ^ 4 * s ^ 4 := by ring
  have h6 : 3 ^ (4 * n) ≤ 2 ^ (8 * n) := by
    rw [pow_mul, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) n
  have h7 : Y ^ 4 ≤ 2 ^ (4 * (Nat.log 2 Y + 1)) := by
    rw [pow_mul']
    exact Nat.pow_le_pow_left hY.le 4
  have h8 : 2 ^ (4 * s) ≤ 2 ^ (8 * n) * 2 ^ (4 * (Nat.log 2 Y + 1)) * 2 ^ (s + 8) := by
    calc 2 ^ (4 * s) = (2 ^ s) ^ 4 := by rw [pow_mul']
      _ ≤ 3 ^ (4 * n) * Y ^ 4 * s ^ 4 := by rw [← h5]; exact h4
      _ ≤ 2 ^ (8 * n) * 2 ^ (4 * (Nat.log 2 Y + 1)) * 2 ^ (s + 8) :=
          Nat.mul_le_mul (Nat.mul_le_mul h6 h7) (pow4_le s)
  have h9 : 2 ^ (4 * s) = 2 ^ (3 * s) * 2 ^ s := by rw [← pow_add]; congr 1; omega
  have h10 : 2 ^ (8 * n) * 2 ^ (4 * (Nat.log 2 Y + 1)) * 2 ^ (s + 8) =
      2 ^ (8 * n + 4 * (Nat.log 2 Y + 1) + 8) * 2 ^ s := by
    rw [← pow_add, ← pow_add, ← pow_add]; congr 1; omega
  rw [h9, h10] at h8
  have h11 := Nat.le_of_mul_le_mul_right h8 (by positivity)
  have h12 := (Nat.pow_le_pow_iff_right (by norm_num : 1 < 2)).mp h11
  nlinarith

theorem margin_le {x₀ : ℕ} (hx : 0 < x₀) (K : ℕ)
    (hK : ∀ n s : ℕ, 2 ^ s ≤ 3 ^ n * (x₀ + 1) * s → s ≤ K * (n + 1))
    (n : ℕ) (P : ℤ[X]) (hP : P.natDegree ≤ n)
    (hinj : Set.InjOn (y x₀) (Set.Iic (stepTime x₀ n))) (hne : lam x₀ n P ≠ 0) :
    (padicValRat 2 (lam x₀ n P) : ℝ) - Real.logb 2 (dnorm n P : ℝ) -
      Real.logb 2 ((n : ℝ) + 1) ≤ Real.logb 2 ((x₀ : ℝ) + 1) + Real.logb 2 (K : ℝ) := by
  obtain ⟨v, hv, hb⟩ := lam_val hx n P hP hinj hne
  rw [hv]
  push_cast
  have h2 : 2 ^ (stepTime x₀ n + 1) ≤ 3 ^ n * (x₀ + 1) * (stepTime x₀ n + 1) :=
    (two_pow_le_A hx n).trans (A_le hx n hinj)
  have hs := hK n (stepTime x₀ n + 1) h2
  have hs' : ((stepTime x₀ n : ℝ) + 1) ≤ (K : ℝ) * ((n : ℝ) + 1) := by exact_mod_cast hs
  have hKpos : (0 : ℝ) < K := by
    rcases Nat.eq_zero_or_pos K with h | h
    · subst h; simp at hs
    · exact_mod_cast h
  have hY : (0 : ℝ) < (x₀ : ℝ) + 1 := by positivity
  have hS : (0 : ℝ) < (stepTime x₀ n : ℝ) + 1 := by positivity
  have hDpos : (0 : ℝ) < (dnorm n P : ℝ) := by
    by_contra hD
    push Not at hD
    have : (dnorm n P : ℝ) * ((x₀ : ℝ) + 1) * ((stepTime x₀ n : ℝ) + 1) ≤ 0 :=
      mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg hD hY.le) hS.le
    have : (0 : ℝ) < 2 ^ v := by positivity
    linarith
  have hv' : (v : ℝ) ≤ Real.logb 2 ((dnorm n P : ℝ) * ((x₀ : ℝ) + 1) *
      ((stepTime x₀ n : ℝ) + 1)) := by
    rw [Real.le_logb_iff_rpow_le (by norm_num) (by positivity)]
    simpa [Real.rpow_natCast] using hb
  rw [Real.logb_mul (by positivity) hS.ne', Real.logb_mul hDpos.ne' hY.ne'] at hv'
  have hl : Real.logb 2 ((stepTime x₀ n : ℝ) + 1) ≤
      Real.logb 2 (K : ℝ) + Real.logb 2 ((n : ℝ) + 1) := by
    rw [← Real.logb_mul hKpos.ne' (by positivity)]
    exact Real.logb_le_logb_of_le (by norm_num) hS hs'
  linarith

theorem claim : statement := by
  refine ⟨?_, ?_⟩
  · intro x₀ hx n P hP hinj
    have hl : lam x₀ n P = ((Lint x₀ n P : ℤ) : ℚ) := lam_eq hx n P hP
    refine ⟨?_, (two_pow_le_A hx n).trans (A_le hx n hinj), ?_⟩
    · have h := Lint_le hx n P hinj
      have h' : (((|Lint x₀ n P| : ℤ)) : ℚ) ≤
          ((dnorm n P * ((x₀ : ℤ) + 1) * ((stepTime x₀ n : ℤ) + 1) : ℤ) : ℚ) := by
        exact_mod_cast h
      rw [hl]
      push_cast at h'
      exact h'
    · intro ν hne hν
      obtain ⟨v, hv, hb⟩ := lam_val hx n P hP hinj hne
      have hνv : ν = (v : ℤ) := by rw [← hν, hv]
      subst hνv
      have hY : (0 : ℝ) < (x₀ : ℝ) + 1 := by positivity
      have hS : (0 : ℝ) < (stepTime x₀ n : ℝ) + 1 := by positivity
      have hDpos : (0 : ℝ) < (dnorm n P : ℝ) := by
        by_contra hD
        push Not at hD
        have : (dnorm n P : ℝ) * ((x₀ : ℝ) + 1) * ((stepTime x₀ n : ℝ) + 1) ≤ 0 :=
          mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg hD hY.le) hS.le
        have : (0 : ℝ) < 2 ^ v := by positivity
        linarith
      rw [zpow_natCast, div_le_iff₀ hDpos]
      linarith
  · intro x₀ hx hex
    obtain ⟨n, _, P, hdeg, hP2, htend⟩ := hex
    obtain ⟨K, hK⟩ := ceil_bound (x₀ + 1)
    have hev := htend.eventually_gt_atTop (Real.logb 2 ((x₀ : ℝ) + 1) + Real.logb 2 (K : ℝ))
    obtain ⟨k, hk⟩ := hev.exists
    have := margin_le hx K hK (n k) (P k) (hdeg k) (hP2 k).1 (hP2 k).2
    linarith

end Collatz.L3181
