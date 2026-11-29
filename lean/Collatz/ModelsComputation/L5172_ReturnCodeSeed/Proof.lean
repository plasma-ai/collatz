/-
Collatz/ModelsComputation/L5172_ReturnCodeSeed/Proof.lean -- proof of
claim L5172.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5172_return_code_seed
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Closed form of the tails: `tail k z i = (3^K_i z + C P_i)/2^M_i`
  (`tail_closed`), from the step recursions of `K`, `M`, `P`.
* Uniqueness of the seed: two seeds differ by `2^(-M_i)` times a 2-adic
  integer for every `i`, and `M_i → ∞` (`seed_unique`).
* The seed series: it converges (`summable_term`); its shifted tails
  `R_i` obey the guarded-step recursion (`R_succ`), and the leading
  term has valuation `k_(i+1)` while the rest is smaller (`norm_R`),
  so `R_0` is a seed with `v2(Z_i) = k_(i+1)` (`seed_isSeed`).
* Realization: positive realizations have `Z_i = Y_i + 8`
  satisfying the step exactly (L5169's guard and output), hence give a
  seed that is a positive integer; conversely a positive integer seed
  gives integer tails by 2-adic integrality (`realized_iff`).
* The two valuation clauses are exact identities for the guarded step:
  `2^k (2048 Z' - C) = 3^k Z` (`ternaryStep_proof`), and
  `Z' - z* = 3^k (Z - z*)/2^(k+11)` with `v2(z*) = k`
  (`centerChange_proof`).
-/
import Collatz.ModelsComputation.L5172_ReturnCodeSeed.Statement
import Collatz.ModelsComputation.L5169_ClosedPairReturn.Proof

namespace Collatz.L5172

/-! Step recursions of `K`, `M`, `P` -/

theorem Kk_zero (k : ℕ → ℕ) : Kk k 0 = 0 := by
  simp [Kk]

theorem Kk_succ (k : ℕ → ℕ) (n : ℕ) : Kk k (n + 1) = Kk k n + k (n + 1) := by
  simp [Kk, Finset.sum_Icc_succ_top]

theorem Mk_zero (k : ℕ → ℕ) : Mk k 0 = 0 := by
  simp [Mk, Kk_zero]

theorem Mk_succ (k : ℕ → ℕ) (n : ℕ) : Mk k (n + 1) = Mk k n + k (n + 1) + 11 := by
  simp only [Mk, Kk_succ]
  ring

theorem Kk_mono (k : ℕ → ℕ) {j i : ℕ} (h : j ≤ i) : Kk k j ≤ Kk k i := by
  unfold Kk
  exact Finset.sum_le_sum_of_subset (Finset.Icc_subset_Icc le_rfl h)

theorem Pk_zero (k : ℕ → ℕ) : Pk k 0 = 0 := by
  simp [Pk]

theorem Pk_succ (k : ℕ → ℕ) (i : ℕ) :
    Pk k (i + 1) = 3 ^ k (i + 1) * Pk k i + 2 ^ (Mk k i + k (i + 1)) := by
  unfold Pk
  rw [Finset.sum_Icc_succ_top (by omega), Finset.mul_sum]
  have h1 : ∀ j ∈ Finset.Icc 1 i,
      3 ^ (Kk k (i + 1) - Kk k j) * 2 ^ (Mk k j - 11) =
        3 ^ k (i + 1) * (3 ^ (Kk k i - Kk k j) * 2 ^ (Mk k j - 11)) := by
    intro j hj
    have hj' := (Finset.mem_Icc.mp hj).2
    have := Kk_mono k hj'
    rw [← mul_assoc, ← pow_add]
    congr 3
    rw [Kk_succ]
    omega
  rw [Finset.sum_congr rfl h1]
  have h2 : Mk k (i + 1) - 11 = Mk k i + k (i + 1) := by
    rw [Mk_succ]
    omega
  simp [Kk_succ, h2]

theorem tail_closed (k : ℕ → ℕ) (z : ℚ_[2]) (i : ℕ) :
    tail k z i = (3 ^ Kk k i * z + 16679 * (Pk k i : ℚ_[2])) / 2 ^ Mk k i := by
  induction i with
  | zero => simp [tail, Kk_zero, Mk_zero, Pk_zero]
  | succ i ih =>
    rw [tail, ih, Kk_succ, Mk_succ, Pk_succ]
    have h2 : (2 : ℚ_[2]) ≠ 0 := two_ne_zero
    push_cast
    field_simp
    ring

/-! Norms in `ℚ_[2]` -/

theorem norm_two : ‖(2 : ℚ_[2])‖ = 2⁻¹ := by
  have := Padic.norm_p (p := 2)
  simpa using this

theorem norm_two_pow (n : ℕ) : ‖(2 : ℚ_[2]) ^ n‖ = (2⁻¹ : ℝ) ^ n := by
  rw [norm_pow, norm_two]

theorem norm_odd_nat (m : ℕ) (h : m % 2 = 1) : ‖(m : ℚ_[2])‖ = 1 := by
  rw [Padic.norm_natCast_eq_one_iff]
  rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
  omega

theorem norm_three : ‖(3 : ℚ_[2])‖ = 1 := by
  have := norm_odd_nat 3 (by norm_num)
  simpa using this

theorem norm_three_pow (n : ℕ) : ‖(3 : ℚ_[2]) ^ n‖ = 1 := by
  rw [norm_pow, norm_three, one_pow]

theorem norm_C : ‖(16679 : ℚ_[2])‖ = 1 := by
  have := norm_odd_nat 16679 (by norm_num)
  simpa using this

theorem norm_C_div : ‖(16679 / 2048 : ℚ_[2])‖ = 2 ^ 11 := by
  have h : (2048 : ℚ_[2]) = 2 ^ 11 := by norm_num
  rw [norm_div, norm_C, h, norm_two_pow]
  norm_num

/-! The seed series -/

/-- The `n`-th term of the `i`-th shifted series. -/
noncomputable def T (k : ℕ → ℕ) (i n : ℕ) : ℚ_[2] :=
  2 ^ Mk k (i + n + 1) / 3 ^ Kk k (i + n + 1) * (3 ^ Kk k i / 2 ^ Mk k i)

/-- The `i`-th shifted tail of the seed series. -/
noncomputable def R (k : ℕ → ℕ) (i : ℕ) : ℚ_[2] :=
  -(16679 / 2048) * ∑' n : ℕ, T k i n

theorem Mk_ge (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (m n : ℕ) :
    Mk k m + 18 * n ≤ Mk k (m + n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have := hk (m + n + 1) (by omega)
    rw [← add_assoc, Mk_succ]
    omega

theorem norm_T (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (i n : ℕ) :
    ‖T k i n‖ ≤ (2⁻¹ : ℝ) ^ (k (i + 1) + 11) * (2⁻¹ : ℝ) ^ (18 * n) := by
  have h1 := Mk_ge k hk (i + 1) n
  have h2 : Mk k (i + 1) = Mk k i + k (i + 1) + 11 := Mk_succ k i
  unfold T
  rw [norm_mul, norm_div, norm_div, norm_two_pow, norm_two_pow, norm_three_pow,
    norm_three_pow]
  have e : i + n + 1 = i + 1 + n := by omega
  rw [e]
  have hp : (0 : ℝ) < 2⁻¹ := by norm_num
  have hq : (2⁻¹ : ℝ) ≤ 1 := by norm_num
  have h3 : (2⁻¹ : ℝ) ^ Mk k (i + 1 + n) ≤ (2⁻¹ : ℝ) ^ (Mk k i + (k (i + 1) + 11) + 18 * n) :=
    pow_le_pow_of_le_one hp.le hq (by omega)
  have h4 : (2⁻¹ : ℝ) ^ (Mk k i + (k (i + 1) + 11) + 18 * n) / (1 : ℝ) * (1 / (2⁻¹ : ℝ) ^ Mk k i) =
      (2⁻¹ : ℝ) ^ (k (i + 1) + 11) * (2⁻¹ : ℝ) ^ (18 * n) := by
    rw [pow_add, pow_add, div_one]
    field_simp
  rw [← h4]
  rw [div_one, div_one]
  gcongr

theorem summable_T (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (i : ℕ) :
    Summable (T k i) := by
  have hg : Summable (fun n : ℕ => (2⁻¹ : ℝ) ^ (k (i + 1) + 11) * ((2⁻¹ : ℝ) ^ 18) ^ n) := by
    apply Summable.mul_left
    exact summable_geometric_of_lt_one (by norm_num) (by norm_num)
  refine Summable.of_norm_bounded hg (fun n => ?_)
  have := norm_T k hk i n
  rwa [pow_mul] at this

theorem norm_sum_T (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (i : ℕ) :
    ‖∑' n : ℕ, T k i n‖ ≤ (2⁻¹ : ℝ) ^ (k (i + 1) + 11) := by
  apply IsUltrametricDist.norm_tsum_le_of_forall_le
  intro n
  refine (norm_T k hk i n).trans ?_
  have : (2⁻¹ : ℝ) ^ (18 * n) ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  calc _ ≤ (2⁻¹ : ℝ) ^ (k (i + 1) + 11) * 1 := by gcongr
    _ = _ := mul_one _

theorem T_zero (k : ℕ → ℕ) (i : ℕ) :
    T k i 0 = 2 ^ (k (i + 1) + 11) / 3 ^ k (i + 1) := by
  unfold T
  rw [add_zero, Kk_succ, Mk_succ]
  have h2 : (2 : ℚ_[2]) ≠ 0 := two_ne_zero
  have h3 : (3 : ℚ_[2]) ≠ 0 := by norm_num
  field_simp
  ring

theorem T_succ (k : ℕ → ℕ) (i n : ℕ) :
    T k i (n + 1) = 2 ^ (k (i + 1) + 11) / 3 ^ k (i + 1) * T k (i + 1) n := by
  unfold T
  have e : i + (n + 1) + 1 = i + 1 + n + 1 := by omega
  rw [e, Kk_succ k i, Mk_succ k i]
  have h2 : (2 : ℚ_[2]) ≠ 0 := two_ne_zero
  have h3 : (3 : ℚ_[2]) ≠ 0 := by norm_num
  field_simp
  ring

theorem R_zero (k : ℕ → ℕ) : R k 0 = seed k := by
  unfold R seed T
  simp [Kk_zero, Mk_zero, add_comm]

theorem R_succ (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (i : ℕ) :
    R k (i + 1) = (3 ^ k (i + 1) * R k i + 16679 * 2 ^ k (i + 1)) / 2 ^ (k (i + 1) + 11) := by
  unfold R
  rw [(summable_T k hk i).tsum_eq_zero_add, T_zero]
  simp_rw [T_succ]
  rw [tsum_mul_left]
  have h2 : (2 : ℚ_[2]) ≠ 0 := two_ne_zero
  have h3 : (3 : ℚ_[2]) ≠ 0 := by norm_num
  field_simp
  ring

theorem R_eq (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (i : ℕ) :
    R k i = -(16679 * 2 ^ k (i + 1) / 3 ^ k (i + 1)) +
      2 ^ (k (i + 1) + 11) / 3 ^ k (i + 1) * R k (i + 1) := by
  rw [R_succ k hk i]
  have h2 : (2 : ℚ_[2]) ≠ 0 := two_ne_zero
  have h3 : (3 : ℚ_[2]) ≠ 0 := by norm_num
  field_simp
  ring

theorem norm_R_le (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (i : ℕ) :
    ‖R k i‖ ≤ (2⁻¹ : ℝ) ^ k (i + 1) := by
  unfold R
  rw [norm_mul, norm_neg, norm_C_div]
  calc (2 : ℝ) ^ 11 * ‖∑' n : ℕ, T k i n‖ ≤ 2 ^ 11 * (2⁻¹ : ℝ) ^ (k (i + 1) + 11) := by
        gcongr
        exact norm_sum_T k hk i
    _ = _ := by
        rw [pow_add]
        field_simp

theorem norm_R (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (i : ℕ) :
    ‖R k i‖ = (2⁻¹ : ℝ) ^ k (i + 1) := by
  have h7 := hk (i + 2) (by omega)
  have hb := norm_R_le k hk (i + 1)
  have h1 : ‖-(16679 * 2 ^ k (i + 1) / (3 : ℚ_[2]) ^ k (i + 1))‖ = (2⁻¹ : ℝ) ^ k (i + 1) := by
    rw [norm_neg, norm_div, norm_mul, norm_C, norm_three_pow, norm_two_pow]
    simp
  have h2 : ‖(2 : ℚ_[2]) ^ (k (i + 1) + 11) / 3 ^ k (i + 1) * R k (i + 1)‖ <
      (2⁻¹ : ℝ) ^ k (i + 1) := by
    rw [norm_mul, norm_div, norm_two_pow, norm_three_pow, div_one]
    calc (2⁻¹ : ℝ) ^ (k (i + 1) + 11) * ‖R k (i + 1)‖
        ≤ (2⁻¹ : ℝ) ^ (k (i + 1) + 11) * (2⁻¹ : ℝ) ^ k (i + 1 + 1) := by gcongr
      _ < (2⁻¹ : ℝ) ^ k (i + 1) := by
        have : (2⁻¹ : ℝ) ^ k (i + 1 + 1) ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
        calc (2⁻¹ : ℝ) ^ (k (i + 1) + 11) * (2⁻¹ : ℝ) ^ k (i + 1 + 1)
            ≤ (2⁻¹ : ℝ) ^ (k (i + 1) + 11) * 1 := by gcongr
          _ < (2⁻¹ : ℝ) ^ k (i + 1) := by
            rw [mul_one]
            exact pow_lt_pow_right_of_lt_one₀ (by norm_num) (by norm_num) (by omega)
  rw [R_eq k hk i, Padic.add_eq_max_of_ne (by rw [h1]; exact h2.ne'), h1]
  exact max_eq_left h2.le

theorem valuation_of_norm (x : ℚ_[2]) (n : ℕ) (hx : ‖x‖ = (2⁻¹ : ℝ) ^ n) :
    Padic.valuation x = n := by
  have hx0 : x ≠ 0 := by
    intro h
    rw [h, norm_zero] at hx
    exact (pow_pos (by norm_num : (0 : ℝ) < 2⁻¹) n).ne hx
  have h := Padic.norm_eq_zpow_neg_valuation hx0
  rw [hx] at h
  have h' : ((2 : ℝ) ^ (-(n : ℤ))) = (2 : ℝ) ^ (-x.valuation) := by
    rw [zpow_neg, zpow_natCast, ← inv_pow]
    simpa using h
  have := zpow_right_injective₀ (by norm_num : (0 : ℝ) < 2) (by norm_num : (2 : ℝ) ≠ 1) h'
  omega

theorem tail_R (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (i : ℕ) :
    tail k (seed k) i = R k i := by
  induction i with
  | zero => simp [tail, R_zero]
  | succ i ih => rw [tail, ih, R_succ k hk i]

theorem seed_isSeed (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) : IsSeed k (seed k) := by
  intro i
  rw [tail_R k hk, norm_R k hk]
  exact pow_le_one₀ (by norm_num) (by norm_num)

theorem seed_unique (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (z : ℚ_[2])
    (hz : IsSeed k z) : z = seed k := by
  have hs := seed_isSeed k hk
  by_contra hne
  have hpos : 0 < ‖z - seed k‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hne)
  obtain ⟨i, hi⟩ := exists_pow_lt_of_lt_one hpos (by norm_num : (2⁻¹ : ℝ) < 1)
  have hM : i ≤ Mk k i := by
    have := Mk_ge k hk 0 i
    simp [Mk_zero] at this
    omega
  have h2 : (2 : ℚ_[2]) ≠ 0 := two_ne_zero
  have h3 : (3 : ℚ_[2]) ≠ 0 := by norm_num
  have heq : z - seed k =
      2 ^ Mk k i / 3 ^ Kk k i * (tail k z i - tail k (seed k) i) := by
    rw [tail_closed, tail_closed]
    field_simp
    ring
  have hle : ‖tail k z i - tail k (seed k) i‖ ≤ 1 :=
    by
      rw [sub_eq_add_neg]
      refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le (hz i) ?_)
      rw [norm_neg]
      exact hs i
  have : ‖z - seed k‖ ≤ (2⁻¹ : ℝ) ^ Mk k i := by
    rw [heq, norm_mul, norm_div, norm_two_pow, norm_three_pow, div_one]
    calc (2⁻¹ : ℝ) ^ Mk k i * ‖tail k z i - tail k (seed k) i‖ ≤ (2⁻¹ : ℝ) ^ Mk k i * 1 := by
          gcongr
      _ = _ := mul_one _
  have h4 : (2⁻¹ : ℝ) ^ Mk k i ≤ (2⁻¹ : ℝ) ^ i :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) hM
  linarith

theorem codeSeed_proof_seed (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) :
    (IsSeed k (seed k) ∧ ∀ z : ℚ_[2], IsSeed k z → z = seed k) ∧
    (∀ i : ℕ, Padic.valuation (tail k (seed k) i) = (k (i + 1) : ℤ) ∧
      tail k (seed k) i =
        (3 ^ Kk k i * seed k + 16679 * (Pk k i : ℚ_[2])) / 2 ^ Mk k i) := by
  refine ⟨⟨seed_isSeed k hk, seed_unique k hk⟩, fun i => ⟨?_, tail_closed k _ i⟩⟩
  rw [tail_R k hk]
  exact valuation_of_norm _ _ (norm_R k hk i)

/-! Realization by positive integers -/

theorem step_cast (k Z Z' : ℕ) :
    (Z' : ℚ_[2]) = (3 ^ k * (Z : ℚ_[2]) + 16679 * 2 ^ k) / 2 ^ (k + 11) ↔
      Z' * 2 ^ (k + 11) = 3 ^ k * Z + 16679 * 2 ^ k := by
  have h2 : (2 : ℚ_[2]) ^ (k + 11) ≠ 0 := pow_ne_zero _ two_ne_zero
  rw [eq_div_iff h2]
  constructor
  · intro h
    exact_mod_cast h
  · intro h
    exact_mod_cast h

theorem dvd_of_norm (A n : ℕ) (h : ‖(A : ℚ_[2])‖ ≤ (2⁻¹ : ℝ) ^ n) : 2 ^ n ∣ A := by
  have h' : ‖((A : ℤ) : ℚ_[2])‖ ≤ ((2 : ℕ) : ℝ) ^ (-(n : ℤ)) := by
    rw [Int.cast_natCast]
    simpa [zpow_neg] using h
  have := (Padic.norm_int_le_pow_iff_dvd (p := 2) (A : ℤ) n).1 h'
  exact_mod_cast this

theorem natCast_norm_le (m : ℕ) : ‖(m : ℚ_[2])‖ ≤ 1 := by
  have := Padic.norm_int_le_one (p := 2) (m : ℤ)
  simpa using this

theorem realized_imp (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (h : Realized k) :
    ∃ m : ℕ, 0 < m ∧ seed k = (m : ℚ_[2]) := by
  obtain ⟨Y, hpos, hrun⟩ := h
  have hL : Collatz.L5169.statement := Collatz.L5169.claim
  obtain ⟨hlg, hgi, -, hpo, -, -⟩ := hL
  have hstep : ∀ i, (Y (i + 1) + 8) * 2 ^ (k (i + 1) + 11) =
      3 ^ k (i + 1) * (Y i + 8) + 16679 * 2 ^ k (i + 1) := by
    intro i
    have hk7 := hk (i + 1) (by omega)
    obtain ⟨h1, h2⟩ := hrun i
    have hg : Collatz.L5169.guard (k (i + 1)) (Y i) :=
      ((hlg _ hk7 (Y i) (hpos i)).2).1 (by simp [Collatz.L5169.legal, h2])
    have hd := ((hgi _ hk7 (Y i) (hpos i)).1 hg)
    obtain ⟨X', Y', hX', hY', -, hF, -⟩ := hpo _ hk7 (Y i) (hpos i) hg
    rw [h2] at hY'
    have hY := Option.some.inj hY'
    rw [hF] at hY
    have hmul := Nat.div_mul_cancel hd
    have e : 2 ^ (k (i + 1) + 11) = 2048 * 2 ^ k (i + 1) := by
      rw [pow_add]
      ring
    have hF2 : Collatz.L5169.Fk (k (i + 1)) (Y i) * 2 ^ (k (i + 1) + 11) =
        3 ^ k (i + 1) * (Y i + 8) + 295 * 2 ^ k (i + 1) := hmul
    rw [hY]
    rw [e] at hF2 ⊢
    nlinarith [hF2]
  have htail : ∀ i, tail k ((Y 0 + 8 : ℕ) : ℚ_[2]) i = ((Y i + 8 : ℕ) : ℚ_[2]) := by
    intro i
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [tail, ih]
      symm
      rw [step_cast]
      exact_mod_cast hstep i
  have hseed : IsSeed k ((Y 0 + 8 : ℕ) : ℚ_[2]) := by
    intro i
    rw [htail]
    exact natCast_norm_le _
  exact ⟨Y 0 + 8, by omega, (seed_unique k hk _ hseed).symm⟩

theorem imp_realized (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) (m : ℕ) (hm : 0 < m)
    (hseed : seed k = (m : ℚ_[2])) : Realized k := by
  have hL : Collatz.L5169.statement := Collatz.L5169.claim
  obtain ⟨hlg, hgi, -, hpo, -, -⟩ := hL
  have hIs := seed_isSeed k hk
  -- integrality of the tails
  have hdvd : ∀ i, 2 ^ Mk k i ∣ 3 ^ Kk k i * m + 16679 * Pk k i := by
    intro i
    apply dvd_of_norm
    have h1 := hIs i
    rw [tail_closed, hseed, norm_div, norm_two_pow, div_le_iff₀ (by positivity)] at h1
    have e : (((3 ^ Kk k i * m + 16679 * Pk k i : ℕ)) : ℚ_[2]) =
        3 ^ Kk k i * (m : ℚ_[2]) + 16679 * (Pk k i : ℚ_[2]) := by push_cast; ring
    rw [e]
    linarith
  set Zn : ℕ → ℕ := fun i => (3 ^ Kk k i * m + 16679 * Pk k i) / 2 ^ Mk k i with hZn
  have hZmul : ∀ i, Zn i * 2 ^ Mk k i = 3 ^ Kk k i * m + 16679 * Pk k i :=
    fun i => Nat.div_mul_cancel (hdvd i)
  have hZtail : ∀ i, (Zn i : ℚ_[2]) = tail k (seed k) i := by
    intro i
    rw [tail_closed, hseed]
    have h2 : (2 : ℚ_[2]) ^ Mk k i ≠ 0 := pow_ne_zero _ two_ne_zero
    rw [eq_div_iff h2]
    exact_mod_cast hZmul i
  have hrec : ∀ i, Zn (i + 1) * 2 ^ (k (i + 1) + 11) = 3 ^ k (i + 1) * Zn i + 16679 * 2 ^ k (i + 1) := by
    intro i
    have h := hZtail (i + 1)
    rw [tail, ← hZtail i] at h
    exact (step_cast _ _ _).1 h
  have hm7 : 2 ^ 7 ∣ m := by
    apply dvd_of_norm
    have := norm_R k hk 0
    rw [R_zero, hseed] at this
    rw [this]
    have h7 := hk 1 le_rfl
    exact pow_le_pow_of_le_one (by norm_num) (by norm_num) h7
  have hZ0 : Zn 0 = m := by
    have h := hZtail 0
    rw [tail, hseed] at h
    exact_mod_cast h
  have hge : ∀ i, 9 ≤ Zn i := by
    intro i
    cases i with
    | zero =>
      rw [hZ0]
      obtain ⟨c, hc⟩ := hm7
      rcases c with _ | c
      · omega
      · omega
    | succ i =>
      have h := hrec i
      have e : 2 ^ (k (i + 1) + 11) = 2048 * 2 ^ k (i + 1) := by
        rw [pow_add]
        ring
      rw [e] at h
      have hp : 0 < 2 ^ k (i + 1) := by positivity
      by_contra hlt
      replace hlt := not_le.mp hlt
      have : Zn (i + 1) * 2048 * 2 ^ k (i + 1) < 16679 * 2 ^ k (i + 1) := by
        have : Zn (i + 1) * 2048 < 16679 := by omega
        exact Nat.mul_lt_mul_of_pos_right this hp
      nlinarith [Nat.zero_le (3 ^ k (i + 1) * Zn i)]
  refine ⟨fun i => Zn i - 8, fun i => by have := hge i; show 0 < Zn i - 8; omega, fun i => ?_⟩
  beta_reduce
  have hk7 := hk (i + 1) (by omega)
  have hY : ∀ j, Zn j - 8 + 8 = Zn j := fun j => by have := hge j; omega
  have hpos : 0 < Zn i - 8 := by have := hge i; omega
  have e : 2 ^ (k (i + 1) + 11) = 2048 * 2 ^ k (i + 1) := by
    rw [pow_add]
    ring
  have hd : 2 ^ (k (i + 1) + 11) ∣
      3 ^ k (i + 1) * (Zn i - 8 + 8) + 295 * 2 ^ k (i + 1) := by
    refine ⟨Zn (i + 1) - 8, ?_⟩
    have h := hrec i
    have h8 := hge (i + 1)
    rw [hY i]
    obtain ⟨c, hc⟩ : ∃ c, Zn (i + 1) = c + 8 := ⟨Zn (i + 1) - 8, by omega⟩
    rw [hc] at h
    rw [hc, Nat.add_sub_cancel]
    rw [e] at h ⊢
    nlinarith [h]
  have hg : Collatz.L5169.guard (k (i + 1)) (Zn i - 8) :=
    (hgi _ hk7 _ hpos).2 hd
  have hFk : Collatz.L5169.Fk (k (i + 1)) (Zn i - 8) = Zn (i + 1) - 8 := by
    unfold Collatz.L5169.Fk
    apply Nat.div_eq_of_eq_mul_left (by positivity)
    obtain ⟨c, hc⟩ : ∃ c, Zn (i + 1) = c + 8 := ⟨Zn (i + 1) - 8, by have := hge (i + 1); omega⟩
    have h := hrec i
    rw [hc] at h
    rw [hc, Nat.add_sub_cancel, hY i]
    rw [e] at h ⊢
    nlinarith [h]
  obtain ⟨X', Y', hX', hY', hXY, hF, -⟩ := hpo _ hk7 _ hpos hg
  rw [hFk] at hF
  subst hF
  exact ⟨by rw [hX', hXY], hY'⟩

theorem realized_iff (k : ℕ → ℕ) (hk : ∀ i, 1 ≤ i → 7 ≤ k i) :
    Realized k ↔ ∃ m : ℕ, 0 < m ∧ seed k = (m : ℚ_[2]) :=
  ⟨realized_imp k hk, fun ⟨m, hm, h⟩ => imp_realized k hk m hm h⟩

theorem codeSeed_proof : codeSeed := by
  intro k hk
  obtain ⟨h1, h2⟩ := codeSeed_proof_seed k hk
  exact ⟨h1, h2, realized_iff k hk⟩

/-! The single guarded step -/

theorem guard_step_int (k Y : ℕ) (hk : 7 ≤ k) (hY : 0 < Y) (hg : Collatz.L5169.guard k Y) :
    (Collatz.L5169.Fk k Y : ℤ) * 2 ^ (k + 11) = 3 ^ k * ((Y : ℤ) + 8) + 295 * 2 ^ k := by
  have hL : Collatz.L5169.statement := Collatz.L5169.claim
  obtain ⟨-, hgi, -, -, -, -⟩ := hL
  have hd := (hgi k hk Y hY).1 hg
  exact_mod_cast Nat.div_mul_cancel hd

theorem ternaryStep_proof : ternaryStep := by
  intro k hk Y hY hg
  have hF := guard_step_int k Y hk hY hg
  have hN : (2 : ℤ) ^ k * (2048 * ((Collatz.L5169.Fk k Y : ℤ) + 8) - 16679) =
      3 ^ k * ((Y : ℤ) + 8) := by
    have e : (2 : ℤ) ^ (k + 11) = 2048 * 2 ^ k := by
      rw [pow_add]
      ring
    rw [e] at hF
    linear_combination hF
  have hpos : 0 < 2048 * ((Collatz.L5169.Fk k Y : ℤ) + 8) - 16679 := by
    by_contra hle
    have h1 : (2 : ℤ) ^ k * (2048 * ((Collatz.L5169.Fk k Y : ℤ) + 8) - 16679) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by positivity) (not_lt.mp hle)
    have h2 : (0 : ℤ) < 3 ^ k * ((Y : ℤ) + 8) := by positivity
    linarith
  obtain ⟨N, hNe⟩ : ∃ N : ℕ, (N : ℤ) = 2048 * ((Collatz.L5169.Fk k Y : ℤ) + 8) - 16679 :=
    ⟨_, Int.toNat_of_nonneg hpos.le⟩
  rw [← hNe, padicValInt.of_nat]
  rw [← hNe] at hN hpos
  have hN' : 2 ^ k * N = 3 ^ k * (Y + 8) := by exact_mod_cast hN
  have hN0 : N ≠ 0 := by
    rintro rfl
    simp at hpos
  have hv := congrArg (padicValNat 3) hN'
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  rw [padicValNat.mul (by positivity) hN0, padicValNat.mul (by positivity) (by omega),
    padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd (p := 3) (n := 2 ^ k)
      (fun h => by have := Nat.Prime.dvd_of_dvd_pow (by norm_num) h; omega)] at hv
  omega

/-! The change of center -/

theorem v2_two_pow (n : ℕ) : padicValRat 2 ((2 : ℚ) ^ n) = n := by
  have : ((2 : ℚ) ^ n) = ((2 ^ n : ℕ) : ℚ) := by push_cast; ring
  rw [this, padicValRat.of_nat, padicValNat.prime_pow]

theorem v2_three_pow (n : ℕ) : padicValRat 2 ((3 : ℚ) ^ n) = 0 := by
  have : ((3 : ℚ) ^ n) = ((3 ^ n : ℕ) : ℚ) := by push_cast; ring
  rw [this, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd]
  · simp
  · intro h
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h
    omega

theorem v2_odd_nat (m : ℕ) (h : m % 2 = 1) : padicValRat 2 (m : ℚ) = 0 := by
  rw [padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by omega)]
  simp

theorem centerChange_proof : centerChange := by
  intro k hk Y hY hg hl
  have hF := guard_step_int k Y hk hY hg
  have hFq : ((Collatz.L5169.Fk k Y : ℕ) : ℚ) * 2 ^ (k + 11) =
      3 ^ k * ((Y : ℚ) + 8) + 295 * 2 ^ k := by exact_mod_cast hF
  -- the denominator `3^k - 2^(k+11)` is an odd integer
  have hdodd : Odd ((3 : ℤ) ^ k - 2 ^ (k + 11)) :=
    Odd.sub_even (Odd.pow (by decide)) (Even.pow_of_ne_zero (by decide) (by omega))
  have hdv : padicValRat 2 (((3 : ℤ) ^ k - 2 ^ (k + 11) : ℤ) : ℚ) = 0 := by
    rw [padicValRat.of_int, padicValInt.eq_zero_of_not_dvd]
    · rfl
    · rw [Nat.cast_ofNat, ← even_iff_two_dvd]
      exact Int.not_even_iff_odd.2 hdodd
  have hd0 : (3 : ℚ) ^ k - 2 ^ (k + 11) ≠ 0 := by
    intro h
    have h' : (((3 : ℤ) ^ k - 2 ^ (k + 11) : ℤ) : ℚ) = 0 := by push_cast; exact h
    have := Int.cast_eq_zero.1 h'
    rw [this] at hdodd
    exact absurd hdodd (by decide)
  have hdv' : padicValRat 2 ((3 : ℚ) ^ k - 2 ^ (k + 11)) = 0 := by
    have h' : (((3 : ℤ) ^ k - 2 ^ (k + 11) : ℤ) : ℚ) = (3 : ℚ) ^ k - 2 ^ (k + 11) := by
      push_cast; ring
    rwa [h'] at hdv
  have h3 : (3 : ℚ) ^ k ≠ 0 := by positivity
  have h2 : (2 : ℚ) ^ k ≠ 0 := by positivity
  have hid : (Y : ℚ) - ystar k = 2 ^ (k + 11) / 3 ^ k *
      (((Collatz.L5169.Fk k Y : ℕ) : ℚ) + 8 + 16679 * 2 ^ k / (3 ^ k - 2 ^ (k + 11))) := by
    unfold ystar
    field_simp
    have e : (2 : ℚ) ^ (k + 11) = 2048 * 2 ^ k := by rw [pow_add]; ring
    linear_combination (-((3 : ℚ) ^ k - 2 ^ (k + 11))) * hFq + 8 * 2 ^ (k + 11) * e
  -- valuations of the two summands
  have hq1 : padicValRat 2 (((Collatz.L5169.Fk k Y : ℕ) : ℚ) + 8) =
      (padicValNat 2 (Collatz.L5169.Fk k Y + 8) : ℤ) := by
    have : ((Collatz.L5169.Fk k Y : ℕ) : ℚ) + 8 = ((Collatz.L5169.Fk k Y + 8 : ℕ) : ℚ) := by
      push_cast; ring
    rw [this, padicValRat.of_nat]
  have hq1ne : ((Collatz.L5169.Fk k Y : ℕ) : ℚ) + 8 ≠ 0 := by positivity
  have hq2 : padicValRat 2 (16679 * 2 ^ k / ((3 : ℚ) ^ k - 2 ^ (k + 11))) = k := by
    have h16 : padicValRat 2 (16679 : ℚ) = 0 := by
      have := v2_odd_nat 16679 (by norm_num)
      simpa using this
    rw [padicValRat.div (by positivity) hd0, padicValRat.mul (by positivity) h2, hdv',
      v2_two_pow]
    rw [h16]
    simp
  have hq2ne : (16679 : ℚ) * 2 ^ k / ((3 : ℚ) ^ k - 2 ^ (k + 11)) ≠ 0 := by positivity
  have hne : padicValRat 2 (((Collatz.L5169.Fk k Y : ℕ) : ℚ) + 8) ≠
      padicValRat 2 (16679 * 2 ^ k / ((3 : ℚ) ^ k - 2 ^ (k + 11))) := by
    rw [hq1, hq2]
    intro h
    exact hl (by exact_mod_cast h)
  have hsum : ((Collatz.L5169.Fk k Y : ℕ) : ℚ) + 8 + 16679 * 2 ^ k / (3 ^ k - 2 ^ (k + 11)) ≠ 0 := by
    intro h
    apply hne
    have : ((Collatz.L5169.Fk k Y : ℕ) : ℚ) + 8 =
        -(16679 * 2 ^ k / ((3 : ℚ) ^ k - 2 ^ (k + 11))) := by linarith
    rw [this, padicValRat.neg]
  have hmin := padicValRat.add_eq_min (p := 2) hsum hq1ne hq2ne hne
  rw [hid, padicValRat.mul (by positivity) hsum, hmin,
    padicValRat.div (by positivity) h3, v2_two_pow, v2_three_pow, hq1, hq2]
  push_cast
  omega

theorem claim : statement :=
  ⟨codeSeed_proof, ternaryStep_proof, centerChange_proof⟩

end Collatz.L5172
