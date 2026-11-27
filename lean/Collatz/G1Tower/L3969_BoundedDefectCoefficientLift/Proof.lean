/-
Collatz/G1Tower/L3969_BoundedDefectCoefficientLift/Proof.lean -- proof of claim L3969.

Wiki claim: wiki/theory/g1_tower/L3969_bounded_defect_coefficient_lift (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Valuations and curvature: `v2_f`, `v2_μ` give `v₂(f_i)` and `v₂(μ_i) = a_i`;
  the grouped sequence `μ` is positive and log-concave with ratio `α = q/r`
  (`μ_logconc`, via the log-concavity of `h_i = c₁ + c₀ (27/32)^i`).
* The uniform Toeplitz estimate (4): normalizing a `μ`-Toeplitz matrix by the
  centre `k` gives the symbol coefficients `A_s` (`Asym`), which satisfy the
  explicit decay bounds (`Ap_le`, `Am_le`, `Asym_tail_le`); a discrete Fourier
  argument turns the pointwise bound `Re p > 1/40` into the coercivity
  `z·Az ≥ |z|²/40` (`Psym_ge`, `Qf_eq`, `coercive_toep`), the Schur test gives
  `|Az| ≤ 3|z|`, and the determinant bounds follow (`det_bounds_of_coercive`,
  `T_bounds`).
* Exact valuations of Toeplitz determinants by the tangent-line argument
  (`a_tangent`, `det_val`, `v2_T`), and the general minor bound
  (`tangent_right`, `det_norm_le`).
* The kernel section: pivot matrix `Pm`, the section vectors `secVec`,
  uniqueness of lifts (`section_iff`, `secVec`, `lift_unique`); the determinant
  identity (3) by a Schur complement and the augmented-array elimination
  (`det_aug`, `det_blocks`, `det_identity`).
* The real price bounds (1): the inverse bound for the normalized system gives
  `∑|pivots| ≤ 1/25` (`pivot_bound_real`, `pivot_sums_small`), whence
  `vM`, `v0` bounds and `bounds_main`.
* The two-adic images (2): the value formula `U ξ + V = -16 r^7 ∑' ρ_u`
  (`value_eq_rho`), the bordered-determinant bound on the residual rows
  (`sigma_norm`), Cramer integrality of the pivots (`pivot_norm`), and the
  index count `D_val` (`kernelImage_sub`, `valueSet_sub_sectionImage`).
* The source orbit: the normalized tails `τ_i` (`τ`, `τ_rec`), the deep runs and
  the `11010` cells (`deep_run`, `cell_step`, `cells`), `block_ok`,
  `sourceOrbit`.
* Formal tending H1 from the block structure of the word (`tendingH1_word`).
* Asymptotics: `H_asymp`, and `tau_log` through `logb_T`, `lm_sub_Mmain`.
* The iff: `gain_bounded` for rational `ξ`, and for irrational `ξ` the
  pigeonhole lattice vector `pigeonhole_pair` with `iff_reverse`.
-/
import Collatz.G1Tower.L3969_BoundedDefectCoefficientLift.Statement
import Mathlib

namespace Collatz.L3969

open Finset

lemma v2_three : padicValRat 2 (3 : ℚ) = 0 := by
  have : padicValRat 2 ((3 : ℕ) : ℚ) = (padicValNat 2 3 : ℤ) := padicValRat.of_nat
  simp only [Nat.cast_ofNat] at this
  rw [this]
  have : padicValNat 2 3 = 0 := padicValNat.eq_zero_of_not_dvd (by norm_num)
  simp [this]

lemma v2_two : padicValRat 2 (2 : ℚ) = 1 := by
  have := padicValRat.self (p := 2) (by norm_num)
  simpa using this

lemma v2_pow' (x : ℚ) (_hx : x ≠ 0) (k : ℕ) : padicValRat 2 (x ^ k) = k * padicValRat 2 x :=
  padicValRat.pow x

lemma v2_odd (n : ℕ) (h : ¬ 2 ∣ n) : padicValRat 2 (n : ℚ) = 0 := by
  rw [padicValRat.of_nat, padicValNat.eq_zero_of_not_dvd h]; simp

lemma v2_pow2_div (x y : ℕ) : padicValRat 2 ((2 : ℚ) ^ x / 3 ^ y) = x := by
  rw [padicValRat.div (by positivity) (by positivity), v2_pow' _ (by norm_num),
    v2_pow' _ (by norm_num), v2_two, v2_three]
  simp

lemma v2_r : padicValRat 2 r = 1 := by
  have := v2_pow2_div 1 1
  simpa [r] using this

lemma v2_q : padicValRat 2 q = 10 := by
  have := v2_pow2_div 10 8
  simpa [q] using this

lemma v2_z₀ : padicValRat 2 z₀ = 38 := by
  have := v2_pow2_div 38 27
  simpa [z₀] using this

lemma r_pos : 0 < r := by unfold r; norm_num
lemma q_pos : 0 < q := by unfold q; norm_num
lemma z₀_pos : 0 < z₀ := by unfold z₀; norm_num
lemma z₁_pos : 0 < z₁ := by unfold z₁; have := z₀_pos; positivity

/-- `g_i = c₀ + c₁ (32/27)^i`. -/
def g (i : ℕ) : ℚ := c₀ + c₁ * (32 / 27) ^ i

lemma f_eq (ε : ℕ → ℕ) (i : ℕ) :
    f ε i = r ^ E ε i * q ^ i.choose 2 * z₀ ^ i * g i := by
  unfold f g z₁
  rw [mul_pow]
  ring

lemma c₁_big : 51 / 5 < c₁ := by
  unfold c₁; norm_num

lemma g_ge (i : ℕ) : c₀ + c₁ ≤ g i := by
  unfold g
  have h1 : (1 : ℚ) ≤ (32 / 27) ^ i := one_le_pow₀ (by norm_num)
  have h2 : 0 < c₁ := by have := c₁_big; linarith
  nlinarith

lemma g_pos (i : ℕ) : 0 < g i := by
  have := g_ge i
  have h := c₁_big
  unfold c₀ at this
  linarith

lemma f_pos (ε : ℕ → ℕ) (i : ℕ) : 0 < f ε i := by
  rw [f_eq]
  have := g_pos i
  have := r_pos; have := q_pos; have := z₀_pos
  positivity

lemma v2_g (i : ℕ) : padicValRat 2 (g i) = 0 := by
  unfold g
  have h0 : padicValRat 2 c₀ = 0 := by
    have : padicValRat 2 ((-51 : ℚ) / 5) = 0 := by
      rw [padicValRat.div (by norm_num) (by norm_num), padicValRat.neg]
      have h51 := v2_odd 51 (by norm_num)
      have h5 := v2_odd 5 (by norm_num)
      simp only [Nat.cast_ofNat] at h51 h5
      rw [h51, h5]; simp
    simpa [c₀] using this
  have h1 : padicValRat 2 (c₁ * (32 / 27) ^ i) = 28 + 5 * i := by
    have hc : padicValRat 2 c₁ = 28 := by
      have : c₁ = (2 : ℚ) ^ 28 * (7 / (5 * 27 ^ 5)) := by unfold c₁; norm_num
      rw [this, padicValRat.mul (by positivity) (by positivity), v2_pow' _ (by norm_num),
        v2_two]
      have h7 : padicValRat 2 ((7 : ℚ) / (5 * 27 ^ 5)) = 0 := by
        rw [padicValRat.div (by norm_num) (by norm_num)]
        have h7' := v2_odd 7 (by norm_num)
        have h5' : padicValRat 2 (5 * 27 ^ 5 : ℚ) = 0 := by
          rw [show (5 * 27 ^ 5 : ℚ) = ((5 * 27 ^ 5 : ℕ) : ℚ) by push_cast; ring]
          exact v2_odd _ (by norm_num)
        simp only [Nat.cast_ofNat] at h7'
        rw [h7', h5']; simp
      rw [h7]; simp
    have hd : padicValRat 2 ((32 / 27 : ℚ) ^ i) = 5 * i := by
      have : ((32 / 27 : ℚ) ^ i) = (2 ^ 5 / 3 ^ 3 : ℚ) ^ i := by norm_num
      rw [this, v2_pow' _ (by positivity)]
      have := v2_pow2_div 5 3
      rw [this]; push_cast; ring
    rw [padicValRat.mul (by unfold c₁; norm_num) (by positivity), hc, hd]
  rw [padicValRat.add_eq_of_lt]
  · exact h0
  · have := c₁_big; have h := one_le_pow₀ (n := i) (show (1 : ℚ) ≤ 32 / 27 by norm_num)
    have := g_pos i; unfold g at this; exact this.ne'
  · unfold c₀; norm_num
  · have h2 : 0 < c₁ := by have := c₁_big; linarith
    have : 0 < (32 / 27 : ℚ) ^ i := by positivity
    positivity
  · rw [h0, h1]; omega


lemma two_mul_choose_two (i : ℕ) : 2 * i.choose 2 + i = i ^ 2 := by
  induction i with
  | zero => simp
  | succ j ih =>
    rw [Nat.choose_succ_succ, Nat.choose_one_right]
    nlinarith [ih]

lemma E_succ (ε : ℕ → ℕ) (i : ℕ) : E ε (i + 1) = E ε i + ε (i + 1) := by
  unfold E; rw [Finset.sum_range_succ]

lemma E_mono (ε : ℕ → ℕ) {i j : ℕ} (h : i ≤ j) : E ε i ≤ E ε j := by
  unfold E
  exact Finset.sum_le_sum_of_subset (Finset.range_mono (by omega))

lemma E_le (B : ℕ) (ε : ℕ → ℕ) (hε : ∀ i, ε i ≤ B) (i : ℕ) : E ε i ≤ B * (i + 1) := by
  unfold E
  calc ∑ j ∈ range (i + 1), ε j ≤ ∑ _j ∈ range (i + 1), B := Finset.sum_le_sum (fun j _ => hε j)
    _ = B * (i + 1) := by simp [mul_comm]

lemma v2_f (ε : ℕ → ℕ) (i : ℕ) :
    padicValRat 2 (f ε i) = ((5 * i ^ 2 + 33 * i + E ε i : ℕ) : ℤ) := by
  have hr := r_pos; have hq := q_pos; have hz := z₀_pos; have hg := g_pos i
  rw [f_eq, padicValRat.mul (by positivity) hg.ne', padicValRat.mul (by positivity) (by positivity),
    padicValRat.mul (by positivity) (by positivity), v2_g, v2_pow' _ hr.ne', v2_pow' _ hq.ne',
    v2_pow' _ hz.ne', v2_r, v2_q, v2_z₀]
  have h := two_mul_choose_two i
  zify at h
  push_cast
  linarith

lemma L_pos (B : ℕ) : 1 ≤ L B := by
  unfold L; split_ifs <;> omega

lemma v2_sum_first (F : ℕ → ℚ) (hpos : ∀ i, 0 < F i) (n : ℕ)
    (hlt : ∀ h, 0 < h → h < n + 1 → padicValRat 2 (F 0) < padicValRat 2 (F h)) :
    padicValRat 2 (∑ h ∈ range (n + 1), F h) = padicValRat 2 (F 0) := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp
  rw [Finset.range_eq_Ico, Finset.sum_eq_sum_Ico_succ_bot (by omega)]
  have hne : (Finset.Ico (0 + 1) (n + 1)).Nonempty := ⟨1, by simp; omega⟩
  have hl := padicValRat.lt_sum_of_lt (p := 2) (j := 0) (F := F) hne
    (fun i hi => hlt i (by simp at hi; omega) (by simp at hi; omega)) hpos
  have hsum : 0 < ∑ i ∈ Finset.Ico (0 + 1) (n + 1), F i :=
    Finset.sum_pos (fun i _ => hpos i) hne
  exact padicValRat.add_eq_of_lt (by have := hpos 0; positivity) (hpos 0).ne' hsum.ne' hl

lemma μ_pos (B : ℕ) (ε : ℕ → ℕ) (i : ℕ) : 0 < μ B ε i := by
  unfold μ
  exact Finset.sum_pos (fun h _ => f_pos ε _) ⟨0, by simp; exact L_pos B⟩

lemma v2_μ (B : ℕ) (ε : ℕ → ℕ) (i : ℕ) :
    padicValRat 2 (μ B ε i) = (a B ε i : ℤ) := by
  unfold μ
  obtain ⟨n, hn⟩ : ∃ n, L B = n + 1 := ⟨L B - 1, by have := L_pos B; omega⟩
  rw [show (∑ h ∈ range (L B), f ε (L B * i + h)) = ∑ h ∈ range (n + 1), f ε (L B * i + h) by
    rw [hn], v2_sum_first (fun h => f ε (L B * i + h)) (fun h => f_pos ε _) n]
  · simp only [add_zero]
    rw [v2_f]
    unfold a
    push_cast
    ring
  · intro h h0 hh
    simp only [add_zero]
    rw [v2_f, v2_f]
    have := E_mono ε (show L B * i ≤ L B * i + h by omega)
    push_cast
    have h2 : (L B * i) ^ 2 ≤ (L B * i + h) ^ 2 := Nat.pow_le_pow_left (by omega) 2
    zify at this h2 ⊢
    omega

end Collatz.L3969

namespace Collatz.L3969

open Finset

/-- `h_i = c₁ + c₀ (27/32)^i`. -/
def hh (i : ℕ) : ℚ := c₁ + c₀ * (27 / 32) ^ i

lemma z₀_eq : z₀ = 27 / 32 * z₁ := by unfold z₁; ring

lemma f_eq_h (ε : ℕ → ℕ) (i : ℕ) :
    f ε i = r ^ E ε i * q ^ i.choose 2 * z₁ ^ i * hh i := by
  unfold f hh
  rw [z₀_eq, mul_pow]
  ring

lemma z₁_small : z₁ < 1 / 20 := by unfold z₁ z₀; norm_num

lemma r_lt_one : r < 1 := by unfold r; norm_num
lemma q_lt_one : q < 1 := by unfold q; norm_num

lemma hh_zero_pos : c₁ / 2 < hh 0 := by
  unfold hh c₁ c₀; norm_num

lemma hh_lt_c₁ (i : ℕ) : hh i < c₁ := by
  unfold hh c₀
  have : 0 < (27 / 32 : ℚ) ^ i := by positivity
  linarith

lemma hh_ge (i : ℕ) : hh 0 ≤ hh i := by
  unfold hh c₀
  have h1 : (27 / 32 : ℚ) ^ i ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  simp only [pow_zero]
  nlinarith

lemma hh_pos (i : ℕ) : 0 < hh i := by
  have := hh_zero_pos; have := hh_ge i
  have h := c₁_big
  linarith

lemma hh_succ_le (i : ℕ) : hh (i + 1) ≤ 2 * hh i := by
  have h1 := hh_lt_c₁ (i + 1); have h2 := hh_ge i; have h3 := hh_zero_pos
  linarith

/-- Strict log-concavity of `h`. -/
lemma hh_logconcave (x l : ℕ) (hl : l ≤ x) :
    hh (x - l) * hh (x + l) ≤ hh x * hh x := by
  obtain ⟨y, rfl⟩ : ∃ y, x = y + l := ⟨x - l, by omega⟩
  simp only [Nat.add_sub_cancel]
  unfold hh
  set s : ℚ := (27 / 32) ^ l with hs
  set u : ℚ := (27 / 32) ^ y with hu
  have hs0 : 0 < s := by positivity
  have hu0 : 0 < u := by positivity
  have hs1 : s ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have e1 : (27 / 32 : ℚ) ^ (y + l) = u * s := by rw [pow_add]
  have e2 : (27 / 32 : ℚ) ^ (y + l + l) = u * s * s := by rw [pow_add, pow_add]
  rw [e1, e2]
  have hc : 0 < c₁ := by have := c₁_big; linarith
  have hc0 : c₀ < 0 := by unfold c₀; norm_num
  -- the difference is `c₀ c₁ u (s - 1)^2` up to the factor `s`
  have key : (c₁ + c₀ * u) * (c₁ + c₀ * (u * s * s)) - (c₁ + c₀ * (u * s)) * (c₁ + c₀ * (u * s)) =
      c₁ * c₀ * u * (1 - s) ^ 2 := by ring
  have hcc : c₁ * c₀ < 0 := mul_neg_of_pos_of_neg hc hc0
  have : c₁ * c₀ * u * (1 - s) ^ 2 ≤ 0 := by
    have h0 : 0 ≤ u * (1 - s) ^ 2 := by positivity
    have := mul_nonpos_of_nonpos_of_nonneg hcc.le h0
    linarith
  linarith

lemma f_succ_le (ε : ℕ → ℕ) (j : ℕ) : f ε (j + 1) ≤ 2 * z₁ * q ^ j * f ε j := by
  rw [f_eq_h, f_eq_h]
  have hq := q_pos; have hr := r_pos; have hz := z₁_pos
  have e1 : E ε (j + 1) = E ε j + ε (j + 1) := E_succ ε j
  have e2 : (j + 1).choose 2 = j.choose 2 + j := by
    rw [Nat.choose_succ_succ, Nat.choose_one_right]; ring
  rw [e1, e2, pow_add r, pow_add q, pow_succ z₁]
  have hr1 : r ^ ε (j + 1) ≤ 1 := pow_le_one₀ r_pos.le r_lt_one.le
  have hh1 := hh_succ_le j
  have hhp := hh_pos j
  have hhp1 := hh_pos (j + 1)
  have hA : 0 < r ^ E ε j * q ^ j.choose 2 * z₁ ^ j := by positivity
  have hB : 0 < q ^ j := by positivity
  calc r ^ E ε j * r ^ ε (j + 1) * (q ^ j.choose 2 * q ^ j) * (z₁ ^ j * z₁) * hh (j + 1)
      = (r ^ E ε j * q ^ j.choose 2 * z₁ ^ j) * ((q ^ j * z₁) * (r ^ ε (j + 1) * hh (j + 1))) := by ring
    _ ≤ (r ^ E ε j * q ^ j.choose 2 * z₁ ^ j) * ((q ^ j * z₁) * (1 * (2 * hh j))) := by
        apply mul_le_mul_of_nonneg_left _ hA.le
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        calc r ^ ε (j + 1) * hh (j + 1) ≤ 1 * hh (j + 1) :=
              mul_le_mul_of_nonneg_right hr1 hhp1.le
          _ ≤ 1 * (2 * hh j) := by linarith
    _ = 2 * z₁ * q ^ j * (r ^ E ε j * q ^ j.choose 2 * z₁ ^ j * hh j) := by ring

end Collatz.L3969

namespace Collatz.L3969

open Finset

/-- `α = q / r = 512/2187`. -/
def α : ℚ := 512 / 2187

lemma α_eq : α = q / r := by unfold α q r; norm_num
lemma α_pos : 0 < α := by unfold α; norm_num
lemma α_lt : α < 1 / 4 := by unfold α; norm_num

lemma E_add_le (B : ℕ) (ε : ℕ → ℕ) (hε : ∀ i, ε i ≤ B) (y l : ℕ) :
    E ε (y + l) ≤ E ε y + B * l := by
  induction l with
  | zero => simp
  | succ l ih =>
    rw [← add_assoc, E_succ]
    have := hε (y + l + 1)
    rw [Nat.mul_succ]
    omega

lemma choose_two_id (y L : ℕ) :
    (y).choose 2 + (y + 2 * L).choose 2 = 2 * (y + L).choose 2 + L ^ 2 := by
  have h1 := two_mul_choose_two y
  have h2 := two_mul_choose_two (y + 2 * L)
  have h3 := two_mul_choose_two (y + L)
  zify at h1 h2 h3 ⊢
  nlinarith

lemma f_logconc (B : ℕ) (ε : ℕ → ℕ) (hε : ∀ i, ε i ≤ B) (y L : ℕ) :
    f ε y * f ε (y + 2 * L) * r ^ (B * L) ≤ q ^ (L ^ 2) * f ε (y + L) ^ 2 := by
  rw [f_eq_h, f_eq_h, f_eq_h]
  have hq := q_pos; have hr := r_pos; have hz := z₁_pos
  have hE1 := E_add_le B ε hε y L
  have hE2 : E ε (y + L) ≤ E ε (y + 2 * L) := E_mono ε (by omega)
  have hr_le : r ^ (E ε y + E ε (y + 2 * L) + B * L) ≤ r ^ (2 * E ε (y + L)) :=
    pow_le_pow_of_le_one hr.le r_lt_one.le (by omega)
  have hhc : hh y * hh (y + 2 * L) ≤ hh (y + L) * hh (y + L) := by
    have := hh_logconcave (y + L) L (by omega)
    rwa [show y + L - L = y by omega, show y + L + L = y + 2 * L by omega] at this
  have hp0 := hh_pos y; have hp1 := hh_pos (y + L); have hp2 := hh_pos (y + 2 * L)
  have hcq := choose_two_id y L
  have e_lhs : r ^ E ε y * q ^ y.choose 2 * z₁ ^ y * hh y *
        (r ^ E ε (y + 2 * L) * q ^ (y + 2 * L).choose 2 * z₁ ^ (y + 2 * L) * hh (y + 2 * L)) *
        r ^ (B * L) =
      (r ^ (E ε y + E ε (y + 2 * L) + B * L)) * q ^ (y.choose 2 + (y + 2 * L).choose 2) *
        z₁ ^ (2 * y + 2 * L) * (hh y * hh (y + 2 * L)) := by
    rw [pow_add r, pow_add r, pow_add q, show 2 * y + 2 * L = y + (y + 2 * L) by ring, pow_add z₁]
    ring
  have e_rhs : q ^ L ^ 2 * (r ^ E ε (y + L) * q ^ (y + L).choose 2 * z₁ ^ (y + L) * hh (y + L)) ^ 2 =
      (r ^ (2 * E ε (y + L))) * q ^ (2 * (y + L).choose 2 + L ^ 2) *
        z₁ ^ (2 * y + 2 * L) * (hh (y + L) * hh (y + L)) := by
    rw [pow_add q, pow_mul r, mul_pow, mul_pow, mul_pow, ← pow_mul, ← pow_mul,
      show 2 * y + 2 * L = (y + L) * 2 by ring, pow_mul z₁]
    ring
  rw [e_lhs, e_rhs, hcq]
  have hzz : 0 < z₁ ^ (2 * y + 2 * L) := by positivity
  have hqq : 0 < q ^ (2 * (y + L).choose 2 + L ^ 2) := by positivity
  have hrr : 0 < r ^ (E ε y + E ε (y + 2 * L) + B * L) := by positivity
  calc r ^ (E ε y + E ε (y + 2 * L) + B * L) * q ^ (2 * (y + L).choose 2 + L ^ 2) *
        z₁ ^ (2 * y + 2 * L) * (hh y * hh (y + 2 * L))
      ≤ r ^ (2 * E ε (y + L)) * q ^ (2 * (y + L).choose 2 + L ^ 2) *
        z₁ ^ (2 * y + 2 * L) * (hh (y + L) * hh (y + L)) := by
        apply mul_le_mul _ hhc (by positivity) (by positivity)
        apply mul_le_mul_of_nonneg_right _ hzz.le
        exact mul_le_mul_of_nonneg_right hr_le hqq.le

lemma f_pow_le (ε : ℕ → ℕ) (j h : ℕ) : f ε (j + h) ≤ (2 * z₁) ^ h * f ε j := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [← add_assoc]
    have h1 := f_succ_le ε (j + h)
    have hq : q ^ (j + h) ≤ 1 := pow_le_one₀ q_pos.le q_lt_one.le
    have hz := z₁_pos
    have hf := f_pos ε (j + h)
    have : 2 * z₁ * q ^ (j + h) * f ε (j + h) ≤ 2 * z₁ * f ε (j + h) := by
      have : 0 ≤ 2 * z₁ * f ε (j + h) := by positivity
      nlinarith
    calc f ε (j + h + 1) ≤ 2 * z₁ * f ε (j + h) := h1.trans this
      _ ≤ 2 * z₁ * ((2 * z₁) ^ h * f ε j) := by
        apply mul_le_mul_of_nonneg_left ih (by positivity)
      _ = (2 * z₁) ^ (h + 1) * f ε j := by ring

lemma μ_ge (B : ℕ) (ε : ℕ → ℕ) (i : ℕ) : f ε (L B * i) ≤ μ B ε i := by
  unfold μ
  have := Finset.single_le_sum (f := fun h => f ε (L B * i + h)) (fun h _ => (f_pos ε _).le)
    (show 0 ∈ range (L B) by simp; exact L_pos B)
  simpa using this

lemma μ_le (B : ℕ) (ε : ℕ → ℕ) (i : ℕ) : μ B ε i ≤ f ε (L B * i) / (1 - 2 * z₁) := by
  unfold μ
  have hw : 2 * z₁ < 1 := by have := z₁_small; linarith
  have hz := z₁_pos
  have h1 : ∑ h ∈ range (L B), f ε (L B * i + h) ≤ ∑ h ∈ range (L B), (2 * z₁) ^ h * f ε (L B * i) :=
    Finset.sum_le_sum (fun h _ => f_pow_le ε _ h)
  rw [← Finset.sum_mul] at h1
  have hg : (∑ h ∈ range (L B), (2 * z₁) ^ h) * (1 - 2 * z₁) = 1 - (2 * z₁) ^ L B := by
    have := geom_sum_mul_neg (2 * z₁) (L B)
    linarith
  have hp : 0 ≤ (2 * z₁) ^ L B := by positivity
  have hs : (∑ h ∈ range (L B), (2 * z₁) ^ h) ≤ 1 / (1 - 2 * z₁) := by
    rw [le_div_iff₀ (by linarith)]; linarith
  have hf := (f_pos ε (L B * i)).le
  calc _ ≤ _ := h1
    _ ≤ 1 / (1 - 2 * z₁) * f ε (L B * i) := mul_le_mul_of_nonneg_right hs hf
    _ = _ := by ring

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma w_lt : 2 * z₁ < 1 / 10 := by have := z₁_small; linarith

/-- Log-concavity of the grouped sequence: `μ_j μ_(j+2) ≤ α μ_(j+1)^2`. -/
lemma μ_logconc (B : ℕ) (ε : ℕ → ℕ) (hε : ∀ i, ε i ≤ B) (j : ℕ) :
    μ B ε j * μ B ε (j + 2) ≤ α * μ B ε (j + 1) ^ 2 := by
  have hff := f_logconc B ε hε (L B * j) (L B)
  rw [show L B * j + L B = L B * (j + 1) by ring,
    show L B * j + 2 * L B = L B * (j + 2) by ring] at hff
  have hf1 := f_pos ε (L B * (j + 1))
  have hf0 := f_pos ε (L B * j)
  have hf2 := f_pos ε (L B * (j + 2))
  have hr := r_pos
  by_cases hB : B ≤ 1
  · have hL : L B = 1 := by unfold L; simp [hB]
    have hμ : ∀ i, μ B ε i = f ε i := by
      intro i; unfold μ; rw [hL]; simp
    simp only [hμ]
    rw [hL] at hff
    simp only [one_mul, one_pow, mul_one] at hff
    have hrB : r ≤ r ^ B := by
      interval_cases B
      · simp; exact r_lt_one.le
      · simp
    have hfj := f_pos ε j
    have hfj2 := f_pos ε (j + 2)
    have h1 : f ε j * f ε (j + 2) * r ≤ q * f ε (j + 1) ^ 2 := by
      have : f ε j * f ε (j + 2) * r ≤ f ε j * f ε (j + 2) * r ^ B := by
        apply mul_le_mul_of_nonneg_left hrB (by positivity)
      exact this.trans (by simpa using hff)
    rw [α_eq, div_mul_eq_mul_div, le_div_iff₀ hr]
    linarith
  · have hB2 : 2 ≤ B := by omega
    have hL : L B = B := by unfold L; simp [hB]
    rw [hL] at hff hf0 hf1 hf2
    rw [show B * B = B ^ 2 from (sq B).symm] at hff
    have hμ0 := μ_le B ε j
    have hμ2 := μ_le B ε (j + 2)
    have hμ1 := μ_ge B ε (j + 1)
    have hw : 0 < 1 - 2 * z₁ := by have := w_lt; linarith
    have hrp : 0 < r ^ (B ^ 2) := by positivity
    have hα : f ε (B * j) * f ε (B * (j + 2)) ≤ α ^ (B * B) * f ε (B * (j + 1)) ^ 2 := by
      have : f ε (B * j) * f ε (B * (j + 2)) ≤ q ^ (B ^ 2) / r ^ (B ^ 2) * f ε (B * (j + 1)) ^ 2 := by
        rw [div_mul_eq_mul_div, le_div_iff₀ hrp]
        linarith [hff]
      rw [α_eq, div_pow, show B * B = B ^ 2 from (sq B).symm]
      exact this
    have hkey : α ^ (B * B) ≤ α * (1 - 2 * z₁) ^ 2 := by
      have h4 : α ^ (B * B) ≤ α ^ 4 :=
        pow_le_pow_of_le_one α_pos.le (by have := α_lt; linarith) (by nlinarith)
      have h3 : α ^ 3 ≤ (1 / 4) ^ 3 := pow_le_pow_left₀ α_pos.le α_lt.le 3
      have hwl : (1 - 2 * z₁) ^ 2 ≥ (9 / 10) ^ 2 := by
        apply pow_le_pow_left₀ (by norm_num); have := w_lt; linarith
      have : α ^ 4 = α * α ^ 3 := by ring
      have hap := α_pos
      nlinarith [mul_le_mul_of_nonneg_left h3 hap.le]
    have hm0 := μ_pos B ε j
    have hm2 := μ_pos B ε (j + 2)
    calc μ B ε j * μ B ε (j + 2)
        ≤ f ε (B * j) / (1 - 2 * z₁) * (f ε (B * (j + 2)) / (1 - 2 * z₁)) :=
          mul_le_mul (by rwa [hL] at hμ0) (by rwa [hL] at hμ2) hm2.le (div_nonneg hf0.le hw.le)
      _ = f ε (B * j) * f ε (B * (j + 2)) / (1 - 2 * z₁) ^ 2 := by field_simp
      _ ≤ α ^ (B * B) * f ε (B * (j + 1)) ^ 2 / (1 - 2 * z₁) ^ 2 :=
          div_le_div_of_nonneg_right hα (by positivity)
      _ ≤ α * (1 - 2 * z₁) ^ 2 * f ε (B * (j + 1)) ^ 2 / (1 - 2 * z₁) ^ 2 := by
          apply div_le_div_of_nonneg_right _ (by positivity)
          exact mul_le_mul_of_nonneg_right hkey (by positivity)
      _ = α * f ε (B * (j + 1)) ^ 2 := by field_simp
      _ ≤ α * μ B ε (j + 1) ^ 2 := by
          apply mul_le_mul_of_nonneg_left _ α_pos.le
          have := μ_ge B ε (j + 1)
          rw [hL] at this
          exact pow_le_pow_left₀ hf1.le this 2

end Collatz.L3969

namespace Collatz.L3969

open Finset

/-- The `t`-th point `2πt/M` of the discrete circle. -/
noncomputable def θ (M t : ℕ) : ℝ := 2 * Real.pi * t / M

lemma sum_cos_root (M : ℕ) (hM : 0 < M) (e : ℤ) :
    ∑ t ∈ range M, Real.cos (e * θ M t) = if (M : ℤ) ∣ e then (M : ℝ) else 0 := by
  have hM' : (M : ℂ) ≠ 0 := by exact_mod_cast hM.ne'
  set ζ : ℂ := Complex.exp (2 * Real.pi * Complex.I * e / M) with hζ
  have hterm : ∀ t : ℕ, Complex.exp (((e * θ M t : ℝ) : ℂ) * Complex.I) = ζ ^ t := by
    intro t
    rw [hζ, ← Complex.exp_nat_mul]
    congr 1
    unfold θ
    push_cast
    field_simp
  have hre : ∑ t ∈ range M, Real.cos (e * θ M t) = (∑ t ∈ range M, ζ ^ t).re := by
    rw [Complex.re_sum]
    refine Finset.sum_congr rfl (fun t _ => ?_)
    rw [← hterm t, Complex.exp_ofReal_mul_I_re]
  rw [hre]
  split_ifs with hdvd
  · obtain ⟨c, rfl⟩ := hdvd
    have : ζ = 1 := by
      rw [hζ, Complex.exp_eq_one_iff]
      refine ⟨c, ?_⟩
      push_cast
      field_simp
    simp [this]
  · have hne : ζ ≠ 1 := by
      intro h
      rw [hζ, Complex.exp_eq_one_iff] at h
      obtain ⟨c, hc⟩ := h
      apply hdvd
      refine ⟨c, ?_⟩
      have : (e : ℂ) = (M : ℂ) * c := by
        field_simp at hc
        exact hc
      exact_mod_cast this
    have hM1 : ζ ^ M = 1 := by
      rw [hζ, ← Complex.exp_nat_mul, Complex.exp_eq_one_iff]
      refine ⟨e, ?_⟩
      field_simp
    rw [geom_sum_eq hne, hM1]
    simp

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma avg_cos_cos (N M : ℕ) (hM : 2 * N ≤ M) (hN : 0 < N) (s d : ℤ) (hs : |s| ≤ N) (hd : |d| < N) :
    ∑ t ∈ range M, Real.cos (s * θ M t) * Real.cos (d * θ M t) =
      M * ((if s = d then (1 / 2 : ℝ) else 0) + (if s = -d then (1 / 2 : ℝ) else 0)) := by
  have hM0 : 0 < M := by omega
  have key : ∀ t : ℕ, Real.cos (s * θ M t) * Real.cos (d * θ M t) =
      (Real.cos (((s - d : ℤ) : ℝ) * θ M t) + Real.cos (((s + d : ℤ) : ℝ) * θ M t)) / 2 := by
    intro t
    push_cast
    rw [sub_mul, add_mul, Real.cos_sub, Real.cos_add]
    ring
  simp only [key]
  rw [← Finset.sum_div, Finset.sum_add_distrib, sum_cos_root M hM0, sum_cos_root M hM0]
  have h1 : ((M : ℤ) ∣ s - d) ↔ s = d := by
    constructor
    · intro h
      have := Int.eq_zero_of_abs_lt_dvd h (by
        rw [abs_le] at hs; rw [abs_lt] at hd ⊢; constructor <;> omega)
      omega
    · intro h; rw [h]; simp
  have h2 : ((M : ℤ) ∣ s + d) ↔ s = -d := by
    constructor
    · intro h
      have := Int.eq_zero_of_abs_lt_dvd h (by
        rw [abs_le] at hs; rw [abs_lt] at hd ⊢; constructor <;> omega)
      omega
    · intro h; rw [h]; simp
  simp only [h1, h2]
  split_ifs <;> ring

/-- The quadratic form `∑ z_i A_(i-j) z_j`. -/
noncomputable def Qf (N : ℕ) (A : ℤ → ℝ) (z : ℕ → ℝ) : ℝ :=
  ∑ i ∈ range N, ∑ j ∈ range N, z i * A ((i : ℤ) - j) * z j

/-- The truncated symbol. -/
noncomputable def Psym (N M : ℕ) (A : ℤ → ℝ) (t : ℕ) : ℝ :=
  ∑ s ∈ Finset.Icc (-(N : ℤ)) N, A s * Real.cos (s * θ M t)

/-- Power spectrum of `z` at the `t`-th point. -/
noncomputable def Wsp (N M : ℕ) (z : ℕ → ℝ) (t : ℕ) : ℝ :=
  (∑ j ∈ range N, z j * Real.cos (j * θ M t)) ^ 2 + (∑ j ∈ range N, z j * Real.sin (j * θ M t)) ^ 2

lemma Wsp_eq (N M : ℕ) (z : ℕ → ℝ) (t : ℕ) :
    Wsp N M z t = ∑ i ∈ range N, ∑ j ∈ range N, z i * z j * Real.cos (((i : ℤ) - j : ℤ) * θ M t) := by
  unfold Wsp
  rw [sq, sq, Finset.sum_mul_sum, Finset.sum_mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  push_cast
  rw [sub_mul, Real.cos_sub]
  ring

lemma Qf_eq (N M : ℕ) (hM : 2 * N ≤ M) (hN : 0 < N) (A : ℤ → ℝ) (z : ℕ → ℝ) :
    Qf N A z = (1 / M : ℝ) * ∑ t ∈ range M, Psym N M A t * Wsp N M z t := by
  have hM0 : (0 : ℝ) < M := by exact_mod_cast (show 0 < M by omega)
  -- expand the right side
  have h : ∑ t ∈ range M, Psym N M A t * Wsp N M z t =
      ∑ i ∈ range N, ∑ j ∈ range N, z i * z j *
        ∑ s ∈ Finset.Icc (-(N : ℤ)) N, A s *
          ∑ t ∈ range M, Real.cos (s * θ M t) * Real.cos (((i : ℤ) - j : ℤ) * θ M t) := by
    simp only [Psym, Wsp_eq]
    simp only [Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun s _ => ?_)
    refine Finset.sum_congr rfl (fun t _ => ?_)
    ring
  have hinner : ∀ i ∈ range N, ∀ j ∈ range N,
      ∑ s ∈ Finset.Icc (-(N : ℤ)) N, A s *
          ∑ t ∈ range M, Real.cos (s * θ M t) * Real.cos (((i : ℤ) - j : ℤ) * θ M t) =
        M * ((A ((i : ℤ) - j) + A (-((i : ℤ) - j))) / 2) := by
    intro i hi j hj
    have hi' := Finset.mem_range.mp hi
    have hj' := Finset.mem_range.mp hj
    have hd : |((i : ℤ) - j)| < N := by
      rw [abs_lt]; constructor <;> omega
    have hmem1 : ((i : ℤ) - j) ∈ Finset.Icc (-(N : ℤ)) N := by
      rw [Finset.mem_Icc]; constructor <;> omega
    have hmem2 : -((i : ℤ) - j) ∈ Finset.Icc (-(N : ℤ)) N := by
      rw [Finset.mem_Icc]; constructor <;> omega
    have : ∀ s ∈ Finset.Icc (-(N : ℤ)) N, A s *
          ∑ t ∈ range M, Real.cos (s * θ M t) * Real.cos (((i : ℤ) - j : ℤ) * θ M t) =
        M * ((if s = (i : ℤ) - j then A s / 2 else 0) +
          (if s = -((i : ℤ) - j) then A s / 2 else 0)) := by
      intro s hs
      have hs' : |s| ≤ N := by
        rw [Finset.mem_Icc] at hs; rw [abs_le]; exact hs
      rw [avg_cos_cos N M hM hN s _ hs' hd]
      split_ifs <;> ring
    rw [Finset.sum_congr rfl this, ← Finset.mul_sum, Finset.sum_add_distrib,
      Finset.sum_ite_eq' _ _ _, Finset.sum_ite_eq' _ _ _]
    simp only [hmem1, hmem2, ite_true]
    ring
  rw [h]
  have h2 : ∑ i ∈ range N, ∑ j ∈ range N, z i * z j *
        ∑ s ∈ Finset.Icc (-(N : ℤ)) N, A s *
          ∑ t ∈ range M, Real.cos (s * θ M t) * Real.cos (((i : ℤ) - j : ℤ) * θ M t) =
      ∑ i ∈ range N, ∑ j ∈ range N, (M / 2 * (z i * A ((i : ℤ) - j) * z j) +
        M / 2 * (z j * A ((j : ℤ) - i) * z i)) := by
    refine Finset.sum_congr rfl (fun i hi => Finset.sum_congr rfl (fun j hj => ?_))
    rw [hinner i hi j hj, show -((i : ℤ) - j) = (j : ℤ) - i by ring]
    ring
  rw [h2]
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum]
  have hsym : ∑ i ∈ range N, ∑ j ∈ range N, z j * A ((j : ℤ) - i) * z i = Qf N A z := by
    unfold Qf
    rw [Finset.sum_comm]
  rw [hsym]
  unfold Qf
  field_simp
  ring

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma Icc_split (N : ℕ) (hN : 2 ≤ N) (g : ℤ → ℝ) :
    ∑ s ∈ Finset.Icc (-(N : ℤ)) N, g s =
      g 0 + (g 1 + g (-1)) + (g 2 + g (-2)) +
        ∑ s ∈ (Finset.Icc (-(N : ℤ)) N).filter (fun s => 3 ≤ |s|), g s := by
  rw [← Finset.sum_filter_add_sum_filter_not (Finset.Icc (-(N : ℤ)) N) (fun s => 3 ≤ |s|)]
  have : (Finset.Icc (-(N : ℤ)) N).filter (fun s => ¬ 3 ≤ |s|) = {-2, -1, 0, 1, 2} := by
    ext s
    simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨_, h⟩
      rw [not_le, abs_lt] at h
      omega
    · intro h
      refine ⟨⟨by omega, by omega⟩, ?_⟩
      rw [not_le, abs_lt]
      omega
  rw [this]
  simp [Finset.sum_insert]
  ring

lemma Psym_ge (N M : ℕ) (hN : 2 ≤ N) (A : ℤ → ℝ) (hA0 : A 0 = 1) (hnn : ∀ s, 0 ≤ A s)
    (S1 S2 T : ℝ) (h1 : A 1 + A (-1) ≤ S1) (h2 : A 2 + A (-2) ≤ S2)
    (h3 : ∑ s ∈ (Finset.Icc (-(N : ℤ)) N).filter (fun s => 3 ≤ |s|), A s ≤ T)
    (hn1 : 1 / 40 ≤ 1 - S1 - T) (hn2 : 1 / 40 ≤ 1 - 3 / 4 * S1 - S2 - T) (t : ℕ) :
    1 / 40 ≤ Psym N M A t := by
  unfold Psym
  rw [Icc_split N hN]
  set x := θ M t
  simp only [Int.cast_zero, zero_mul, Real.cos_zero, mul_one, hA0, Int.cast_one, one_mul,
    Int.cast_neg, neg_mul, Real.cos_neg, Int.cast_ofNat]
  have htail : -T ≤ ∑ s ∈ (Finset.Icc (-(N : ℤ)) N).filter (fun s => 3 ≤ |s|),
      A s * Real.cos (s * x) := by
    have : ∀ s ∈ (Finset.Icc (-(N : ℤ)) N).filter (fun s => 3 ≤ |s|),
        -A s ≤ A s * Real.cos (s * x) := by
      intro s _
      have := Real.neg_one_le_cos (s * x)
      nlinarith [hnn s]
    have := Finset.sum_le_sum this
    rw [Finset.sum_neg_distrib] at this
    linarith
  have hc2 : Real.cos (2 * x) = 2 * Real.cos x ^ 2 - 1 := Real.cos_two_mul x
  have hcx := Real.cos_sq_le_one x
  have hcx1 := Real.neg_one_le_cos x
  have hcx2 := Real.cos_le_one x
  have hc2l := Real.neg_one_le_cos (2 * x)
  have hc2u := Real.cos_le_one (2 * x)
  have a1 := hnn 1; have a2 := hnn (-1); have a3 := hnn 2; have a4 := hnn (-2)
  have ec : (A 1 + A (-1)) * Real.cos x + (A 2 + A (-2)) * Real.cos (2 * x) =
      A 1 * Real.cos x + A (-1) * Real.cos x + (A 2 * Real.cos (2 * x) + A (-2) * Real.cos (2 * x)) := by ring
  by_cases hc : 0 ≤ Real.cos (2 * x)
  · have : 0 ≤ (A 2 + A (-2)) * Real.cos (2 * x) := mul_nonneg (by linarith) hc
    have : -(A 1 + A (-1)) ≤ (A 1 + A (-1)) * Real.cos x := by nlinarith
    nlinarith
  · have hc' : Real.cos (2 * x) < 0 := not_le.mp hc
    have hsq : Real.cos x ^ 2 < 1 / 2 := by linarith
    have hb1 : Real.cos x ≤ 3 / 4 := by nlinarith
    have hb2 : -(3 / 4) ≤ Real.cos x := by nlinarith
    have e1 : -(3 / 4) * (A 1 + A (-1)) ≤ (A 1 + A (-1)) * Real.cos x := by nlinarith
    have e2 : -(A 2 + A (-2)) ≤ (A 2 + A (-2)) * Real.cos (2 * x) := by nlinarith
    have e3 : -(3 / 4) * S1 ≤ -(3 / 4) * (A 1 + A (-1)) := by nlinarith
    nlinarith

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

lemma abs_det_le_of_bound {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) (b : ℝ) (hb : 0 ≤ b)
    (h : ∀ z : Fin N → ℝ, (M *ᵥ z) ⬝ᵥ (M *ᵥ z) ≤ b ^ 2 * (z ⬝ᵥ z)) :
    |M.det| ≤ b ^ N := by
  have hG : (Mᵀ * M).PosSemidef := by
    simpa using Matrix.posSemidef_conjTranspose_mul_self M
  have hH := hG.isHermitian
  have hdet : (M.det) ^ 2 = ∏ i, hH.eigenvalues i := by
    have := hH.det_eq_prod_eigenvalues
    rw [det_mul, det_transpose] at this
    rw [sq]; simpa using this
  have hle : ∀ i, hH.eigenvalues i ≤ b ^ 2 := by
    intro i
    rw [hH.eigenvalues_eq i]
    set v : Fin N → ℝ := ⇑(hH.eigenvectorBasis i)
    have hv : v ⬝ᵥ v = 1 := by
      have := hH.eigenvectorBasis.orthonormal.1 i
      rw [EuclideanSpace.norm_eq] at this
      have h2 : ∑ j, ‖(hH.eigenvectorBasis i) j‖ ^ 2 = 1 := by
        have := congrArg (· ^ 2) this
        simpa [Real.sq_sqrt (Finset.sum_nonneg fun j _ => sq_nonneg _)] using this
      simp only [dotProduct, v]
      rw [← h2]
      refine Finset.sum_congr rfl fun j _ => ?_
      simp [sq]
    have e : v ⬝ᵥ ((Mᵀ * M) *ᵥ v) = (M *ᵥ v) ⬝ᵥ (M *ᵥ v) := by
      rw [← mulVec_mulVec, dotProduct_mulVec, vecMul_transpose]
    simp only [RCLike.re_to_real, star_trivial]
    rw [e]
    have := h v
    rwa [hv, mul_one] at this
  have hnn : ∀ i, 0 ≤ hH.eigenvalues i := fun i => hG.eigenvalues_nonneg i
  have hprod : ∏ i, hH.eigenvalues i ≤ (b ^ 2) ^ N := by
    calc ∏ i, hH.eigenvalues i ≤ ∏ _i : Fin N, b ^ 2 :=
          Finset.prod_le_prod₀ (fun i _ => hnn i) (fun i _ => hle i)
      _ = (b ^ 2) ^ N := by simp
  have : M.det ^ 2 ≤ (b ^ N) ^ 2 := by
    rw [hdet, ← pow_mul, mul_comm, pow_mul]
    exact hprod
  exact abs_le_of_sq_le_sq this (by positivity)

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

lemma dot_self_nonneg' {N : ℕ} (z : Fin N → ℝ) : 0 ≤ z ⬝ᵥ z := by
  unfold dotProduct
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg _

lemma dot_self_eq_zero' {N : ℕ} (z : Fin N → ℝ) (h : z ⬝ᵥ z = 0) : z = 0 := by
  unfold dotProduct at h
  have := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => mul_self_nonneg (z i))).mp h
  funext i
  have := this i (Finset.mem_univ i)
  simpa using this

lemma dot_cs {N : ℕ} (z w : Fin N → ℝ) : (z ⬝ᵥ w) ^ 2 ≤ (z ⬝ᵥ z) * (w ⬝ᵥ w) := by
  unfold dotProduct
  have := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin N)) z w
  simpa [sq] using this

lemma det_ne_zero_of_coercive {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) (c : ℝ) (hc : 0 < c)
    (h : ∀ z : Fin N → ℝ, c * (z ⬝ᵥ z) ≤ z ⬝ᵥ (M *ᵥ z)) : M.det ≠ 0 := by
  intro hd
  obtain ⟨v, hv, hMv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hd
  have := h v
  rw [hMv] at this
  simp only [dotProduct_zero] at this
  have h0 : v ⬝ᵥ v = 0 := le_antisymm (by nlinarith) (dot_self_nonneg' v)
  exact hv (dot_self_eq_zero' v h0)

lemma det_pos_of_coercive {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ)
    (h : ∀ z : Fin N → ℝ, (1 / 40) * (z ⬝ᵥ z) ≤ z ⬝ᵥ (M *ᵥ z)) : 0 < M.det := by
  let F : ℝ → ℝ := fun s => ((1 - s) • (1 : Matrix (Fin N) (Fin N) ℝ) + s • M).det
  have hcont : Continuous F := by
    apply Continuous.matrix_det
    exact (continuous_const.sub continuous_id).smul continuous_const |>.add
      (continuous_id.smul continuous_const)
  have hne : ∀ s ∈ Set.Icc (0 : ℝ) 1, F s ≠ 0 := by
    intro s hs
    apply det_ne_zero_of_coercive _ (1 / 40) (by norm_num)
    intro z
    simp only [add_mulVec, smul_mulVec, one_mulVec, dotProduct_add, dotProduct_smul, smul_eq_mul]
    have := h z
    have h0 := dot_self_nonneg' z
    nlinarith [hs.1, hs.2]
  have h0 : F 0 = 1 := by simp [F]
  have h1 : F 1 = M.det := by simp [F]
  by_contra hneg
  have hle : M.det ≤ 0 := not_lt.mp hneg
  have hz : (0 : ℝ) ∈ Set.Icc (F 1) (F 0) := by
    rw [h0, h1]; exact ⟨hle, by norm_num⟩
  obtain ⟨s, hs, hs0⟩ := intermediate_value_Icc' (zero_le_one' ℝ) hcont.continuousOn hz
  exact hne s hs hs0

lemma det_bounds_of_coercive {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ)
    (hco : ∀ z : Fin N → ℝ, (1 / 40) * (z ⬝ᵥ z) ≤ z ⬝ᵥ (M *ᵥ z))
    (hbd : ∀ z : Fin N → ℝ, (M *ᵥ z) ⬝ᵥ (M *ᵥ z) ≤ 3 ^ 2 * (z ⬝ᵥ z)) :
    (1 / 40 : ℝ) ^ N ≤ M.det ∧ M.det ≤ 3 ^ N := by
  have hpos := det_pos_of_coercive M hco
  have hne := det_ne_zero_of_coercive M (1 / 40) (by norm_num) hco
  refine ⟨?_, ?_⟩
  · have hinv : ∀ w : Fin N → ℝ, (M⁻¹ *ᵥ w) ⬝ᵥ (M⁻¹ *ᵥ w) ≤ 40 ^ 2 * (w ⬝ᵥ w) := by
      intro w
      set z := M⁻¹ *ᵥ w with hz
      have hMz : M *ᵥ z = w := by
        rw [hz, mulVec_mulVec, Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hne), one_mulVec]
      have h1 := hco z
      rw [hMz] at h1
      have h2 := dot_cs z w
      have ha := dot_self_nonneg' z
      have hc := dot_self_nonneg' w
      by_cases ha0 : z ⬝ᵥ z = 0
      · rw [ha0]; positivity
      · have hapos : 0 < z ⬝ᵥ z := lt_of_le_of_ne ha (Ne.symm ha0)
        have hd : 0 < z ⬝ᵥ w := by nlinarith
        have : (1 / 40 * (z ⬝ᵥ z)) ^ 2 ≤ (z ⬝ᵥ w) ^ 2 := by
          apply pow_le_pow_left₀ (by positivity) h1
        nlinarith
    have := abs_det_le_of_bound M⁻¹ 40 (by norm_num) hinv
    rw [Matrix.det_nonsing_inv, Ring.inverse_eq_inv, abs_inv, abs_of_pos hpos] at this
    have hp : (0 : ℝ) < 40 ^ N := by positivity
    rw [inv_le_comm₀ hpos hp] at this
    rw [one_div, inv_pow]
    exact this
  · have := abs_det_le_of_bound M 3 (by norm_num) hbd
    exact (le_abs_self _).trans this

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

/-- The Toeplitz matrix `(A_(i-j))`. -/
def toepM (N : ℕ) (A : ℤ → ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  Matrix.of fun i j => A ((i : ℕ) - (j : ℕ) : ℤ)

/-- Extension of a vector on `Fin N` by zero to `ℕ`. -/
def zext {N : ℕ} (z : Fin N → ℝ) : ℕ → ℝ := fun i => if h : i < N then z ⟨i, h⟩ else 0

lemma Qf_zext {N : ℕ} (A : ℤ → ℝ) (z : Fin N → ℝ) :
    Qf N A (zext z) = z ⬝ᵥ (toepM N A *ᵥ z) := by
  unfold Qf dotProduct mulVec toepM
  rw [← Fin.sum_univ_eq_sum_range (fun i => ∑ j ∈ range N, zext z i * A ((i : ℤ) - j) * zext z j) N]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [← Fin.sum_univ_eq_sum_range (fun j => zext z i * A ((i : ℤ) - j) * zext z j) N]
  simp only [dotProduct, Matrix.of_apply, zext, Finset.mul_sum, Fin.is_lt, dif_pos]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  simp [mul_comm, mul_left_comm]

lemma dot_zext {N : ℕ} (z : Fin N → ℝ) : ∑ i ∈ range N, zext z i ^ 2 = z ⬝ᵥ z := by
  rw [← Fin.sum_univ_eq_sum_range (fun i => zext z i ^ 2) N]
  simp [dotProduct, zext, sq]

lemma coercive_toep (N : ℕ) (hN : 2 ≤ N) (A : ℤ → ℝ) (hA0 : A 0 = 1) (hnn : ∀ s, 0 ≤ A s)
    (S1 S2 T : ℝ) (h1 : A 1 + A (-1) ≤ S1) (h2 : A 2 + A (-2) ≤ S2)
    (h3 : ∑ s ∈ (Finset.Icc (-(N : ℤ)) N).filter (fun s => 3 ≤ |s|), A s ≤ T)
    (hn1 : 1 / 40 ≤ 1 - S1 - T) (hn2 : 1 / 40 ≤ 1 - 3 / 4 * S1 - S2 - T) (z : Fin N → ℝ) :
    (1 / 40) * (z ⬝ᵥ z) ≤ z ⬝ᵥ (toepM N A *ᵥ z) := by
  have hM : 2 * N ≤ 2 * N := le_refl _
  have hN0 : 0 < N := by omega
  rw [← Qf_zext, Qf_eq N (2 * N) hM hN0]
  have hM0 : (0 : ℝ) < ((2 * N : ℕ) : ℝ) := by exact_mod_cast (by omega : 0 < 2 * N)
  -- the same identity for the constant symbol 1 gives the power spectrum average
  have hδ : (z ⬝ᵥ z) = (1 / ((2 * N : ℕ) : ℝ)) *
      ∑ t ∈ range (2 * N), Wsp N (2 * N) (zext z) t := by
    have := Qf_eq N (2 * N) hM hN0 (fun s => if s = 0 then 1 else 0) (zext z)
    have hP : ∀ t, Psym N (2 * N) (fun s => if s = 0 then (1 : ℝ) else 0) t = 1 := by
      intro t
      unfold Psym
      rw [Finset.sum_eq_single_of_mem (0 : ℤ) (by simp)]
      · simp
      · intro s _ hs; simp [hs]
    have hQ : Qf N (fun s => if s = 0 then (1 : ℝ) else 0) (zext z) = z ⬝ᵥ z := by
      rw [Qf_zext]
      have : toepM N (fun s => if s = 0 then (1 : ℝ) else 0) = 1 := by
        ext i j
        simp only [toepM, Matrix.of_apply, Matrix.one_apply]
        by_cases hij : i = j
        · simp [hij]
        · have : ((i : ℕ) : ℤ) - (j : ℕ) ≠ 0 := by
            intro h; apply hij; ext; omega
          simp [hij, this]
      rw [this]; simp
    rw [hQ] at this
    simpa [hP] using this
  have hW : ∀ t, 0 ≤ Wsp N (2 * N) (zext z) t := fun t => by unfold Wsp; positivity
  have hP := Psym_ge N (2 * N) hN A hA0 hnn S1 S2 T h1 h2 h3 hn1 hn2
  calc 1 / 40 * (z ⬝ᵥ z) = (1 / ((2 * N : ℕ) : ℝ)) *
        ∑ t ∈ range (2 * N), (1 / 40) * Wsp N (2 * N) (zext z) t := by
        rw [hδ, ← Finset.mul_sum]; ring
    _ ≤ (1 / ((2 * N : ℕ) : ℝ)) *
        ∑ t ∈ range (2 * N), Psym N (2 * N) A t * Wsp N (2 * N) (zext z) t := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        exact Finset.sum_le_sum fun t _ => mul_le_mul_of_nonneg_right (hP t) (hW t)

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

lemma row_sum_le (N : ℕ) (A : ℤ → ℝ) (hnn : ∀ s, 0 ≤ A s) (i : Fin N) :
    ∑ j : Fin N, A ((i : ℕ) - (j : ℕ) : ℤ) ≤ ∑ s ∈ Finset.Icc (-(N : ℤ)) N, A s := by
  have hinj : Function.Injective (fun j : Fin N => (((i : ℕ) : ℤ) - (j : ℕ))) := by
    intro j j' h; simp only at h; ext; omega
  rw [← Finset.sum_image (f := A) (s := Finset.univ) (g := fun j : Fin N => (((i : ℕ) : ℤ) - (j : ℕ)))
    (fun a _ b _ h => hinj h)]
  apply Finset.sum_le_sum_of_subset_of_nonneg
  · intro s hs
    simp only [Finset.mem_image, Finset.mem_univ, true_and] at hs
    obtain ⟨j, rfl⟩ := hs
    rw [Finset.mem_Icc]
    have := i.2; have := j.2
    constructor <;> omega
  · intro s _ _; exact hnn s

lemma col_sum_le (N : ℕ) (A : ℤ → ℝ) (hnn : ∀ s, 0 ≤ A s) (j : Fin N) :
    ∑ i : Fin N, A ((i : ℕ) - (j : ℕ) : ℤ) ≤ ∑ s ∈ Finset.Icc (-(N : ℤ)) N, A s := by
  have hinj : Function.Injective (fun i : Fin N => (((i : ℕ) : ℤ) - (j : ℕ))) := by
    intro j j' h; simp only at h; ext; omega
  rw [← Finset.sum_image (f := A) (s := Finset.univ) (g := fun i : Fin N => (((i : ℕ) : ℤ) - (j : ℕ)))
    (fun a _ b _ h => hinj h)]
  apply Finset.sum_le_sum_of_subset_of_nonneg
  · intro s hs
    simp only [Finset.mem_image, Finset.mem_univ, true_and] at hs
    obtain ⟨i, rfl⟩ := hs
    rw [Finset.mem_Icc]
    have := i.2; have := j.2
    constructor <;> omega
  · intro s _ _; exact hnn s

lemma bounded_toep (N : ℕ) (A : ℤ → ℝ) (hnn : ∀ s, 0 ≤ A s) (S : ℝ)
    (hS : ∑ s ∈ Finset.Icc (-(N : ℤ)) N, A s ≤ S) (z : Fin N → ℝ) :
    (toepM N A *ᵥ z) ⬝ᵥ (toepM N A *ᵥ z) ≤ S ^ 2 * (z ⬝ᵥ z) := by
  have hS0 : 0 ≤ S := le_trans (Finset.sum_nonneg fun s _ => hnn s) hS
  have hrow : ∀ i : Fin N, ((toepM N A *ᵥ z) i) ^ 2 ≤
      S * ∑ j : Fin N, A ((i : ℕ) - (j : ℕ) : ℤ) * z j ^ 2 := by
    intro i
    have hcs := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin N))
      (fun j => Real.sqrt (A ((i : ℕ) - (j : ℕ) : ℤ)))
      (fun j => Real.sqrt (A ((i : ℕ) - (j : ℕ) : ℤ)) * z j)
    have e1 : ∀ j : Fin N, Real.sqrt (A ((i : ℕ) - (j : ℕ) : ℤ)) *
        (Real.sqrt (A ((i : ℕ) - (j : ℕ) : ℤ)) * z j) = A ((i : ℕ) - (j : ℕ) : ℤ) * z j := by
      intro j
      rw [← mul_assoc, Real.mul_self_sqrt (hnn _)]
    have e2 : ∀ j : Fin N, Real.sqrt (A ((i : ℕ) - (j : ℕ) : ℤ)) ^ 2 = A ((i : ℕ) - (j : ℕ) : ℤ) := by
      intro j; rw [Real.sq_sqrt (hnn _)]
    have e3 : ∀ j : Fin N, (Real.sqrt (A ((i : ℕ) - (j : ℕ) : ℤ)) * z j) ^ 2 =
        A ((i : ℕ) - (j : ℕ) : ℤ) * z j ^ 2 := by
      intro j; rw [mul_pow, e2]
    simp only [e1, e2, e3] at hcs
    have : (toepM N A *ᵥ z) i = ∑ j : Fin N, A ((i : ℕ) - (j : ℕ) : ℤ) * z j := by
      simp [mulVec, dotProduct, toepM]
    rw [this]
    calc _ ≤ _ := hcs
      _ ≤ S * _ := mul_le_mul_of_nonneg_right ((row_sum_le N A hnn i).trans hS)
          (Finset.sum_nonneg fun j _ => mul_nonneg (hnn _) (sq_nonneg _))
  calc (toepM N A *ᵥ z) ⬝ᵥ (toepM N A *ᵥ z) = ∑ i, ((toepM N A *ᵥ z) i) ^ 2 := by
        simp [dotProduct, sq]
    _ ≤ ∑ i : Fin N, S * ∑ j : Fin N, A ((i : ℕ) - (j : ℕ) : ℤ) * z j ^ 2 :=
        Finset.sum_le_sum fun i _ => hrow i
    _ = S * ∑ j : Fin N, (∑ i : Fin N, A ((i : ℕ) - (j : ℕ) : ℤ)) * z j ^ 2 := by
        rw [← Finset.mul_sum, Finset.sum_comm]
        simp only [Finset.sum_mul]
    _ ≤ S * ∑ j : Fin N, S * z j ^ 2 := by
        apply mul_le_mul_of_nonneg_left _ hS0
        exact Finset.sum_le_sum fun j _ =>
          mul_le_mul_of_nonneg_right ((col_sum_le N A hnn j).trans hS) (sq_nonneg _)
    _ = S ^ 2 * (z ⬝ᵥ z) := by
        rw [← Finset.mul_sum]; simp [dotProduct, sq]; ring

lemma toep_det_bounds (N : ℕ) (hN : 2 ≤ N) (A : ℤ → ℝ) (hA0 : A 0 = 1) (hnn : ∀ s, 0 ≤ A s)
    (S1 S2 T : ℝ) (h1 : A 1 + A (-1) ≤ S1) (h2 : A 2 + A (-2) ≤ S2)
    (h3 : ∑ s ∈ (Finset.Icc (-(N : ℤ)) N).filter (fun s => 3 ≤ |s|), A s ≤ T)
    (hn1 : 1 / 40 ≤ 1 - S1 - T) (hn2 : 1 / 40 ≤ 1 - 3 / 4 * S1 - S2 - T)
    (hn3 : 1 + S1 + S2 + T ≤ 3) :
    (1 / 40 : ℝ) ^ N ≤ (toepM N A).det ∧ (toepM N A).det ≤ 3 ^ N := by
  apply det_bounds_of_coercive
  · exact coercive_toep N hN A hA0 hnn S1 S2 T h1 h2 h3 hn1 hn2
  · apply bounded_toep N A hnn 3
    rw [Icc_split N hN, hA0]
    linarith

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Normalized

variable (ν : ℕ → ℝ) (k : ℕ)

/-- Ratio `t_i = ν_(i+1)/ν_i`. -/
noncomputable def tr (i : ℕ) : ℝ := ν (i + 1) / ν i

/-- The centering parameter `ℓ = ν_k / (2 ν_(k-1))`. -/
noncomputable def ell : ℝ := ν k / (2 * ν (k - 1))

/-- `A_h = ν_(k+h)/(ν_k ℓ^h)`. -/
noncomputable def Ap (h : ℕ) : ℝ := ν (k + h) / (ν k * ell ν k ^ h)

/-- `A_(-h) = ν_(k-h) ℓ^h / ν_k` (zero if `h > k`). -/
noncomputable def Am (h : ℕ) : ℝ := if h ≤ k then ν (k - h) * ell ν k ^ h / ν k else 0

/-- The normalized symbol coefficients `A_s`, `s ∈ ℤ`. -/
noncomputable def Asym (s : ℤ) : ℝ := if 0 ≤ s then Ap ν k s.toNat else Am ν k (-s).toNat

variable {ν k}

lemma tr_succ_le (α : ℝ) (hpos : ∀ i, 0 < ν i) (hlc : ∀ i, ν i * ν (i + 2) ≤ α * ν (i + 1) ^ 2)
    (i : ℕ) : tr ν (i + 1) ≤ α * tr ν i := by
  unfold tr
  have h1 := hpos i; have h2 := hpos (i + 1); have h3 := hpos (i + 2)
  have := hlc i
  rw [div_le_iff₀ h2, show α * (ν (i + 1) / ν i) * ν (i + 1) = α * ν (i + 1) ^ 2 / ν i by ring,
    le_div_iff₀ h1]
  nlinarith

lemma tr_pow_le (α : ℝ) (hα : 0 ≤ α) (hpos : ∀ i, 0 < ν i)
    (hlc : ∀ i, ν i * ν (i + 2) ≤ α * ν (i + 1) ^ 2) (i j : ℕ) :
    tr ν (i + j) ≤ α ^ j * tr ν i := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [← add_assoc]
    calc tr ν (i + j + 1) ≤ α * tr ν (i + j) := tr_succ_le α hpos hlc _
      _ ≤ α * (α ^ j * tr ν i) := mul_le_mul_of_nonneg_left ih hα
      _ = α ^ (j + 1) * tr ν i := by ring

lemma tr_pos (hpos : ∀ i, 0 < ν i) (i : ℕ) : 0 < tr ν i := by
  unfold tr; exact div_pos (hpos _) (hpos _)

lemma ell_eq (hk : 1 ≤ k) : ell ν k = tr ν (k - 1) / 2 := by
  unfold ell tr
  rw [show k - 1 + 1 = k by omega]
  ring

lemma ell_pos (hpos : ∀ i, 0 < ν i) : 0 < ell ν k := by
  unfold ell; have := hpos k; have := hpos (k - 1); positivity

lemma Ap_zero (hpos : ∀ i, 0 < ν i) : Ap ν k 0 = 1 := by
  unfold Ap; have := hpos k; field_simp; simp

lemma Ap_nonneg (hpos : ∀ i, 0 < ν i) (h : ℕ) : 0 ≤ Ap ν k h := by
  unfold Ap
  have := hpos (k + h); have := hpos k; have := ell_pos (k := k) hpos
  positivity

lemma Am_nonneg (hpos : ∀ i, 0 < ν i) (h : ℕ) : 0 ≤ Am ν k h := by
  unfold Am
  split_ifs
  · have := hpos (k - h); have := hpos k; have := ell_pos (k := k) hpos
    positivity
  · exact le_rfl

lemma Ap_succ (hpos : ∀ i, 0 < ν i) (h : ℕ) :
    Ap ν k (h + 1) = Ap ν k h * (tr ν (k + h) / ell ν k) := by
  unfold Ap tr
  have := hpos (k + h); have := hpos k; have := ell_pos (k := k) hpos
  rw [show k + (h + 1) = k + h + 1 by ring]
  field_simp
  ring

lemma Am_succ (hpos : ∀ i, 0 < ν i) (h : ℕ) (hh : h + 1 ≤ k) :
    Am ν k (h + 1) = Am ν k h * (ell ν k / tr ν (k - h - 1)) := by
  unfold Am tr
  rw [if_pos hh, if_pos (by omega)]
  have h1 := hpos (k - h - 1); have h2 := hpos (k - h); have h3 := hpos k
  have h4 := ell_pos (k := k) hpos
  rw [show k - h - 1 + 1 = k - h by omega, show k - (h + 1) = k - h - 1 by omega]
  field_simp
  ring

end Normalized

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

variable {ν : ℕ → ℝ} {k : ℕ}

lemma Ap_ratio_le (α : ℝ) (hα : 0 ≤ α) (hpos : ∀ i, 0 < ν i)
    (hlc : ∀ i, ν i * ν (i + 2) ≤ α * ν (i + 1) ^ 2) (hk : 1 ≤ k) (h : ℕ) :
    tr ν (k + h) / ell ν k ≤ 2 * α ^ (h + 1) := by
  have hl := ell_pos (k := k) hpos
  rw [div_le_iff₀ hl, ell_eq hk]
  have := tr_pow_le α hα hpos hlc (k - 1) (h + 1)
  rw [show k - 1 + (h + 1) = k + h by omega] at this
  nlinarith

lemma Ap_le (α : ℝ) (hα : 0 ≤ α) (hpos : ∀ i, 0 < ν i)
    (hlc : ∀ i, ν i * ν (i + 2) ≤ α * ν (i + 1) ^ 2) (hk : 1 ≤ k) (h : ℕ) :
    Ap ν k h ≤ 2 ^ h * α ^ ((h + 1).choose 2) := by
  induction h with
  | zero => simp [Ap_zero hpos]
  | succ h ih =>
    rw [Ap_succ hpos]
    have hr := Ap_ratio_le α hα hpos hlc hk h
    have hn := Ap_nonneg (k := k) hpos h
    have e : (h + 1 + 1).choose 2 = (h + 1).choose 2 + (h + 1) := by
      rw [Nat.choose_succ_succ, Nat.choose_one_right]; ring
    calc Ap ν k h * (tr ν (k + h) / ell ν k) ≤ (2 ^ h * α ^ ((h + 1).choose 2)) * (2 * α ^ (h + 1)) :=
          mul_le_mul ih hr (by have := tr_pos hpos (k + h); have := ell_pos (k := k) hpos; positivity)
            (by positivity)
      _ = 2 ^ (h + 1) * α ^ ((h + 1 + 1).choose 2) := by rw [e, pow_add α]; ring

lemma Am_ratio_le (α : ℝ) (hα : 0 ≤ α) (hpos : ∀ i, 0 < ν i)
    (hlc : ∀ i, ν i * ν (i + 2) ≤ α * ν (i + 1) ^ 2) (hk : 1 ≤ k) (h : ℕ) (hh : h + 1 ≤ k) :
    ell ν k / tr ν (k - h - 1) ≤ α ^ h / 2 := by
  have ht := tr_pos hpos (k - h - 1)
  rw [div_le_iff₀ ht, ell_eq hk]
  have := tr_pow_le α hα hpos hlc (k - h - 1) h
  rw [show k - h - 1 + h = k - 1 by omega] at this
  nlinarith

lemma Am_le (α : ℝ) (hα : 0 ≤ α) (hpos : ∀ i, 0 < ν i)
    (hlc : ∀ i, ν i * ν (i + 2) ≤ α * ν (i + 1) ^ 2) (hk : 1 ≤ k) (h : ℕ) :
    Am ν k h ≤ (1 / 2) ^ h * α ^ (h.choose 2) := by
  induction h with
  | zero => simp [Am, div_self (hpos k).ne']
  | succ h ih =>
    by_cases hh : h + 1 ≤ k
    · rw [Am_succ hpos h hh]
      have hr := Am_ratio_le α hα hpos hlc hk h hh
      have hn := Am_nonneg (k := k) hpos h
      have e : (h + 1).choose 2 = h.choose 2 + h := by
        rw [Nat.choose_succ_succ, Nat.choose_one_right]; ring
      calc Am ν k h * (ell ν k / tr ν (k - h - 1)) ≤ ((1 / 2) ^ h * α ^ h.choose 2) * (α ^ h / 2) :=
            mul_le_mul ih hr (by have := tr_pos hpos (k - h - 1); have := ell_pos (k := k) hpos; positivity)
              (by positivity)
        _ = (1 / 2) ^ (h + 1) * α ^ ((h + 1).choose 2) := by rw [e, pow_add α]; ring
    · unfold Am; rw [if_neg hh]; positivity

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

lemma tail_split (N : ℕ) (g : ℤ → ℝ) :
    ∑ s ∈ (Finset.Icc (-(N : ℤ)) N).filter (fun s => 3 ≤ |s|), g s =
      ∑ h ∈ Finset.Ico 3 (N + 1), (g h + g (-(h : ℤ))) := by
  have hset : (Finset.Icc (-(N : ℤ)) N).filter (fun s => 3 ≤ |s|) =
      (Finset.Ico 3 (N + 1)).image (fun h : ℕ => (h : ℤ)) ∪
        (Finset.Ico 3 (N + 1)).image (fun h : ℕ => -(h : ℤ)) := by
    ext s
    simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_union, Finset.mem_image,
      Finset.mem_Ico]
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩
      rcases le_abs'.mp h3 with h | h
      · right; exact ⟨(-s).toNat, ⟨by omega, by omega⟩, by omega⟩
      · left; exact ⟨s.toNat, ⟨by omega, by omega⟩, by omega⟩
    · rintro (⟨h, ⟨h1, h2⟩, rfl⟩ | ⟨h, ⟨h1, h2⟩, rfl⟩)
      · refine ⟨⟨by omega, by omega⟩, ?_⟩
        rw [abs_of_nonneg (by omega)]; omega
      · refine ⟨⟨by omega, by omega⟩, ?_⟩
        rw [abs_neg, abs_of_nonneg (by omega)]; omega
  rw [hset, Finset.sum_union, Finset.sum_image, Finset.sum_image, ← Finset.sum_add_distrib]
  · intro a _ b _ h; simpa using h
  · intro a _ b _ h; simpa using h
  · rw [Finset.disjoint_left]
    intro s hs hs'
    simp only [Finset.mem_image, Finset.mem_Ico] at hs hs'
    obtain ⟨a, ⟨ha, _⟩, rfl⟩ := hs
    obtain ⟨b, ⟨hb, _⟩, hb'⟩ := hs'
    omega

lemma geom_tail (u : ℕ → ℝ) (ρ : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1) (hnn : ∀ h, 0 ≤ u h)
    (hu : ∀ h, 3 ≤ h → u (h + 1) ≤ ρ * u h) (N : ℕ) :
    ∑ h ∈ Finset.Ico 3 (N + 1), u h ≤ u 3 / (1 - ρ) := by
  have hpow : ∀ m, u (3 + m) ≤ ρ ^ m * u 3 := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      calc u (3 + (m + 1)) = u (3 + m + 1) := by ring_nf
        _ ≤ ρ * u (3 + m) := hu _ (by omega)
        _ ≤ ρ * (ρ ^ m * u 3) := mul_le_mul_of_nonneg_left ih hρ0
        _ = ρ ^ (m + 1) * u 3 := by ring
  rw [Finset.sum_Ico_eq_sum_range]
  calc ∑ m ∈ Finset.range (N + 1 - 3), u (3 + m) ≤ ∑ m ∈ Finset.range (N + 1 - 3), ρ ^ m * u 3 :=
        Finset.sum_le_sum fun m _ => hpow m
    _ = (∑ m ∈ Finset.range (N + 1 - 3), ρ ^ m) * u 3 := by rw [Finset.sum_mul]
    _ ≤ (1 / (1 - ρ)) * u 3 := by
        apply mul_le_mul_of_nonneg_right _ (hnn 3)
        have hg := geom_sum_mul_neg ρ (N + 1 - 3)
        rw [le_div_iff₀ (by linarith)]
        have : 0 ≤ ρ ^ (N + 1 - 3) := by positivity
        linarith
    _ = u 3 / (1 - ρ) := by ring

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

/-- `α` as a real number. -/
noncomputable def αR : ℝ := 512 / 2187

lemma αR_pos : 0 < αR := by unfold αR; norm_num
lemma αR_lt : αR < 1 / 4 := by unfold αR; norm_num

variable {ν : ℕ → ℝ} {k : ℕ}

lemma Asym_zero (hpos : ∀ i, 0 < ν i) : Asym ν k 0 = 1 := by
  simp [Asym, Ap_zero hpos]

lemma Asym_nonneg (hpos : ∀ i, 0 < ν i) (s : ℤ) : 0 ≤ Asym ν k s := by
  unfold Asym
  split_ifs
  · exact Ap_nonneg hpos _
  · exact Am_nonneg hpos _

lemma Asym_pos_nat (h : ℕ) : Asym ν k (h : ℤ) = Ap ν k h := by
  simp [Asym]

lemma Asym_neg_nat (h : ℕ) (hh : 1 ≤ h) : Asym ν k (-(h : ℤ)) = Am ν k h := by
  unfold Asym
  rw [if_neg (by omega)]
  simp

lemma Asym_tail_le (hpos : ∀ i, 0 < ν i) (hlc : ∀ i, ν i * ν (i + 2) ≤ αR * ν (i + 1) ^ 2)
    (hk : 1 ≤ k) (N : ℕ) :
    ∑ s ∈ (Finset.Icc (-(N : ℤ)) N).filter (fun s => 3 ≤ |s|), Asym ν k s ≤
      (αR ^ 3 / 8) / (1 - αR ^ 3 / 2) + (8 * αR ^ 6) / (1 - 2 * αR ^ 4) := by
  have hα0 := αR_pos.le
  have hα1 : αR < 1 := by have := αR_lt; linarith
  have hα4 : αR ^ 4 < 1 / 100 := by
    have : αR ^ 4 ≤ (1 / 4) ^ 4 := pow_le_pow_left₀ hα0 αR_lt.le 4
    linarith [show ((1 : ℝ) / 4) ^ 4 < 1 / 100 by norm_num]
  have hα3 : αR ^ 3 < 1 / 50 := by
    have : αR ^ 3 ≤ (1 / 4) ^ 3 := pow_le_pow_left₀ hα0 αR_lt.le 3
    linarith [show ((1 : ℝ) / 4) ^ 3 < 1 / 50 by norm_num]
  rw [tail_split]
  have e : ∀ h ∈ Finset.Ico 3 (N + 1), Asym ν k (h : ℤ) + Asym ν k (-(h : ℤ)) =
      Ap ν k h + Am ν k h := by
    intro h hh
    rw [Finset.mem_Ico] at hh
    rw [Asym_pos_nat, Asym_neg_nat h (by omega)]
  rw [Finset.sum_congr rfl e, Finset.sum_add_distrib]
  have hP : ∑ h ∈ Finset.Ico 3 (N + 1), Ap ν k h ≤ (8 * αR ^ 6) / (1 - 2 * αR ^ 4) := by
    have hgt := geom_tail (Ap ν k) (2 * αR ^ 4) (by positivity) (by linarith)
      (Ap_nonneg hpos) (by
        intro h hh
        rw [Ap_succ hpos]
        have hr := Ap_ratio_le αR hα0 hpos hlc hk h
        have hn := Ap_nonneg (k := k) hpos h
        have : 2 * αR ^ (h + 1) ≤ 2 * αR ^ 4 :=
          mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hα0 hα1.le (by omega)) (by norm_num)
        calc Ap ν k h * (tr ν (k + h) / ell ν k) ≤ Ap ν k h * (2 * αR ^ 4) :=
              mul_le_mul_of_nonneg_left (hr.trans this) hn
          _ = _ := by ring) N
    have h3 := Ap_le αR hα0 hpos hlc hk 3
    have : (3 + 1).choose 2 = 6 := by decide
    rw [this] at h3
    calc _ ≤ _ := hgt
      _ ≤ (8 * αR ^ 6) / (1 - 2 * αR ^ 4) := by
          apply div_le_div_of_nonneg_right _ (by linarith)
          calc Ap ν k 3 ≤ 2 ^ 3 * αR ^ 6 := h3
            _ = 8 * αR ^ 6 := by norm_num
  have hM : ∑ h ∈ Finset.Ico 3 (N + 1), Am ν k h ≤ (αR ^ 3 / 8) / (1 - αR ^ 3 / 2) := by
    have hgt := geom_tail (Am ν k) (αR ^ 3 / 2) (by positivity) (by linarith)
      (Am_nonneg hpos) (by
        intro h hh
        by_cases hk' : h + 1 ≤ k
        · rw [Am_succ hpos h hk']
          have hr := Am_ratio_le αR hα0 hpos hlc hk h hk'
          have hn := Am_nonneg (k := k) hpos h
          have : αR ^ h / 2 ≤ αR ^ 3 / 2 := by
            have := pow_le_pow_of_le_one hα0 hα1.le hh
            linarith
          calc Am ν k h * (ell ν k / tr ν (k - h - 1)) ≤ Am ν k h * (αR ^ 3 / 2) :=
                mul_le_mul_of_nonneg_left (hr.trans this) hn
            _ = _ := by ring
        · have : Am ν k (h + 1) = 0 := by unfold Am; rw [if_neg hk']
          rw [this]; exact mul_nonneg (by positivity) (Am_nonneg hpos h)) N
    have h3 := Am_le αR hα0 hpos hlc hk 3
    have : (3 : ℕ).choose 2 = 3 := by decide
    rw [this] at h3
    calc _ ≤ _ := hgt
      _ ≤ (αR ^ 3 / 8) / (1 - αR ^ 3 / 2) := by
          apply div_le_div_of_nonneg_right _ (by linarith)
          calc Am ν k 3 ≤ (1 / 2) ^ 3 * αR ^ 3 := h3
            _ = αR ^ 3 / 8 := by norm_num; ring
  linarith

lemma Asym_det_bounds (N : ℕ) (hN : 2 ≤ N) (hpos : ∀ i, 0 < ν i)
    (hlc : ∀ i, ν i * ν (i + 2) ≤ αR * ν (i + 1) ^ 2) (hk : 1 ≤ k) :
    (1 / 40 : ℝ) ^ N ≤ (toepM N (Asym ν k)).det ∧ (toepM N (Asym ν k)).det ≤ 3 ^ N := by
  have hα0 := αR_pos.le
  have hα1 : αR < 1 := by have := αR_lt; linarith
  apply toep_det_bounds N hN (Asym ν k) (Asym_zero hpos) (Asym_nonneg hpos)
    (1 / 2 + 2 * αR) (αR / 4 + 4 * αR ^ 3)
    ((αR ^ 3 / 8) / (1 - αR ^ 3 / 2) + (8 * αR ^ 6) / (1 - 2 * αR ^ 4))
  · have h1 := Ap_le αR hα0 hpos hlc hk 1
    have h2 := Am_le αR hα0 hpos hlc hk 1
    have e1 : (1 + 1).choose 2 = 1 := by decide
    have e2 : (1 : ℕ).choose 2 = 0 := by decide
    rw [e1] at h1; rw [e2] at h2
    have := Asym_pos_nat (ν := ν) (k := k) 1
    have h3 := Asym_neg_nat (ν := ν) (k := k) 1 le_rfl
    simp only [Nat.cast_one] at this h3
    rw [this, h3]
    norm_num at h1 h2 ⊢
    linarith
  · have h1 := Ap_le αR hα0 hpos hlc hk 2
    have h2 := Am_le αR hα0 hpos hlc hk 2
    have e1 : (2 + 1).choose 2 = 3 := by decide
    have e2 : (2 : ℕ).choose 2 = 1 := by decide
    rw [e1] at h1; rw [e2] at h2
    have := Asym_pos_nat (ν := ν) (k := k) 2
    have h3 := Asym_neg_nat (ν := ν) (k := k) 2 (by norm_num)
    simp only [Nat.cast_ofNat] at this h3
    rw [this, h3]
    norm_num at h1 h2 ⊢
    linarith
  · exact Asym_tail_le hpos hlc hk N
  · unfold αR; norm_num
  · unfold αR; norm_num
  · unfold αR; norm_num

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

variable {ν : ℕ → ℝ} {k : ℕ}

lemma entry_eq (hpos : ∀ i, 0 < ν i) (N : ℕ) (hNk : N ≤ k + 1) (i j : ℕ) (hi : i < N) (hj : j < N) :
    ν (k + i - j) = ν k * ell ν k ^ i * Asym ν k ((i : ℤ) - j) * (ell ν k ^ j)⁻¹ := by
  have hl := ell_pos (k := k) hpos
  have hνk := hpos k
  by_cases hij : j ≤ i
  · -- nonnegative offset
    have hs : (0 : ℤ) ≤ (i : ℤ) - j := by omega
    have h1 : ((i : ℤ) - j).toNat = i - j := by omega
    unfold Asym
    rw [if_pos hs, h1]
    unfold Ap
    rw [show k + (i - j) = k + i - j by omega]
    have : ell ν k ^ i = ell ν k ^ (i - j) * ell ν k ^ j := by
      rw [← pow_add]; congr 1; omega
    rw [this]
    field_simp
  · have hs : ¬ (0 : ℤ) ≤ (i : ℤ) - j := by omega
    have h1 : (-((i : ℤ) - j)).toNat = j - i := by omega
    unfold Asym
    rw [if_neg hs, h1]
    unfold Am
    rw [if_pos (by omega), show k - (j - i) = k + i - j by omega]
    have : ell ν k ^ j = ell ν k ^ (j - i) * ell ν k ^ i := by
      rw [← pow_add]; congr 1; omega
    rw [this]
    field_simp

lemma det_scaled (hpos : ∀ i, 0 < ν i) (N : ℕ) (hNk : N ≤ k + 1) :
    (Matrix.of fun i j : Fin N => ν (k + (i : ℕ) - (j : ℕ))).det =
      ν k ^ N * (toepM N (Asym ν k)).det := by
  have hl := ell_pos (k := k) hpos
  have hνk := hpos k
  have hM : (Matrix.of fun i j : Fin N => ν (k + (i : ℕ) - (j : ℕ))) =
      Matrix.of fun i j : Fin N => (ν k * ell ν k ^ (i : ℕ)) *
        ((ell ν k ^ (j : ℕ))⁻¹ * toepM N (Asym ν k) i j) := by
    ext i j
    simp only [Matrix.of_apply, toepM]
    rw [entry_eq hpos N hNk i j i.2 j.2]
    ring
  have h1 := Matrix.det_mul_column (fun i : Fin N => ν k * ell ν k ^ (i : ℕ))
    (Matrix.of fun i j : Fin N => (ell ν k ^ (j : ℕ))⁻¹ * toepM N (Asym ν k) i j)
  have h2 := Matrix.det_mul_row (fun j : Fin N => (ell ν k ^ (j : ℕ))⁻¹) (toepM N (Asym ν k))
  simp only [Matrix.of_apply] at h1 h2
  rw [hM, h1, h2]
  rw [← mul_assoc, ← Finset.prod_mul_distrib]
  have : ∏ i : Fin N, ν k * ell ν k ^ (i : ℕ) * (ell ν k ^ (i : ℕ))⁻¹ = ν k ^ N := by
    have : ∀ i : Fin N, ν k * ell ν k ^ (i : ℕ) * (ell ν k ^ (i : ℕ))⁻¹ = ν k := by
      intro i; field_simp
    rw [Finset.prod_congr rfl (fun i _ => this i)]
    simp
  rw [this]

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

lemma T_one (B : ℕ) (ε : ℕ → ℕ) (k : ℕ) : T B ε 1 k = μ B ε k := by
  simp [T, Matrix.det_unique]

lemma T_cast (B : ℕ) (ε : ℕ → ℕ) (N k : ℕ) :
    ((T B ε N k : ℚ) : ℝ) = (Matrix.of fun i j : Fin N => ((μ B ε (k + (i : ℕ) - (j : ℕ)) : ℚ) : ℝ)).det := by
  unfold T
  rw [show ((Matrix.of fun i j : Fin N => μ B ε (k + (i : ℕ) - (j : ℕ))).det : ℚ) =
      (Rat.castHom ℝ) (Matrix.of fun i j : Fin N => μ B ε (k + (i : ℕ) - (j : ℕ))).det by rfl,
    RingHom.map_det]
  congr 1

lemma T_bounds (B : ℕ) (ε : ℕ → ℕ) (hε : ∀ i, ε i ≤ B) (N k : ℕ) (hN : 1 ≤ N) (hNk : N ≤ k + 1) :
    (1 / 40 : ℚ) ^ N * μ B ε k ^ N ≤ T B ε N k ∧ T B ε N k ≤ 3 ^ N * μ B ε k ^ N := by
  rcases Nat.lt_or_ge N 2 with hN2 | hN2
  · have : N = 1 := by omega
    subst this
    rw [T_one]
    have := μ_pos B ε k
    constructor <;> simp <;> nlinarith
  · set ν : ℕ → ℝ := fun i => ((μ B ε i : ℚ) : ℝ) with hν
    have hpos : ∀ i, 0 < ν i := fun i => by simp only [hν]; exact_mod_cast μ_pos B ε i
    have hα : ((α : ℚ) : ℝ) = αR := by unfold α αR; norm_num
    have hlc : ∀ i, ν i * ν (i + 2) ≤ αR * ν (i + 1) ^ 2 := by
      intro i
      have := μ_logconc B ε hε i
      have h2 : ((μ B ε i * μ B ε (i + 2) : ℚ) : ℝ) ≤ ((α * μ B ε (i + 1) ^ 2 : ℚ) : ℝ) := by
        exact_mod_cast this
      push_cast at h2
      rw [hα] at h2
      exact h2
    have hk : 1 ≤ k := by omega
    have hdet := Asym_det_bounds (ν := ν) (k := k) N hN2 hpos hlc hk
    have hT : ((T B ε N k : ℚ) : ℝ) = ν k ^ N * (toepM N (Asym ν k)).det := by
      rw [T_cast, ← det_scaled hpos N hNk]
    have hνk := hpos k
    have e1 : ((1 / 40 : ℚ) ^ N * μ B ε k ^ N : ℚ) ≤ T B ε N k ↔
        ((1 / 40 : ℝ) ^ N * ν k ^ N) ≤ ((T B ε N k : ℚ) : ℝ) := by
      constructor
      · intro h
        have : (((1 / 40 : ℚ) ^ N * μ B ε k ^ N : ℚ) : ℝ) ≤ ((T B ε N k : ℚ) : ℝ) := by exact_mod_cast h
        push_cast at this
        exact this
      · intro h
        have : (((1 / 40 : ℚ) ^ N * μ B ε k ^ N : ℚ) : ℝ) ≤ ((T B ε N k : ℚ) : ℝ) := by
          push_cast; exact h
        exact_mod_cast this
    have e2 : T B ε N k ≤ 3 ^ N * μ B ε k ^ N ↔ ((T B ε N k : ℚ) : ℝ) ≤ 3 ^ N * ν k ^ N := by
      constructor
      · intro h
        have : ((T B ε N k : ℚ) : ℝ) ≤ ((3 ^ N * μ B ε k ^ N : ℚ) : ℝ) := by exact_mod_cast h
        push_cast at this
        exact this
      · intro h
        have : ((T B ε N k : ℚ) : ℝ) ≤ ((3 ^ N * μ B ε k ^ N : ℚ) : ℝ) := by
          push_cast; exact h
        exact_mod_cast this
    constructor
    · rw [e1, hT]
      have := mul_le_mul_of_nonneg_left hdet.1 (pow_nonneg hνk.le N)
      calc (1 / 40 : ℝ) ^ N * ν k ^ N = ν k ^ N * (1 / 40 : ℝ) ^ N := by ring
        _ ≤ _ := this
    · rw [e2, hT]
      have := mul_le_mul_of_nonneg_left hdet.2 (pow_nonneg hνk.le N)
      calc _ ≤ ν k ^ N * 3 ^ N := this
        _ = _ := by ring

end Collatz.L3969

namespace Collatz.L3969

open Finset

/-- Length of the `i`-th block. -/
lemma block_length (ε : ℕ → ℕ) (i : ℕ) :
    (block ε i).length = (7 + 5 * i + ε i) + 1 + 5 * (5 + i) := by
  simp [block, List.length_flatten, List.map_replicate]
  ring

/-- Start of the `i`-th block. -/
def Pos (ε : ℕ → ℕ) (i : ℕ) : ℕ := (wordPrefix ε i).length

lemma wordPrefix_succ (ε : ℕ → ℕ) (N : ℕ) :
    wordPrefix ε (N + 1) = wordPrefix ε N ++ block ε N := by
  simp [wordPrefix, List.range_succ]

lemma Pos_succ (ε : ℕ → ℕ) (i : ℕ) :
    Pos ε (i + 1) = Pos ε i + ((7 + 5 * i + ε i) + 1 + 5 * (5 + i)) := by
  unfold Pos
  rw [wordPrefix_succ, List.length_append, block_length]

lemma Pos_strictMono (ε : ℕ → ℕ) : StrictMono (Pos ε) := by
  apply strictMono_nat_of_lt_succ
  intro i
  rw [Pos_succ]; omega

lemma Pos_ge (ε : ℕ → ℕ) (i : ℕ) : i ≤ Pos ε i := by
  induction i with
  | zero => simp
  | succ i ih => rw [Pos_succ]; omega

lemma Pos_zero (ε : ℕ → ℕ) : Pos ε 0 = 0 := by simp [Pos, wordPrefix]

lemma getD_wordPrefix_of_lt (ε : ℕ → ℕ) {M N : ℕ} (hMN : M ≤ N) {t : ℕ}
    (ht : t < Pos ε M) : (wordPrefix ε N).getD t false = (wordPrefix ε M).getD t false := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hMN
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [← add_assoc, wordPrefix_succ, List.getD_append]
    · exact ih (by omega)
    · have : Pos ε M ≤ Pos ε (M + d) := (Pos_strictMono ε).monotone (by omega)
      unfold Pos at this ht
      omega

lemma word_in_block (ε : ℕ → ℕ) (i u : ℕ) (hu : u < (7 + 5 * i + ε i) + 1 + 5 * (5 + i)) :
    word ε (Pos ε i + u) = (block ε i).getD u false := by
  unfold word
  have hlen : Pos ε i + u < Pos ε (i + 1) := by rw [Pos_succ]; omega
  have h1 : (wordPrefix ε (Pos ε i + u + 1)).getD (Pos ε i + u) false =
      (wordPrefix ε (i + 1)).getD (Pos ε i + u) false := by
    rcases le_total (i + 1) (Pos ε i + u + 1) with h | h
    · exact getD_wordPrefix_of_lt ε h hlen
    · symm
      apply getD_wordPrefix_of_lt ε h
      have := Pos_ge ε (Pos ε i + u + 1)
      omega
  rw [h1, wordPrefix_succ, List.getD_append_right]
  · simp [Pos]
  · simp [Pos]

lemma block_getD_true (ε : ℕ → ℕ) (i u : ℕ) (hu : u < 7 + 5 * i + ε i) :
    (block ε i).getD u false = true := by
  unfold block
  rw [List.getD_append _ _ _ _ (by simpa using hu)]
  simp [List.getD_replicate, hu]

lemma block_getD_false (ε : ℕ → ℕ) (i : ℕ) :
    (block ε i).getD (7 + 5 * i + ε i) false = false := by
  unfold block
  rw [List.getD_append_right _ _ _ _ (by simp)]
  simp

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma depth_eq (w : ℕ → Bool) (t d : ℕ) (h0 : ∀ e, e < d → w (t + e) = true)
    (h1 : w (t + d) = false) : depth w t = d := by
  classical
  have hex : ∃ d, w (t + d) = false := ⟨d, h1⟩
  unfold depth
  rw [dif_pos hex]
  apply le_antisymm
  · exact Nat.find_min' hex h1
  · by_contra hlt
    push Not at hlt
    have := Nat.find_spec hex
    have h2 := h0 _ hlt
    rw [this] at h2
    exact absurd h2 (by simp)

lemma exists_block (ε : ℕ → ℕ) (t : ℕ) : ∃ i, Pos ε i ≤ t ∧ t < Pos ε (i + 1) := by
  classical
  have hex : ∃ i, t < Pos ε (i + 1) := ⟨t, by have := Pos_ge ε (t + 1); omega⟩
  refine ⟨Nat.find hex, ?_, Nat.find_spec hex⟩
  by_cases h0 : Nat.find hex = 0
  · rw [h0, Pos_zero]; exact Nat.zero_le _
  · have := Nat.find_min hex (show Nat.find hex - 1 < Nat.find hex by omega)
    rw [show Nat.find hex - 1 + 1 = Nat.find hex by omega] at this
    omega

lemma word_run (ε : ℕ → ℕ) (i u : ℕ) (hu : u < 7 + 5 * i + ε i) :
    word ε (Pos ε i + u) = true := by
  rw [word_in_block ε i u (by omega)]
  exact block_getD_true ε i u hu

lemma word_exit (ε : ℕ → ℕ) (i : ℕ) : word ε (Pos ε i + (7 + 5 * i + ε i)) = false := by
  rw [word_in_block ε i _ (by omega)]
  exact block_getD_false ε i

lemma depth_run (ε : ℕ → ℕ) (i u : ℕ) (hu : u ≤ 7 + 5 * i + ε i) :
    depth (word ε) (Pos ε i + u) = 7 + 5 * i + ε i - u := by
  apply depth_eq
  · intro e he
    rw [add_assoc]
    exact word_run ε i (u + e) (by omega)
  · rw [add_assoc, show u + (7 + 5 * i + ε i - u) = 7 + 5 * i + ε i by omega]
    exact word_exit ε i

lemma not_pd_of_small (ε : ℕ → ℕ) (D i t : ℕ) (hi : D + 4 ≤ i) (ht0 : Pos ε i ≤ t)
    (ht1 : t < Pos ε (i + 1)) (hd : depth (word ε) t ≤ D) : ¬ IsPd (word ε) t := by
  intro hpd
  have h := hpd (Pos ε (i + 1)) ht1.le
  unfold score at h
  have hdepth : depth (word ε) (Pos ε (i + 1)) = 7 + 5 * (i + 1) + ε (i + 1) := by
    have := depth_run ε (i + 1) 0 (by omega)
    simpa using this
  rw [hdepth] at h
  have hP := Pos_succ ε i
  by_cases hte : t < Pos ε i + (7 + 5 * i + ε i)
  · obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le ht0
    have hdp := depth_run ε i u (by omega)
    rw [hdp] at hd
    rw [hdp] at h
    push_cast [Nat.cast_sub (show u ≤ 7 + 5 * i + ε i by omega)] at h
    omega
  · push Not at hte
    omega

theorem tendingH1_word (ε : ℕ → ℕ) : TendingH1 (word ε) := by
  intro D
  refine ⟨Pos ε (D + 4), fun t ht hpd => ?_⟩
  by_contra hD
  push Not at hD
  obtain ⟨i, h0, h1⟩ := exists_block ε t
  have : D + 4 ≤ i := by
    by_contra hlt
    push Not at hlt
    have := (Pos_strictMono ε).monotone (show i + 1 ≤ D + 4 by omega)
    omega
  exact not_pd_of_small ε D i t this h0 h1 hD hpd

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma a_mono (B : ℕ) (ε : ℕ → ℕ) {i j : ℕ} (h : i ≤ j) : a B ε i ≤ a B ε j := by
  unfold a
  have h1 : L B * i ≤ L B * j := Nat.mul_le_mul_left _ h
  have h2 := E_mono ε h1
  have h3 : i ^ 2 ≤ j ^ 2 := Nat.pow_le_pow_left h 2
  nlinarith [Nat.zero_le (L B), Nat.mul_le_mul_left (5 * L B ^ 2) h3, Nat.mul_le_mul_left (33 * L B) h]

lemma H_eq (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) :
    (H B ε n : ℤ) = 11 + ((n : ℤ) + 1) * a B ε (3 * n + 1) - n * a B ε (3 * n) := by
  unfold H
  have h1 : n * a B ε (3 * n) ≤ (n + 1) * a B ε (3 * n + 1) :=
    Nat.mul_le_mul (by omega) (a_mono B ε (by omega))
  rw [Nat.cast_add, Nat.cast_ofNat, Nat.cast_sub h1]
  push_cast
  ring

lemma H_asymp (B : ℕ) (ε : ℕ → ℕ) (hε : ∀ i, ε i ≤ B) (n : ℕ) (hn : 2 ≤ n) :
    |(H B ε n : ℝ) - 75 * (L B : ℝ) ^ 2 * (n : ℝ) ^ 2| ≤
      (11 + 40 * (L B : ℝ) ^ 2 + 150 * L B + 6 * B * L B + 4 * B) * n := by
  have hH := H_eq B ε n
  set L' := L B with hL'
  have hE0 := E_le B ε hε (L' * (3 * n))
  have hE1 := E_add_le B ε hε (L' * (3 * n)) L'
  have hE0m : E ε (L' * (3 * n)) ≤ E ε (L' * (3 * n + 1)) := E_mono ε (by nlinarith)
  have hE1' : E ε (L' * (3 * n + 1)) ≤ E ε (L' * (3 * n)) + B * L' := by
    have := hE1; rwa [show L' * (3 * n) + L' = L' * (3 * n + 1) by ring] at this
  have hL1 : 1 ≤ L' := L_pos B
  have hH' : (H B ε n : ℝ) = 11 + ((n : ℝ) + 1) * (a B ε (3 * n + 1) : ℝ) -
      n * (a B ε (3 * n) : ℝ) := by
    have := congrArg (fun x : ℤ => (x : ℝ)) hH
    simpa using this
  have e1 : (H B ε n : ℝ) = 75 * (L' : ℝ) ^ 2 * (n : ℝ) ^ 2 + (11 + 5 * (L' : ℝ) ^ 2 * (7 * n + 1) +
      33 * L' * (4 * n + 1) + (n + 1) * (E ε (L' * (3 * n + 1)) : ℝ) - n * (E ε (L' * (3 * n)) : ℝ)) := by
    rw [hH']
    unfold a
    push_cast
    ring
  rw [e1]
  have hE0r : (E ε (L' * (3 * n)) : ℝ) ≤ B * (L' * (3 * n) + 1) := by exact_mod_cast hE0
  have hE0r' : (0 : ℝ) ≤ (E ε (L' * (3 * n)) : ℝ) := by positivity
  have hE0m' : (E ε (L' * (3 * n)) : ℝ) ≤ (E ε (L' * (3 * n + 1)) : ℝ) := by exact_mod_cast hE0m
  have hE1r : (E ε (L' * (3 * n + 1)) : ℝ) ≤ (E ε (L' * (3 * n)) : ℝ) + B * L' := by exact_mod_cast hE1'
  have hn' : (2 : ℝ) ≤ n := by exact_mod_cast hn
  have hL1' : (1 : ℝ) ≤ L' := by exact_mod_cast hL1
  have hB0 : (0 : ℝ) ≤ B := by positivity
  have hn0 : (0 : ℝ) ≤ n := by linarith
  have hn2 : (0 : ℝ) ≤ n - 2 := by linarith
  have hL0 : (0 : ℝ) ≤ L' := by linarith
  have hd : (E ε (L' * (3 * n + 1)) : ℝ) - E ε (L' * (3 * n)) ≤ B * L' := by linarith
  have hnd := mul_le_mul_of_nonneg_left hd hn0
  have p1 := mul_nonneg (mul_nonneg hL0 hL0) hn2
  have p2 := mul_nonneg hL0 hn2
  have p3 := mul_nonneg hB0 hn2
  have p4 := mul_nonneg (mul_nonneg hB0 hL0) hn2
  rw [abs_of_nonneg]
  · nlinarith
  · nlinarith [mul_nonneg hn0 (sub_nonneg.mpr hE0m')]

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

/-- Strict convexity of `a`, in the form of strictly increasing differences. -/
lemma a_strict_convex (B : ℕ) (ε : ℕ → ℕ) (hε : ∀ i, ε i ≤ B) (i : ℕ) :
    ((a B ε (i + 1) : ℤ) - a B ε i) < (a B ε (i + 2) : ℤ) - a B ε (i + 1) := by
  have hL := L_pos B
  have hLB : B ≤ L B ∨ B ≤ 1 := by
    unfold L; split_ifs with h
    · right; exact h
    · left; exact le_rfl
  have hBL : B ≤ L B := by
    rcases hLB with h | h
    · exact h
    · exact h.trans hL
  have e1 : E ε (L B * (i + 1)) ≤ E ε (L B * (i + 2)) := E_mono ε (Nat.mul_le_mul_left _ (by omega))
  have e2 : E ε (L B * (i + 1)) ≤ E ε (L B * i) + B * L B := by
    have := E_add_le B ε hε (L B * i) (L B)
    rwa [show L B * i + L B = L B * (i + 1) by ring] at this
  unfold a
  have hBL' : B * L B ≤ L B * L B := Nat.mul_le_mul_right _ hBL
  have : (1 : ℤ) ≤ (L B : ℤ) := by exact_mod_cast hL
  zify at e1 e2 hBL' ⊢
  nlinarith

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Tangent

variable (a : ℕ → ℤ)

lemma delta_mono (hconv : ∀ i, a (i + 1) - a i < a (i + 2) - a (i + 1)) {i j : ℕ} (h : i ≤ j) :
    a (i + 1) - a i ≤ a (j + 1) - a j := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
  induction d with
  | zero => exact le_rfl
  | succ d ih =>
    have := hconv (i + d)
    rw [← add_assoc]
    have e : i + d + 1 + 1 = i + d + 2 := by ring
    rw [e]
    linarith [ih (by omega)]

lemma a_ge_pos (hconv : ∀ i, a (i + 1) - a i < a (i + 2) - a (i + 1)) (k d : ℕ) :
    a k + d * (a (k + 1) - a k) ≤ a (k + d) := by
  induction d with
  | zero => simp
  | succ d ih =>
    have := delta_mono a hconv (show k ≤ k + d by omega)
    rw [← add_assoc]
    push_cast
    linarith

lemma a_ge_neg (hconv : ∀ i, a (i + 1) - a i < a (i + 2) - a (i + 1)) (k d : ℕ) (hk : 1 ≤ k)
    (hd : d ≤ k) : a k - d * (a k - a (k - 1)) ≤ a (k - d) := by
  induction d with
  | zero => simp
  | succ d ih =>
    have h1 := ih (by omega)
    have := delta_mono a hconv (show k - (d + 1) ≤ k - 1 by omega)
    rw [show k - (d + 1) + 1 = k - d by omega, show k - 1 + 1 = k by omega] at this
    push_cast
    linarith

lemma a_tangent (hconv : ∀ i, a (i + 1) - a i < a (i + 2) - a (i + 1)) (k : ℕ) (hk : 1 ≤ k)
    (d : ℤ) (hd : 0 ≤ (k : ℤ) + d) :
    d * ((a (k + 1) - a k) + (a k - a (k - 1))) ≤ 2 * (a ((k : ℤ) + d).toNat - a k) ∧
      (d ≠ 0 → d * ((a (k + 1) - a k) + (a k - a (k - 1))) <
        2 * (a ((k : ℤ) + d).toNat - a k)) := by
  have hs : a k - a (k - 1) < a (k + 1) - a k := by
    have := hconv (k - 1)
    rwa [show k - 1 + 1 = k by omega, show k - 1 + 2 = k + 1 by omega] at this
  rcases le_or_gt 0 d with h | h
  · obtain ⟨e, rfl⟩ := Int.eq_ofNat_of_zero_le h
    have h1 := a_ge_pos a hconv k e
    rw [show ((k : ℤ) + (e : ℤ)).toNat = k + e by omega]
    refine ⟨by nlinarith, fun hne => ?_⟩
    have : 0 < (e : ℤ) := by
      rcases Nat.eq_zero_or_pos e with h0 | h0
      · subst h0; simp at hne
      · exact_mod_cast h0
    nlinarith
  · obtain ⟨e, he⟩ : ∃ e : ℕ, d = -(e : ℤ) := ⟨(-d).toNat, by omega⟩
    subst he
    have hek : e ≤ k := by omega
    have h1 := a_ge_neg a hconv k e hk hek
    rw [show ((k : ℤ) + -(e : ℤ)).toNat = k - e by omega]
    have : 0 < (e : ℤ) := by omega
    refine ⟨by nlinarith, fun _ => by nlinarith⟩

end Tangent

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

lemma perm_sum_gt (a : ℕ → ℤ) (hconv : ∀ i, a (i + 1) - a i < a (i + 2) - a (i + 1))
    (N k : ℕ) (hNk : N ≤ k + 1) (hk : 1 ≤ k) (σ : Equiv.Perm (Fin N)) (hσ : σ ≠ 1) :
    (N : ℤ) * a k < ∑ i : Fin N, a (k + (σ i : ℕ) - (i : ℕ)) := by
  set c : ℤ := (a (k + 1) - a k) + (a k - a (k - 1)) with hc
  have hidx : ∀ i : Fin N, k + (σ i : ℕ) - (i : ℕ) = (((k : ℤ) + (((σ i : ℕ) : ℤ) - (i : ℕ))).toNat) := by
    intro i
    have := i.2
    omega
  have hnn : ∀ i : Fin N, 0 ≤ (k : ℤ) + (((σ i : ℕ) : ℤ) - (i : ℕ)) := by
    intro i; have := i.2; omega
  have hsum0 : ∑ i : Fin N, (((σ i : ℕ) : ℤ) - (i : ℕ)) = 0 := by
    rw [Finset.sum_sub_distrib]
    have : ∑ i : Fin N, ((σ i : ℕ) : ℤ) = ∑ i : Fin N, ((i : ℕ) : ℤ) :=
      Equiv.sum_comp σ (fun i => ((i : ℕ) : ℤ))
    rw [this]; ring
  obtain ⟨i0, hi0⟩ : ∃ i, σ i ≠ i := by
    by_contra h
    push Not at h
    exact hσ (Equiv.ext h)
  have hne : (((σ i0 : ℕ) : ℤ) - (i0 : ℕ)) ≠ 0 := by
    intro h
    apply hi0
    ext
    omega
  have key : ∀ i ∈ (Finset.univ : Finset (Fin N)),
      (((σ i : ℕ) : ℤ) - (i : ℕ)) * c ≤ 2 * (a (k + (σ i : ℕ) - (i : ℕ)) - a k) := by
    intro i _
    rw [hidx i]
    exact (a_tangent a hconv k hk _ (hnn i)).1
  have strict := (a_tangent a hconv k hk _ (hnn i0)).2 hne
  rw [← hidx i0] at strict
  have hlt : ∑ i : Fin N, (((σ i : ℕ) : ℤ) - (i : ℕ)) * c <
      ∑ i : Fin N, 2 * (a (k + (σ i : ℕ) - (i : ℕ)) - a k) :=
    Finset.sum_lt_sum key ⟨i0, Finset.mem_univ _, strict⟩
  rw [← Finset.sum_mul, hsum0, zero_mul, ← Finset.mul_sum, Finset.sum_sub_distrib] at hlt
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hlt
  linarith

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

lemma prod_zpow_two {ι : Type*} (s : Finset ι) (f : ι → ℤ) :
    ∏ i ∈ s, (2 : ℚ) ^ (f i) = (2 : ℚ) ^ (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert x s hx ih =>
    rw [Finset.prod_insert hx, Finset.sum_insert hx, ih, zpow_add₀ (by norm_num)]

lemma det_val (μ : ℕ → ℚ) (a : ℕ → ℤ) (hconv : ∀ i, a (i + 1) - a i < a (i + 2) - a (i + 1))
    (hμ : ∀ i, μ i ≠ 0 ∧ padicValRat 2 (μ i) = a i) (N k : ℕ) (hNk : N ≤ k + 1) (hk : 1 ≤ k) :
    padicValRat 2 (Matrix.det (Matrix.of fun i j : Fin N => μ (k + (i : ℕ) - (j : ℕ)))) =
      N * a k := by
  have hnorm : ∀ i, padicNorm 2 (μ i) = (2 : ℚ) ^ (-(a i)) := by
    intro i
    rw [padicNorm.eq_zpow_of_nonzero (hμ i).1, (hμ i).2]
    simp
  set M : Matrix (Fin N) (Fin N) ℚ := Matrix.of fun i j : Fin N => μ (k + (i : ℕ) - (j : ℕ)) with hM
  -- the norm of each Leibniz term
  have hterm : ∀ σ : Equiv.Perm (Fin N),
      padicNorm 2 (Equiv.Perm.sign σ • ∏ i : Fin N, M (σ i) i) =
        (2 : ℚ) ^ (-(∑ i : Fin N, a (k + (σ i : ℕ) - (i : ℕ)))) := by
    intro σ
    have h1 : padicNorm 2 (Equiv.Perm.sign σ • ∏ i : Fin N, M (σ i) i) =
        padicNorm 2 (∏ i : Fin N, M (σ i) i) := by
      rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h
      · rw [h]; simp
      · rw [h]; simp [padicNorm.neg]
    rw [h1, IsAbsoluteValue.map_prod (padicNorm 2)]
    simp only [hM, Matrix.of_apply, hnorm]
    rw [prod_zpow_two, Finset.sum_neg_distrib]
  rw [Matrix.det_apply]
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ (1 : Equiv.Perm (Fin N)))]
  have hid : (Equiv.Perm.sign (1 : Equiv.Perm (Fin N)) • ∏ i : Fin N, M ((1 : Equiv.Perm (Fin N)) i) i) =
      μ k ^ N := by
    simp [hM]
  rw [hid]
  have hx0 : μ k ^ N ≠ 0 := pow_ne_zero _ (hμ k).1
  have hxn : padicNorm 2 (μ k ^ N) = (2 : ℚ) ^ (-((N : ℤ) * a k)) := by
    have := hterm 1
    rw [hid] at this
    rw [this]
    simp
  have hlt : padicNorm 2 (∑ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin N)),
      Equiv.Perm.sign σ • ∏ i : Fin N, M (σ i) i) < (2 : ℚ) ^ (-((N : ℤ) * a k)) := by
    apply padicNorm.sum_lt' _ (by positivity)
    intro σ hσ
    rw [hterm σ]
    have := perm_sum_gt a hconv N k hNk hk σ (Finset.ne_of_mem_erase hσ)
    apply zpow_lt_zpow_right₀ (by norm_num)
    linarith
  have hne : padicNorm 2 (μ k ^ N) ≠ padicNorm 2 (∑ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin N)),
      Equiv.Perm.sign σ • ∏ i : Fin N, M (σ i) i) := by
    rw [hxn]; exact ne_of_gt hlt
  have hsum := padicNorm.add_eq_max_of_ne hne
  rw [hxn, max_eq_left hlt.le] at hsum
  have hz : (μ k ^ N + ∑ σ ∈ Finset.univ.erase (1 : Equiv.Perm (Fin N)),
      Equiv.Perm.sign σ • ∏ i : Fin N, M (σ i) i) ≠ 0 := by
    intro h
    rw [h] at hsum
    simp at hsum
    exact (zpow_pos (by norm_num : (0 : ℚ) < 2) _).ne' hsum.symm
  rw [padicNorm.eq_zpow_of_nonzero hz] at hsum
  have := zpow_right_injective₀ (show (0 : ℚ) < 2 by norm_num) (show (2 : ℚ) ≠ 1 by norm_num) hsum
  linarith

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

lemma v2_T (B : ℕ) (ε : ℕ → ℕ) (hε : ∀ i, ε i ≤ B) (N k : ℕ) (hN : 1 ≤ N) (hNk : N ≤ k + 1) :
    padicValRat 2 (T B ε N k) = (N : ℤ) * a B ε k := by
  rcases Nat.lt_or_ge N 2 with hN2 | hN2
  · have : N = 1 := by omega
    subst this
    rw [T_one, v2_μ]; simp
  · have hk : 1 ≤ k := by omega
    exact det_val (μ B ε) (fun i => (a B ε i : ℤ)) (a_strict_convex B ε hε)
      (fun i => ⟨(μ_pos B ε i).ne', v2_μ B ε i⟩) N k hNk hk

lemma T_ne_zero (B : ℕ) (ε : ℕ → ℕ) (hε : ∀ i, ε i ≤ B) (N k : ℕ) (hN : 1 ≤ N) (hNk : N ≤ k + 1) :
    T B ε N k ≠ 0 := by
  have := (T_bounds B ε hε N k hN hNk).1
  have h1 := μ_pos B ε k
  have : 0 < (1 / 40 : ℚ) ^ N * μ B ε k ^ N := by positivity
  intro h
  have h2 := (T_bounds B ε hε N k hN hNk).1
  rw [h] at h2
  linarith

end Collatz.L3969

namespace Collatz.L3969

open Finset

/-- `A_i = r^E_i q^binom(i,2) z₀^i`. -/
def AA (ε : ℕ → ℕ) (i : ℕ) : ℚ := r ^ E ε i * q ^ i.choose 2 * z₀ ^ i

/-- `ρ_i = A_(i+1)/A_i = r^(ε_(i+1)) z₀ q^i`. -/
def ρ (ε : ℕ → ℕ) (i : ℕ) : ℚ := r ^ ε (i + 1) * z₀ * q ^ i

lemma f_eq_AA (ε : ℕ → ℕ) (i : ℕ) : f ε i = AA ε i * g i := by
  rw [f_eq]; unfold AA; ring

lemma AA_succ (ε : ℕ → ℕ) (i : ℕ) : AA ε (i + 1) = AA ε i * ρ ε i := by
  unfold AA ρ
  rw [E_succ, show (i + 1).choose 2 = i.choose 2 + i by
    rw [Nat.choose_succ_succ, Nat.choose_one_right]; ring]
  rw [pow_add r, pow_add q, pow_succ z₀]
  ring

lemma AA_eq_prod (ε : ℕ → ℕ) (j : ℕ) : AA ε j = AA ε 0 * ∏ l ∈ range j, ρ ε l := by
  induction j with
  | zero => simp
  | succ j ih => rw [AA_succ, ih, Finset.prod_range_succ]; ring

lemma AA_zero (ε : ℕ → ℕ) : AA ε 0 = r ^ ε 0 := by
  simp [AA, E]

lemma norm_two_padic : ‖(2 : ℚ_[2])‖ = 1 / 2 := by
  have := Padic.norm_p (p := 2)
  simpa using this

lemma norm_ratCast_le_of_val (x : ℚ) (hx : x ≠ 0) (j : ℕ) (h : (j : ℤ) ≤ padicValRat 2 x) :
    ‖(x : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ j := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero hx]
  have : ((2 : ℕ) : ℚ) ^ (-padicValRat 2 x) ≤ ((2 : ℕ) : ℚ) ^ (-(j : ℤ)) :=
    zpow_le_zpow_right₀ (by norm_num) (by linarith)
  have h2 : (((2 : ℕ) : ℚ) ^ (-(j : ℤ)) : ℚ) = (1 / 2 : ℚ) ^ j := by
    simp [zpow_neg]
  rw [h2] at this
  have h3 := (Rat.cast_le (K := ℝ)).mpr this
  simpa using h3

lemma norm_ρ_le (ε : ℕ → ℕ) (i : ℕ) : ‖(ρ ε i : ℚ_[2])‖ ≤ 1 / 2 := by
  have hr := r_pos; have hq := q_pos; have hz := z₀_pos
  have hpos : 0 < ρ ε i := by unfold ρ; positivity
  have hv : padicValRat 2 (ρ ε i) = ((ε (i + 1) + 38 + 10 * i : ℕ) : ℤ) := by
    unfold ρ
    rw [padicValRat.mul (by positivity) (by positivity), padicValRat.mul (by positivity) (by positivity),
      v2_pow' _ hr.ne', v2_pow' _ hq.ne', v2_r, v2_q, v2_z₀]
    push_cast; ring
  have := norm_ratCast_le_of_val (ρ ε i) hpos.ne' 1 (by rw [hv]; push_cast; omega)
  simpa using this

lemma norm_g_le (i : ℕ) : ‖(g i : ℚ_[2])‖ ≤ 1 := by
  have := norm_ratCast_le_of_val (g i) (g_pos i).ne' 0 (by rw [v2_g]; simp)
  simpa using this

end Collatz.L3969

namespace Collatz.L3969

open Finset

/-- The general term of the normalized tail series. -/
noncomputable def tt (ε : ℕ → ℕ) (i j : ℕ) : ℚ_[2] :=
  (∏ l ∈ range j, (ρ ε (i + l) : ℚ_[2])) * (g (i + j) : ℚ_[2])

lemma norm_tt_le (ε : ℕ → ℕ) (i j : ℕ) : ‖tt ε i j‖ ≤ (1 / 2 : ℝ) ^ j := by
  unfold tt
  rw [norm_mul]
  have h1 : ‖∏ l ∈ range j, (ρ ε (i + l) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ j := by
    rw [norm_prod]
    calc ∏ l ∈ range j, ‖(ρ ε (i + l) : ℚ_[2])‖ ≤ ∏ _l ∈ range j, (1 / 2 : ℝ) :=
          Finset.prod_le_prod₀ (fun l _ => norm_nonneg _) (fun l _ => norm_ρ_le ε _)
      _ = (1 / 2 : ℝ) ^ j := by simp
  calc ‖∏ l ∈ range j, (ρ ε (i + l) : ℚ_[2])‖ * ‖(g (i + j) : ℚ_[2])‖
      ≤ (1 / 2 : ℝ) ^ j * 1 := mul_le_mul h1 (norm_g_le _) (norm_nonneg _) (by positivity)
    _ = _ := by ring

lemma tt_summable (ε : ℕ → ℕ) (i : ℕ) : Summable (tt ε i) := by
  apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
  rw [Nat.cofinite_eq_atTop, tendsto_zero_iff_norm_tendsto_zero]
  refine squeeze_zero (fun j => norm_nonneg _) (fun j => norm_tt_le ε i j) ?_
  exact tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)

/-- The normalized tail `τ_i = ∑_j (∏_(l<j) ρ_(i+l)) g_(i+j)`. -/
noncomputable def τ (ε : ℕ → ℕ) (i : ℕ) : ℚ_[2] := ∑' j, tt ε i j

lemma norm_τ_le (ε : ℕ → ℕ) (i : ℕ) : ‖τ ε i‖ ≤ 1 := by
  unfold τ
  apply IsUltrametricDist.norm_tsum_le_of_forall_le
  intro j
  exact (norm_tt_le ε i j).trans (pow_le_one₀ (by norm_num) (by norm_num))

lemma τ_rec (ε : ℕ → ℕ) (i : ℕ) : τ ε i = (g i : ℚ_[2]) + (ρ ε i : ℚ_[2]) * τ ε (i + 1) := by
  unfold τ
  rw [(tt_summable ε i).tsum_eq_zero_add, ← tsum_mul_left]
  congr 1
  · simp [tt]
  · refine tsum_congr (fun j => ?_)
    unfold tt
    rw [show i + (j + 1) = i + 1 + j by ring, Finset.prod_range_succ', mul_assoc]
    simp only [add_zero]
    rw [show ∀ l, i + (l + 1) = i + 1 + l from fun l => by ring]
    ring

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma norm_rat_le (n : ℤ) (d : ℕ) (hd : ¬ 2 ∣ d) (j : ℕ) (h : (2 : ℤ) ^ j ∣ n) :
    ‖(((n : ℚ) / d : ℚ) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ j := by
  have hn : padicNorm 2 (n : ℚ) ≤ (2 : ℚ) ^ (-(j : ℤ)) := by
    have := (padicNorm.dvd_iff_norm_le (p := 2) (n := j) (z := n)).mp (by exact_mod_cast h)
    simpa using this
  have hd1 : padicNorm 2 (d : ℚ) = 1 := (padicNorm.nat_eq_one_iff d).mpr hd
  have : ‖(((n : ℚ) / d : ℚ) : ℚ_[2])‖ = padicNorm 2 ((n : ℚ) / d) := Padic.eq_padicNorm _
  rw [this, padicNorm.div, hd1, div_one]
  have h2 : (2 : ℚ) ^ (-(j : ℤ)) = (1 / 2 : ℚ) ^ j := by simp [zpow_neg]
  rw [h2] at hn
  have h3 := (Rat.cast_le (K := ℝ)).mpr hn
  simpa using h3

lemma norm_r_padic : ‖((r : ℚ) : ℚ_[2])‖ = 1 / 2 := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero (by unfold r; norm_num), v2_r]
  simp

lemma norm_odd_const (x : ℚ_[2]) (h : ‖x - 1‖ < 1) : ‖x‖ ≤ 1 := by
  have : x = (x - 1) + 1 := by ring
  rw [this]
  exact ((Padic.nonarchimedean _ _).trans (max_le h.le (by simp)))

lemma shortcut_odd (x : ℚ_[2]) (h : ‖x - 1‖ < 1) : shortcut x = (3 * x + 1) / 2 := by
  unfold shortcut
  rw [if_pos h]

lemma shortcut_even (x : ℚ_[2]) (h : ‖x‖ < 1) : shortcut x = x / 2 := by
  unfold shortcut
  have : ¬ ‖x - 1‖ < 1 := by
    intro h'
    have h1 := Padic.nonarchimedean x (-(x - 1))
    rw [norm_neg, show x + -(x - 1) = 1 by ring, norm_one] at h1
    have := max_lt h h'
    linarith
  rw [if_neg this]

lemma odd_form (τ : ℚ_[2]) (hτ : ‖τ‖ ≤ 1) (k : ℕ) (hk : 1 ≤ k) :
    ‖(-1 - (r : ℚ_[2]) ^ k * τ) - 1‖ < 1 := by
  have e : (-1 - (r : ℚ_[2]) ^ k * τ) - 1 = -2 + -((r : ℚ_[2]) ^ k * τ) := by ring
  rw [e]
  have h2 : ‖(-2 : ℚ_[2])‖ = 1 / 2 := by rw [norm_neg, norm_two_padic]
  have h3 : ‖-((r : ℚ_[2]) ^ k * τ)‖ ≤ 1 / 2 := by
    rw [norm_neg, norm_mul, norm_pow, norm_r_padic]
    calc (1 / 2 : ℝ) ^ k * ‖τ‖ ≤ (1 / 2) ^ k * 1 := mul_le_mul_of_nonneg_left hτ (by positivity)
      _ = (1 / 2) ^ k := by ring
      _ ≤ (1 / 2) ^ 1 := pow_le_pow_of_le_one (by norm_num) (by norm_num) hk
      _ = 1 / 2 := by norm_num
  calc _ ≤ max ‖(-2 : ℚ_[2])‖ ‖-((r : ℚ_[2]) ^ k * τ)‖ := Padic.nonarchimedean _ _
    _ ≤ 1 / 2 := max_le (by rw [h2]) h3
    _ < 1 := by norm_num

/-- A run of ones: `x = -1 - r^e τ` follows `e` odd steps. -/
lemma deep_run (τ : ℚ_[2]) (hτ : ‖τ‖ ≤ 1) (e : ℕ) (x : ℚ_[2])
    (hx : x = -1 - (r : ℚ_[2]) ^ e * τ) (t : ℕ) (ht : t ≤ e) :
    shortcut^[t] x = -1 - (r : ℚ_[2]) ^ (e - t) * τ ∧
      (t < e → ‖shortcut^[t] x - 1‖ < 1) := by
  induction t with
  | zero =>
    refine ⟨by simpa using hx, fun h => ?_⟩
    simp only [Function.iterate_zero, id_eq]
    rw [hx]
    exact odd_form τ hτ e h
  | succ t ih =>
    obtain ⟨h1, h2⟩ := ih (by omega)
    have hodd := h2 (by omega)
    have hs : shortcut^[t + 1] x = -1 - (r : ℚ_[2]) ^ (e - (t + 1)) * τ := by
      rw [Function.iterate_succ_apply', shortcut_odd _ hodd, h1]
      have hr : (r : ℚ_[2]) = 2 / 3 := by unfold r; push_cast; ring
      have : (r : ℚ_[2]) ^ (e - t) = (r : ℚ_[2]) ^ (e - (t + 1)) * (2 / 3) := by
        rw [← hr, ← pow_succ]; congr 1; omega
      rw [this]
      ring
    refine ⟨hs, fun h => ?_⟩
    rw [hs]
    exact odd_form τ hτ _ (by omega)

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma nz (a b : ℚ_[2]) {C : ℝ} (ha : ‖a‖ ≤ C) (hb : ‖b‖ ≤ C) : ‖a + b‖ ≤ C :=
  (Padic.nonarchimedean a b).trans (max_le ha hb)

lemma norm_const_le (n : ℤ) (d : ℕ) (hd : ¬ 2 ∣ d) (j : ℕ) (h : (2 : ℤ) ^ j ∣ n) :
    ‖(n : ℚ_[2]) / (d : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ j := by
  have := norm_rat_le n d hd j h
  push_cast at this
  exact this

lemma coef_bound (a : ℕ) (j m : ℕ) (hodd : ¬ 2 ∣ a) (δ : ℚ_[2]) (hδ : ‖δ‖ ≤ (1 / 2 : ℝ) ^ m)
    (hm : j ≤ m) : ‖(a : ℚ_[2]) / 2 ^ j * δ‖ ≤ (1 / 2 : ℝ) ^ (m - j) := by
  have h1 : ‖(a : ℚ_[2])‖ = 1 := Padic.norm_natCast_eq_one_iff.mpr
    ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr hodd)
  have h2 : ‖(2 : ℚ_[2]) ^ j‖ = (1 / 2 : ℝ) ^ j := by
    rw [norm_pow, norm_two_padic]
  rw [norm_mul, norm_div, h1, h2]
  have : (1 : ℝ) / (1 / 2) ^ j * ‖δ‖ ≤ 1 / (1 / 2) ^ j * (1 / 2) ^ m :=
    mul_le_mul_of_nonneg_left hδ (by positivity)
  calc _ ≤ 1 / (1 / 2 : ℝ) ^ j * (1 / 2) ^ m := this
    _ = (1 / 2 : ℝ) ^ (m - j) := by
      rw [show m = (m - j) + j by omega, pow_add]
      have : (0 : ℝ) < (1 / 2) ^ j := by positivity
      field_simp
      simp

/-- The five parities of one `11010` cell. -/
def patB (u : ℕ) : Bool := [true, true, false, true, false].getD u false

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma cell_step (δ : ℚ_[2]) (hδ : ‖δ‖ ≤ (1 / 2 : ℝ) ^ 5) :
    (∀ u, u < 5 → ‖shortcut^[u] (23 / 5 + δ)‖ ≤ 1 ∧
        (patB u = true → ‖shortcut^[u] (23 / 5 + δ) - 1‖ < 1) ∧
        (patB u = false → ‖shortcut^[u] (23 / 5 + δ)‖ < 1)) ∧
      shortcut^[5] (23 / 5 + δ) = 23 / 5 + (27 / 32) * δ := by
  have c18 : ‖((18 : ℤ) : ℚ_[2]) / ((5 : ℕ) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 1 :=
    norm_const_le 18 5 (by norm_num) 1 (by norm_num)
  have c32 : ‖((32 : ℤ) : ℚ_[2]) / ((5 : ℕ) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 5 :=
    norm_const_le 32 5 (by norm_num) 5 (by norm_num)
  have c58 : ‖((58 : ℤ) : ℚ_[2]) / ((5 : ℕ) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 1 :=
    norm_const_le 58 5 (by norm_num) 1 (by norm_num)
  have c24 : ‖((24 : ℤ) : ℚ_[2]) / ((5 : ℕ) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 3 :=
    norm_const_le 24 5 (by norm_num) 3 (by norm_num)
  have c46 : ‖((46 : ℤ) : ℚ_[2]) / ((5 : ℕ) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 1 :=
    norm_const_le 46 5 (by norm_num) 1 (by norm_num)
  push_cast at c18 c32 c58 c24 c46
  have k1 : ‖(3 / 2 : ℚ_[2]) * δ‖ ≤ (1 / 2 : ℝ) ^ 4 := by
    have := coef_bound 3 1 5 (by norm_num) δ hδ (by norm_num)
    have e : (3 / 2 : ℚ_[2]) = ((3 : ℕ) : ℚ_[2]) / 2 ^ 1 := by push_cast; ring
    rw [e]; exact this
  have k2 : ‖(9 / 4 : ℚ_[2]) * δ‖ ≤ (1 / 2 : ℝ) ^ 3 := by
    have := coef_bound 9 2 5 (by norm_num) δ hδ (by norm_num)
    have e : (9 / 4 : ℚ_[2]) = ((9 : ℕ) : ℚ_[2]) / 2 ^ 2 := by push_cast; ring
    rw [e]; exact this
  have k3 : ‖(9 / 8 : ℚ_[2]) * δ‖ ≤ (1 / 2 : ℝ) ^ 2 := by
    have := coef_bound 9 3 5 (by norm_num) δ hδ (by norm_num)
    have e : (9 / 8 : ℚ_[2]) = ((9 : ℕ) : ℚ_[2]) / 2 ^ 3 := by push_cast; ring
    rw [e]; exact this
  have k4 : ‖(27 / 16 : ℚ_[2]) * δ‖ ≤ (1 / 2 : ℝ) ^ 1 := by
    have := coef_bound 27 4 5 (by norm_num) δ hδ (by norm_num)
    have e : (27 / 16 : ℚ_[2]) = ((27 : ℕ) : ℚ_[2]) / 2 ^ 4 := by push_cast; ring
    rw [e]; exact this
  have hδ1 : ‖δ‖ ≤ 1 / 2 := hδ.trans (by norm_num)
  -- the five states
  have odd0 : ‖(23 / 5 + δ) - 1‖ < 1 := by
    have e : (23 / 5 + δ : ℚ_[2]) - 1 = 18 / 5 + δ := by ring
    rw [e]
    have := nz _ _ (C := 1 / 2) (c18.trans (by norm_num)) hδ1
    linarith
  have s1 : shortcut (23 / 5 + δ) = 37 / 5 + 3 / 2 * δ := by
    rw [shortcut_odd _ odd0]; ring
  have odd1 : ‖(37 / 5 + 3 / 2 * δ : ℚ_[2]) - 1‖ < 1 := by
    have e : (37 / 5 + 3 / 2 * δ : ℚ_[2]) - 1 = 32 / 5 + 3 / 2 * δ := by ring
    rw [e]
    have := nz _ _ (C := 1 / 2) (c32.trans (by norm_num)) (k1.trans (by norm_num))
    linarith
  have s2 : shortcut (37 / 5 + 3 / 2 * δ) = 58 / 5 + 9 / 4 * δ := by
    rw [shortcut_odd _ odd1]; ring
  have even2 : ‖(58 / 5 + 9 / 4 * δ : ℚ_[2])‖ < 1 := by
    have := nz _ _ (C := 1 / 2) (c58.trans (by norm_num)) (k2.trans (by norm_num))
    linarith
  have s3 : shortcut (58 / 5 + 9 / 4 * δ) = 29 / 5 + 9 / 8 * δ := by
    rw [shortcut_even _ even2]; ring
  have odd3 : ‖(29 / 5 + 9 / 8 * δ : ℚ_[2]) - 1‖ < 1 := by
    have e : (29 / 5 + 9 / 8 * δ : ℚ_[2]) - 1 = 24 / 5 + 9 / 8 * δ := by ring
    rw [e]
    have := nz _ _ (C := 1 / 2) (c24.trans (by norm_num)) (k3.trans (by norm_num))
    linarith
  have s4 : shortcut (29 / 5 + 9 / 8 * δ) = 46 / 5 + 27 / 16 * δ := by
    rw [shortcut_odd _ odd3]; ring
  have even4 : ‖(46 / 5 + 27 / 16 * δ : ℚ_[2])‖ < 1 := by
    have := nz _ _ (C := 1 / 2) (c46.trans (by norm_num)) (k4.trans (by norm_num))
    linarith
  have s5 : shortcut (46 / 5 + 27 / 16 * δ) = 23 / 5 + 27 / 32 * δ := by
    rw [shortcut_even _ even4]; ring
  have it : ∀ u : ℕ, shortcut^[u + 1] (23 / 5 + δ) = shortcut (shortcut^[u] (23 / 5 + δ)) :=
    fun u => Function.iterate_succ_apply' _ _ _
  have i0 : shortcut^[0] (23 / 5 + δ) = 23 / 5 + δ := rfl
  have i1 : shortcut^[1] (23 / 5 + δ) = 37 / 5 + 3 / 2 * δ := by rw [it 0, i0, s1]
  have i2 : shortcut^[2] (23 / 5 + δ) = 58 / 5 + 9 / 4 * δ := by rw [it 1, i1, s2]
  have i3 : shortcut^[3] (23 / 5 + δ) = 29 / 5 + 9 / 8 * δ := by rw [it 2, i2, s3]
  have i4 : shortcut^[4] (23 / 5 + δ) = 46 / 5 + 27 / 16 * δ := by rw [it 3, i3, s4]
  have i5 : shortcut^[5] (23 / 5 + δ) = 23 / 5 + 27 / 32 * δ := by rw [it 4, i4, s5]
  refine ⟨fun u hu => ?_, i5⟩
  interval_cases u
  · rw [i0]; exact ⟨norm_odd_const _ odd0, fun _ => odd0, fun h => by simp [patB] at h⟩
  · rw [i1]; exact ⟨norm_odd_const _ odd1, fun _ => odd1, fun h => by simp [patB] at h⟩
  · rw [i2]; exact ⟨even2.le, fun h => by simp [patB] at h, fun _ => even2⟩
  · rw [i3]; exact ⟨norm_odd_const _ odd3, fun _ => odd3, fun h => by simp [patB] at h⟩
  · rw [i4]; exact ⟨even4.le, fun h => by simp [patB] at h, fun _ => even4⟩

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma cells (m : ℕ) (δ : ℚ_[2]) (hδ : ‖δ‖ ≤ (1 / 2 : ℝ) ^ (5 * m)) (j : ℕ) (hj : j ≤ m) :
    shortcut^[5 * j] (23 / 5 + δ) = 23 / 5 + (27 / 32) ^ j * δ ∧
      ∀ u, u < 5 * j → ‖shortcut^[u] (23 / 5 + δ)‖ ≤ 1 ∧
        (patB (u % 5) = true → ‖shortcut^[u] (23 / 5 + δ) - 1‖ < 1) ∧
        (patB (u % 5) = false → ‖shortcut^[u] (23 / 5 + δ)‖ < 1) := by
  induction j with
  | zero => exact ⟨by simp, fun u hu => by omega⟩
  | succ j ih =>
    obtain ⟨ihs, ihp⟩ := ih (by omega)
    have hcoef : ‖(27 / 32 : ℚ_[2]) ^ j * δ‖ ≤ (1 / 2 : ℝ) ^ (5 * m - 5 * j) := by
      have := coef_bound (27 ^ j) (5 * j) (5 * m) (by
        intro h
        have : 2 ∣ 27 := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h
        omega) δ hδ (by omega)
      have e : (27 / 32 : ℚ_[2]) ^ j = ((27 ^ j : ℕ) : ℚ_[2]) / 2 ^ (5 * j) := by
        push_cast
        rw [div_pow, show (32 : ℚ_[2]) = 2 ^ 5 by norm_num, ← pow_mul]
      rw [e]; exact this
    have hcell := cell_step ((27 / 32 : ℚ_[2]) ^ j * δ)
      (hcoef.trans (pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)))
    rw [← ihs] at hcell
    obtain ⟨hc1, hc2⟩ := hcell
    have hit : ∀ u : ℕ, shortcut^[u + 5 * j] (23 / 5 + δ) =
        shortcut^[u] (shortcut^[5 * j] (23 / 5 + δ)) := fun u => Function.iterate_add_apply _ _ _ _
    refine ⟨?_, fun u hu => ?_⟩
    · rw [show 5 * (j + 1) = 5 + 5 * j by ring, hit, hc2, pow_succ]
      ring
    · by_cases hu5 : u < 5 * j
      · exact ihp u hu5
      · obtain ⟨u', hu'⟩ : ∃ u', u = u' + 5 * j := ⟨u - 5 * j, by omega⟩
        have hu'5 : u' < 5 := by omega
        have hmod : u % 5 = u' := by omega
        rw [hmod, hu', hit]
        exact hc1 u' hu'5

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma z0q_eq (i : ℕ) : (2 : ℚ) ^ 38 / 3 ^ 27 * (2 ^ 10 / 3 ^ 8) ^ i =
    2 * ((2 / 3) ^ (12 + 5 * i) * (32 / 27) ^ (5 + i)) := by
  induction i with
  | zero => norm_num
  | succ i ih =>
    rw [pow_succ (2 ^ 10 / 3 ^ 8 : ℚ), ← mul_assoc, ih,
      show 12 + 5 * (i + 1) = (12 + 5 * i) + 5 by ring, show 5 + (i + 1) = (5 + i) + 1 by ring,
      pow_add (2 / 3 : ℚ) (12 + 5 * i), pow_add (32 / 27 : ℚ) (5 + i)]
    norm_num
    ring

lemma ρ_eq (ε : ℕ → ℕ) (i : ℕ) :
    ρ ε i = 2 * r ^ (7 + 5 * (i + 1) + ε (i + 1)) * (32 / 27 : ℚ) ^ (5 + i) := by
  unfold ρ r q z₀
  have h1 : ((2 : ℚ) / 3) ^ (7 + 5 * (i + 1) + ε (i + 1)) = (2 / 3) ^ ε (i + 1) * (2 / 3) ^ (12 + 5 * i) := by
    rw [← pow_add]; congr 1; ring
  rw [h1]
  have h2 := z0q_eq i
  calc (2 / 3 : ℚ) ^ ε (i + 1) * (2 ^ 38 / 3 ^ 27) * (2 ^ 10 / 3 ^ 8) ^ i
      = (2 / 3) ^ ε (i + 1) * ((2 : ℚ) ^ 38 / 3 ^ 27 * (2 ^ 10 / 3 ^ 8) ^ i) := by ring
    _ = _ := by rw [h2]; ring

lemma norm_R_padic : ‖((32 / 27 : ℚ) : ℚ_[2])‖ ≤ 1 / 32 := by
  have := norm_rat_le 32 27 (by norm_num) 5 (by norm_num)
  have e : ((32 : ℚ) / ((27 : ℕ) : ℚ)) = 32 / 27 := by norm_num
  push_cast at this
  rw [show (1 / 32 : ℝ) = (1 / 2) ^ 5 by norm_num]
  simpa using this

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma flatten_getD (m v : ℕ) (hv : v < 5 * m) :
    (List.replicate m [true, true, false, true, false]).flatten.getD v false = patB (v % 5) := by
  induction m generalizing v with
  | zero => omega
  | succ m ih =>
    rw [List.replicate_succ, List.flatten_cons]
    by_cases h5 : v < 5
    · rw [List.getD_append _ _ _ _ (by simpa using h5)]
      have : v % 5 = v := Nat.mod_eq_of_lt h5
      rw [this]
      unfold patB
      rfl
    · rw [List.getD_append_right _ _ _ _ (by simpa using (by omega : 5 ≤ v))]
      simp only [List.length_cons, List.length_nil]
      rw [show v - (0 + 1 + 1 + 1 + 1 + 1) = v - 5 by omega, ih (v - 5) (by omega),
        show (v - 5) % 5 = v % 5 by omega]

lemma block_getD_cell (ε : ℕ → ℕ) (i v : ℕ) (hv : v < 5 * (5 + i)) :
    (block ε i).getD ((7 + 5 * i + ε i) + 1 + v) false = patB (v % 5) := by
  unfold block
  rw [List.getD_append_right _ _ _ _ (by simp; omega)]
  simp only [List.length_replicate, show (7 + 5 * i + ε i + 1 + v - (7 + 5 * i + ε i)) = v + 1 by omega]
  rw [List.getD_cons_succ]
  exact flatten_getD (5 + i) v hv

end Collatz.L3969

namespace Collatz.L3969

open Finset

/-- The state at the start of the `i`-th block. -/
noncomputable def sS (ε : ℕ → ℕ) (i : ℕ) : ℚ_[2] :=
  -1 - (r : ℚ_[2]) ^ (7 + 5 * i + ε i) * τ ε i

lemma g_cast (i : ℕ) : (g i : ℚ_[2]) = -51 / 5 + 56 / 5 * (32 / 27 : ℚ_[2]) ^ (5 + i) := by
  have : g i = -51 / 5 + 56 / 5 * (32 / 27 : ℚ) ^ (5 + i) := by
    unfold g c₀ c₁; rw [pow_add]; ring
  rw [this]; push_cast; ring

lemma ρ_cast (ε : ℕ → ℕ) (i : ℕ) :
    (ρ ε i : ℚ_[2]) = 2 * (r : ℚ_[2]) ^ (7 + 5 * (i + 1) + ε (i + 1)) * (32 / 27 : ℚ_[2]) ^ (5 + i) := by
  rw [ρ_eq]; push_cast; ring

lemma norm_Rc_le : ‖(32 / 27 : ℚ_[2])‖ ≤ 1 / 32 := by
  have := norm_R_padic
  push_cast at this
  exact this

lemma block_ok (ε : ℕ → ℕ) (i : ℕ) :
    (∀ u, u < (7 + 5 * i + ε i) + 1 + 5 * (5 + i) →
       ‖shortcut^[u] (sS ε i)‖ ≤ 1 ∧
       ((block ε i).getD u false = true → ‖shortcut^[u] (sS ε i) - 1‖ < 1) ∧
       ((block ε i).getD u false = false → ‖shortcut^[u] (sS ε i)‖ < 1)) ∧
    shortcut^[(7 + 5 * i + ε i) + 1 + 5 * (5 + i)] (sS ε i) = sS ε (i + 1) := by
  set d := 7 + 5 * i + ε i with hd
  set d' := 7 + 5 * (i + 1) + ε (i + 1) with hd'
  set m := 5 + i with hm
  set Rc : ℚ_[2] := (32 / 27 : ℚ_[2]) with hRc
  set rc : ℚ_[2] := (r : ℚ_[2]) with hrc
  set τ' := τ ε (i + 1) with hτ'
  have hτ := norm_τ_le ε i
  have hτ'1 := norm_τ_le ε (i + 1)
  have hrun := deep_run (τ ε i) hτ d (sS ε i) rfl
  -- the recursion for τ_i
  have hrec : τ ε i = (-51 / 5 + 56 / 5 * Rc ^ m) + 2 * rc ^ d' * Rc ^ m * τ' := by
    rw [τ_rec, g_cast, ρ_cast]
  have hRn : ‖Rc‖ ≤ 1 / 32 := norm_Rc_le
  have hRm : ‖Rc ^ m‖ ≤ (1 / 2 : ℝ) ^ (5 * m) := by
    rw [norm_pow]
    calc ‖Rc‖ ^ m ≤ (1 / 32 : ℝ) ^ m := pow_le_pow_left₀ (norm_nonneg _) hRn m
      _ = (1 / 2 : ℝ) ^ (5 * m) := by rw [pow_mul]; norm_num
  have hrn : ‖rc‖ = 1 / 2 := norm_r_padic
  -- 1 + τ_i is divisible by 2
  have h1τ : ‖1 + τ ε i‖ ≤ 1 / 2 := by
    have e : 1 + τ ε i = (-46 / 5 + 56 / 5 * Rc ^ m) + 2 * rc ^ d' * Rc ^ m * τ' := by
      rw [hrec]; ring
    rw [e]
    have c46 : ‖(-46 / 5 : ℚ_[2])‖ ≤ 1 / 2 := by
      have := norm_const_le (-46) 5 (by norm_num) 1 ⟨-23, by norm_num⟩
      push_cast at this
      simpa using this
    have c56 : ‖(56 / 5 : ℚ_[2]) * Rc ^ m‖ ≤ 1 / 2 := by
      have h56 := norm_const_le 56 5 (by norm_num) 3 (by norm_num)
      push_cast at h56
      rw [norm_mul]
      have : ‖(56 / 5 : ℚ_[2])‖ ≤ 1 / 2 := h56.trans (by norm_num)
      have hR1 : ‖Rc ^ m‖ ≤ 1 := hRm.trans (pow_le_one₀ (by norm_num) (by norm_num))
      calc ‖(56 / 5 : ℚ_[2])‖ * ‖Rc ^ m‖ ≤ 1 / 2 * 1 :=
            mul_le_mul this hR1 (norm_nonneg _) (by norm_num)
        _ = 1 / 2 := by norm_num
    have cρ : ‖2 * rc ^ d' * Rc ^ m * τ'‖ ≤ 1 / 2 := by
      rw [norm_mul, norm_mul, norm_mul, norm_two_padic, norm_pow, hrn]
      have hR1 : ‖Rc ^ m‖ ≤ 1 := hRm.trans (pow_le_one₀ (by norm_num) (by norm_num))
      have hr1 : (1 / 2 : ℝ) ^ d' ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
      have : (1 / 2 : ℝ) * (1 / 2) ^ d' * ‖Rc ^ m‖ * ‖τ'‖ ≤ 1 / 2 * 1 * 1 * 1 := by
        apply mul_le_mul (mul_le_mul (mul_le_mul_of_nonneg_left hr1 (by norm_num)) hR1
          (norm_nonneg _) (by norm_num)) hτ'1 (norm_nonneg _) (by norm_num)
      linarith
    have e2 : (-46 / 5 + 56 / 5 * Rc ^ m + 2 * rc ^ d' * Rc ^ m * τ' : ℚ_[2]) =
        (-46 / 5 + 56 / 5 * Rc ^ m) + 2 * rc ^ d' * Rc ^ m * τ' := rfl
    exact nz _ _ (nz _ _ c46 c56) cρ
  have hx_d : shortcut^[d] (sS ε i) = -1 - τ ε i := by
    have := (hrun d le_rfl).1
    simpa using this
  have hxd_even : ‖(-1 - τ ε i)‖ < 1 := by
    have : -1 - τ ε i = -(1 + τ ε i) := by ring
    rw [this, norm_neg]; linarith
  have hz : shortcut^[d + 1] (sS ε i) = (-1 - τ ε i) / 2 := by
    rw [Function.iterate_succ_apply', hx_d, shortcut_even _ hxd_even]
  set δ : ℚ_[2] := -(28 / 5) * Rc ^ m - rc ^ d' * Rc ^ m * τ' with hδ
  have hzδ : (-1 - τ ε i) / 2 = 23 / 5 + δ := by rw [hrec]; ring
  have hδn : ‖δ‖ ≤ (1 / 2 : ℝ) ^ (5 * m) := by
    have e : δ = (-(28 / 5) * Rc ^ m) + (-(rc ^ d' * Rc ^ m * τ')) := by rw [hδ]; ring
    rw [e]
    have c28 : ‖(28 / 5 : ℚ_[2])‖ ≤ 1 := by
      have := norm_const_le 28 5 (by norm_num) 2 (by norm_num)
      push_cast at this
      exact this.trans (by norm_num)
    apply nz
    · rw [norm_mul, norm_neg]
      calc ‖(28 / 5 : ℚ_[2])‖ * ‖Rc ^ m‖ ≤ 1 * (1 / 2 : ℝ) ^ (5 * m) :=
            mul_le_mul c28 hRm (norm_nonneg _) (by norm_num)
        _ = _ := by ring
    · rw [norm_neg, norm_mul, norm_mul, norm_pow, hrn]
      have hr1 : (1 / 2 : ℝ) ^ d' ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
      calc (1 / 2 : ℝ) ^ d' * ‖Rc ^ m‖ * ‖τ'‖ ≤ 1 * (1 / 2 : ℝ) ^ (5 * m) * 1 :=
            mul_le_mul (mul_le_mul hr1 hRm (norm_nonneg _) (by norm_num)) hτ'1 (norm_nonneg _)
              (by positivity)
        _ = _ := by ring
  have hcells := cells m δ hδn m le_rfl
  have hRR : (27 / 32 : ℚ_[2]) ^ m * Rc ^ m = 1 := by
    rw [← mul_pow, hRc]; norm_num
  have hend : 23 / 5 + (27 / 32 : ℚ_[2]) ^ m * δ = sS ε (i + 1) := by
    unfold sS
    rw [hδ]
    linear_combination (-(28 / 5) - rc ^ d' * τ') * hRR
  refine ⟨fun u hu => ?_, ?_⟩
  · rcases lt_trichotomy u d with h | h | h
    · have hget := block_getD_true ε i u h
      obtain ⟨_, hodd⟩ := hrun u h.le
      have o := hodd h
      exact ⟨norm_odd_const _ o, fun _ => o, fun hf => by rw [hget] at hf; simp at hf⟩
    · refine ⟨by rw [h, hx_d]; exact hxd_even.le,
        fun ht => by rw [h, hd, block_getD_false] at ht; simp at ht,
        fun _ => by rw [h, hx_d]; exact hxd_even⟩
    · obtain ⟨v, rfl⟩ : ∃ v, u = d + 1 + v := ⟨u - d - 1, by omega⟩
      have hv : v < 5 * m := by omega
      have hget := block_getD_cell ε i v hv
      have hst : shortcut^[d + 1 + v] (sS ε i) = shortcut^[v] (23 / 5 + δ) := by
        rw [add_comm (d + 1) v, Function.iterate_add_apply, hz, hzδ]
      rw [hst, hget]
      exact hcells.2 v hv
  · rw [show d + 1 + 5 * m = 5 * m + (d + 1) by ring, Function.iterate_add_apply, hz, hzδ,
      hcells.1, hend]

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma Φ_eq (ε : ℕ → ℕ) : ∑' i, (f ε i : ℚ_[2]) = (r : ℚ_[2]) ^ ε 0 * τ ε 0 := by
  have h : ∀ j, (f ε j : ℚ_[2]) = ((r ^ ε 0 : ℚ) : ℚ_[2]) * tt ε 0 j := by
    intro j
    rw [f_eq_AA, AA_eq_prod, AA_zero]
    unfold tt
    push_cast
    simp only [zero_add]
    ring
  rw [tsum_congr h, tsum_mul_left]
  unfold τ
  push_cast
  rfl

lemma fullWord_lt (ε : ℕ → ℕ) (t : ℕ) (ht : t < 4) :
    fullWord ε t = [true, true, true, false].getD t false := by
  unfold fullWord
  rw [List.getD_append _ _ _ _ (by simpa using ht)]

lemma fullWord_ge (ε : ℕ → ℕ) (t : ℕ) (ht : 4 ≤ t) : fullWord ε t = word ε (t - 4) := by
  unfold fullWord word
  rw [List.getD_append_right _ _ _ _ (by simpa using ht)]
  simp only [List.length_cons, List.length_nil, zero_add, Nat.reduceAdd]
  have := getD_wordPrefix_of_lt ε (M := t - 4 + 1) (N := t + 1) (by omega) (t := t - 4)
    (by have := Pos_ge ε (t - 4 + 1); unfold Pos at this; unfold Pos; omega)
  rw [this]

lemma norm_Y_le (ε : ℕ → ℕ) : ‖(r : ℚ_[2]) ^ 7 * (r : ℚ_[2]) ^ ε 0 * τ ε 0‖ ≤ 1 / 2 := by
  have hrn : ‖(r : ℚ_[2])‖ = 1 / 2 := norm_r_padic
  rw [norm_mul, norm_mul, norm_pow, norm_pow, hrn]
  have h1 : (1 / 2 : ℝ) ^ ε 0 ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have hτ := norm_τ_le ε 0
  have : (1 / 2 : ℝ) ^ 7 * (1 / 2) ^ ε 0 * ‖τ ε 0‖ ≤ (1 / 2) ^ 7 * 1 * 1 :=
    mul_le_mul (mul_le_mul_of_nonneg_left h1 (by norm_num)) hτ (norm_nonneg _) (by norm_num)
  linarith [show ((1 : ℝ) / 2) ^ 7 * 1 * 1 ≤ 1 / 2 by norm_num]

end Collatz.L3969

namespace Collatz.L3969

open Finset

lemma ξ_eq (ε : ℕ → ℕ) :
    ξ ε = -(35 + 16 * ((r : ℚ_[2]) ^ 7 * (r : ℚ_[2]) ^ ε 0 * τ ε 0)) / 27 := by
  unfold ξ
  rw [Φ_eq]; ring

lemma sS_zero (ε : ℕ → ℕ) : sS ε 0 = -1 - (r : ℚ_[2]) ^ 7 * (r : ℚ_[2]) ^ ε 0 * τ ε 0 := by
  unfold sS
  rw [show 7 + 5 * 0 + ε 0 = 7 + ε 0 by ring, pow_add]

lemma prefix_ok (ε : ℕ → ℕ) :
    (∀ t, t < 4 → ‖shortcut^[t] (ξ ε)‖ ≤ 1 ∧
        ([true, true, true, false].getD t false = true → ‖shortcut^[t] (ξ ε) - 1‖ < 1) ∧
        ([true, true, true, false].getD t false = false → ‖shortcut^[t] (ξ ε)‖ < 1)) ∧
      shortcut^[4] (ξ ε) = sS ε 0 := by
  set Y : ℚ_[2] := (r : ℚ_[2]) ^ 7 * (r : ℚ_[2]) ^ ε 0 * τ ε 0 with hY
  have hYn : ‖Y‖ ≤ 1 / 2 := norm_Y_le ε
  have hξ : ξ ε = -(35 + 16 * Y) / 27 := ξ_eq ε
  have c62 : ‖(62 / 27 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 1 := by
    have := norm_const_le 62 27 (by norm_num) 1 (by norm_num); push_cast at this; exact this
  have c16 : ‖(16 / 27 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 4 := by
    have := norm_const_le 16 27 (by norm_num) 4 (by norm_num); push_cast at this; exact this
  have c22 : ‖(22 / 9 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 1 := by
    have := norm_const_le 22 9 (by norm_num) 1 (by norm_num); push_cast at this; exact this
  have c8 : ‖(8 / 9 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 3 := by
    have := norm_const_le 8 9 (by norm_num) 3 (by norm_num); push_cast at this; exact this
  have c83 : ‖(8 / 3 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 3 := by
    have := norm_const_le 8 3 (by norm_num) 3 (by norm_num); push_cast at this; exact this
  have c43 : ‖(4 / 3 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ 2 := by
    have := norm_const_le 4 3 (by norm_num) 2 (by norm_num); push_cast at this; exact this
  have mulY : ∀ (c : ℚ_[2]) (C : ℝ), ‖c‖ ≤ C → 0 ≤ C → C ≤ 1 → ‖c * Y‖ ≤ C := by
    intro c C hc hC0 hC1
    rw [norm_mul]
    calc ‖c‖ * ‖Y‖ ≤ C * 1 := mul_le_mul hc (hYn.trans (by norm_num)) (norm_nonneg _) hC0
      _ = C := by ring
  have odd0 : ‖(-(35 + 16 * Y) / 27 : ℚ_[2]) - 1‖ < 1 := by
    have e : (-(35 + 16 * Y) / 27 : ℚ_[2]) - 1 = (-(62 / 27)) + (-(16 / 27 * Y)) := by ring
    rw [e]
    have := nz _ _ (C := 1 / 2) (by rw [norm_neg]; exact c62.trans (by norm_num))
      (by rw [norm_neg]; exact (mulY _ _ c16 (by norm_num) (by norm_num)).trans (by norm_num))
    linarith
  have s1 : shortcut (-(35 + 16 * Y) / 27) = -(13 / 9) - 8 / 9 * Y := by
    rw [shortcut_odd _ odd0]; ring
  have odd1 : ‖(-(13 / 9) - 8 / 9 * Y : ℚ_[2]) - 1‖ < 1 := by
    have e : (-(13 / 9) - 8 / 9 * Y : ℚ_[2]) - 1 = (-(22 / 9)) + (-(8 / 9 * Y)) := by ring
    rw [e]
    have := nz _ _ (C := 1 / 2) (by rw [norm_neg]; exact c22.trans (by norm_num))
      (by rw [norm_neg]; exact (mulY _ _ c8 (by norm_num) (by norm_num)).trans (by norm_num))
    linarith
  have s2 : shortcut (-(13 / 9) - 8 / 9 * Y) = -(5 / 3) - 4 / 3 * Y := by
    rw [shortcut_odd _ odd1]; ring
  have odd2 : ‖(-(5 / 3) - 4 / 3 * Y : ℚ_[2]) - 1‖ < 1 := by
    have e : (-(5 / 3) - 4 / 3 * Y : ℚ_[2]) - 1 = (-(8 / 3)) + (-(4 / 3 * Y)) := by ring
    rw [e]
    have := nz _ _ (C := 1 / 2) (by rw [norm_neg]; exact c83.trans (by norm_num))
      (by rw [norm_neg]; exact (mulY _ _ c43 (by norm_num) (by norm_num)).trans (by norm_num))
    linarith
  have s3 : shortcut (-(5 / 3) - 4 / 3 * Y) = -2 * (1 + Y) := by
    rw [shortcut_odd _ odd2]; ring
  have even3 : ‖(-2 * (1 + Y) : ℚ_[2])‖ < 1 := by
    rw [norm_mul, norm_neg, norm_two_padic]
    have : ‖(1 + Y : ℚ_[2])‖ ≤ 1 := nz _ _ (by simp) (hYn.trans (by norm_num))
    calc 1 / 2 * ‖(1 + Y : ℚ_[2])‖ ≤ 1 / 2 * 1 := mul_le_mul_of_nonneg_left this (by norm_num)
      _ < 1 := by norm_num
  have s4 : shortcut (-2 * (1 + Y)) = -1 - Y := by
    rw [shortcut_even _ even3]; ring
  have it : ∀ u : ℕ, shortcut^[u + 1] (ξ ε) = shortcut (shortcut^[u] (ξ ε)) :=
    fun u => Function.iterate_succ_apply' _ _ _
  have i0 : shortcut^[0] (ξ ε) = -(35 + 16 * Y) / 27 := by rw [Function.iterate_zero, id, hξ]
  have i1 : shortcut^[1] (ξ ε) = -(13 / 9) - 8 / 9 * Y := by rw [it 0, i0, s1]
  have i2 : shortcut^[2] (ξ ε) = -(5 / 3) - 4 / 3 * Y := by rw [it 1, i1, s2]
  have i3 : shortcut^[3] (ξ ε) = -2 * (1 + Y) := by rw [it 2, i2, s3]
  have i4 : shortcut^[4] (ξ ε) = -1 - Y := by rw [it 3, i3, s4]
  refine ⟨fun t ht => ?_, by rw [i4, sS_zero]⟩
  interval_cases t
  · rw [i0]; exact ⟨norm_odd_const _ odd0, fun _ => odd0, fun h => by simp at h⟩
  · rw [i1]; exact ⟨norm_odd_const _ odd1, fun _ => odd1, fun h => by simp at h⟩
  · rw [i2]; exact ⟨norm_odd_const _ odd2, fun _ => odd2, fun h => by simp at h⟩
  · rw [i3]; exact ⟨even3.le, fun h => by simp at h, fun _ => even3⟩

lemma states_at_blocks (ε : ℕ → ℕ) (i : ℕ) : shortcut^[4 + Pos ε i] (ξ ε) = sS ε i := by
  induction i with
  | zero => rw [Pos_zero]; simpa using (prefix_ok ε).2
  | succ i ih =>
    have := (block_ok ε i).2
    rw [Pos_succ, show 4 + (Pos ε i + ((7 + 5 * i + ε i) + 1 + 5 * (5 + i))) =
      ((7 + 5 * i + ε i) + 1 + 5 * (5 + i)) + (4 + Pos ε i) by ring, Function.iterate_add_apply,
      ih, this]

theorem sourceOrbit (ε : ℕ → ℕ) : SourceOrbit ε := by
  refine ⟨fun t => ?_, ?_⟩
  · by_cases ht : t < 4
    · rw [fullWord_lt ε t ht]
      exact (prefix_ok ε).1 t ht
    · push Not at ht
      rw [fullWord_ge ε t ht]
      obtain ⟨i, h0, h1⟩ := exists_block ε (t - 4)
      obtain ⟨u, hu⟩ : ∃ u, t - 4 = Pos ε i + u := ⟨t - 4 - Pos ε i, by omega⟩
      have hulen : u < (7 + 5 * i + ε i) + 1 + 5 * (5 + i) := by
        rw [Pos_succ] at h1; omega
      have hst : shortcut^[t] (ξ ε) = shortcut^[u] (sS ε i) := by
        rw [show t = u + (4 + Pos ε i) by omega, Function.iterate_add_apply, states_at_blocks]
      rw [hst, hu, word_in_block ε i u hulen]
      exact (block_ok ε i).1 u hulen
  · have h4 := (prefix_ok ε).2
    rw [h4, sS_zero, ξ_eq]
    ring

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Kernel

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- The pivot matrix `(μ_(3n+i-c))`, whose determinant is `T_n(3n)`. -/
noncomputable def Pm : Matrix (Fin n) (Fin n) ℚ :=
  Matrix.of fun i c : Fin n => μ B ε (3 * n + (i : ℕ) - (c : ℕ))

/-- The free-column vectors `(μ_(3n+i+s))_i`. -/
noncomputable def uvec (s : ℕ) : Fin n → ℚ := fun i => μ B ε (3 * n + (i : ℕ) + s)

lemma Pm_det : (Pm B ε n).det = T B ε n (3 * n) := rfl

lemma sum_split (hn : 2 ≤ n) (G : ℕ → ℚ) :
    ∑ j ∈ range (2 * n + 1), G j =
      ∑ j ∈ range (n - 1), G j + G (n - 1) + G n + ∑ c ∈ range n, G (n + 1 + c) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 2 := ⟨n - 2, by omega⟩
  have h1 : 2 * (m + 2) + 1 = (m + 2 + 1) + (m + 2) := by ring
  rw [h1, Finset.sum_range_add, show m + 2 + 1 = m + 1 + 1 + 1 by ring, Finset.sum_range_succ,
    Finset.sum_range_succ]
  simp only [show m + 2 - 1 = m + 1 by omega]


/-- The pivot coordinates of a coefficient vector. -/
def pvec (b : ℕ → ℚ) : Fin n → ℚ := fun c => b (n + 1 + (c : ℕ))

lemma contact_row (hn : 2 ≤ n) (b : ℕ → ℚ) (hb : ∀ j, j + 1 < n → b j = 0) (i : Fin n) :
    ∑ j ∈ range (2 * n + 1), μ B ε (4 * n + ((i : ℕ) + 1) - j) * b j =
      uvec B ε n 2 i * b (n - 1) + uvec B ε n 1 i * b n + (Pm B ε n *ᵥ pvec n b) i := by
  rw [sum_split n hn]
  have h0 : ∑ j ∈ range (n - 1), μ B ε (4 * n + ((i : ℕ) + 1) - j) * b j = 0 :=
    Finset.sum_eq_zero (fun j hj => by
      rw [hb j (by have := Finset.mem_range.mp hj; omega), mul_zero])
  rw [h0, zero_add]
  have e1 : 4 * n + ((i : ℕ) + 1) - (n - 1) = 3 * n + (i : ℕ) + 2 := by have := i.2; omega
  have e2 : 4 * n + ((i : ℕ) + 1) - n = 3 * n + (i : ℕ) + 1 := by omega
  rw [e1, e2]
  have e3 : ∑ c ∈ range n, μ B ε (4 * n + ((i : ℕ) + 1) - (n + 1 + c)) * b (n + 1 + c) =
      (Pm B ε n *ᵥ pvec n b) i := by
    unfold Pm pvec mulVec dotProduct
    rw [← Fin.sum_univ_eq_sum_range (fun c => μ B ε (4 * n + ((i : ℕ) + 1) - (n + 1 + c)) * b (n + 1 + c)) n]
    refine Finset.sum_congr rfl (fun c _ => ?_)
    simp only [Matrix.of_apply]
    congr 2
    have := c.2; have := i.2
    omega
  rw [e3]
  unfold uvec
  ring


lemma section_iff (hn : 2 ≤ n) (b : ℕ → ℚ) :
    IsSection B ε n b ↔ (∀ j, 2 * n < j → b j = 0) ∧ (∀ j, j + 1 < n → b j = 0) ∧
      Pm B ε n *ᵥ pvec n b = -(b (n - 1) • uvec B ε n 2 + b n • uvec B ε n 1) := by
  constructor
  · rintro ⟨⟨hs, hr⟩, hz⟩
    refine ⟨hs, hz, ?_⟩
    funext i
    have := hr ((i : ℕ) + 1) (by omega) (by have := i.2; omega)
    rw [contact_row B ε n hn b hz i] at this
    simp only [Pi.neg_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    linarith
  · rintro ⟨hs, hz, hp⟩
    refine ⟨⟨hs, fun i hi1 hi2 => ?_⟩, hz⟩
    obtain ⟨i', rfl⟩ : ∃ i' : Fin n, (i' : ℕ) + 1 = i := ⟨⟨i - 1, by omega⟩, by simp; omega⟩
    rw [contact_row B ε n hn b hz i']
    have := congrFun hp i'
    simp only [Pi.neg_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at this
    linarith

/-- The section vector with free coordinates `x, y` at columns `n-1, n`. -/
noncomputable def secVec (x y : ℚ) : ℕ → ℚ := fun j =>
  if j = n - 1 then x else if j = n then y else
    if h : n + 1 ≤ j ∧ j ≤ 2 * n then
      (-((Pm B ε n)⁻¹ *ᵥ (x • uvec B ε n 2 + y • uvec B ε n 1))) ⟨j - n - 1, by omega⟩
    else 0


/-- The pivot coordinates of the section vector. -/
noncomputable def pivSol (x y : ℚ) : Fin n → ℚ :=
  -((Pm B ε n)⁻¹ *ᵥ (x • uvec B ε n 2 + y • uvec B ε n 1))

lemma secVec_free1 (hn : 2 ≤ n) (x y : ℚ) : secVec B ε n x y (n - 1) = x := by
  simp [secVec]

lemma secVec_free0 (hn : 2 ≤ n) (x y : ℚ) : secVec B ε n x y n = y := by
  have : n ≠ n - 1 := by omega
  simp [secVec, this]

lemma pvec_secVec (hn : 2 ≤ n) (x y : ℚ) : pvec n (secVec B ε n x y) = pivSol B ε n x y := by
  funext c
  have h1 : n + 1 + (c : ℕ) ≠ n - 1 := by omega
  have h2 : n + 1 + (c : ℕ) ≠ n := by omega
  have h3 : n + 1 ≤ n + 1 + (c : ℕ) ∧ n + 1 + (c : ℕ) ≤ 2 * n := by have := c.2; omega
  simp only [pvec, secVec, h1, h2, if_false, dif_pos h3, pivSol]
  have e : (⟨n + 1 + (c : ℕ) - n - 1, by omega⟩ : Fin n) = c :=
    Fin.ext (by simp only []; omega)
  rw [e]

lemma isSection_secVec (hn : 2 ≤ n) (hdet : (Pm B ε n).det ≠ 0) (x y : ℚ) :
    IsSection B ε n (secVec B ε n x y) := by
  rw [section_iff B ε n hn]
  refine ⟨fun j hj => ?_, fun j hj => ?_, ?_⟩
  · have h1 : j ≠ n - 1 := by omega
    have h2 : j ≠ n := by omega
    have h3 : ¬ (n + 1 ≤ j ∧ j ≤ 2 * n) := by omega
    simp only [secVec, h1, h2, if_false, dif_neg h3]
  · have h1 : j ≠ n - 1 := by omega
    have h2 : j ≠ n := by omega
    have h3 : ¬ (n + 1 ≤ j ∧ j ≤ 2 * n) := by omega
    simp only [secVec, h1, h2, if_false, dif_neg h3]
  · rw [pvec_secVec B ε n hn, secVec_free1 B ε n hn, secVec_free0 B ε n hn]
    unfold pivSol
    rw [mulVec_neg, mulVec_mulVec, Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hdet), one_mulVec]

lemma section_eq_secVec (hn : 2 ≤ n) (hdet : (Pm B ε n).det ≠ 0) (b : ℕ → ℚ)
    (hb : IsSection B ε n b) : b = secVec B ε n (b (n - 1)) (b n) := by
  have hb' := (section_iff B ε n hn b).mp hb
  obtain ⟨hs, hz, hp⟩ := hb'
  funext j
  by_cases h1 : j = n - 1
  · rw [h1, secVec_free1 B ε n hn]
  by_cases h2 : j = n
  · rw [h2, secVec_free0 B ε n hn]
  by_cases h3 : n + 1 ≤ j ∧ j ≤ 2 * n
  · have hpv : pvec n b = pivSol B ε n (b (n - 1)) (b n) := by
      have := congrArg (fun v => (Pm B ε n)⁻¹ *ᵥ v) hp
      simp only [mulVec_mulVec, Matrix.nonsing_inv_mul _ (isUnit_iff_ne_zero.mpr hdet), one_mulVec,
        mulVec_neg] at this
      unfold pivSol; exact this
    have := congrFun hpv ⟨j - n - 1, by omega⟩
    simp only [pvec, pivSol] at this
    have e : n + 1 + (j - n - 1) = j := by omega
    rw [e] at this
    rw [this]
    simp only [secVec, h1, h2, if_false, dif_pos h3]
  · have hj : j + 1 < n ∨ 2 * n < j := by omega
    have : b j = 0 := by rcases hj with h | h; exact hz j h; exact hs j h
    rw [this]
    simp only [secVec, h1, h2, if_false, dif_neg h3]

end Kernel

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section DetAug

variable (ν : ℕ → ℚ) (K : ℕ) (h : ℕ → ℚ)

/-- The augmented array: constant row, `h` row, then the contact rows (natural-number indices). -/
def Xn (r s : ℕ) : ℚ :=
  if r = 0 then 1 else if r = 1 then h s else ν (K + 1 + (r - 2) - s)

/-- Column differences. -/
def X1n (r s : ℕ) : ℚ := if s = 0 then Xn ν K h r 0 else Xn ν K h r s - Xn ν K h r (s - 1)

lemma tele_cols (r s : ℕ) : ∑ t ∈ range (s + 1), X1n ν K h r t = Xn ν K h r s := by
  induction s with
  | zero => simp [X1n]
  | succ s ih => rw [Finset.sum_range_succ, ih]; simp [X1n]

/-- Upper triangular matrix of ones. -/
def Uo (M : ℕ) : Matrix (Fin M) (Fin M) ℚ :=
  Matrix.of fun t s => if (t : ℕ) ≤ s then 1 else 0

lemma Uo_det (M : ℕ) : (Uo M).det = 1 := by
  rw [Matrix.det_of_upperTriangular]
  · simp [Uo]
  · intro i j hij
    simp only [Uo, Matrix.of_apply]
    rw [if_neg (by simpa using hij)]

lemma mul_Uo (M : ℕ) (f : ℕ → ℚ) (s : ℕ) (hs : s < M) :
    ∑ t : Fin M, f t * (if (t : ℕ) ≤ s then 1 else 0) = ∑ t ∈ range (s + 1), f t := by
  rw [Fin.sum_univ_eq_sum_range (fun t => f t * (if t ≤ s then 1 else 0)) M]
  obtain ⟨q, rfl⟩ : ∃ q, M = (s + 1) + q := ⟨M - (s + 1), by omega⟩
  rw [Finset.sum_range_add]
  have h1 : ∑ t ∈ range (s + 1), f t * (if t ≤ s then (1 : ℚ) else 0) = ∑ t ∈ range (s + 1), f t :=
    Finset.sum_congr rfl (fun t ht => by
      have := Finset.mem_range.mp ht
      rw [if_pos (by omega), mul_one])
  have h2 : ∑ t ∈ range q, f (s + 1 + t) * (if s + 1 + t ≤ s then (1 : ℚ) else 0) = 0 :=
    Finset.sum_eq_zero (fun t _ => by rw [if_neg (by omega), mul_zero])
  rw [h1, h2, add_zero]

lemma Xa_eq_mul (M : ℕ) :
    (Matrix.of fun r s : Fin M => Xn ν K h r s) =
      (Matrix.of fun r s : Fin M => X1n ν K h r s) * Uo M := by
  ext r s
  simp only [Matrix.mul_apply, Uo, Matrix.of_apply]
  rw [mul_Uo M (fun t => X1n ν K h r t) s s.2, tele_cols]

end DetAug

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section DetAug2

variable (ν : ℕ → ℚ) (K : ℕ) (h : ℕ → ℚ)

/-- Row partial sums. -/
def X2n (r s : ℕ) : ℚ :=
  if r = 0 then X1n ν K h 0 s else ∑ i ∈ range r, X1n ν K h (i + 1) s

/-- Row difference matrix. -/
def Dr (M : ℕ) : Matrix (Fin M) (Fin M) ℚ :=
  Matrix.of fun r i => if (i : ℕ) = r then 1 else if 2 ≤ (r : ℕ) ∧ (i : ℕ) + 1 = r then -1 else 0

lemma Dr_det (M : ℕ) : (Dr M).det = 1 := by
  rw [← Matrix.det_transpose, Matrix.det_of_upperTriangular]
  · simp [Dr]
  · intro i j hij
    simp only [Matrix.transpose_apply, Dr, Matrix.of_apply]
    have hlt : (j : ℕ) < i := by simpa using hij
    have h1 : ¬ ((i : ℕ) = j) := by omega
    have h2 : ¬ (2 ≤ (j : ℕ) ∧ (i : ℕ) + 1 = j) := by
      rintro ⟨_, h⟩; omega
    rw [if_neg h1, if_neg h2]


lemma Dr_mul (M : ℕ) (f : ℕ → ℚ) (r : ℕ) (hr : r < M) :
    ∑ i : Fin M, (if (i : ℕ) = r then (1 : ℚ) else if 2 ≤ r ∧ (i : ℕ) + 1 = r then -1 else 0) * f i =
      f r - (if 2 ≤ r then f (r - 1) else 0) := by
  rw [Fin.sum_univ_eq_sum_range (fun i => (if i = r then (1 : ℚ) else if 2 ≤ r ∧ i + 1 = r then -1 else 0) * f i) M]
  have : ∀ i ∈ range M, (if i = r then (1 : ℚ) else if 2 ≤ r ∧ i + 1 = r then -1 else 0) * f i =
      (if i = r then f i else 0) + (if 2 ≤ r ∧ i = r - 1 then -f i else 0) := by
    intro i _
    by_cases h1 : i = r
    · subst h1
      have : ¬ (2 ≤ i ∧ i = i - 1) := by omega
      simp [this]
    · by_cases h2 : 2 ≤ r ∧ i + 1 = r
      · have h3 : 2 ≤ r ∧ i = r - 1 := ⟨h2.1, by omega⟩
        have hr1 : r - 1 ≠ r := by omega
        have h4 : r - 1 + 1 = r := by omega
        simp [h1, h2, h3, hr1, h4]
      · have h3 : ¬ (2 ≤ r ∧ i = r - 1) := by omega
        simp [h1, h2, h3]
  rw [Finset.sum_congr rfl this, Finset.sum_add_distrib]
  have e1 : ∑ i ∈ range M, (if i = r then f i else 0) = f r := by
    rw [Finset.sum_ite_eq']; simp [hr]
  have e2 : ∑ i ∈ range M, (if 2 ≤ r ∧ i = r - 1 then -f i else 0) = -(if 2 ≤ r then f (r - 1) else 0) := by
    by_cases h2 : 2 ≤ r
    · simp only [h2, true_and, if_true]
      rw [Finset.sum_ite_eq']; simp; omega
    · simp [h2]
  rw [e1, e2]; ring

lemma X1_eq_Dr_mul (M : ℕ) :
    (Matrix.of fun r s : Fin M => X1n ν K h r s) =
      Dr M * (Matrix.of fun r s : Fin M => X2n ν K h r s) := by
  ext r s
  simp only [Matrix.mul_apply, Dr, Matrix.of_apply]
  rw [Dr_mul M (fun i => X2n ν K h i s) r r.2]
  by_cases h0 : (r : ℕ) = 0
  · simp [h0, X2n]
  · by_cases h1 : (r : ℕ) = 1
    · simp [h1, X2n]
    · have h2 : 2 ≤ (r : ℕ) := by omega
      simp only [h2, if_true, X2n, h0, if_false]
      obtain ⟨q, hq⟩ : ∃ q, (r : ℕ) = q + 2 := ⟨r - 2, by omega⟩
      rw [hq, show q + 2 - 1 = q + 1 by omega, Finset.sum_range_succ (fun i => X1n ν K h (i + 1) s) (q + 1)]
      simp only [show q + 1 ≠ 0 by omega, if_false]
      ring

end DetAug2

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section DetAug3

variable (ν : ℕ → ℚ) (K N : ℕ) (h : ℕ → ℚ)

lemma X2_closed (hh : ∀ s, 1 ≤ s → s ≤ N → h s = h (s - 1) - ν (K + 1 - s)) (hK : N ≤ K + 1)
    (s : ℕ) (hs1 : 1 ≤ s) (hsN : s ≤ N) :
    ∀ r, 1 ≤ r → X2n ν K h r s = -ν (K + r - s) := by
  intro r hr
  induction r, hr using Nat.le_induction with
  | base =>
    simp only [X2n, one_ne_zero, if_false, Finset.sum_range_one, zero_add, X1n,
      show s ≠ 0 by omega, Xn]
    simp only [one_ne_zero, if_false, if_true]
    rw [hh s hs1 hsN]
    ring_nf
  | succ r hr ih =>
    have hr0 : r ≠ 0 := by omega
    have e : X2n ν K h (r + 1) s = X2n ν K h r s + X1n ν K h (r + 1) s := by
      simp only [X2n, hr0, show r + 1 ≠ 0 by omega, if_false, Finset.sum_range_succ]
    rw [e, ih]
    simp only [X1n, show s ≠ 0 by omega, if_false, Xn, show r + 1 ≠ 0 by omega,
      show r + 1 ≠ 1 by omega]
    have e1 : K + 1 + (r + 1 - 2) - s = K + r - s := by omega
    have e2 : K + 1 + (r + 1 - 2) - (s - 1) = K + (r + 1) - s := by omega
    rw [e1, e2]
    ring

end DetAug3

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section DetAug4

variable (ν : ℕ → ℚ) (K N : ℕ) (h : ℕ → ℚ)

theorem det_aug (hh : ∀ s, 1 ≤ s → s ≤ N → h s = h (s - 1) - ν (K + 1 - s)) (hK : N ≤ K + 1) :
    (Matrix.of fun r s : Fin (N + 1) => Xn ν K h r s).det =
      (-1) ^ N * (Matrix.of fun t s : Fin N => ν (K + (t : ℕ) - (s : ℕ))).det := by
  rw [Xa_eq_mul ν K h (N + 1), Matrix.det_mul, Uo_det, mul_one, X1_eq_Dr_mul ν K h (N + 1),
    Matrix.det_mul, Dr_det, one_mul]
  rw [Matrix.det_succ_row_zero]
  have hrow : ∀ j : Fin (N + 1), j ≠ 0 →
      (Matrix.of fun r s : Fin (N + 1) => X2n ν K h r s) 0 j = 0 := by
    intro j hj
    have hj0 : (j : ℕ) ≠ 0 := fun h0 => hj (Fin.ext h0)
    simp only [Matrix.of_apply, Fin.val_zero, X2n, if_true, X1n, hj0, if_false, Xn]
    ring
  rw [Finset.sum_eq_single 0]
  · have h00 : (Matrix.of fun r s : Fin (N + 1) => X2n ν K h r s) 0 0 = 1 := by
      simp [X2n, X1n, Xn]
    rw [h00]
    simp only [Fin.val_zero, pow_zero, one_mul, Fin.succAbove_zero]
    have hm : ((Matrix.of fun r s : Fin (N + 1) => X2n ν K h r s).submatrix Fin.succ Fin.succ) =
        -(Matrix.of fun t s : Fin N => ν (K + (t : ℕ) - (s : ℕ))) := by
      ext t s
      simp only [Matrix.submatrix_apply, Matrix.of_apply, Fin.val_succ, Matrix.neg_apply]
      rw [X2_closed ν K N h hh hK (s + 1) (by omega) (by have := s.2; omega) (t + 1) (by omega)]
      congr 2
      omega
    rw [hm, Matrix.det_neg, Fintype.card_fin]
  · intro j _ hj
    rw [hrow j hj]; simp
  · intro h0; exact absurd (Finset.mem_univ _) h0

end DetAug4

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Schur

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- `h_s = head_(n-1+s)`. -/
noncomputable def hseq (s : ℕ) : ℚ := head B ε n (n - 1 + s)

lemma hseq_step (hn : 2 ≤ n) (s : ℕ) (hs1 : 1 ≤ s) (hsN : s ≤ n + 1) :
    hseq B ε n s = hseq B ε n (s - 1) - μ B ε (3 * n + 1 + 1 - s) := by
  unfold hseq head
  have ha : 4 * n - (n - 1 + (s - 1)) + 1 = (4 * n - (n - 1 + s) + 1) + 1 := by omega
  rw [ha, Finset.sum_range_succ (fun x => μ B ε x) (4 * n - (n - 1 + s) + 1), show 4 * n - (n - 1 + s) + 1 = 3 * n + 1 + 1 - s by omega]
  ring

/-- The augmented array specialised to the contact data. -/
noncomputable def XB : ℕ → ℕ → ℚ := Xn (μ B ε) (3 * n + 1) (hseq B ε n)

lemma Pm_eq : Pm B ε n = Matrix.of fun i c : Fin n => XB B ε n (2 + (i : ℕ)) (2 + (c : ℕ)) := by
  ext i c
  simp only [Pm, XB, Xn, Matrix.of_apply]
  rw [if_neg (by omega), if_neg (by omega)]
  congr 1
  omega

/-- The equivalence `Fin 2 ⊕ Fin n ≃ Fin (n+2)`. -/
def eqv : Fin 2 ⊕ Fin n ≃ Fin (n + 2) := finSumFinEquiv.trans (finCongr (by ring))

lemma eqv_inl (r : Fin 2) : ((eqv n (Sum.inl r) : Fin (n + 2)) : ℕ) = r := by
  simp [eqv]

lemma eqv_inr (c : Fin n) : ((eqv n (Sum.inr c) : Fin (n + 2)) : ℕ) = 2 + c := by
  simp [eqv]; ring

end Schur

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Schur2

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

noncomputable def blkA : Matrix (Fin 2) (Fin 2) ℚ := Matrix.of fun r s => XB B ε n r s
noncomputable def blkB : Matrix (Fin 2) (Fin n) ℚ := Matrix.of fun r c => XB B ε n r (2 + c)
noncomputable def blkC : Matrix (Fin n) (Fin 2) ℚ := Matrix.of fun i s => XB B ε n (2 + i) s

lemma fromBlocks_eq :
    Matrix.fromBlocks (blkA B ε n) (blkB B ε n) (blkC B ε n) (Pm B ε n) =
      Matrix.reindex (eqv n).symm (eqv n).symm (Matrix.of fun r s : Fin (n + 2) => XB B ε n r s) := by
  ext i j
  simp only [Matrix.reindex_apply, Matrix.submatrix_apply, Matrix.of_apply, Equiv.symm_symm]
  rcases i with r | i <;> rcases j with s | j
  · simp [blkA, eqv_inl]
  · simp [blkB, eqv_inl, eqv_inr]
  · simp [blkC, eqv_inl, eqv_inr]
  · rw [Matrix.fromBlocks_apply₂₂, Pm_eq]
    simp [eqv_inr]

lemma det_blocks (hn : 2 ≤ n) :
    (Matrix.fromBlocks (blkA B ε n) (blkB B ε n) (blkC B ε n) (Pm B ε n)).det =
      (-1) ^ (n + 1) * T B ε (n + 1) (3 * n + 1) := by
  rw [fromBlocks_eq, Matrix.det_reindex_self]
  have := det_aug (μ B ε) (3 * n + 1) (n + 1) (hseq B ε n)
    (fun s hs1 hsN => hseq_step B ε n hn s hs1 hsN) (by omega)
  exact this

end Schur2

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Schur3

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- Coefficient sum `∑ b_j`. -/
def SB (b : ℕ → ℚ) : ℚ := ∑ j ∈ range (2 * n + 1), b j

/-- Head sum `∑ b_j head_j`. -/
noncomputable def HB (b : ℕ → ℚ) : ℚ := ∑ j ∈ range (2 * n + 1), b j * head B ε n j

lemma img_SH (b : ℕ → ℚ) :
    img B ε n b = (27 * SB n b, 35 * SB n b + 16 * r ^ 7 * HB B ε n b) := by
  unfold img SB HB colV
  ext
  · simp only [Finset.mul_sum]; exact Finset.sum_congr rfl (fun j _ => by ring)
  · simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun j _ => by ring)

lemma XB_row0 (s : ℕ) : XB B ε n 0 s = 1 := by simp [XB, Xn]
lemma XB_row1 (s : ℕ) : XB B ε n 1 s = hseq B ε n s := by simp [XB, Xn]
lemma XB_row2 (i s : ℕ) : XB B ε n (2 + i) s = μ B ε (3 * n + 1 + 1 + i - s) := by
  simp only [XB, Xn, show 2 + i ≠ 0 by omega, show 2 + i ≠ 1 by omega, if_false]
  congr 1; omega

lemma sum_piv (p : Fin n → ℚ) (G : ℕ → ℚ) :
    ∑ c ∈ range n, (if h : c < n then p ⟨c, h⟩ else 0) * G c = ∑ c : Fin n, p c * G (c : ℕ) := by
  rw [← Fin.sum_univ_eq_sum_range (fun c => (if h : c < n then p ⟨c, h⟩ else 0) * G c) n]
  refine Finset.sum_congr rfl (fun c _ => ?_)
  rw [dif_pos c.2]

lemma SH_secVec (hn : 2 ≤ n) (x y : ℚ) :
    SB n (secVec B ε n x y) = x + y + ∑ c : Fin n, pivSol B ε n x y c ∧
    HB B ε n (secVec B ε n x y) = x * hseq B ε n 0 + y * hseq B ε n 1 +
      ∑ c : Fin n, pivSol B ε n x y c * hseq B ε n (2 + c) := by
  have hz : ∀ j ∈ range (n - 1), secVec B ε n x y j = 0 := by
    intro j hj
    have := Finset.mem_range.mp hj
    have h1 : j ≠ n - 1 := by omega
    have h2 : j ≠ n := by omega
    have h3 : ¬ (n + 1 ≤ j ∧ j ≤ 2 * n) := by omega
    simp only [secVec, h1, h2, if_false, dif_neg h3]
  have hp : ∀ c ∈ range n, secVec B ε n x y (n + 1 + c) =
      (if h : c < n then pivSol B ε n x y ⟨c, h⟩ else 0) := by
    intro c hc
    have hc' := Finset.mem_range.mp hc
    have := congrFun (pvec_secVec B ε n hn x y) ⟨c, hc'⟩
    rw [dif_pos hc']
    simpa [pvec] using this
  constructor
  · unfold SB
    rw [sum_split n hn, Finset.sum_eq_zero hz, secVec_free1 B ε n hn, secVec_free0 B ε n hn,
      Finset.sum_congr rfl hp]
    have := sum_piv n (pivSol B ε n x y) (fun _ => 1)
    simp only [mul_one] at this
    rw [this]; ring
  · unfold HB
    rw [sum_split n hn (fun j => secVec B ε n x y j * head B ε n j)]
    rw [Finset.sum_eq_zero (fun j hj => by rw [hz j hj, zero_mul]), secVec_free1 B ε n hn,
      secVec_free0 B ε n hn]
    rw [Finset.sum_congr rfl (fun c hc => by rw [hp c hc])]
    have := sum_piv n (pivSol B ε n x y) (fun c => head B ε n (n + 1 + c))
    have e : ∀ c : ℕ, hseq B ε n (2 + c) = head B ε n (n + 1 + c) := by
      intro c; unfold hseq; congr 1; omega
    simp only [e]
    unfold hseq
    rw [show n - 1 + 0 = n - 1 by omega, show n - 1 + 1 = n by omega, this]
    ring

end Schur3

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Schur4

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- The Schur complement `A - B P⁻¹ C`. -/
noncomputable def M2 : Matrix (Fin 2) (Fin 2) ℚ :=
  blkA B ε n - blkB B ε n * (Pm B ε n)⁻¹ * blkC B ε n

lemma blkC_mulVec (x y : ℚ) :
    blkC B ε n *ᵥ ![x, y] = x • uvec B ε n 2 + y • uvec B ε n 1 := by
  funext i
  simp only [blkC, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.of_apply,
    Matrix.cons_val_zero, Matrix.cons_val_one, XB_row2, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
    uvec]
  simp only [Fin.val_zero, Fin.val_one]
  rw [show μ B ε (3 * n + 1 + 1 + (i : ℕ) - 0) = μ B ε (3 * n + (i : ℕ) + 2) by congr 1; omega,
    show μ B ε (3 * n + 1 + 1 + (i : ℕ) - 1) = μ B ε (3 * n + (i : ℕ) + 1) by congr 1; omega]
  ring

lemma M2_mulVec (hn : 2 ≤ n) (x y : ℚ) :
    M2 B ε n *ᵥ ![x, y] = ![SB n (secVec B ε n x y), HB B ε n (secVec B ε n x y)] := by
  obtain ⟨h1, h2⟩ := SH_secVec B ε n hn x y
  have hC := blkC_mulVec B ε n x y
  have e : M2 B ε n *ᵥ ![x, y] = blkA B ε n *ᵥ ![x, y] + blkB B ε n *ᵥ pivSol B ε n x y := by
    unfold M2 pivSol
    rw [Matrix.sub_mulVec, Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hC,
      mulVec_neg]
    abel
  rw [e]
  funext r
  fin_cases r
  · simp only [Fin.zero_eta, Pi.add_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_two, blkA, blkB,
      Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one, h1]
    simp only [Fin.val_zero, Fin.val_one, XB_row0]
    ring
  · simp only [Fin.mk_one, Pi.add_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_two, blkA, blkB,
      Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one, h2]
    simp only [Fin.val_zero, Fin.val_one, XB_row1]
    rw [Finset.sum_congr rfl (fun c _ => mul_comm _ _)]
    ring

end Schur4

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Schur5

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma det_M2_mul (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    (M2 B ε n).det * T B ε n (3 * n) = (-1) ^ (n + 1) * T B ε (n + 1) (3 * n + 1) := by
  have hdet : (Pm B ε n).det ≠ 0 := by
    rw [Pm_det]; exact T_ne_zero B ε hε n (3 * n) (by omega) (by omega)
  haveI : Invertible (Pm B ε n) := Matrix.invertibleOfIsUnitDet _ (isUnit_iff_ne_zero.mpr hdet)
  have h := det_blocks B ε n hn
  rw [Matrix.det_fromBlocks₂₂, Matrix.invOf_eq_nonsing_inv, Pm_det] at h
  unfold M2
  rw [← h]; ring

lemma det_M2_entries (hn : 2 ≤ n) :
    (M2 B ε n).det = SB n (secVec B ε n 1 0) * HB B ε n (secVec B ε n 0 1) -
      SB n (secVec B ε n 0 1) * HB B ε n (secVec B ε n 1 0) := by
  have h0 := M2_mulVec B ε n hn 1 0
  have h1 := M2_mulVec B ε n hn 0 1
  have e00 : M2 B ε n 0 0 = SB n (secVec B ε n 1 0) := by
    have := congrFun h0 0
    simpa [Matrix.mulVec, dotProduct, Fin.sum_univ_two] using this
  have e10 : M2 B ε n 1 0 = HB B ε n (secVec B ε n 1 0) := by
    have := congrFun h0 1
    simpa [Matrix.mulVec, dotProduct, Fin.sum_univ_two] using this
  have e01 : M2 B ε n 0 1 = SB n (secVec B ε n 0 1) := by
    have := congrFun h1 0
    simpa [Matrix.mulVec, dotProduct, Fin.sum_univ_two] using this
  have e11 : M2 B ε n 1 1 = HB B ε n (secVec B ε n 0 1) := by
    have := congrFun h1 1
    simpa [Matrix.mulVec, dotProduct, Fin.sum_univ_two] using this
  rw [Matrix.det_fin_two, e00, e10, e01, e11]

lemma det_vm_v0 (hn : 2 ≤ n) :
    (img B ε n (secVec B ε n 1 0)).1 * (img B ε n (secVec B ε n 0 1)).2 -
      (img B ε n (secVec B ε n 1 0)).2 * (img B ε n (secVec B ε n 0 1)).1 =
      432 * r ^ 7 * (M2 B ε n).det := by
  rw [det_M2_entries B ε n hn, img_SH, img_SH]
  simp only
  ring

/-- The determinant identity (3). -/
theorem det_identity (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    |(img B ε n (secVec B ε n 1 0)).1 * (img B ε n (secVec B ε n 0 1)).2 -
      (img B ε n (secVec B ε n 1 0)).2 * (img B ε n (secVec B ε n 0 1)).1| =
      432 * r ^ 7 * T B ε (n + 1) (3 * n + 1) / T B ε n (3 * n) := by
  have hT0 : 0 < T B ε n (3 * n) := by
    have := (T_bounds B ε hε n (3 * n) (by omega) (by omega)).1
    have h1 := μ_pos B ε (3 * n)
    exact lt_of_lt_of_le (by positivity) this
  have hT1 : 0 < T B ε (n + 1) (3 * n + 1) := by
    have := (T_bounds B ε hε (n + 1) (3 * n + 1) (by omega) (by omega)).1
    have h1 := μ_pos B ε (3 * n + 1)
    exact lt_of_lt_of_le (by positivity) this
  rw [det_vm_v0 B ε n hn]
  have hd := det_M2_mul B ε n hε hn
  have : (M2 B ε n).det = (-1) ^ (n + 1) * T B ε (n + 1) (3 * n + 1) / T B ε n (3 * n) := by
    rw [eq_div_iff hT0.ne']; exact hd
  rw [this]
  have hr := r_pos
  rw [abs_mul, abs_mul, abs_of_pos (by positivity : (0 : ℚ) < 432), abs_of_pos (pow_pos hr 7),
    abs_div, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul, abs_of_pos hT1, abs_of_pos hT0]
  ring

end Schur5

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Lift

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma pivSol_lin (x y : ℚ) :
    pivSol B ε n x y = x • pivSol B ε n 1 0 + y • pivSol B ε n 0 1 := by
  unfold pivSol
  simp only [one_smul, zero_smul, add_zero, zero_add]
  rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul, neg_add, smul_neg, smul_neg]

lemma secVec_lin (hn : 2 ≤ n) (x y : ℚ) :
    secVec B ε n x y = fun j => x * secVec B ε n 1 0 j + y * secVec B ε n 0 1 j := by
  funext j
  by_cases h1 : j = n - 1
  · rw [h1, secVec_free1 B ε n hn, secVec_free1 B ε n hn, secVec_free1 B ε n hn]; ring
  by_cases h2 : j = n
  · rw [h2, secVec_free0 B ε n hn, secVec_free0 B ε n hn, secVec_free0 B ε n hn]; ring
  by_cases h3 : n + 1 ≤ j ∧ j ≤ 2 * n
  · simp only [secVec, h1, h2, if_false, dif_pos h3]
    simp only [show ∀ x y, (-((Pm B ε n)⁻¹ *ᵥ (x • uvec B ε n 2 + y • uvec B ε n 1))) =
      pivSol B ε n x y from fun _ _ => rfl]
    rw [pivSol_lin B ε n x y]
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  · simp only [secVec, h1, h2, if_false, dif_neg h3]; ring

lemma img_lin (b1 b2 : ℕ → ℚ) (x y : ℚ) :
    img B ε n (fun j => x * b1 j + y * b2 j) =
      (x * (img B ε n b1).1 + y * (img B ε n b2).1, x * (img B ε n b1).2 + y * (img B ε n b2).2) := by
  unfold img
  ext
  · simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun j _ => by ring)
  · simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun j _ => by ring)

lemma img_secVec (hn : 2 ≤ n) (x y : ℚ) :
    img B ε n (secVec B ε n x y) =
      (x * (img B ε n (secVec B ε n 1 0)).1 + y * (img B ε n (secVec B ε n 0 1)).1,
       x * (img B ε n (secVec B ε n 1 0)).2 + y * (img B ε n (secVec B ε n 0 1)).2) := by
  rw [secVec_lin B ε n hn x y, img_lin]

end Lift

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Lift2

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- The images `v⁻` and `v⁰` of the canonical basis. -/
noncomputable def vM : ℚ × ℚ := img B ε n (secVec B ε n 1 0)
noncomputable def v0 : ℚ × ℚ := img B ε n (secVec B ε n 0 1)

lemma pm_det_ne (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) : (Pm B ε n).det ≠ 0 := by
  rw [Pm_det]; exact T_ne_zero B ε hε n (3 * n) (by omega) (by omega)

lemma D_ne_zero (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    (vM B ε n).1 * (v0 B ε n).2 - (vM B ε n).2 * (v0 B ε n).1 ≠ 0 := by
  have h := det_identity B ε n hε hn
  have hT1 : 0 < T B ε (n + 1) (3 * n + 1) := by
    have := (T_bounds B ε hε (n + 1) (3 * n + 1) (by omega) (by omega)).1
    have h1 := μ_pos B ε (3 * n + 1)
    exact lt_of_lt_of_le (by positivity) this
  have hT0 : 0 < T B ε n (3 * n) := by
    have := (T_bounds B ε hε n (3 * n) (by omega) (by omega)).1
    have h1 := μ_pos B ε (3 * n)
    exact lt_of_lt_of_le (by positivity) this
  intro h0
  unfold vM v0 at h0
  rw [h0, abs_zero] at h
  have : 0 < 432 * r ^ 7 * T B ε (n + 1) (3 * n + 1) / T B ε n (3 * n) := by
    have := r_pos; positivity
  linarith

lemma isBasis_iff (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (bm b0 : ℕ → ℚ) :
    IsBasis B ε n bm b0 ↔ bm = secVec B ε n 1 0 ∧ b0 = secVec B ε n 0 1 := by
  have hdet := pm_det_ne B ε n hε hn
  constructor
  · rintro ⟨hm, h0, e1, e2, e3, e4⟩
    refine ⟨?_, ?_⟩
    · rw [section_eq_secVec B ε n hn hdet bm hm, e1, e2]
    · rw [section_eq_secVec B ε n hn hdet b0 h0, e3, e4]
  · rintro ⟨rfl, rfl⟩
    exact ⟨isSection_secVec B ε n hn hdet 1 0, isSection_secVec B ε n hn hdet 0 1,
      secVec_free1 B ε n hn 1 0, secVec_free0 B ε n hn 1 0,
      secVec_free1 B ε n hn 0 1, secVec_free0 B ε n hn 0 1⟩

lemma img_secVec' (hn : 2 ≤ n) (x y : ℚ) :
    img B ε n (secVec B ε n x y) =
      (x * (vM B ε n).1 + y * (v0 B ε n).1, x * (vM B ε n).2 + y * (v0 B ε n).2) :=
  img_secVec B ε n hn x y

lemma lift_unique (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (z : ℚ × ℚ) :
    ∃! b, IsSection B ε n b ∧ img B ε n b = z := by
  have hdet := pm_det_ne B ε n hε hn
  have hD := D_ne_zero B ε n hε hn
  rcases hvm : vM B ε n with ⟨a1, a2⟩
  rcases hv0 : v0 B ε n with ⟨b1, b2⟩
  rw [hvm, hv0] at hD
  simp only at hD
  refine ⟨secVec B ε n ((z.1 * b2 - z.2 * b1) / (a1 * b2 - a2 * b1))
      ((a1 * z.2 - a2 * z.1) / (a1 * b2 - a2 * b1)), ⟨isSection_secVec B ε n hn hdet _ _, ?_⟩, ?_⟩
  · rw [img_secVec' B ε n hn, hvm, hv0]
    have hD' : b2 * a1 - b1 * a2 ≠ 0 := by intro h; apply hD; linarith
    ext <;> simp only <;> field_simp <;> ring
  · rintro b ⟨hb, hz⟩
    have hbe := section_eq_secVec B ε n hn hdet b hb
    rw [hbe] at hz ⊢
    rw [img_secVec' B ε n hn, hvm, hv0] at hz
    have h1 := congrArg Prod.fst hz
    have h2 := congrArg Prod.snd hz
    simp only at h1 h2
    congr 1
    · rw [eq_div_iff hD, ← h1, ← h2]; ring
    · rw [eq_div_iff hD, ← h1, ← h2]; ring

end Lift2

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section RealBounds

variable (B : ℕ) (ε : ℕ → ℕ)

lemma μ_one_le (hε : ∀ i, ε i ≤ B) : μ B ε 1 ≤ μ B ε 0 := by
  have hw : 2 * z₁ < 1 / 10 := w_lt
  have hz := z₁_pos
  have h1 := μ_le B ε 1
  have h2 : f ε (L B * 1) ≤ (2 * z₁) ^ (L B) * f ε 0 := by
    have := f_pow_le ε 0 (L B)
    simpa using this
  have h3 : (2 * z₁) ^ L B ≤ 2 * z₁ := by
    calc (2 * z₁) ^ L B ≤ (2 * z₁) ^ 1 :=
          pow_le_pow_of_le_one (by positivity) (by linarith) (L_pos B)
      _ = 2 * z₁ := pow_one _
  have h4 : f ε 0 ≤ μ B ε 0 := by simpa using μ_ge B ε 0
  have hf0 := f_pos ε 0
  have hμ := μ_pos B ε 0
  have hd : 0 < 1 - 2 * z₁ := by linarith
  calc μ B ε 1 ≤ f ε (L B * 1) / (1 - 2 * z₁) := h1
    _ ≤ (2 * z₁) * μ B ε 0 / (1 - 2 * z₁) := by
        apply div_le_div_of_nonneg_right _ hd.le
        calc f ε (L B * 1) ≤ (2 * z₁) ^ L B * f ε 0 := h2
          _ ≤ (2 * z₁) * f ε 0 := mul_le_mul_of_nonneg_right h3 hf0.le
          _ ≤ (2 * z₁) * μ B ε 0 := mul_le_mul_of_nonneg_left h4 (by positivity)
    _ ≤ μ B ε 0 := by
        rw [div_le_iff₀ hd]
        nlinarith

lemma sum_μ_regroup (M : ℕ) :
    ∑ l ∈ range M, μ B ε l = ∑ i ∈ range (L B * M), f ε i := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [Finset.sum_range_succ, ih, show L B * (M + 1) = L B * M + L B by ring,
      Finset.sum_range_add]
    rfl

lemma f_le_c₁ (i : ℕ) : f ε i ≤ c₁ * z₁ ^ i := by
  rw [f_eq_h]
  have hr : r ^ E ε i ≤ 1 := pow_le_one₀ r_pos.le r_lt_one.le
  have hq : q ^ i.choose 2 ≤ 1 := pow_le_one₀ q_pos.le q_lt_one.le
  have hh1 := hh_lt_c₁ i
  have hhp := hh_pos i
  have hz : 0 < z₁ ^ i := pow_pos z₁_pos i
  have hr0 : 0 < r ^ E ε i := pow_pos r_pos _
  have hq0 : 0 < q ^ i.choose 2 := pow_pos q_pos _
  calc r ^ E ε i * q ^ i.choose 2 * z₁ ^ i * hh i ≤ 1 * 1 * z₁ ^ i * c₁ := by
        apply mul_le_mul (mul_le_mul (mul_le_mul hr hq hq0.le (by norm_num)) le_rfl hz.le
          (by norm_num)) hh1.le hhp.le (by positivity)
    _ = c₁ * z₁ ^ i := by ring

lemma sum_f_le (N : ℕ) : ∑ i ∈ range N, f ε i ≤ 29 := by
  have h1 : ∑ i ∈ range N, f ε i ≤ ∑ i ∈ range N, c₁ * z₁ ^ i :=
    Finset.sum_le_sum (fun i _ => f_le_c₁ ε i)
  have hz := z₁_small
  have hz0 := z₁_pos
  have hg := geom_sum_mul_neg z₁ N
  have hp : 0 ≤ z₁ ^ N := by positivity
  have hs : ∑ i ∈ range N, z₁ ^ i ≤ 1 / (1 - z₁) := by
    rw [le_div_iff₀ (by linarith)]; linarith
  have hc : c₁ ≤ 27 := by unfold c₁; norm_num
  have hs2 : 1 / (1 - z₁) ≤ 20 / 19 := by
    rw [div_le_div_iff₀ (by linarith) (by norm_num)]; linarith
  rw [← Finset.mul_sum] at h1
  have hsum0 : 0 ≤ ∑ i ∈ range N, z₁ ^ i := Finset.sum_nonneg (fun i _ => by positivity)
  have : c₁ * ∑ i ∈ range N, z₁ ^ i ≤ 27 * (20 / 19) := by
    calc c₁ * ∑ i ∈ range N, z₁ ^ i ≤ 27 * ∑ i ∈ range N, z₁ ^ i :=
          mul_le_mul_of_nonneg_right hc hsum0
      _ ≤ 27 * (20 / 19) := by nlinarith
  linarith

lemma head_le (n j : ℕ) : head B ε n j ≤ 29 := by
  unfold head
  rw [sum_μ_regroup B ε]
  exact sum_f_le ε _

lemma head_nonneg (n j : ℕ) : 0 ≤ head B ε n j := by
  unfold head
  exact Finset.sum_nonneg (fun l _ => (μ_pos B ε l).le)

lemma colV_bounds (n j : ℕ) : 35 ≤ colV B ε n j ∧ colV B ε n j ≤ 63 := by
  unfold colV
  have h1 := head_nonneg B ε n j
  have h2 := head_le B ε n j
  have hr : 16 * r ^ 7 ≤ 94 / 100 := by unfold r; norm_num
  have hr0 : 0 ≤ 16 * r ^ 7 := by have := r_pos; positivity
  constructor
  · nlinarith
  · have : 16 * r ^ 7 * head B ε n j ≤ 94 / 100 * 29 :=
      mul_le_mul hr h2 h1 (by norm_num)
    linarith

lemma W_bounds (n j : ℕ) : 62 ≤ W B ε n j ∧ W B ε n j ≤ 90 := by
  have := colV_bounds B ε n j
  unfold W
  rw [abs_of_pos (by norm_num : (0 : ℚ) < 27), abs_of_pos (by linarith)]
  constructor <;> linarith

end RealBounds

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Pivot

variable {ν : ℕ → ℝ} {k : ℕ}

lemma Asym_coercive (N : ℕ) (hN : 2 ≤ N) (hpos : ∀ i, 0 < ν i)
    (hlc : ∀ i, ν i * ν (i + 2) ≤ αR * ν (i + 1) ^ 2) (hk : 1 ≤ k) (z : Fin N → ℝ) :
    (1 / 40) * (z ⬝ᵥ z) ≤ z ⬝ᵥ (toepM N (Asym ν k) *ᵥ z) := by
  have hα0 := αR_pos.le
  have hα1 : αR < 1 := by have := αR_lt; linarith
  apply coercive_toep N hN (Asym ν k) (Asym_zero hpos) (Asym_nonneg hpos)
    (1 / 2 + 2 * αR) (αR / 4 + 4 * αR ^ 3)
    ((αR ^ 3 / 8) / (1 - αR ^ 3 / 2) + (8 * αR ^ 6) / (1 - 2 * αR ^ 4))
  · have h1 := Ap_le αR hα0 hpos hlc hk 1
    have h2 := Am_le αR hα0 hpos hlc hk 1
    have e1 : (1 + 1).choose 2 = 1 := by decide
    have e2 : (1 : ℕ).choose 2 = 0 := by decide
    rw [e1] at h1; rw [e2] at h2
    have := Asym_pos_nat (ν := ν) (k := k) 1
    have h3 := Asym_neg_nat (ν := ν) (k := k) 1 le_rfl
    simp only [Nat.cast_one] at this h3
    rw [this, h3]
    norm_num at h1 h2 ⊢
    linarith
  · have h1 := Ap_le αR hα0 hpos hlc hk 2
    have h2 := Am_le αR hα0 hpos hlc hk 2
    have e1 : (2 + 1).choose 2 = 3 := by decide
    have e2 : (2 : ℕ).choose 2 = 1 := by decide
    rw [e1] at h1; rw [e2] at h2
    have := Asym_pos_nat (ν := ν) (k := k) 2
    have h3 := Asym_neg_nat (ν := ν) (k := k) 2 (by norm_num)
    simp only [Nat.cast_ofNat] at this h3
    rw [this, h3]
    norm_num at h1 h2 ⊢
    linarith
  · exact Asym_tail_le hpos hlc hk N
  · unfold αR; norm_num
  · unfold αR; norm_num

lemma Ap_sq_sum_le (hpos : ∀ i, 0 < ν i) (hlc : ∀ i, ν i * ν (i + 2) ≤ αR * ν (i + 1) ^ 2)
    (hk : 1 ≤ k) (s n : ℕ) (hs : 1 ≤ s) :
    ∑ i ∈ range n, Ap ν k (i + s) ^ 2 ≤ 1 := by
  have hα0 := αR_pos.le
  have hα1 : αR < 1 := by have := αR_lt; linarith
  have h2α : 2 * αR < 1 / 2 := by unfold αR; norm_num
  have hb : ∀ h : ℕ, 1 ≤ h → Ap ν k h ≤ (2 * αR) ^ h := by
    intro h hh
    have := Ap_le αR hα0 hpos hlc hk h
    have e : h ≤ (h + 1).choose 2 := by
      have := two_mul_choose_two h
      have := two_mul_choose_two (h + 1)
      nlinarith [Nat.choose_succ_succ h 1]
    calc Ap ν k h ≤ 2 ^ h * αR ^ ((h + 1).choose 2) := this
      _ ≤ 2 ^ h * αR ^ h := mul_le_mul_of_nonneg_left
          (pow_le_pow_of_le_one hα0 hα1.le e) (by positivity)
      _ = (2 * αR) ^ h := by rw [mul_pow]
  have hsq : ∀ i : ℕ, Ap ν k (i + s) ^ 2 ≤ ((2 * αR) ^ 2) ^ (i + s) := by
    intro i
    calc Ap ν k (i + s) ^ 2 ≤ ((2 * αR) ^ (i + s)) ^ 2 :=
          pow_le_pow_left₀ (Ap_nonneg hpos _) (hb _ (by omega)) 2
      _ = ((2 * αR) ^ 2) ^ (i + s) := by rw [← pow_mul, ← pow_mul, mul_comm (i + s) 2]
  have hq : (2 * αR) ^ 2 < 1 / 4 := by nlinarith [mul_pos αR_pos αR_pos]
  calc ∑ i ∈ range n, Ap ν k (i + s) ^ 2 ≤ ∑ i ∈ range n, ((2 * αR) ^ 2) ^ (i + s) :=
        Finset.sum_le_sum (fun i _ => hsq i)
    _ = ((2 * αR) ^ 2) ^ s * ∑ i ∈ range n, ((2 * αR) ^ 2) ^ i := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl (fun i _ => by rw [pow_add, mul_comm])
    _ ≤ (1 / 4) * (4 / 3) := by
        have hg := geom_sum_mul_neg ((2 * αR) ^ 2) n
        have hp : 0 ≤ ((2 * αR) ^ 2) ^ n := by positivity
        have hs1 : ∑ i ∈ range n, ((2 * αR) ^ 2) ^ i ≤ 4 / 3 := by
          have : ∑ i ∈ range n, ((2 * αR) ^ 2) ^ i ≤ 1 / (1 - (2 * αR) ^ 2) := by
            rw [le_div_iff₀ (by linarith)]; linarith
          calc _ ≤ _ := this
            _ ≤ 4 / 3 := by rw [div_le_iff₀ (by linarith)]; nlinarith [mul_pos αR_pos αR_pos]
        have h0 : 0 ≤ ∑ i ∈ range n, ((2 * αR) ^ 2) ^ i :=
          Finset.sum_nonneg (fun i _ => by positivity)
        have hps : ((2 * αR) ^ 2) ^ s ≤ 1 / 4 := by
          calc ((2 * αR) ^ 2) ^ s ≤ ((2 * αR) ^ 2) ^ 1 :=
                pow_le_pow_of_le_one (by positivity) (by linarith) hs
            _ ≤ 1 / 4 := by rw [pow_one]; exact hq.le
        exact mul_le_mul hps hs1 h0 (by norm_num)
    _ ≤ 1 := by norm_num

end Pivot

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Pivot2

variable {ν : ℕ → ℝ} {k : ℕ}

lemma pivot_bound_real (N : ℕ) (hN2 : 2 ≤ N) (hNk : N ≤ k + 1) (hpos : ∀ i, 0 < ν i)
    (hlc : ∀ i, ν i * ν (i + 2) ≤ αR * ν (i + 1) ^ 2) (hk : 1 ≤ k) (hell1 : ell ν k ≤ 1)
    (s : ℕ) (hs : 1 ≤ s) (p : Fin N → ℝ)
    (hyp : ∀ i : Fin N, ∑ c : Fin N, ν (k + (i : ℕ) - (c : ℕ)) * p c = -ν (k + (i : ℕ) + s)) :
    ∑ c, |p c| ≤ 40 * N * ell ν k ^ s := by
  have hl := ell_pos (k := k) hpos
  have hνk := hpos k
  set e := ell ν k with he
  set q : Fin N → ℝ := fun c => p c / e ^ (c : ℕ) with hq
  -- the normalized system
  have hsys : toepM N (Asym ν k) *ᵥ q = fun i : Fin N => -(e ^ s * Ap ν k ((i : ℕ) + s)) := by
    funext i
    have h1 := hyp i
    have hent : ∀ c : Fin N, ν (k + (i : ℕ) - (c : ℕ)) * p c =
        ν k * e ^ (i : ℕ) * (Asym ν k ((i : ℕ) - (c : ℕ)) * q c) := by
      intro c
      rw [entry_eq hpos N hNk i c i.2 c.2]
      simp only [hq, ← he]
      field_simp
    rw [Finset.sum_congr rfl (fun c _ => hent c), ← Finset.mul_sum] at h1
    have hAp : ν (k + (i : ℕ) + s) = ν k * e ^ ((i : ℕ) + s) * Ap ν k ((i : ℕ) + s) := by
      unfold Ap
      rw [show k + ((i : ℕ) + s) = k + (i : ℕ) + s by ring]
      simp only [← he]
      field_simp
    rw [hAp] at h1
    have hne : ν k * e ^ (i : ℕ) ≠ 0 := by positivity
    have h2 : ∑ c : Fin N, Asym ν k ((i : ℕ) - (c : ℕ)) * q c = -(e ^ s * Ap ν k ((i : ℕ) + s)) := by
      apply mul_left_cancel₀ hne
      rw [h1, pow_add]; ring
    simpa [mulVec, dotProduct, toepM] using h2
  -- coercivity
  have hco := Asym_coercive N hN2 hpos hlc hk q
  rw [hsys] at hco
  have hww : (fun i : Fin N => -(e ^ s * Ap ν k ((i : ℕ) + s))) ⬝ᵥ
      (fun i : Fin N => -(e ^ s * Ap ν k ((i : ℕ) + s))) ≤ e ^ (2 * s) := by
    have : (fun i : Fin N => -(e ^ s * Ap ν k ((i : ℕ) + s))) ⬝ᵥ
        (fun i : Fin N => -(e ^ s * Ap ν k ((i : ℕ) + s))) =
        e ^ (2 * s) * ∑ i ∈ range N, Ap ν k (i + s) ^ 2 := by
      simp only [dotProduct, neg_mul_neg]
      rw [← Fin.sum_univ_eq_sum_range (fun i => Ap ν k (i + s) ^ 2) N, Finset.mul_sum]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      rw [pow_mul']; ring
    rw [this]
    have := Ap_sq_sum_le (ν := ν) (k := k) hpos hlc hk s N hs
    have hp : 0 ≤ e ^ (2 * s) := by positivity
    nlinarith
  have hcs := dot_cs q (fun i : Fin N => -(e ^ s * Ap ν k ((i : ℕ) + s)))
  have hqq := dot_self_nonneg' q
  have hqq2 : q ⬝ᵥ q ≤ 1600 * e ^ (2 * s) := by
    set w := (fun i : Fin N => -(e ^ s * Ap ν k ((i : ℕ) + s))) with hw
    have hw0 := dot_self_nonneg' w
    by_cases h0 : q ⬝ᵥ q = 0
    · rw [h0]; positivity
    · have hpos' : 0 < q ⬝ᵥ q := lt_of_le_of_ne hqq (Ne.symm h0)
      have hd : 0 < q ⬝ᵥ w := by nlinarith
      have : (1 / 40 * (q ⬝ᵥ q)) ^ 2 ≤ (q ⬝ᵥ w) ^ 2 :=
        pow_le_pow_left₀ (by positivity) hco 2
      nlinarith
  -- componentwise
  have hqc : ∀ c : Fin N, |q c| ≤ 40 * e ^ s := by
    intro c
    have h1 : q c ^ 2 ≤ q ⬝ᵥ q := by
      unfold dotProduct
      calc q c ^ 2 = q c * q c := sq _
        _ ≤ ∑ i, q i * q i :=
          Finset.single_le_sum (f := fun i => q i * q i) (fun i _ => mul_self_nonneg _) (Finset.mem_univ c)
    have h2 : q c ^ 2 ≤ (40 * e ^ s) ^ 2 := by
      calc q c ^ 2 ≤ 1600 * e ^ (2 * s) := h1.trans hqq2
        _ = (40 * e ^ s) ^ 2 := by rw [mul_pow, pow_mul']; ring
    exact abs_le_of_sq_le_sq h2 (by positivity)
  calc ∑ c, |p c| ≤ ∑ _c : Fin N, 40 * e ^ s := by
        refine Finset.sum_le_sum (fun c _ => ?_)
        have : p c = q c * e ^ (c : ℕ) := by simp only [hq]; field_simp
        rw [this, abs_mul, abs_of_pos (pow_pos hl _)]
        have : e ^ (c : ℕ) ≤ 1 := pow_le_one₀ hl.le hell1
        calc |q c| * e ^ (c : ℕ) ≤ |q c| * 1 := mul_le_mul_of_nonneg_left this (abs_nonneg _)
          _ = |q c| := by ring
          _ ≤ _ := hqc c
    _ = 40 * N * e ^ s := by simp; ring

end Pivot2

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Pivot3

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- The real sequence `ν_i = μ_i`. -/
noncomputable def νR : ℕ → ℝ := fun i => ((μ B ε i : ℚ) : ℝ)

lemma νR_pos (i : ℕ) : 0 < νR B ε i := by
  unfold νR; exact_mod_cast μ_pos B ε i

lemma νR_lc (hε : ∀ i, ε i ≤ B) (i : ℕ) :
    νR B ε i * νR B ε (i + 2) ≤ αR * νR B ε (i + 1) ^ 2 := by
  have hα : ((α : ℚ) : ℝ) = αR := by unfold α αR; norm_num
  have := μ_logconc B ε hε i
  have h2 : ((μ B ε i * μ B ε (i + 2) : ℚ) : ℝ) ≤ ((α * μ B ε (i + 1) ^ 2 : ℚ) : ℝ) := by
    exact_mod_cast this
  push_cast at h2
  rw [hα] at h2
  exact h2

lemma ell_le (hε : ∀ i, ε i ≤ B) (k : ℕ) (hk : 1 ≤ k) :
    ell (νR B ε) k ≤ αR ^ (k - 1) / 2 := by
  have hα0 := αR_pos.le
  rw [ell_eq hk]
  have h1 := tr_pow_le αR hα0 (νR_pos B ε) (νR_lc B ε hε) 0 (k - 1)
  rw [zero_add] at h1
  have h2 : tr (νR B ε) 0 ≤ 1 := by
    unfold tr
    rw [div_le_one (νR_pos B ε 0)]
    have := μ_one_le B ε hε
    unfold νR
    simpa using (by exact_mod_cast this : ((μ B ε 1 : ℚ) : ℝ) ≤ ((μ B ε 0 : ℚ) : ℝ))
  have h3 : 0 ≤ αR ^ (k - 1) := by positivity
  calc tr (νR B ε) (k - 1) / 2 ≤ (αR ^ (k - 1) * tr (νR B ε) 0) / 2 := by linarith
    _ ≤ αR ^ (k - 1) / 2 := by nlinarith

lemma Pm_mulVec_pivSol (hdet : (Pm B ε n).det ≠ 0) (x y : ℚ) :
    Pm B ε n *ᵥ pivSol B ε n x y = -(x • uvec B ε n 2 + y • uvec B ε n 1) := by
  unfold pivSol
  rw [mulVec_neg, mulVec_mulVec, Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr hdet), one_mulVec]

lemma pivot_ell1 (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (x y : ℚ) (s : ℕ) (hs : 1 ≤ s)
    (hxy : (x = 1 ∧ y = 0 ∧ s = 2) ∨ (x = 0 ∧ y = 1 ∧ s = 1)) :
    ∑ c, |(pivSol B ε n x y c : ℝ)| ≤ 40 * n * ell (νR B ε) (3 * n) ^ s := by
  have hdet := pm_det_ne B ε n hε hn
  have hk : 1 ≤ 3 * n := by omega
  have hl1 : ell (νR B ε) (3 * n) ≤ 1 := by
    have := ell_le B ε hε (3 * n) hk
    have hα1 : αR < 1 := by have := αR_lt; linarith
    have : αR ^ (3 * n - 1) ≤ 1 := pow_le_one₀ αR_pos.le hα1.le
    linarith [ell_le B ε hε (3 * n) hk]
  apply pivot_bound_real (ν := νR B ε) (k := 3 * n) n hn (by omega) (νR_pos B ε) (νR_lc B ε hε) hk hl1 s hs
  intro i
  have h := congrFun (Pm_mulVec_pivSol B ε n hdet x y) i
  simp only [Matrix.mulVec, dotProduct, Pm, Matrix.of_apply, Pi.neg_apply, Pi.add_apply,
    Pi.smul_apply, smul_eq_mul, uvec] at h
  have h' : ((∑ c : Fin n, μ B ε (3 * n + (i : ℕ) - (c : ℕ)) * pivSol B ε n x y c : ℚ) : ℝ) =
      ((-(x * μ B ε (3 * n + (i : ℕ) + 2) + y * μ B ε (3 * n + (i : ℕ) + 1)) : ℚ) : ℝ) := by
    rw [h]
  push_cast at h'
  rcases hxy with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩
  · simp only [νR]; simpa using h'
  · simp only [νR]; simpa using h'

end Pivot3

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Pivot4

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma n_alpha_bound (n : ℕ) (hn : 2 ≤ n) : 20 * (n : ℝ) * αR ^ (3 * n - 1) ≤ 1 / 25 := by
  have hα0 := αR_pos
  have hα3 : αR ^ 3 ≤ 1 / 50 := by
    have : αR ^ 3 ≤ (1 / 4) ^ 3 := pow_le_pow_left₀ hα0.le αR_lt.le 3
    linarith [show ((1 : ℝ) / 4) ^ 3 ≤ 1 / 50 by norm_num]
  induction n, hn using Nat.le_induction with
  | base => unfold αR; norm_num
  | succ n hn ih =>
    have e : 3 * (n + 1) - 1 = (3 * n - 1) + 3 := by omega
    rw [e, pow_add]
    have hnr : (2 : ℝ) ≤ n := by exact_mod_cast hn
    have hp : 0 ≤ αR ^ (3 * n - 1) := by positivity
    push_cast
    have : ((n : ℝ) + 1) * αR ^ 3 ≤ n := by nlinarith
    nlinarith [mul_nonneg hp (show (0 : ℝ) ≤ n by linarith)]

lemma pivot_sums_small (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    (∑ c, |pivSol B ε n 1 0 c|) ≤ 1 / 25 ∧ (∑ c, |pivSol B ε n 0 1 c|) ≤ 1 / 25 := by
  have hk : 1 ≤ 3 * n := by omega
  have hα1 : αR < 1 := by have := αR_lt; linarith
  have hl := ell_le B ε hε (3 * n) hk
  have hl0 := ell_pos (ν := νR B ε) (k := 3 * n) (νR_pos B ε)
  have hl1 : ell (νR B ε) (3 * n) ≤ 1 := by
    have : αR ^ (3 * n - 1) ≤ 1 := pow_le_one₀ αR_pos.le hα1.le
    linarith
  have hnb := n_alpha_bound n hn
  have hnr : (0 : ℝ) ≤ n := by positivity
  have key : ∀ (x y : ℚ) (s : ℕ), 1 ≤ s → ((x = 1 ∧ y = 0 ∧ s = 2) ∨ (x = 0 ∧ y = 1 ∧ s = 1)) →
      ∑ c, |(pivSol B ε n x y c : ℝ)| ≤ 1 / 25 := by
    intro x y s hs hxy
    have h1 := pivot_ell1 B ε n hε hn x y s hs hxy
    have h2 : ell (νR B ε) (3 * n) ^ s ≤ ell (νR B ε) (3 * n) := by
      calc ell (νR B ε) (3 * n) ^ s ≤ ell (νR B ε) (3 * n) ^ 1 :=
            pow_le_pow_of_le_one hl0.le hl1 hs
        _ = _ := pow_one _
    calc ∑ c, |(pivSol B ε n x y c : ℝ)| ≤ 40 * n * ell (νR B ε) (3 * n) ^ s := h1
      _ ≤ 40 * n * (αR ^ (3 * n - 1) / 2) := by
          apply mul_le_mul_of_nonneg_left (h2.trans hl) (by positivity)
      _ = 20 * (n : ℝ) * αR ^ (3 * n - 1) := by ring
      _ ≤ 1 / 25 := hnb
  constructor
  · have := key 1 0 2 (by norm_num) (Or.inl ⟨rfl, rfl, rfl⟩)
    have h : ((∑ c, |pivSol B ε n 1 0 c| : ℚ) : ℝ) ≤ ((1 / 25 : ℚ) : ℝ) := by
      push_cast; exact this
    exact_mod_cast h
  · have := key 0 1 1 le_rfl (Or.inr ⟨rfl, rfl, rfl⟩)
    have h : ((∑ c, |pivSol B ε n 0 1 c| : ℚ) : ℝ) ≤ ((1 / 25 : ℚ) : ℝ) := by
      push_cast; exact this
    exact_mod_cast h

end Pivot4

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Facts

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma img1_secVec (hn : 2 ≤ n) (x y : ℚ) :
    (img B ε n (secVec B ε n x y)).1 = 27 * (x + y + ∑ c : Fin n, pivSol B ε n x y c) := by
  rw [img_SH, (SH_secVec B ε n hn x y).1]

lemma img2_secVec (hn : 2 ≤ n) (x y : ℚ) :
    (img B ε n (secVec B ε n x y)).2 =
      x * colV B ε n (n - 1) + y * colV B ε n n +
        ∑ c : Fin n, pivSol B ε n x y c * colV B ε n (n + 1 + (c : ℕ)) := by
  rw [img_SH]
  obtain ⟨h1, h2⟩ := SH_secVec B ε n hn x y
  simp only
  rw [h1, h2]
  unfold hseq
  rw [show n - 1 + 0 = n - 1 by omega, show n - 1 + 1 = n by omega]
  have e : ∀ c : Fin n, n - 1 + (2 + (c : ℕ)) = n + 1 + (c : ℕ) := fun c => by omega
  simp only [e]
  have hs : ∑ c : Fin n, pivSol B ε n x y c * colV B ε n (n + 1 + (c : ℕ)) =
      35 * ∑ c : Fin n, pivSol B ε n x y c +
        16 * r ^ 7 * ∑ c : Fin n, pivSol B ε n x y c * head B ε n (n + 1 + (c : ℕ)) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun c _ => by unfold colV; ring)
  rw [hs]
  unfold colV
  ring

lemma vM_bounds (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    24 ≤ (vM B ε n).1 ∧ (vM B ε n).1 ≤ 30 ∧ 0 < (vM B ε n).2 := by
  have hp := (pivot_sums_small B ε n hε hn).1
  have habs : |∑ c : Fin n, pivSol B ε n 1 0 c| ≤ 1 / 25 :=
    (Finset.abs_sum_le_sum_abs _ _).trans hp
  rw [abs_le] at habs
  unfold vM
  refine ⟨?_, ?_, ?_⟩
  · rw [img1_secVec B ε n hn]; linarith [habs.1]
  · rw [img1_secVec B ε n hn]; linarith [habs.2]
  · rw [img2_secVec B ε n hn]
    have hc := colV_bounds B ε n (n - 1)
    have hs : |∑ c : Fin n, pivSol B ε n 1 0 c * colV B ε n (n + 1 + (c : ℕ))| ≤ 63 / 25 := by
      calc _ ≤ ∑ c : Fin n, |pivSol B ε n 1 0 c * colV B ε n (n + 1 + (c : ℕ))| :=
            Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ c : Fin n, |pivSol B ε n 1 0 c| * 63 := by
            refine Finset.sum_le_sum (fun c _ => ?_)
            rw [abs_mul, abs_of_pos (show 0 < colV B ε n (n + 1 + (c : ℕ)) by linarith [(colV_bounds B ε n (n + 1 + (c : ℕ))).1])]
            exact mul_le_mul_of_nonneg_left (colV_bounds B ε n (n + 1 + (c : ℕ))).2 (abs_nonneg _)
        _ = (∑ c : Fin n, |pivSol B ε n 1 0 c|) * 63 := by rw [Finset.sum_mul]
        _ ≤ 1 / 25 * 63 := mul_le_mul_of_nonneg_right hp (by norm_num)
        _ = 63 / 25 := by norm_num
    rw [abs_le] at hs
    simp only [mul_one, zero_mul, add_zero]
    linarith [hs.1]

lemma v0_bounds (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    24 ≤ (v0 B ε n).1 ∧ (v0 B ε n).1 ≤ 30 ∧ 0 < (v0 B ε n).2 := by
  have hp := (pivot_sums_small B ε n hε hn).2
  have habs : |∑ c : Fin n, pivSol B ε n 0 1 c| ≤ 1 / 25 :=
    (Finset.abs_sum_le_sum_abs _ _).trans hp
  rw [abs_le] at habs
  unfold v0
  refine ⟨?_, ?_, ?_⟩
  · rw [img1_secVec B ε n hn]; linarith [habs.1]
  · rw [img1_secVec B ε n hn]; linarith [habs.2]
  · rw [img2_secVec B ε n hn]
    have hc := colV_bounds B ε n n
    have hs : |∑ c : Fin n, pivSol B ε n 0 1 c * colV B ε n (n + 1 + (c : ℕ))| ≤ 63 / 25 := by
      calc _ ≤ ∑ c : Fin n, |pivSol B ε n 0 1 c * colV B ε n (n + 1 + (c : ℕ))| :=
            Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ c : Fin n, |pivSol B ε n 0 1 c| * 63 := by
            refine Finset.sum_le_sum (fun c _ => ?_)
            rw [abs_mul, abs_of_pos (show 0 < colV B ε n (n + 1 + (c : ℕ)) by linarith [(colV_bounds B ε n (n + 1 + (c : ℕ))).1])]
            exact mul_le_mul_of_nonneg_left (colV_bounds B ε n (n + 1 + (c : ℕ))).2 (abs_nonneg _)
        _ = (∑ c : Fin n, |pivSol B ε n 0 1 c|) * 63 := by rw [Finset.sum_mul]
        _ ≤ 1 / 25 * 63 := mul_le_mul_of_nonneg_right hp (by norm_num)
        _ = 63 / 25 := by norm_num
    rw [abs_le] at hs
    simp only [mul_one, zero_mul, zero_add]
    linarith [hs.1]

end Facts

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Price

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma price_secVec_eq (hn : 2 ≤ n) (x y : ℚ) :
    price B ε n (secVec B ε n x y) = W B ε n (n - 1) * |x| + W B ε n n * |y| +
      ∑ c : Fin n, W B ε n (n + 1 + (c : ℕ)) * |pivSol B ε n x y c| := by
  unfold price
  have hz : ∀ j ∈ range (n - 1), W B ε n j * |secVec B ε n x y j| = 0 := by
    intro j hj
    have := Finset.mem_range.mp hj
    have h1 : j ≠ n - 1 := by omega
    have h2 : j ≠ n := by omega
    have h3 : ¬ (n + 1 ≤ j ∧ j ≤ 2 * n) := by omega
    simp only [secVec, h1, h2, if_false, dif_neg h3, abs_zero, mul_zero]
  have hp : ∀ c ∈ range n, W B ε n (n + 1 + c) * |secVec B ε n x y (n + 1 + c)| =
      W B ε n (n + 1 + c) * |(if h : c < n then pivSol B ε n x y ⟨c, h⟩ else 0)| := by
    intro c hc
    have hc' := Finset.mem_range.mp hc
    have := congrFun (pvec_secVec B ε n hn x y) ⟨c, hc'⟩
    rw [dif_pos hc']
    simp only [pvec] at this
    rw [this]
  rw [sum_split n hn (fun j => W B ε n j * |secVec B ε n x y j|), Finset.sum_eq_zero hz,
    secVec_free1 B ε n hn, secVec_free0 B ε n hn, Finset.sum_congr rfl hp]
  have := sum_piv n (fun c => |pivSol B ε n x y c|) (fun c => W B ε n (n + 1 + c))
  have e : ∀ c ∈ range n, W B ε n (n + 1 + c) * |(if h : c < n then pivSol B ε n x y ⟨c, h⟩ else 0)| =
      (if h : c < n then |pivSol B ε n x y ⟨c, h⟩| else 0) * W B ε n (n + 1 + c) := by
    intro c hc
    have := Finset.mem_range.mp hc
    simp only [dif_pos this]; ring
  rw [Finset.sum_congr rfl e, this]
  simp only [zero_add]
  rw [Finset.sum_congr rfl (fun c _ => mul_comm _ _)]

lemma price_secVec_bounds (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (x y : ℚ) :
    62 * (|x| + |y|) ≤ price B ε n (secVec B ε n x y) ∧
      price B ε n (secVec B ε n x y) ≤ 94 * (|x| + |y|) := by
  rw [price_secVec_eq B ε n hn]
  have hW0 := W_bounds B ε n (n - 1)
  have hW1 := W_bounds B ε n n
  have hWc : ∀ c : Fin n, 62 ≤ W B ε n (n + 1 + (c : ℕ)) ∧ W B ε n (n + 1 + (c : ℕ)) ≤ 90 :=
    fun c => W_bounds B ε n _
  have hlow : 0 ≤ ∑ c : Fin n, W B ε n (n + 1 + (c : ℕ)) * |pivSol B ε n x y c| :=
    Finset.sum_nonneg (fun c _ => mul_nonneg (by linarith [(hWc c).1]) (abs_nonneg _))
  have hx := abs_nonneg x; have hy := abs_nonneg y
  obtain ⟨hp1, hp2⟩ := pivot_sums_small B ε n hε hn
  have hup : ∑ c : Fin n, W B ε n (n + 1 + (c : ℕ)) * |pivSol B ε n x y c| ≤
      90 * ((|x| + |y|) / 25) := by
    calc _ ≤ ∑ c : Fin n, 90 * (|x| * |pivSol B ε n 1 0 c| + |y| * |pivSol B ε n 0 1 c|) := by
          refine Finset.sum_le_sum (fun c _ => ?_)
          have hl : |pivSol B ε n x y c| ≤ |x| * |pivSol B ε n 1 0 c| + |y| * |pivSol B ε n 0 1 c| := by
            rw [show pivSol B ε n x y c = x * pivSol B ε n 1 0 c + y * pivSol B ε n 0 1 c by
              rw [pivSol_lin B ε n x y]; simp]
            calc _ ≤ |x * pivSol B ε n 1 0 c| + |y * pivSol B ε n 0 1 c| := abs_add_le _ _
              _ = _ := by rw [abs_mul, abs_mul]
          exact mul_le_mul (hWc c).2 hl (abs_nonneg _) (by norm_num)
      _ = 90 * (|x| * ∑ c : Fin n, |pivSol B ε n 1 0 c| + |y| * ∑ c : Fin n, |pivSol B ε n 0 1 c|) := by
          rw [← Finset.mul_sum, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
      _ ≤ 90 * (|x| * (1 / 25) + |y| * (1 / 25)) := by
          apply mul_le_mul_of_nonneg_left _ (by norm_num)
          exact add_le_add (mul_le_mul_of_nonneg_left hp1 hx) (mul_le_mul_of_nonneg_left hp2 hy)
      _ = 90 * ((|x| + |y|) / 25) := by ring
  constructor
  · nlinarith [mul_le_mul_of_nonneg_right hW0.1 hx, mul_le_mul_of_nonneg_right hW1.1 hy]
  · nlinarith [mul_le_mul_of_nonneg_right hW0.2 hx, mul_le_mul_of_nonneg_right hW1.2 hy]

end Price

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Main1

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma bounds_main (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (b : ℕ → ℚ) (hb : IsSection B ε n b) :
    2 * (|(img B ε n b).1| + |(img B ε n b).2 - beta (vM B ε n) * (img B ε n b).1| /
        |tau (vM B ε n) (v0 B ε n)|) ≤ price B ε n b ∧
      price B ε n b ≤ 250 * (|(img B ε n b).1| + |(img B ε n b).2 - beta (vM B ε n) * (img B ε n b).1| /
        |tau (vM B ε n) (v0 B ε n)|) := by
  have hdet := pm_det_ne B ε n hε hn
  have hD := D_ne_zero B ε n hε hn
  obtain ⟨ha1, ha1', ha2⟩ := vM_bounds B ε n hε hn
  obtain ⟨hb1, hb1', hb2⟩ := v0_bounds B ε n hε hn
  have hbe := section_eq_secVec B ε n hn hdet b hb
  set x := b (n - 1) with hx
  set y := b n with hy
  have himg := img_secVec' B ε n hn x y
  rw [hbe]
  rw [himg]
  simp only
  have hτ : tau (vM B ε n) (v0 B ε n) ≠ 0 := by
    unfold tau
    exact div_ne_zero hD (by linarith)
  have hVβ : (x * (vM B ε n).2 + y * (v0 B ε n).2) -
      beta (vM B ε n) * (x * (vM B ε n).1 + y * (v0 B ε n).1) = y * tau (vM B ε n) (v0 B ε n) := by
    unfold beta tau
    have : (vM B ε n).1 ≠ 0 := by linarith
    field_simp
    ring
  have hyτ : |y * tau (vM B ε n) (v0 B ε n)| / |tau (vM B ε n) (v0 B ε n)| = |y| := by
    rw [abs_mul, mul_div_assoc, div_self (abs_ne_zero.mpr hτ), mul_one]
  rw [hVβ, hyτ]
  obtain ⟨hp1, hp2⟩ := price_secVec_bounds B ε n hε hn x y
  have hxa := abs_nonneg x; have hya := abs_nonneg y
  -- bounds on |U|
  have hU1 : |x * (vM B ε n).1 + y * (v0 B ε n).1| ≤ 30 * (|x| + |y|) := by
    calc _ ≤ |x * (vM B ε n).1| + |y * (v0 B ε n).1| := abs_add_le _ _
      _ = |x| * (vM B ε n).1 + |y| * (v0 B ε n).1 := by
          rw [abs_mul, abs_mul, abs_of_pos (by linarith : 0 < (vM B ε n).1),
            abs_of_pos (by linarith : 0 < (v0 B ε n).1)]
      _ ≤ 30 * (|x| + |y|) := by nlinarith
  have hU2 : |x| * 24 ≤ |x * (vM B ε n).1 + y * (v0 B ε n).1| + 30 * |y| := by
    have : x * (vM B ε n).1 = (x * (vM B ε n).1 + y * (v0 B ε n).1) - y * (v0 B ε n).1 := by ring
    have h1 : |x * (vM B ε n).1| ≤ |x * (vM B ε n).1 + y * (v0 B ε n).1| + |y * (v0 B ε n).1| := by
      have h := abs_add_le (x * (vM B ε n).1 + y * (v0 B ε n).1) (-(y * (v0 B ε n).1))
      rw [abs_neg, ← sub_eq_add_neg, ← this] at h
      exact h
    rw [abs_mul, abs_mul, abs_of_pos (by linarith : 0 < (vM B ε n).1),
      abs_of_pos (by linarith : 0 < (v0 B ε n).1)] at h1
    nlinarith
  have hUn := abs_nonneg (x * (vM B ε n).1 + y * (v0 B ε n).1)
  constructor
  · linarith
  · linarith

end Main1

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section MinorVal

variable (a : ℕ → ℤ) (hconv : ∀ i, a (i + 1) - a i < a (i + 2) - a (i + 1))

/-- Tangent line at `κ` with the right slope: `a x ≥ a κ + (a(κ+1) - a κ)(x - κ)`. -/
lemma tangent_right (hconv : ∀ i, a (i + 1) - a i < a (i + 2) - a (i + 1)) (κ x : ℕ) :
    a κ + (a (κ + 1) - a κ) * ((x : ℤ) - κ) ≤ a x := by
  rcases le_or_gt κ x with h | h
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    have := a_ge_pos a hconv κ d
    push_cast
    have e : ((κ : ℤ) + d - κ) = d := by ring
    rw [e]; linarith
  · rcases Nat.eq_zero_or_pos κ with h0 | h0
    · omega
    · have hd : κ - x ≤ κ := by omega
      have h1 := a_ge_neg a hconv κ (κ - x) h0 hd
      rw [show κ - (κ - x) = x by omega] at h1
      have hs : a κ - a (κ - 1) ≤ a (κ + 1) - a κ := by
        have := hconv (κ - 1)
        rw [show κ - 1 + 1 = κ by omega, show κ - 1 + 2 = κ + 1 by omega] at this
        linarith
      have hc : (((κ - x : ℕ) : ℤ)) = κ - x := by push_cast [Nat.cast_sub h.le]; ring
      have hnn : (0 : ℤ) ≤ ((κ - x : ℕ) : ℤ) := by positivity
      rw [hc] at h1 hnn
      nlinarith

end MinorVal

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section MinorVal2

lemma det_norm_le {ι : Type} [Fintype ι] [DecidableEq ι] (a : ℕ → ℤ)
    (hconv : ∀ i, a (i + 1) - a i < a (i + 2) - a (i + 1)) (μ' : ℕ → ℚ)
    (hμ : ∀ i, μ' i ≠ 0 ∧ padicValRat 2 (μ' i) = a i) (R C : ι → ℤ)
    (hRC : ∀ i j, 0 ≤ R i - C j) (κ : ℕ) :
    padicNorm 2 (Matrix.det (Matrix.of fun i j : ι => μ' (R i - C j).toNat)) ≤
      (2 : ℚ) ^ (-((Fintype.card ι : ℤ) * a κ + (a (κ + 1) - a κ) *
        (∑ i, R i - ∑ j, C j - (Fintype.card ι : ℤ) * κ))) := by
  have hnorm : ∀ i, padicNorm 2 (μ' i) = (2 : ℚ) ^ (-(a i)) := by
    intro i
    rw [padicNorm.eq_zpow_of_nonzero (hμ i).1, (hμ i).2]
    simp
  rw [Matrix.det_apply]
  apply padicNorm.sum_le' _ (by positivity)
  intro σ _
  have h1 : padicNorm 2 (Equiv.Perm.sign σ • ∏ i : ι, Matrix.of (fun i j : ι => μ' (R i - C j).toNat) (σ i) i) =
      padicNorm 2 (∏ i : ι, Matrix.of (fun i j : ι => μ' (R i - C j).toNat) (σ i) i) := by
    rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h
    · rw [h]; simp
    · rw [h]; simp [padicNorm.neg]
  rw [h1, IsAbsoluteValue.map_prod (padicNorm 2)]
  simp only [Matrix.of_apply, hnorm]
  rw [prod_zpow_two]
  apply zpow_le_zpow_right₀ (by norm_num)
  rw [Finset.sum_neg_distrib, neg_le_neg_iff]
  set s := a (κ + 1) - a κ with hs
  have key : ∀ i : ι, a κ + s * (R (σ i) - C i - κ) ≤ a (R (σ i) - C i).toNat := by
    intro i
    have := tangent_right a hconv κ (R (σ i) - C i).toNat
    have e : (((R (σ i) - C i).toNat : ℕ) : ℤ) = R (σ i) - C i := Int.toNat_of_nonneg (hRC _ _)
    rw [e] at this
    exact this
  calc (Fintype.card ι : ℤ) * a κ + s * (∑ i, R i - ∑ j, C j - (Fintype.card ι : ℤ) * κ)
      = ∑ i : ι, (a κ + s * (R (σ i) - C i - κ)) := by
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_sub_distrib]
        have : ∑ i : ι, R (σ i) = ∑ i, R i := Equiv.sum_comp σ R
        simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, this]
    _ ≤ ∑ i : ι, a (R (σ i) - C i).toNat := Finset.sum_le_sum (fun i _ => key i)

end MinorVal2

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Bordered

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma a_conv_hyp (hε : ∀ i, ε i ≤ B) :
    ∀ i, (a B ε (i + 1) : ℤ) - a B ε i < (a B ε (i + 2) : ℤ) - a B ε (i + 1) :=
  fun i => a_strict_convex B ε hε i

lemma μ_hyp (i : ℕ) : μ B ε i ≠ 0 ∧ padicValRat 2 (μ B ε i) = ((a B ε i : ℕ) : ℤ) :=
  ⟨(μ_pos B ε i).ne', v2_μ B ε i⟩

lemma padicNorm_T (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    padicNorm 2 (T B ε n (3 * n)) = (2 : ℚ) ^ (-((n : ℤ) * a B ε (3 * n))) := by
  rw [padicNorm.eq_zpow_of_nonzero (T_ne_zero B ε hε n (3 * n) (by omega) (by omega)),
    v2_T B ε hε n (3 * n) (by omega) (by omega)]
  simp

/-- Offsets of the bordered matrix. -/
def Rb (u : ℕ) : Fin 1 ⊕ Fin n → ℤ
  | Sum.inl _ => (4 * n + 1 + u : ℕ)
  | Sum.inr i => (4 * n + 1 + (i : ℕ) : ℕ)

def Cb (f : ℕ) : Fin 1 ⊕ Fin n → ℤ
  | Sum.inl _ => (f : ℤ)
  | Sum.inr c => ((n + 1 + (c : ℕ) : ℕ) : ℤ)

/-- The bordered matrix `[[a, r], [u, P]]`. -/
noncomputable def bordered (f u : ℕ) : Matrix (Fin 1 ⊕ Fin n) (Fin 1 ⊕ Fin n) ℚ :=
  Matrix.of fun i j => μ B ε ((Rb n u i - Cb n f j).toNat)

lemma bordered_eq (f : ℕ) (hf : f ≤ n) (u : ℕ) :
    bordered B ε n f u = Matrix.fromBlocks
      (Matrix.of fun (_ : Fin 1) (_ : Fin 1) => μ B ε (4 * n + 1 + u - f))
      (Matrix.of fun (_ : Fin 1) (c : Fin n) => μ B ε (3 * n + u - (c : ℕ)))
      (Matrix.of fun (i : Fin n) (_ : Fin 1) => μ B ε (4 * n + (i : ℕ) + 1 - f)) (Pm B ε n) := by
  ext i j
  rcases i with i | i <;> rcases j with j | j
  · simp only [bordered, Matrix.of_apply, Matrix.fromBlocks_apply₁₁, Rb, Cb]
    congr 1; omega
  · simp only [bordered, Matrix.of_apply, Matrix.fromBlocks_apply₁₂, Rb, Cb]
    have := j.2
    congr 1; omega
  · simp only [bordered, Matrix.of_apply, Matrix.fromBlocks_apply₂₁, Rb, Cb]
    have := i.2
    congr 1; omega
  · simp only [bordered, Matrix.of_apply, Matrix.fromBlocks_apply₂₂, Rb, Cb, Pm]
    have := i.2; have := j.2
    congr 1; omega

end Bordered

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Bordered2

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- The Schur complement scalar. -/
noncomputable def sigmaS (f u : ℕ) : ℚ :=
  μ B ε (4 * n + 1 + u - f) -
    ∑ c : Fin n, μ B ε (3 * n + u - (c : ℕ)) *
      ((Pm B ε n)⁻¹ *ᵥ (fun i : Fin n => μ B ε (4 * n + (i : ℕ) + 1 - f))) c

lemma bordered_det (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (f : ℕ) (hf : f ≤ n) (u : ℕ) :
    (bordered B ε n f u).det = (Pm B ε n).det * sigmaS B ε n f u := by
  have hdet := pm_det_ne B ε n hε hn
  haveI : Invertible (Pm B ε n) := Matrix.invertibleOfIsUnitDet _ (isUnit_iff_ne_zero.mpr hdet)
  rw [bordered_eq B ε n f hf u, Matrix.det_fromBlocks₂₂, Matrix.invOf_eq_nonsing_inv]
  congr 1
  rw [Matrix.det_unique]
  simp only [Matrix.sub_apply, Matrix.of_apply, Matrix.mul_apply, sigmaS, Matrix.mulVec, dotProduct,
    Fintype.sum_unique]
  congr 1
  simp only [Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun c _ => ?_))
  ring

lemma sum_Rb_Cb (f u : ℕ) :
    (∑ i, Rb n u i - ∑ j, Cb n f j - ((Fintype.card (Fin 1 ⊕ Fin n) : ℕ) : ℤ) * ((3 * n + 1 : ℕ) : ℤ)) =
      (u : ℤ) - f := by
  rw [Fintype.sum_sum_type, Fintype.sum_sum_type]
  simp only [Rb, Cb, Finset.univ_unique, Finset.sum_singleton, Fintype.card_sum, Fintype.card_fin,
    Fin.default_eq_zero]
  simp only [Nat.cast_add, Nat.cast_one, Nat.cast_mul, Finset.sum_add_distrib, Finset.sum_const,
    Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Nat.cast_ofNat]
  ring

lemma sigma_norm (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (f u : ℕ) (hf : f ≤ n) (hu : n ≤ u) :
    padicNorm 2 (sigmaS B ε n f u) ≤
      (2 : ℚ) ^ (-(((n + 1 : ℕ) : ℤ) * a B ε (3 * n + 1) - (n : ℤ) * a B ε (3 * n))) := by
  have hdet := pm_det_ne B ε n hε hn
  have hb := det_norm_le (fun i => (a B ε i : ℤ)) (a_conv_hyp B ε hε) (μ B ε) (μ_hyp B ε)
    (Rb n u) (Cb n f) (by
      intro i j
      rcases i with i | i <;> rcases j with j | j <;> simp only [Rb, Cb] <;>
        (have := i.2 <;> have := j.2 <;> push_cast <;> omega)) (3 * n + 1)
  have hb' : padicNorm 2 (bordered B ε n f u).det ≤ (2 : ℚ) ^ (-(((n + 1 : ℕ) : ℤ) * a B ε (3 * n + 1) +
      ((a B ε (3 * n + 1 + 1) : ℤ) - a B ε (3 * n + 1)) * ((u : ℤ) - f))) := by
    have := hb
    rw [sum_Rb_Cb] at this
    refine this.trans (le_of_eq ?_)
    congr 1
    simp only [Fintype.card_sum, Fintype.card_fin, Nat.cast_add, Nat.cast_one]
    ring
  rw [bordered_det B ε n hε hn f hf u, padicNorm.mul, Pm_det, padicNorm_T B ε n hε hn] at hb'
  have hpos : (0 : ℚ) < (2 : ℚ) ^ (-((n : ℤ) * a B ε (3 * n))) := by positivity
  have hs : (0 : ℤ) ≤ ((a B ε (3 * n + 1 + 1) : ℤ) - a B ε (3 * n + 1)) := by
    have := a_mono B ε (show 3 * n + 1 ≤ 3 * n + 1 + 1 by omega); omega
  have hsu : (0 : ℤ) ≤ ((a B ε (3 * n + 1 + 1) : ℤ) - a B ε (3 * n + 1)) * ((u : ℤ) - f) :=
    mul_nonneg hs (by omega)
  rw [← le_div_iff₀' hpos] at hb'
  refine hb'.trans ?_
  rw [← zpow_sub₀ (by norm_num)]
  apply zpow_le_zpow_right₀ (by norm_num)
  push_cast
  linarith

end Bordered2

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Cramer

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma a_succ_gt (i : ℕ) : a B ε i + 1 ≤ a B ε (i + 1) := by
  unfold a
  have h1 : E ε (L B * i) ≤ E ε (L B * (i + 1)) := E_mono ε (Nat.mul_le_mul_left _ (by omega))
  have hL := L_pos B
  have : L B * (i + 1) = L B * i + L B := by ring
  nlinarith

lemma inv_mulVec_apply (hdet : (Pm B ε n).det ≠ 0) (u : Fin n → ℚ) (c : Fin n) :
    ((Pm B ε n)⁻¹ *ᵥ u) c = ((Pm B ε n).updateCol c u).det / (Pm B ε n).det := by
  rw [Matrix.nonsing_inv_apply _ (isUnit_iff_ne_zero.mpr hdet)]
  rw [Matrix.smul_mulVec, ← Matrix.cramer_eq_adjugate_mulVec, Pi.smul_apply, Matrix.cramer_apply,
    smul_eq_mul]
  have : ((↑(isUnit_iff_ne_zero.mpr hdet).unit⁻¹ : ℚˣ) : ℚ) = ((Pm B ε n).det)⁻¹ := by
    simp
  rw [this]; ring

end Cramer

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Cramer2

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma pivot_norm (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (f : ℕ) (hf : f ≤ n) (c : Fin n) :
    padicNorm 2 (((Pm B ε n)⁻¹ *ᵥ (fun i : Fin n => μ B ε (4 * n + (i : ℕ) + 1 - f))) c) ≤ 1 / 2 := by
  have hdet := pm_det_ne B ε n hε hn
  rw [inv_mulVec_apply B ε n hdet, padicNorm.div]
  -- the matrix with a replaced column
  set Rp : Fin n → ℤ := fun i => ((3 * n + (i : ℕ) : ℕ) : ℤ) with hRp
  set Cp : Fin n → ℤ := fun c' => if c' = c then (f : ℤ) - n - 1 else ((c' : ℕ) : ℤ) with hCp
  have hmat : (Pm B ε n).updateCol c (fun i : Fin n => μ B ε (4 * n + (i : ℕ) + 1 - f)) =
      Matrix.of fun i c' : Fin n => μ B ε ((Rp i - Cp c').toNat) := by
    ext i c'
    simp only [Matrix.updateCol_apply, Matrix.of_apply, Pm, hRp, hCp]
    have := i.2; have := c'.2; have := c.2
    by_cases h : c' = c
    · simp only [h, if_true]; congr 1; omega
    · simp only [h, if_false]; congr 1; omega
  have hb := det_norm_le (fun i => (a B ε i : ℤ)) (a_conv_hyp B ε hε) (μ B ε) (μ_hyp B ε) Rp Cp
    (by
      intro i j
      simp only [hRp, hCp]
      have := i.2; have := j.2; have := c.2
      split_ifs <;> push_cast <;> omega) (3 * n)
  rw [← hmat] at hb
  -- the sum of offsets
  have hsum : ∑ i, Rp i - ∑ j, Cp j - ((Fintype.card (Fin n) : ℕ) : ℤ) * ((3 * n : ℕ) : ℤ) =
      (n : ℤ) + 1 + c - f := by
    have h1 : ∑ j, Cp j = ∑ j : Fin n, ((j : ℕ) : ℤ) + (((f : ℤ) - n - 1) - ((c : ℕ) : ℤ)) := by
      have : ∀ j : Fin n, Cp j = ((j : ℕ) : ℤ) + (if j = c then ((f : ℤ) - n - 1) - ((c : ℕ) : ℤ) else 0) := by
        intro j
        simp only [hCp]
        by_cases h : j = c
        · simp [h]
        · simp [h]
      rw [Finset.sum_congr rfl (fun j _ => this j), Finset.sum_add_distrib, Finset.sum_ite_eq']
      simp
    have h2 : ∑ i, Rp i = ((n * (3 * n) : ℕ) : ℤ) + ∑ i : Fin n, ((i : ℕ) : ℤ) := by
      simp only [hRp, Nat.cast_add, Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul]
      push_cast; ring
    rw [h1, h2, Fintype.card_fin]
    push_cast
    ring
  rw [hsum] at hb
  have hs1 : (1 : ℤ) ≤ ((a B ε (3 * n + 1) : ℤ) - a B ε (3 * n)) := by
    have := a_succ_gt B ε (3 * n); omega
  have hk1 : (1 : ℤ) ≤ (n : ℤ) + 1 + c - f := by
    have : f ≤ n := hf; omega
  have hge : (1 : ℤ) ≤ ((a B ε (3 * n + 1) : ℤ) - a B ε (3 * n)) * ((n : ℤ) + 1 + c - f) := by
    nlinarith
  rw [Pm_det, padicNorm_T B ε n hε hn] at *
  have hpos : (0 : ℚ) < (2 : ℚ) ^ (-((n : ℤ) * a B ε (3 * n))) := by positivity
  rw [div_le_iff₀ hpos]
  refine hb.trans ?_
  rw [show (1 / 2 : ℚ) * (2 : ℚ) ^ (-((n : ℤ) * a B ε (3 * n))) =
      (2 : ℚ) ^ (-((n : ℤ) * a B ε (3 * n)) - 1) by
    rw [zpow_sub₀ (by norm_num)]; simp; ring]
  apply zpow_le_zpow_right₀ (by norm_num)
  simp only [Fintype.card_fin]
  linarith

end Cramer2

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix Filter Topology

section Series

variable (B : ℕ) (ε : ℕ → ℕ)

lemma norm_f_le (i : ℕ) : ‖(f ε i : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ i := by
  have h := norm_ratCast_le_of_val (f ε i) (f_pos ε i).ne' i (by
    rw [v2_f]; push_cast; nlinarith [Nat.zero_le (E ε i), Nat.zero_le (i ^ 2)])
  exact h

lemma norm_μ_le (i : ℕ) : ‖(μ B ε i : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ i := by
  have h := norm_ratCast_le_of_val (μ B ε i) (μ_pos B ε i).ne' i (by
    rw [v2_μ]; unfold a
    push_cast
    have hL := L_pos B
    have : (1 : ℤ) ≤ L B := by exact_mod_cast hL
    nlinarith [Nat.zero_le (E ε (L B * i)), Nat.zero_le (i ^ 2)])
  exact h

lemma summable_f : Summable (fun i => (f ε i : ℚ_[2])) := by
  apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
  rw [Nat.cofinite_eq_atTop, tendsto_zero_iff_norm_tendsto_zero]
  exact squeeze_zero (fun j => norm_nonneg _) (fun j => norm_f_le ε j)
    (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num))

lemma summable_μ : Summable (fun i => (μ B ε i : ℚ_[2])) := by
  apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
  rw [Nat.cofinite_eq_atTop, tendsto_zero_iff_norm_tendsto_zero]
  exact squeeze_zero (fun j => norm_nonneg _) (fun j => norm_μ_le B ε j)
    (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num))

lemma tsum_μ_eq : ∑' i, (μ B ε i : ℚ_[2]) = ∑' i, (f ε i : ℚ_[2]) := by
  have h1 := (summable_μ B ε).hasSum.tendsto_sum_nat
  have h2 := (summable_f ε).hasSum.tendsto_sum_nat
  have h3 : Tendsto (fun M : ℕ => L B * M) atTop atTop := by
    apply tendsto_atTop_mono (fun M => Nat.le_mul_of_pos_left M (L_pos B)) tendsto_id
  have h4 := h2.comp h3
  have e : (fun M : ℕ => ∑ i ∈ range M, (μ B ε i : ℚ_[2])) =
      ((fun n => ∑ i ∈ range n, (f ε i : ℚ_[2])) ∘ fun M => L B * M) := by
    funext M
    simp only [Function.comp]
    have h : ((∑ l ∈ range M, μ B ε l : ℚ) : ℚ_[2]) = ((∑ i ∈ range (L B * M), f ε i : ℚ) : ℚ_[2]) := by
      rw [sum_μ_regroup B ε M]
    push_cast at h
    exact h
  have h5 : Tendsto (fun M : ℕ => ∑ i ∈ range M, (μ B ε i : ℚ_[2])) atTop (𝓝 (∑' i, (f ε i : ℚ_[2]))) := by
    rw [e]; exact h4
  exact tendsto_nhds_unique h1 h5

end Series

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix Filter Topology

section Value

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- The residual row `ρ_u(b) = ∑_j b_j μ_(4n+1+u-j)`. -/
def rho (b : ℕ → ℚ) (u : ℕ) : ℚ := ∑ j ∈ range (2 * n + 1), b j * μ B ε (4 * n + 1 + u - j)

lemma value_eq (b : ℕ → ℚ) :
    ((img B ε n b).1 : ℚ_[2]) * ξ ε + ((img B ε n b).2 : ℚ_[2]) =
      -16 * (r : ℚ_[2]) ^ 7 * ∑ j ∈ range (2 * n + 1),
        (b j : ℚ_[2]) * (∑' i, (f ε i : ℚ_[2]) - (head B ε n j : ℚ_[2])) := by
  rw [img_SH]
  unfold ξ
  simp only [SB, HB]
  push_cast
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.mul_sum]
  ring

lemma head_tail (j : ℕ) :
    ∑' i, (f ε i : ℚ_[2]) - (head B ε n j : ℚ_[2]) =
      ∑' u, (μ B ε (u + (4 * n - j + 1)) : ℚ_[2]) := by
  have h := (summable_μ B ε).sum_add_tsum_nat_add (4 * n - j + 1)
  rw [tsum_μ_eq] at h
  unfold head
  push_cast
  rw [← h]; ring

lemma value_eq_rho (b : ℕ → ℚ) (hb : ∀ j, 2 * n < j → b j = 0) :
    ((img B ε n b).1 : ℚ_[2]) * ξ ε + ((img B ε n b).2 : ℚ_[2]) =
      -16 * (r : ℚ_[2]) ^ 7 * ∑' u, (rho B ε n b u : ℚ_[2]) := by
  rw [value_eq B ε n b]
  congr 1
  have h1 : ∀ j ∈ range (2 * n + 1), (b j : ℚ_[2]) * (∑' i, (f ε i : ℚ_[2]) - (head B ε n j : ℚ_[2])) =
      ∑' u, (b j : ℚ_[2]) * (μ B ε (4 * n + 1 + u - j) : ℚ_[2]) := by
    intro j hj
    have hj' := Finset.mem_range.mp hj
    rw [head_tail B ε n j, ← tsum_mul_left]
    refine tsum_congr (fun u => ?_)
    congr 3
    omega
  rw [Finset.sum_congr rfl h1]
  have hs : ∀ j ∈ range (2 * n + 1), Summable (fun u => (b j : ℚ_[2]) * (μ B ε (4 * n + 1 + u - j) : ℚ_[2])) := by
    intro j hj
    have hj' := Finset.mem_range.mp hj
    have := ((summable_μ B ε).comp_injective (show Function.Injective (fun u : ℕ => u + (4 * n - j + 1)) from
      fun a b h => by simpa using h)).mul_left (b j : ℚ_[2])
    refine this.congr (fun u => ?_)
    simp only [Function.comp]
    congr 3
    omega
  rw [← Summable.tsum_finsetSum hs]
  refine tsum_congr (fun u => ?_)
  unfold rho
  push_cast
  rfl

end Value

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix Filter Topology

section KernelGen

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- The free-column vector at column `f`. -/
def uvf (f : ℕ) : Fin n → ℚ := fun i => μ B ε (4 * n + (i : ℕ) + 1 - f)

lemma sum_split2 (G : ℕ → ℚ) :
    ∑ j ∈ range (2 * n + 1), G j = ∑ f ∈ range (n + 1), G f + ∑ c ∈ range n, G (n + 1 + c) := by
  rw [show 2 * n + 1 = (n + 1) + n by ring, Finset.sum_range_add]

lemma kernel_row (b : ℕ → ℚ) (i : Fin n) :
    ∑ j ∈ range (2 * n + 1), μ B ε (4 * n + ((i : ℕ) + 1) - j) * b j =
      ∑ f ∈ range (n + 1), b f * uvf B ε n f i + (Pm B ε n *ᵥ pvec n b) i := by
  rw [sum_split2 n]
  congr 1
  · refine Finset.sum_congr rfl (fun f hf => ?_)
    unfold uvf
    rw [show 4 * n + ((i : ℕ) + 1) - f = 4 * n + (i : ℕ) + 1 - f by omega]; ring
  · unfold Pm pvec mulVec dotProduct
    rw [← Fin.sum_univ_eq_sum_range (fun c => μ B ε (4 * n + ((i : ℕ) + 1) - (n + 1 + c)) * b (n + 1 + c)) n]
    refine Finset.sum_congr rfl (fun c _ => ?_)
    simp only [Matrix.of_apply]
    congr 2
    have := c.2; have := i.2
    omega

lemma kernel_pivot (hdet : (Pm B ε n).det ≠ 0) (b : ℕ → ℚ) (hk : IsKernel B ε n b) :
    pvec n b = -((Pm B ε n)⁻¹ *ᵥ ∑ f ∈ range (n + 1), b f • uvf B ε n f) := by
  have h : Pm B ε n *ᵥ pvec n b = -∑ f ∈ range (n + 1), b f • uvf B ε n f := by
    funext i
    have := hk.2 ((i : ℕ) + 1) (by omega) (by have := i.2; omega)
    rw [kernel_row B ε n b i] at this
    simp only [Pi.neg_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    linarith
  have := congrArg (fun v => (Pm B ε n)⁻¹ *ᵥ v) h
  simp only [mulVec_mulVec, Matrix.nonsing_inv_mul _ (isUnit_iff_ne_zero.mpr hdet), one_mulVec,
    mulVec_neg] at this
  exact this

lemma rho_eq_sigma (hdet : (Pm B ε n).det ≠ 0) (b : ℕ → ℚ) (hk : IsKernel B ε n b) (u : ℕ) :
    rho B ε n b u = ∑ f ∈ range (n + 1), b f * sigmaS B ε n f u := by
  unfold rho
  rw [sum_split2 n]
  have hpv := kernel_pivot B ε n hdet b hk
  have e1 : ∑ c ∈ range n, b (n + 1 + c) * μ B ε (4 * n + 1 + u - (n + 1 + c)) =
      ∑ c : Fin n, μ B ε (3 * n + u - (c : ℕ)) * pvec n b c := by
    rw [← Fin.sum_univ_eq_sum_range (fun c => b (n + 1 + c) * μ B ε (4 * n + 1 + u - (n + 1 + c))) n]
    refine Finset.sum_congr rfl (fun c _ => ?_)
    rw [show 4 * n + 1 + u - (n + 1 + (c : ℕ)) = 3 * n + u - (c : ℕ) by omega]
    simp only [pvec]; ring
  rw [e1, hpv]
  simp only [Matrix.mulVec_sum, Matrix.mulVec_smul]
  unfold sigmaS
  simp only [mul_sub, Finset.sum_sub_distrib, Pi.neg_apply, Finset.sum_apply, Pi.smul_apply,
    smul_eq_mul, mul_neg, Finset.sum_neg_distrib, mul_add, Finset.mul_sum]
  rw [Finset.sum_comm, sub_eq_add_neg]
  congr 2
  refine Finset.sum_congr rfl (fun y _ => Finset.sum_congr rfl (fun x _ => ?_))
  unfold uvf
  ring

end KernelGen

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix Filter Topology

section ValueNorm

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

/-- `h₀ = (n+1) a_(k+1) - n a_k`. -/
def h0 : ℕ := (n + 1) * a B ε (3 * n + 1) - n * a B ε (3 * n)

lemma H_eq_h0 : H B ε n = 11 + h0 B ε n := rfl

lemma h0_cast : ((h0 B ε n : ℕ) : ℤ) = ((n + 1 : ℕ) : ℤ) * a B ε (3 * n + 1) - (n : ℤ) * a B ε (3 * n) := by
  unfold h0
  have : n * a B ε (3 * n) ≤ (n + 1) * a B ε (3 * n + 1) :=
    Nat.mul_le_mul (by omega) (a_mono B ε (by omega))
  rw [Nat.cast_sub this]; push_cast; ring

lemma norm_cast_le (x : ℚ) (m : ℕ) (h : padicNorm 2 x ≤ (2 : ℚ) ^ (-(m : ℤ))) :
    ‖(x : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ m := by
  rw [Padic.eq_padicNorm]
  have h2 : (2 : ℚ) ^ (-(m : ℤ)) = (1 / 2 : ℚ) ^ m := by simp [_root_.zpow_neg]
  rw [h2] at h
  have h3 := (Rat.cast_le (K := ℝ)).mpr h
  simpa using h3

lemma padicNorm_le_one_of_val (q : ℚ) (h : 0 ≤ padicValRat 2 q) : padicNorm 2 q ≤ 1 := by
  by_cases hq : q = 0
  · simp [hq]
  · rw [padicNorm.eq_zpow_of_nonzero hq]
    apply zpow_le_one_of_nonpos₀ (by norm_num)
    simpa using h

lemma rho_norm_le (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (b : ℕ → ℚ) (hk : IsKernel B ε n b)
    (hint : IntegralVec b) (u : ℕ) :
    ‖(rho B ε n b u : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ h0 B ε n := by
  by_cases hu : u < n
  · have : rho B ε n b u = 0 := by
      unfold rho
      have := hk.2 (u + 1) (by omega) (by omega)
      rw [show 4 * n + 1 + u = 4 * n + (u + 1) by ring]
      simpa [mul_comm] using this
    rw [this]; simp
  · push Not at hu
    have hdet := pm_det_ne B ε n hε hn
    rw [rho_eq_sigma B ε n hdet b hk u]
    apply norm_cast_le
    apply padicNorm.sum_le' _ (by positivity)
    intro f hf
    have hf' : f ≤ n := by have := Finset.mem_range.mp hf; omega
    rw [padicNorm.mul]
    have h1 := padicNorm_le_one_of_val (b f) (hint f)
    have h2 := sigma_norm B ε n hε hn f u hf' hu
    have h3 : (((n + 1 : ℕ) : ℤ) * a B ε (3 * n + 1) - (n : ℤ) * a B ε (3 * n)) = (h0 B ε n : ℤ) := by
      rw [h0_cast]
    rw [h3] at h2
    calc padicNorm 2 (b f) * padicNorm 2 (sigmaS B ε n f u) ≤ 1 * (2 : ℚ) ^ (-(h0 B ε n : ℤ)) :=
          mul_le_mul h1 h2 (padicNorm.nonneg _) (by norm_num)
      _ = _ := one_mul _

end ValueNorm

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix Filter Topology

section ValueNorm2

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma norm_16r7 : ‖(-16 * (r : ℚ_[2]) ^ 7 : ℚ_[2])‖ = (1 / 2 : ℝ) ^ 11 := by
  have h16 : ‖(16 : ℚ_[2])‖ = (1 / 2 : ℝ) ^ 4 := by
    have : (16 : ℚ_[2]) = 2 ^ 4 := by norm_num
    rw [this, norm_pow, norm_two_padic]
  have hn : ‖(-16 : ℚ_[2])‖ = ‖(16 : ℚ_[2])‖ := norm_neg 16
  rw [norm_mul, hn, h16, norm_pow, norm_r_padic]
  ring

lemma value_norm_le (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (b : ℕ → ℚ) (hk : IsKernel B ε n b)
    (hint : IntegralVec b) :
    ‖((img B ε n b).1 : ℚ_[2]) * ξ ε + ((img B ε n b).2 : ℚ_[2])‖ ≤ (2⁻¹ : ℝ) ^ H B ε n := by
  rw [value_eq_rho B ε n b hk.1, norm_mul, norm_16r7, H_eq_h0, pow_add]
  have h := IsUltrametricDist.norm_tsum_le_of_forall_le (f := fun u => (rho B ε n b u : ℚ_[2]))
    (C := (1 / 2 : ℝ) ^ h0 B ε n) (fun u => rho_norm_le B ε n hε hn b hk hint u)
  have : (2⁻¹ : ℝ) = 1 / 2 := by norm_num
  rw [this]
  calc (1 / 2 : ℝ) ^ 11 * ‖∑' u, (rho B ε n b u : ℚ_[2])‖ ≤ (1 / 2) ^ 11 * (1 / 2) ^ h0 B ε n :=
        mul_le_mul_of_nonneg_left h (by positivity)
    _ = _ := by ring

end ValueNorm2

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix Filter Topology

section Integrality

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma val_nonneg_of_norm_le_one (q : ℚ) (h : padicNorm 2 q ≤ 1) : 0 ≤ padicValRat 2 q := by
  by_cases hq : q = 0
  · simp [hq]
  · rw [padicNorm.eq_zpow_of_nonzero hq] at h
    have h2 : (2 : ℚ) ^ (-padicValRat 2 q) ≤ 2 ^ (0 : ℤ) := by simpa using h
    have := (zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℚ) < 2)).mp h2
    linarith

lemma norm_μ_le_one (l : ℕ) : padicNorm 2 (μ B ε l) ≤ 1 :=
  padicNorm_le_one_of_val _ (by rw [v2_μ]; positivity)

lemma norm_head_le_one (j : ℕ) : padicNorm 2 (head B ε n j) ≤ 1 := by
  unfold head
  exact padicNorm.sum_le' (fun l _ => norm_μ_le_one B ε l) (by norm_num)

lemma norm_r_le_one : padicNorm 2 r ≤ 1 := padicNorm_le_one_of_val _ (by rw [v2_r]; norm_num)

lemma norm_colV_le_one (j : ℕ) : padicNorm 2 (colV B ε n j) ≤ 1 := by
  unfold colV
  have h35 : padicNorm 2 (35 : ℚ) ≤ 1 := by
    have := padicNorm.of_int (p := 2) (35 : ℤ)
    simpa using this
  have h16 : padicNorm 2 (16 : ℚ) ≤ 1 := by
    have := padicNorm.of_int (p := 2) (16 : ℤ)
    simpa using this
  calc padicNorm 2 (35 + 16 * r ^ 7 * head B ε n j) ≤
        max (padicNorm 2 35) (padicNorm 2 (16 * r ^ 7 * head B ε n j)) := padicNorm.nonarchimedean
    _ ≤ 1 := by
      apply max_le h35
      rw [padicNorm.mul, padicNorm.mul]
      have h7 : padicNorm 2 (r ^ 7) ≤ 1 := by
        rw [show padicNorm 2 (r ^ 7) = (padicNorm 2 r) ^ 7 from IsAbsoluteValue.abv_pow (padicNorm 2) r 7]
        exact pow_le_one₀ (padicNorm.nonneg _) (norm_r_le_one)
      calc padicNorm 2 16 * padicNorm 2 (r ^ 7) * padicNorm 2 (head B ε n j) ≤ 1 * 1 * 1 :=
            mul_le_mul (mul_le_mul h16 h7 (padicNorm.nonneg _) (by norm_num))
              (norm_head_le_one B ε n j) (padicNorm.nonneg _) (by norm_num)
        _ = 1 := by norm_num

lemma img_integral (b : ℕ → ℚ) (hint : IntegralVec b) :
    0 ≤ padicValRat 2 (img B ε n b).1 ∧ 0 ≤ padicValRat 2 (img B ε n b).2 := by
  have hb : ∀ j, padicNorm 2 (b j) ≤ 1 := fun j => padicNorm_le_one_of_val _ (hint j)
  constructor
  · apply val_nonneg_of_norm_le_one
    show padicNorm 2 (∑ j ∈ range (2 * n + 1), b j * 27) ≤ 1
    apply padicNorm.sum_le' _ (by norm_num)
    intro j _
    rw [padicNorm.mul]
    have h27 : padicNorm 2 (27 : ℚ) ≤ 1 := by
      have := padicNorm.of_int (p := 2) (27 : ℤ)
      simpa using this
    calc padicNorm 2 (b j) * padicNorm 2 27 ≤ 1 * 1 :=
          mul_le_mul (hb j) h27 (padicNorm.nonneg _) (by norm_num)
      _ = 1 := by norm_num
  · apply val_nonneg_of_norm_le_one
    show padicNorm 2 (∑ j ∈ range (2 * n + 1), b j * colV B ε n j) ≤ 1
    apply padicNorm.sum_le' _ (by norm_num)
    intro j _
    rw [padicNorm.mul]
    calc padicNorm 2 (b j) * padicNorm 2 (colV B ε n j) ≤ 1 * 1 :=
          mul_le_mul (hb j) (norm_colV_le_one B ε n j) (padicNorm.nonneg _) (by norm_num)
      _ = 1 := by norm_num

lemma kernelImage_sub (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    kernelImage B ε n ⊆ valueSet B ε n := by
  rintro z ⟨b, hk, hint, rfl⟩
  obtain ⟨h1, h2⟩ := img_integral B ε n b hint
  exact ⟨h1, h2, value_norm_le B ε n hε hn b hk hint⟩

end Integrality

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix Filter Topology

section Back

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma pivSol_one_zero (hn : 2 ≤ n) :
    pivSol B ε n 1 0 = -((Pm B ε n)⁻¹ *ᵥ uvf B ε n (n - 1)) := by
  unfold pivSol
  have : uvec B ε n 2 = uvf B ε n (n - 1) := by
    funext i; unfold uvec uvf; congr 1; omega
  simp only [one_smul, zero_smul, add_zero, this]

lemma pivSol_zero_one (hn : 2 ≤ n) :
    pivSol B ε n 0 1 = -((Pm B ε n)⁻¹ *ᵥ uvf B ε n n) := by
  unfold pivSol
  have : uvec B ε n 1 = uvf B ε n n := by
    funext i; unfold uvec uvf; congr 1; omega
  simp only [one_smul, zero_smul, zero_add, this]

lemma pivSol_norm (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (c : Fin n) :
    padicNorm 2 (pivSol B ε n 1 0 c) ≤ 1 ∧ padicNorm 2 (pivSol B ε n 0 1 c) ≤ 1 := by
  constructor
  · rw [pivSol_one_zero B ε n hn, Pi.neg_apply, padicNorm.neg]
    exact (pivot_norm B ε n hε hn (n - 1) (by omega) c).trans (by norm_num)
  · rw [pivSol_zero_one B ε n hn, Pi.neg_apply, padicNorm.neg]
    exact (pivot_norm B ε n hε hn n le_rfl c).trans (by norm_num)

lemma secVec_integral (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) (x y : ℚ) (hx : padicNorm 2 x ≤ 1)
    (hy : padicNorm 2 y ≤ 1) : IntegralVec (secVec B ε n x y) := by
  intro j
  apply val_nonneg_of_norm_le_one
  by_cases h1 : j = n - 1
  · rw [h1, secVec_free1 B ε n hn]; exact hx
  by_cases h2 : j = n
  · rw [h2, secVec_free0 B ε n hn]; exact hy
  by_cases h3 : n + 1 ≤ j ∧ j ≤ 2 * n
  · simp only [secVec, h1, h2, if_false, dif_pos h3]
    simp only [show ∀ x y, (-((Pm B ε n)⁻¹ *ᵥ (x • uvec B ε n 2 + y • uvec B ε n 1))) =
      pivSol B ε n x y from fun _ _ => rfl]
    rw [pivSol_lin B ε n x y]
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    obtain ⟨p1, p2⟩ := pivSol_norm B ε n hε hn ⟨j - n - 1, by omega⟩
    calc _ ≤ max (padicNorm 2 (x * pivSol B ε n 1 0 ⟨j - n - 1, by omega⟩))
          (padicNorm 2 (y * pivSol B ε n 0 1 ⟨j - n - 1, by omega⟩)) := padicNorm.nonarchimedean
      _ ≤ 1 := by
        apply max_le
        · rw [padicNorm.mul]
          calc _ ≤ 1 * 1 := mul_le_mul hx p1 (padicNorm.nonneg _) (by norm_num)
            _ = 1 := by norm_num
        · rw [padicNorm.mul]
          calc _ ≤ 1 * 1 := mul_le_mul hy p2 (padicNorm.nonneg _) (by norm_num)
            _ = 1 := by norm_num
  · simp only [secVec, h1, h2, if_false, dif_neg h3]
    simp

end Back

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix Filter Topology

section DVal

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma v2_432 : padicValRat 2 (432 : ℚ) = 4 := by
  have : (432 : ℚ) = 2 ^ 4 * 27 := by norm_num
  rw [this, padicValRat.mul (by norm_num) (by norm_num), v2_pow' _ (by norm_num), v2_two]
  have h27 := v2_odd 27 (by norm_num)
  simp only [Nat.cast_ofNat] at h27
  rw [h27]; norm_num

lemma D_val (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    padicValRat 2 ((vM B ε n).1 * (v0 B ε n).2 - (vM B ε n).2 * (v0 B ε n).1) =
      ((11 + h0 B ε n : ℕ) : ℤ) := by
  have hD := D_ne_zero B ε n hε hn
  have h : |(vM B ε n).1 * (v0 B ε n).2 - (vM B ε n).2 * (v0 B ε n).1| =
      432 * r ^ 7 * T B ε (n + 1) (3 * n + 1) / T B ε n (3 * n) := det_identity B ε n hε hn
  have hT1 := T_ne_zero B ε hε (n + 1) (3 * n + 1) (by omega) (by omega)
  have hT0 := T_ne_zero B ε hε n (3 * n) (by omega) (by omega)
  have hv1 := v2_T B ε hε (n + 1) (3 * n + 1) (by omega) (by omega)
  have hv0 := v2_T B ε hε n (3 * n) (by omega) (by omega)
  have habs : padicValRat 2 ((vM B ε n).1 * (v0 B ε n).2 - (vM B ε n).2 * (v0 B ε n).1) =
      padicValRat 2 (|(vM B ε n).1 * (v0 B ε n).2 - (vM B ε n).2 * (v0 B ε n).1|) := by
    rcases abs_cases ((vM B ε n).1 * (v0 B ε n).2 - (vM B ε n).2 * (v0 B ε n).1) with ⟨h1, _⟩ | ⟨h1, _⟩
    · rw [h1]
    · rw [h1, padicValRat.neg]
  rw [habs, h]
  have hr := r_pos
  rw [padicValRat.div (by positivity) hT0, padicValRat.mul (by positivity) hT1.symm.symm,
    padicValRat.mul (by norm_num) (by positivity), v2_432, v2_pow' _ hr.ne', v2_r, hv1, hv0]
  have h0c := h0_cast B ε n
  push_cast
  push_cast at h0c
  linarith

end DVal

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix Filter Topology

section Back2

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma norm_eq_of_val (q : ℚ) (hq : q ≠ 0) (m : ℕ) (h : padicValRat 2 q = m) :
    ‖(q : ℚ_[2])‖ = (1 / 2 : ℝ) ^ m := by
  rw [Padic.eq_padicNorm, padicNorm.eq_zpow_of_nonzero hq, h]
  simp [_root_.zpow_neg]

lemma norm_le_one_padic (q : ℚ) (h : padicNorm 2 q ≤ 1) : ‖(q : ℚ_[2])‖ ≤ 1 := by
  rw [Padic.eq_padicNorm]; exact_mod_cast h

lemma padicNorm_le_one_of_norm (q : ℚ) (h : ‖(q : ℚ_[2])‖ ≤ 1) : padicNorm 2 q ≤ 1 := by
  rw [Padic.eq_padicNorm] at h; exact_mod_cast h

lemma valueSet_sub_sectionImage (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    valueSet B ε n ⊆ sectionImage B ε n := by
  rintro ⟨U, V⟩ ⟨hU, hV, hval⟩
  simp only at hU hV hval
  have hdet := pm_det_ne B ε n hε hn
  have hD := D_ne_zero B ε n hε hn
  have hDv := D_val B ε n hε hn
  have hDn : ‖(((vM B ε n).1 * (v0 B ε n).2 - (vM B ε n).2 * (v0 B ε n).1 : ℚ) : ℚ_[2])‖ =
      (1 / 2 : ℝ) ^ H B ε n := norm_eq_of_val _ hD _ hDv
  -- canonical basis is integral kernel vectors
  have hint1 : IntegralVec (secVec B ε n 1 0) :=
    secVec_integral B ε n hε hn 1 0 (by simp) (by simp)
  have hint0 : IntegralVec (secVec B ε n 0 1) :=
    secVec_integral B ε n hε hn 0 1 (by simp) (by simp)
  have hk1 := (isSection_secVec B ε n hn hdet 1 0).1
  have hk0 := (isSection_secVec B ε n hn hdet 0 1).1
  have hv1 := value_norm_le B ε n hε hn _ hk1 hint1
  have hv0 := value_norm_le B ε n hε hn _ hk0 hint0
  obtain ⟨i11, i12⟩ := img_integral B ε n _ hint1
  obtain ⟨i01, i02⟩ := img_integral B ε n _ hint0
  change ‖((vM B ε n).1 : ℚ_[2]) * ξ ε + ((vM B ε n).2 : ℚ_[2])‖ ≤ _ at hv1
  change ‖((v0 B ε n).1 : ℚ_[2]) * ξ ε + ((v0 B ε n).2 : ℚ_[2])‖ ≤ _ at hv0
  have n11 : ‖((vM B ε n).1 : ℚ_[2])‖ ≤ 1 :=
    norm_le_one_padic _ (padicNorm_le_one_of_val _ i11)
  have n12 : ‖((vM B ε n).2 : ℚ_[2])‖ ≤ 1 :=
    norm_le_one_padic _ (padicNorm_le_one_of_val _ i12)
  have n01 : ‖((v0 B ε n).1 : ℚ_[2])‖ ≤ 1 :=
    norm_le_one_padic _ (padicNorm_le_one_of_val _ i01)
  have n02 : ‖((v0 B ε n).2 : ℚ_[2])‖ ≤ 1 :=
    norm_le_one_padic _ (padicNorm_le_one_of_val _ i02)
  have nU : ‖(U : ℚ_[2])‖ ≤ 1 := norm_le_one_padic _ (padicNorm_le_one_of_val _ hU)
  have nV : ‖(V : ℚ_[2])‖ ≤ 1 := norm_le_one_padic _ (padicNorm_le_one_of_val _ hV)
  set D := (vM B ε n).1 * (v0 B ε n).2 - (vM B ε n).2 * (v0 B ε n).1 with hDdef
  set x : ℚ := (U * (v0 B ε n).2 - V * (v0 B ε n).1) / D with hx
  set y : ℚ := ((vM B ε n).1 * V - (vM B ε n).2 * U) / D with hy
  have hHpos : (0 : ℝ) < (1 / 2 : ℝ) ^ H B ε n := by positivity
  have e12 : (2⁻¹ : ℝ) = 1 / 2 := by norm_num
  rw [e12] at hv1 hv0 hval
  -- integrality of x and y
  have key : ∀ (N : ℚ) (c1 c2 : ℚ_[2]), ((N : ℚ) : ℚ_[2]) = c1 + c2 →
      ‖c1‖ ≤ (1 / 2 : ℝ) ^ H B ε n → ‖c2‖ ≤ (1 / 2 : ℝ) ^ H B ε n →
      padicNorm 2 (N / D) ≤ 1 := by
    intro N c1 c2 hN h1 h2
    apply padicNorm_le_one_of_norm
    rw [Rat.cast_div, norm_div, hDn, div_le_one hHpos]
    rw [hN]
    exact (Padic.nonarchimedean _ _).trans (max_le h1 h2)
  have hVU : ‖(V : ℚ_[2]) + (U : ℚ_[2]) * ξ ε‖ ≤ (1 / 2 : ℝ) ^ H B ε n := by
    rw [add_comm]; simpa using hval
  have hy1 : padicNorm 2 y ≤ 1 := by
    apply key _ (((vM B ε n).1 : ℚ_[2]) * ((V : ℚ_[2]) + (U : ℚ_[2]) * ξ ε))
      (-(U : ℚ_[2]) * (((vM B ε n).2 : ℚ_[2]) + ((vM B ε n).1 : ℚ_[2]) * ξ ε))
    · push_cast; ring
    · rw [norm_mul]
      calc ‖((vM B ε n).1 : ℚ_[2])‖ * ‖(V : ℚ_[2]) + (U : ℚ_[2]) * ξ ε‖ ≤ 1 * (1 / 2 : ℝ) ^ H B ε n :=
            mul_le_mul n11 hVU (norm_nonneg _) (by norm_num)
        _ = _ := one_mul _
    · rw [norm_mul, norm_neg]
      calc ‖(U : ℚ_[2])‖ * ‖((vM B ε n).2 : ℚ_[2]) + ((vM B ε n).1 : ℚ_[2]) * ξ ε‖ ≤
            1 * (1 / 2 : ℝ) ^ H B ε n := by
            apply mul_le_mul nU _ (norm_nonneg _) (by norm_num)
            rw [add_comm]; exact hv1
        _ = _ := one_mul _
  have hx1 : padicNorm 2 x ≤ 1 := by
    apply key _ (-((v0 B ε n).1 : ℚ_[2]) * ((V : ℚ_[2]) + (U : ℚ_[2]) * ξ ε))
      ((U : ℚ_[2]) * (((v0 B ε n).2 : ℚ_[2]) + ((v0 B ε n).1 : ℚ_[2]) * ξ ε))
    · push_cast; ring
    · rw [norm_mul, norm_neg]
      calc ‖((v0 B ε n).1 : ℚ_[2])‖ * ‖(V : ℚ_[2]) + (U : ℚ_[2]) * ξ ε‖ ≤ 1 * (1 / 2 : ℝ) ^ H B ε n :=
            mul_le_mul n01 hVU (norm_nonneg _) (by norm_num)
        _ = _ := one_mul _
    · rw [norm_mul]
      calc ‖(U : ℚ_[2])‖ * ‖((v0 B ε n).2 : ℚ_[2]) + ((v0 B ε n).1 : ℚ_[2]) * ξ ε‖ ≤
            1 * (1 / 2 : ℝ) ^ H B ε n := by
            apply mul_le_mul nU _ (norm_nonneg _) (by norm_num)
            rw [add_comm]; exact hv0
        _ = _ := one_mul _
  refine ⟨secVec B ε n x y, isSection_secVec B ε n hn hdet x y,
    secVec_integral B ε n hε hn x y hx1 hy1, ?_⟩
  rw [img_secVec' B ε n hn]
  rcases hvm : vM B ε n with ⟨a1, a2⟩
  rcases hv0' : v0 B ε n with ⟨b1, b2⟩
  have hDe : D = a1 * b2 - a2 * b1 := by rw [hDdef, hvm, hv0']
  have hD' : a1 * b2 - a2 * b1 ≠ 0 := hDe ▸ hD
  have hD'' : b2 * a1 - b1 * a2 ≠ 0 := by intro h; apply hD'; linarith
  simp only [hx, hy, hDe, hvm, hv0']
  ext <;> simp only <;> field_simp <;> ring

end Back2

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Final1

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma primitive_price (U V : ℤ) (b : ℕ → ℚ) (Tc : ℕ) (hT : 0 < Tc) :
    (∑ j ∈ range (2 * n + 1), W B ε n j * |(Tc : ℚ) * b j|) / (Int.gcd (Tc * U) (Tc * V) : ℚ) =
      price B ε n b / (Int.gcd U V : ℚ) ∨ Int.gcd U V = 0 := by
  by_cases hg : Int.gcd U V = 0
  · exact Or.inr hg
  · left
    have hg' : (Int.gcd U V : ℚ) ≠ 0 := by exact_mod_cast hg
    have hT' : (Tc : ℚ) ≠ 0 := by exact_mod_cast hT.ne'
    have h1 : Int.gcd ((Tc : ℤ) * U) ((Tc : ℤ) * V) = Tc * Int.gcd U V := by
      rw [Int.gcd_mul_left]; simp
    have h2 : ∑ j ∈ range (2 * n + 1), W B ε n j * |(Tc : ℚ) * b j| = (Tc : ℚ) * price B ε n b := by
      unfold price
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun j _ => ?_)
      rw [abs_mul, abs_of_pos (by exact_mod_cast hT : (0 : ℚ) < Tc)]; ring
    rw [h1, h2]
    push_cast
    field_simp

end Final1

end Collatz.L3969

namespace Collatz.L3969

open Finset

section LogAsym

variable (B : ℕ) (ε : ℕ → ℕ)

/-- `lm i = log₂ μ_i`. -/
noncomputable def lm (i : ℕ) : ℝ := Real.logb 2 ((μ B ε i : ℚ) : ℝ)

/-- The leading part `E_(Li) log₂ r + binom(Li,2) log₂ q + Li log₂ z₁`. -/
noncomputable def Mmain (i : ℕ) : ℝ :=
  (E ε (L B * i) : ℝ) * Real.logb 2 (r : ℝ) + ((L B * i).choose 2 : ℝ) * Real.logb 2 (q : ℝ) +
    ((L B * i : ℕ) : ℝ) * Real.logb 2 (z₁ : ℝ)

lemma logb_f (j : ℕ) :
    Real.logb 2 ((f ε j : ℚ) : ℝ) = (E ε j : ℝ) * Real.logb 2 (r : ℝ) +
      (j.choose 2 : ℝ) * Real.logb 2 (q : ℝ) + (j : ℝ) * Real.logb 2 (z₁ : ℝ) +
        Real.logb 2 ((hh j : ℚ) : ℝ) := by
  rw [f_eq_h]
  have hr : (0 : ℝ) < (r : ℝ) := by exact_mod_cast r_pos
  have hq : (0 : ℝ) < (q : ℝ) := by exact_mod_cast q_pos
  have hz : (0 : ℝ) < (z₁ : ℝ) := by exact_mod_cast z₁_pos
  have hh' : (0 : ℝ) < ((hh j : ℚ) : ℝ) := by exact_mod_cast hh_pos j
  push_cast
  rw [Real.logb_mul (by positivity) hh'.ne', Real.logb_mul (by positivity) (by positivity),
    Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow, Real.logb_pow]

lemma lm_sub_Mmain (hε : ∀ i, ε i ≤ B) (i : ℕ) : |lm B ε i - Mmain B ε i| ≤ 6 := by
  have hf := logb_f ε (L B * i)
  have hμ0 := μ_ge B ε i
  have hμ1 := μ_le B ε i
  have hfp := f_pos ε (L B * i)
  have hw : 0 < 1 - 2 * z₁ := by have := w_lt; linarith
  have h1 : Real.logb 2 ((f ε (L B * i) : ℚ) : ℝ) ≤ lm B ε i := by
    unfold lm
    apply Real.logb_le_logb_of_le (by norm_num) (by exact_mod_cast hfp)
    exact_mod_cast hμ0
  have h2 : lm B ε i ≤ Real.logb 2 ((f ε (L B * i) : ℚ) : ℝ) + 1 := by
    unfold lm
    have hle : ((μ B ε i : ℚ) : ℝ) ≤ 2 * ((f ε (L B * i) : ℚ) : ℝ) := by
      have : μ B ε i ≤ 2 * f ε (L B * i) := by
        refine hμ1.trans ?_
        rw [div_le_iff₀ hw]
        have := w_lt; nlinarith
      exact_mod_cast this
    calc Real.logb 2 ((μ B ε i : ℚ) : ℝ) ≤ Real.logb 2 (2 * ((f ε (L B * i) : ℚ) : ℝ)) :=
          Real.logb_le_logb_of_le (by norm_num) (by exact_mod_cast μ_pos B ε i) hle
      _ = Real.logb 2 ((f ε (L B * i) : ℚ) : ℝ) + 1 := by
          rw [Real.logb_mul (by norm_num) (by exact_mod_cast hfp.ne'), Real.logb_self_eq_one (by norm_num)]
          ring
  have hhh1 : Real.logb 2 ((hh (L B * i) : ℚ) : ℝ) ≤ 5 := by
    have hlt : ((hh (L B * i) : ℚ) : ℝ) ≤ 2 ^ (5 : ℝ) := by
      have := (hh_lt_c₁ (L B * i)).le
      have hc : c₁ ≤ 32 := by unfold c₁; norm_num
      have : hh (L B * i) ≤ 32 := this.trans hc
      calc ((hh (L B * i) : ℚ) : ℝ) ≤ 32 := by exact_mod_cast this
        _ = 2 ^ (5 : ℝ) := by norm_num
    exact (Real.logb_le_iff_le_rpow (by norm_num) (by exact_mod_cast hh_pos _)).mpr hlt
  have hhh2 : 3 ≤ Real.logb 2 ((hh (L B * i) : ℚ) : ℝ) := by
    have hge : (2 : ℝ) ^ (3 : ℝ) ≤ ((hh (L B * i) : ℚ) : ℝ) := by
      have h := hh_zero_pos
      have h' := hh_ge (L B * i)
      have : (8 : ℚ) ≤ hh (L B * i) := by
        have : (8 : ℚ) ≤ c₁ / 2 := by unfold c₁; norm_num
        linarith
      calc (2 : ℝ) ^ (3 : ℝ) = 8 := by norm_num
        _ ≤ _ := by exact_mod_cast this
    exact (Real.le_logb_iff_rpow_le (by norm_num) (by exact_mod_cast hh_pos _)).mpr hge
  unfold Mmain
  rw [abs_le]
  constructor <;> push_cast at * <;> linarith

end LogAsym

end Collatz.L3969

namespace Collatz.L3969

open Finset

section LogAsym2

lemma lg3_bounds : 1 < Real.logb 2 3 ∧ Real.logb 2 3 < 2 := by
  constructor
  · calc (1 : ℝ) = Real.logb 2 2 := (Real.logb_self_eq_one (by norm_num)).symm
      _ < Real.logb 2 3 := Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
  · calc Real.logb 2 3 < Real.logb 2 4 := Real.logb_lt_logb (by norm_num) (by norm_num) (by norm_num)
      _ = 2 := by
        rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
        norm_num

lemma lr_eq : Real.logb 2 (r : ℝ) = 1 - Real.logb 2 3 := by
  have : (r : ℝ) = 2 / 3 := by unfold r; push_cast; ring
  rw [this, Real.logb_div (by norm_num) (by norm_num), Real.logb_self_eq_one (by norm_num)]

lemma lq_eq : Real.logb 2 (q : ℝ) = 10 - 8 * Real.logb 2 3 := by
  have : (q : ℝ) = 2 ^ 10 / 3 ^ 8 := by unfold q; push_cast; ring
  rw [this, Real.logb_div (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)]
  push_cast; ring

lemma lz_eq : Real.logb 2 (z₁ : ℝ) = 43 - 30 * Real.logb 2 3 := by
  have : (z₁ : ℝ) = 2 ^ 43 / 3 ^ 30 := by unfold z₁ z₀; push_cast; norm_num
  rw [this, Real.logb_div (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)]
  push_cast; ring

variable (B : ℕ) (ε : ℕ → ℕ)

lemma logb_T (hε : ∀ i, ε i ≤ B) (N k : ℕ) (hN : 1 ≤ N) (hNk : N ≤ k + 1) :
    |Real.logb 2 ((T B ε N k : ℚ) : ℝ) - N * lm B ε k| ≤ 6 * N := by
  obtain ⟨h1, h2⟩ := T_bounds B ε hε N k hN hNk
  have hμ := μ_pos B ε k
  have hT : 0 < T B ε N k := lt_of_lt_of_le (by positivity) h1
  have hμr : (0 : ℝ) < ((μ B ε k : ℚ) : ℝ) := by exact_mod_cast hμ
  have hTr : (0 : ℝ) < ((T B ε N k : ℚ) : ℝ) := by exact_mod_cast hT
  have h1r : ((1 / 40 : ℝ)) ^ N * ((μ B ε k : ℚ) : ℝ) ^ N ≤ ((T B ε N k : ℚ) : ℝ) := by
    have := (Rat.cast_le (K := ℝ)).mpr h1
    push_cast at this; exact this
  have h2r : ((T B ε N k : ℚ) : ℝ) ≤ (3 : ℝ) ^ N * ((μ B ε k : ℚ) : ℝ) ^ N := by
    have := (Rat.cast_le (K := ℝ)).mpr h2
    push_cast at this; exact this
  have l1 : Real.logb 2 (((1 / 40 : ℝ)) ^ N * ((μ B ε k : ℚ) : ℝ) ^ N) =
      N * (lm B ε k - Real.logb 2 40) := by
    rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
      show (1 / 40 : ℝ) = (40 : ℝ)⁻¹ by norm_num, Real.logb_inv]
    unfold lm; ring
  have l2 : Real.logb 2 ((3 : ℝ) ^ N * ((μ B ε k : ℚ) : ℝ) ^ N) =
      N * (Real.logb 2 3 + lm B ε k) := by
    rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow]
    unfold lm; ring
  have lo := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) h1r
  have hi := Real.logb_le_logb_of_le (b := 2) (by norm_num) hTr h2r
  rw [l1] at lo
  rw [l2] at hi
  have h40 : Real.logb 2 40 ≤ 6 := by
    rw [Real.logb_le_iff_le_rpow (by norm_num) (by norm_num)]; norm_num
  have h3 := lg3_bounds.2
  have hNr : (0 : ℝ) ≤ N := by positivity
  rw [abs_le]
  constructor
  · nlinarith
  · nlinarith

end LogAsym2

end Collatz.L3969

namespace Collatz.L3969

open Finset

section LogAsym3

variable (B : ℕ) (ε : ℕ → ℕ)

lemma choose_real (x : ℕ) : (x.choose 2 : ℝ) = ((x : ℝ) ^ 2 - x) / 2 := by
  have h := two_mul_choose_two x
  have : (2 : ℝ) * (x.choose 2 : ℝ) + x = (x : ℝ) ^ 2 := by exact_mod_cast h
  linarith

lemma E_comb (hε : ∀ i, ε i ≤ B) (n : ℕ) (hn : 2 ≤ n) :
    0 ≤ ((n : ℝ) + 1) * (E ε (L B * (3 * n + 1)) : ℝ) - n * (E ε (L B * (3 * n)) : ℝ) ∧
      ((n : ℝ) + 1) * (E ε (L B * (3 * n + 1)) : ℝ) - n * (E ε (L B * (3 * n)) : ℝ) ≤
        5 * B * L B * n := by
  have hL := L_pos B
  have hE0 := E_le B ε hε (L B * (3 * n))
  have hE1 := E_add_le B ε hε (L B * (3 * n)) (L B)
  have hE0m : E ε (L B * (3 * n)) ≤ E ε (L B * (3 * n + 1)) := E_mono ε (by nlinarith)
  have hE1' : E ε (L B * (3 * n + 1)) ≤ E ε (L B * (3 * n)) + B * L B := by
    have := hE1; rwa [show L B * (3 * n) + L B = L B * (3 * n + 1) by ring] at this
  have hE0r : (E ε (L B * (3 * n)) : ℝ) ≤ B * (L B * (3 * n) + 1) := by exact_mod_cast hE0
  have hE0r' : (0 : ℝ) ≤ (E ε (L B * (3 * n)) : ℝ) := by positivity
  have hE0m' : (E ε (L B * (3 * n)) : ℝ) ≤ (E ε (L B * (3 * n + 1)) : ℝ) := by exact_mod_cast hE0m
  have hE1r : (E ε (L B * (3 * n + 1)) : ℝ) ≤ (E ε (L B * (3 * n)) : ℝ) + B * L B := by
    exact_mod_cast hE1'
  have hn' : (2 : ℝ) ≤ n := by exact_mod_cast hn
  have hL1' : (1 : ℝ) ≤ L B := by exact_mod_cast hL
  have hB0 : (0 : ℝ) ≤ B := by positivity
  have hn0 : (0 : ℝ) ≤ n := by linarith
  have hd : (E ε (L B * (3 * n + 1)) : ℝ) - E ε (L B * (3 * n)) ≤ B * L B := by linarith
  have hnd := mul_le_mul_of_nonneg_left hd hn0
  have p4 := mul_nonneg (mul_nonneg hB0 (show (0 : ℝ) ≤ L B by linarith)) (show (0 : ℝ) ≤ n - 2 by linarith)
  constructor
  · nlinarith [mul_nonneg hn0 (sub_nonneg.mpr hE0m')]
  · nlinarith

lemma Mmain_comb (n : ℕ) :
    ((n : ℝ) + 1) * Mmain B ε (3 * n + 1) - n * Mmain B ε (3 * n) =
      Real.logb 2 (r : ℝ) * (((n : ℝ) + 1) * (E ε (L B * (3 * n + 1)) : ℝ) - n * (E ε (L B * (3 * n)) : ℝ)) +
      Real.logb 2 (q : ℝ) * ((15 * (L B : ℝ) ^ 2 * n ^ 2 + 7 * (L B : ℝ) ^ 2 * n - 4 * L B * n +
        (L B : ℝ) ^ 2 - L B) / 2) +
      Real.logb 2 (z₁ : ℝ) * (L B * (4 * n + 1)) := by
  unfold Mmain
  rw [choose_real, choose_real]
  push_cast
  ring

end LogAsym3

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section LogAsym4

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

set_option maxHeartbeats 2000000 in
lemma tau_log (hε : ∀ i, ε i ≤ B) (hn : 2 ≤ n) :
    |Real.logb 2 |((tau (vM B ε n) (v0 B ε n) : ℚ) : ℝ)| -
        (75 - 60 * Real.logb 2 3) * (L B : ℝ) ^ 2 * (n : ℝ) ^ 2| ≤
      (5 * B * L B + 36 * (L B : ℝ) ^ 2 + 85 * L B + 31) * n := by
  obtain ⟨ha1, ha1', _⟩ := vM_bounds B ε n hε hn
  have hT1 := T_ne_zero B ε hε (n + 1) (3 * n + 1) (by omega) (by omega)
  have hT0 := T_ne_zero B ε hε n (3 * n) (by omega) (by omega)
  have hT1p : 0 < T B ε (n + 1) (3 * n + 1) := by
    have := (T_bounds B ε hε (n + 1) (3 * n + 1) (by omega) (by omega)).1
    have h1 := μ_pos B ε (3 * n + 1)
    exact lt_of_lt_of_le (by positivity) this
  have hT0p : 0 < T B ε n (3 * n) := by
    have := (T_bounds B ε hε n (3 * n) (by omega) (by omega)).1
    have h1 := μ_pos B ε (3 * n)
    exact lt_of_lt_of_le (by positivity) this
  have hdi : |(vM B ε n).1 * (v0 B ε n).2 - (vM B ε n).2 * (v0 B ε n).1| =
      432 * r ^ 7 * T B ε (n + 1) (3 * n + 1) / T B ε n (3 * n) := det_identity B ε n hε hn
  have htau : |tau (vM B ε n) (v0 B ε n)| =
      432 * r ^ 7 * T B ε (n + 1) (3 * n + 1) / T B ε n (3 * n) / (vM B ε n).1 := by
    unfold tau
    rw [abs_div, hdi, abs_of_pos (by linarith : 0 < (vM B ε n).1)]
  rw [← Rat.cast_abs, htau]
  have hr7 : (0 : ℚ) < 432 * r ^ 7 := by have := r_pos; positivity
  have hc432 : (16 : ℚ) ≤ 432 * r ^ 7 ∧ 432 * r ^ 7 ≤ 32 := by unfold r; constructor <;> norm_num
  -- logs of the three explicit constants
  have lc : 4 ≤ Real.logb 2 (((432 * r ^ 7 : ℚ)) : ℝ) ∧ Real.logb 2 (((432 * r ^ 7 : ℚ)) : ℝ) ≤ 5 := by
    constructor
    · rw [Real.le_logb_iff_rpow_le (by norm_num) (by exact_mod_cast hr7)]
      have := (Rat.cast_le (K := ℝ)).mpr hc432.1
      norm_num at this ⊢; linarith
    · rw [Real.logb_le_iff_le_rpow (by norm_num) (by exact_mod_cast hr7)]
      have := (Rat.cast_le (K := ℝ)).mpr hc432.2
      norm_num at this ⊢; linarith
  have la : 4 ≤ Real.logb 2 (((vM B ε n).1 : ℚ) : ℝ) ∧ Real.logb 2 (((vM B ε n).1 : ℚ) : ℝ) ≤ 5 := by
    have h24 : (24 : ℝ) ≤ (((vM B ε n).1 : ℚ) : ℝ) := by exact_mod_cast ha1
    have h30 : (((vM B ε n).1 : ℚ) : ℝ) ≤ 30 := by exact_mod_cast ha1'
    constructor
    · rw [Real.le_logb_iff_rpow_le (by norm_num) (by linarith)]; norm_num; linarith
    · rw [Real.logb_le_iff_le_rpow (by norm_num) (by linarith)]; norm_num; linarith
  have hT1r : (0 : ℝ) < ((T B ε (n + 1) (3 * n + 1) : ℚ) : ℝ) := by exact_mod_cast hT1p
  have hT0r : (0 : ℝ) < ((T B ε n (3 * n) : ℚ) : ℝ) := by exact_mod_cast hT0p
  have hc432r : (0 : ℝ) < (((432 * r ^ 7 : ℚ)) : ℝ) := by exact_mod_cast hr7
  have ha1r : (0 : ℝ) < (((vM B ε n).1 : ℚ) : ℝ) := by exact_mod_cast (by linarith : (0 : ℚ) < (vM B ε n).1)
  have hQ : Real.logb 2 (((432 * r ^ 7 * T B ε (n + 1) (3 * n + 1) / T B ε n (3 * n) / (vM B ε n).1 : ℚ)) : ℝ) =
      Real.logb 2 (((432 * r ^ 7 : ℚ)) : ℝ) + Real.logb 2 ((T B ε (n + 1) (3 * n + 1) : ℚ) : ℝ) -
        Real.logb 2 ((T B ε n (3 * n) : ℚ) : ℝ) - Real.logb 2 (((vM B ε n).1 : ℚ) : ℝ) := by
    rw [Rat.cast_div, Rat.cast_div, Rat.cast_mul (432 * r ^ 7) (T B ε (n + 1) (3 * n + 1))]
    rw [Real.logb_div (by positivity) ha1r.ne', Real.logb_div (by positivity) hT0r.ne',
      Real.logb_mul hc432r.ne' hT1r.ne']
  rw [hQ]
  have b1 := logb_T B ε hε (n + 1) (3 * n + 1) (by omega) (by omega)
  have b0 := logb_T B ε hε n (3 * n) (by omega) (by omega)
  have m1 := lm_sub_Mmain B ε hε (3 * n + 1)
  have m0 := lm_sub_Mmain B ε hε (3 * n)
  have hcomb := Mmain_comb B ε n
  obtain ⟨hX0, hX1⟩ := E_comb B ε hε n hn
  rw [lr_eq, lq_eq, lz_eq] at hcomb
  obtain ⟨g1, g2⟩ := lg3_bounds
  set g := Real.logb 2 3 with hg
  set X : ℝ := ((n : ℝ) + 1) * (E ε (L B * (3 * n + 1)) : ℝ) - n * (E ε (L B * (3 * n)) : ℝ) with hX
  set R : ℝ := (15 * (L B : ℝ) ^ 2 * n ^ 2 + 7 * (L B : ℝ) ^ 2 * n - 4 * L B * n +
        (L B : ℝ) ^ 2 - L B) / 2 with hR
  have hn' : (2 : ℝ) ≤ n := by exact_mod_cast hn
  have hL1 : (1 : ℝ) ≤ L B := by exact_mod_cast L_pos B
  have hB0 : (0 : ℝ) ≤ B := by positivity
  have hn0 : (0 : ℝ) ≤ n := by linarith
  -- bounds of the three product terms
  have t1 : |(1 - g) * X| ≤ 5 * B * L B * n := by
    rw [abs_mul, abs_of_nonneg hX0, abs_of_nonpos (by linarith)]
    nlinarith
  have hRa : |R - 15 * (L B : ℝ) ^ 2 * n ^ 2 / 2| ≤ 6 * (L B : ℝ) ^ 2 * n := by
    have hS : R - 15 * (L B : ℝ) ^ 2 * n ^ 2 / 2 =
        (7 * (L B : ℝ) ^ 2 * n - 4 * L B * n + (L B : ℝ) ^ 2 - L B) / 2 := by rw [hR]; ring
    rw [hS, abs_le]
    have hA : (L B : ℝ) ^ 2 * 2 ≤ (L B : ℝ) ^ 2 * n := mul_le_mul_of_nonneg_left hn' (sq_nonneg _)
    have hLL : (L B : ℝ) ≤ (L B : ℝ) ^ 2 := by nlinarith
    have hB' : (L B : ℝ) * n ≤ (L B : ℝ) ^ 2 * n := mul_le_mul_of_nonneg_right hLL hn0
    have hC : (L B : ℝ) ≤ (L B : ℝ) ^ 2 * n := by linarith
    have hLn : 0 ≤ (L B : ℝ) * n := by positivity
    have hL0 : 0 ≤ (L B : ℝ) := by positivity
    constructor <;> linarith
  have t2 : |(10 - 8 * g) * (R - 15 * (L B : ℝ) ^ 2 * n ^ 2 / 2)| ≤ 36 * (L B : ℝ) ^ 2 * n := by
    rw [abs_mul]
    have : |10 - 8 * g| ≤ 6 := by rw [abs_le]; constructor <;> linarith
    calc |10 - 8 * g| * |R - 15 * (L B : ℝ) ^ 2 * n ^ 2 / 2| ≤ 6 * (6 * (L B : ℝ) ^ 2 * n) :=
          mul_le_mul this hRa (abs_nonneg _) (by norm_num)
      _ = 36 * (L B : ℝ) ^ 2 * n := by ring
  have t3 : |(43 - 30 * g) * (L B * (4 * (n : ℝ) + 1))| ≤ 85 * L B * n := by
    rw [abs_mul]
    have : |43 - 30 * g| ≤ 17 := by rw [abs_le]; constructor <;> linarith
    have hz : |(L B : ℝ) * (4 * n + 1)| ≤ 5 * L B * n := by
      rw [abs_of_nonneg (by positivity)]; nlinarith
    calc |43 - 30 * g| * |(L B : ℝ) * (4 * n + 1)| ≤ 17 * (5 * L B * n) :=
          mul_le_mul this hz (abs_nonneg _) (by norm_num)
      _ = 85 * L B * n := by ring
  push_cast at b1 b0
  rw [abs_le] at b1 b0 m1 m0 ⊢
  rw [abs_le] at t1 t2 t3
  have key : (n + 1 : ℝ) * (lm B ε (3 * n + 1) - Mmain B ε (3 * n + 1)) -
      n * (lm B ε (3 * n) - Mmain B ε (3 * n)) = (n + 1 : ℝ) * lm B ε (3 * n + 1) - n * lm B ε (3 * n) -
        ((n + 1 : ℝ) * Mmain B ε (3 * n + 1) - n * Mmain B ε (3 * n)) := by ring
  have e1 := mul_le_mul_of_nonneg_left m1.2 (show (0 : ℝ) ≤ n + 1 by linarith)
  have e2 := mul_le_mul_of_nonneg_left m1.1 (show (0 : ℝ) ≤ n + 1 by linarith)
  have e3 := mul_le_mul_of_nonneg_left m0.2 hn0
  have e4 := mul_le_mul_of_nonneg_left m0.1 hn0
  constructor <;> linarith [t1.1, t1.2, t2.1, t2.2, t3.1, t3.2]

end LogAsym4

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Iff1

variable (B : ℕ) (ε : ℕ → ℕ) (n : ℕ)

lemma price_ge (b : ℕ → ℚ) : |(img B ε n b).1| + |(img B ε n b).2| ≤ price B ε n b := by
  unfold img price
  simp only
  have h1 : |∑ j ∈ range (2 * n + 1), b j * 27| ≤ ∑ j ∈ range (2 * n + 1), |b j| * 27 := by
    calc _ ≤ ∑ j ∈ range (2 * n + 1), |b j * 27| := Finset.abs_sum_le_sum_abs _ _
      _ = _ := Finset.sum_congr rfl (fun j _ => by rw [abs_mul]; norm_num)
  have h2 : |∑ j ∈ range (2 * n + 1), b j * colV B ε n j| ≤
      ∑ j ∈ range (2 * n + 1), |b j| * colV B ε n j := by
    calc _ ≤ ∑ j ∈ range (2 * n + 1), |b j * colV B ε n j| := Finset.abs_sum_le_sum_abs _ _
      _ = _ := Finset.sum_congr rfl (fun j _ => by
          rw [abs_mul, abs_of_pos (show 0 < colV B ε n j by linarith [(colV_bounds B ε n j).1])])
  calc _ ≤ ∑ j ∈ range (2 * n + 1), |b j| * 27 + ∑ j ∈ range (2 * n + 1), |b j| * colV B ε n j :=
        add_le_add h1 h2
    _ = _ := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl (fun j _ => ?_)
        unfold W
        rw [abs_of_pos (by norm_num : (0 : ℚ) < 27), abs_of_pos (show 0 < colV B ε n j by linarith [(colV_bounds B ε n j).1])]
        ring

lemma v2_int_le_log (N : ℤ) (hN : N ≠ 0) :
    (padicValRat 2 (N : ℚ) : ℝ) ≤ Real.logb 2 |(N : ℝ)| := by
  rw [padicValRat.of_int]
  have hd : (2 : ℤ) ^ (padicValInt 2 N) ∣ N :=
    (padicValInt_dvd_iff (p := 2) (padicValInt 2 N) N).mpr (Or.inr le_rfl)
  have hle : ((2 : ℤ) ^ (padicValInt 2 N)) ≤ |N| := by
    have := Int.le_of_dvd (abs_pos.mpr hN) ((dvd_abs _ _).mpr hd)
    exact this
  have hle' : (2 : ℝ) ^ (padicValInt 2 N) ≤ |(N : ℝ)| := by
    have := (Int.cast_le (R := ℝ)).mpr hle
    push_cast at this
    simpa using this
  have := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) hle'
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at this
  simpa using this

end Iff1

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Iff2

variable (B : ℕ) (ε : ℕ → ℕ)

lemma gain_bounded (x : ℚ) (hx : (x : ℚ_[2]) = ξ ε) :
    ∃ M0 : ℝ, ∀ n : ℕ, ∀ (U V : ℤ) (b : ℕ → ℚ), (U : ℚ_[2]) * ξ ε + (V : ℚ_[2]) ≠ 0 →
      img B ε n b = ((U : ℚ), (V : ℚ)) →
      (Padic.valuation ((U : ℚ_[2]) * ξ ε + (V : ℚ_[2])) : ℝ) - Real.logb 2 (price B ε n b : ℝ) ≤ M0 := by
  refine ⟨Real.logb 2 (max |(x.num : ℝ)| (x.den : ℝ)), fun n U V b hne himg => ?_⟩
  set Mx : ℝ := max |(x.num : ℝ)| (x.den : ℝ) with hMx
  have hden : (1 : ℝ) ≤ x.den := by exact_mod_cast x.den_pos
  have hMx1 : 1 ≤ Mx := le_max_of_le_right hden
  -- the rational value
  set q : ℚ := (U : ℚ) * x + V with hq
  have hqc : ((q : ℚ) : ℚ_[2]) = (U : ℚ_[2]) * ξ ε + (V : ℚ_[2]) := by
    rw [hq]; push_cast; rw [hx]
  have hq0 : q ≠ 0 := by
    intro h; apply hne; rw [← hqc, h]; simp
  set N : ℤ := U * x.num + V * x.den with hN
  have hNq : (N : ℚ) = q * x.den := by
    rw [hN, hq]; push_cast
    have : (x : ℚ) * x.den = x.num := Rat.mul_den_eq_num x
    linear_combination (-(U : ℚ)) * this
  have hN0 : N ≠ 0 := by
    intro h
    have : q * x.den = 0 := by rw [← hNq, h]; simp
    rcases mul_eq_zero.mp this with h1 | h1
    · exact hq0 h1
    · exact absurd h1 (by exact_mod_cast x.den_pos.ne')
  have hval : (Padic.valuation ((U : ℚ_[2]) * ξ ε + (V : ℚ_[2])) : ℝ) ≤ (padicValRat 2 (N : ℚ) : ℝ) := by
    rw [← hqc, Padic.valuation_ratCast]
    have h1 : padicValRat 2 (N : ℚ) = padicValRat 2 q + padicValRat 2 (x.den : ℚ) := by
      rw [hNq, padicValRat.mul hq0 (by exact_mod_cast x.den_pos.ne')]
    have h2 : 0 ≤ padicValRat 2 (x.den : ℚ) := by
      rw [padicValRat.of_nat]; positivity
    have : padicValRat 2 q ≤ padicValRat 2 (N : ℚ) := by linarith
    exact_mod_cast this
  have hlog := v2_int_le_log N hN0
  -- bound |N| by Mx * price
  have hp := price_ge B ε n b
  rw [himg] at hp
  simp only at hp
  have hNb : |(N : ℝ)| ≤ Mx * (price B ε n b : ℝ) := by
    have hp' : ((|(U : ℚ)| + |(V : ℚ)| : ℚ) : ℝ) ≤ (price B ε n b : ℝ) := by exact_mod_cast hp
    push_cast at hp'
    calc |(N : ℝ)| = |(U : ℝ) * x.num + V * x.den| := by rw [hN]; push_cast; rfl
      _ ≤ |(U : ℝ) * x.num| + |(V : ℝ) * x.den| := abs_add_le _ _
      _ = |(U : ℝ)| * |(x.num : ℝ)| + |(V : ℝ)| * x.den := by
          rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ x.den)]
      _ ≤ |(U : ℝ)| * Mx + |(V : ℝ)| * Mx := by
          apply add_le_add
          · exact mul_le_mul_of_nonneg_left (le_max_left _ _) (abs_nonneg _)
          · exact mul_le_mul_of_nonneg_left (le_max_right _ _) (abs_nonneg _)
      _ = Mx * (|(U : ℝ)| + |(V : ℝ)|) := by ring
      _ ≤ Mx * (price B ε n b : ℝ) := mul_le_mul_of_nonneg_left hp' (by linarith)
  have hprice : (0 : ℝ) < (price B ε n b : ℝ) := by
    have hUV : (1 : ℚ) ≤ |(U : ℚ)| + |(V : ℚ)| := by
      by_contra hlt
      push Not at hlt
      have hU : (U : ℚ) = 0 := by
        have : |(U : ℚ)| < 1 := by linarith [abs_nonneg (V : ℚ)]
        have h2 : |U| < 1 := by exact_mod_cast this
        have h3 := abs_lt.mp h2
        have : U = 0 := by omega
        simp [this]
      have hV : (V : ℚ) = 0 := by
        have : |(V : ℚ)| < 1 := by linarith [abs_nonneg (U : ℚ)]
        have h2 : |V| < 1 := by exact_mod_cast this
        have h3 := abs_lt.mp h2
        have : V = 0 := by omega
        simp [this]
      apply hne
      have hU' : U = 0 := by exact_mod_cast hU
      have hV' : V = 0 := by exact_mod_cast hV
      simp [hU', hV']
    have : (1 : ℚ) ≤ price B ε n b := hUV.trans hp
    exact_mod_cast (by linarith : (0 : ℚ) < price B ε n b)
  have hNpos : (0 : ℝ) < |(N : ℝ)| := by
    have : (N : ℝ) ≠ 0 := by exact_mod_cast hN0
    positivity
  have hlog2 : Real.logb 2 |(N : ℝ)| ≤ Real.logb 2 Mx + Real.logb 2 (price B ε n b : ℝ) := by
    rw [← Real.logb_mul (by linarith) hprice.ne']
    exact Real.logb_le_logb_of_le (by norm_num) hNpos hNb
  linarith

end Iff2

end Collatz.L3969

namespace Collatz.L3969

open Finset

section Pigeon

lemma pigeonhole_pair (Q : ℕ) (hQ : 0 < Q) (ρ : ℤ) (β t : ℝ) (ht : 0 < t) (hQt : 1 ≤ (Q : ℝ) * t) :
    ∃ U V : ℤ, (U, V) ≠ ((0 : ℤ), (0 : ℤ)) ∧ (Q : ℤ) ∣ U * ρ + V ∧
      |(U : ℝ)| + |(V : ℝ) - β * U| / t ≤ 6 * Real.sqrt ((Q : ℝ) / t) := by
  haveI : NeZero Q := ⟨hQ.ne'⟩
  have hQr : (0 : ℝ) < Q := by exact_mod_cast hQ
  set s : ℝ := Real.sqrt ((Q : ℝ) / t) with hs
  have hs0 : 0 < s := Real.sqrt_pos.mpr (div_pos hQr ht)
  have hs2 : s ^ 2 = (Q : ℝ) / t := Real.sq_sqrt (div_pos hQr ht).le
  set A : ℝ := 2 * s with hA
  have hA0 : 0 < A := by positivity
  have htA2 : t * A ^ 2 = 4 * Q := by
    rw [hA, mul_pow, hs2]; field_simp; ring
  -- 2tA ≥ 4
  have h2tA : 4 ≤ 2 * t * A := by
    have : (2 * t * A) ^ 2 = 16 * ((Q : ℝ) * t) := by
      have : (2 * t * A) ^ 2 = 4 * t * (t * A ^ 2) := by ring
      rw [this, htA2]; ring
    nlinarith [sq_nonneg (2 * t * A - 4), mul_pos ht hA0]
  have hAQ : A ≤ 2 * Q := by
    have : s ≤ Q := by
      rw [hs]
      apply Real.sqrt_le_iff.mpr
      refine ⟨hQr.le, ?_⟩
      rw [div_le_iff₀ ht]
      nlinarith
    linarith
  set a : ℕ := ⌊A⌋₊ with ha
  set m : ℕ := ⌊2 * t * A⌋₊ with hm
  have ha1 : A < (a : ℝ) + 1 := Nat.lt_floor_add_one A
  have hm1 : 2 * t * A < (m : ℝ) + 1 := Nat.lt_floor_add_one _
  have hale : (a : ℝ) ≤ A := Nat.floor_le hA0.le
  have hmle : (m : ℝ) ≤ 2 * t * A := Nat.floor_le (by positivity)
  have hcard : Q < (a + 1) * m := by
    have hmr : 2 * t * A - 1 < (m : ℝ) := by linarith
    have h1 : A * (2 * t * A - 1) < ((a : ℝ) + 1) * m := by
      apply mul_lt_mul'' ha1 hmr hA0.le (by linarith)
    have h2 : A * (2 * t * A - 1) = 8 * Q - A := by nlinarith
    have : (Q : ℝ) < (((a + 1) * m : ℕ) : ℝ) := by push_cast; nlinarith
    exact_mod_cast this
  -- the map
  let Vf : ℕ × ℕ → ℤ := fun p => ⌈β * p.1 - t * A⌉ + p.2
  let φ : ℕ × ℕ → ZMod Q := fun p => ((p.1 : ℤ) * ρ + Vf p : ℤ)
  obtain ⟨x, hx, y, hy, hxy, hφ⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to
    (s := (range (a + 1)) ×ˢ (range m)) (t := (Finset.univ : Finset (ZMod Q))) (f := φ)
    (by rw [Finset.card_univ, ZMod.card, Finset.card_product, Finset.card_range, Finset.card_range]; exact hcard)
    (fun _ _ => Finset.mem_univ _)
  rw [Finset.mem_product, Finset.mem_range, Finset.mem_range] at hx hy
  refine ⟨(x.1 : ℤ) - y.1, Vf x - Vf y, ?_, ?_, ?_⟩
  · intro h
    simp only [Prod.mk.injEq] at h
    obtain ⟨h1, h2⟩ := h
    apply hxy
    have e1 : x.1 = y.1 := by omega
    have e2 : x.2 = y.2 := by
      simp only [Vf] at h2
      rw [e1] at h2
      omega
    exact Prod.ext e1 e2
  · have := hφ
    simp only [φ] at this
    have h2 := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ (Q : ℕ)).mp this.symm
    have e : ((x.1 : ℤ) * ρ + Vf x) - ((y.1 : ℤ) * ρ + Vf y) = ((x.1 : ℤ) - y.1) * ρ + (Vf x - Vf y) := by ring
    rw [e] at h2
    simpa using h2
  · have hVx : -(t * A) ≤ (Vf x : ℝ) - β * x.1 ∧ (Vf x : ℝ) - β * x.1 ≤ t * A := by
      simp only [Vf]
      push_cast
      have hc1 := Int.le_ceil (β * x.1 - t * A)
      have hc2 := Int.ceil_lt_add_one (β * x.1 - t * A)
      have hk : (x.2 : ℝ) ≤ m - 1 := by
        have : x.2 + 1 ≤ m := by omega
        have : ((x.2 + 1 : ℕ) : ℝ) ≤ m := by exact_mod_cast this
        push_cast at this; linarith
      constructor <;> nlinarith
    have hVy : -(t * A) ≤ (Vf y : ℝ) - β * y.1 ∧ (Vf y : ℝ) - β * y.1 ≤ t * A := by
      simp only [Vf]
      push_cast
      have hc1 := Int.le_ceil (β * y.1 - t * A)
      have hc2 := Int.ceil_lt_add_one (β * y.1 - t * A)
      have hk : (y.2 : ℝ) ≤ m - 1 := by
        have : y.2 + 1 ≤ m := by omega
        have : ((y.2 + 1 : ℕ) : ℝ) ≤ m := by exact_mod_cast this
        push_cast at this; linarith
      constructor <;> nlinarith
    have hU : |(((x.1 : ℤ) - y.1 : ℤ) : ℝ)| ≤ A := by
      have hx1 : (x.1 : ℝ) ≤ A := by
        have : x.1 ≤ a := by omega
        have : (x.1 : ℝ) ≤ a := by exact_mod_cast this
        linarith
      have hy1 : (y.1 : ℝ) ≤ A := by
        have : y.1 ≤ a := by omega
        have : (y.1 : ℝ) ≤ a := by exact_mod_cast this
        linarith
      push_cast
      rw [abs_le]
      constructor <;> nlinarith [(Nat.cast_nonneg x.1 : (0 : ℝ) ≤ x.1), (Nat.cast_nonneg y.1 : (0 : ℝ) ≤ y.1)]
    have hW : |((Vf x - Vf y : ℤ) : ℝ) - β * (((x.1 : ℤ) - y.1 : ℤ) : ℝ)| ≤ 2 * (t * A) := by
      push_cast
      rw [abs_le]
      constructor <;> nlinarith [hVx.1, hVx.2, hVy.1, hVy.2]
    have hW' : |((Vf x - Vf y : ℤ) : ℝ) - β * (((x.1 : ℤ) - y.1 : ℤ) : ℝ)| / t ≤ 2 * A := by
      rw [div_le_iff₀ ht]; nlinarith
    calc |(((x.1 : ℤ) - y.1 : ℤ) : ℝ)| + |((Vf x - Vf y : ℤ) : ℝ) - β * (((x.1 : ℤ) - y.1 : ℤ) : ℝ)| / t
        ≤ A + 2 * A := add_le_add hU hW'
      _ = 6 * s := by rw [hA]; ring

end Pigeon

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Iff3

variable (B : ℕ) (ε : ℕ → ℕ)

lemma norm_ξ_le (hε : True) : ‖ξ ε‖ ≤ 1 := by
  have := ((sourceOrbit ε).1 0).1
  simpa using this

lemma exists_int_approx (H : ℕ) : ∃ ρ : ℤ, ‖((ρ : ℤ) : ℚ_[2]) - ξ ε‖ ≤ (1 / 2 : ℝ) ^ H := by
  have hz : ‖ξ ε‖ ≤ 1 := norm_ξ_le ε trivial
  set z : ℤ_[2] := ⟨ξ ε, hz⟩ with hzdef
  obtain ⟨ρ, hρ⟩ := (PadicInt.denseRange_intCast (p := 2)).exists_dist_lt z
    (show (0 : ℝ) < (1 / 2 : ℝ) ^ H by positivity)
  refine ⟨ρ, ?_⟩
  have h1 : dist z (ρ : ℤ_[2]) = ‖ξ ε - ((ρ : ℤ) : ℚ_[2])‖ := by
    rw [dist_eq_norm]; rfl
  rw [norm_sub_rev, ← h1]; exact hρ.le

lemma norm_pair_le (H : ℕ) (ρ : ℤ) (hρ : ‖((ρ : ℤ) : ℚ_[2]) - ξ ε‖ ≤ (1 / 2 : ℝ) ^ H) (U V : ℤ)
    (hd : ((2 ^ H : ℕ) : ℤ) ∣ U * ρ + V) :
    ‖(U : ℚ_[2]) * ξ ε + (V : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ H := by
  have h1 : ‖((U * ρ + V : ℤ) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ H := by
    have := (Padic.norm_int_le_pow_iff_dvd (p := 2) (U * ρ + V) H).mpr (by simpa using hd)
    simpa [_root_.zpow_neg] using this
  have h2 : ‖(U : ℚ_[2]) * (ξ ε - (ρ : ℚ_[2]))‖ ≤ (1 / 2 : ℝ) ^ H := by
    rw [norm_mul]
    have hU : ‖(U : ℚ_[2])‖ ≤ 1 := Padic.norm_int_le_one U
    have hs : ‖ξ ε - (ρ : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ H := by rw [norm_sub_rev]; exact hρ
    calc ‖(U : ℚ_[2])‖ * ‖ξ ε - (ρ : ℚ_[2])‖ ≤ 1 * (1 / 2 : ℝ) ^ H :=
          mul_le_mul hU hs (norm_nonneg _) (by norm_num)
      _ = _ := one_mul _
  have e : (U : ℚ_[2]) * ξ ε + (V : ℚ_[2]) = (U : ℚ_[2]) * (ξ ε - (ρ : ℚ_[2])) + ((U * ρ + V : ℤ) : ℚ_[2]) := by
    push_cast; ring
  rw [e]
  exact (Padic.nonarchimedean _ _).trans (max_le h2 h1)

lemma val_ge_of_norm (x : ℚ_[2]) (hx : x ≠ 0) (H : ℕ) (h : ‖x‖ ≤ (1 / 2 : ℝ) ^ H) :
    (H : ℤ) ≤ Padic.valuation x := by
  rw [Padic.norm_eq_zpow_neg_valuation hx] at h
  have h2 : (2 : ℝ) ^ (-Padic.valuation x) ≤ 2 ^ (-(H : ℤ)) := by
    simpa [_root_.zpow_neg] using h
  have := (zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℝ) < 2)).mp h2
  linarith

end Iff3

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

section Iff4

variable (B : ℕ) (ε : ℕ → ℕ)

set_option maxHeartbeats 2000000 in
lemma iff_reverse (hε : ∀ i, ε i ≤ B) (hirr : ¬ ∃ x : ℚ, (x : ℚ_[2]) = ξ ε) (M : ℝ) (N₀ : ℕ) :
    ∃ n, N₀ ≤ n ∧ 2 ≤ n ∧ ∃ (U V : ℤ) (b : ℕ → ℚ),
      (U : ℚ_[2]) * ξ ε + (V : ℚ_[2]) ≠ 0 ∧ IsSection B ε n b ∧ img B ε n b = ((U : ℚ), (V : ℚ)) ∧
        M ≤ (Padic.valuation ((U : ℚ_[2]) * ξ ε + (V : ℚ_[2])) : ℝ) -
          Real.logb 2 (price B ε n b : ℝ) := by
  have hL1 : (1 : ℝ) ≤ (L B : ℝ) := by exact_mod_cast L_pos B
  set Ch : ℝ := 11 + 40 * (L B : ℝ) ^ 2 + 150 * (L B : ℝ) + 6 * B * (L B : ℝ) + 4 * B with hCh
  set Ct : ℝ := 5 * B * (L B : ℝ) + 36 * (L B : ℝ) ^ 2 + 85 * (L B : ℝ) + 31 with hCt
  set C : ℝ := Ch + Ct with hC
  have hC0 : 0 ≤ C := by positivity
  set n : ℕ := max (max N₀ 2) (⌈C⌉₊ + ⌈|M|⌉₊ + 12) with hn
  have hn2 : 2 ≤ n := le_trans (le_max_right _ _) (le_max_left _ _)
  have hnN : N₀ ≤ n := le_trans (le_max_left _ _) (le_max_left _ _)
  have hnC : C + |M| + 12 ≤ (n : ℝ) := by
    have h1 : ⌈C⌉₊ + ⌈|M|⌉₊ + 12 ≤ n := le_max_right _ _
    have h2 : C ≤ ⌈C⌉₊ := Nat.le_ceil C
    have h3 : |M| ≤ ⌈|M|⌉₊ := Nat.le_ceil |M|
    have : ((⌈C⌉₊ + ⌈|M|⌉₊ + 12 : ℕ) : ℝ) ≤ n := by exact_mod_cast h1
    push_cast at this; linarith
  refine ⟨n, hnN, hn2, ?_⟩
  have hdet := pm_det_ne B ε n hε hn2
  have hD := D_ne_zero B ε n hε hn2
  obtain ⟨ha1, ha1', ha2⟩ := vM_bounds B ε n hε hn2
  -- asymptotics at n
  have hHas := H_asymp B ε hε n hn2
  have hτas := tau_log B ε n hε hn2
  set t : ℝ := |((tau (vM B ε n) (v0 B ε n) : ℚ) : ℝ)| with ht
  have hτne : tau (vM B ε n) (v0 B ε n) ≠ 0 := by
    unfold tau; exact div_ne_zero hD (by linarith)
  have htpos : 0 < t := by rw [ht]; exact abs_pos.mpr (by exact_mod_cast hτne)
  obtain ⟨g1, g2⟩ := lg3_bounds
  have hnr : (0 : ℝ) ≤ n := by positivity
  have hn1 : (1 : ℝ) ≤ n := by linarith [abs_nonneg M]
  -- the combined size
  have hsum : 30 * (n : ℝ) ^ 2 - C * n ≤ (H B ε n : ℝ) + Real.logb 2 t := by
    rw [abs_le] at hHas hτas
    have hL2 : (1 : ℝ) ≤ (L B : ℝ) ^ 2 := by nlinarith
    have hq : (0 : ℝ) ≤ (L B : ℝ) ^ 2 * (n : ℝ) ^ 2 := by positivity
    have e1 : (30 : ℝ) * n ^ 2 ≤ 30 * ((L B : ℝ) ^ 2 * n ^ 2) := by nlinarith [sq_nonneg (n : ℝ)]
    have e2 : (150 - 60 * Real.logb 2 3) * ((L B : ℝ) ^ 2 * n ^ 2) ≥ 30 * ((L B : ℝ) ^ 2 * n ^ 2) := by nlinarith
    nlinarith [hHas.1, hτas.1]
  have hQt : (1 : ℝ) ≤ ((2 ^ H B ε n : ℕ) : ℝ) * t := by
    have hCn : C * (n : ℝ) ≤ 30 * (n : ℝ) ^ 2 := by
      nlinarith [mul_le_mul_of_nonneg_right (show C ≤ n by linarith [abs_nonneg M]) hnr, sq_nonneg (n : ℝ)]
    have h0 : 0 ≤ (H B ε n : ℝ) + Real.logb 2 t := by linarith
    have : Real.logb 2 (((2 ^ H B ε n : ℕ) : ℝ) * t) = (H B ε n : ℝ) + Real.logb 2 t := by
      rw [Real.logb_mul (by positivity) htpos.ne']
      push_cast
      rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]; ring
    have h1 : 0 ≤ Real.logb 2 (((2 ^ H B ε n : ℕ) : ℝ) * t) := by rw [this]; exact h0
    have := (Real.logb_nonneg_iff (by norm_num : (1 : ℝ) < 2) (by positivity)).mp h1
    exact this
  -- the lattice point
  obtain ⟨ρ, hρ⟩ := exists_int_approx ε (H B ε n)
  obtain ⟨U, V, hUV, hdvd, hbound⟩ := pigeonhole_pair (2 ^ H B ε n) (by positivity) ρ
    ((beta (vM B ε n) : ℚ) : ℝ) t htpos hQt
  have hnorm := norm_pair_le ε (H B ε n) ρ hρ U V (by exact_mod_cast hdvd)
  have hne : (U : ℚ_[2]) * ξ ε + (V : ℚ_[2]) ≠ 0 := by
    intro h
    by_cases hU : U = 0
    · subst hU
      simp only [Int.cast_zero, zero_mul, zero_add] at h
      have hV : V = 0 := by exact_mod_cast h
      subst hV
      exact hUV rfl
    · apply hirr
      refine ⟨-(V : ℚ) / U, ?_⟩
      have hU' : (U : ℚ) ≠ 0 := by exact_mod_cast hU
      have hU'' : (U : ℚ_[2]) ≠ 0 := by exact_mod_cast hU
      push_cast
      field_simp
      linear_combination -h
  obtain ⟨b, hbs⟩ := (lift_unique B ε n hε hn2 ((U : ℚ), (V : ℚ))).exists
  refine ⟨U, V, b, hne, hbs.1, hbs.2, ?_⟩
  have hprice := (bounds_main B ε n hε hn2 b hbs.1).2
  rw [hbs.2] at hprice
  simp only at hprice
  -- price ≤ 1500 sqrt(Q/t)
  have hpr : (price B ε n b : ℝ) ≤ 1500 * Real.sqrt (((2 ^ H B ε n : ℕ) : ℝ) / t) := by
    have h1 : (price B ε n b : ℝ) ≤ 250 * (|(U : ℝ)| + |(V : ℝ) - ((beta (vM B ε n) : ℚ) : ℝ) * U| / t) := by
      have := (Rat.cast_le (K := ℝ)).mpr hprice
      push_cast at this
      rw [ht]
      simpa [Rat.cast_abs] using this
    nlinarith [hbound]
  have hv := val_ge_of_norm _ hne (H B ε n) hnorm
  have hv' : ((H B ε n : ℕ) : ℝ) ≤ (Padic.valuation ((U : ℚ_[2]) * ξ ε + (V : ℚ_[2])) : ℝ) := by
    exact_mod_cast hv
  -- positivity of the price
  have hp := price_ge B ε n b
  rw [hbs.2] at hp
  simp only at hp
  have hprice_pos : (0 : ℝ) < (price B ε n b : ℝ) := by
    have hUV' : (1 : ℚ) ≤ |(U : ℚ)| + |(V : ℚ)| := by
      by_contra hlt
      push Not at hlt
      have hU : U = 0 := by
        have h2 : |U| < 1 := by
          have : |(U : ℚ)| < 1 := by linarith [abs_nonneg (V : ℚ)]
          exact_mod_cast this
        have h3 := abs_lt.mp h2
        omega
      have hV : V = 0 := by
        have h2 : |V| < 1 := by
          have : |(V : ℚ)| < 1 := by linarith [abs_nonneg (U : ℚ)]
          exact_mod_cast this
        have h3 := abs_lt.mp h2
        omega
      exact hUV (by simp [hU, hV])
    have : (1 : ℚ) ≤ price B ε n b := hUV'.trans hp
    exact_mod_cast (by linarith : (0 : ℚ) < price B ε n b)
  -- logs
  have hsq : Real.logb 2 (Real.sqrt (((2 ^ H B ε n : ℕ) : ℝ) / t)) =
      ((H B ε n : ℝ) - Real.logb 2 t) / 2 := by
    have hy : (0 : ℝ) < ((2 ^ H B ε n : ℕ) : ℝ) / t := by positivity
    have h2 : Real.sqrt (((2 ^ H B ε n : ℕ) : ℝ) / t) ^ 2 = ((2 ^ H B ε n : ℕ) : ℝ) / t :=
      Real.sq_sqrt hy.le
    have h3 := congrArg (Real.logb 2) h2
    rw [Real.logb_pow] at h3
    have h4 : Real.logb 2 (((2 ^ H B ε n : ℕ) : ℝ) / t) = (H B ε n : ℝ) - Real.logb 2 t := by
      rw [Real.logb_div (by positivity) htpos.ne']
      push_cast
      rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]; ring
    rw [h4] at h3
    push_cast at h3 ⊢
    linarith
  have hsqpos : (0 : ℝ) < Real.sqrt (((2 ^ H B ε n : ℕ) : ℝ) / t) := Real.sqrt_pos.mpr (by positivity)
  have hlogp : Real.logb 2 (price B ε n b : ℝ) ≤
      Real.logb 2 1500 + ((H B ε n : ℝ) - Real.logb 2 t) / 2 := by
    calc Real.logb 2 (price B ε n b : ℝ) ≤ Real.logb 2 (1500 * Real.sqrt (((2 ^ H B ε n : ℕ) : ℝ) / t)) :=
          Real.logb_le_logb_of_le (by norm_num) hprice_pos hpr
      _ = Real.logb 2 1500 + ((H B ε n : ℝ) - Real.logb 2 t) / 2 := by
          rw [Real.logb_mul (by norm_num) hsqpos.ne', hsq]
  have h1500 : Real.logb 2 1500 ≤ 11 := by
    rw [Real.logb_le_iff_le_rpow (by norm_num) (by norm_num)]; norm_num
  have hCn : C * (n : ℝ) ≤ (n : ℝ) ^ 2 := by
    nlinarith [mul_le_mul_of_nonneg_right (show C ≤ n by linarith [abs_nonneg M]) hnr]
  have hM : M ≤ (n : ℝ) := by linarith [le_abs_self M, abs_nonneg M]
  have hsq12 : 12 * (n : ℝ) ≤ (n : ℝ) ^ 2 := by nlinarith [abs_nonneg M]
  linarith [hv', hlogp, h1500, hsum, hCn, hM, hsq12]

end Iff4

end Collatz.L3969

namespace Collatz.L3969

open Finset Matrix

theorem claim : statement := by
  refine ⟨fun B ε hε => ⟨sourceOrbit ε, fun i => v2_μ B ε i,
    fun N k hN hNk => T_bounds B ε hε N k hN hNk, tendingH1_word ε, ?_, ?_⟩, ?_⟩
  · intro n hn
    have hdet := pm_det_ne B ε n hε hn
    have hsec_kernel : sectionImage B ε n ⊆ kernelImage B ε n := by
      rintro z ⟨b, hb, hint, rfl⟩
      exact ⟨b, hb.1, hint, rfl⟩
    have hsv : sectionImage B ε n = valueSet B ε n :=
      Set.Subset.antisymm ((hsec_kernel.trans (kernelImage_sub B ε n hε hn)))
        (valueSet_sub_sectionImage B ε n hε hn)
    refine ⟨⟨secVec B ε n 1 0, secVec B ε n 0 1,
      (isBasis_iff B ε n hε hn _ _).mpr ⟨rfl, rfl⟩⟩, lift_unique B ε n hε hn, hsv,
      Set.Subset.antisymm (kernelImage_sub B ε n hε hn)
        ((valueSet_sub_sectionImage B ε n hε hn).trans hsec_kernel), ?_, ?_⟩
    · intro bm b0 hbasis
      obtain ⟨rfl, rfl⟩ := (isBasis_iff B ε n hε hn bm b0).mp hbasis
      obtain ⟨ha1, ha1', ha2⟩ := vM_bounds B ε n hε hn
      have hD := D_ne_zero B ε n hε hn
      refine ⟨?_, ?_, ?_, det_identity B ε n hε hn⟩
      · show 0 < (vM B ε n).2 / (vM B ε n).1
        exact div_pos ha2 (by linarith)
      · show tau (vM B ε n) (v0 B ε n) ≠ 0
        unfold tau; exact div_ne_zero hD (by linarith)
      · intro z b hb hz
        subst hz
        exact bounds_main B ε n hε hn b hb
    · intro U V b hUV hb himg Tc hTc hcl
      have hg : Int.gcd U V ≠ 0 := by
        intro h
        rw [Int.gcd_eq_zero_iff] at h
        exact hUV (by simp [h.1, h.2])
      rcases primitive_price B ε n U V b Tc hTc with h | h
      · exact h
      · exact absurd h hg
  · refine ⟨fun h => ?_, fun hirr M N₀ => iff_reverse B ε hε hirr M N₀⟩
    rintro ⟨x, hx⟩
    obtain ⟨M0, hM0⟩ := gain_bounded B ε x hx
    obtain ⟨n, _, hn2, U, V, b, hne, hbs, himg, hM⟩ := h (M0 + 1) 0
    have := hM0 n U V b hne himg
    linarith
  · intro B
    refine ⟨(11 + 40 * (L B : ℝ) ^ 2 + 150 * L B + 6 * B * L B + 4 * B) +
      (5 * B * L B + 36 * (L B : ℝ) ^ 2 + 85 * L B + 31), fun ε hε n hn => ⟨?_, ?_⟩⟩
    · have := H_asymp B ε hε n hn
      have hn0 : (0 : ℝ) ≤ n := by positivity
      have hB0 : (0 : ℝ) ≤ B := by positivity
      have hL0 : (0 : ℝ) ≤ L B := by positivity
      nlinarith [mul_nonneg (show (0 : ℝ) ≤ 5 * B * L B + 36 * (L B : ℝ) ^ 2 + 85 * L B + 31 by positivity) hn0]
    · intro bm b0 hbasis
      obtain ⟨rfl, rfl⟩ := (isBasis_iff B ε n hε hn bm b0).mp hbasis
      have := tau_log B ε n hε hn
      show |Real.logb 2 |((tau (vM B ε n) (v0 B ε n) : ℚ) : ℝ)| -
        (75 - 60 * Real.logb 2 3) * (L B : ℝ) ^ 2 * (n : ℝ) ^ 2| ≤ _
      have hn0 : (0 : ℝ) ≤ n := by positivity
      have hB0 : (0 : ℝ) ≤ B := by positivity
      have hL0 : (0 : ℝ) ≤ L B := by positivity
      nlinarith [mul_nonneg (show (0 : ℝ) ≤ 11 + 40 * (L B : ℝ) ^ 2 + 150 * L B + 6 * B * L B + 4 * B by positivity) hn0]

end Collatz.L3969
