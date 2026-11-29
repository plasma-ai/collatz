/-
Collatz/G1Tower/L3981_TwoPrimeCompletePrice/Proof.lean -- proof of claim L3981.

Wiki claim: wiki/theory/g1_tower/L3981_two_prime_complete_price (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Two-adic source: the tail `27 ξ + α_k = -C c₀ r^E q^binom(2k,2) z₀^(2k) (1+e)`
  with `v₂(e) ≥ 28+10k` (`tail_exact`), whence `v₂(A_k(ξ)) ≥ 20k²+67k+11`
  (`norm_A_xi_le`) and `v₂(α_k) = 0` (`v2_alpha`).
* Ternary head: `λ^binom(k,2) A_k(X)/(K ρ^k) = 1 + d u^k + t v^k (z_c + z_x X)`
  with `z_c ≈ 3-ε_(k-1)` to `3^-(6k+10)` (`head_expansion`), and
  `v₃(α_k) = -(16k²+37k)` (`v3_alpha`).
* Faces: permutation-sum bounds on the expansion of `D` give `k2 = pS`,
  `eta3 ≥ 0` and `eta2 ≥ 0` (`faces_k2`, `faces_eta3`, `faces_eta2`,
  `Hval_eq`).
* Uniform price: the leading coefficient `27^N det G`, a Vandermonde
  determinant and the cubic bound (`price_ineq`).
* Critical binary face: ultrametric perturbation of the Thue-Morse matrix
  (`critical_binary`).
* Critical ternary face: an abstract ultrametric Schur complement for
  Hankel determinants (`schur_abs`), applied to `ℚ` and to `ℚ[X]` with the
  3-adic Gauss norm (`ternary_face`).
* The exact two-prime coefficient is elementary case analysis (`fcoef_max`).
-/
import Collatz.G1Tower.L3981_TwoPrimeCompletePrice.Statement
import Collatz.G1Tower.L3969_BoundedDefectCoefficientLift.Proof
import Mathlib

namespace Collatz.L3981

open Polynomial
/-! Shared constants of the ternary head expansion (all rational). -/

/-- `K = C c₁ q / z₁`. -/
def Kc : ℚ := Csrc * L3969.c₁ * L3969.q / L3969.z₁

/-- `ρ = r z₁² / q`. -/
def rhoc : ℚ := L3969.r * L3969.z₁ ^ 2 / L3969.q

/-- `u = (z₀/z₁)²`. -/
def uc : ℚ := (L3969.z₀ / L3969.z₁) ^ 2

/-- `d = c₀ z₁ / (c₁ z₀)`. -/
def dc : ℚ := L3969.c₀ * L3969.z₁ / (L3969.c₁ * L3969.z₀)

/-- `v = q^-2`. -/
def vc : ℚ := (L3969.q ^ 2)⁻¹

/-- `t = q² / (3 r z₁)`. -/
def tc : ℚ := L3969.q ^ 2 / (3 * L3969.r * L3969.z₁)

/-! ### Part G1: two-adic source facts -/

namespace G1

lemma tm_two_mul (n : ℕ) : tm (2 * n) = tm n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [tm]
  · unfold tm
    rw [Nat.digits_def' (by norm_num) (by omega)]
    simp [Nat.mul_mod_right]

lemma tm_two_mul_add_one (n : ℕ) : tm (2 * n + 1) = (tm n + 1) % 2 := by
  unfold tm
  rw [Nat.digits_def' (by norm_num) (by omega)]
  have h1 : (2 * n + 1) % 2 = 1 := by omega
  have h2 : (2 * n + 1) / 2 = n := by omega
  rw [h1, h2, List.sum_cons]
  omega

lemma tm_le_one (n : ℕ) : tm n ≤ 1 := by
  unfold tm; omega

lemma E_tm_odd (k : ℕ) : L3969.E tm (2 * k + 1) = k + 1 := by
  induction k with
  | zero => simp [L3969.E, Finset.sum_range_succ, tm]
  | succ k ih =>
    rw [show 2 * (k + 1) + 1 = (2 * k + 1) + 1 + 1 by ring, L3969.E_succ, L3969.E_succ, ih,
      show 2 * k + 1 + 1 = 2 * (k + 1) by ring,
      tm_two_mul, tm_two_mul_add_one]
    have := tm_le_one (k + 1)
    omega

lemma E_tm_two_mul (k : ℕ) : L3969.E tm (2 * k) = k + tm k := by
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp [L3969.E, tm]
  · obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
    rw [show 2 * (j + 1) = (2 * j + 1) + 1 by ring, L3969.E_succ, E_tm_odd,
      show 2 * j + 1 + 1 = 2 * (j + 1) by ring, tm_two_mul]

lemma v2_c₀ : padicValRat 2 L3969.c₀ = 0 := by
  have : padicValRat 2 ((-51 : ℚ) / 5) = 0 := by
    rw [padicValRat.div (by norm_num) (by norm_num), padicValRat.neg]
    have h51 := L3969.v2_odd 51 (by norm_num)
    have h5 := L3969.v2_odd 5 (by norm_num)
    simp only [Nat.cast_ofNat] at h51 h5
    rw [h51, h5]; simp
  simpa [L3969.c₀] using this

lemma c₀_ne : L3969.c₀ ≠ 0 := by unfold L3969.c₀; norm_num

lemma norm_c₀ : ‖(L3969.c₀ : ℚ_[2])‖ = 1 := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero c₀_ne, v2_c₀]
  simp

lemma norm_c₁_le : ‖(L3969.c₁ : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 28 := by
  have h := L3969.norm_rat_le (56 * 32 ^ 5) (5 * 27 ^ 5) (by norm_num) 28 (by norm_num)
  have e : L3969.c₁ = ((56 * 32 ^ 5 : ℤ) : ℚ) / ((5 * 27 ^ 5 : ℕ) : ℚ) := by
    unfold L3969.c₁; push_cast; norm_num
  rw [e]
  simpa using h

lemma norm_R_pow_le (n : ℕ) :
    ‖((32 / 27 : ℚ) : ℚ_[2]) ^ n‖ ≤ (1 / 2 : ℝ) ^ (5 * n) := by
  rw [norm_pow, pow_mul]
  exact pow_le_pow_left₀ (norm_nonneg _) (by
    simpa using (L3969.norm_R_padic : ‖((32 / 27 : ℚ) : ℚ_[2])‖ ≤ 1 / 32).trans
      (by norm_num : (1 / 32 : ℝ) ≤ (1 / 2) ^ 5)) n

lemma AA_add (ε : ℕ → ℕ) (m i : ℕ) :
    L3969.AA ε (m + i) = L3969.AA ε m * ∏ l ∈ Finset.range i, L3969.ρ ε (m + l) := by
  induction i with
  | zero => simp
  | succ i ih => rw [← add_assoc, L3969.AA_succ, ih, Finset.prod_range_succ]; ring

lemma tail_tsum (m : ℕ) :
    ∑' i, (L3969.f tm (i + m) : ℚ_[2]) = (L3969.AA tm m : ℚ_[2]) * L3969.τ tm m := by
  unfold L3969.τ
  rw [← tsum_mul_left]
  refine tsum_congr (fun i => ?_)
  rw [add_comm i m, L3969.f_eq_AA, AA_add]
  unfold L3969.tt
  push_cast
  ring

lemma split_xi (k : ℕ) : 27 * ξ + (alpha k : ℚ_[2]) =
    -((Csrc : ℚ_[2]) * ((L3969.AA tm (2 * k) : ℚ_[2]) * L3969.τ tm (2 * k))) := by
  have hs := (L3969.summable_f (ε := tm)).sum_add_tsum_nat_add (2 * k)
  rw [tail_tsum] at hs
  unfold ξ L3969.ξ alpha Csrc
  rw [← hs]
  push_cast
  ring

lemma exists_e (k : ℕ) : ∃ e : ℚ_[2],
    L3969.τ tm (2 * k) = (L3969.c₀ : ℚ_[2]) * (1 + e) ∧
    ‖e‖ ≤ (1 / 2 : ℝ) ^ (28 + 10 * k) := by
  have hc : (L3969.c₀ : ℚ_[2]) ≠ 0 := by
    intro h; have := norm_c₀; rw [h] at this; simp at this
  refine ⟨(L3969.τ tm (2 * k) - L3969.c₀) / L3969.c₀, ?_, ?_⟩
  · field_simp; ring
  · have hτ := L3969.τ_rec tm (2 * k)
    have hg : (L3969.g (2 * k) : ℚ_[2]) =
        L3969.c₀ + L3969.c₁ * ((32 / 27 : ℚ) : ℚ_[2]) ^ (2 * k) := by
      unfold L3969.g; push_cast; ring
    have hρ : ‖(L3969.ρ tm (2 * k) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ (28 + 10 * k) := by
      have hpos : 0 < L3969.ρ tm (2 * k) := by
        have := L3969.r_pos; have := L3969.q_pos; have := L3969.z₀_pos
        unfold L3969.ρ; positivity
      have hv : padicValRat 2 (L3969.ρ tm (2 * k)) =
          ((tm (2 * k + 1) + 38 + 10 * (2 * k) : ℕ) : ℤ) := by
        have hr := L3969.r_pos; have hq := L3969.q_pos; have hz := L3969.z₀_pos
        unfold L3969.ρ
        rw [padicValRat.mul (by positivity) (by positivity),
          padicValRat.mul (by positivity) (by positivity),
          L3969.v2_pow' _ hr.ne', L3969.v2_pow' _ hq.ne', L3969.v2_r, L3969.v2_q, L3969.v2_z₀]
        push_cast; ring
      exact L3969.norm_ratCast_le_of_val _ hpos.ne' _ (by rw [hv]; push_cast; omega)
    have h1 : ‖(L3969.c₁ : ℚ_[2]) * ((32 / 27 : ℚ) : ℚ_[2]) ^ (2 * k)‖ ≤
        (1 / 2 : ℝ) ^ (28 + 10 * k) := by
      rw [norm_mul, pow_add]
      refine mul_le_mul norm_c₁_le ?_ (norm_nonneg _) (by positivity)
      have := norm_R_pow_le (2 * k)
      rwa [show 5 * (2 * k) = 10 * k by ring] at this
    have h2 : ‖(L3969.ρ tm (2 * k) : ℚ_[2]) * L3969.τ tm (2 * k + 1)‖ ≤
        (1 / 2 : ℝ) ^ (28 + 10 * k) := by
      rw [norm_mul]
      calc ‖(L3969.ρ tm (2 * k) : ℚ_[2])‖ * ‖L3969.τ tm (2 * k + 1)‖
          ≤ (1 / 2 : ℝ) ^ (28 + 10 * k) * 1 :=
            mul_le_mul hρ (L3969.norm_τ_le _ _) (norm_nonneg _) (by positivity)
        _ = _ := by ring
    have h3 : L3969.τ tm (2 * k) - L3969.c₀ =
        L3969.c₁ * ((32 / 27 : ℚ) : ℚ_[2]) ^ (2 * k) +
          (L3969.ρ tm (2 * k) : ℚ_[2]) * L3969.τ tm (2 * k + 1) := by
      rw [hτ, hg]; ring
    rw [norm_div, norm_c₀, div_one, h3]
    exact (IsUltrametricDist.norm_add_le_max _ _).trans (max_le h1 h2)

end G1

theorem E_tm_two_mul (k : ℕ) : L3969.E tm (2 * k) = k + tm k := G1.E_tm_two_mul k

theorem tm_le_one (n : ℕ) : tm n ≤ 1 := G1.tm_le_one n

/-- The tail: `27 ξ + α_k = -C c₀ r^E_(2k) q^binom(2k,2) z₀^(2k) (1 + e)`, `‖e‖ ≤ 2^-(28+10k)`. -/
theorem tail_exact (k : ℕ) : ∃ e : ℚ_[2],
    27 * ξ + (alpha k : ℚ_[2]) =
      ((-Csrc * L3969.c₀ * L3969.r ^ L3969.E tm (2 * k) * L3969.q ^ (2 * k).choose 2 *
        L3969.z₀ ^ (2 * k) : ℚ) : ℚ_[2]) * (1 + e) ∧
    ‖e‖ ≤ (1 / 2 : ℝ) ^ (28 + 10 * k) := by
  obtain ⟨e, he, hn⟩ := G1.exists_e k
  refine ⟨e, ?_, hn⟩
  rw [G1.split_xi, he]
  unfold L3969.AA
  push_cast
  ring

theorem v2_alpha (k : ℕ) : padicValRat 2 (alpha k) = 0 := by
  have hS : ‖((∑ n ∈ Finset.range (2 * k), L3969.f tm n : ℚ) : ℚ_[2])‖ ≤ 1 := by
    push_cast
    refine IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg zero_le_one (fun n _ => ?_)
    exact (L3969.norm_f_le (ε := tm) n).trans (pow_le_one₀ (by norm_num) (by norm_num))
  have hC : ‖(Csrc : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 11 := by
    have hr := L3969.r_pos
    have hpos : 0 < Csrc := by unfold Csrc; positivity
    have hv : padicValRat 2 Csrc = 11 := by
      unfold Csrc
      rw [padicValRat.mul (by norm_num) (by positivity), L3969.v2_pow' _ hr.ne', L3969.v2_r]
      have := L3969.v2_pow2_div 4 0
      simp only [pow_zero, div_one] at this
      rw [show (16 : ℚ) = 2 ^ 4 by norm_num, this]
      norm_num
    exact L3969.norm_ratCast_le_of_val _ hpos.ne' 11 (by rw [hv]; norm_num)
  have h35 : ‖((35 : ℚ) : ℚ_[2])‖ = 1 := by
    rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero (by norm_num)]
    have := L3969.v2_odd 35 (by norm_num)
    simp only [Nat.cast_ofNat] at this
    rw [this]; simp
  have hlt : ‖((Csrc * ∑ n ∈ Finset.range (2 * k), L3969.f tm n : ℚ) : ℚ_[2])‖ <
      ‖((35 : ℚ) : ℚ_[2])‖ := by
    rw [h35]
    push_cast at hS ⊢
    rw [norm_mul]
    calc ‖(Csrc : ℚ_[2])‖ * ‖(∑ n ∈ Finset.range (2 * k), (L3969.f tm n : ℚ_[2]))‖
        ≤ (1 / 2 : ℝ) ^ 11 * 1 := mul_le_mul hC hS (norm_nonneg _) (by positivity)
      _ < 1 := by norm_num
  have hn : ‖(alpha k : ℚ_[2])‖ = 1 := by
    have h35' : ‖(35 : ℚ_[2])‖ = 1 := by simpa using h35
    have := IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm
      (x := (35 : ℚ_[2]))
      (y := ((Csrc * ∑ n ∈ Finset.range (2 * k), L3969.f tm n : ℚ) : ℚ_[2]))
      (ne_of_gt (by simpa using hlt))
    unfold alpha
    push_cast at this hlt ⊢
    rw [this, h35']
    exact max_eq_left (by rw [h35'] at hlt; simpa using hlt.le)
  have hne : alpha k ≠ 0 := by
    intro h; rw [h] at hn; simp at hn
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero hne] at hn
  have h2 : ((2 : ℕ) : ℚ) ^ (-padicValRat 2 (alpha k)) = 1 := by
    exact_mod_cast hn
  have := (zpow_eq_one_iff_right₀ (by norm_num) (by norm_num)).mp h2
  omega

/-- The lower bound `v₂(A_k(ξ)) ≥ 20k²+67k+11`. -/
theorem norm_A_xi_le (k : ℕ) :
    ‖aeval ξ (A k)‖ ≤ (1 / 2 : ℝ) ^ (20 * k ^ 2 + 67 * k + 11) := by
  obtain ⟨e, he, hn⟩ := tail_exact k
  have hA : aeval ξ (A k) = 27 * ξ + (alpha k : ℚ_[2]) := by simp [A]
  have hr := L3969.r_pos; have hq := L3969.q_pos; have hz := L3969.z₀_pos
  have hpos : 0 < -Csrc * L3969.c₀ * L3969.r ^ L3969.E tm (2 * k) * L3969.q ^ (2 * k).choose 2 *
      L3969.z₀ ^ (2 * k) := by
    have : 0 < Csrc := by unfold Csrc; positivity
    have h : 0 < -L3969.c₀ := by unfold L3969.c₀; norm_num
    rw [show -Csrc * L3969.c₀ = Csrc * -L3969.c₀ by ring]
    exact mul_pos (mul_pos (mul_pos (mul_pos this h) (by positivity)) (by positivity))
      (by positivity)
  have hv : padicValRat 2 (-Csrc * L3969.c₀ * L3969.r ^ L3969.E tm (2 * k) *
      L3969.q ^ (2 * k).choose 2 * L3969.z₀ ^ (2 * k)) =
      ((20 * k ^ 2 + 67 * k + 11 + tm k : ℕ) : ℤ) := by
    have hC : 0 < Csrc := by unfold Csrc; positivity
    have hc : 0 < -L3969.c₀ := by unfold L3969.c₀; norm_num
    have hvC : padicValRat 2 Csrc = 11 := by
      unfold Csrc
      rw [padicValRat.mul (by norm_num) (by positivity), L3969.v2_pow' _ hr.ne', L3969.v2_r]
      have := L3969.v2_pow2_div 4 0
      simp only [pow_zero, div_one] at this
      rw [show (16 : ℚ) = 2 ^ 4 by norm_num, this]
      norm_num
    have hvc : padicValRat 2 (-L3969.c₀) = 0 := by
      rw [padicValRat.neg]; exact G1.v2_c₀
    have e1 : -Csrc * L3969.c₀ = Csrc * -L3969.c₀ := by ring
    have hch2 : (2 * k).choose 2 = k * (2 * k - 1) := by
      rcases Nat.eq_zero_or_pos k with rfl | hk
      · simp
      · rw [Nat.choose_two_right]
        obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
        rw [show 2 * (j + 1) - 1 = 2 * j + 1 by omega,
          show 2 * (j + 1) * (2 * j + 1) = 2 * ((j + 1) * (2 * j + 1)) by ring]
        omega
    rw [e1, padicValRat.mul (by positivity) (by positivity),
      padicValRat.mul (by positivity) (by positivity),
      padicValRat.mul (by positivity) (by positivity),
      padicValRat.mul (by positivity) (by positivity),
      L3969.v2_pow' _ hr.ne', L3969.v2_pow' _ hq.ne', L3969.v2_pow' _ hz.ne', hvC, hvc,
      L3969.v2_r, L3969.v2_q, L3969.v2_z₀, E_tm_two_mul, hch2]
    rcases Nat.eq_zero_or_pos k with rfl | hk
    · simp
    · obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
      rw [show 2 * (j + 1) - 1 = 2 * j + 1 by omega]
      push_cast
      ring
  have hP := L3969.norm_ratCast_le_of_val _ hpos.ne' (20 * k ^ 2 + 67 * k + 11)
    (by rw [hv]; push_cast; omega)
  have h1e : ‖1 + e‖ ≤ 1 := by
    refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le (by simp) ?_)
    exact hn.trans (pow_le_one₀ (by norm_num) (by norm_num))
  rw [hA, he, norm_mul]
  calc _ ≤ (1 / 2 : ℝ) ^ (20 * k ^ 2 + 67 * k + 11) * 1 :=
        mul_le_mul hP h1e (norm_nonneg _) (by positivity)
    _ = _ := by ring

namespace G6

/-- The `3`-adic absolute value on `ℚ`. -/
noncomputable def av : AbsoluteValue ℚ ℝ := Rat.AbsoluteValue.padic 3

lemma av_nat_of_not_dvd {n : ℕ} (h : ¬ 3 ∣ n) : av n = 1 := by
  have := (padicNorm.nat_eq_one_iff (p := 3) n).mpr h
  show ((padicNorm 3 n : ℚ) : ℝ) = 1
  rw [this]; simp

lemma av_two : av 2 = 1 := by exact_mod_cast av_nat_of_not_dvd (n := 2) (by norm_num)

lemma av_three : av 3 = 1 / 3 := by
  have := padicNorm.padicNorm_p_of_prime (p := 3)
  show ((padicNorm 3 ((3 : ℕ) : ℚ) : ℚ) : ℝ) = 1 / 3
  rw [this]; norm_num

lemma av_five : av 5 = 1 := by exact_mod_cast av_nat_of_not_dvd (n := 5) (by norm_num)

lemma av_seven : av 7 = 1 := by exact_mod_cast av_nat_of_not_dvd (n := 7) (by norm_num)

lemma av_seventeen : av 17 = 1 := by exact_mod_cast av_nat_of_not_dvd (n := 17) (by norm_num)

lemma av_add_le (x y : ℚ) : av (x + y) ≤ max (av x) (av y) := by
  simp only [av, Rat.AbsoluteValue.padic_eq_padicNorm]
  exact_mod_cast padicNorm.nonarchimedean

lemma av_sum_le {s : Finset ℕ} (F : ℕ → ℚ) {B : ℝ} (hB : 0 ≤ B)
    (h : ∀ i ∈ s, av (F i) ≤ B) : av (∑ i ∈ s, F i) ≤ B := by
  induction s using Finset.induction_on with
  | empty => simpa using hB
  | insert a s ha ih =>
    rw [Finset.sum_insert ha]
    exact (av_add_le _ _).trans (max_le (h a (Finset.mem_insert_self _ _))
      (ih fun i hi => h i (Finset.mem_insert_of_mem hi)))

lemma av_eq_zpow {x : ℚ} (hx : x ≠ 0) : av x = (3 : ℝ) ^ (-padicValRat 3 x) := by
  simp only [av, Rat.AbsoluteValue.padic_eq_padicNorm]
  rw [padicNorm.eq_zpow_of_nonzero hx]
  push_cast; rfl

lemma av_r : av L3969.r = 3 := by
  rw [L3969.r, map_div₀, av_two, av_three]; norm_num

lemma av_q : av L3969.q = 3 ^ 8 := by
  have h2 : av ((2 : ℚ) ^ 10) = 1 := by rw [map_pow, av_two]; simp
  have h3 : av ((3 : ℚ) ^ 8) = (1 / 3) ^ 8 := by rw [map_pow, av_three]
  rw [L3969.q, map_div₀, h2, h3]; norm_num

lemma av_z₀ : av L3969.z₀ = 3 ^ 27 := by
  have h2 : av ((2 : ℚ) ^ 38) = 1 := by rw [map_pow, av_two]; simp
  have h3 : av ((3 : ℚ) ^ 27) = (1 / 3) ^ 27 := by rw [map_pow, av_three]
  rw [L3969.z₀, map_div₀, h2, h3]; norm_num

lemma av_z₁ : av L3969.z₁ = 3 ^ 30 := by
  have h2 : av ((32 : ℚ) / 27) = 3 ^ 3 := by
    have h32 : av ((2 : ℚ) ^ 5) = 1 := by rw [map_pow, av_two]; simp
    have h27 : av ((3 : ℚ) ^ 3) = (1 / 3) ^ 3 := by rw [map_pow, av_three]
    have : (32 : ℚ) / 27 = 2 ^ 5 / 3 ^ 3 := by norm_num
    rw [this, map_div₀, h32, h27]; norm_num
  rw [L3969.z₁, map_mul, h2, av_z₀]; norm_num

lemma av_c₀ : av L3969.c₀ = 1 / 3 := by
  have : L3969.c₀ = -(3 * 17 / 5) := by norm_num [L3969.c₀]
  rw [this, AbsoluteValue.map_neg, map_div₀, map_mul]
  rw [av_three, av_five, av_seventeen]; norm_num

lemma av_c₁ : av L3969.c₁ = 3 ^ 15 := by
  have h2 : av ((32 : ℚ) / 27) = 3 ^ 3 := by
    have h32 : av ((2 : ℚ) ^ 5) = 1 := by rw [map_pow, av_two]; simp
    have h27 : av ((3 : ℚ) ^ 3) = (1 / 3) ^ 3 := by rw [map_pow, av_three]
    have : (32 : ℚ) / 27 = 2 ^ 5 / 3 ^ 3 := by norm_num
    rw [this, map_div₀, h32, h27]; norm_num
  have h56 : av (56 : ℚ) = 1 := by
    have : (56 : ℚ) = 2 ^ 3 * 7 := by norm_num
    rw [this, map_mul, map_pow, av_two, av_seven]; simp
  rw [L3969.c₁, map_mul, map_pow, h2, map_div₀, h56, av_five]; norm_num

lemma av_Csrc : av Csrc = 3 ^ 7 := by
  have h16 : av (16 : ℚ) = 1 := by
    have : (16 : ℚ) = 2 ^ 4 := by norm_num
    rw [this, map_pow, av_two]; simp
  rw [Csrc, map_mul, map_pow, av_r, h16]; norm_num

lemma av_lam : av (lam (-40) 32) = (1 / 3) ^ 32 := by
  have h2 : av ((2 : ℚ) ^ (-40 : ℤ)) = 1 := by rw [map_zpow₀, av_two]; simp
  have h3 : av ((3 : ℚ) ^ (32 : ℤ)) = (1 / 3) ^ 32 := by
    rw [map_zpow₀, av_three]; norm_num
  rw [lam, map_mul, h2, h3]; norm_num

lemma av_Kc : av Kc = 1 := by
  rw [Kc, map_div₀, map_mul, map_mul, av_Csrc, av_c₁, av_q, av_z₁]; norm_num

lemma av_rhoc : av rhoc = 3 ^ 53 := by
  rw [rhoc, map_div₀, map_mul, map_pow, av_r, av_z₁, av_q]; norm_num

lemma av_uc : av uc = (1 / 3) ^ 6 := by
  rw [uc, map_pow, map_div₀, av_z₀, av_z₁]; norm_num

lemma av_dc : av dc = (1 / 3) ^ 13 := by
  rw [dc, map_div₀, map_mul, map_mul, av_c₀, av_c₁, av_z₀, av_z₁]; norm_num

lemma av_vc : av vc = (1 / 3) ^ 16 := by
  rw [vc, map_inv₀, map_pow, av_q]; norm_num

lemma av_tc : av tc = (1 / 3) ^ 14 := by
  rw [tc, map_div₀, map_mul, map_mul, map_pow, av_q, av_three, av_r, av_z₁]; norm_num

/-! ### Thue-Morse facts -/

lemma tm_le_one' (n : ℕ) : tm n ≤ 1 := by
  unfold tm; omega

lemma tm_two_mul (n : ℕ) : tm (2 * n) = tm n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp
  · unfold tm
    rw [Nat.digits_def' (by norm_num) (by omega)]
    simp [Nat.mul_mod_right]

lemma tm_two_mul_add_one (n : ℕ) : tm (2 * n + 1) + tm n = 1 := by
  unfold tm
  rw [Nat.digits_def' (by norm_num) (by omega)]
  have h1 : (2 * n + 1) % 2 = 1 := by omega
  have h2 : (2 * n + 1) / 2 = n := by omega
  rw [h1, h2]
  simp only [List.sum_cons]
  omega

lemma E_succ (n : ℕ) : L3969.E tm (n + 1) = L3969.E tm n + tm (n + 1) := by
  simp [L3969.E, Finset.sum_range_succ]

lemma E_zero : L3969.E tm 0 = 0 := by
  simp [L3969.E, tm]

lemma E_odd (j : ℕ) : L3969.E tm (2 * j + 1) = j + 1 := by
  induction j with
  | zero => rw [E_succ, E_zero]; simp [tm]
  | succ i ih =>
    have h1 : 2 * (i + 1) + 1 = (2 * i + 1) + 1 + 1 := by ring
    rw [h1, E_succ, E_succ, ih]
    have a1 := tm_two_mul (i + 1)
    have a2 := tm_two_mul_add_one (i + 1)
    have e1 : 2 * i + 1 + 1 = 2 * (i + 1) := by ring
    rw [e1]; omega

lemma E_even (j : ℕ) : L3969.E tm (2 * j) = j + tm j := by
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · simp [E_zero, tm]
  · obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
    have e1 : 2 * (i + 1) = (2 * i + 1) + 1 := by ring
    rw [e1, E_succ, E_odd, ← e1, tm_two_mul]

lemma E_le (n : ℕ) : L3969.E tm n ≤ n + 1 := by
  induction n with
  | zero => rw [E_zero]; omega
  | succ i ih => rw [E_succ]; have := tm_le_one' (i + 1); omega

/-! ### Binomial exponents -/

lemma choose_two_aux (n : ℕ) : 2 * n.choose 2 + n = n ^ 2 := by
  induction n with
  | zero => simp
  | succ i ih =>
    rw [Nat.choose_succ_succ', Nat.choose_one_right]
    nlinarith [ih]

lemma choose_a (j : ℕ) : (2 * j + 1).choose 2 = 2 * j ^ 2 + j := by
  have := choose_two_aux (2 * j + 1); nlinarith [this]

lemma choose_b (j : ℕ) : 4 * (j + 1).choose 2 = 2 * j ^ 2 + 2 * j := by
  have := choose_two_aux (j + 1); nlinarith [this]

lemma choose_c (j : ℕ) : (2 * j).choose 2 + j = 2 * j ^ 2 := by
  have := choose_two_aux (2 * j); nlinarith [this]

/-! ### Exact top terms -/

lemma ident1 (q r z c Cs : ℚ) (hq : q ≠ 0) (hr : r ≠ 0) (hz : z ≠ 0) (hc : c ≠ 0)
    (hC : Cs ≠ 0) (j : ℕ) :
    Cs * (r ^ (j + 1) * q ^ (2 * j + 1).choose 2 * (c * z ^ (2 * j + 1))) *
      (((q ^ 4)⁻¹) ^ (j + 1).choose 2 / ((Cs * c * q / z) * (r * z ^ 2 / q) ^ (j + 1))) = 1 := by
  rw [choose_a, inv_pow, ← pow_mul, choose_b]
  simp only [div_pow, mul_pow, ← pow_mul]
  field_simp
  ring

lemma ident2 (q r z₀ z₁ c₀ c₁ Cs : ℚ) (hq : q ≠ 0) (hr : r ≠ 0) (hz₀ : z₀ ≠ 0) (hz₁ : z₁ ≠ 0)
    (hc₀ : c₀ ≠ 0) (hc₁ : c₁ ≠ 0) (hC : Cs ≠ 0) (j : ℕ) :
    Cs * (r ^ (j + 1) * q ^ (2 * j + 1).choose 2 * (c₀ * z₀ ^ (2 * j + 1))) *
      (((q ^ 4)⁻¹) ^ (j + 1).choose 2 / ((Cs * c₁ * q / z₁) * (r * z₁ ^ 2 / q) ^ (j + 1))) =
      c₀ * z₁ / (c₁ * z₀) * ((z₀ / z₁) ^ 2) ^ (j + 1) := by
  rw [choose_a, inv_pow, ← pow_mul, choose_b]
  simp only [div_pow, mul_pow, ← pow_mul]
  field_simp
  ring

lemma ident3 (q r z c Cs : ℚ) (hq : q ≠ 0) (hr : r ≠ 0) (hz : z ≠ 0) (hc : c ≠ 0)
    (hC : Cs ≠ 0) (j e : ℕ) :
    Cs * (r ^ (j + e) * q ^ (2 * j).choose 2 * (c * z ^ (2 * j))) *
      (((q ^ 4)⁻¹) ^ (j + 1).choose 2 / ((Cs * c * q / z) * (r * z ^ 2 / q) ^ (j + 1))) =
      q ^ 2 / (3 * r * z) * ((q ^ 2)⁻¹) ^ (j + 1) * (3 * r ^ e) := by
  have hC' : q ^ (2 * j).choose 2 = q ^ (2 * j ^ 2) / q ^ j := by
    rw [eq_div_iff (pow_ne_zero _ hq), ← pow_add, choose_c]
  rw [hC', inv_pow, ← pow_mul, choose_b, inv_pow, ← pow_mul]
  simp only [div_pow, mul_pow, ← pow_mul]
  field_simp
  ring

/-! ### The source terms and the prefactor -/

/-- The `c₀` part of `f_n`. -/
def F0 (n : ℕ) : ℚ := L3969.r ^ L3969.E tm n * L3969.q ^ n.choose 2 * (L3969.c₀ * L3969.z₀ ^ n)

/-- The `c₁` part of `f_n`. -/
def F1 (n : ℕ) : ℚ := L3969.r ^ L3969.E tm n * L3969.q ^ n.choose 2 * (L3969.c₁ * L3969.z₁ ^ n)

lemma f_split (n : ℕ) : L3969.f tm n = F0 n + F1 n := by
  unfold L3969.f F0 F1; ring

/-- The prefactor `λ^binom(k,2) / (K ρ^k)`. -/
def cf (k : ℕ) : ℚ := lam (-40) 32 ^ k.choose 2 / (Kc * rhoc ^ k)

lemma lam_eq : lam (-40) 32 = (L3969.q ^ 4)⁻¹ := by
  norm_num [lam, L3969.q]

lemma q_ne : L3969.q ≠ 0 := by norm_num [L3969.q]
lemma r_ne : L3969.r ≠ 0 := by norm_num [L3969.r]
lemma z₀_ne : L3969.z₀ ≠ 0 := by norm_num [L3969.z₀]
lemma z₁_ne : L3969.z₁ ≠ 0 := by norm_num [L3969.z₁, L3969.z₀]
lemma c₀_ne : L3969.c₀ ≠ 0 := by norm_num [L3969.c₀]
lemma c₁_ne : L3969.c₁ ≠ 0 := by norm_num [L3969.c₁]
lemma Csrc_ne : Csrc ≠ 0 := by norm_num [Csrc, L3969.r]

lemma top1 (j : ℕ) : cf (j + 1) * (Csrc * F1 (2 * j + 1)) = 1 := by
  have h := ident1 L3969.q L3969.r L3969.z₁ L3969.c₁ Csrc q_ne r_ne z₁_ne c₁_ne Csrc_ne j
  unfold cf F1 Kc rhoc
  rw [E_odd, lam_eq]
  linear_combination h

lemma top2 (j : ℕ) : cf (j + 1) * (Csrc * F0 (2 * j + 1)) = dc * uc ^ (j + 1) := by
  have h := ident2 L3969.q L3969.r L3969.z₀ L3969.z₁ L3969.c₀ L3969.c₁ Csrc q_ne r_ne z₀_ne
    z₁_ne c₀_ne c₁_ne Csrc_ne j
  unfold cf F0 Kc rhoc dc uc
  rw [E_odd, lam_eq]
  linear_combination h

lemma top3 (j : ℕ) :
    cf (j + 1) * (Csrc * F1 (2 * j)) = tc * vc ^ (j + 1) * (3 - (tm j : ℚ)) := by
  have h := ident3 L3969.q L3969.r L3969.z₁ L3969.c₁ Csrc q_ne r_ne z₁_ne c₁_ne Csrc_ne j (tm j)
  have h3 : 3 * L3969.r ^ tm j = 3 - (tm j : ℚ) := by
    rcases (by have := tm_le_one' j; omega : tm j = 0 ∨ tm j = 1) with h0 | h0 <;>
      rw [h0] <;> norm_num [L3969.r]
  unfold cf F1 Kc rhoc tc vc
  rw [E_even, lam_eq, ← h3]
  linear_combination h

/-! ### Valuation bounds -/

lemma av_F1 (n : ℕ) :
    av (Csrc * F1 n) = 3 ^ (7 + L3969.E tm n + 8 * n.choose 2 + 15 + 30 * n) := by
  unfold F1
  rw [map_mul, map_mul, map_mul, map_mul, map_pow, map_pow, map_pow, av_Csrc, av_r, av_q, av_c₁,
    av_z₁]
  simp only [← pow_mul, ← pow_add]
  ring

lemma av_F0 (n : ℕ) :
    av (Csrc * F0 n) = 3 ^ (7 + L3969.E tm n + 8 * n.choose 2 + 27 * n) / 3 := by
  unfold F0
  rw [map_mul, map_mul, map_mul, map_mul, map_pow, map_pow, map_pow, av_Csrc, av_r, av_q, av_c₀,
    av_z₀]
  simp only [← pow_mul, ← pow_add]
  ring

lemma av_f_le (n : ℕ) : av (Csrc * L3969.f tm n) ≤ 3 ^ (4 * n ^ 2 + 27 * n + 23) := by
  have hc := choose_two_aux n
  have hE := E_le n
  rw [f_split, mul_add]
  refine (av_add_le _ _).trans (max_le ?_ ?_)
  · rw [av_F0]
    refine (div_le_self (by positivity) (by norm_num)).trans ?_
    exact pow_le_pow_right₀ (by norm_num) (by nlinarith)
  · rw [av_F1]
    exact pow_le_pow_right₀ (by norm_num) (by nlinarith)

lemma av_cf (k : ℕ) : av (cf k) = (1 / 3) ^ (32 * k.choose 2 + 53 * k) := by
  unfold cf
  rw [map_div₀, map_mul, map_pow, map_pow, av_lam, av_Kc, av_rhoc]
  simp only [one_div, inv_pow, ← pow_mul, one_mul]
  rw [pow_add, mul_inv, div_eq_mul_inv]

lemma av_cf_mul_le {k a e : ℕ} {w : ℚ} (hw : av w ≤ 3 ^ a)
    (h : a + e ≤ 32 * k.choose 2 + 53 * k) : av (cf k * w) ≤ (1 / 3) ^ e := by
  obtain ⟨m, hm⟩ := Nat.exists_eq_add_of_le h
  rw [map_mul, av_cf, hm]
  have h3 : (1 / 3 : ℝ) ^ a * 3 ^ a = 1 := by rw [← mul_pow]; norm_num
  have hm1 : (1 / 3 : ℝ) ^ m ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  calc (1 / 3 : ℝ) ^ (a + e + m) * av w ≤ (1 / 3 : ℝ) ^ (a + e + m) * 3 ^ a :=
        mul_le_mul_of_nonneg_left hw (by positivity)
    _ = (1 / 3) ^ e * (1 / 3) ^ m := by
      rw [pow_add, pow_add]
      linear_combination (1 / 3 : ℝ) ^ e * (1 / 3) ^ m * h3
    _ ≤ (1 / 3) ^ e := mul_le_of_le_one_right (by positivity) hm1

lemma av_phi_le {k a : ℕ} {w : ℚ} (hw : av w ≤ 3 ^ a)
    (h : a + 22 * k + 24 ≤ 32 * k.choose 2 + 53 * k) :
    av (cf k * w / (tc * vc ^ k)) ≤ (1 / 3) ^ (6 * k + 10) := by
  have h1 := av_cf_mul_le (e := 22 * k + 24) hw (by omega)
  have hd : av (tc * vc ^ k) = (1 / 3) ^ 14 * ((1 / 3) ^ 16) ^ k := by
    rw [map_mul, map_pow, av_tc, av_vc]
  rw [map_div₀, hd, div_le_iff₀ (by positivity)]
  calc av (cf k * w) ≤ (1 / 3 : ℝ) ^ (22 * k + 24) := h1
    _ = (1 / 3) ^ (6 * k + 10) * ((1 / 3) ^ 14 * ((1 / 3) ^ 16) ^ k) := by
      rw [← pow_mul, ← pow_add, ← pow_add]; congr 1; ring

/-- The part of `α_(j+1)` that is not an exact top term. -/
def R0 (j : ℕ) : ℚ := 35 + Csrc * ∑ n ∈ Finset.range (2 * j), L3969.f tm n + Csrc * F0 (2 * j)

lemma av_R0 (j : ℕ) : av (R0 j) ≤ 3 ^ (16 * j ^ 2 + 47 * j + 7) := by
  have h35 : av (35 : ℚ) ≤ 1 := by
    have := Rat.AbsoluteValue.padic_le_one 3 35
    exact_mod_cast this
  have h1 : (1 : ℝ) ≤ 3 ^ (16 * j ^ 2 + 47 * j + 7) := one_le_pow₀ (by norm_num)
  have hS : av (Csrc * ∑ n ∈ Finset.range (2 * j), L3969.f tm n) ≤
      3 ^ (16 * j ^ 2 + 47 * j + 7) := by
    rw [Finset.mul_sum]
    refine av_sum_le _ (by positivity) fun n hn => (av_f_le n).trans ?_
    have hn' := Finset.mem_range.mp hn
    exact pow_le_pow_right₀ (by norm_num) (by nlinarith)
  have hF : av (Csrc * F0 (2 * j)) ≤ 3 ^ (16 * j ^ 2 + 47 * j + 7) := by
    rw [av_F0, div_le_iff₀ (by norm_num), ← pow_succ]
    refine pow_le_pow_right₀ (by norm_num) ?_
    have hc := choose_c j
    have hE := E_even j
    have ht := tm_le_one' j
    omega
  unfold R0
  exact (av_add_le _ _).trans (max_le ((av_add_le _ _).trans (max_le (h35.trans h1) hS)) hF)

lemma head_scalar (j : ℕ) : cf (j + 1) * alpha (j + 1) =
    1 + dc * uc ^ (j + 1) + tc * vc ^ (j + 1) * (3 - (tm j : ℚ)) + cf (j + 1) * R0 j := by
  have e : 2 * (j + 1) = 2 * j + 1 + 1 := by ring
  have t1 := top1 j
  have t2 := top2 j
  have t3 := top3 j
  unfold alpha R0
  rw [e, Finset.sum_range_succ, Finset.sum_range_succ, f_split, f_split]
  linear_combination t1 + t2 + t3

lemma cf_arith (j : ℕ) : 16 * j ^ 2 + 47 * j + 7 + 22 * (j + 1) + 24 ≤
    32 * (j + 1).choose 2 + 53 * (j + 1) := by
  have := choose_b j; nlinarith

lemma av_y_lt (j : ℕ) : av (dc * uc ^ (j + 1) + tc * vc ^ (j + 1) * (3 - (tm j : ℚ)) +
    cf (j + 1) * R0 j) < 1 := by
  have h3 : av (3 - (tm j : ℚ)) ≤ 1 := by
    have := Rat.AbsoluteValue.padic_le_one 3 (3 - (tm j : ℤ))
    exact_mod_cast this
  have h1 : av (dc * uc ^ (j + 1)) ≤ (1 / 3) ^ 13 := by
    rw [map_mul, map_pow, av_dc, av_uc]
    exact mul_le_of_le_one_right (by positivity)
      (pow_le_one₀ (by positivity) (by norm_num))
  have h2 : av (tc * vc ^ (j + 1) * (3 - (tm j : ℚ))) ≤ (1 / 3) ^ 14 := by
    rw [map_mul, map_mul, map_pow, av_tc, av_vc]
    have a : ((1 / 3 : ℝ) ^ 16) ^ (j + 1) ≤ 1 := pow_le_one₀ (by positivity) (by norm_num)
    calc (1 / 3 : ℝ) ^ 14 * ((1 / 3) ^ 16) ^ (j + 1) * av (3 - (tm j : ℚ))
        ≤ (1 / 3) ^ 14 * 1 * 1 :=
          mul_le_mul (mul_le_mul_of_nonneg_left a (by positivity)) h3 (by positivity)
            (by positivity)
      _ = (1 / 3) ^ 14 := by ring
  have h4 : av (cf (j + 1) * R0 j) ≤ (1 / 3) ^ (22 * (j + 1) + 24) :=
    av_cf_mul_le (av_R0 j) (by have := cf_arith j; omega)
  have h5 : (1 / 3 : ℝ) ^ (22 * (j + 1) + 24) ≤ (1 / 3) ^ 13 :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
  have h6 : (1 / 3 : ℝ) ^ 14 ≤ (1 / 3) ^ 13 :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
  have h7 : (1 / 3 : ℝ) ^ 13 < 1 := by norm_num
  exact lt_of_le_of_lt ((av_add_le _ _).trans (max_le ((av_add_le _ _).trans
    (max_le h1 (h2.trans h6))) (h4.trans h5))) h7

/-- `α_(j+1)` has `3`-adic absolute value `3^(16 (j+1)² + 37 (j+1))`. -/
lemma av_alpha (j : ℕ) : av (alpha (j + 1)) = 3 ^ (16 * (j + 1) ^ 2 + 37 * (j + 1)) := by
  have hs := head_scalar j
  have hy := av_y_lt j
  set y := dc * uc ^ (j + 1) + tc * vc ^ (j + 1) * (3 - (tm j : ℚ)) + cf (j + 1) * R0 j with hy'
  have hh : av (1 + y) = 1 := by
    have h1 : av (1 + y) ≤ 1 := by
      refine (av_add_le _ _).trans (max_le (by simp) hy.le)
    have h2 : 1 ≤ av (1 + y) := by
      by_contra hlt
      rw [not_le] at hlt
      have := av_add_le (1 + y) (-y)
      rw [add_neg_cancel_right, AbsoluteValue.map_neg] at this
      have h1' : av (1 : ℚ) = 1 := by simp
      rw [h1'] at this
      exact absurd this (not_le.mpr (max_lt hlt hy))
    exact le_antisymm h1 h2
  have e : 1 + dc * uc ^ (j + 1) + tc * vc ^ (j + 1) * (3 - (tm j : ℚ)) + cf (j + 1) * R0 j =
      1 + y := by rw [hy']; ring
  rw [e] at hs
  have hc := av_cf (j + 1)
  have hm : av (cf (j + 1)) * av (alpha (j + 1)) = 1 := by rw [← map_mul, hs, hh]
  have hN : 32 * (j + 1).choose 2 + 53 * (j + 1) = 16 * (j + 1) ^ 2 + 37 * (j + 1) := by
    have := choose_b j; nlinarith
  rw [hc, hN] at hm
  calc av (alpha (j + 1))
      = (3 : ℝ) ^ (16 * (j + 1) ^ 2 + 37 * (j + 1)) *
        ((1 / 3) ^ (16 * (j + 1) ^ 2 + 37 * (j + 1)) * av (alpha (j + 1))) := by
        rw [← mul_assoc, ← mul_pow]; norm_num
    _ = 3 ^ (16 * (j + 1) ^ 2 + 37 * (j + 1)) := by rw [hm, mul_one]

end G6




theorem v3_alpha (k : ℕ) : padicValRat 3 (alpha k) = -((16 * k ^ 2 + 37 * k : ℕ) : ℤ) := by
  rcases k with _ | j
  · have h : alpha 0 = ((35 : ℕ) : ℚ) := by simp [alpha]
    rw [h, padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd (by norm_num)]
    simp
  · have h := G6.av_alpha j
    have hne : alpha (j + 1) ≠ 0 := by
      intro h0
      rw [h0, map_zero] at h
      exact absurd h (by positivity)
    rw [G6.av_eq_zpow hne, ← zpow_natCast] at h
    have := zpow_right_injective₀ (by norm_num : (0 : ℝ) < 3) (by norm_num) h
    omega

theorem v3_consts :
    Rat.AbsoluteValue.padic 3 Kc = 1 ∧ Rat.AbsoluteValue.padic 3 rhoc = (3 : ℝ) ^ 53 ∧
    Rat.AbsoluteValue.padic 3 uc = (1 / 3 : ℝ) ^ 6 ∧
    Rat.AbsoluteValue.padic 3 dc = (1 / 3 : ℝ) ^ 13 ∧
    Rat.AbsoluteValue.padic 3 vc = (1 / 3 : ℝ) ^ 16 ∧
    Rat.AbsoluteValue.padic 3 tc = (1 / 3 : ℝ) ^ 14 :=
  ⟨G6.av_Kc, G6.av_rhoc, G6.av_uc, G6.av_dc, G6.av_vc, G6.av_tc⟩

/-- `λ^binom(k,2) A_k(X) / (K ρ^k) = 1 + d u^k + t v^k (z_c + z_x X)`,
`z_c ≈ 3 - ε_(k-1)`, with `3`-adic error `≤ 3^-(6k+10)`. -/
theorem head_expansion (k : ℕ) (hk : 1 ≤ k) : ∃ zc zx : ℚ,
    C (lam (-40) 32 ^ k.choose 2 / (Kc * rhoc ^ k)) * A k =
      1 + C (dc * uc ^ k) + C (tc * vc ^ k) * (C zc + C zx * X) ∧
    Rat.AbsoluteValue.padic 3 (zc - (3 - (tm (k - 1) : ℚ))) ≤ (1 / 3 : ℝ) ^ (6 * k + 10) ∧
    Rat.AbsoluteValue.padic 3 zx ≤ (1 / 3 : ℝ) ^ (6 * k + 10) := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  have hne : tc * vc ^ (j + 1) ≠ 0 := by
    intro h0
    have := congrArg G6.av h0
    rw [map_mul, map_pow, G6.av_tc, G6.av_vc, map_zero] at this
    exact absurd this (by positivity)
  have hs := G6.head_scalar j
  have e1 : G6.cf (j + 1) * alpha (j + 1) = 1 + dc * uc ^ (j + 1) +
      tc * vc ^ (j + 1) * ((3 - (tm j : ℚ)) + G6.cf (j + 1) * G6.R0 j / (tc * vc ^ (j + 1))) := by
    rw [hs, mul_add, mul_div_cancel₀ _ hne]; ring
  have e2 : G6.cf (j + 1) * 27 =
      tc * vc ^ (j + 1) * (G6.cf (j + 1) * 27 / (tc * vc ^ (j + 1))) := by
    rw [mul_div_cancel₀ _ hne]
  refine ⟨(3 - (tm j : ℚ)) + G6.cf (j + 1) * G6.R0 j / (tc * vc ^ (j + 1)),
    G6.cf (j + 1) * 27 / (tc * vc ^ (j + 1)), ?_, ?_, ?_⟩
  · have e3 : C (lam (-40) 32 ^ (j + 1).choose 2 / (Kc * rhoc ^ (j + 1))) * A (j + 1) =
        C (G6.cf (j + 1) * alpha (j + 1)) + C (G6.cf (j + 1) * 27) * X := by
      simp only [A, G6.cf, map_mul]; ring
    have e4 : C (G6.cf (j + 1) * 27) =
        C (tc * vc ^ (j + 1)) * C (G6.cf (j + 1) * 27 / (tc * vc ^ (j + 1))) := by
      rw [← map_mul]; exact congrArg C e2
    rw [e3, e1, e4, map_add, map_add, map_one]
    simp only [map_mul]
    ring
  · have h : (3 - (tm j : ℚ)) + G6.cf (j + 1) * G6.R0 j / (tc * vc ^ (j + 1)) -
        (3 - (tm (j + 1 - 1) : ℚ)) = G6.cf (j + 1) * G6.R0 j / (tc * vc ^ (j + 1)) := by
      rw [Nat.add_sub_cancel]; ring
    rw [h]
    exact G6.av_phi_le (G6.av_R0 j) (G6.cf_arith j)
  · have h27 : G6.av (27 : ℚ) ≤ 3 ^ (16 * j ^ 2 + 47 * j + 7) := by
      have := Rat.AbsoluteValue.padic_le_one 3 27
      exact (by exact_mod_cast this : G6.av (27 : ℚ) ≤ 1).trans (one_le_pow₀ (by norm_num))
    exact G6.av_phi_le h27 (G6.cf_arith j)

namespace G5

open Matrix

section Basic

variable {R : Type*} [CommRing R] [IsDomain R] (v : AbsoluteValue R ℝ)

/-- A natural number cast has absolute value at most `1`. -/
lemma v_natCast_le (hna : IsNonarchimedean v) (k : ℕ) : v (k : R) ≤ 1 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.cast_succ]
    exact (hna _ _).trans (max_le ih (by simp))

/-- An integer cast has absolute value at most `1`. -/
lemma v_intCast_le (hna : IsNonarchimedean v) (m : ℤ) : v (m : R) ≤ 1 := by
  rcases Int.eq_nat_or_neg m with ⟨k, rfl | rfl⟩
  · simpa using v_natCast_le v hna k
  · simpa using v_natCast_le v hna k

omit [IsDomain R] in
/-- A finite sum of terms bounded by `C` is bounded by `C`. -/
lemma v_sum_le (hna : IsNonarchimedean v) {ι : Type*} (s : Finset ι) (f : ι → R) {C : ℝ}
    (hC : 0 ≤ C) (h : ∀ i ∈ s, v (f i) ≤ C) : v (∑ i ∈ s, f i) ≤ C := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using hC
  | insert a s ha ih =>
    rw [Finset.sum_insert ha]
    exact (hna _ _).trans (max_le (h a (by simp)) (ih fun i hi => h i (by simp [hi])))

omit [IsDomain R] in
/-- If `x` is closer to `y` than `y` is to `0`, then `x` and `y` have the same value. -/
lemma v_eq_of_sub_lt (hna : IsNonarchimedean v) {x y : R} (h : v (x - y) < v y) :
    v x = v y := by
  have h1 : v x ≤ max (v y) (v (x - y)) := by
    have := hna y (x - y)
    simpa using this
  have h2 : v y ≤ max (v x) (v (y - x)) := by
    have := hna x (y - x)
    simpa using this
  rw [AbsoluteValue.map_sub v y x] at h2
  refine le_antisymm (h1.trans (max_le le_rfl h.le)) ?_
  rcases le_max_iff.mp h2 with h4 | h4
  · exact h4
  · exact absurd h4 (not_le.mpr h)

/-- Telescoping bound for the difference of two finite products. -/
lemma v_prod_sub_le (hna : IsNonarchimedean v) {ι : Type*} (s : Finset ι) (f g : ι → R)
    (b : ι → ℝ) {δ : ℝ} (hδ0 : 0 ≤ δ) (hδ : δ ≤ 1) (hb : ∀ i ∈ s, 0 ≤ b i)
    (hf : ∀ i ∈ s, v (f i) ≤ b i) (hfg : ∀ i ∈ s, v (g i - f i) ≤ δ * b i) :
    v (∏ i ∈ s, g i - ∏ i ∈ s, f i) ≤ δ * ∏ i ∈ s, b i := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using hδ0
  | insert a s ha ih =>
    have ih' := ih (fun i hi => hb i (by simp [hi])) (fun i hi => hf i (by simp [hi]))
      (fun i hi => hfg i (by simp [hi]))
    rw [Finset.prod_insert ha, Finset.prod_insert ha, Finset.prod_insert ha]
    have hba := hb a (by simp)
    have hfa := hf a (by simp)
    have hfga := hfg a (by simp)
    have hga : v (g a) ≤ b a := by
      have : g a = f a + (g a - f a) := by ring
      rw [this]
      exact (hna _ _).trans (max_le hfa (hfga.trans (by nlinarith)))
    have hF : v (∏ i ∈ s, f i) ≤ ∏ i ∈ s, b i := by
      rw [map_prod]
      exact Finset.prod_le_prod₀ (fun i _ => by positivity)
        (fun i hi => hf i (by simp [hi]))
    have hPb : 0 ≤ ∏ i ∈ s, b i := Finset.prod_nonneg fun i hi => hb i (by simp [hi])
    have e : g a * ∏ i ∈ s, g i - f a * ∏ i ∈ s, f i =
        g a * (∏ i ∈ s, g i - ∏ i ∈ s, f i) + (g a - f a) * ∏ i ∈ s, f i := by ring
    rw [e]
    refine (hna _ _).trans (max_le ?_ ?_)
    · rw [map_mul]
      calc v (g a) * v (∏ i ∈ s, g i - ∏ i ∈ s, f i) ≤ b a * (δ * ∏ i ∈ s, b i) :=
            mul_le_mul hga ih' (by positivity) hba
        _ = δ * (b a * ∏ i ∈ s, b i) := by ring
    · rw [map_mul]
      calc v (g a - f a) * v (∏ i ∈ s, f i) ≤ (δ * b a) * ∏ i ∈ s, b i :=
            mul_le_mul hfga hF (by positivity) (by positivity)
        _ = δ * (b a * ∏ i ∈ s, b i) := by ring

/-- An ultrametric perturbation bound for determinants with row and column weights. -/
lemma v_det_sub_le (hna : IsNonarchimedean v) {m : ℕ} (M E : Matrix (Fin m) (Fin m) R)
    (r s : Fin m → ℝ) {δ : ℝ} (hδ0 : 0 ≤ δ) (hδ : δ ≤ 1) (hr : ∀ i, 0 ≤ r i)
    (hs : ∀ j, 0 ≤ s j) (hM : ∀ i j, v (M i j) ≤ r i * s j)
    (hE : ∀ i j, v (E i j) ≤ δ * (r i * s j)) :
    v ((M + E).det - M.det) ≤ δ * ((∏ i, r i) * ∏ j, s j) := by
  classical
  rw [Matrix.det_apply, Matrix.det_apply, ← Finset.sum_sub_distrib]
  have hδP : 0 ≤ δ * ((∏ i, r i) * ∏ j, s j) :=
    mul_nonneg hδ0 (mul_nonneg (Finset.prod_nonneg fun i _ => hr i)
      (Finset.prod_nonneg fun i _ => hs i))
  refine v_sum_le v hna _ _ hδP fun σ _ => ?_
  have hsg : ∀ x : R, v ((Equiv.Perm.sign σ : ℤˣ) • x) = v x := by
    intro x
    rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [h]
  rw [← smul_sub, hsg]
  have := v_prod_sub_le v hna Finset.univ (fun i => M (σ i) i) (fun i => (M + E) (σ i) i)
    (fun i => r (σ i) * s i) hδ0 hδ (fun i _ => mul_nonneg (hr _) (hs _))
    (fun i _ => hM _ _) (fun i _ => by simpa using hE (σ i) i)
  convert this using 2
  rw [Finset.prod_mul_distrib]
  congr 1
  exact (Equiv.prod_comp σ r).symm

end Basic

section Reduce

variable {R : Type*} [CommRing R]

/-- The second difference `f (k + 2) - (1 + u) f (k + 1) + u f k`. -/
def Dop (u : R) (f : ℕ → R) (k : ℕ) : R := f (k + 2) - (1 + u) * f (k + 1) + u * f k

/-- The row operation: rows `0, 1` are kept, row `i ≥ 2` becomes
`f i - (1 + u) f (i - 1) + u f (i - 2)`. -/
def rop (u : R) (f : ℕ → R) (i : ℕ) : R :=
  if i < 2 then f i else f i - (1 + u) * f (i - 1) + u * f (i - 2)

/-- The lower unitriangular matrix of the row operation. -/
def Lmat (u : R) (m : ℕ) : Matrix (Fin m) (Fin m) R :=
  Matrix.of fun i k =>
    if (i : ℕ) < 2 then (if (k : ℕ) = i then 1 else 0)
    else (if (k : ℕ) + 0 = i then 1 else 0) + (if (k : ℕ) + 1 = i then -(1 + u) else 0) +
      (if (k : ℕ) + 2 = i then u else 0)

/-- A shifted indicator sum picks out a single term. -/
lemma sum_shift {m : ℕ} (g : ℕ → R) (s : ℕ) (c : R) (i : Fin m) (hs : s ≤ i) :
    ∑ k : Fin m, (if (k : ℕ) + s = i then c else 0) * g k = c * g (i - s) := by
  have hlt : (i : ℕ) - s < m := lt_of_le_of_lt (Nat.sub_le _ _) i.2
  rw [Finset.sum_eq_single ⟨(i : ℕ) - s, hlt⟩]
  · simp [Nat.sub_add_cancel hs]
  · intro k _ hk
    have : (k : ℕ) + s ≠ i := by
      intro h
      apply hk
      ext
      simp
      omega
    simp [this]
  · simp

/-- The row operation as a sum against `Lmat`. -/
lemma sum_Lmat {m : ℕ} (u : R) (g : ℕ → R) (i : Fin m) :
    ∑ k : Fin m, Lmat u m i k * g k = rop u g i := by
  by_cases hi : (i : ℕ) < 2
  · simp only [Lmat, rop, hi, ite_true, Matrix.of_apply]
    have := sum_shift (m := m) g 0 1 i (Nat.zero_le _)
    simpa using this
  · simp only [Lmat, rop, hi, ite_false, Matrix.of_apply, add_mul, Finset.sum_add_distrib]
    rw [sum_shift g 0 1 i (by omega), sum_shift g 1 _ i (by omega),
      sum_shift g 2 u i (by omega)]
    simp only [Nat.sub_zero]
    ring

/-- The matrix `Lmat` is unitriangular. -/
lemma det_Lmat (u : R) (m : ℕ) : (Lmat u m).det = 1 := by
  rw [Matrix.det_of_isLowerTriangular]
  · refine Finset.prod_eq_one fun i _ => ?_
    by_cases hi : (i : ℕ) < 2 <;> simp [Lmat]
  · intro i k hik
    have hik' : (i : ℕ) < k := hik
    have h1 : ¬ (k : ℕ) = i := by omega
    have h2 : ¬ (k : ℕ) + 1 = i := by omega
    have h3 : ¬ (k : ℕ) + 2 = i := by omega
    by_cases hi : (i : ℕ) < 2 <;> simp [Lmat, h1, h2, h3]

/-- The entries of the transformed matrix `L H Lᵀ`, as a function of `ℕ`-indices. -/
def Bn (u : R) (h : ℕ → R) (a i j : ℕ) : R :=
  rop u (fun k => rop u (fun l => h (a + l + k)) i) j

/-- The congruence `L H Lᵀ` of a Hankel matrix is `Bn`. -/
lemma Lmat_conj {m : ℕ} (u : R) (h : ℕ → R) (a : ℕ) (i j : Fin m) :
    (Lmat u m * Matrix.of (fun i j : Fin m => h (a + i + j)) * (Lmat u m)ᵀ) i j =
      Bn u h a i j := by
  have hin : ∀ k : Fin m, ∑ l : Fin m, Lmat u m i l * h (a + l + k) =
      rop u (fun l => h (a + l + k)) i := fun k => sum_Lmat u (fun l => h (a + l + k)) i
  simp only [Matrix.mul_apply, Matrix.of_apply, Matrix.transpose_apply, hin]
  simp only [mul_comm _ (Lmat u m j _)]
  exact sum_Lmat u (fun k => rop u (fun l => h (a + l + k)) i) j

/-- The top-left block of `Bn` is untouched. -/
lemma Bn_AA (u : R) (h : ℕ → R) (a i j : ℕ) (hi : i < 2) (hj : j < 2) :
    Bn u h a i j = h (a + i + j) := by
  simp [Bn, rop, hi, hj]

/-- The bottom-left block of `Bn` is a second difference. -/
lemma Bn_E (u : R) (h : ℕ → R) (a i j : ℕ) (hj : j < 2) :
    Bn u h a (i + 2) j = Dop u h (a + i + j) := by
  have e1 : a + (i + 2) + j = a + i + j + 2 := by omega
  have e2 : a + (i + 2 - 1) + j = a + i + j + 1 := by omega
  have e3 : a + (i + 2 - 2) + j = a + i + j := by omega
  simp only [Bn, rop, hj, Dop, ite_true, e1, e2, e3, Nat.not_lt_of_le (Nat.le_add_left 2 i),
    ite_false]

/-- The top-right block of `Bn` is a second difference. -/
lemma Bn_F (u : R) (h : ℕ → R) (a i j : ℕ) (hi : i < 2) :
    Bn u h a i (j + 2) = Dop u h (a + j + i) := by
  have e1 : a + i + (j + 2) = a + j + i + 2 := by omega
  have e2 : a + i + (j + 1) = a + j + i + 1 := by omega
  have e3 : a + i + j = a + j + i := by omega
  have f1 : j + 2 - 1 = j + 1 := by omega
  have f2 : j + 2 - 2 = j := by omega
  simp only [Bn, rop, hi, Dop, ite_true, f1, f2, Nat.not_lt_of_le (Nat.le_add_left 2 j),
    ite_false, e1, e2, e3]

/-- The bottom-right block of `Bn` is an iterated second difference. -/
lemma Bn_D (u : R) (h : ℕ → R) (a i j : ℕ) :
    Bn u h a (i + 2) (j + 2) = Dop u (Dop u h) (a + i + j) := by
  have e1 : a + (i + 2) + (j + 2) = a + i + j + 4 := by omega
  have e2 : a + (i + 2) + (j + 1) = a + i + j + 3 := by omega
  have e3 : a + (i + 2) + j = a + i + j + 2 := by omega
  have e4 : a + (i + 1) + (j + 2) = a + i + j + 3 := by omega
  have e5 : a + (i + 1) + (j + 1) = a + i + j + 2 := by omega
  have e6 : a + (i + 1) + j = a + i + j + 1 := by omega
  have e7 : a + i + (j + 2) = a + i + j + 2 := by omega
  have e8 : a + i + (j + 1) = a + i + j + 1 := by omega
  have f1 : j + 2 - 1 = j + 1 := by omega
  have f2 : j + 2 - 2 = j := by omega
  have g1 : i + 2 - 1 = i + 1 := by omega
  have g2 : i + 2 - 2 = i := by omega
  simp only [Bn, rop, Dop, f1, f2, g1, g2, Nat.not_lt_of_le (Nat.le_add_left 2 j),
    Nat.not_lt_of_le (Nat.le_add_left 2 i), ite_false, e1, e2, e3, e4, e5, e6, e7, e8]

/-- The reindexing `Fin 2 ⊕ Fin n ≃ Fin (n + 2)`. -/
def eqv (n : ℕ) : Fin 2 ⊕ Fin n ≃ Fin (n + 2) :=
  finSumFinEquiv.trans (finCongr (by omega))

lemma eqv_inl (n : ℕ) (i : Fin 2) : ((eqv n (Sum.inl i) : Fin (n + 2)) : ℕ) = i := by
  simp [eqv]

lemma eqv_inr (n : ℕ) (j : Fin n) : ((eqv n (Sum.inr j) : Fin (n + 2)) : ℕ) = j + 2 := by
  simp [eqv]

/-- The blocks of the transformed matrix. -/
lemma det_reduce (u : R) (h : ℕ → R) (a n : ℕ) :
    (Matrix.of fun i j : Fin (n + 2) => h (a + i + j)).det =
      (Matrix.fromBlocks
        (Matrix.of fun i j : Fin 2 => h (a + i + j))
        (Matrix.of fun (s : Fin 2) (j : Fin n) => Dop u h (a + j + s))
        (Matrix.of fun (i : Fin n) (s : Fin 2) => Dop u h (a + i + s))
        (Matrix.of fun i j : Fin n => Dop u (Dop u h) (a + i + j))).det := by
  have h1 := Matrix.det_mul (Lmat u (n + 2) * Matrix.of fun i j : Fin (n + 2) => h (a + i + j))
    (Lmat u (n + 2))ᵀ
  have h2 := Matrix.det_mul (Lmat u (n + 2)) (Matrix.of fun i j : Fin (n + 2) => h (a + i + j))
  rw [Matrix.det_transpose, det_Lmat, mul_one] at h1
  rw [det_Lmat, one_mul] at h2
  rw [← h2, ← h1, ← Matrix.det_submatrix_equiv_self (eqv n)]
  congr 1
  ext (i | i) (j | j)
  · simp [Matrix.fromBlocks_apply₁₁, Lmat_conj, eqv_inl, Bn_AA _ _ _ _ _ i.2 j.2]
  · simp [Matrix.fromBlocks_apply₁₂, Lmat_conj, eqv_inl, eqv_inr, Bn_F _ _ _ _ _ i.2]
  · simp [Matrix.fromBlocks_apply₂₁, Lmat_conj, eqv_inl, eqv_inr, Bn_E _ _ _ _ _ j.2]
  · simp [Matrix.fromBlocks_apply₂₂, Lmat_conj, eqv_inr, Bn_D]

end Reduce

section Schur

variable {R : Type*} [CommRing R]

lemma det_schur {n : ℕ} (A : Matrix (Fin 2) (Fin 2) R) (F : Matrix (Fin 2) (Fin n) R)
    (E : Matrix (Fin n) (Fin 2) R) (Dm : Matrix (Fin n) (Fin n) R) :
    (Matrix.fromBlocks A F E Dm).det * (A.det * A.det ^ n) =
      A.det ^ 2 * (A.det • Dm - E * A.adjugate * F).det := by
  have key : Matrix.fromBlocks A F E Dm *
      Matrix.fromBlocks A.adjugate (-(A.adjugate * F)) 0
        (A.det • (1 : Matrix (Fin n) (Fin n) R)) =
      Matrix.fromBlocks (A.det • 1) 0 (E * A.adjugate) (A.det • Dm - E * A.adjugate * F) := by
    rw [Matrix.fromBlocks_multiply]
    congr 1
    · simp [Matrix.mul_adjugate]
    · simp [Matrix.mul_neg, ← Matrix.mul_assoc, Matrix.mul_adjugate, Matrix.smul_mul]
    · simp
    · simp [Matrix.mul_neg, sub_eq_add_neg, add_comm, Matrix.mul_assoc]
  have h1 := congrArg Matrix.det key
  rw [Matrix.det_mul, Matrix.det_fromBlocks_zero₂₁, Matrix.det_fromBlocks_zero₁₂,
    Matrix.det_adjugate] at h1
  simp only [Matrix.det_smul, Matrix.det_one, Fintype.card_fin, mul_one] at h1
  simpa [mul_comm] using h1

end Schur

section Bounds

variable {R : Type*} [CommRing R] [IsDomain R] (v : AbsoluteValue R ℝ)

omit [IsDomain R] in
/-- The ultrametric bound for a difference. -/
lemma v_sub_le (hna : IsNonarchimedean v) (x y : R) : v (x - y) ≤ max (v x) (v y) := by
  have := hna x (-y)
  simpa [sub_eq_add_neg] using this

omit [IsDomain R] in
/-- A second difference of a geometrically small sequence gains a factor `v u`. -/
lemma v_Dop_le (hna : IsNonarchimedean v) (u : R) (g : ℕ → R) {T ρ w : ℝ} (hT : 0 ≤ T)
    (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hρw : ρ ≤ w) (hu : v u = w) (h1u : v (1 + u) ≤ 1)
    (hg : ∀ k, 1 ≤ k → v (g k) ≤ T * ρ ^ k) (k : ℕ) (hk : 1 ≤ k) :
    v (Dop u g k) ≤ w * (T * ρ ^ k) := by
  have hw : 0 ≤ w := hρ0.trans hρw
  have hP : 0 ≤ T * ρ ^ k := by positivity
  have hρ2 : ρ ^ 2 ≤ w := by nlinarith
  have t1 : v (g (k + 2)) ≤ w * (T * ρ ^ k) := by
    refine (hg _ (by omega)).trans ?_
    calc T * ρ ^ (k + 2) = (T * ρ ^ k) * ρ ^ 2 := by ring
      _ ≤ (T * ρ ^ k) * w := mul_le_mul_of_nonneg_left hρ2 hP
      _ = _ := by ring
  have t2 : v ((1 + u) * g (k + 1)) ≤ w * (T * ρ ^ k) := by
    rw [map_mul]
    calc v (1 + u) * v (g (k + 1)) ≤ 1 * (T * ρ ^ (k + 1)) :=
          mul_le_mul h1u (hg _ (by omega)) (by positivity) zero_le_one
      _ = (T * ρ ^ k) * ρ := by ring
      _ ≤ (T * ρ ^ k) * w := mul_le_mul_of_nonneg_left hρw hP
      _ = _ := by ring
  have t3 : v (u * g k) ≤ w * (T * ρ ^ k) := by
    rw [map_mul, hu]
    exact mul_le_mul_of_nonneg_left (hg k hk) hw
  unfold Dop
  exact (hna _ _).trans (max_le ((v_sub_le v hna _ _).trans (max_le t1 t2)) t3)

omit [IsDomain R] in
/-- The iterated second difference is `u ^ 2` times the sequence up to a gain of `v vv / v u`. -/
lemma v_DDop_le (hna : IsNonarchimedean v) (u : R) (g : ℕ → R) {T ρ w : ℝ} (hT : 0 ≤ T)
    (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hρw : ρ ≤ w) (hu : v u = w) (h1u : v (1 + u) ≤ 1)
    (hg : ∀ k, 1 ≤ k → v (g k) ≤ T * ρ ^ k) (k : ℕ) (hk : 1 ≤ k) :
    v (Dop u (Dop u g) k - u ^ 2 * g k) ≤ w * (T * ρ ^ (k + 1)) := by
  have hw : 0 ≤ w := hρ0.trans hρw
  have hP : 0 ≤ T * ρ ^ (k + 1) := by positivity
  have hmono : ∀ j, T * ρ ^ (k + 1 + j) ≤ T * ρ ^ (k + 1) := fun j => by
    have : ρ ^ (k + 1 + j) ≤ ρ ^ (k + 1) := pow_le_pow_of_le_one hρ0 hρ1 (by omega)
    exact mul_le_mul_of_nonneg_left this hT
  have e : Dop u (Dop u g) k - u ^ 2 * g k =
      (Dop u g (k + 2) - (1 + u) * Dop u g (k + 1)) +
        u * (g (k + 2) - (1 + u) * g (k + 1)) := by
    simp only [Dop]
    ring
  have d1 := v_Dop_le v hna u g hT hρ0 hρ1 hρw hu h1u hg (k + 1) (by omega)
  have d2 := v_Dop_le v hna u g hT hρ0 hρ1 hρw hu h1u hg (k + 2) (by omega)
  have t1 : v (Dop u g (k + 2)) ≤ w * (T * ρ ^ (k + 1)) :=
    d2.trans (mul_le_mul_of_nonneg_left (by simpa [add_assoc] using hmono 1) hw)
  have t2 : v ((1 + u) * Dop u g (k + 1)) ≤ w * (T * ρ ^ (k + 1)) := by
    rw [map_mul]
    calc v (1 + u) * v (Dop u g (k + 1)) ≤ 1 * (w * (T * ρ ^ (k + 1))) :=
          mul_le_mul h1u d1 (by positivity) zero_le_one
      _ = _ := one_mul _
  have t3 : v (g (k + 2) - (1 + u) * g (k + 1)) ≤ T * ρ ^ (k + 1) := by
    refine (v_sub_le v hna _ _).trans (max_le ?_ ?_)
    · exact (hg _ (by omega)).trans (by simpa [add_assoc] using hmono 1)
    · rw [map_mul]
      calc v (1 + u) * v (g (k + 1)) ≤ 1 * (T * ρ ^ (k + 1)) :=
            mul_le_mul h1u (hg _ (by omega)) (by positivity) zero_le_one
        _ = _ := one_mul _
  have t4 : v (u * (g (k + 2) - (1 + u) * g (k + 1))) ≤ w * (T * ρ ^ (k + 1)) := by
    rw [map_mul, hu]
    exact mul_le_mul_of_nonneg_left t3 hw
  rw [e]
  exact (hna _ _).trans (max_le ((v_sub_le v hna _ _).trans (max_le t1 t2)) t4)

end Bounds

section Top

variable {R : Type*} [CommRing R] [IsDomain R] (v : AbsoluteValue R ℝ)

omit [IsDomain R] in
/-- A product with a factor of value at most `1`. -/
lemma v_mul_le_of_le (x y : R) {s : ℝ} (hx : v x ≤ 1) (hy : v y ≤ s) : v (x * y) ≤ s := by
  rw [map_mul]
  have h0 : 0 ≤ v y := AbsoluteValue.nonneg v y
  calc v x * v y ≤ 1 * s := mul_le_mul hx hy h0 zero_le_one
    _ = s := one_mul s

/-- The unperturbed sequence `1 + d u ^ k` has value at most `1`. -/
lemma v_p_le (hna : IsNonarchimedean v) (u d : R) (hu : v u ≤ 1) (hd : v d ≤ 1) (k : ℕ) :
    v (1 + d * u ^ k) ≤ 1 := by
  refine (hna _ _).trans (max_le (by simp) ?_)
  rw [map_mul, map_pow]
  have h0 : 0 ≤ v u ^ k := pow_nonneg (AbsoluteValue.nonneg v u) k
  calc v d * v u ^ k ≤ 1 * 1 :=
        mul_le_mul hd (pow_le_one₀ (AbsoluteValue.nonneg v u) hu) h0 zero_le_one
    _ = 1 := one_mul 1

/-- The top-left `2 × 2` block has the exact absolute value of the unperturbed block. -/
lemma v_det_top (hna : IsNonarchimedean v) (u d : R) (hu : v u = (1 / 3 : ℝ) ^ 6)
    (hd : v d = (1 / 3 : ℝ) ^ 13) (h : ℕ → R) (a : ℕ) (ha : 1 ≤ a)
    (hpert : ∀ k, a ≤ k → v (h k - (1 + d * u ^ k)) ≤ (1 / 3 : ℝ) ^ (14 + 16 * a)) :
    v (Matrix.of fun i j : Fin 2 => h (a + i + j)).det = (1 / 3 : ℝ) ^ (13 + 6 * a) := by
  have hθ0 : (0 : ℝ) < 1 / 3 := by norm_num
  have hθ1 : (1 / 3 : ℝ) < 1 := by norm_num
  have hu1 : v u < 1 := by
    rw [hu]; exact pow_lt_one₀ hθ0.le hθ1 (by norm_num)
  have hd1 : v d ≤ 1 := by
    rw [hd]; exact pow_le_one₀ hθ0.le hθ1.le
  set s : ℝ := (1 / 3 : ℝ) ^ (14 + 16 * a) with hs
  have hs1 : s ≤ 1 := pow_le_one₀ hθ0.le hθ1.le
  have hs0 : 0 ≤ s := by positivity
  set p : ℕ → R := fun k => 1 + d * u ^ k with hp
  have hpb : ∀ k, v (p k) ≤ 1 := fun k => v_p_le v hna u d hu1.le hd1 k
  set e : ℕ → R := fun k => h k - p k with he
  have heb : ∀ k, a ≤ k → v (e k) ≤ s := fun k hk => hpert k hk
  have hdet : (Matrix.of fun i j : Fin 2 => h (a + i + j)).det =
      h a * h (a + 2) - h (a + 1) * h (a + 1) := by
    rw [Matrix.det_fin_two]
    simp [add_assoc]
  have hh : ∀ k, h k = p k + e k := fun k => by simp [he]
  have hc0 : p a * p (a + 2) - p (a + 1) * p (a + 1) = d * u ^ a * (u - 1) ^ 2 := by
    simp only [hp]
    ring
  have hdiff : h a * h (a + 2) - h (a + 1) * h (a + 1) - d * u ^ a * (u - 1) ^ 2 =
      ((p a * e (a + 2) + e a * p (a + 2)) + e a * e (a + 2)) -
        ((p (a + 1) * e (a + 1) + e (a + 1) * p (a + 1)) + e (a + 1) * e (a + 1)) := by
    rw [← hc0, hh a, hh (a + 1), hh (a + 2)]
    ring
  have hbd : v (h a * h (a + 2) - h (a + 1) * h (a + 1) - d * u ^ a * (u - 1) ^ 2) ≤ s := by
    rw [hdiff]
    have hee : ∀ i j, a ≤ i → a ≤ j → v (e i * e j) ≤ s := fun i j hi hj =>
      v_mul_le_of_le v _ _ ((heb i hi).trans hs1) (heb j hj)
    have t1 := v_mul_le_of_le v _ _ (hpb a) (heb (a + 2) (by omega))
    have t2 : v (e a * p (a + 2)) ≤ s := by
      rw [mul_comm]; exact v_mul_le_of_le v _ _ (hpb (a + 2)) (heb a le_rfl)
    have t3 := hee a (a + 2) le_rfl (by omega)
    have t4 := v_mul_le_of_le v _ _ (hpb (a + 1)) (heb (a + 1) (by omega))
    have t5 : v (e (a + 1) * p (a + 1)) ≤ s := by
      rw [mul_comm]; exact v_mul_le_of_le v _ _ (hpb (a + 1)) (heb (a + 1) (by omega))
    have t6 := hee (a + 1) (a + 1) (by omega) (by omega)
    have hsum : ∀ x y z : R, v x ≤ s → v y ≤ s → v z ≤ s → v ((x + y) + z) ≤ s :=
      fun x y z hx hy hz => (hna _ _).trans (max_le ((hna _ _).trans (max_le hx hy)) hz)
    exact (v_sub_le v hna _ _).trans (max_le (hsum _ _ _ t1 t2 t3) (hsum _ _ _ t4 t5 t6))
  have hc0v : v (d * u ^ a * (u - 1) ^ 2) = (1 / 3 : ℝ) ^ (13 + 6 * a) := by
    have hu1' : v (u - 1) = 1 := by
      have := v_eq_of_sub_lt v hna (x := u - 1) (y := -1) (by
        rw [sub_neg_eq_add, sub_add_cancel, AbsoluteValue.map_neg, AbsoluteValue.map_one]
        exact hu1)
      simpa using this
    rw [map_mul, map_mul, map_pow, map_pow, hu1', hd, hu, one_pow, mul_one, ← pow_mul,
      ← pow_add, add_comm]
  rw [hdet]
  rw [v_eq_of_sub_lt v hna (y := d * u ^ a * (u - 1) ^ 2) ?_, hc0v]
  rw [hc0v]
  refine lt_of_le_of_lt hbd ?_
  exact pow_lt_pow_right_of_lt_one₀ hθ0 hθ1 (by omega)

end Top
section Main

variable {R : Type*} [CommRing R] [IsDomain R]

/-- The ultrametric Schur complement computation for the perturbed Hankel determinant. -/
theorem schur_abs_aux (v : AbsoluteValue R ℝ)
    (hna : IsNonarchimedean v) (u d vv t : R)
    (hu : v u = (1 / 3 : ℝ) ^ 6) (hd : v d = (1 / 3 : ℝ) ^ 13)
    (hvv : v vv = (1 / 3 : ℝ) ^ 16) (ht : v t = (1 / 3 : ℝ) ^ 14)
    (z : ℕ → ℤ) (Z h : ℕ → R)
    (hZ : ∀ k, 1 ≤ k → v (Z k - (z k : R)) ≤ (1 / 3 : ℝ) ^ (6 * k + 10))
    (hh : ∀ k, 1 ≤ k → h k = 1 + d * u ^ k + t * vv ^ k * Z k)
    (a n : ℕ) (ha : 1 ≤ a)
    (hW : (1 / 3 : ℝ) ^ 10 <
      v (((Matrix.of fun i j : Fin n => z (a + i + j)).det : ℤ) : R)) :
    v (Matrix.of fun i j : Fin (n + 2) => h (a + i + j)).det =
      (1 / 3 : ℝ) ^ (13 + 6 * a) * ((1 / 3 : ℝ) ^ (26 + 16 * a)) ^ n *
        ((1 / 3 : ℝ) ^ 16) ^ (n * (n - 1)) *
        v (((Matrix.of fun i j : Fin n => z (a + i + j)).det : ℤ) : R) := by
  have hθ0 : (0 : ℝ) < 1 / 3 := by norm_num
  have hθ1 : (1 / 3 : ℝ) < 1 := by norm_num
  set θ : ℝ := 1 / 3 with hθ
  -- basic bounds
  have hu1 : v u < 1 := by
    rw [hu]; exact pow_lt_one₀ hθ0.le hθ1 (by norm_num)
  have h1u : v (1 + u) ≤ 1 := (hna 1 u).trans (max_le (by simp) hu1.le)
  have hd1 : v d ≤ 1 := by
    rw [hd]; exact pow_le_one₀ hθ0.le hθ1.le
  have hT0 : 0 ≤ v t := AbsoluteValue.nonneg v t
  have hρ0 : 0 ≤ v vv := AbsoluteValue.nonneg v vv
  have hρ1 : v vv ≤ 1 := by rw [hvv]; exact pow_le_one₀ hθ0.le hθ1.le
  have hρw : v vv ≤ v u := by
    rw [hvv, hu]; exact pow_le_pow_of_le_one hθ0.le hθ1.le (by norm_num)
  have hρδ : v vv = θ ^ 10 * v u := by rw [hvv, hu, ← pow_add]
  have hZ1 : ∀ k, 1 ≤ k → v (Z k) ≤ 1 := by
    intro k hk
    have : Z k = (z k : R) + (Z k - z k) := by ring
    rw [this]
    refine (hna _ _).trans (max_le (v_intCast_le v hna _) ((hZ k hk).trans ?_))
    exact pow_le_one₀ hθ0.le hθ1.le
  -- the perturbation sequence
  set g : ℕ → R := fun k => t * vv ^ k * Z k with hg_def
  have hg : ∀ k, 1 ≤ k → v (g k) ≤ v t * (v vv) ^ k := by
    intro k hk
    simp only [hg_def, map_mul, map_pow]
    calc v t * v vv ^ k * v (Z k) ≤ v t * v vv ^ k * 1 :=
          mul_le_mul_of_nonneg_left (hZ1 k hk) (by positivity)
      _ = _ := mul_one _
  have hDh : ∀ k, 1 ≤ k → Dop u h k = Dop u g k := by
    intro k hk
    simp only [Dop, hg_def, hh k hk, hh (k + 1) (by omega), hh (k + 2) (by omega)]
    ring
  have hDDh : ∀ k, 1 ≤ k → Dop u (Dop u h) k = Dop u (Dop u g) k := by
    intro k hk
    have e : ∀ f : ℕ → R, Dop u f k = f (k + 2) - (1 + u) * f (k + 1) + u * f k :=
      fun f => rfl
    rw [e (Dop u h), e (Dop u g), hDh k hk, hDh (k + 1) (by omega), hDh (k + 2) (by omega)]
  have hhb : ∀ k, 1 ≤ k → v (h k) ≤ 1 := by
    intro k hk
    rw [hh k hk]
    refine (hna _ _).trans (max_le (v_p_le v hna u d hu1.le hd1 k) ?_)
    refine (hg k hk).trans ?_
    calc v t * v vv ^ k ≤ 1 * 1 :=
          mul_le_mul (by rw [ht]; exact pow_le_one₀ hθ0.le hθ1.le)
            (pow_le_one₀ hρ0 hρ1) (by positivity) zero_le_one
      _ = 1 := one_mul 1
  -- the top block
  set A : Matrix (Fin 2) (Fin 2) R := Matrix.of fun i j : Fin 2 => h (a + i + j) with hA
  set c : R := A.det with hc_def
  have hc : v c = θ ^ (13 + 6 * a) := by
    refine v_det_top v hna u d hu hd h a ha ?_
    intro k hk
    have e : h k - (1 + d * u ^ k) = g k := by rw [hh k (by omega)]; simp [hg_def]
    rw [e]
    refine (hg k (by omega)).trans ?_
    rw [ht, hvv]
    calc θ ^ 14 * (θ ^ 16) ^ k ≤ θ ^ 14 * (θ ^ 16) ^ a :=
          mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one (by positivity)
            (pow_le_one₀ hθ0.le hθ1.le) hk) (by positivity)
      _ = θ ^ (14 + 16 * a) := by rw [← pow_mul, ← pow_add]
  have hC0 : 0 < v c := by rw [hc]; positivity
  have hcne : c ≠ 0 := fun h0 => by rw [h0, map_zero] at hC0; exact lt_irrefl _ hC0
  set F : Matrix (Fin 2) (Fin n) R :=
    Matrix.of fun (s : Fin 2) (j : Fin n) => Dop u h (a + j + s) with hF
  set E : Matrix (Fin n) (Fin 2) R :=
    Matrix.of fun (i : Fin n) (s : Fin 2) => Dop u h (a + i + s) with hE
  set Dm : Matrix (Fin n) (Fin n) R :=
    Matrix.of fun i j : Fin n => Dop u (Dop u h) (a + i + j) with hDm
  have hred : (Matrix.of fun i j : Fin (n + 2) => h (a + i + j)).det =
      (Matrix.fromBlocks A F E Dm).det := det_reduce u h a n
  have hsch := det_schur A F E Dm
  set S : Matrix (Fin n) (Fin n) R := c • Dm - E * A.adjugate * F with hS_def
  -- entry bounds
  set w : ℝ := v u with hw_def
  set T : ℝ := v t with hT_def
  set ρ : ℝ := v vv with hρ_def
  have hw0 : 0 ≤ w := AbsoluteValue.nonneg v u
  have hEb : ∀ (i : Fin n) (s : Fin 2), v (E i s) ≤ w * (T * ρ ^ (a + i)) := by
    intro i s
    have h1 := v_Dop_le v hna u g hT0 hρ0 hρ1 hρw rfl h1u hg (a + i + s) (by omega)
    simp only [hE, Matrix.of_apply]
    rw [hDh _ (by omega)]
    refine h1.trans (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left ?_ hT0) hw0)
    exact pow_le_pow_of_le_one hρ0 hρ1 (by omega)
  have hFb : ∀ (s : Fin 2) (j : Fin n), v (F s j) ≤ w * (T * ρ ^ (a + j)) := by
    intro s j
    have h1 := v_Dop_le v hna u g hT0 hρ0 hρ1 hρw rfl h1u hg (a + j + s) (by omega)
    simp only [hF, Matrix.of_apply]
    rw [hDh _ (by omega)]
    refine h1.trans (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left ?_ hT0) hw0)
    exact pow_le_pow_of_le_one hρ0 hρ1 (by omega)
  have hAb : ∀ i j, v (A i j) ≤ 1 := fun i j => hhb (a + i + j) (by omega)
  have hadj : ∀ i j, v (A.adjugate i j) ≤ 1 := by
    intro i j
    rw [Matrix.adjugate_fin_two]
    fin_cases i <;> fin_cases j <;> simp [hAb]
  have hcorr : ∀ i j, v ((E * A.adjugate * F) i j) ≤
      (w * (T * ρ ^ (a + i))) * (w * (T * ρ ^ (a + j))) := by
    intro i j
    have hB : 0 ≤ (w * (T * ρ ^ (a + i))) * (w * (T * ρ ^ (a + j))) := by positivity
    simp only [Matrix.mul_apply]
    refine v_sum_le v hna _ _ hB fun s' _ => ?_
    have hin : v (∑ s, E i s * A.adjugate s s') ≤ w * (T * ρ ^ (a + i)) := by
      refine v_sum_le v hna _ _ (by positivity) fun s _ => ?_
      rw [map_mul]
      calc v (E i s) * v (A.adjugate s s') ≤ (w * (T * ρ ^ (a + i))) * 1 :=
            mul_le_mul (hEb i s) (hadj s s') (AbsoluteValue.nonneg v _) (by positivity)
        _ = _ := mul_one _
    rw [map_mul]
    exact mul_le_mul hin (hFb s' j) (AbsoluteValue.nonneg v _) (by positivity)
  set δ : ℝ := θ ^ 10 with hδ_def
  set Y : ℝ := w ^ 2 * T * ρ ^ a with hY
  have hρδ' : ρ = δ * w := hρδ
  have hδ0 : 0 ≤ δ := by positivity
  have hδ1 : δ ≤ 1 := pow_le_one₀ hθ0.le hθ1.le
  have hTa : T * ρ ^ a ≤ v c * δ := by
    rw [ht, hvv, hc, hδ_def, ← pow_mul, ← pow_add, ← pow_add]
    exact pow_le_pow_of_le_one hθ0.le hθ1.le (by omega)
  have hDmb : ∀ i j : Fin n, v (Dm i j - t * u ^ 2 * vv ^ (a + i + j) * (z (a + i + j) : R)) ≤
      δ * (w ^ 2 * T * ρ ^ (a + i + j)) := by
    intro i j
    have hk1 : 1 ≤ a + (i : ℕ) + j := by omega
    have e : Dm i j - t * u ^ 2 * vv ^ (a + i + j) * (z (a + i + j) : R) =
        (Dop u (Dop u g) (a + i + j) - u ^ 2 * g (a + i + j)) +
          u ^ 2 * (t * vv ^ (a + i + j)) * (Z (a + i + j) - z (a + i + j)) := by
      simp only [hDm, Matrix.of_apply]
      rw [hDDh _ hk1]
      simp only [hg_def]
      ring
    rw [e]
    refine (hna _ _).trans (max_le ?_ ?_)
    · refine (v_DDop_le v hna u g hT0 hρ0 hρ1 hρw rfl h1u hg _ hk1).trans (le_of_eq ?_)
      rw [pow_succ]
      linear_combination (w * T * ρ ^ (a + (i : ℕ) + j)) * hρδ'
    · simp only [map_mul, map_pow, ← hw_def, ← hT_def, ← hρ_def]
      calc w ^ 2 * (T * ρ ^ (a + (i : ℕ) + j)) * v (Z (a + i + j) - z (a + i + j)) ≤
            w ^ 2 * (T * ρ ^ (a + (i : ℕ) + j)) * δ :=
            mul_le_mul_of_nonneg_left ((hZ _ hk1).trans
              (pow_le_pow_of_le_one hθ0.le hθ1.le (by omega))) (by positivity)
        _ = _ := by ring
  set M0 : Matrix (Fin n) (Fin n) R := Matrix.of fun i j : Fin n =>
      c * t * u ^ 2 * vv ^ (a + i + j) * (z (a + i + j) : R) with hM0
  have hSb : ∀ i j : Fin n, v (S i j - M0 i j) ≤
      δ * (((v c * Y) * ρ ^ (i : ℕ)) * ρ ^ (j : ℕ)) := by
    intro i j
    have e : S i j - M0 i j =
        c * (Dm i j - t * u ^ 2 * vv ^ (a + i + j) * (z (a + i + j) : R)) -
          (E * A.adjugate * F) i j := by
      simp only [hS_def, hM0, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, Matrix.of_apply]
      ring
    rw [e]
    refine (v_sub_le v hna _ _).trans (max_le ?_ ?_)
    · rw [map_mul]
      calc v c * v (Dm i j - t * u ^ 2 * vv ^ (a + i + j) * (z (a + i + j) : R)) ≤
            v c * (δ * (w ^ 2 * T * ρ ^ (a + i + j))) :=
            mul_le_mul_of_nonneg_left (hDmb i j) (AbsoluteValue.nonneg v c)
        _ = _ := by rw [hY]; ring
    · refine (hcorr i j).trans ?_
      calc (w * (T * ρ ^ (a + (i : ℕ)))) * (w * (T * ρ ^ (a + (j : ℕ)))) =
            (T * ρ ^ a) * (w ^ 2 * T * ρ ^ (a + i + j)) := by ring
        _ ≤ (v c * δ) * (w ^ 2 * T * ρ ^ (a + i + j)) :=
            mul_le_mul_of_nonneg_right hTa (by positivity)
        _ = _ := by rw [hY]; ring
  have hM0b : ∀ i j : Fin n, v (M0 i j) ≤ ((v c * Y) * ρ ^ (i : ℕ)) * ρ ^ (j : ℕ) := by
    intro i j
    simp only [hM0, Matrix.of_apply, map_mul, map_pow, ← hw_def, ← hT_def, ← hρ_def]
    calc v c * T * w ^ 2 * ρ ^ (a + (i : ℕ) + j) * v (z (a + i + j) : R) ≤
          v c * T * w ^ 2 * ρ ^ (a + (i : ℕ) + j) * 1 :=
          mul_le_mul_of_nonneg_left (v_intCast_le v hna _) (by positivity)
      _ = _ := by rw [hY]; ring
  -- the determinant of the model matrix
  set κ : ℝ := v c * Y with hκ
  set σ : ℕ := ∑ i ∈ Finset.range n, i with hσ_def
  have hσ : σ * 2 = n * (n - 1) := Finset.sum_range_id_mul_two n
  set κ0 : R := c * t * u ^ 2 * vv ^ a with hκ0
  have hvκ0 : v κ0 = κ := by
    simp only [hκ0, map_mul, map_pow, ← hw_def, ← hT_def, ← hρ_def, hκ, hY]
    ring
  set W : Matrix (Fin n) (Fin n) R := Matrix.of fun i j : Fin n => (z (a + i + j) : R) with hW_def
  have hM0eq : M0 = κ0 • (Matrix.diagonal (fun i : Fin n => vv ^ (i : ℕ)) * W *
      Matrix.diagonal (fun i : Fin n => vv ^ (i : ℕ))) := by
    ext i j
    simp only [hM0, hW_def, hκ0, Matrix.of_apply, Matrix.smul_apply, Matrix.diagonal_mul,
      Matrix.mul_diagonal, smul_eq_mul, pow_add]
    ring
  set V : ℝ := v (((Matrix.of fun i j : Fin n => z (a + i + j)).det : ℤ) : R) with hV
  have hVW : v W.det = V := by
    have := (Int.castRingHom R).map_det (Matrix.of fun i j : Fin n => z (a + i + j))
    rw [hV]
    congr 1
    have e : (Matrix.of fun i j : Fin n => z (a + i + j)).map (fun x : ℤ => (x : R)) = W := by
      ext i j
      simp [hW_def]
    rw [← e]
    simpa [RingHom.mapMatrix_apply] using this.symm
  have hprod : v (∏ i : Fin n, vv ^ (i : ℕ)) = ρ ^ σ := by
    rw [map_prod]
    simp only [map_pow, ← hρ_def]
    rw [Finset.prod_pow_eq_pow_sum, Fin.sum_univ_eq_sum_range (fun i => i) n]
  have hdetM0 : v M0.det = κ ^ n * (ρ ^ σ * V * ρ ^ σ) := by
    rw [hM0eq]
    simp only [Matrix.det_smul, Matrix.det_mul, Matrix.det_diagonal, Fintype.card_fin, map_mul,
      map_pow, hvκ0, hprod, hVW]
  have hρpos : 0 < ρ := by rw [hvv]; positivity
  have hwpos : 0 < w := by rw [hu]; positivity
  have hTpos : 0 < T := by rw [ht]; positivity
  have hκpos : 0 < κ := by rw [hκ, hY]; positivity
  have hprodr : ∏ i : Fin n, (κ * ρ ^ (i : ℕ)) = κ ^ n * ρ ^ σ := by
    rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin,
      Finset.prod_pow_eq_pow_sum, Fin.sum_univ_eq_sum_range (fun i => i) n]
  have hprods : ∏ j : Fin n, ρ ^ (j : ℕ) = ρ ^ σ := by
    rw [Finset.prod_pow_eq_pow_sum, Fin.sum_univ_eq_sum_range (fun i => i) n]
  have hdiffb : v (S.det - M0.det) ≤
      δ * ((∏ i : Fin n, (κ * ρ ^ (i : ℕ))) * ∏ j : Fin n, ρ ^ (j : ℕ)) := by
    have := v_det_sub_le v hna M0 (S - M0) (fun i => κ * ρ ^ (i : ℕ)) (fun j => ρ ^ (j : ℕ))
      hδ0 hδ1 (fun i => by positivity) (fun j => by positivity) hM0b
      (fun i j => by simpa [Matrix.sub_apply] using hSb i j)
    rwa [add_sub_cancel] at this
  have hlt : v (S.det - M0.det) < v M0.det := by
    refine hdiffb.trans_lt ?_
    rw [hprodr, hprods, hdetM0]
    have hpos : 0 < κ ^ n * (ρ ^ σ * ρ ^ σ) := by positivity
    calc δ * (κ ^ n * ρ ^ σ * ρ ^ σ) = (κ ^ n * (ρ ^ σ * ρ ^ σ)) * δ := by ring
      _ < (κ ^ n * (ρ ^ σ * ρ ^ σ)) * V := mul_lt_mul_of_pos_left hW hpos
      _ = _ := by ring
  have hdetS : v S.det = v M0.det := v_eq_of_sub_lt v hna hlt
  -- assembling
  have hsch' : (Matrix.fromBlocks A F E Dm).det * (c * c ^ n) = c ^ 2 * S.det := hsch
  have h2 := congrArg v hsch'
  simp only [map_mul, map_pow, hdetS, hdetM0] at h2
  have hCn : 0 < v c * v c ^ n := by positivity
  have hX : v (Matrix.fromBlocks A F E Dm).det = v c * Y ^ n * ρ ^ (σ + σ) * V := by
    refine mul_right_cancel₀ hCn.ne' ?_
    rw [h2, hκ]
    ring
  have hY' : Y = θ ^ (26 + 16 * a) := by
    rw [hY, hu, ht, hvv, ← pow_mul, ← pow_mul, ← pow_add, ← pow_add]
  have hρσ : ρ ^ (σ + σ) = (θ ^ 16) ^ (n * (n - 1)) := by
    rw [hvv]
    congr 1
    omega
  rw [hred, hX, hY', hρσ, hc]

end Main

end G5

theorem schur_abs {R : Type*} [CommRing R] [IsDomain R] (v : AbsoluteValue R ℝ)
    (hna : IsNonarchimedean v) (u d vv t : R)
    (hu : v u = (1 / 3 : ℝ) ^ 6) (hd : v d = (1 / 3 : ℝ) ^ 13)
    (hvv : v vv = (1 / 3 : ℝ) ^ 16) (ht : v t = (1 / 3 : ℝ) ^ 14)
    (z : ℕ → ℤ) (Z h : ℕ → R)
    (hZ : ∀ k, 1 ≤ k → v (Z k - (z k : R)) ≤ (1 / 3 : ℝ) ^ (6 * k + 10))
    (hh : ∀ k, 1 ≤ k → h k = 1 + d * u ^ k + t * vv ^ k * Z k)
    (a n : ℕ) (ha : 1 ≤ a)
    (hW : (1 / 3 : ℝ) ^ 10 <
      v (((Matrix.of fun i j : Fin n => z (a + i + j)).det : ℤ) : R)) :
    v (Matrix.of fun i j : Fin (n + 2) => h (a + i + j)).det =
      (1 / 3 : ℝ) ^ (13 + 6 * a) * ((1 / 3 : ℝ) ^ (26 + 16 * a)) ^ n *
        ((1 / 3 : ℝ) ^ 16) ^ (n * (n - 1)) *
        v (((Matrix.of fun i j : Fin n => z (a + i + j)).det : ℤ) : R) :=
  G5.schur_abs_aux v hna u d vv t hu hd hvv ht z Z h hZ hh a n ha hW

namespace G2

/-- `2`-adic valuation of the rescaling factor of `PrimPoly`. -/
theorem val_kappa {k2 k3 : ℤ} {C6 : ℕ} (hC6 : 0 < C6) (hcop : Nat.Coprime C6 6) :
    padicValRat 2 ((2 : ℚ) ^ (-k2) * 3 ^ (-k3) / C6) = -k2 := by
  have h2 : ¬ 2 ∣ C6 := fun h => by
    have := Nat.dvd_gcd h (by norm_num : 2 ∣ 6)
    rw [hcop] at this; omega
  have h3 : padicValRat 2 (3 : ℚ) = 0 := by
    have := padicValRat.of_nat (p := 2) (n := 3)
    rw [padicValNat.eq_zero_of_not_dvd (by norm_num)] at this
    exact_mod_cast this
  have hC : padicValRat 2 (C6 : ℚ) = 0 := by
    rw [padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd h2]; rfl
  rw [padicValRat.div (by positivity) (by positivity),
    padicValRat.mul (by positivity) (by positivity)]
  have h22 : padicValRat 2 (2 : ℚ) = 1 := padicValRat.self (by norm_num)
  simp [hC, h3, h22]

/-- `∑_(i<N) i = N(N-1)/2`. -/
theorem sum_range_id' (N : ℕ) : ∑ i ∈ Finset.range N, (i : ℚ) = N * (N - 1) / 2 := by
  induction N with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih]; push_cast; ring

/-- `∑_(i<N) i² = N(N-1)(2N-1)/6`. -/
theorem sum_range_sq (N : ℕ) :
    ∑ i ∈ Finset.range N, (i : ℚ) ^ 2 = N * (N - 1) * (2 * N - 1) / 6 := by
  induction N with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih]; push_cast; ring

variable {N : ℕ}

/-- The displacement `T(σ) = ∑ (i - σ i)²`. -/
def Tdisp (σ : Equiv.Perm (Fin N)) : ℚ := ∑ i : Fin N, (((i : ℕ) : ℚ) - ((σ i : ℕ) : ℚ)) ^ 2

theorem Tdisp_nonneg (σ : Equiv.Perm (Fin N)) : 0 ≤ Tdisp σ :=
  Finset.sum_nonneg fun _ _ => sq_nonneg _

theorem Tdisp_eq_zero {σ : Equiv.Perm (Fin N)} (h : Tdisp σ = 0) : σ = 1 := by
  have := (Finset.sum_eq_zero_iff_of_nonneg (fun (i : Fin N) _ => sq_nonneg
    (((i : ℕ) : ℚ) - ((σ i : ℕ) : ℚ)))).1 h
  refine Equiv.ext fun i => ?_
  have h0 := this i (Finset.mem_univ i)
  have : ((i : ℕ) : ℚ) = ((σ i : ℕ) : ℚ) := by nlinarith
  have h1 : (i : ℕ) = (σ i : ℕ) := by exact_mod_cast this
  simpa using (Fin.ext h1).symm

theorem perm_sum (a : ℕ) (σ : Equiv.Perm (Fin N)) :
    ∑ i : Fin N, (((a + i + σ i : ℕ)) : ℚ) = N * ((a : ℚ) + N - 1) := by
  have hs1 : ∑ i : Fin N, ((σ i : ℕ) : ℚ) = ∑ i : Fin N, ((i : ℕ) : ℚ) :=
    Equiv.sum_comp σ (fun j : Fin N => ((j : ℕ) : ℚ))
  have h1 : ∑ i : Fin N, ((i : ℕ) : ℚ) = N * (N - 1) / 2 := by
    rw [Fin.sum_univ_eq_sum_range (fun i : ℕ => (i : ℚ)) N]; exact sum_range_id' N
  push_cast
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul]
  rw [hs1, h1]; ring

theorem perm_sq (a : ℕ) (σ : Equiv.Perm (Fin N)) :
    ∑ i : Fin N, (((a + i + σ i : ℕ)) : ℚ) ^ 2 + Tdisp σ =
      N * ((a : ℚ) + N - 1) ^ 2 + 2 * Delta N := by
  have hs1 : ∑ i : Fin N, ((σ i : ℕ) : ℚ) = ∑ i : Fin N, ((i : ℕ) : ℚ) :=
    Equiv.sum_comp σ (fun j : Fin N => ((j : ℕ) : ℚ))
  have hs2 : ∑ i : Fin N, ((σ i : ℕ) : ℚ) ^ 2 = ∑ i : Fin N, ((i : ℕ) : ℚ) ^ 2 :=
    Equiv.sum_comp σ (fun j : Fin N => ((j : ℕ) : ℚ) ^ 2)
  have h1 : ∑ i : Fin N, ((i : ℕ) : ℚ) = N * (N - 1) / 2 := by
    rw [Fin.sum_univ_eq_sum_range (fun i : ℕ => (i : ℚ)) N]; exact sum_range_id' N
  have h2 : ∑ i : Fin N, ((i : ℕ) : ℚ) ^ 2 = N * (N - 1) * (2 * N - 1) / 6 := by
    rw [Fin.sum_univ_eq_sum_range (fun i : ℕ => (i : ℚ) ^ 2) N]; exact sum_range_sq N
  have key : ∑ i : Fin N, ((((a + i + σ i : ℕ)) : ℚ) ^ 2 +
      (((i : ℕ) : ℚ) - ((σ i : ℕ) : ℚ)) ^ 2) = N * ((a : ℚ) + N - 1) ^ 2 + 2 * Delta N := by
    have : ∀ i : Fin N, ((((a + i + σ i : ℕ)) : ℚ) ^ 2 +
        (((i : ℕ) : ℚ) - ((σ i : ℕ) : ℚ)) ^ 2) =
        (a : ℚ) ^ 2 + 2 * a * ((i : ℕ) : ℚ) + 2 * a * ((σ i : ℕ) : ℚ) +
          2 * ((i : ℕ) : ℚ) ^ 2 + 2 * ((σ i : ℕ) : ℚ) ^ 2 := fun i => by push_cast; ring
    rw [Finset.sum_congr rfl fun i _ => this i]
    simp only [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul]
    rw [hs1, hs2, h1, h2, Delta]; ring
  rw [Tdisp, ← Finset.sum_add_distrib]; exact key

theorem Tdisp_le (a : ℕ) (σ : Equiv.Perm (Fin N)) : Tdisp σ ≤ 2 * Delta N := by
  have h1 := perm_sum a σ
  have h2 := perm_sq a σ
  generalize (a : ℚ) + N - 1 = m at h1 h2
  have : 0 ≤ ∑ i : Fin N, ((((a + i + σ i : ℕ)) : ℚ) - m) ^ 2 :=
    Finset.sum_nonneg fun _ _ => sq_nonneg _
  have e : ∑ i : Fin N, ((((a + i + σ i : ℕ)) : ℚ) - m) ^ 2 =
      ∑ i : Fin N, (((a + i + σ i : ℕ)) : ℚ) ^ 2 - N * m ^ 2 := by
    have : ∀ i : Fin N, ((((a + i + σ i : ℕ)) : ℚ) - m) ^ 2 =
        (((a + i + σ i : ℕ)) : ℚ) ^ 2 - 2 * m * (((a + i + σ i : ℕ)) : ℚ) + m ^ 2 :=
      fun i => by ring
    rw [Finset.sum_congr rfl fun i _ => this i]
    simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [h1]; ring
  nlinarith [Tdisp_nonneg σ]

/-- `∑ binom(u_i, 2) = S - T/2`-type formula. -/
theorem perm_choose (a : ℕ) (σ : Equiv.Perm (Fin N)) :
    ∑ i : Fin N, (((a + i + σ i).choose 2 : ℕ) : ℚ) =
      (N * ((a : ℚ) + N - 1) ^ 2 + 2 * Delta N - Tdisp σ - N * ((a : ℚ) + N - 1)) / 2 := by
  have h1 := perm_sum a σ
  have h2 := perm_sq a σ
  have : ∀ i : Fin N, (((a + i + σ i).choose 2 : ℕ) : ℚ) =
      ((((a + i + σ i : ℕ)) : ℚ) ^ 2 - (((a + i + σ i : ℕ)) : ℚ)) / 2 := fun i => by
    rw [Nat.cast_choose_two]; ring
  rw [Finset.sum_congr rfl fun i _ => this i, ← Finset.sum_div, Finset.sum_sub_distrib]
  congr 1
  linarith

theorem Ssum_eq (a N : ℕ) :
    (Ssum a N : ℚ) = (N * ((a : ℚ) + N - 1) ^ 2 + 2 * Delta N - N * ((a : ℚ) + N - 1)) / 2 := by
  have h := perm_choose a (1 : Equiv.Perm (Fin N))
  have h0 : Tdisp (1 : Equiv.Perm (Fin N)) = 0 := by simp [Tdisp]
  rw [h0, sub_zero] at h
  rw [← h, Ssum, Nat.cast_sum,
    ← Fin.sum_univ_eq_sum_range (fun i => (((a + 2 * i).choose 2 : ℕ) : ℚ)) N]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [two_mul, add_assoc]

theorem Hval_eq {D : ℚ[X]} {k2 k3 : ℤ} {C6 : ℕ} {P : ℤ[X]} (hP : PrimPoly D k2 k3 C6 P) :
    (aeval ξ P ≠ 0 ↔ aeval ξ D ≠ 0) ∧
    (aeval ξ D ≠ 0 → Hval P = Padic.valuation (aeval ξ D) - k2) := by
  obtain ⟨hC6, hcop, -, hmap⟩ := hP
  have hκ0 : ((2 : ℚ) ^ (-k2) * 3 ^ (-k3) / C6) ≠ 0 := by positivity
  have hPe : aeval ξ P = (((2 : ℚ) ^ (-k2) * 3 ^ (-k3) / C6 : ℚ) : ℚ_[2]) * aeval ξ D := by
    have h := congrArg (aeval ξ) hmap
    rw [← algebraMap_int_eq, aeval_map_algebraMap] at h
    rw [h, map_mul, aeval_C]
    rfl
  have hκ : (((2 : ℚ) ^ (-k2) * 3 ^ (-k3) / C6 : ℚ) : ℚ_[2]) ≠ 0 := by exact_mod_cast hκ0
  refine ⟨?_, fun hD => ?_⟩
  · rw [hPe]
    exact ⟨fun h hD => h (by rw [hD, mul_zero]), fun h => mul_ne_zero hκ h⟩
  · unfold Hval
    rw [hPe, Padic.valuation_mul hκ hD, Padic.valuation_ratCast, G2.val_kappa hC6 hcop]
    ring

/-! ### Ultrametric bounds on determinants -/

theorem sum_bound {R : Type*} [AddCommMonoid R] (v : R → ℝ) (hv0 : v 0 = 0)
    (hadd : ∀ x y, v (x + y) ≤ max (v x) (v y)) {ι : Type*} (s : Finset ι) (g : ι → R) {B : ℝ}
    (hB : 0 ≤ B) (h : ∀ i ∈ s, v (g i) ≤ B) : v (∑ i ∈ s, g i) ≤ B := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [hv0, hB]
  | insert a s ha ih =>
    rw [Finset.sum_insert ha]
    exact (hadd _ _).trans (max_le (h a (by simp)) (ih fun i hi => h i (by simp [hi])))

theorem det_pred {T : Type*} [CommRing T] (Q : ℝ → T → Prop)
    (hmono : ∀ B B' x, B ≤ B' → Q B x → Q B' x)
    (hone : Q 1 1) (hzero : ∀ B, 0 ≤ B → Q B 0)
    (hadd : ∀ B x y, Q B x → Q B y → Q B (x + y))
    (hneg : ∀ B x, Q B x → Q B (-x))
    (hmul : ∀ B B' x y, 0 ≤ B → 0 ≤ B' → Q B x → Q B' y → Q (B * B') (x * y))
    {n : ℕ} (M : Matrix (Fin n) (Fin n) T) (β : Fin n → Fin n → ℝ) (hβ : ∀ i j, 0 ≤ β i j)
    (hM : ∀ i j, Q (β i j) (M i j)) (B : ℝ)
    (hB : ∀ σ : Equiv.Perm (Fin n), ∏ i, β i (σ i) ≤ B) : Q B M.det := by
  rw [← Matrix.det_transpose, Matrix.det_apply']
  refine Finset.sum_induction _ (Q B) (hadd B) (hzero B ?_) fun σ _ => ?_
  · exact (Finset.prod_nonneg fun i _ => hβ i _).trans (hB 1)
  have hprod : ∀ s : Finset (Fin n), Q (∏ i ∈ s, β i (σ i)) (∏ i ∈ s, M i (σ i)) := by
    intro s
    induction s using Finset.induction_on with
    | empty => simpa using hone
    | insert a s ha ih =>
      rw [Finset.prod_insert ha, Finset.prod_insert ha]
      exact hmul _ _ _ _ (hβ _ _) (Finset.prod_nonneg fun i _ => hβ i _) (hM _ _) ih
  have h1 := hmono _ _ _ (hB σ) (hprod Finset.univ)
  simp only [Matrix.transpose_apply]
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h
  · simp [h]; exact h1
  · simp [h]; exact hneg _ _ h1

theorem isNonarch_padic (q : ℕ) [Fact q.Prime] : IsNonarchimedean (Rat.AbsoluteValue.padic q) :=
  fun x y => by
    simp only [Rat.AbsoluteValue.padic_eq_padicNorm]
    exact_mod_cast padicNorm.nonarchimedean

/-- A coefficientwise bound on a determinant of polynomials. -/
theorem det_coeff_bound (w : AbsoluteValue ℚ ℝ) (hna : IsNonarchimedean w) {n : ℕ}
    (M : Matrix (Fin n) (Fin n) ℚ[X]) (β : Fin n → Fin n → ℝ) (hβ : ∀ i j, 0 ≤ β i j)
    (hM : ∀ i j k, w ((M i j).coeff k) ≤ β i j) (B : ℝ)
    (hB : ∀ σ : Equiv.Perm (Fin n), ∏ i, β i (σ i) ≤ B) (k : ℕ) : w (M.det.coeff k) ≤ B := by
  refine det_pred (fun B (f : ℚ[X]) => ∀ k, w (f.coeff k) ≤ B) ?_ ?_ ?_ ?_ ?_ ?_ M β hβ hM B hB k
  · exact fun B B' x h hx k => (hx k).trans h
  · intro k
    rw [coeff_one]
    split_ifs <;> simp
  · intro B hB k
    simpa using hB
  · intro B x y hx hy k
    rw [coeff_add]
    exact (hna _ _).trans (max_le (hx k) (hy k))
  · intro B x hx k
    rw [coeff_neg, AbsoluteValue.map_neg]
    exact hx k
  · intro B B' x y hB hB' hx hy k
    rw [coeff_mul]
    refine sum_bound w (by simp) hna _ _ (mul_nonneg hB hB') fun z _ => ?_
    rw [map_mul]
    exact mul_le_mul (hx _) (hy _) (by positivity) hB

/-- A bound on a determinant over `ℚ_[2]`. -/
theorem det_norm_bound {n : ℕ} (M : Matrix (Fin n) (Fin n) ℚ_[2]) (β : Fin n → Fin n → ℝ)
    (hβ : ∀ i j, 0 ≤ β i j) (hM : ∀ i j, ‖M i j‖ ≤ β i j) (B : ℝ)
    (hB : ∀ σ : Equiv.Perm (Fin n), ∏ i, β i (σ i) ≤ B) : ‖M.det‖ ≤ B := by
  refine det_pred (fun B (x : ℚ_[2]) => ‖x‖ ≤ B) ?_ ?_ ?_ ?_ ?_ ?_ M β hβ hM B hB
  · exact fun B B' x h hx => hx.trans h
  · simp
  · intro B hB; simpa using hB
  · intro B x y hx hy
    exact (Padic.nonarchimedean x y).trans (max_le hx hy)
  · intro B x hx
    rwa [norm_neg]
  · intro B B' x y hB hB' hx hy
    rw [norm_mul]
    exact mul_le_mul hx hy (norm_nonneg _) hB

/-! ### Valuation lower bounds from norm bounds -/

theorem prod_zpow_sum (c : ℝ) (hc : c ≠ 0) {ι : Type*} (s : Finset ι) (e : ι → ℤ) :
    ∏ i ∈ s, c ^ e i = c ^ ∑ i ∈ s, e i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => rw [Finset.prod_insert ha, Finset.sum_insert ha, zpow_add₀ hc, ih]

theorem padic_apply_of_ne (q : ℕ) [Fact q.Prime] {x : ℚ} (hx : x ≠ 0) :
    Rat.AbsoluteValue.padic q x = (q : ℝ) ^ (-padicValRat q x) := by
  rw [Rat.AbsoluteValue.padic_eq_padicNorm, padicNorm.eq_zpow_of_nonzero hx]
  simp

theorem val_ge_of_bound (q : ℕ) [Fact q.Prime] {x : ℚ} (hx : x ≠ 0) {s : ℤ}
    (h : Rat.AbsoluteValue.padic q x ≤ (q : ℝ) ^ (-s)) : s ≤ padicValRat q x := by
  rw [padic_apply_of_ne q hx] at h
  have hq : (1 : ℝ) < q := by exact_mod_cast (Fact.out : q.Prime).one_lt
  have := (zpow_le_zpow_iff_right₀ hq).1 h
  omega

theorem coeff_val_ge (q : ℕ) [Fact q.Prime] {n : ℕ} (M : Matrix (Fin n) (Fin n) ℚ[X]) (a : ℕ)
    (e : ℕ → ℤ)
    (hM : ∀ (i j : Fin n) k,
      Rat.AbsoluteValue.padic q ((M i j).coeff k) ≤ (q : ℝ) ^ (-e (a + i + j)))
    (s0 : ℤ) (hs0 : ∀ σ : Equiv.Perm (Fin n), s0 ≤ ∑ i, e (a + i + σ i)) (k : ℕ)
    (hk : M.det.coeff k ≠ 0) : s0 ≤ padicValRat q (M.det.coeff k) := by
  have hq : (1 : ℝ) < q := by exact_mod_cast (Fact.out : q.Prime).one_lt
  have hq0 : (q : ℝ) ≠ 0 := by positivity
  refine val_ge_of_bound q hk ?_
  refine det_coeff_bound _ (isNonarch_padic q) M (fun i j => (q : ℝ) ^ (-e (a + i + j)))
    (fun i j => by positivity) hM _ ?_ k
  intro σ
  rw [prod_zpow_sum _ hq0]
  refine zpow_le_zpow_right₀ hq.le ?_
  have := hs0 σ
  rw [Finset.sum_neg_distrib]
  omega

theorem norm_val_ge {n : ℕ} (M : Matrix (Fin n) (Fin n) ℚ_[2]) (a : ℕ) (e : ℕ → ℤ)
    (hM : ∀ i j : Fin n, ‖M i j‖ ≤ (2 : ℝ) ^ (-e (a + i + j))) (s0 : ℤ)
    (hs0 : ∀ σ : Equiv.Perm (Fin n), s0 ≤ ∑ i, e (a + i + σ i)) (hne : M.det ≠ 0) :
    s0 ≤ Padic.valuation M.det := by
  have hq : (1 : ℝ) < 2 := by norm_num
  have hb := det_norm_bound M (fun i j => (2 : ℝ) ^ (-e (a + i + j))) (fun i j => by positivity)
    hM ((2 : ℝ) ^ (-s0)) (fun σ => by
      rw [prod_zpow_sum _ (by norm_num)]
      refine zpow_le_zpow_right₀ hq.le ?_
      have := hs0 σ
      rw [Finset.sum_neg_distrib]
      omega)
  rw [Padic.norm_eq_zpow_neg_valuation hne] at hb
  have hb' : ((2 : ℕ) : ℝ) ^ (-Padic.valuation M.det) ≤ ((2 : ℕ) : ℝ) ^ (-s0) := by
    exact_mod_cast hb
  have := (zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℝ) < ((2 : ℕ) : ℝ))).1 hb'
  omega

theorem alpha_ne (k : ℕ) : alpha k ≠ 0 := by
  intro h
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp [alpha] at h
  · have := v3_alpha k
    rw [h] at this
    simp at this
    have h1 : (0 : ℤ) < k := by exact_mod_cast hk
    nlinarith [sq_nonneg (k : ℤ)]

/-! ### Values of the adic absolute values -/

theorem w2_two : Rat.AbsoluteValue.padic 2 (2 : ℚ) = 1 / 2 := by
  have h : padicNorm 2 2 = 2⁻¹ := by exact_mod_cast padicNorm.padicNorm_p_of_prime (p := 2)
  show ((padicNorm 2 2 : ℚ) : ℝ) = 1 / 2
  rw [h]; norm_num

theorem w2_three : Rat.AbsoluteValue.padic 2 (3 : ℚ) = 1 := by
  have h : padicNorm 2 3 = 1 := by
    exact_mod_cast padicNorm.padicNorm_of_prime_of_ne (p := 2) (q := 3) (by norm_num)
  show ((padicNorm 2 3 : ℚ) : ℝ) = 1
  rw [h]; norm_num

theorem w3_two : Rat.AbsoluteValue.padic 3 (2 : ℚ) = 1 := by
  have h : padicNorm 3 2 = 1 := by
    exact_mod_cast padicNorm.padicNorm_of_prime_of_ne (p := 3) (q := 2) (by norm_num)
  show ((padicNorm 3 2 : ℚ) : ℝ) = 1
  rw [h]; norm_num

theorem w3_three : Rat.AbsoluteValue.padic 3 (3 : ℚ) = 1 / 3 := by
  have h : padicNorm 3 3 = 3⁻¹ := by exact_mod_cast padicNorm.padicNorm_p_of_prime (p := 3)
  show ((padicNorm 3 3 : ℚ) : ℝ) = 1 / 3
  rw [h]; norm_num

theorem w2_lam_pow (p ell : ℤ) (b : ℕ) :
    Rat.AbsoluteValue.padic 2 (lam p ell ^ b) = (2 : ℝ) ^ (-(p * b)) := by
  rw [lam, map_pow, map_mul, map_zpow₀, map_zpow₀, w2_two, w2_three, one_zpow, mul_one,
    one_div, inv_zpow', ← zpow_natCast, ← zpow_mul, neg_mul]

theorem w3_lam_pow (p ell : ℤ) (b : ℕ) :
    Rat.AbsoluteValue.padic 3 (lam p ell ^ b) = (3 : ℝ) ^ (-(ell * b)) := by
  rw [lam, map_pow, map_mul, map_zpow₀, map_zpow₀, w3_two, w3_three, one_zpow, one_mul,
    one_div, inv_zpow', ← zpow_natCast, ← zpow_mul, neg_mul]

theorem w2_alpha (k : ℕ) : Rat.AbsoluteValue.padic 2 (alpha k) = 1 := by
  rw [padic_apply_of_ne 2 (alpha_ne k), v2_alpha]; simp

theorem w2_27 : Rat.AbsoluteValue.padic 2 (27 : ℚ) = 1 := by
  have : (27 : ℚ) = 3 ^ 3 := by norm_num
  rw [this, map_pow, w2_three]; simp

theorem w3_27 : Rat.AbsoluteValue.padic 3 (27 : ℚ) = (1 / 3 : ℝ) ^ 3 := by
  have : (27 : ℚ) = 3 ^ 3 := by norm_num
  rw [this, map_pow, w3_three]

theorem w3_alpha (k : ℕ) :
    Rat.AbsoluteValue.padic 3 (alpha k) = (3 : ℝ) ^ ((16 * k ^ 2 + 37 * k : ℕ) : ℤ) := by
  rw [padic_apply_of_ne 3 (alpha_ne k), v3_alpha]; simp

/-- Coefficients of an entry of `Dmat`. -/
theorem entry_coeff (w : AbsoluteValue ℚ ℝ) (c : ℚ) (k : ℕ) {K : ℝ}
    (hα : w (alpha k) ≤ K) (h27 : w 27 ≤ K) (n : ℕ) :
    w ((C c * A k).coeff n) ≤ w c * K := by
  have hK : 0 ≤ K := (w.nonneg _).trans hα
  have e0 : (C 27 * X + C (alpha k)).coeff 0 = alpha k := by simp
  have e1 : (C 27 * X + C (alpha k)).coeff 1 = 27 := by simp
  have e2 : ∀ n : ℕ, (C 27 * X + C (alpha k)).coeff (n + 1 + 1) = 0 := fun n => by
    simp
  rw [A, coeff_C_mul]
  rcases n with _ | _ | n
  · rw [e0, map_mul]
    exact mul_le_mul_of_nonneg_left hα (w.nonneg _)
  · rw [zero_add, e1, map_mul]
    exact mul_le_mul_of_nonneg_left h27 (w.nonneg _)
  · rw [e2, mul_zero, map_zero]
    exact mul_nonneg (w.nonneg _) hK

/-! ### The face `k2 = p S` -/

theorem bsum_eq (a : ℕ) (σ : Equiv.Perm (Fin N)) :
    ((∑ i : Fin N, (a + i + σ i).choose 2 : ℕ) : ℚ) = (Ssum a N : ℚ) - Tdisp σ / 2 := by
  rw [Ssum_eq, Nat.cast_sum]
  rw [perm_choose a σ]; ring

theorem bsum_le (a : ℕ) (σ : Equiv.Perm (Fin N)) :
    ∑ i : Fin N, (a + i + σ i).choose 2 ≤ Ssum a N := by
  have h := bsum_eq a σ
  have := Tdisp_nonneg σ
  have : ((∑ i : Fin N, (a + i + σ i).choose 2 : ℕ) : ℚ) ≤ (Ssum a N : ℚ) := by linarith
  exact_mod_cast this

theorem bsum_lt (a : ℕ) {σ : Equiv.Perm (Fin N)} (hσ : σ ≠ 1) :
    ∑ i : Fin N, (a + i + σ i).choose 2 < Ssum a N := by
  have h := bsum_eq a σ
  have h0 : 0 < Tdisp σ := lt_of_le_of_ne (Tdisp_nonneg σ) fun h => hσ (Tdisp_eq_zero h.symm)
  have : ((∑ i : Fin N, (a + i + σ i).choose 2 : ℕ) : ℚ) < (Ssum a N : ℚ) := by linarith
  exact_mod_cast this

theorem add_eq_of_lt (w : AbsoluteValue ℚ ℝ) (hna : IsNonarchimedean w) {x y : ℚ}
    (h : w y < w x) : w (x + y) = w x := by
  refine le_antisymm ((hna _ _).trans (max_le le_rfl h.le)) ?_
  have h1 : w x ≤ max (w (x + y)) (w (-y)) := by
    have := hna (x + y) (-y)
    simpa using this
  rw [AbsoluteValue.map_neg] at h1
  rcases le_max_iff.1 h1 with h2 | h2
  · exact h2
  · exact absurd h (not_lt.2 h2)

theorem k2_coeff_ge (a N : ℕ) (p ell : ℤ) (hp : p < 0) (k : ℕ)
    (hk : (Dpoly a N p ell).coeff k ≠ 0) :
    p * Ssum a N ≤ padicValRat 2 ((Dpoly a N p ell).coeff k) := by
  refine coeff_val_ge 2 (Dmat a N p ell) a (fun u => p * ((u.choose 2 : ℕ) : ℤ)) ?_
    (p * Ssum a N) ?_ k hk
  · intro i j n
    have := entry_coeff (Rat.AbsoluteValue.padic 2) (lam p ell ^ (a + i + j).choose 2)
      (a + i + j) (K := 1) (by rw [w2_alpha]) (by rw [w2_27]) n
    rw [w2_lam_pow, mul_one] at this
    simpa [Dmat] using this
  · intro σ
    have := bsum_le a σ
    have h : ((∑ i : Fin N, (a + i + σ i).choose 2 : ℕ) : ℤ) ≤ (Ssum a N : ℤ) := by
      exact_mod_cast this
    push_cast at h
    rw [← Finset.mul_sum]
    nlinarith

/-- The constant coefficient of `D` as a rational determinant. -/
theorem const_coeff_eq (a N : ℕ) (p ell : ℤ) :
    (Dpoly a N p ell).coeff 0 =
      ∑ σ : Equiv.Perm (Fin N), ((Equiv.Perm.sign σ : ℤ) : ℚ) *
        ∏ i : Fin N, (lam p ell ^ (a + i + σ i).choose 2 * alpha (a + i + σ i)) := by
  have h : (Dpoly a N p ell).coeff 0 =
      (Matrix.of fun i j : Fin N => lam p ell ^ (a + i + j).choose 2 * alpha (a + i + j)).det := by
    rw [coeff_zero_eq_eval_zero, Dpoly, ← Polynomial.coe_evalRingHom, RingHom.map_det]
    congr 1
    ext i j
    simp [Dmat, A]
  rw [h, ← Matrix.det_transpose, Matrix.det_apply']
  simp [Matrix.transpose_apply]

theorem const_coeff_val (a N : ℕ) (p ell : ℤ) (hp : p < 0) :
    (Dpoly a N p ell).coeff 0 ≠ 0 ∧ padicValRat 2 ((Dpoly a N p ell).coeff 0) = p * Ssum a N := by
  set w : AbsoluteValue ℚ ℝ := Rat.AbsoluteValue.padic 2 with hw
  have hna : IsNonarchimedean w := isNonarch_padic 2
  have hT : ∀ σ : Equiv.Perm (Fin N), w (((Equiv.Perm.sign σ : ℤ) : ℚ) *
      ∏ i : Fin N, (lam p ell ^ (a + i + σ i).choose 2 * alpha (a + i + σ i))) =
      (2 : ℝ) ^ (-(p * ((∑ i : Fin N, (a + i + σ i).choose 2 : ℕ) : ℤ))) := by
    intro σ
    have hs : w ((Equiv.Perm.sign σ : ℤ) : ℚ) = 1 := by
      rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [h]
    rw [map_mul, hs, one_mul, map_prod]
    simp only [map_mul, hw, w2_lam_pow, w2_alpha, mul_one]
    rw [prod_zpow_sum _ (by norm_num)]
    push_cast
    rw [Finset.mul_sum, ← Finset.sum_neg_distrib]
  have hlt : ∀ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin N)),
      w (((Equiv.Perm.sign σ : ℤ) : ℚ) *
      ∏ i : Fin N, (lam p ell ^ (a + i + σ i).choose 2 * alpha (a + i + σ i))) ≤
      (2 : ℝ) ^ (-(p * ((Ssum a N : ℤ) - 1))) := by
    intro σ hσ
    rw [hT]
    refine zpow_le_zpow_right₀ (by norm_num) ?_
    have := bsum_lt a (Finset.ne_of_mem_erase hσ)
    have h : ((∑ i : Fin N, (a + i + σ i).choose 2 : ℕ) : ℤ) ≤ (Ssum a N : ℤ) - 1 := by
      have : ((∑ i : Fin N, (a + i + σ i).choose 2 : ℕ) : ℤ) < (Ssum a N : ℤ) := by
        exact_mod_cast this
      omega
    nlinarith
  have hsum : w (∑ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin N)),
      ((Equiv.Perm.sign σ : ℤ) : ℚ) *
        ∏ i : Fin N, (lam p ell ^ (a + i + σ i).choose 2 * alpha (a + i + σ i))) <
      (2 : ℝ) ^ (-(p * (Ssum a N : ℤ))) := by
    refine lt_of_le_of_lt (sum_bound w (by simp) hna _ _ (by positivity) hlt) ?_
    refine zpow_lt_zpow_right₀ (by norm_num) ?_
    nlinarith
  have h1 : w (((Equiv.Perm.sign (1 : Equiv.Perm (Fin N))  : ℤ) : ℚ) *
      ∏ i : Fin N, (lam p ell ^ (a + i + (1 : Equiv.Perm (Fin N)) i).choose 2 *
        alpha (a + i + (1 : Equiv.Perm (Fin N)) i))) = (2 : ℝ) ^ (-(p * (Ssum a N : ℤ))) := by
    rw [hT]
    have h := bsum_eq a (1 : Equiv.Perm (Fin N))
    have h0 : Tdisp (1 : Equiv.Perm (Fin N)) = 0 := by simp [Tdisp]
    rw [h0] at h
    have : ((∑ i : Fin N, (a + i + (1 : Equiv.Perm (Fin N)) i).choose 2 : ℕ) : ℤ) =
        (Ssum a N : ℤ) := by
      have : ((∑ i : Fin N, (a + i + (1 : Equiv.Perm (Fin N)) i).choose 2 : ℕ) : ℚ) =
          (Ssum a N : ℚ) := by linarith
      exact_mod_cast this
    rw [this]
  have hval : w ((Dpoly a N p ell).coeff 0) = (2 : ℝ) ^ (-(p * (Ssum a N : ℤ))) := by
    rw [const_coeff_eq, ← Finset.add_sum_erase _ _ (Finset.mem_univ (1 : Equiv.Perm (Fin N))),
      add_eq_of_lt w hna (by rw [h1]; exact hsum), h1]
  have hne : (Dpoly a N p ell).coeff 0 ≠ 0 := by
    intro h
    rw [h, map_zero] at hval
    exact (zpow_pos (by norm_num : (0 : ℝ) < 2) _).ne hval
  refine ⟨hne, ?_⟩
  have := padic_apply_of_ne 2 hne
  rw [hw] at hval
  rw [hval] at this
  have h2 := zpow_right_injective₀ (by norm_num : (0 : ℝ) < ((2 : ℕ) : ℝ))
    (by norm_num : ((2 : ℕ) : ℝ) ≠ 1) (by simpa using this)
  omega

theorem faces_k2' (a N : ℕ) (p ell k2 : ℤ) (hp : p < 0)
    (hk2 : IsMinVal 2 (Dpoly a N p ell) k2) : k2 = p * Ssum a N := by
  obtain ⟨⟨n, hn, hv⟩, hmin⟩ := hk2
  have h1 := k2_coeff_ge a N p ell hp n hn
  rw [hv] at h1
  obtain ⟨h0, h0v⟩ := const_coeff_val a N p ell hp
  have h2 := hmin 0 h0
  rw [h0v] at h2
  omega

/-! ### The face `eta3 ≥ 0` -/

/-- The exponent of the `3`-adic bound of an entry. -/
def e3 (ell : ℤ) (u : ℕ) : ℤ := ell * ((u.choose 2 : ℕ) : ℤ) - ((16 * u ^ 2 + 37 * u : ℕ) : ℤ)

theorem e3_sum (a : ℕ) (ell : ℤ) (σ : Equiv.Perm (Fin N)) :
    ((∑ i : Fin N, e3 ell (a + i + σ i) : ℤ) : ℚ) =
      ((ell : ℚ) / 2 - 16) * (N * ((a : ℚ) + N - 1) ^ 2 + 2 * Delta N - Tdisp σ) -
        ((ell : ℚ) / 2 + 37) * (N * ((a : ℚ) + N - 1)) := by
  have hp : ∀ x : ℕ, ((e3 ell x : ℤ) : ℚ) =
      ((ell : ℚ) / 2 - 16) * (x : ℚ) ^ 2 - ((ell : ℚ) / 2 + 37) * (x : ℚ) := by
    intro x
    unfold e3
    push_cast [Nat.cast_choose_two]
    ring
  have h1 := perm_sum a σ
  have h2 := perm_sq a σ
  rw [Int.cast_sum, Finset.sum_congr rfl fun i _ => hp (a + i + σ i)]
  simp only [Finset.sum_sub_distrib, ← Finset.mul_sum]
  have h2' : ∑ i : Fin N, (((a + i + σ i : ℕ)) : ℚ) ^ 2 =
      N * ((a : ℚ) + N - 1) ^ 2 + 2 * Delta N - Tdisp σ := by linarith
  rw [h1, h2']

theorem e3_lower (a N : ℕ) (hN : 1 ≤ N) (ell : ℤ) (σ : Equiv.Perm (Fin N)) :
    (ell : ℚ) * N * (((a + N - 1).choose 2 : ℕ) : ℚ) -
        N * (16 * ((a + N - 1 : ℕ) : ℚ) ^ 2 + 37 * ((a + N - 1 : ℕ) : ℚ)) +
        min ((ell : ℚ) - 32) 0 * Delta N ≤
      ((∑ i : Fin N, e3 ell (a + i + σ i) : ℤ) : ℚ) := by
  have hm : ((a + N - 1 : ℕ) : ℚ) = (a : ℚ) + N - 1 := by
    rw [Nat.cast_sub (by omega)]; push_cast; ring
  rw [e3_sum, Nat.cast_choose_two, hm]
  have hT0 := Tdisp_nonneg σ
  have hT1 := Tdisp_le a σ
  rcases le_total (ell : ℚ) 32 with h | h
  · rw [min_eq_left (by linarith)]
    nlinarith [mul_nonneg (sub_nonneg.2 h) hT0]
  · rw [min_eq_right (by linarith)]
    nlinarith [mul_nonneg (sub_nonneg.2 h) (sub_nonneg.2 hT1)]

theorem eta3_coeff_ge (a N : ℕ) (hN : 1 ≤ N) (p ell : ℤ) (k : ℕ)
    (hk : (Dpoly a N p ell).coeff k ≠ 0) :
    (ell : ℚ) * N * (((a + N - 1).choose 2 : ℕ) : ℚ) -
        N * (16 * ((a + N - 1 : ℕ) : ℚ) ^ 2 + 37 * ((a + N - 1 : ℕ) : ℚ)) +
        min ((ell : ℚ) - 32) 0 * Delta N ≤ padicValRat 3 ((Dpoly a N p ell).coeff k) := by
  have h := coeff_val_ge 3 (Dmat a N p ell) a (e3 ell) ?_
    (⌈(ell : ℚ) * N * (((a + N - 1).choose 2 : ℕ) : ℚ) -
        N * (16 * ((a + N - 1 : ℕ) : ℚ) ^ 2 + 37 * ((a + N - 1 : ℕ) : ℚ)) +
        min ((ell : ℚ) - 32) 0 * Delta N⌉) ?_ k hk
  · exact (Int.le_ceil _).trans (by exact_mod_cast h)
  · intro i j n
    have := entry_coeff (Rat.AbsoluteValue.padic 3) (lam p ell ^ (a + i + j).choose 2)
      (a + i + j) (K := (3 : ℝ) ^ ((16 * (a + i + j) ^ 2 + 37 * (a + i + j) : ℕ) : ℤ))
      (by rw [w3_alpha]) (by
        rw [w3_27]
        calc (1 / 3 : ℝ) ^ 3 ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
          _ ≤ _ := one_le_zpow₀ (by norm_num) (Int.natCast_nonneg _)) n
    rw [w3_lam_pow, ← zpow_add₀ (by norm_num)] at this
    have e : -((ell : ℤ) * (((a + i + j).choose 2 : ℕ) : ℤ)) +
        ((16 * (a + i + j) ^ 2 + 37 * (a + i + j) : ℕ) : ℤ) = -e3 ell (a + i + j) := by
      unfold e3; ring
    rw [e] at this
    simpa [Dmat] using this
  · intro σ
    refine Int.ceil_le.2 ?_
    exact e3_lower a N hN ell σ

theorem faces_eta3' (a N : ℕ) (hN : 2 ≤ N) (p ell k3 : ℤ)
    (hk3 : IsMinVal 3 (Dpoly a N p ell) k3) : 0 ≤ eta3 a N ell k3 := by
  obtain ⟨⟨n, hn, hv⟩, -⟩ := hk3
  have h := eta3_coeff_ge a N (by omega) p ell n hn
  rw [hv] at h
  unfold eta3
  linarith

/-! ### The face `eta2 ≥ 0` -/

/-- The exponent of the `2`-adic bound of an entry at `ξ`. -/
def e2 (p : ℤ) (u : ℕ) : ℤ := p * ((u.choose 2 : ℕ) : ℤ) + ((20 * u ^ 2 + 67 * u + 11 : ℕ) : ℤ)

theorem e2_sum (a : ℕ) (p : ℤ) (σ : Equiv.Perm (Fin N)) :
    ((∑ i : Fin N, e2 p (a + i + σ i) : ℤ) : ℚ) =
      ((p : ℚ) / 2 + 20) * (N * ((a : ℚ) + N - 1) ^ 2 + 2 * Delta N - Tdisp σ) +
        (67 - (p : ℚ) / 2) * (N * ((a : ℚ) + N - 1)) + 11 * N := by
  have hp : ∀ x : ℕ, ((e2 p x : ℤ) : ℚ) =
      ((p : ℚ) / 2 + 20) * (x : ℚ) ^ 2 + (67 - (p : ℚ) / 2) * (x : ℚ) + 11 := by
    intro x
    unfold e2
    push_cast [Nat.cast_choose_two]
    ring
  have h1 := perm_sum a σ
  have h2 := perm_sq a σ
  rw [Int.cast_sum, Finset.sum_congr rfl fun i _ => hp (a + i + σ i)]
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, nsmul_eq_mul]
  have h2' : ∑ i : Fin N, (((a + i + σ i : ℕ)) : ℚ) ^ 2 =
      N * ((a : ℚ) + N - 1) ^ 2 + 2 * Delta N - Tdisp σ := by linarith
  rw [h1, h2']
  ring

theorem Delta_nonneg (hN : 1 ≤ N) : 0 ≤ Delta N := by
  unfold Delta
  have : (1 : ℚ) ≤ N := by exact_mod_cast hN
  have h : 0 ≤ (N : ℚ) ^ 2 - 1 := by nlinarith
  positivity

theorem e2_lower (a N : ℕ) (hN : 1 ≤ N) (p : ℤ) (σ : Equiv.Perm (Fin N)) :
    N * (20 * ((a + N - 1 : ℕ) : ℚ) ^ 2 + 67 * ((a + N - 1 : ℕ) : ℚ) + 11) +
        min (-p : ℚ) 40 * Delta N + p * (Ssum a N : ℚ) ≤
      ((∑ i : Fin N, e2 p (a + i + σ i) : ℤ) : ℚ) := by
  have hm : ((a + N - 1 : ℕ) : ℚ) = (a : ℚ) + N - 1 := by
    rw [Nat.cast_sub (by omega)]; push_cast; ring
  rw [e2_sum, Ssum_eq, hm]
  have hT0 := Tdisp_nonneg σ
  have hT1 := Tdisp_le a σ
  have hΔ := Delta_nonneg (N := N) hN
  rcases le_total (-40 : ℚ) p with h | h
  · rw [min_eq_left (by linarith)]
    nlinarith [mul_nonneg (by linarith : (0 : ℚ) ≤ p + 40) (sub_nonneg.2 hT1)]
  · rw [min_eq_right (by linarith)]
    nlinarith [mul_nonneg (by linarith : (0 : ℚ) ≤ -(p + 40)) hT0]

theorem eta2_entry (a : ℕ) (p ell : ℤ) (i j : Fin N) :
    ‖aeval ξ (Dmat a N p ell i j)‖ ≤ (2 : ℝ) ^ (-e2 p (a + i + j)) := by
  have h := norm_A_xi_le (a + i + j)
  show ‖aeval ξ (C (lam p ell ^ (a + i + j).choose 2) * A (a + i + j))‖ ≤ _
  rw [map_mul, aeval_C, norm_mul]
  have h1 : ‖algebraMap ℚ ℚ_[2] (lam p ell ^ (a + i + j).choose 2)‖ =
      (2 : ℝ) ^ (-(p * (((a + i + j).choose 2 : ℕ) : ℤ))) := by
    rw [eq_ratCast, Padic.eq_padicNorm, ← w2_lam_pow]
    rfl
  rw [h1]
  calc _ ≤ (2 : ℝ) ^ (-(p * (((a + i + j).choose 2 : ℕ) : ℤ))) *
        (1 / 2 : ℝ) ^ (20 * (a + i + j) ^ 2 + 67 * (a + i + j) + 11) :=
      mul_le_mul_of_nonneg_left h (by positivity)
    _ = _ := by
      rw [one_div, inv_pow, ← zpow_natCast, ← zpow_neg, ← zpow_add₀ (by norm_num)]
      congr 1
      unfold e2
      push_cast
      ring

theorem eta2_val_ge (a N : ℕ) (hN : 1 ≤ N) (p ell : ℤ) (hD : aeval ξ (Dpoly a N p ell) ≠ 0) :
    N * (20 * ((a + N - 1 : ℕ) : ℚ) ^ 2 + 67 * ((a + N - 1 : ℕ) : ℚ) + 11) +
        min (-p : ℚ) 40 * Delta N + p * (Ssum a N : ℚ) ≤
      (Padic.valuation (aeval ξ (Dpoly a N p ell)) : ℚ) := by
  have hdet : aeval ξ (Dpoly a N p ell) =
      (Matrix.of fun i j : Fin N => aeval ξ (Dmat a N p ell i j)).det :=
    AlgHom.map_det (aeval ξ) (Dmat a N p ell)
  rw [hdet] at hD ⊢
  have h := norm_val_ge (Matrix.of fun i j : Fin N => aeval ξ (Dmat a N p ell i j)) a (e2 p)
    (fun i j => eta2_entry a p ell i j)
    ⌈N * (20 * ((a + N - 1 : ℕ) : ℚ) ^ 2 + 67 * ((a + N - 1 : ℕ) : ℚ) + 11) +
        min (-p : ℚ) 40 * Delta N + p * (Ssum a N : ℚ)⌉
    (fun σ => Int.ceil_le.2 (e2_lower a N hN p σ)) hD
  exact (Int.le_ceil _).trans (by exact_mod_cast h)

theorem faces_eta2' (a N : ℕ) (hN : 2 ≤ N) (p ell k2 k3 : ℤ) (C6 : ℕ) (P : ℤ[X]) (hp : p < 0)
    (hk2 : IsMinVal 2 (Dpoly a N p ell) k2)
    (hP : PrimPoly (Dpoly a N p ell) k2 k3 C6 P) (hne : aeval ξ P ≠ 0) :
    0 ≤ eta2 a N p (Hval P) := by
  have hk := faces_k2' a N p ell k2 hp hk2
  obtain ⟨h1, h2⟩ := Hval_eq hP
  have hD := h1.1 hne
  have h3 := h2 hD
  have h4 := eta2_val_ge a N (by omega) p ell hD
  rw [h3, hk] at *
  unfold eta2
  push_cast
  linarith

end G2

theorem Hval_eq {D : ℚ[X]} {k2 k3 : ℤ} {C6 : ℕ} {P : ℤ[X]} (hP : PrimPoly D k2 k3 C6 P) :
    (aeval ξ P ≠ 0 ↔ aeval ξ D ≠ 0) ∧
    (aeval ξ D ≠ 0 → Hval P = Padic.valuation (aeval ξ D) - k2) := G2.Hval_eq hP

theorem faces_k2 (a N : ℕ) (p ell k2 : ℤ) (ha : 1 ≤ a) (hN : 2 ≤ N) (hp : p < 0)
    (hk2 : IsMinVal 2 (Dpoly a N p ell) k2) : k2 = p * Ssum a N :=
  G2.faces_k2' a N p ell k2 hp hk2

theorem faces_eta3 (a N : ℕ) (p ell k3 : ℤ) (ha : 1 ≤ a) (hN : 2 ≤ N)
    (hk3 : IsMinVal 3 (Dpoly a N p ell) k3) : 0 ≤ eta3 a N ell k3 :=
  G2.faces_eta3' a N hN p ell k3 hk3

theorem faces_eta2 (a N : ℕ) (p ell k2 k3 : ℤ) (C6 : ℕ) (P : ℤ[X]) (ha : 1 ≤ a) (hN : 2 ≤ N)
    (hp : p < 0) (hk2 : IsMinVal 2 (Dpoly a N p ell) k2)
    (hP : PrimPoly (Dpoly a N p ell) k2 k3 C6 P) (hne : aeval ξ P ≠ 0) :
    0 ≤ eta2 a N p (Hval P) :=
  G2.faces_eta2' a N hN p ell k2 k3 C6 P hp hk2 hP hne



namespace G3

/-- The leading coefficient of a determinant of linear polynomials `c_ij (27 X + α_ij)`. -/
lemma det_coeff_lead {N : ℕ} (c α : Matrix (Fin N) (Fin N) ℚ) :
    (Matrix.of fun i j => C (c i j) * (C (27 : ℚ) * X + C (α i j)) :
      Matrix (Fin N) (Fin N) ℚ[X]).det.coeff N = 27 ^ N * c.det := by
  rw [Matrix.det_apply, Matrix.det_apply, finsetSum_coeff, Finset.mul_sum]
  refine Finset.sum_congr rfl fun σ _ => ?_
  have h1 : ∀ (u : ℤˣ) (f : ℚ[X]), (u • f).coeff N = u • f.coeff N := fun u f => by
    rw [Units.smul_def, Units.smul_def, coeff_smul]
  rw [h1]
  have h2 := Polynomial.coeff_prod_of_natDegree_le (s := (Finset.univ : Finset (Fin N)))
    (n := 1) (f := fun i => (Matrix.of fun i j => C (c i j) * (C (27 : ℚ) * X + C (α i j)) :
      Matrix (Fin N) (Fin N) ℚ[X]) (σ i) i) (by
    intro i _
    simp only [Matrix.of_apply]
    refine (natDegree_mul_le).trans ?_
    simp only [natDegree_C, zero_add]
    refine (natDegree_add_le _ _).trans ?_
    simp only [natDegree_C, max_le_iff, zero_le, and_true]
    refine (natDegree_mul_le).trans ?_
    simp)
  simp only [Finset.card_univ, Fintype.card_fin, mul_one] at h2
  rw [h2]
  simp only [Matrix.of_apply]
  have h3 : ∀ i, (C (c (σ i) i) * (C (27 : ℚ) * X + C (α (σ i) i))).coeff 1 =
      c (σ i) i * 27 := by
    intro i
    rw [coeff_C_mul]
    simp [coeff_C]
  simp only [h3, Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ,
    Fintype.card_fin]
  simp only [Units.smul_def, zsmul_eq_mul]
  ring


/-- `binom(n+j,2) = binom(n,2) + binom(j,2) + n j`. -/
lemma choose_two_add (n j : ℕ) :
    (n + j).choose 2 = n.choose 2 + j.choose 2 + n * j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [← add_assoc, Nat.choose_succ_succ, Nat.choose_one_right, ih,
      Nat.choose_succ_succ j, Nat.choose_one_right]
    ring

/-- The Gram-type matrix `λ^binom(a+i+j,2)` of rational numbers. -/
def Gmat (l : ℚ) (a N : ℕ) : Matrix (Fin N) (Fin N) ℚ :=
  Matrix.of fun i j => l ^ (a + i + j).choose 2

/-- `det G` factors through a Vandermonde determinant. -/
lemma det_Gmat (l : ℚ) (a N : ℕ) :
    (Gmat l a N).det = (∏ i : Fin N, l ^ (a + i : ℕ).choose 2) *
      (∏ j : Fin N, l ^ (j : ℕ).choose 2) *
      ∏ i : Fin N, ∏ j ∈ Finset.Ioi i, (l ^ (a + j : ℕ) - l ^ (a + i : ℕ)) := by
  have h : Gmat l a N = Matrix.diagonal (fun i : Fin N => l ^ (a + i : ℕ).choose 2) *
      Matrix.vandermonde (fun i : Fin N => l ^ (a + i : ℕ)) *
      Matrix.diagonal (fun j : Fin N => l ^ (j : ℕ).choose 2) := by
    ext i j
    simp only [Gmat, Matrix.of_apply, Matrix.diagonal_mul, Matrix.mul_diagonal,
      Matrix.vandermonde_apply]
    rw [choose_two_add (a + (i : ℕ)) j, pow_add, pow_add, pow_mul]
    ring
  rw [h, Matrix.det_mul, Matrix.det_mul, Matrix.det_diagonal, Matrix.det_diagonal,
    Matrix.det_vandermonde]
  ring

/-- A double sum over `j > i` of a function of `j`. -/
lemma sum_Ioi_right {N : ℕ} (g : Fin N → ℕ) :
    ∑ i : Fin N, ∑ j ∈ Finset.Ioi i, g j = ∑ j : Fin N, (j : ℕ) * g j := by
  rw [Finset.sum_comm' (t' := Finset.univ) (s' := fun j => Finset.Iio j)]
  · refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.sum_const, Fin.card_Iio, smul_eq_mul]
  · intro i j
    simp

/-- A double sum over `j > i` of a function of `i`. -/
lemma sum_Ioi_left {N : ℕ} (g : Fin N → ℕ) :
    ∑ i : Fin N, ∑ _j ∈ Finset.Ioi i, g i = ∑ i : Fin N, (N - 1 - (i : ℕ)) * g i := by
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_const, Fin.card_Ioi, smul_eq_mul]


/-- A lower bound for `|det G|` from lower bounds on the Vandermonde differences. -/
lemma det_Gmat_abs_ge (l : ℚ) (hl : 0 < l) (a N : ℕ) (e : Fin N → Fin N → ℕ) (δ : ℚ)
    (hδ : 0 < δ)
    (h : ∀ i j : Fin N, i < j → l ^ e i j * δ ≤ |l ^ (a + j : ℕ) - l ^ (a + i : ℕ)|) :
    l ^ (∑ i : Fin N, (a + i : ℕ).choose 2 + ∑ j : Fin N, (j : ℕ).choose 2 +
        ∑ i : Fin N, ∑ j ∈ Finset.Ioi i, e i j) *
      δ ^ (∑ i : Fin N, (Finset.Ioi i).card) ≤ |(Gmat l a N).det| := by
  rw [det_Gmat, abs_mul, abs_mul, Finset.abs_prod, Finset.abs_prod, Finset.abs_prod]
  simp only [Finset.abs_prod]
  have h1 : ∏ i : Fin N, |l ^ (a + i : ℕ).choose 2| =
      l ^ ∑ i : Fin N, (a + i : ℕ).choose 2 := by
    rw [← Finset.prod_pow_eq_pow_sum]
    exact Finset.prod_congr rfl fun i _ => abs_of_pos (pow_pos hl _)
  have h2 : ∏ j : Fin N, |l ^ (j : ℕ).choose 2| = l ^ ∑ j : Fin N, (j : ℕ).choose 2 := by
    rw [← Finset.prod_pow_eq_pow_sum]
    exact Finset.prod_congr rfl fun i _ => abs_of_pos (pow_pos hl _)
  have h3 : l ^ (∑ i : Fin N, ∑ j ∈ Finset.Ioi i, e i j) *
      δ ^ (∑ i : Fin N, (Finset.Ioi i).card) ≤
      ∏ i : Fin N, ∏ j ∈ Finset.Ioi i, |l ^ (a + j : ℕ) - l ^ (a + i : ℕ)| := by
    calc l ^ (∑ i : Fin N, ∑ j ∈ Finset.Ioi i, e i j) *
          δ ^ (∑ i : Fin N, (Finset.Ioi i).card)
        = ∏ i : Fin N, ∏ j ∈ Finset.Ioi i, (l ^ e i j * δ) := by
          simp only [Finset.prod_mul_distrib, Finset.prod_const, ← Finset.prod_pow_eq_pow_sum]
      _ ≤ _ := by
          refine Finset.prod_le_prod₀ (fun i _ => Finset.prod_nonneg fun j _ => by positivity)
            (fun i _ => Finset.prod_le_prod₀ (fun j _ => by positivity) (fun j hj => ?_))
          exact h i j (Finset.mem_Ioi.mp hj)
  rw [h1, h2]
  have h4 : l ^ (∑ i : Fin N, (a + i : ℕ).choose 2 + ∑ j : Fin N, (j : ℕ).choose 2 +
        ∑ i : Fin N, ∑ j ∈ Finset.Ioi i, e i j) *
      δ ^ (∑ i : Fin N, (Finset.Ioi i).card) =
      l ^ (∑ i : Fin N, (a + i : ℕ).choose 2) * l ^ (∑ j : Fin N, (j : ℕ).choose 2) *
        (l ^ (∑ i : Fin N, ∑ j ∈ Finset.Ioi i, e i j) *
          δ ^ (∑ i : Fin N, (Finset.Ioi i).card)) := by
    rw [pow_add, pow_add]
    ring
  rw [h4]
  exact mul_le_mul_of_nonneg_left h3 (by positivity)


/-- The exponent of the main diagonal term: `binom(a+i,2) + binom(j,2) + (a+i) j` summed. -/
lemma exp_diag (a N : ℕ) :
    ∑ i : Fin N, (a + i : ℕ).choose 2 + ∑ j : Fin N, (j : ℕ).choose 2 +
      ∑ i : Fin N, ∑ j ∈ Finset.Ioi i, (a + (j : ℕ)) = Ssum a N := by
  rw [sum_Ioi_right (fun j : Fin N => a + (j : ℕ))]
  rw [Fin.sum_univ_eq_sum_range (fun i => (a + i).choose 2) N,
    Fin.sum_univ_eq_sum_range (fun i => i.choose 2) N,
    Fin.sum_univ_eq_sum_range (fun i => i * (a + i)) N, Ssum]
  induction N with
  | zero => simp
  | succ N ih =>
    simp only [Finset.sum_range_succ]
    rw [show a + 2 * N = a + N + N by ring, choose_two_add (a + N) N, ← ih]
    ring

/-- The exponent of the antidiagonal term: it sums to `N binom(a+N-1,2)`. -/
lemma exp_anti (a N : ℕ) :
    ∑ i : Fin N, (a + i : ℕ).choose 2 + ∑ j : Fin N, (j : ℕ).choose 2 +
      ∑ i : Fin N, ∑ _j ∈ Finset.Ioi i, (a + (i : ℕ)) = N * (a + N - 1).choose 2 := by
  rw [sum_Ioi_left (fun i : Fin N => a + (i : ℕ))]
  rw [Fin.sum_univ_eq_sum_range (fun i => (a + i).choose 2) N,
    Fin.sum_univ_eq_sum_range (fun i => i.choose 2) N,
    Fin.sum_univ_eq_sum_range (fun i => (N - 1 - i) * (a + i)) N]
  have h : ∑ i ∈ Finset.range N, (N - 1 - i).choose 2 = ∑ i ∈ Finset.range N, i.choose 2 :=
    Finset.sum_range_reflect (fun i => i.choose 2) N
  rw [← h, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  rw [show N * (a + N - 1).choose 2 = ∑ _i ∈ Finset.range N, (a + N - 1).choose 2 by simp]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi := Finset.mem_range.mp hi
  rw [mul_comm (N - 1 - i), ← choose_two_add (a + i) (N - 1 - i),
    show a + i + (N - 1 - i) = a + N - 1 by omega]

/-- The number of pairs `i < j` in `Fin N` is `N (N-1) / 2`. -/
lemma card_pairs (N : ℕ) : 2 * ∑ i : Fin N, (Finset.Ioi i).card = N * (N - 1) := by
  simp only [Fin.card_Ioi]
  rw [Fin.sum_univ_eq_sum_range (fun i => N - 1 - i) N,
    Finset.sum_range_reflect (fun i => i) N, mul_comm]
  exact Finset.sum_range_id_mul_two N


/-- The logarithmic form of the lower bound for `|det G|`. -/
lemma logb_det_ge (l : ℚ) (hl : 0 < l) (a N : ℕ) (e : Fin N → Fin N → ℕ) (δ : ℚ)
    (hδ : 0 < δ)
    (h : ∀ i j : Fin N, i < j → l ^ e i j * δ ≤ |l ^ (a + j : ℕ) - l ^ (a + i : ℕ)|) :
    ((∑ i : Fin N, (a + i : ℕ).choose 2 + ∑ j : Fin N, (j : ℕ).choose 2 +
        ∑ i : Fin N, ∑ j ∈ Finset.Ioi i, e i j : ℕ) : ℝ) * Real.logb 2 (l : ℝ) +
      ((∑ i : Fin N, (Finset.Ioi i).card : ℕ) : ℝ) * Real.logb 2 (δ : ℝ) ≤
      Real.logb 2 ((|(Gmat l a N).det| : ℚ) : ℝ) := by
  have h1 := det_Gmat_abs_ge l hl a N e δ hδ h
  have h2 : (0 : ℝ) < (l : ℝ) ^ (∑ i : Fin N, (a + i : ℕ).choose 2 + ∑ j : Fin N,
      (j : ℕ).choose 2 + ∑ i : Fin N, ∑ j ∈ Finset.Ioi i, e i j) *
      (δ : ℝ) ^ (∑ i : Fin N, (Finset.Ioi i).card) := by positivity
  have h1' : (l : ℝ) ^ (∑ i : Fin N, (a + i : ℕ).choose 2 + ∑ j : Fin N,
      (j : ℕ).choose 2 + ∑ i : Fin N, ∑ j ∈ Finset.Ioi i, e i j) *
      (δ : ℝ) ^ (∑ i : Fin N, (Finset.Ioi i).card) ≤ ((|(Gmat l a N).det| : ℚ) : ℝ) := by
    exact_mod_cast h1
  have h3 := Real.logb_le_logb_of_le (b := 2) (by norm_num) h2 h1'
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow] at h3
  exact_mod_cast h3


/-- `log₂ (3^e / 2^x) = e log₂ 3 - x`. -/
lemma logb_ratio (x e : ℕ) :
    Real.logb 2 (((3 : ℚ) ^ e / 2 ^ x : ℚ) : ℝ) = e * Real.logb 2 3 - x := by
  push_cast
  rw [Real.logb_div (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num), mul_one]

/-- The two powers `3^e` and `2^x` differ for `x ≥ 1`. -/
lemma pow_ne_pow (x e : ℕ) (hx : 1 ≤ x) : 3 ^ e ≠ 2 ^ x := by
  intro h
  have h1 : Odd (3 ^ e) := Odd.pow (by decide)
  have h2 : Even (2 ^ x) := (Nat.even_pow.mpr ⟨even_two, by omega⟩)
  rw [h] at h1
  exact (Nat.not_even_iff_odd.mpr h1) h2

/-- The case `3^e > 2^x` (`λ > 1`). -/
lemma det_Gmat_pos (a N x e : ℕ) (hxu : 2 ^ x < 3 ^ e) :
    0 < |(Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det| ∧
    ((Ssum a N : ℕ) : ℝ) * (e * Real.logb 2 3 - x) -
        ((∑ i : Fin N, (Finset.Ioi i).card : ℕ) : ℝ) * (e * Real.logb 2 3) ≤
      Real.logb 2 ((|(Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det| : ℚ) : ℝ) := by
  have hu : (0 : ℚ) < 3 ^ e := by positivity
  have hv : (0 : ℚ) < 2 ^ x := by positivity
  have huv : (2 : ℚ) ^ x + 1 ≤ 3 ^ e := by exact_mod_cast hxu
  set l : ℚ := (3 : ℚ) ^ e / 2 ^ x with hl
  have hl0 : 0 < l := by positivity
  have hl1 : 1 ≤ l := by rw [hl, le_div_iff₀ hv]; linarith
  have hlv : l * 2 ^ x = 3 ^ e := by rw [hl]; field_simp
  have h : ∀ i j : Fin N, i < j →
      l ^ (a + j : ℕ) * (1 / 3 ^ e) ≤ |l ^ (a + j : ℕ) - l ^ (a + i : ℕ)| := by
    intro i j hij
    have hij' : a + (i : ℕ) + 1 ≤ a + j := by have := Fin.lt_def.mp hij; omega
    have h1 : l ^ (a + i : ℕ) * l ≤ l ^ (a + j : ℕ) := by
      rw [← pow_succ]; exact pow_le_pow_right₀ hl1 hij'
    have h2 : l ^ (a + i : ℕ) ≤ l ^ (a + j : ℕ) := pow_le_pow_right₀ hl1 (by omega)
    rw [abs_of_nonneg (by linarith)]
    have ht : 0 < l ^ (a + j : ℕ) := by positivity
    have h3 : l ^ (a + j : ℕ) ≤ (l ^ (a + j : ℕ) - l ^ (a + i : ℕ)) * 3 ^ e := by
      have h4 : l ^ (a + i : ℕ) * 3 ^ e ≤ l ^ (a + j : ℕ) * 2 ^ x := by
        rw [← hlv]; nlinarith [pow_pos hl0 (a + i)]
      nlinarith
    rw [mul_one_div, div_le_iff₀ hu]
    exact h3
  have hδ : (0 : ℚ) < 1 / 3 ^ e := by positivity
  refine ⟨lt_of_lt_of_le (by positivity) (det_Gmat_abs_ge l hl0 a N _ _ hδ h), ?_⟩
  have h5 := logb_det_ge l hl0 a N (fun _ j => a + j) _ hδ h
  rw [exp_diag, hl, logb_ratio] at h5
  simp only [one_div, Rat.cast_inv, Rat.cast_pow, Rat.cast_ofNat] at h5
  rw [Real.logb_inv, Real.logb_pow] at h5
  rw [hl]
  linarith


/-- The case `3^e < 2^x` (`λ < 1`). -/
lemma det_Gmat_neg (a N x e : ℕ) (hxu : 3 ^ e < 2 ^ x) :
    0 < |(Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det| ∧
    ((N : ℝ) * ((a + N - 1).choose 2 : ℕ) * (e * Real.logb 2 3 - x) -
        ((∑ i : Fin N, (Finset.Ioi i).card : ℕ) : ℝ) * x ≤
      Real.logb 2 ((|(Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det| : ℚ) : ℝ)) := by
  have hu : (0 : ℚ) < 3 ^ e := by positivity
  have hv : (0 : ℚ) < 2 ^ x := by positivity
  have huv : (3 : ℚ) ^ e + 1 ≤ 2 ^ x := by exact_mod_cast hxu
  set l : ℚ := (3 : ℚ) ^ e / 2 ^ x with hl
  have hl0 : 0 < l := by positivity
  have hl1 : l ≤ 1 := by rw [hl, div_le_iff₀ hv]; linarith
  have hlv : l * 2 ^ x = 3 ^ e := by rw [hl]; field_simp
  have h : ∀ i j : Fin N, i < j →
      l ^ (a + i : ℕ) * (1 / 2 ^ x) ≤ |l ^ (a + j : ℕ) - l ^ (a + i : ℕ)| := by
    intro i j hij
    have hij' : a + (i : ℕ) + 1 ≤ a + j := by have := Fin.lt_def.mp hij; omega
    have h1 : l ^ (a + j : ℕ) ≤ l ^ (a + i : ℕ) * l := by
      rw [← pow_succ]; exact pow_le_pow_of_le_one hl0.le hl1 hij'
    have h2 : l ^ (a + j : ℕ) ≤ l ^ (a + i : ℕ) := pow_le_pow_of_le_one hl0.le hl1 (by omega)
    rw [abs_of_nonpos (by linarith)]
    have ht : 0 < l ^ (a + i : ℕ) := by positivity
    have h3 : l ^ (a + i : ℕ) ≤ (-(l ^ (a + j : ℕ) - l ^ (a + i : ℕ))) * 2 ^ x := by
      have h4 : l ^ (a + j : ℕ) * 2 ^ x ≤ l ^ (a + i : ℕ) * 3 ^ e := by
        rw [← hlv]; nlinarith [pow_pos hl0 (a + i)]
      nlinarith
    rw [mul_one_div, div_le_iff₀ hv]
    exact h3
  have hδ : (0 : ℚ) < 1 / 2 ^ x := by positivity
  refine ⟨lt_of_lt_of_le (by positivity) (det_Gmat_abs_ge l hl0 a N _ _ hδ h), ?_⟩
  have h5 := logb_det_ge l hl0 a N (fun i _ => a + i) _ hδ h
  rw [exp_anti, hl, logb_ratio] at h5
  simp only [one_div, Rat.cast_inv, Rat.cast_pow, Rat.cast_ofNat] at h5
  rw [Real.logb_inv, Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at h5
  rw [hl, mul_one, Nat.cast_mul] at *
  linarith


/-- Closed form of `S` in terms of `m = a + N - 1`: `S = N binom(m,2) + Δ`. -/
lemma Ssum_eq (a N : ℕ) (h : 1 ≤ a + N) :
    (Ssum a N : ℝ) = N * ((a + N - 1).choose 2 : ℕ) + N * ((N : ℝ) ^ 2 - 1) / 6 := by
  have h1 : ∀ n : ℕ, (Ssum a n : ℝ) =
      n * (((a : ℝ) + n - 1) * ((a : ℝ) + n - 2) / 2) + n * ((n : ℝ) ^ 2 - 1) / 6 := by
    intro n
    induction n with
    | zero => simp [Ssum]
    | succ n ih =>
      rw [Ssum, Finset.sum_range_succ, ← Ssum, Nat.cast_add, ih, Nat.cast_choose_two]
      push_cast
      ring
  have h2 : ((a + N - 1 : ℕ) : ℝ) = a + N - 1 := by
    rw [Nat.cast_sub h, Nat.cast_add, Nat.cast_one]
  rw [h1, Nat.cast_choose_two, h2]
  ring

/-- The number of pairs `i < j`, as a real number. -/
lemma card_pairs_real (N : ℕ) (hN : 1 ≤ N) :
    ((∑ i : Fin N, (Finset.Ioi i).card : ℕ) : ℝ) = N * (N - 1) / 2 := by
  have h := card_pairs N
  have h2 : (2 : ℝ) * ((∑ i : Fin N, (Finset.Ioi i).card : ℕ) : ℝ) = N * (N - 1) := by
    have := congrArg (fun n : ℕ => (n : ℝ)) h
    simpa [Nat.cast_sub hN] using this
  linarith

/-- `log₂ 3 > 30/19`. -/
lemma logb_three_gt : (30 / 19 : ℝ) < Real.logb 2 3 := by
  have h : Real.logb 2 ((2 : ℝ) ^ 30) < Real.logb 2 ((3 : ℝ) ^ 19) :=
    Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
  rw [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at h
  push_cast at h
  linarith

/-- The `2`-part of the determinant bound in both sign cases of `log₂ λ`. -/
lemma logb_det_combined (a N x e : ℕ) (hx : 1 ≤ x) (ha : 1 ≤ a) (hN : 1 ≤ N) :
    0 < |(Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det| ∧
    -(x : ℝ) * (Ssum a N : ℕ) -
        Real.logb 2 ((|(Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det| : ℚ) : ℝ) ≤
      -(e * Real.logb 2 3) * (N * ((a + N - 1).choose 2 : ℕ)) -
        max (x : ℝ) (e * Real.logb 2 3) * (N * ((N : ℝ) ^ 2 - 1) / 6) +
        max (x : ℝ) (e * Real.logb 2 3) * (N * (N - 1) / 2) := by
  have hS := Ssum_eq a N (by omega)
  have hQ := card_pairs_real N hN
  rcases lt_trichotomy (2 ^ x) (3 ^ e) with h | h | h
  · obtain ⟨h1, h2⟩ := det_Gmat_pos a N x e h
    refine ⟨h1, ?_⟩
    have hxy : (x : ℝ) < e * Real.logb 2 3 := by
      have : Real.logb 2 ((2 : ℝ) ^ x) < Real.logb 2 ((3 : ℝ) ^ e) :=
        Real.logb_lt_logb (by norm_num) (by positivity) (by exact_mod_cast h)
      rwa [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at this
    rw [max_eq_right hxy.le]
    rw [hQ] at h2
    rw [hS] at h2 ⊢
    nlinarith
  · exact absurd h.symm (pow_ne_pow x e hx)
  · obtain ⟨h1, h2⟩ := det_Gmat_neg a N x e h
    refine ⟨h1, ?_⟩
    have hxy : (e * Real.logb 2 3 : ℝ) < x := by
      have : Real.logb 2 ((3 : ℝ) ^ e) < Real.logb 2 ((2 : ℝ) ^ x) :=
        Real.logb_lt_logb (by norm_num) (by positivity) (by exact_mod_cast h)
      rwa [Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at this
    rw [max_eq_left hxy.le]
    rw [hQ] at h2
    rw [hS]
    nlinarith


/-- The final polynomial comparison (the "rest" bound). -/
lemma poly_ineq (N m x y l : ℝ) (hN : 2 ≤ N) (hm : N ≤ m) (hl : 30 / 19 < l) :
    N * ((20 - 16 * l) * m ^ 2 + (67 - 37 * l) * m + 11 - 3 * l) +
      (min x 40 + min (y - 32 * l) 0 - max x y) * (N * (N ^ 2 - 1) / 6) +
        max x y * (N * (N - 1) / 2) ≤
      -(64 * l - 80) * N ^ 3 / 3 + (67 - 21 * l) * N ^ 2 + (13 - 41 * l) * N / 3 := by
  have hΔ : N * (N - 1) / 2 ≤ N * (N ^ 2 - 1) / 6 := by
    nlinarith [mul_nonneg (mul_nonneg (by linarith : (0 : ℝ) ≤ N)
        (by linarith : (0 : ℝ) ≤ N - 1))
      (by linarith : (0 : ℝ) ≤ N - 2)]
  have hQ : 0 ≤ N * (N - 1) / 2 := by nlinarith
  have hmono : N * ((20 - 16 * l) * m ^ 2 + (67 - 37 * l) * m) ≤
      N * ((20 - 16 * l) * N ^ 2 + (67 - 37 * l) * N) := by
    have h1 : 0 ≤ (m - N) * ((16 * l - 20) * (m + N) - (67 - 37 * l)) := by
      refine mul_nonneg (by linarith) ?_
      nlinarith
    have h2 : (20 - 16 * l) * m ^ 2 + (67 - 37 * l) * m ≤
        (20 - 16 * l) * N ^ 2 + (67 - 37 * l) * N := by nlinarith
    exact mul_le_mul_of_nonneg_left h2 (by linarith)
  have hF : (min x 40 + min (y - 32 * l) 0 - max x y) * (N * (N ^ 2 - 1) / 6) +
      max x y * (N * (N - 1) / 2) ≤
      (40 - 32 * l) * (N * (N ^ 2 - 1) / 6) + 32 * l * (N * (N - 1) / 2) := by
    have h1 : min x 40 ≤ 40 := min_le_right _ _
    have h2 : min (y - 32 * l) 0 ≤ y - 32 * l := min_le_left _ _
    have h3 : min (y - 32 * l) 0 ≤ 0 := min_le_right _ _
    have h4 : y ≤ max x y := le_max_right _ _
    rcases le_total (32 * l) (max x y) with h | h
    · have h5 : min x 40 + min (y - 32 * l) 0 - max x y ≤ 40 - max x y := by linarith
      nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hΔ)]
    · have h5 : min x 40 + min (y - 32 * l) 0 - max x y ≤ 40 - 32 * l := by linarith
      nlinarith [mul_nonneg (sub_nonneg.mpr h) hQ,
        mul_nonneg (sub_nonneg.mpr h5) (le_trans hQ hΔ)]
  nlinarith [hmono, hF]


/-- `log₂ (b^k) = k log₂ b` for an integer exponent. -/
lemma logb_zpow' (b : ℝ) (k : ℤ) : Real.logb 2 (b ^ k) = k * Real.logb 2 b := by
  rw [Real.logb, Real.logb, Real.log_zpow]
  ring

/-- Every coefficient is bounded by `||P||_1`. -/
lemma abs_coeff_le_norm1 (P : ℤ[X]) (n : ℕ) : |(P.coeff n : ℝ)| ≤ norm1 P := by
  by_cases hn : n ∈ P.support
  · exact Finset.single_le_sum (f := fun n => |(P.coeff n : ℝ)|) (fun _ _ => abs_nonneg _) hn
  · rw [notMem_support_iff.mp hn]
    rw [Int.cast_zero, abs_zero]
    exact Finset.sum_nonneg fun _ _ => abs_nonneg _

/-- `λ = 3^e / 2^x` for `p = -x`, `ell = e`. -/
lemma lam_eq (x e : ℕ) : lam (-(x : ℤ)) (e : ℤ) = (3 : ℚ) ^ e / 2 ^ x := by
  simp [lam, zpow_neg, div_eq_mul_inv, mul_comm]

/-- The leading coefficient of `D` is `27^N det G`. -/
lemma Dpoly_coeff_N (a N : ℕ) (p ell : ℤ) :
    (Dpoly a N p ell).coeff N = 27 ^ N * (Gmat (lam p ell) a N).det :=
  det_coeff_lead (Gmat (lam p ell) a N) (Matrix.of fun i j => alpha (a + i + j))

/-- The uniform price inequality, with `p = -x`, `ell = e` for naturals `x`, `e`. -/
theorem price_ineq_aux (a N : ℕ) (p ell k2 k3 : ℤ) (C6 : ℕ) (P : ℤ[X]) (ha : 1 ≤ a)
    (hN : 2 ≤ N) (hp : p < 0) (hl : 0 < ell) (hk2 : k2 = p * Ssum a N)
    (hP : PrimPoly (Dpoly a N p ell) k2 k3 C6 P) (H : ℤ) :
    (H : ℝ) - Real.logb 2 (norm1 P) ≤
      (eta2 a N p H : ℝ) + (eta3 a N ell k3 : ℝ) * Real.logb 2 3 +
        Real.logb 2 C6 - (64 * Real.logb 2 3 - 80) * (N : ℝ) ^ 3 / 3 +
        (67 - 21 * Real.logb 2 3) * (N : ℝ) ^ 2 + (13 - 41 * Real.logb 2 3) * N / 3 := by
  obtain ⟨x, rfl⟩ : ∃ x : ℕ, p = -(x : ℤ) := ⟨p.natAbs, by omega⟩
  obtain ⟨e, rfl⟩ : ∃ e : ℕ, ell = (e : ℤ) := ⟨ell.natAbs, by omega⟩
  have hx1 : 1 ≤ x := by omega
  obtain ⟨hC6, -, -, hmap⟩ := hP
  have hcoef := Dpoly_coeff_N a N (-(x : ℤ)) (e : ℤ)
  rw [lam_eq] at hcoef
  obtain ⟨hdpos, hdet⟩ := logb_det_combined a N x e hx1 ha (by omega)
  have hc : ((P.coeff N : ℤ) : ℚ) = (2 : ℚ) ^ (-k2) * 3 ^ (-k3) / C6 *
      (27 ^ N * (Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det) := by
    have := congrArg (fun q => q.coeff N) hmap
    simpa [coeff_map, coeff_C_mul, hcoef] using this
  have hC6q : (0 : ℚ) < C6 := by exact_mod_cast hC6
  have hκ : (0 : ℚ) < (2 : ℚ) ^ (-k2) * 3 ^ (-k3) / C6 := by positivity
  have habs : |((P.coeff N : ℤ) : ℚ)| = (2 : ℚ) ^ (-k2) * 3 ^ (-k3) / C6 *
      (27 ^ N * |(Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det|) := by
    rw [hc, abs_mul, abs_of_pos hκ, abs_mul, abs_of_pos (by positivity)]
  have hcR : |((P.coeff N : ℤ) : ℝ)| = (2 : ℝ) ^ (-k2) * 3 ^ (-k3) / C6 *
      (27 ^ N * ((|(Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det| : ℚ) : ℝ)) := by
    have h := congrArg (fun q : ℚ => (q : ℝ)) habs
    simp only [Rat.cast_abs, Rat.cast_mul, Rat.cast_div, Rat.cast_zpow, Rat.cast_ofNat,
      Rat.cast_pow, Rat.cast_natCast, Rat.cast_intCast] at h ⊢
    exact h
  have hdR : (0 : ℝ) < ((|(Gmat ((3 : ℚ) ^ e / 2 ^ x) a N).det| : ℚ) : ℝ) := by
    exact_mod_cast hdpos
  have hpos : 0 < |((P.coeff N : ℤ) : ℝ)| := by
    rw [hcR]; have : (0 : ℝ) < C6 := by exact_mod_cast hC6
    positivity
  have hlog := Real.logb_le_logb_of_le (b := 2) (by norm_num) hpos
    (abs_coeff_le_norm1 P N)
  rw [hcR, Real.logb_mul (by positivity) (by positivity),
    Real.logb_div (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
    logb_zpow', logb_zpow', Real.logb_mul (by positivity) (by positivity),
    Real.logb_pow, show (27 : ℝ) = 3 ^ 3 by norm_num, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)] at hlog
  have hl3 := logb_three_gt
  have hNm : (N : ℝ) ≤ ((a + N - 1 : ℕ) : ℝ) := by
    exact_mod_cast (by omega : N ≤ a + N - 1)
  have hpoly := poly_ineq N ((a + N - 1 : ℕ) : ℝ) x (e * Real.logb 2 3) (Real.logb 2 3)
    (by exact_mod_cast hN) hNm hl3
  have hk2' : (k2 : ℝ) = -(x : ℝ) * (Ssum a N : ℕ) := by rw [hk2]; push_cast; ring
  have hmin : min ((e : ℝ) - 32) 0 * Real.logb 2 3 =
      min (e * Real.logb 2 3 - 32 * Real.logb 2 3) 0 := by
    rw [min_mul_of_nonneg _ _ (by linarith)]
    congr 1 <;> ring
  unfold eta2 eta3 Delta
  push_cast
  simp only [Int.cast_neg, Nat.cast_ofNat] at hlog
  rw [neg_neg]
  have hmin2 : min ((e : ℝ) - 32) 0 * (N * ((N : ℝ) ^ 2 - 1) / 6) * Real.logb 2 3 =
      min (e * Real.logb 2 3 - 32 * Real.logb 2 3) 0 * (N * ((N : ℝ) ^ 2 - 1) / 6) := by
    rw [mul_right_comm, hmin]
  rw [hk2'] at hlog
  nlinarith [hlog, hdet, hpoly, hmin2]

end G3

theorem price_ineq (a N : ℕ) (p ell k2 k3 : ℤ) (C6 : ℕ) (P : ℤ[X]) (ha : 1 ≤ a) (hN : 2 ≤ N)
    (hp : p < 0) (hl : 0 < ell) (hk2 : k2 = p * Ssum a N)
    (hP : PrimPoly (Dpoly a N p ell) k2 k3 C6 P) (H : ℤ) :
    (H : ℝ) - Real.logb 2 (norm1 P) ≤
      (eta2 a N p H : ℝ) + (eta3 a N ell k3 : ℝ) * Real.logb 2 3 +
        Real.logb 2 C6 - (64 * Real.logb 2 3 - 80) * (N : ℝ) ^ 3 / 3 +
        (67 - 21 * Real.logb 2 3) * (N : ℝ) ^ 2 + (13 - 41 * Real.logb 2 3) * N / 3 :=
  G3.price_ineq_aux a N p ell k2 k3 C6 P ha hN hp hl hk2 hP H


namespace G4

/-- `c₀' = -C c₀`. -/
def c0' : ℚ := -Csrc * L3969.c₀

/-- `ρ₀ = r q z₀²`. -/
def ρ0 : ℚ := L3969.r * L3969.q * L3969.z₀ ^ 2

lemma lam_eq : lam (-40) 32 = (L3969.q ^ 4)⁻¹ := by
  unfold lam L3969.q
  norm_num

lemma norm_two_pow_mul_div (s m n : ℕ) (hm : Odd m) (hn : Odd n) :
    ‖((2 ^ s * m / n : ℚ) : ℚ_[2])‖ = (1 / 2 : ℝ) ^ s := by
  have hm1 : ‖(m : ℚ_[2])‖ = 1 := by
    rw [Padic.norm_natCast_eq_one_iff]
    exact (Nat.coprime_two_left).2 hm
  have hn1 : ‖(n : ℚ_[2])‖ = 1 := by
    rw [Padic.norm_natCast_eq_one_iff]
    exact (Nat.coprime_two_left).2 hn
  have h2 : ‖(2 : ℚ_[2])‖ = 1 / 2 := by
    have := Padic.norm_p (p := 2)
    simpa using this
  push_cast
  rw [norm_div, norm_mul, norm_pow, hm1, hn1, h2]
  simp

lemma norm_ρ0 : ‖(ρ0 : ℚ_[2])‖ = (1 / 2 : ℝ) ^ 87 := by
  have h : ρ0 = 2 ^ 87 * (1 : ℕ) / ((3 ^ 63 : ℕ) : ℚ) := by
    unfold ρ0 L3969.r L3969.q L3969.z₀
    norm_num
  rw [h]
  exact norm_two_pow_mul_div 87 1 (3 ^ 63) (by decide) (Odd.pow (by decide))

lemma norm_c0' : ‖(c0' : ℚ_[2])‖ = (1 / 2 : ℝ) ^ 11 := by
  have h : c0' = 2 ^ 11 * (51 : ℕ) / ((10935 : ℕ) : ℚ) := by
    unfold c0' Csrc L3969.r L3969.c₀
    norm_num
  rw [h]
  exact norm_two_pow_mul_div 11 51 10935 (by decide) (by decide)


lemma two_mul_choose_two (m : ℕ) : 2 * m.choose 2 + m = m * m := by
  rw [Nat.choose_two_right]
  have h := Nat.even_mul_pred_self m
  obtain ⟨t, ht⟩ := h
  rw [ht, show t + t = 2 * t by ring, Nat.mul_div_cancel_left _ (by norm_num)]
  rcases m with _ | m
  · simp; omega
  · simp only [Nat.add_sub_cancel] at ht ⊢
    nlinarith

lemma choose_two_mul (k : ℕ) : (2 * k).choose 2 = 4 * k.choose 2 + k := by
  have h1 := two_mul_choose_two (2 * k)
  have h2 := two_mul_choose_two k
  have h3 : (2 * k) * (2 * k) = 4 * (k * k) := by ring
  omega

lemma entry_rat (k : ℕ) :
    lam (-40) 32 ^ k.choose 2 * (-Csrc * L3969.c₀ * L3969.r ^ L3969.E tm (2 * k) *
      L3969.q ^ (2 * k).choose 2 * L3969.z₀ ^ (2 * k)) = c0' * ρ0 ^ k * L3969.r ^ tm k := by
  have hq : L3969.q ≠ 0 := by unfold L3969.q; norm_num
  rw [lam_eq, E_tm_two_mul, choose_two_mul, inv_pow, ← pow_mul]
  unfold c0' ρ0
  field_simp
  ring

lemma entry (k : ℕ) : ∃ e : ℚ_[2], ‖e‖ ≤ (1 / 2 : ℝ) ^ (28 + 10 * k) ∧
    aeval ξ (C (lam (-40) 32 ^ k.choose 2) * A k) =
      ((c0' * ρ0 ^ k * L3969.r ^ tm k : ℚ) : ℚ_[2]) * (1 + e) := by
  obtain ⟨e, hn, he⟩ := tail_exact k
  refine ⟨e, he, ?_⟩
  calc aeval ξ (C (lam (-40) 32 ^ k.choose 2) * A k)
      = ((lam (-40) 32 ^ k.choose 2 : ℚ) : ℚ_[2]) * (27 * ξ + (alpha k : ℚ_[2])) := by
        simp [A]
    _ = ((lam (-40) 32 ^ k.choose 2 * (-Csrc * L3969.c₀ * L3969.r ^ L3969.E tm (2 * k) *
          L3969.q ^ (2 * k).choose 2 * L3969.z₀ ^ (2 * k)) : ℚ) : ℚ_[2]) * (1 + e) := by
        rw [hn]
        push_cast
        ring
    _ = _ := by rw [entry_rat]


lemma norm_sum_le' {ι : Type*} (s : Finset ι) (f : ι → ℚ_[2]) (C : ℝ) (hC : 0 ≤ C)
    (h : ∀ i ∈ s, ‖f i‖ ≤ C) : ‖∑ i ∈ s, f i‖ ≤ C := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using hC
  | insert a s ha ih =>
    rw [Finset.sum_insert ha]
    refine (Padic.nonarchimedean _ _).trans (max_le (h a (by simp)) (ih fun i hi => ?_))
    exact h i (Finset.mem_insert_of_mem hi)

lemma norm_prod_sub_le {ι : Type*} (s : Finset ι) (R E : ι → ℚ_[2]) (δ : ℝ) (hδ0 : 0 ≤ δ)
    (hδ : δ ≤ 1)
    (hR : ∀ i, ‖R i‖ ≤ 1) (hE : ∀ i, ‖E i‖ ≤ δ) :
    ‖∏ i ∈ s, (R i + E i)‖ ≤ 1 ∧ ‖∏ i ∈ s, (R i + E i) - ∏ i ∈ s, R i‖ ≤ δ := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using hδ0
  | insert a s ha ih =>
    obtain ⟨ih1, ih2⟩ := ih
    rw [Finset.prod_insert ha, Finset.prod_insert ha]
    constructor
    · rw [norm_mul]
      have : ‖R a + E a‖ ≤ 1 := (Padic.nonarchimedean _ _).trans (max_le (hR a) (hE a |>.trans hδ))
      calc ‖R a + E a‖ * ‖∏ i ∈ s, (R i + E i)‖ ≤ 1 * 1 :=
            mul_le_mul this ih1 (norm_nonneg _) zero_le_one
        _ = 1 := by norm_num
    · have h : (R a + E a) * ∏ i ∈ s, (R i + E i) - R a * ∏ i ∈ s, R i =
          E a * ∏ i ∈ s, (R i + E i) + R a * (∏ i ∈ s, (R i + E i) - ∏ i ∈ s, R i) := by ring
      rw [h]
      refine (Padic.nonarchimedean _ _).trans (max_le ?_ ?_)
      · rw [norm_mul]
        calc ‖E a‖ * ‖∏ i ∈ s, (R i + E i)‖ ≤ δ * 1 :=
              mul_le_mul (hE a) ih1 (norm_nonneg _) hδ0
          _ = δ := by ring
      · rw [norm_mul]
        calc ‖R a‖ * ‖∏ i ∈ s, (R i + E i) - ∏ i ∈ s, R i‖ ≤ 1 * δ :=
              mul_le_mul (hR a) ih2 (norm_nonneg _) zero_le_one
          _ = δ := by ring

lemma norm_det_sub_le {n : ℕ} (R E : Matrix (Fin n) (Fin n) ℚ_[2]) (δ : ℝ) (hδ0 : 0 ≤ δ)
    (hδ : δ ≤ 1)
    (hR : ∀ i j, ‖R i j‖ ≤ 1) (hE : ∀ i j, ‖E i j‖ ≤ δ) :
    ‖(R + E).det - R.det‖ ≤ δ := by
  rw [Matrix.det_apply, Matrix.det_apply, ← Finset.sum_sub_distrib]
  refine norm_sum_le' _ _ _ hδ0 fun σ _ => ?_
  rw [← smul_sub]
  have hs : ∀ (u : ℤˣ) (x : ℚ_[2]), ‖u • x‖ = ‖x‖ := by
    intro u x
    rcases Int.units_eq_one_or u with h | h <;> simp [h]
  rw [hs]
  exact (norm_prod_sub_le Finset.univ (fun i => R (σ i) i) (fun i => E (σ i) i) δ hδ0 hδ
    (fun i => hR _ _) (fun i => hE _ _)).2

/-- The matrix `(r^(ε_(a+i+j)))` over `ℚ_[2]`. -/
noncomputable def Rm (a N : ℕ) : Matrix (Fin N) (Fin N) ℚ_[2] :=
  Matrix.of fun i j => ((L3969.r ^ tm (a + i + j) : ℚ) : ℚ_[2])

lemma Rm_eq (a N : ℕ) :
    Rm a N = ((3 : ℚ_[2]) ⁻¹) • (Matrix.map (Wmat a N) (Int.castRingHom ℚ_[2])) := by
  ext i j
  have h3 : (3 : ℚ_[2]) ≠ 0 := by norm_num
  simp only [Rm, Wmat, Matrix.of_apply, Matrix.smul_apply, Matrix.map_apply, smul_eq_mul]
  rcases Nat.lt_or_ge (tm (a + i + j)) 1 with h | h
  · have h0 : tm (a + i + j) = 0 := by omega
    rw [h0]
    simp
  · have h1 : tm (a + i + j) = 1 := le_antisymm (tm_le_one _) h
    rw [h1]
    unfold L3969.r
    push_cast
    field_simp
    norm_num

lemma norm_Rm_entry (a N : ℕ) (i j : Fin N) : ‖Rm a N i j‖ ≤ 1 := by
  simp only [Rm, Matrix.of_apply]
  push_cast
  rw [norm_pow]
  refine pow_le_one₀ (norm_nonneg _) ?_
  rw [Padic.eq_padicNorm]
  exact_mod_cast L3969.norm_r_le_one

lemma norm_int_eq (z : ℤ) (hz : z ≠ 0) : ‖(z : ℚ_[2])‖ = (1 / 2 : ℝ) ^ padicValInt 2 z := by
  have h : ((z : ℚ) : ℚ_[2]) = z := by norm_cast
  rw [← h, Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero (by exact_mod_cast hz),
    padicValRat.of_int]
  push_cast
  simp [zpow_neg]

lemma norm_three : ‖(3 : ℚ_[2])‖ = 1 := by
  have := (Padic.norm_natCast_eq_one_iff (p := 2) (n := 3)).2 (by decide)
  simpa using this

lemma norm_det_Rm (a N : ℕ) (hW : (Wmat a N).det ≠ 0) :
    ‖(Rm a N).det‖ = (1 / 2 : ℝ) ^ padicValInt 2 (Wmat a N).det := by
  rw [Rm_eq, Matrix.det_smul, Fintype.card_fin, norm_mul, norm_pow, norm_inv, norm_three]
  have : (Matrix.map (Wmat a N) (Int.castRingHom ℚ_[2])).det = (((Wmat a N).det : ℤ) : ℚ_[2]) :=
    ((Int.castRingHom ℚ_[2]).map_det (Wmat a N)).symm
  rw [this, norm_int_eq _ hW]
  simp

lemma norm_diag_prod (N : ℕ) :
    (∏ i : Fin N, ‖(ρ0 : ℚ_[2]) ^ (i : ℕ)‖) * (∏ i : Fin N, ‖(ρ0 : ℚ_[2]) ^ (i : ℕ)‖) =
      (1 / 2 : ℝ) ^ (87 * (N * (N - 1))) := by
  simp only [norm_pow, norm_ρ0]
  rw [Fin.prod_univ_eq_prod_range (fun i => ((1 / 2 : ℝ) ^ 87) ^ i) N,
    Finset.prod_pow_eq_pow_sum, ← pow_add, ← pow_mul]
  congr 1
  have := Finset.sum_range_id_mul_two N
  nlinarith

lemma norm_aeval_D (a N : ℕ) (hW : (Wmat a N).det ≠ 0)
    (hv : padicValInt 2 (Wmat a N).det < 28 + 10 * (a : ℤ)) :
    ‖aeval ξ (Dpoly a N (-40) 32)‖ =
      (1 / 2 : ℝ) ^ (11 * N + 87 * (a * N) + 87 * (N * (N - 1)) +
        padicValInt 2 (Wmat a N).det) := by
  choose e he hentry using entry
  set Em : Matrix (Fin N) (Fin N) ℚ_[2] :=
    Matrix.of fun i j => Rm a N i j * e (a + i + j) with hEm
  set d : Fin N → ℚ_[2] := fun i => (ρ0 : ℚ_[2]) ^ (i : ℕ) with hd
  set cc : ℚ_[2] := ((c0' * ρ0 ^ a : ℚ) : ℚ_[2]) with hcc
  have hfac : (aeval ξ).mapMatrix (Dmat a N (-40) 32) =
      Matrix.diagonal d * (cc • (Rm a N + Em)) * Matrix.diagonal d := by
    ext i j
    rw [Matrix.mul_diagonal, Matrix.diagonal_mul]
    simp only [AlgHom.mapMatrix_apply, Matrix.map_apply, Dmat, Matrix.of_apply,
      Matrix.smul_apply, Matrix.add_apply, Rm, hEm, hd, hcc, smul_eq_mul]
    rw [hentry]
    push_cast
    ring
  have hdet : ‖aeval ξ (Dpoly a N (-40) 32)‖ =
      (∏ i : Fin N, ‖d i‖) * (‖cc‖ ^ N * ‖(Rm a N + Em).det‖) * (∏ i : Fin N, ‖d i‖) := by
    rw [Dpoly, AlgHom.map_det, hfac, Matrix.det_mul, Matrix.det_mul,
      Matrix.det_diagonal, Matrix.det_smul, Fintype.card_fin, norm_mul, norm_mul, norm_mul,
      norm_prod, norm_pow]
  have hδ0 : (0 : ℝ) ≤ (1 / 2 : ℝ) ^ (28 + 10 * a) := by positivity
  have hδ1 : (1 / 2 : ℝ) ^ (28 + 10 * a) ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have hdiff : ‖(Rm a N + Em).det - (Rm a N).det‖ ≤ (1 / 2 : ℝ) ^ (28 + 10 * a) := by
    refine norm_det_sub_le _ _ _ hδ0 hδ1 (norm_Rm_entry a N) fun i j => ?_
    rw [hEm, Matrix.of_apply, norm_mul]
    calc ‖Rm a N i j‖ * ‖e (a + i + j)‖ ≤ 1 * (1 / 2 : ℝ) ^ (28 + 10 * (a + i + j)) :=
          mul_le_mul (norm_Rm_entry a N i j) (he _) (norm_nonneg _) zero_le_one
      _ ≤ 1 * (1 / 2 : ℝ) ^ (28 + 10 * a) := by
          exact mul_le_mul_of_nonneg_left
            (pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)) zero_le_one
      _ = _ := one_mul _
  have hv' : padicValInt 2 (Wmat a N).det < 28 + 10 * a := by omega
  have hlt : (1 / 2 : ℝ) ^ (28 + 10 * a) < ‖(Rm a N).det‖ := by
    rw [norm_det_Rm a N hW]
    exact pow_lt_pow_right_of_lt_one₀ (by norm_num) (by norm_num) hv'
  have hRE : ‖(Rm a N + Em).det‖ = (1 / 2 : ℝ) ^ padicValInt 2 (Wmat a N).det := by
    have h1 : (Rm a N + Em).det = (Rm a N).det + ((Rm a N + Em).det - (Rm a N).det) := by ring
    have h2 : ‖(Rm a N).det‖ ≠ ‖(Rm a N + Em).det - (Rm a N).det‖ :=
      (lt_of_le_of_lt hdiff hlt).ne'
    rw [h1, Padic.add_eq_max_of_ne h2, max_eq_left ((hdiff.trans hlt.le)), norm_det_Rm a N hW]
  have hncc : ‖cc‖ = (1 / 2 : ℝ) ^ (11 + 87 * a) := by
    simp only [hcc]
    push_cast
    rw [norm_mul, norm_pow, norm_c0', norm_ρ0, ← pow_mul, ← pow_add]
  rw [hdet, hRE, hncc]
  have h3 : ∀ x y z : ℝ, x * y * z = (x * z) * y := fun x y z => by ring
  rw [h3, norm_diag_prod, ← pow_mul, ← pow_add, ← pow_add]
  congr 1
  ring

end G4

theorem critical_binary (a N : ℕ) (ha : 1 ≤ a) (hN : 2 ≤ N) (hW : (Wmat a N).det ≠ 0)
    (hv : padicValInt 2 (Wmat a N).det < 28 + 10 * (a : ℤ)) :
    aeval ξ (Dpoly a N (-40) 32) ≠ 0 ∧
    Padic.valuation (aeval ξ (Dpoly a N (-40) 32)) =
      87 * N * (a + N - 1 : ℕ) + 11 * N + padicValInt 2 (Wmat a N).det := by
  have hn := G4.norm_aeval_D a N hW hv
  have hx : aeval ξ (Dpoly a N (-40) 32) ≠ 0 := by
    intro h
    rw [h, norm_zero] at hn
    exact (by positivity : (0 : ℝ) < (1 / 2 : ℝ) ^ _).ne hn
  refine ⟨hx, ?_⟩
  have h2 := Padic.norm_eq_zpow_neg_valuation hx
  rw [hn] at h2
  have h3 : ((1 / 2 : ℝ) ^ (11 * N + 87 * (a * N) + 87 * (N * (N - 1)) +
      padicValInt 2 (Wmat a N).det)) =
      (2 : ℝ) ^ (-((11 * N + 87 * (a * N) + 87 * (N * (N - 1)) +
        padicValInt 2 (Wmat a N).det : ℕ) : ℤ)) := by
    rw [zpow_neg, zpow_natCast, one_div, inv_pow]
  rw [h3] at h2
  have h2' : (2 : ℝ) ^ (-((11 * N + 87 * (a * N) + 87 * (N * (N - 1)) +
        padicValInt 2 (Wmat a N).det : ℕ) : ℤ)) =
      (2 : ℝ) ^ (-(aeval ξ (Dpoly a N (-40) 32)).valuation) := by
    simpa using h2
  have h4 := (zpow_right_inj₀ (by norm_num : (0 : ℝ) < 2) (by norm_num : (2 : ℝ) ≠ 1)).1 h2'
  obtain ⟨n, rfl⟩ : ∃ n, N = n + 1 := ⟨N - 1, by omega⟩
  push_cast at h4 ⊢
  rw [show a + (n + 1) - 1 = a + n by omega]
  push_cast
  nlinarith [h4]


namespace G7

/-- The head polynomial `λ^binom(k,2) A_k / (K ρ^k)` at `(p, ell) = (-40, 32)`. -/
noncomputable def hpoly (k : ℕ) : ℚ[X] := C (lam (-40) 32 ^ k.choose 2 / (Kc * rhoc ^ k)) * A k

lemma Kc_ne_zero : Kc ≠ 0 := by
  intro h
  have := v3_consts.1
  rw [h, map_zero] at this
  exact zero_ne_one this

lemma rhoc_ne_zero : rhoc ≠ 0 := by
  intro h
  have := v3_consts.2.1
  rw [h, map_zero] at this
  norm_num at this

lemma Dmat_entry (a N : ℕ) (i j : Fin N) :
    Dmat a N (-40) 32 i j =
      C Kc * C rhoc ^ a * C rhoc ^ (j : ℕ) * C rhoc ^ (i : ℕ) * hpoly (a + i + j) := by
  have hKr : Kc * rhoc ^ (a + i + j) ≠ 0 := mul_ne_zero Kc_ne_zero (pow_ne_zero _ rhoc_ne_zero)
  have h : C Kc * C rhoc ^ a * C rhoc ^ (j : ℕ) * C rhoc ^ (i : ℕ) *
      C (lam (-40) 32 ^ (a + i + j).choose 2 / (Kc * rhoc ^ (a + i + j))) =
        C (lam (-40) 32 ^ (a + i + j).choose 2) := by
    simp only [← C_pow, ← C_mul]
    congr 1
    rw [pow_add, pow_add]
    field_simp [Kc_ne_zero, rhoc_ne_zero]
  simp only [Dmat, Matrix.of_apply, hpoly]
  rw [← h]
  ring

lemma prod_pow_fin (N : ℕ) (c : ℝ) :
    ∏ i : Fin N, c ^ (i : ℕ) = c ^ (∑ i ∈ Finset.range N, i) := by
  rw [Finset.prod_pow_eq_pow_sum, Fin.sum_univ_eq_sum_range (fun i => i) N]

lemma norm_gen {R : Type*} [CommRing R] [IsDomain R] (φ : ℚ[X] →+* R) (v : AbsoluteValue R ℝ)
    (hna : IsNonarchimedean v)
    (hK : v (φ (C Kc)) = 1) (hρ : v (φ (C rhoc)) = (3 : ℝ) ^ 53)
    (hu : v (φ (C uc)) = (1 / 3 : ℝ) ^ 6) (hd : v (φ (C dc)) = (1 / 3 : ℝ) ^ 13)
    (hvv : v (φ (C vc)) = (1 / 3 : ℝ) ^ 16) (ht : v (φ (C tc)) = (1 / 3 : ℝ) ^ 14)
    (hZ : ∀ k, 1 ≤ k → ∃ Z : R,
      φ (hpoly k) = 1 + φ (C dc) * φ (C uc) ^ k + φ (C tc) * φ (C vc) ^ k * Z ∧
      v (Z - (((3 - (tm (k - 1) : ℤ) : ℤ)) : R)) ≤ (1 / 3 : ℝ) ^ (6 * k + 10))
    (a n : ℕ) (ha : 1 ≤ a)
    (hW : (1 / 3 : ℝ) ^ 10 < v (((Wmat (a - 1) n).det : ℤ) : R)) :
    v (φ (Dpoly a (n + 2) (-40) 32)) =
      (3 : ℝ) ^ (53 * ((n + 2) * (a + n + 1))) *
        ((1 / 3 : ℝ) ^ (13 + 6 * a) * ((1 / 3 : ℝ) ^ (26 + 16 * a)) ^ n *
          ((1 / 3 : ℝ) ^ 16) ^ (n * (n - 1)) * v (((Wmat (a - 1) n).det : ℤ) : R)) := by
  have hex : ∀ k, ∃ Z : R, 1 ≤ k →
      φ (hpoly k) = 1 + φ (C dc) * φ (C uc) ^ k + φ (C tc) * φ (C vc) ^ k * Z ∧
      v (Z - (((3 - (tm (k - 1) : ℤ) : ℤ)) : R)) ≤ (1 / 3 : ℝ) ^ (6 * k + 10) := by
    intro k
    by_cases hk : 1 ≤ k
    · obtain ⟨Z, hZk⟩ := hZ k hk
      exact ⟨Z, fun _ => hZk⟩
    · exact ⟨0, fun h => absurd h hk⟩
  choose Z hZ' using hex
  have hmat : (Matrix.of fun i j : Fin n => (fun k : ℕ => 3 - (tm (k - 1) : ℤ)) (a + i + j)) =
      Wmat (a - 1) n := by
    ext i j
    simp only [Wmat, Matrix.of_apply]
    have : a + (i : ℕ) + j - 1 = a - 1 + i + j := by omega
    rw [this]
  have hS := schur_abs v hna (φ (C uc)) (φ (C dc)) (φ (C vc)) (φ (C tc)) hu hd hvv ht
    (fun k : ℕ => 3 - (tm (k - 1) : ℤ)) Z (fun k => φ (hpoly k))
    (fun k hk => (hZ' k hk).2) (fun k hk => (hZ' k hk).1) a n ha (by rw [hmat]; exact hW)
  rw [hmat] at hS
  have hM : φ.mapMatrix (Dmat a (n + 2) (-40) 32) = Matrix.of fun i j : Fin (n + 2) =>
      φ (C rhoc) ^ (i : ℕ) *
        ((φ (C Kc) * φ (C rhoc) ^ a * φ (C rhoc) ^ (j : ℕ)) * φ (hpoly (a + i + j))) := by
    ext i j
    simp only [RingHom.mapMatrix_apply, Matrix.map_apply, Dmat_entry, map_mul, map_pow,
      Matrix.of_apply]
    ring
  have e1 := Matrix.det_mul_column (fun i : Fin (n + 2) => φ (C rhoc) ^ (i : ℕ))
    (Matrix.of fun i j : Fin (n + 2) =>
      (φ (C Kc) * φ (C rhoc) ^ a * φ (C rhoc) ^ (j : ℕ)) * φ (hpoly (a + i + j)))
  have e2 := Matrix.det_mul_row
    (fun j : Fin (n + 2) => φ (C Kc) * φ (C rhoc) ^ a * φ (C rhoc) ^ (j : ℕ))
    (Matrix.of fun i j : Fin (n + 2) => φ (hpoly (a + i + j)))
  simp only [Matrix.of_apply] at e1 e2
  rw [Dpoly, RingHom.map_det, hM, e1, e2, map_mul, map_mul, hS, map_prod, map_prod]
  simp only [map_mul, map_pow, hK, hρ, one_mul]
  rw [Finset.prod_mul_distrib, Finset.prod_const, prod_pow_fin, ← pow_mul, ← pow_mul,
    Finset.card_univ, Fintype.card_fin, ← pow_mul]
  have hS2 : (∑ i ∈ Finset.range (n + 2), i) * 2 = (n + 2) * (n + 1) := by
    simpa using Finset.sum_range_id_mul_two (n + 2)
  generalize ∑ i ∈ Finset.range (n + 2), i = S at hS2 ⊢
  have h : 53 * S + (53 * (a * (n + 2)) + 53 * S) = 53 * ((n + 2) * (a + n + 1)) := by
    nlinarith [hS2]
  rw [← h, pow_add, pow_add]
  ring

/-- The `3`-adic absolute value on `ℚ`. -/
noncomputable abbrev v3 : AbsoluteValue ℚ ℝ := Rat.AbsoluteValue.padic 3

lemma v3_nonarch : IsNonarchimedean v3 := by
  intro x y
  simp only [Rat.AbsoluteValue.padic_eq_padicNorm]
  exact_mod_cast padicNorm.nonarchimedean

lemma v3_eq_zpow {x : ℚ} (hx : x ≠ 0) : v3 x = (3 : ℝ) ^ (-padicValRat 3 x) := by
  simp only [Rat.AbsoluteValue.padic_eq_padicNorm]
  rw [padicNorm.eq_zpow_of_nonzero hx]
  push_cast
  rfl

lemma v3_int_eq {d : ℤ} (hd : d ≠ 0) : v3 (d : ℚ) = (3 : ℝ) ^ (-(padicValInt 3 d : ℤ)) := by
  rw [v3_eq_zpow (by exact_mod_cast hd), padicValRat.of_int]

lemma val_eq (a n pv : ℕ) :
    (3 : ℝ) ^ (53 * ((n + 2) * (a + n + 1))) *
        ((1 / 3 : ℝ) ^ (13 + 6 * a) * ((1 / 3 : ℝ) ^ (26 + 16 * a)) ^ n *
          ((1 / 3 : ℝ) ^ 16) ^ (n * (n - 1)) * (3 : ℝ) ^ (-(pv : ℤ))) =
      (3 : ℝ) ^ (-(-53 * ((n : ℤ) + 2) * ((a : ℤ) + n + 1) + 16 * ((n : ℤ) + 2) ^ 2 +
        (16 * (a : ℤ) - 54) * ((n : ℤ) + 2) + 57 - 26 * a + pv)) := by
  have hn : (n : ℤ) * ((n - 1 : ℕ) : ℤ) = n * ((n : ℤ) - 1) := by
    cases n with
    | zero => simp
    | succ k => simp
  have h3 : (1 / 3 : ℝ) = (3 : ℝ) ^ (-1 : ℤ) := by norm_num
  have h0 : (3 : ℝ) ≠ 0 := by norm_num
  rw [h3]
  simp only [← zpow_natCast, ← zpow_mul, ← zpow_add₀ h0]
  congr 1
  push_cast
  rw [hn]
  ring

/-- The Gauss norm on `ℚ[X]` over the `3`-adic absolute value, as an absolute value. -/
noncomputable def gv : AbsoluteValue ℚ[X] ℝ :=
  letI : IsAbsoluteValue (gaussNorm v3 1) :=
    gaussNorm_isAbsoluteValue (v := v3) (c := 1) v3_nonarch one_pos
  IsAbsoluteValue.toAbsoluteValue (gaussNorm v3 1)

lemma gv_apply (p : ℚ[X]) : gv p = gaussNorm v3 1 p := rfl

lemma gv_nonarch : IsNonarchimedean gv :=
  isNonarchimedean_gaussNorm v3 v3_nonarch zero_le_one

lemma gv_C (x : ℚ) : gv (C x) = v3 x := by
  rw [gv_apply, gaussNorm_C]

lemma gv_lin (a b : ℚ) (B : ℝ) (ha : v3 a ≤ B) (hb : v3 b ≤ B) : gv (C a + C b * X) ≤ B := by
  refine (gv_nonarch (C a) (C b * X)).trans (max_le ?_ ?_)
  · rwa [gv_C]
  · rw [C_mul_X_eq_monomial, gv_apply, gaussNorm_monomial]
    simpa using hb

lemma norm_gauss (a n : ℕ) (ha : 1 ≤ a)
    (hW : (1 / 3 : ℝ) ^ 10 < v3 (((Wmat (a - 1) n).det : ℤ) : ℚ)) :
    gv (Dpoly a (n + 2) (-40) 32) =
      (3 : ℝ) ^ (53 * ((n + 2) * (a + n + 1))) *
        ((1 / 3 : ℝ) ^ (13 + 6 * a) * ((1 / 3 : ℝ) ^ (26 + 16 * a)) ^ n *
          ((1 / 3 : ℝ) ^ 16) ^ (n * (n - 1)) * v3 (((Wmat (a - 1) n).det : ℤ) : ℚ)) := by
  obtain ⟨hK, hρ, hu, hd, hvv, ht⟩ := v3_consts
  have hc : ∀ x : ℤ, gv ((x : ℤ) : ℚ[X]) = v3 (x : ℚ) := fun x => by
    rw [← gv_C]
    simp
  have := norm_gen (RingHom.id ℚ[X]) gv gv_nonarch
    (by simpa only [RingHom.id_apply, gv_C] using hK)
    (by simpa only [RingHom.id_apply, gv_C] using hρ)
    (by simpa only [RingHom.id_apply, gv_C] using hu)
    (by simpa only [RingHom.id_apply, gv_C] using hd)
    (by simpa only [RingHom.id_apply, gv_C] using hvv)
    (by simpa only [RingHom.id_apply, gv_C] using ht)
    (fun k hk => by
      obtain ⟨zc, zx, heq, h1, h2⟩ := head_expansion k hk
      refine ⟨C zc + C zx * X, ?_, ?_⟩
      · simp only [RingHom.id_apply, hpoly]
        rw [heq, C_mul, C_mul, C_pow, C_pow]
      · have e : C zc + C zx * X - ((3 - (tm (k - 1) : ℤ) : ℤ) : ℚ[X]) =
            C (zc - (3 - (tm (k - 1) : ℚ))) + C zx * X := by
          simp only [Int.cast_sub, Int.cast_ofNat, Int.cast_natCast, map_sub, map_ofNat,
            map_natCast]
          ring
        rw [e]
        exact gv_lin _ _ _ h1 h2)
    a n ha (by rwa [hc])
  simpa only [RingHom.id_apply, hc] using this

lemma norm_zero (a n : ℕ) (ha : 1 ≤ a)
    (hW : (1 / 3 : ℝ) ^ 10 < v3 (((Wmat (a - 1) n).det : ℤ) : ℚ)) :
    v3 ((Dpoly a (n + 2) (-40) 32).coeff 0) =
      (3 : ℝ) ^ (53 * ((n + 2) * (a + n + 1))) *
        ((1 / 3 : ℝ) ^ (13 + 6 * a) * ((1 / 3 : ℝ) ^ (26 + 16 * a)) ^ n *
          ((1 / 3 : ℝ) ^ 16) ^ (n * (n - 1)) * v3 (((Wmat (a - 1) n).det : ℤ) : ℚ)) := by
  obtain ⟨hK, hρ, hu, hd, hvv, ht⟩ := v3_consts
  have := norm_gen (Polynomial.evalRingHom 0) v3 v3_nonarch
    (by simpa using hK) (by simpa using hρ) (by simpa using hu) (by simpa using hd)
    (by simpa using hvv) (by simpa using ht)
    (fun k hk => by
      obtain ⟨zc, zx, heq, h1, h2⟩ := head_expansion k hk
      refine ⟨zc, ?_, ?_⟩
      · have := congrArg (Polynomial.eval 0) heq
        simp only [hpoly, Polynomial.coe_evalRingHom]
        simpa [mul_assoc] using this
      · simpa using h1)
    a n ha (by simpa using hW)
  simpa [coeff_zero_eq_eval_zero] using this

end G7

/-- The ternary face: the constant coefficient of `D` has the least `3`-adic valuation. -/
theorem ternary_face (a N : ℕ) (ha : 1 ≤ a) (hN : 2 ≤ N) (hW : (Wmat (a - 1) (N - 2)).det ≠ 0)
    (hv : padicValInt 3 (Wmat (a - 1) (N - 2)).det < 10) :
    (Dpoly a N (-40) 32).coeff 0 ≠ 0 ∧
    (∀ n, (Dpoly a N (-40) 32).coeff n ≠ 0 →
      padicValRat 3 ((Dpoly a N (-40) 32).coeff 0) ≤ padicValRat 3 ((Dpoly a N (-40) 32).coeff n)) ∧
    padicValRat 3 ((Dpoly a N (-40) 32).coeff 0) =
      -53 * N * (a + N - 1 : ℕ) + 16 * (N : ℤ) ^ 2 + (16 * (a : ℤ) - 54) * N + 57 - 26 * a +
        padicValInt 3 (Wmat (a - 1) (N - 2)).det := by
  obtain ⟨n, rfl⟩ : ∃ n, N = n + 2 := ⟨N - 2, by omega⟩
  have e : n + 2 - 2 = n := by omega
  rw [e] at hW hv ⊢
  have hm : a + (n + 2) - 1 = a + n + 1 := by omega
  rw [hm]
  have hvn := G7.v3_int_eq hW
  have hW' : (1 / 3 : ℝ) ^ 10 < G7.v3 (((Wmat (a - 1) n).det : ℤ) : ℚ) := by
    rw [hvn, show (1 / 3 : ℝ) ^ 10 = (3 : ℝ) ^ (-(10 : ℤ)) by norm_num]
    apply zpow_lt_zpow_right₀ (by norm_num)
    omega
  have h0 := G7.norm_zero a n ha hW'
  have hg := G7.norm_gauss a n ha hW'
  rw [hvn, G7.val_eq] at h0 hg
  set D := Dpoly a (n + 2) (-40) 32 with hD
  set F : ℤ := -53 * ((n : ℤ) + 2) * ((a : ℤ) + n + 1) + 16 * ((n : ℤ) + 2) ^ 2 +
    (16 * (a : ℤ) - 54) * ((n : ℤ) + 2) + 57 - 26 * a + padicValInt 3 (Wmat (a - 1) n).det
    with hF
  have hne : D.coeff 0 ≠ 0 := by
    intro h
    rw [h, map_zero] at h0
    exact (zpow_pos (by norm_num : (0 : ℝ) < 3) _).ne' h0.symm
  have hval : padicValRat 3 (D.coeff 0) = F := by
    have h := G7.v3_eq_zpow hne
    rw [h0] at h
    have := (zpow_right_strictMono₀ (by norm_num : (1 : ℝ) < 3)).injective h
    omega
  refine ⟨hne, fun m hm => ?_, ?_⟩
  · have h1 := le_gaussNorm G7.v3 D (zero_le_one : (0 : ℝ) ≤ 1) m
    rw [one_pow, mul_one, ← G7.gv_apply, hg, G7.v3_eq_zpow hm] at h1
    rw [hval]
    have := (zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℝ) < 3)).1 h1
    omega
  · rw [hval, hF]
    push_cast
    ring


/-! ### The exact two-prime coefficient -/

theorem fcoef_max (p ell : ℤ) :
    Fcoef (-p : ℤ) (ell * Real.logb 2 3) ≤ 40 - 32 * Real.logb 2 3 ∧
    (Fcoef (-p : ℤ) (ell * Real.logb 2 3) = 40 - 32 * Real.logb 2 3 ↔
      (40 : ℝ) ≤ (-p : ℤ) ∧ ((-p : ℤ) : ℝ) ≤ ell * Real.logb 2 3 ∧
        ell * Real.logb 2 3 ≤ 32 * Real.logb 2 3) := by
  unfold Fcoef
  generalize Real.logb 2 3 = l
  generalize (((-p : ℤ)) : ℝ) = x
  generalize (ell : ℝ) * l = y
  refine ⟨?_, ?_, ?_⟩
  · simp only [min_def, max_def]
    split_ifs <;> linarith
  · intro h
    simp only [min_def, max_def] at h
    split_ifs at h <;> refine ⟨?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨h1, h2, h3⟩
    rw [min_eq_right h1, max_eq_right h2, min_eq_left (by linarith)]
    ring

/-! ### The claim -/

theorem claim : statement := by
  refine ⟨L3969.sourceOrbit tm, ?_, ?_, ?_⟩
  · intro a N p ell k2 k3 C6 P ha hN hp h2 h3 hP
    have hk2 := faces_k2 a N p ell k2 ha hN hp h2
    refine ⟨hk2, faces_eta3 a N p ell k3 ha hN h3, fun hne => ⟨?_, fun hl => ?_⟩⟩
    · exact faces_eta2 a N p ell k2 k3 C6 P ha hN hp h2 hP hne
    · exact price_ineq a N p ell k2 k3 C6 P ha hN hp hl hk2 hP (Hval P)
  · refine ⟨fun p ell _ => fcoef_max p ell, -43, 30, by norm_num, ?_⟩
    have hl := G3.logb_three_gt
    refine ((fcoef_max (-43) 30).2.2 ⟨by norm_num, ?_, ?_⟩)
    · push_cast; linarith
    · push_cast; linarith
  · intro a N k2 k3 C6 P ha hN h2 h3 hP
    refine ⟨fun hW hv => ?_, fun hW hv => ?_⟩
    · obtain ⟨hne, hval⟩ := critical_binary a N ha hN hW hv
      have hk2 := faces_k2 a N (-40) 32 k2 ha hN (by norm_num) h2
      have hne' := ((Hval_eq hP).1.2 hne)
      refine ⟨hne', ?_⟩
      rw [(Hval_eq hP).2 hne, hval, hk2]
      push_cast
      ring
    · obtain ⟨hne, hmin, hval⟩ := ternary_face a N ha hN hW hv
      have : k3 = padicValRat 3 ((Dpoly a N (-40) 32).coeff 0) := by
        obtain ⟨⟨n, hn, hn'⟩, hall⟩ := h3
        have h1 := hall 0 hne
        have h2 := hmin n hn
        omega
      refine ⟨hne, ?_, ?_⟩
      · rw [← this]
      · rw [this]; exact hval

end Collatz.L3981
