/-
Collatz/G0Cycles/L902_PositiveInverseGreenPotential/Proof.lean -- proof of
claim L902.

Wiki claim: wiki/theory/g0_cycles/L902_positive_inverse_green_potential (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Constants: `2^(-sigma) = b`, `sigma > 1` from `b < 1/2`, and
  `Lambda > 0` (`two_rpow_neg_sigma`, `one_lt_sigma`, `lam_pos`).
* Inverse edges are forward Syracuse steps: for odd `n`, the admissible
  exponents `a` correspond bijectively to the odd `y` with `U(y) = n`
  (`U = syracuse`), with `a = v_2(3y+1)` (`childEquiv`), so the operator
  sum is reindexed over predecessors (`tsum_children`).
* The edge factorization `3p b^(a-1) = Lambda (n/y)^sigma q_sigma(y)`
  (`weight_eq`) telescopes: `f_m(n) = Lambda^m n^sigma` times the sum
  over `z` with `U^m(z) = n` of `z^(-sigma)` times the path product of
  `q_sigma` (`iter_eq`, display (1) of the proof page).
* Every path factor lies in `[0,1]`, so the path sum is at most
  `Z_sigma` (`pathSum_le_zeta`, the iterate bound); the odd zeta bound
  telescopes the Bernoulli inequality
  `(u+2)^(-sigma) <= (u^(1-sigma) - (u+2)^(1-sigma))/(2(sigma-1))`
  (`step_le`, `odd_partial`, `zeta_le`).
* Visits: along one forward orbit the path product at a visit to `n` is
  at most `q_sigma(n)` to the number of earlier visits (`pathW_le_count`),
  and that count is injective on visit times, so the visits contribute at
  most the geometric sum `1/(1-q_sigma(n))` (`visits_le`); interchanging
  the nonnegative sums bounds `V` (`sum_pathSum_le`, `greenV_le`).
* The drift identity interchanges the operator and the series
  (`transfer_greenV`); the all-ones inverse path from `n_t = 2*3^t-1`
  gives `f_t(n_t) >= (3p)^t` (`iter_chain`), hence the growth bound, and
  the ratio `Lambda (V-1)/V` along `n_t` approaches `Lambda`
  (`exists_ratio_gt`), proving the supremum and the absence of a smaller
  contraction factor.
-/
import Collatz.G0Cycles.L902_PositiveInverseGreenPotential.Statement
import Collatz.Core

namespace Collatz.L902

open scoped ENNReal

/-! ## The constants -/

theorem two_rpow_neg_sigma {p : ℝ} (hp1 : p < 1) : (2 : ℝ) ^ (-sigma p) = 1 - p := by
  rw [sigma, neg_neg, Real.rpow_logb (by norm_num) (by norm_num) (by linarith)]

theorem one_lt_sigma {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) : 1 < sigma p := by
  have h : Real.logb 2 (1 - p) < -1 := by
    rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by linarith), Real.rpow_neg_one]
    linarith
  rw [sigma]
  linarith

theorem lam_pos {p : ℝ} (hp : 1 / 2 < p) : 0 < lam p := by
  have h := Real.rpow_pos_of_pos (by norm_num : (0 : ℝ) < 2 / 3) (sigma p)
  unfold lam
  have : (0 : ℝ) < p := by linarith
  positivity

theorem qSigma_nonneg (σ : ℝ) (n : ℕ) : 0 ≤ qSigma σ n :=
  Real.rpow_nonneg (by positivity) _

theorem qSigma_le_one {σ : ℝ} (hσ : 0 ≤ σ) (n : ℕ) : qSigma σ n ≤ 1 :=
  Real.rpow_le_one (by positivity) (by rw [div_le_one (by positivity)]; linarith) hσ

theorem qSigma_lt_one {σ : ℝ} (hσ : 0 < σ) (n : ℕ) : qSigma σ n < 1 :=
  Real.rpow_lt_one (by positivity) (by rw [div_lt_one (by positivity)]; linarith) hσ

theorem qSigma_le {σ : ℝ} (hσ : 1 ≤ σ) {n : ℕ} (hn : 1 ≤ n) :
    qSigma σ n ≤ 3 * n / (3 * n + 1) := by
  have hn0 : (0 : ℝ) < n := by exact_mod_cast hn
  have h := Real.rpow_le_rpow_of_exponent_ge (x := 3 * (n : ℝ) / (3 * n + 1))
    (by positivity) (by rw [div_le_one (by positivity)]; linarith) hσ
  rwa [Real.rpow_one] at h

/-! ## Inverse edges as forward Syracuse steps -/

/-- `v_2(3z+1)`, the exponent of the forward step from `z`. -/
def nu (z : ℕ) : ℕ :=
  padicValNat 2 (3 * z + 1)

theorem two_pow_nu_mul_syracuse (z : ℕ) : 2 ^ nu z * syracuse z = 3 * z + 1 :=
  two_pow_padicValNat_mul_oddPart _

theorem syracuse_odd (z : ℕ) : Odd (syracuse z) := by
  rcases Nat.even_or_odd (syracuse z) with ⟨k, hk⟩ | h
  · exfalso
    apply pow_succ_padicValNat_not_dvd (p := 2) (n := 3 * z + 1) (by omega)
    refine ⟨k, ?_⟩
    have h := two_pow_nu_mul_syracuse z
    rw [hk, nu] at h
    exact h.symm.trans (by ring)
  · exact h

theorem syracuse_iterate_odd {z : ℕ} (hz : Odd z) (m : ℕ) : Odd (syracuse^[m] z) := by
  cases m with
  | zero => exact hz
  | succ m => rw [Function.iterate_succ_apply']; exact syracuse_odd _

theorem one_le_nu {z : ℕ} (hz : Odd z) : 1 ≤ nu z := by
  obtain ⟨k, rfl⟩ := hz
  exact one_le_padicValNat_of_dvd (by omega) ⟨3 * k + 2, by ring⟩

theorem child_spec {n a : ℕ} (hn : Odd n) (h3 : 3 ∣ 2 ^ a * n - 1) :
    3 * ((2 ^ a * n - 1) / 3) + 1 = 2 ^ a * n := by
  have hn0 : n ≠ 0 := by rintro rfl; exact (Nat.not_odd_zero hn)
  have hpos : 1 ≤ 2 ^ a * n := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have := Nat.mul_div_cancel' h3
  omega

theorem odd_of_three_mul_add_one {y a n : ℕ} (ha : 1 ≤ a) (h : 3 * y + 1 = 2 ^ a * n) :
    Odd y := by
  obtain ⟨k, rfl⟩ : ∃ k, a = k + 1 := ⟨a - 1, by omega⟩
  have h2 : 2 ∣ 3 * y + 1 := ⟨2 ^ k * n, by rw [h]; ring⟩
  rw [Nat.odd_iff]
  omega

theorem syracuse_of_eq {y a n : ℕ} (hn : Odd n) (h : 3 * y + 1 = 2 ^ a * n) :
    syracuse y = n := by
  unfold syracuse
  rw [h]
  exact oddPart_two_pow_mul hn

theorem nu_of_eq {y a n : ℕ} (hn : Odd n) (h : 3 * y + 1 = 2 ^ a * n) : nu y = a := by
  have hn0 : 0 < n := by rcases hn with ⟨k, rfl⟩; omega
  have h1 := two_pow_nu_mul_syracuse y
  rw [syracuse_of_eq hn h, h] at h1
  exact Nat.pow_right_injective (le_refl 2) (Nat.eq_of_mul_eq_mul_right hn0 h1)

/-- For odd `n`, the admissible inverse exponents are the forward exponents
of the odd predecessors `y` with `U(y) = n`. -/
def childEquiv {n : ℕ} (hn : Odd n) :
    ({a : ℕ | 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1} : Set ℕ) ≃
      ({y : ℕ | Odd y ∧ syracuse y = n} : Set ℕ) where
  toFun a := ⟨(2 ^ a.1 * n - 1) / 3,
    odd_of_three_mul_add_one a.2.1 (child_spec hn a.2.2),
    syracuse_of_eq hn (child_spec hn a.2.2)⟩
  invFun y := ⟨nu y.1, one_le_nu y.2.1, by
    have h := two_pow_nu_mul_syracuse y.1
    rw [y.2.2] at h
    rw [h]
    exact ⟨y.1, by omega⟩⟩
  left_inv a := Subtype.ext (nu_of_eq hn (child_spec hn a.2.2))
  right_inv y := by
    apply Subtype.ext
    have h := two_pow_nu_mul_syracuse y.1
    rw [y.2.2] at h
    show (2 ^ nu y.1 * n - 1) / 3 = y.1
    rw [h]
    omega

theorem tsum_children {n : ℕ} (hn : Odd n) (F : ℕ → ℕ → ℝ≥0∞) :
    (∑' a : ℕ, if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then F a ((2 ^ a * n - 1) / 3) else 0) =
      ∑' y : ℕ, if Odd y ∧ syracuse y = n then F (nu y) y else 0 := by
  have h1 := tsum_subtype ({a : ℕ | 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1} : Set ℕ)
    (fun a => F a ((2 ^ a * n - 1) / 3))
  have h2 := tsum_subtype ({y : ℕ | Odd y ∧ syracuse y = n} : Set ℕ) (fun y => F (nu y) y)
  simp only [Set.indicator_apply, Set.mem_ofPred_eq] at h1 h2
  rw [← h1, ← h2, ← Equiv.tsum_eq (childEquiv hn)]
  refine tsum_congr fun a => ?_
  show F a.1 ((2 ^ a.1 * n - 1) / 3) = F (nu ((2 ^ a.1 * n - 1) / 3)) ((2 ^ a.1 * n - 1) / 3)
  rw [nu_of_eq hn (child_spec hn a.2.2)]

/-! ## Telescoping the edge weights along forward paths -/

/-- The path product `prod_{i<m} q_sigma(U^i z)` along the forward orbit
of `z`. -/
noncomputable def pathW (σ : ℝ) (z m : ℕ) : ℝ :=
  ∏ i ∈ Finset.range m, qSigma σ (syracuse^[i] z)

theorem pathW_nonneg (σ : ℝ) (z m : ℕ) : 0 ≤ pathW σ z m :=
  Finset.prod_nonneg fun _ _ => qSigma_nonneg _ _

theorem pathW_le_one {σ : ℝ} (hσ : 0 ≤ σ) (z m : ℕ) : pathW σ z m ≤ 1 :=
  Finset.prod_le_one₀ (fun _ _ => qSigma_nonneg _ _) fun _ _ => qSigma_le_one hσ _

theorem pathW_succ (σ : ℝ) (z m : ℕ) :
    pathW σ z (m + 1) = pathW σ z m * qSigma σ (syracuse^[m] z) :=
  Finset.prod_range_succ _ _

/-- The right side of display (1): the sum over `z` with `U^m(z) = n` of
`z^(-sigma)` times the path product. -/
noncomputable def pathSum (σ : ℝ) (m n : ℕ) : ℝ≥0∞ :=
  ∑' z : ℕ, if Odd z ∧ syracuse^[m] z = n then
    ENNReal.ofReal ((z : ℝ) ^ (-σ) * pathW σ z m) else 0

theorem pathSum_succ (σ : ℝ) (m n : ℕ) :
    (∑' y : ℕ, if Odd y ∧ syracuse y = n then
        ENNReal.ofReal (qSigma σ y) * pathSum σ m y else 0) = pathSum σ (m + 1) n := by
  have h : ∀ y : ℕ, (if Odd y ∧ syracuse y = n then
      ENNReal.ofReal (qSigma σ y) * pathSum σ m y else 0) =
      ∑' z : ℕ, if Odd z ∧ syracuse^[m] z = y ∧ syracuse y = n then
        ENNReal.ofReal ((z : ℝ) ^ (-σ) * pathW σ z (m + 1)) else 0 := by
    intro y
    by_cases hy : Odd y ∧ syracuse y = n
    · rw [ite_eq_left hy, pathSum, ← ENNReal.tsum_mul_left]
      refine tsum_congr fun z => ?_
      by_cases hz : Odd z ∧ syracuse^[m] z = y
      · rw [ite_eq_left hz, ite_eq_left ⟨hz.1, hz.2, hy.2⟩, ← ENNReal.ofReal_mul (qSigma_nonneg _ _),
          pathW_succ, hz.2]
        congr 1
        ring
      · rw [ite_eq_right hz, ite_eq_right (fun h => hz ⟨h.1, h.2.1⟩), mul_zero]
    · rw [ite_eq_right hy]
      symm
      refine ENNReal.tsum_eq_zero.mpr fun z => ?_
      rw [ite_eq_right]
      rintro ⟨hz, rfl, h2⟩
      exact hy ⟨syracuse_iterate_odd hz m, h2⟩
  rw [tsum_congr h, ENNReal.tsum_comm, pathSum]
  refine tsum_congr fun z => ?_
  rw [tsum_eq_single (syracuse^[m] z)]
  · rw [Function.iterate_succ_apply']
    by_cases hz : Odd z ∧ syracuse (syracuse^[m] z) = n
    · rw [ite_eq_left ⟨hz.1, rfl, hz.2⟩, ite_eq_left hz]
    · rw [ite_eq_right (fun h => hz ⟨h.1, h.2.2⟩), ite_eq_right hz]
  · intro y hy
    rw [ite_eq_right]
    rintro ⟨_, h, _⟩
    exact hy h.symm

/-- The edge factorization `3p b^(a-1) = Lambda (n/y)^sigma q_sigma(y)`,
multiplied through by `Lambda^m y^sigma`. -/
theorem weight_eq {p : ℝ} (hp1 : p < 1) {a n y : ℕ} (ha : 1 ≤ a)
    (hy : 3 * y + 1 = 2 ^ a * n) (m : ℕ) :
    3 * p * (1 - p) ^ (a - 1) * (lam p ^ m * (y : ℝ) ^ sigma p) =
      lam p ^ (m + 1) * (n : ℝ) ^ sigma p * qSigma (sigma p) y := by
  have hn0 : n ≠ 0 := by rintro rfl; simp at hy
  have hn : (0 : ℝ) < n := by exact_mod_cast Nat.pos_of_ne_zero hn0
  have hB : (0 : ℝ) < 2 ^ sigma p := Real.rpow_pos_of_pos (by norm_num) _
  have h3 : (0 : ℝ) < 3 ^ sigma p := Real.rpow_pos_of_pos (by norm_num) _
  have hnσ : (0 : ℝ) < (n : ℝ) ^ sigma p := Real.rpow_pos_of_pos hn _
  have hb : 1 - p = ((2 : ℝ) ^ sigma p)⁻¹ := by
    rw [← two_rpow_neg_sigma hp1, Real.rpow_neg (by norm_num)]
  have h23 : (2 / 3 : ℝ) ^ sigma p = 2 ^ sigma p / 3 ^ sigma p :=
    Real.div_rpow (by norm_num) (by norm_num) _
  have hyR : 3 * (y : ℝ) + 1 = 2 ^ a * n := by exact_mod_cast hy
  have hq : qSigma (sigma p) y =
      3 ^ sigma p * (y : ℝ) ^ sigma p / ((2 ^ sigma p) ^ a * (n : ℝ) ^ sigma p) := by
    rw [qSigma, hyR, Real.div_rpow (by positivity) (by positivity),
      Real.mul_rpow (by norm_num) (by positivity), Real.mul_rpow (by positivity) (by positivity)]
    congr 2
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), mul_comm, Real.rpow_mul (by norm_num),
      Real.rpow_natCast]
  obtain ⟨k, rfl⟩ : ∃ k, a = k + 1 := ⟨a - 1, by omega⟩
  rw [Nat.add_sub_cancel, hq, hb, lam, h23, inv_pow, pow_succ (2 ^ sigma p)]
  have hBk : (0 : ℝ) < (2 ^ sigma p) ^ k := pow_pos hB k
  have e : (3 : ℝ) ^ sigma p * (3 ^ sigma p)⁻¹ = 1 := mul_inv_cancel₀ h3.ne'
  field_simp
  linear_combination (-(p * p ^ m * 2 ^ sigma p * (2 ^ sigma p) ^ m * (3 ^ sigma p)⁻¹ ^ m *
    (y : ℝ) ^ sigma p * 3 ^ m * 3)) * e

theorem iter_succ (p : ℝ) (m : ℕ) : iter p (m + 1) = transfer p (iter p m) :=
  Function.iterate_succ_apply' _ _ _

/-- Display (1): `f_m(n) = Lambda^m n^sigma` times the path sum. -/
theorem iter_eq {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) (m : ℕ) {n : ℕ} (hn : Odd n) :
    iter p m n = ENNReal.ofReal (lam p ^ m * (n : ℝ) ^ sigma p) * pathSum (sigma p) m n := by
  have hσ : 0 ≤ sigma p := (one_lt_sigma hp hp1).le.trans' zero_le_one
  induction m generalizing n with
  | zero =>
    have hn0 : (0 : ℝ) < n := by exact_mod_cast hn.pos
    have h0 : pathSum (sigma p) 0 n = ENNReal.ofReal ((n : ℝ) ^ (-sigma p)) := by
      rw [pathSum, tsum_eq_single n]
      · simp [hn, pathW]
      · intro z hz
        simp [hz]
    rw [h0, ← ENNReal.ofReal_mul (by positivity), Real.rpow_neg hn0.le, pow_zero, one_mul,
      mul_inv_cancel₀ (Real.rpow_pos_of_pos hn0 _).ne', ENNReal.ofReal_one]
    rfl
  | succ m ih =>
    rw [iter_succ, transfer,
      tsum_children hn (fun a y => ENNReal.ofReal (3 * p * (1 - p) ^ (a - 1)) * iter p m y)]
    have hterm : ∀ y : ℕ, (if Odd y ∧ syracuse y = n then
        ENNReal.ofReal (3 * p * (1 - p) ^ (nu y - 1)) * iter p m y else 0) =
        ENNReal.ofReal (lam p ^ (m + 1) * (n : ℝ) ^ sigma p) *
          (if Odd y ∧ syracuse y = n then
            ENNReal.ofReal (qSigma (sigma p) y) * pathSum (sigma p) m y else 0) := by
      intro y
      split_ifs with hy
      · have hedge : 3 * y + 1 = 2 ^ nu y * n := by
          rw [← hy.2]; exact (two_pow_nu_mul_syracuse y).symm
        have hp0 : (0 : ℝ) ≤ 3 * p * (1 - p) ^ (nu y - 1) := by
          have : (0 : ℝ) ≤ 1 - p := by linarith
          have : (0 : ℝ) ≤ p := by linarith
          positivity
        rw [ih hy.1, ← mul_assoc, ← ENNReal.ofReal_mul hp0,
          weight_eq hp1 (one_le_nu hy.1) hedge, ENNReal.ofReal_mul, mul_assoc]
        have := lam_pos hp
        have : (0 : ℝ) < n := by exact_mod_cast hn.pos
        positivity
      · simp
    rw [tsum_congr hterm, ENNReal.tsum_mul_left, pathSum_succ]

/-! ## The iterate bound and the odd zeta bound -/

theorem pathSum_le_zeta {σ : ℝ} (hσ : 0 ≤ σ) (m n : ℕ) : pathSum σ m n ≤ zeta σ := by
  refine ENNReal.tsum_le_tsum fun z => ?_
  by_cases hz : Odd z ∧ syracuse^[m] z = n
  · rw [ite_eq_left hz, ite_eq_left hz.1]
    exact ENNReal.ofReal_le_ofReal
      (mul_le_of_le_one_right (Real.rpow_nonneg (Nat.cast_nonneg z) _) (pathW_le_one hσ z m))
  · rw [ite_eq_right hz]
    exact bot_le

theorem iter_le {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) (m : ℕ) {n : ℕ} (hn : Odd n) :
    iter p m n ≤ ENNReal.ofReal (lam p ^ m * (n : ℝ) ^ sigma p) * zeta (sigma p) := by
  rw [iter_eq hp hp1 m hn]
  gcongr
  exact pathSum_le_zeta (by linarith [one_lt_sigma hp hp1]) m n

/-- Bernoulli's inequality in the form `1 + s(1 - 1/y) <= y^s`. -/
theorem bernoulli_aux {s y : ℝ} (hs : 0 < s) (hy : 1 ≤ y) : 1 + s * (1 - 1 / y) ≤ y ^ s := by
  have hy0 : 0 < y := by linarith
  have hb := one_add_mul_self_le_rpow_one_add (s := y - 1) (by linarith) (p := s + 1)
    (by linarith)
  rw [show 1 + (y - 1) = y by ring, Real.rpow_add_one hy0.ne'] at hb
  have e : (1 + s * (1 - 1 / y)) * y = 1 + (s + 1) * (y - 1) := by
    field_simp
    ring
  exact le_of_mul_le_mul_right (by rw [e]; exact hb) hy0

/-- One telescoping step: `(u+2)^(-sigma) <=
(u^(-(sigma-1)) - (u+2)^(-(sigma-1)))/(2(sigma-1))`. -/
theorem step_le {σ u : ℝ} (hσ : 1 < σ) (hu : 0 < u) :
    (u + 2) ^ (-σ) ≤ (u ^ (-(σ - 1)) - (u + 2) ^ (-(σ - 1))) / (2 * (σ - 1)) := by
  set s := σ - 1 with hs
  have hs0 : 0 < s := by linarith
  set v := u + 2 with hv
  have hv0 : 0 < v := by linarith
  have hB := bernoulli_aux hs0 (show 1 ≤ v / u by rw [le_div_iff₀ hu]; linarith)
  have hvs : 0 < v ^ (-s) := Real.rpow_pos_of_pos hv0 _
  have hu' : u ^ (-s) = (v / u) ^ s * v ^ (-s) := by
    rw [Real.div_rpow hv0.le hu.le, Real.rpow_neg hv0.le, Real.rpow_neg hu.le]
    have : (0 : ℝ) < v ^ s := Real.rpow_pos_of_pos hv0 _
    field_simp
  have hvσ : v ^ (-σ) = v ^ (-s) / v := by
    rw [← Real.rpow_sub_one hv0.ne']
    congr 1
    ring
  rw [hu', hvσ, le_div_iff₀ (by linarith)]
  have key : 2 * s * (v ^ (-s) / v) = v ^ (-s) * (s * (1 - 1 / (v / u))) := by
    field_simp
    rw [hv]
    ring
  nlinarith [mul_le_mul_of_nonneg_left hB hvs.le]

theorem odd_partial {σ : ℝ} (hσ : 1 < σ) (N : ℕ) :
    ∑ k ∈ Finset.range (N + 1), (2 * (k : ℝ) + 1) ^ (-σ) ≤
      1 + (1 - (2 * (N : ℝ) + 1) ^ (-(σ - 1))) / (2 * (σ - 1)) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ]
    have hstep := step_le hσ (show (0 : ℝ) < 2 * N + 1 by positivity)
    have e1 : 2 * ((N + 1 : ℕ) : ℝ) + 1 = 2 * N + 1 + 2 := by push_cast; ring
    rw [e1]
    have e2 : (1 - (2 * (N : ℝ) + 1) ^ (-(σ - 1))) / (2 * (σ - 1)) +
        ((2 * (N : ℝ) + 1) ^ (-(σ - 1)) - (2 * N + 1 + 2) ^ (-(σ - 1))) / (2 * (σ - 1)) =
        (1 - (2 * (N : ℝ) + 1 + 2) ^ (-(σ - 1))) / (2 * (σ - 1)) := by
      ring
    linarith

theorem zeta_eq (σ : ℝ) :
    zeta σ = ∑' k : ℕ, ENNReal.ofReal ((2 * (k : ℝ) + 1) ^ (-σ)) := by
  have hinj : Function.Injective (fun k : ℕ => 2 * k + 1) := fun a b h => by
    simp only at h
    omega
  have hsupp : Function.support
      (fun z : ℕ => if Odd z then ENNReal.ofReal ((z : ℝ) ^ (-σ)) else 0) ⊆
        Set.range (fun k : ℕ => 2 * k + 1) := by
    intro z hz
    by_cases h : Odd z
    · obtain ⟨k, hk⟩ := h
      exact ⟨k, hk.symm⟩
    · exact absurd (by simp [h]) hz
  rw [zeta, ← hinj.tsum_eq hsupp]
  refine tsum_congr fun k => ?_
  simp

theorem zeta_le {σ : ℝ} (hσ : 1 < σ) : zeta σ ≤ ENNReal.ofReal (1 + 1 / (2 * (σ - 1))) := by
  rw [zeta_eq]
  refine ENNReal.tsum_le_of_sum_range_le fun N => ?_
  cases N with
  | zero => simp
  | succ N =>
    rw [← ENNReal.ofReal_sum_of_nonneg (fun k _ => Real.rpow_nonneg (by positivity) _)]
    refine ENNReal.ofReal_le_ofReal ((odd_partial hσ N).trans ?_)
    have h0 : 0 ≤ (2 * (N : ℝ) + 1) ^ (-(σ - 1)) := Real.rpow_nonneg (by positivity) _
    have h1 : 0 < 2 * (σ - 1) := by linarith
    have : (1 - (2 * (N : ℝ) + 1) ^ (-(σ - 1))) / (2 * (σ - 1)) ≤ 1 / (2 * (σ - 1)) :=
      div_le_div_of_nonneg_right (by linarith) h1.le
    linarith

/-! ## Geometric loss at successive visits -/

/-- The path product at time `m` is at most `q_sigma(n)` to the number of
earlier visits to `n`. -/
theorem pathW_le_count {σ : ℝ} (hσ : 0 ≤ σ) (z n m : ℕ) :
    pathW σ z m ≤ qSigma σ n ^ Nat.count (fun i => syracuse^[i] z = n) m := by
  induction m with
  | zero => simp [pathW]
  | succ m ih =>
    rw [pathW_succ, Nat.count_succ]
    by_cases h : syracuse^[m] z = n
    · rw [ite_eq_left h, pow_succ, h]
      exact mul_le_mul_of_nonneg_right ih (qSigma_nonneg _ _)
    · rw [ite_eq_right h, add_zero]
      exact (mul_le_of_le_one_right (pathW_nonneg _ _ _) (qSigma_le_one hσ _)).trans ih

/-- The visits of one forward orbit to `n` contribute at most
`1/(1-q_sigma(n))`. -/
theorem visits_le {σ : ℝ} (hσ : 0 ≤ σ) (z n : ℕ) :
    (∑' m : ℕ, if syracuse^[m] z = n then ENNReal.ofReal (pathW σ z m) else 0) ≤
      (1 - ENNReal.ofReal (qSigma σ n))⁻¹ := by
  have hsub := tsum_subtype ({m : ℕ | syracuse^[m] z = n} : Set ℕ)
    (fun m => ENNReal.ofReal (qSigma σ n) ^ Nat.count (fun i => syracuse^[i] z = n) m)
  simp only [Set.indicator_apply, Set.mem_ofPred_eq] at hsub
  calc (∑' m : ℕ, if syracuse^[m] z = n then ENNReal.ofReal (pathW σ z m) else 0)
      ≤ ∑' m : ℕ, if syracuse^[m] z = n then
          ENNReal.ofReal (qSigma σ n) ^ Nat.count (fun i => syracuse^[i] z = n) m else 0 := by
        refine ENNReal.tsum_le_tsum fun m => ?_
        split_ifs
        · rw [← ENNReal.ofReal_pow (qSigma_nonneg _ _)]
          exact ENNReal.ofReal_le_ofReal (pathW_le_count hσ z n m)
        · exact le_rfl
    _ = ∑' m : ({m : ℕ | syracuse^[m] z = n} : Set ℕ),
          ENNReal.ofReal (qSigma σ n) ^ Nat.count (fun i => syracuse^[i] z = n) m := hsub.symm
    _ ≤ ∑' k : ℕ, ENNReal.ofReal (qSigma σ n) ^ k :=
        ENNReal.tsum_comp_le_tsum_of_injective
          (fun a b h => Subtype.ext (Nat.count_injective a.2 b.2 h)) _
    _ = _ := ENNReal.tsum_geometric _

theorem sum_pathSum_le {σ : ℝ} (hσ : 0 ≤ σ) (n : ℕ) :
    ∑' m : ℕ, pathSum σ m n ≤ zeta σ * (1 - ENNReal.ofReal (qSigma σ n))⁻¹ := by
  unfold pathSum
  rw [ENNReal.tsum_comm, zeta, ← ENNReal.tsum_mul_right]
  refine ENNReal.tsum_le_tsum fun z => ?_
  by_cases hz : Odd z
  · rw [ite_eq_left hz]
    calc (∑' m : ℕ, if Odd z ∧ syracuse^[m] z = n then
            ENNReal.ofReal ((z : ℝ) ^ (-σ) * pathW σ z m) else 0)
        = ENNReal.ofReal ((z : ℝ) ^ (-σ)) *
            ∑' m : ℕ, if syracuse^[m] z = n then ENNReal.ofReal (pathW σ z m) else 0 := by
          rw [← ENNReal.tsum_mul_left]
          refine tsum_congr fun m => ?_
          by_cases hm : syracuse^[m] z = n
          · rw [ite_eq_left ⟨hz, hm⟩, ite_eq_left hm,
              ENNReal.ofReal_mul (Real.rpow_nonneg (Nat.cast_nonneg z) _)]
          · rw [ite_eq_right (fun h => hm h.2), ite_eq_right hm, mul_zero]
      _ ≤ _ := by
          gcongr
          exact visits_le hσ z n
  · simp [hz]

/-! ## The Green potential: bounds, drift, growth -/

theorem greenV_eq {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) {n : ℕ} (hn : Odd n) :
    greenV p n = ENNReal.ofReal ((n : ℝ) ^ sigma p) * ∑' m : ℕ, pathSum (sigma p) m n := by
  rw [greenV, ← ENNReal.tsum_mul_left]
  refine tsum_congr fun m => ?_
  have hL := lam_pos hp
  have hn0 : (0 : ℝ) < n := by exact_mod_cast hn.pos
  rw [iter_eq hp hp1 m hn, ← mul_assoc, ← ENNReal.ofReal_mul (by positivity),
    inv_mul_cancel_left₀ (pow_ne_zero _ hL.ne')]

theorem one_le_greenV (p : ℝ) (n : ℕ) : 1 ≤ greenV p n := by
  refine le_trans ?_ (ENNReal.le_tsum 0)
  simp [iter]

theorem greenV_le {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) {n : ℕ} (hn : Odd n) :
    greenV p n ≤ ENNReal.ofReal ((n : ℝ) ^ sigma p) * zeta (sigma p) /
      ENNReal.ofReal (1 - qSigma (sigma p) n) := by
  have hσ : 0 ≤ sigma p := by linarith [one_lt_sigma hp hp1]
  rw [greenV_eq hp hp1 hn, ENNReal.ofReal_sub _ (qSigma_nonneg _ _), ENNReal.ofReal_one,
    div_eq_mul_inv, mul_assoc]
  gcongr
  exact sum_pathSum_le hσ n

theorem greenV_bound_le {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) {n : ℕ} (hn : Odd n) :
    ENNReal.ofReal ((n : ℝ) ^ sigma p) * zeta (sigma p) /
        ENNReal.ofReal (1 - qSigma (sigma p) n) ≤
      ENNReal.ofReal ((3 * n + 1) * (n : ℝ) ^ sigma p) * zeta (sigma p) := by
  have hσ := one_lt_sigma hp hp1
  have hn1 : 1 ≤ n := hn.pos
  have hn0 : (0 : ℝ) < n := by exact_mod_cast hn.pos
  have hq := qSigma_le hσ.le hn1
  have hq1 : 0 < 1 - qSigma (sigma p) n := by linarith [qSigma_lt_one (σ := sigma p) (by linarith) n]
  have hinv : (1 - qSigma (sigma p) n)⁻¹ ≤ 3 * (n : ℝ) + 1 := by
    rw [inv_le_comm₀ hq1 (by positivity)]
    have e : 1 - 3 * (n : ℝ) / (3 * n + 1) = (3 * (n : ℝ) + 1)⁻¹ := by
      field_simp
      ring
    linarith
  rw [div_eq_mul_inv, ← ENNReal.ofReal_inv_of_pos hq1,
    ENNReal.ofReal_mul (by positivity : (0 : ℝ) ≤ 3 * n + 1)]
  calc ENNReal.ofReal ((n : ℝ) ^ sigma p) * zeta (sigma p) *
        ENNReal.ofReal (1 - qSigma (sigma p) n)⁻¹
      ≤ ENNReal.ofReal ((n : ℝ) ^ sigma p) * zeta (sigma p) * ENNReal.ofReal (3 * n + 1) := by
        gcongr
    _ = _ := by ring

/-- Display (3): `P_p V = Lambda (V - 1)`. -/
theorem transfer_greenV {p : ℝ} (hp : 1 / 2 < p) (n : ℕ) :
    transfer p (greenV p) n = ENNReal.ofReal (lam p) * (greenV p n - 1) := by
  have hL := lam_pos hp
  have h1 : transfer p (greenV p) n =
      ∑' m : ℕ, ENNReal.ofReal ((lam p ^ m)⁻¹) * iter p (m + 1) n := by
    have h : ∀ a : ℕ, (if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then
        ENNReal.ofReal (3 * p * (1 - p) ^ (a - 1)) * greenV p ((2 ^ a * n - 1) / 3) else 0) =
        ∑' m : ℕ, ENNReal.ofReal ((lam p ^ m)⁻¹) *
          (if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then
            ENNReal.ofReal (3 * p * (1 - p) ^ (a - 1)) * iter p m ((2 ^ a * n - 1) / 3)
          else 0) := by
      intro a
      split_ifs
      · rw [greenV, ← ENNReal.tsum_mul_left]
        refine tsum_congr fun m => ?_
        ring
      · simp
    rw [transfer, tsum_congr h, ENNReal.tsum_comm]
    refine tsum_congr fun m => ?_
    rw [ENNReal.tsum_mul_left, iter_succ, transfer]
  have h2 : greenV p n = 1 + ∑' m : ℕ, ENNReal.ofReal ((lam p ^ (m + 1))⁻¹) * iter p (m + 1) n := by
    rw [greenV, tsum_eq_zero_add' ENNReal.summable]
    simp [iter]
  rw [h1, h2, ENNReal.add_sub_cancel_left ENNReal.one_ne_top, ← ENNReal.tsum_mul_left]
  refine tsum_congr fun m => ?_
  rw [← mul_assoc, ← ENNReal.ofReal_mul hL.le]
  congr 2
  rw [pow_succ, mul_inv, ← mul_assoc, mul_comm (lam p), mul_assoc, mul_inv_cancel₀ hL.ne',
    mul_one]

/-- The all-ones inverse path: `f_j(2^e 3^j - 1) >= (3p)^j` for `e >= 1`. -/
theorem iter_chain {p : ℝ} (hp : 1 / 2 < p) (j : ℕ) :
    ∀ e : ℕ, 1 ≤ e → ENNReal.ofReal ((3 * p) ^ j) ≤ iter p j (2 ^ e * 3 ^ j - 1) := by
  induction j with
  | zero => intro e _; simp [iter]
  | succ j ih =>
    intro e he
    rw [iter_succ, transfer]
    refine le_trans ?_ (ENNReal.le_tsum 1)
    have hdvd : 2 ^ 1 * (2 ^ e * 3 ^ (j + 1) - 1) - 1 = 3 * (2 ^ (e + 1) * 3 ^ j - 1) := by
      have e1 : 2 ^ e * 3 ^ (j + 1) = 3 * (2 ^ e * 3 ^ j) := by ring
      have e2 : 2 ^ (e + 1) * 3 ^ j = 2 * (2 ^ e * 3 ^ j) := by ring
      have hX : 1 ≤ 2 ^ e * 3 ^ j := Nat.one_le_iff_ne_zero.mpr (by positivity)
      rw [e1, e2]
      generalize 2 ^ e * 3 ^ j = X at hX ⊢
      omega
    rw [ite_eq_left ⟨le_rfl, hdvd ▸ dvd_mul_right 3 _⟩, hdvd,
      Nat.mul_div_cancel_left _ (by norm_num), Nat.sub_self, pow_zero, mul_one, pow_succ,
      mul_comm ((3 * p) ^ j), ENNReal.ofReal_mul (by linarith)]
    gcongr
    exact ih (e + 1) (by omega)

theorem greenV_growth {p : ℝ} (hp : 1 / 2 < p) (t : ℕ) :
    ENNReal.ofReal ((3 / 2 : ℝ) ^ (sigma p * t)) ≤ greenV p (2 * 3 ^ t - 1) := by
  have hL := lam_pos hp
  have e : (lam p ^ t)⁻¹ * (3 * p) ^ t = (3 / 2 : ℝ) ^ (sigma p * t) := by
    rw [Real.rpow_mul (by norm_num), Real.rpow_natCast, ← inv_pow, ← mul_pow, lam]
    congr 1
    have h23 : (3 / 2 : ℝ) ^ sigma p = ((2 / 3 : ℝ) ^ sigma p)⁻¹ := by
      rw [← Real.inv_rpow (by norm_num)]
      norm_num
    have : (0 : ℝ) < (2 / 3 : ℝ) ^ sigma p := Real.rpow_pos_of_pos (by norm_num) _
    have : (0 : ℝ) < p := by linarith
    rw [h23]
    field_simp
  rw [← e, ENNReal.ofReal_mul (by positivity)]
  refine le_trans ?_ (ENNReal.le_tsum t)
  gcongr
  simpa using iter_chain hp t 1 le_rfl

/-! ## The ratio supremum -/

theorem greenV_lt_top {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) {n : ℕ} (hn : Odd n) :
    greenV p n < ⊤ :=
  lt_of_le_of_lt ((greenV_le hp hp1 hn).trans (greenV_bound_le hp hp1 hn))
    (ENNReal.mul_lt_top ENNReal.ofReal_lt_top
      (lt_of_le_of_lt (zeta_le (one_lt_sigma hp hp1)) ENNReal.ofReal_lt_top))

/-- Along `n_t` the ratio `Lambda (V-1)/V` exceeds every `0 <= c < Lambda`. -/
theorem exists_ratio_gt {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) {c : ℝ} (hc0 : 0 ≤ c)
    (hc : c < lam p) :
    ∃ n : ℕ, Odd n ∧ ENNReal.ofReal c * greenV p n < transfer p (greenV p) n := by
  have hL := lam_pos hp
  have hσ := one_lt_sigma hp hp1
  have hg : (1 : ℝ) < (3 / 2 : ℝ) ^ sigma p := Real.one_lt_rpow (by norm_num) (by linarith)
  obtain ⟨t, ht⟩ := pow_unbounded_of_one_lt (lam p / (lam p - c)) hg
  have hodd : Odd (2 * 3 ^ t - 1) := by
    have : 1 ≤ 3 ^ t := Nat.one_le_pow _ _ (by norm_num)
    rw [Nat.odd_iff]
    omega
  refine ⟨2 * 3 ^ t - 1, hodd, ?_⟩
  set N := 2 * 3 ^ t - 1
  have hfin := greenV_lt_top hp hp1 hodd
  set v := (greenV p N).toReal with hv
  have hV : greenV p N = ENNReal.ofReal v := (ENNReal.ofReal_toReal hfin.ne).symm
  have hgrow := greenV_growth hp t
  rw [hV, Real.rpow_mul (by norm_num), Real.rpow_natCast] at hgrow
  have hv1 : ((3 / 2 : ℝ) ^ sigma p) ^ t ≤ v :=
    (ENNReal.ofReal_le_ofReal_iff (by positivity)).mp hgrow
  have hv0 : 1 ≤ v := by
    have := one_le_greenV p N
    rw [hV, ← ENNReal.ofReal_one] at this
    exact (ENNReal.ofReal_le_ofReal_iff ENNReal.toReal_nonneg).mp this
  have hlt : lam p / (lam p - c) < v := ht.trans_le hv1
  have hge : 1 ≤ lam p / (lam p - c) := by
    rw [le_div_iff₀ (by linarith)]
    linarith
  rw [transfer_greenV hp, hV, ← ENNReal.ofReal_one, ← ENNReal.ofReal_sub _ zero_le_one,
    ← ENNReal.ofReal_mul hc0, ← ENNReal.ofReal_mul hL.le,
    ENNReal.ofReal_lt_ofReal_iff (mul_pos hL (by linarith))]
  rw [div_lt_iff₀ (by linarith)] at hlt
  nlinarith

theorem sup_ratio {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) :
    (⨆ n : ℕ, ⨆ (_ : Odd n), transfer p (greenV p) n / greenV p n) =
      ENNReal.ofReal (lam p) := by
  refine le_antisymm (iSup₂_le fun n _ => ENNReal.div_le_of_le_mul ?_) ?_
  · rw [transfer_greenV hp]
    gcongr
    exact tsub_le_self
  · refine le_of_forall_lt fun c hc => ?_
    have hct : c ≠ ⊤ := ne_top_of_lt hc
    have hc' : c.toReal < lam p := by
      rw [← ENNReal.ofReal_toReal hct] at hc
      exact (ENNReal.ofReal_lt_ofReal_iff (lam_pos hp)).mp hc
    obtain ⟨n, hn, hlt⟩ := exists_ratio_gt hp hp1 ENNReal.toReal_nonneg hc'
    rw [ENNReal.ofReal_toReal hct] at hlt
    have hV1 := one_le_greenV p n
    refine lt_of_lt_of_le ?_ (le_iSup₂ (f := fun n (_ : Odd n) =>
      transfer p (greenV p) n / greenV p n) n hn)
    rw [ENNReal.lt_div_iff_mul_lt (Or.inl (ne_of_gt (lt_of_lt_of_le one_pos hV1)))
      (Or.inl (greenV_lt_top hp hp1 hn).ne)]
    exact hlt

theorem no_contraction {p : ℝ} (hp : 1 / 2 < p) (hp1 : p < 1) {c : ℝ} (hc : c < lam p) :
    ¬ ∀ n : ℕ, Odd n → transfer p (greenV p) n ≤ ENNReal.ofReal c * greenV p n := by
  intro h
  obtain ⟨n, hn, hlt⟩ := exists_ratio_gt hp hp1 (le_max_right c 0)
    (max_lt hc (lam_pos hp))
  have hle : ENNReal.ofReal c ≤ ENNReal.ofReal (max c 0) :=
    ENNReal.ofReal_le_ofReal (le_max_left c 0)
  exact absurd ((h n hn).trans (mul_le_mul_of_nonneg_right hle bot_le)) (not_le.mpr hlt)

/-! ## The claim -/

theorem claim : statement :=
  ⟨fun _ hp hp1 => one_lt_sigma hp hp1,
    fun _ hp hp1 m _ hn => iter_le hp hp1 m hn,
    fun _ hp hp1 => zeta_le (one_lt_sigma hp hp1),
    fun p hp hp1 n hn => ⟨greenV_lt_top hp hp1 hn, one_le_greenV p n, greenV_le hp hp1 hn,
      greenV_bound_le hp hp1 hn⟩,
    fun _ hp _ n _ => transfer_greenV hp n,
    fun _ hp _ t => greenV_growth hp t,
    fun _ hp hp1 => sup_ratio hp hp1,
    fun _ hp hp1 _ hc => no_contraction hp hp1 hc⟩

end Collatz.L902
