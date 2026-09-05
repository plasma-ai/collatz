/-
Collatz/SpinePotential/L92_RenormalizedValueIdentity/Proof.lean --
proof of claim L92 (renormalized value identity).

Follows the claim's proof page
(collatz/theory/spine_potential/L92_renormalized_value_identity/_proof):
one-block algebra and telescoping for (i)/(i'), band inversion for the
level-W window, term-by-term reciprocal comparison for the budget
corollary, `rpow`/`zpow` bridges for the exact-comparison
parenthetical, and the linear lower ramp for the divergence
consequence; the no-banded-cycle consequence is discharged by
boundedness (a periodic orbit takes finitely many values, so it cannot
carry the forced linear divergence).
-/
import Collatz.SpinePotential.L92_RenormalizedValueIdentity.Statement
import Mathlib.Order.Filter.AtTopBot.Archimedean
import Mathlib.Order.Filter.AtTopBot.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace Collatz.L92

/-! ### Small facts about the setup objects -/

lemma odd_ne_zero {n : ℤ} (h : Odd n) : n ≠ 0 := by
  have := Int.odd_iff.mp h
  omega

lemma eSum_zero (v : ℕ → ℕ) : eSum v 0 = 0 := rfl

lemma eSum_succ (v : ℕ → ℕ) (p : ℕ) : eSum v (p + 1) = eSum v p + v p :=
  Finset.sum_range_succ v p

lemma ratio_zero (a : ℤ) (v : ℕ → ℕ) : ratio a v 0 = 1 := by
  simp [ratio, eSum_zero]

lemma ratio_ne_zero {a : ℤ} (ha : a ≠ 0) (v : ℕ → ℕ) (j : ℕ) :
    ratio a v j ≠ 0 :=
  div_ne_zero (pow_ne_zero _ (Int.cast_ne_zero.mpr ha))
    (pow_ne_zero _ two_ne_zero)

lemma ratio_pos (v : ℕ → ℕ) (j : ℕ) : 0 < ratio 3 v j := by
  have h3 : (0 : ℚ) < ((3 : ℤ) : ℚ) := by norm_num
  exact div_pos (pow_pos h3 _) (pow_pos (by norm_num) _)

lemma renorm_zero (a : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ) :
    renorm a x v 0 = (x 0 : ℚ) := by
  simp [renorm, ratio_zero]

/-- The renormalized value's second spelling: `y_j = x_j 2^{e_j}/a^j`. -/
lemma renorm_eq (a : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ) (j : ℕ) :
    renorm a x v j = (x j : ℚ) * 2 ^ eSum v j / (a : ℚ) ^ j := by
  simp only [renorm, ratio, div_div_eq_mul_div]

/-- `x_p = R_p * y_p` (the inversion used for the (ii) pinch). -/
lemma cast_eq_ratio_mul_renorm {a : ℤ} (ha : a ≠ 0) (x : ℕ → ℤ)
    (v : ℕ → ℕ) (p : ℕ) : (x p : ℚ) = ratio a v p * renorm a x v p := by
  have h := ratio_ne_zero ha v p
  simp only [renorm]
  rw [eq_comm, mul_comm]
  exact div_mul_cancel₀ (x p : ℚ) h

/-! ### (i) The additive identity: one block, then telescope -/

lemma renorm_succ {a b : ℤ} {x : ℕ → ℤ} {v : ℕ → ℕ} (ha : Odd a)
    (ho : SyrOrbit a b x v) (j : ℕ) :
    renorm a x v (j + 1) =
      renorm a x v j + (b : ℚ) / (a : ℚ) * (ratio a v j)⁻¹ := by
  have haq : ((a : ℚ)) ≠ 0 := Int.cast_ne_zero.mpr (odd_ne_zero ha)
  have h2 : ((2 : ℚ) ^ v j) ≠ 0 := pow_ne_zero _ two_ne_zero
  have hstep : (2 : ℚ) ^ v j * (x (j + 1) : ℚ) =
      (a : ℚ) * (x j : ℚ) + (b : ℚ) := by exact_mod_cast ho.2 j
  have hx1 : (x (j + 1) : ℚ) = ((a : ℚ) * (x j : ℚ) + (b : ℚ)) / 2 ^ v j :=
    (eq_div_iff h2).mpr (by rw [mul_comm]; exact hstep)
  simp only [renorm, ratio]
  rw [eSum_succ, hx1, pow_add, pow_succ]
  field_simp
  ring

theorem additive_identity : additiveIdentity := by
  intro a b x v ha _hb ho p
  induction p with
  | zero => simp [renorm_zero]
  | succ p ih =>
      rw [Finset.sum_range_succ, renorm_succ ha ho p, ih]
      ring

/-! ### (i') The product identity -/

theorem product_identity : productIdentity := by
  intro a b x v ha _hb ho p
  have haq : ((a : ℚ)) ≠ 0 := Int.cast_ne_zero.mpr (odd_ne_zero ha)
  induction p with
  | zero => simp [eSum_zero]
  | succ p ih =>
      have hxz : ((x p : ℚ)) ≠ 0 :=
        Int.cast_ne_zero.mpr (odd_ne_zero (ho.1 p))
      have hstep : (2 : ℚ) ^ v p * (x (p + 1) : ℚ) =
          (a : ℚ) * (x p : ℚ) + (b : ℚ) := by exact_mod_cast ho.2 p
      calc (2 : ℚ) ^ eSum v (p + 1) * (x (p + 1) : ℚ)
          = (2 : ℚ) ^ eSum v p * ((2 : ℚ) ^ v p * (x (p + 1) : ℚ)) := by
            rw [eSum_succ, pow_add]; ring
        _ = (2 : ℚ) ^ eSum v p * ((a : ℚ) * (x p : ℚ) + (b : ℚ)) := by
            rw [hstep]
        _ = ((2 : ℚ) ^ eSum v p * (x p : ℚ)) *
              ((a : ℚ) * (1 + (b : ℚ) / ((a : ℚ) * (x p : ℚ)))) := by
            field_simp
        _ = ((a : ℚ) ^ p * (x 0 : ℚ) *
              ∏ j ∈ Finset.range p, (1 + (b : ℚ) / ((a : ℚ) * (x j : ℚ)))) *
              ((a : ℚ) * (1 + (b : ℚ) / ((a : ℚ) * (x p : ℚ)))) := by
            rw [ih]
        _ = (a : ℚ) ^ (p + 1) * (x 0 : ℚ) *
              ∏ j ∈ Finset.range (p + 1),
                (1 + (b : ℚ) / ((a : ℚ) * (x j : ℚ))) := by
            rw [Finset.prod_range_succ, pow_succ]; ring

/-! ### Setup fidelity: the block valuations are pinned -/

theorem valuation_pinned : valuationPinned := by
  intro a b x v _ha _hb ho j
  constructor
  · exact ⟨x (j + 1), (ho.2 j).symm⟩
  · rintro ⟨c, hc⟩
    have h := ho.2 j
    rw [hc, pow_succ, mul_assoc] at h
    have hx : x (j + 1) = 2 * c :=
      mul_left_cancel₀ (pow_ne_zero _ two_ne_zero) h
    have hodd := Int.odd_iff.mp (ho.1 (j + 1))
    omega

/-! ### Band facts (real edges, rational member) -/

lemma six_pos : (0 : ℝ) < 6 := by norm_num

lemma band_lo_pos (W : ℝ) : (0 : ℝ) < (6 : ℝ) ^ (-W) :=
  Real.rpow_pos_of_pos six_pos _

lemma band_hi_pos (W : ℝ) : (0 : ℝ) < (6 : ℝ) ^ W :=
  Real.rpow_pos_of_pos six_pos _

/-- The band is symmetric: reciprocation swaps its ends, so the
reciprocal of a member is a member. -/
lemma inv_mem_band {W r : ℝ} (h1 : (6 : ℝ) ^ (-W) ≤ r)
    (h2 : r ≤ (6 : ℝ) ^ W) :
    (6 : ℝ) ^ (-W) ≤ r⁻¹ ∧ r⁻¹ ≤ (6 : ℝ) ^ W := by
  have hrpos : (0 : ℝ) < r := lt_of_lt_of_le (band_lo_pos W) h1
  constructor
  · have h := one_div_le_one_div_of_le hrpos h2
    rw [one_div, one_div, ← Real.rpow_neg six_pos.le] at h
    exact h
  · have h := one_div_le_one_div_of_le (band_lo_pos W) h1
    rw [one_div, one_div, Real.rpow_neg six_pos.le, inv_inv] at h
    exact h

/-! ### (ii) The level-W window -/

theorem level_w_window : levelWWindow := by
  intro x v ho hx0 W _hW p hM
  have hx0R : (0 : ℝ) < (x 0 : ℝ) := by exact_mod_cast hx0
  -- the additive identity at (3,1), cast to ℝ
  have hid := additive_identity 3 1 x v ⟨1, by norm_num⟩ ⟨0, by norm_num⟩ ho p
  have hcast := congrArg (fun q : ℚ => (q : ℝ)) hid
  push_cast at hcast
  -- each reciprocal summand is in the band
  have hsum_lo : (p : ℝ) * (6 : ℝ) ^ (-W) ≤
      ∑ j ∈ Finset.range p, ((ratio 3 v j : ℝ))⁻¹ := by
    calc (p : ℝ) * (6 : ℝ) ^ (-W)
        = ∑ _j ∈ Finset.range p, (6 : ℝ) ^ (-W) := by
          rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
      _ ≤ ∑ j ∈ Finset.range p, ((ratio 3 v j : ℝ))⁻¹ := by
          apply Finset.sum_le_sum
          intro j hj
          have hj' : j ≤ p := (Finset.mem_range.mp hj).le
          exact (inv_mem_band (hM j hj').1 (hM j hj').2).1
  have hsum_hi : ∑ j ∈ Finset.range p, ((ratio 3 v j : ℝ))⁻¹ ≤
      (p : ℝ) * (6 : ℝ) ^ W := by
    calc ∑ j ∈ Finset.range p, ((ratio 3 v j : ℝ))⁻¹
        ≤ ∑ _j ∈ Finset.range p, (6 : ℝ) ^ W := by
          apply Finset.sum_le_sum
          intro j hj
          have hj' : j ≤ p := (Finset.mem_range.mp hj).le
          exact (inv_mem_band (hM j hj').1 (hM j hj').2).2
      _ = (p : ℝ) * (6 : ℝ) ^ W := by
          rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  -- the y_p pinch
  have hy_lo : (x 0 : ℝ) + p * (6 : ℝ) ^ (-W) / 3 ≤ (renorm 3 x v p : ℝ) := by
    linarith [hcast, hsum_lo]
  have hy_hi : (renorm 3 x v p : ℝ) ≤ (x 0 : ℝ) + p * (6 : ℝ) ^ W / 3 := by
    linarith [hcast, hsum_hi]
  -- the x_p pinch: x_p = R_p y_p with R_p in the band and y_p pinched
  have hxpR : (x p : ℝ) = ((ratio 3 v p : ℝ)) * (renorm 3 x v p : ℝ) := by
    have h := congrArg (fun q : ℚ => (q : ℝ))
      (cast_eq_ratio_mul_renorm (by norm_num : (3 : ℤ) ≠ 0) x v p)
    push_cast at h
    exact h
  have hRp := hM p le_rfl
  have hA_pos : (0 : ℝ) < (x 0 : ℝ) + p * (6 : ℝ) ^ (-W) / 3 :=
    add_pos_of_pos_of_nonneg hx0R
      (by have := band_lo_pos W; positivity)
  have hlo : (6 : ℝ) ^ (-W) * ((x 0 : ℝ) + p * (6 : ℝ) ^ (-W) / 3) ≤
      (x p : ℝ) := by
    rw [hxpR]
    exact mul_le_mul hRp.1 hy_lo hA_pos.le
      (le_trans (band_lo_pos W).le hRp.1)
  have hhi : (x p : ℝ) ≤ (6 : ℝ) ^ W * ((x 0 : ℝ) + p * (6 : ℝ) ^ W / 3) := by
    rw [hxpR]
    exact mul_le_mul hRp.2 hy_hi (le_trans hA_pos.le hy_lo) (band_hi_pos W).le
  exact ⟨⟨hy_lo, hy_hi⟩, hlo, hhi⟩

/-! ### (iii) The budget corollary -/

theorem budget_corollary : budgetCorollary := by
  intro x v ho hx0 W hW p hM
  apply Finset.sum_le_sum
  intro j hj
  have hjp : j ≤ p := (Finset.mem_range.mp hj).le
  have hMj : MarginalPrefix W v j := fun i hi => hM i (hi.trans hjp)
  have hwin := (level_w_window x v ho hx0 W hW j hMj).2.1
  have hx0R : (0 : ℝ) < (x 0 : ℝ) := by exact_mod_cast hx0
  have hA_pos : (0 : ℝ) < (x 0 : ℝ) + j * (6 : ℝ) ^ (-W) / 3 :=
    add_pos_of_pos_of_nonneg hx0R
      (by have := band_lo_pos W; positivity)
  have hpos : (0 : ℝ) <
      (6 : ℝ) ^ (-W) * ((x 0 : ℝ) + j * (6 : ℝ) ^ (-W) / 3) :=
    mul_pos (band_lo_pos W) hA_pos
  exact one_div_le_one_div_of_le hpos hwin

/-! ### Band parenthetical: exact rational comparisons -/

lemma rpow_natCast_eq_qcast (n : ℕ) :
    (6 : ℝ) ^ ((n : ℝ)) = (((6 : ℚ) ^ (n : ℤ) : ℚ) : ℝ) := by
  rw [Real.rpow_natCast, Rat.cast_zpow, zpow_natCast]
  norm_num

lemma rpow_neg_natCast_eq_qcast (n : ℕ) :
    (6 : ℝ) ^ (-(n : ℝ)) = (((6 : ℚ) ^ (-(n : ℤ)) : ℚ) : ℝ) := by
  rw [Real.rpow_neg six_pos.le, Real.rpow_natCast, Rat.cast_zpow, zpow_neg,
    zpow_natCast]
  norm_num

theorem integer_band_rational : integerBandRational := by
  intro r n
  rw [rpow_natCast_eq_qcast n, rpow_neg_natCast_eq_qcast n, Rat.cast_le,
    Rat.cast_le]

theorem half_integer_band_squares : halfIntegerBandSquares := by
  intro r m hr
  have hrR : (0 : ℝ) < (r : ℝ) := by exact_mod_cast hr
  have hhalf_pos : (0 : ℝ) < (6 : ℝ) ^ ((m : ℝ) / 2) := band_hi_pos _
  have hneg_pos : (0 : ℝ) < (6 : ℝ) ^ (-((m : ℝ) / 2)) := band_lo_pos _
  -- squaring the half-integer edges gives the integer edges
  have hsq_hi : ((6 : ℝ) ^ ((m : ℝ) / 2)) ^ (2 : ℕ) = (6 : ℝ) ^ ((m : ℝ)) := by
    rw [← Real.rpow_natCast ((6 : ℝ) ^ ((m : ℝ) / 2)) 2,
      ← Real.rpow_mul six_pos.le]
    congr 1
    push_cast
    ring
  have hsq_lo : ((6 : ℝ) ^ (-((m : ℝ) / 2))) ^ (2 : ℕ) =
      (6 : ℝ) ^ (-(m : ℝ)) := by
    rw [← Real.rpow_natCast ((6 : ℝ) ^ (-((m : ℝ) / 2))) 2,
      ← Real.rpow_mul six_pos.le]
    congr 1
    push_cast
    ring
  -- comparisons square and unsquare on positives
  have hiff_hi : ((r : ℝ) ≤ (6 : ℝ) ^ ((m : ℝ) / 2)) ↔
      ((r : ℝ)) ^ (2 : ℕ) ≤ (6 : ℝ) ^ ((m : ℝ)) := by
    rw [← hsq_hi]
    exact (pow_le_pow_iff_left₀ hrR.le hhalf_pos.le two_ne_zero).symm
  have hiff_lo : ((6 : ℝ) ^ (-((m : ℝ) / 2)) ≤ (r : ℝ)) ↔
      (6 : ℝ) ^ (-(m : ℝ)) ≤ ((r : ℝ)) ^ (2 : ℕ) := by
    rw [← hsq_lo]
    exact (pow_le_pow_iff_left₀ hneg_pos.le hrR.le two_ne_zero).symm
  have hc : (((r ^ 2 : ℚ)) : ℝ) = ((r : ℝ)) ^ (2 : ℕ) := by push_cast; ring
  rw [hiff_hi, hiff_lo, rpow_natCast_eq_qcast m, rpow_neg_natCast_eq_qcast m,
    ← hc, Rat.cast_le, Rat.cast_le]

/-! ### Consequence: marginal forever forces linear divergence -/

theorem marginal_divergence : marginalDivergence := by
  intro x v ho hx0 W hW hM
  have hwin := fun p => (level_w_window x v ho hx0 W hW p (hM p)).2
  refine ⟨?_, hwin⟩
  have hd : (0 : ℝ) < (6 : ℝ) ^ (-W) := band_lo_pos W
  have hx0R : (0 : ℝ) < (x 0 : ℝ) := by exact_mod_cast hx0
  have hc : (0 : ℝ) < (6 : ℝ) ^ (-W) * (6 : ℝ) ^ (-W) / 3 := by positivity
  have hscaled : Filter.Tendsto
      (fun p : ℕ => (6 : ℝ) ^ (-W) * (6 : ℝ) ^ (-W) / 3 * (p : ℝ))
      Filter.atTop Filter.atTop :=
    (tendsto_natCast_atTop_atTop).const_mul_atTop hc
  apply Filter.tendsto_atTop_mono _ hscaled
  intro p
  have h := (hwin p).1
  have heq : (6 : ℝ) ^ (-W) * ((x 0 : ℝ) + p * (6 : ℝ) ^ (-W) / 3) =
      (6 : ℝ) ^ (-W) * (x 0 : ℝ) +
        (6 : ℝ) ^ (-W) * (6 : ℝ) ^ (-W) / 3 * (p : ℝ) := by ring
  linarith [mul_pos hd hx0R, heq ▸ h]

/-! ### Consequence: no cycle stays banded -/

theorem no_banded_cycle : noBandedCycle := by
  intro x v ho hx0 P hP hper W hW hM
  have hdiv := (marginal_divergence x v ho hx0 W hW hM).1
  -- every iterate equals one of the first P values
  have hshift : ∀ q r : ℕ, x (r + P * q) = x r := by
    intro q
    induction q with
    | zero => intro r; simp
    | succ q ih =>
        intro r
        have h : r + P * (q + 1) = r + P * q + P := by ring
        rw [h, hper (r + P * q)]
        exact ih r
  have hval : ∀ p : ℕ, ∃ r, r < P ∧ x p = x r := by
    intro p
    refine ⟨p % P, Nat.mod_lt _ (by omega), ?_⟩
    conv_lhs => rw [← Nat.mod_add_div p P]
    exact hshift (p / P) (p % P)
  -- so the orbit is bounded above, contradicting divergence
  have hne : (Finset.range P).Nonempty :=
    Finset.nonempty_range_iff.mpr (by omega)
  obtain ⟨M, hMbound⟩ : ∃ M : ℝ, ∀ p, (x p : ℝ) ≤ M := by
    refine ⟨(Finset.range P).sup' hne fun r => (x r : ℝ), fun p => ?_⟩
    obtain ⟨r, hr, he⟩ := hval p
    rw [he]
    exact Finset.le_sup' (fun r => (x r : ℝ)) (Finset.mem_range.mpr hr)
  obtain ⟨p, hp⟩ := (Filter.tendsto_atTop.mp hdiv (M + 1)).exists
  linarith [hMbound p]

/-! ### The claim -/

theorem claim : statement :=
  ⟨additive_identity, product_identity, valuation_pinned,
    level_w_window, budget_corollary,
    integer_band_rational, half_integer_band_squares,
    marginal_divergence, no_banded_cycle⟩

end Collatz.L92
