/-
Collatz/ModelsComputation/L10696_PositiveSourceDensityCompletion/Proof.lean --
proof of claim L10696.

Wiki claim: wiki/theory/models_computation/pair_trace/L10696_positive_source_density_completion
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Front step: one step of the orbit of `j` multiplies `lambda` by `3/2` or
  `1/2` and divides `theta` by the same factor (`lam_front`, `wt_front`,
  `theta_front`); the even source `2i` and the odd source `2i+1` go to `i`
  and `3i+2`, and the residue classes transport by L7778's `stE_iff` and
  `stO_iff` (`eRes_iff`, `oRes_iff`).
* Exact recursions: `theta_n(j) >= j` and `w_n(j) <= a^n` give finite
  support of `A` and absolute convergence of `F` (`summable_Aterm`,
  `summable_Fterm`); splitting the series by parity and reindexing the odd
  half along `i -> 3i+2` gives the `A` and `F` recursions (`Asum_succ`,
  `Fsum_succ`), and `kappa = (a+b)/2` makes the smooth modes satisfy the
  same recursion, whence the error recursions (`Delta_succ`, `Gerr_succ`).
* Cut energy: the periodic lift `l + 3 * 2^n * k` keeps `w_n` and adds
  `3 * 2^n * k` to `theta_n` (`wt_shift`, `theta_shift`); the positive
  sources of the root class are exactly the lifts of `M n`
  (`Fsum_eq_sum_tsum`). L10432's double sum for `E_n^[M]` becomes the
  weight form with the terminal term `delta_n` (`ECut_formula`), and the
  lifts by at least one period, whose centers exceed the first copy, give
  `epsilon_n` in `[0, 2 delta_n]` by `sum k^(-2) <= 2` (`tail_le`,
  `cut_identity`).
* Sandwich of the root norms: `A <= z^2 F` termwise, and the layer
  integral `1/max(z,theta)^2 = 2 int_{max(z,theta)}^infty u^(-3) du`
  exchanged with the series (`lintegral_term`, `weighted_tail_le`) turns
  `A(u) <= C u` into `F(z) <= 2C/z` (`Fsum_le_of_bound`, `sup_sandwich`).
* Consumers: a root bound at the actual centers bounds `h_n(m) <=
  A_n(theta_n(m))/theta_n(m)` of a canonical source; L10427 turns bounded
  `h_n` into a bounded orbit, and every divergent positive orbit has a first
  odd output, a canonical source whose orbit would diverge too
  (`energy_le_Asum`, `consumer_core`).
-/
import Collatz.ModelsComputation.L10696_PositiveSourceDensityCompletion.Statement
import Collatz.ModelsComputation.L10432_SourceCutEnergyIdentity.Proof
import Collatz.ModelsComputation.L7778_RealizerHarmonicTransport.Proof

namespace Collatz.L10696

open Filter Topology MeasureTheory Collatz.L10427 Collatz.L10429 Collatz.L10432

/-! The constants -/

theorem aC_eq : aC = (3 : ℝ) ^ ((1 : ℝ) / 4) * bC := by
  unfold aC bC
  rw [Real.div_rpow (by norm_num) (by norm_num), Real.rpow_neg (by norm_num), div_eq_mul_inv]

theorem kappa_eq : kappa = (aC + bC) / 2 := by
  unfold kappa
  rw [aC_eq]
  unfold bC
  ring

theorem aC_pos : 0 < aC := by unfold aC; positivity

theorem bC_pos : 0 < bC := by unfold bC; positivity

/-! The front step of the orbit data -/

theorem collatzT_two_mul (i : ℕ) : collatzT (2 * i) = i := by
  unfold collatzT; split_ifs <;> omega

theorem collatzT_two_mul_add_one (i : ℕ) : collatzT (2 * i + 1) = 3 * i + 2 := by
  unfold collatzT; split_ifs <;> omega

theorem lam_front (j n : ℕ) :
    lam j (n + 1) = lam (collatzT j) n * (if j % 2 = 1 then 3 / 2 else 1 / 2) := by
  unfold lam
  rw [oddCount_succ_front]
  by_cases h : j % 2 = 1
  · simp only [h, ite_true]
    rw [pow_add, pow_succ]; ring
  · simp only [h, ite_false]
    rw [zero_add, pow_succ]; ring

theorem wt_front (j n : ℕ) :
    wt j (n + 1) = wt (collatzT j) n * (if j % 2 = 1 then aC else bC) := by
  unfold wt
  rw [lam_front, Real.mul_rpow (lam_pos _ _).le (by split_ifs <;> norm_num)]
  congr 1
  split_ifs
  · rfl
  · unfold bC
    rw [Real.rpow_neg (by norm_num), ← Real.inv_rpow (by norm_num)]
    norm_num

theorem theta_front (j n : ℕ) :
    theta j (n + 1) = theta (collatzT j) n / (if j % 2 = 1 then 3 / 2 else 1 / 2) := by
  unfold theta
  rw [orbit_succ_front, lam_front]
  have := lam_pos (collatzT j) n
  split_ifs <;> field_simp

/-! Bounds and summability -/

theorem oddCount_le (m n : ℕ) : oddCount m n ≤ n := by
  unfold oddCount
  calc _ ≤ (Finset.range n).card := Finset.card_filter_le _ _
    _ = n := Finset.card_range n

theorem wt_pos (m n : ℕ) : 0 < wt m n := by
  unfold wt; exact Real.rpow_pos_of_pos (lam_pos m n) _

theorem wt_le (m n : ℕ) : wt m n ≤ aC ^ n := by
  have e : wt m n = ((3 : ℝ) ^ ((1 : ℝ) / 4)) ^ oddCount m n * bC ^ n := wt_eq m n
  rw [e, aC_eq, mul_pow]
  have h1 : (1 : ℝ) ≤ (3 : ℝ) ^ ((1 : ℝ) / 4) := Real.one_le_rpow (by norm_num) (by norm_num)
  exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ h1 (oddCount_le m n))
    (pow_pos bC_pos n).le

theorem Aterm_nonneg (n r q : ℕ) (z : ℝ) (j : ℕ) : 0 ≤ Aterm n r q z j := by
  unfold Aterm; split_ifs
  · exact (wt_pos _ _).le
  · exact le_rfl

theorem Fterm_nonneg (n r q : ℕ) (z : ℝ) (j : ℕ) : 0 ≤ Fterm n r q z j := by
  unfold Fterm; split_ifs
  · exact div_nonneg (wt_pos _ _).le (sq_nonneg _)
  · exact le_rfl

theorem Aterm_ne_zero {n r q : ℕ} {z : ℝ} {j : ℕ} (h : Aterm n r q z j ≠ 0) :
    1 ≤ j ∧ j % q = r % q ∧ theta j n ≤ z := by
  unfold Aterm at h
  by_contra hc
  simp [hc] at h

theorem Fterm_ne_zero {n r q : ℕ} {z : ℝ} {j : ℕ} (h : Fterm n r q z j ≠ 0) :
    1 ≤ j ∧ j % q = r % q := by
  unfold Fterm at h
  by_contra hc
  simp [hc] at h

theorem summable_Aterm (n r q : ℕ) (z : ℝ) : Summable (Aterm n r q z) := by
  refine summable_of_ne_finset_zero (s := Finset.range (⌈z⌉₊ + 1)) fun j hj => ?_
  by_contra hne
  obtain ⟨h1, -, h3⟩ := Aterm_ne_zero hne
  have h4 := m_le_theta (m := j) (by omega) n
  have h5 : (j : ℝ) ≤ ⌈z⌉₊ := h4.trans (h3.trans (Nat.le_ceil z))
  have h6 : j ≤ ⌈z⌉₊ := by exact_mod_cast h5
  exact hj (Finset.mem_range.2 (by omega))

theorem Fterm_le (n r q : ℕ) (z : ℝ) (j : ℕ) : Fterm n r q z j ≤ aC ^ n * (1 / (j : ℝ) ^ 2) := by
  unfold Fterm
  split_ifs with h
  · have hj : (0 : ℝ) < j := by exact_mod_cast h.1
    have h4 := m_le_theta (m := j) (by omega) n
    have h5 : (j : ℝ) ≤ max z (theta j n) := h4.trans (le_max_right _ _)
    rw [mul_one_div]
    exact div_le_div₀ (pow_pos aC_pos n).le (wt_le _ _) (by positivity)
      (pow_le_pow_left₀ hj.le h5 2)
  · exact mul_nonneg (pow_pos aC_pos n).le (by positivity)

theorem summable_Fterm (n r q : ℕ) (z : ℝ) : Summable (Fterm n r q z) := by
  refine Summable.of_nonneg_of_le (Fterm_nonneg n r q z) (Fterm_le n r q z) ?_
  exact (Real.summable_one_div_nat_pow.2 (by norm_num)).mul_left _

/-! The two children of a source -/

theorem wt_even (i n : ℕ) : wt (2 * i) (n + 1) = bC * wt i n := by
  rw [wt_front, collatzT_two_mul]
  have h2 : ¬ (2 * i) % 2 = 1 := by omega
  simp only [h2, ite_false]
  ring

theorem wt_odd (i n : ℕ) : wt (2 * i + 1) (n + 1) = aC * wt (3 * i + 2) n := by
  rw [wt_front, collatzT_two_mul_add_one]
  have h2 : (2 * i + 1) % 2 = 1 := by omega
  simp only [h2, ite_true]
  ring

theorem theta_even (i n : ℕ) : theta (2 * i) (n + 1) = 2 * theta i n := by
  rw [theta_front, collatzT_two_mul]
  have h2 : ¬ (2 * i) % 2 = 1 := by omega
  simp only [h2, ite_false]
  ring

theorem theta_odd (i n : ℕ) : theta (2 * i + 1) (n + 1) = 2 / 3 * theta (3 * i + 2) n := by
  rw [theta_front, collatzT_two_mul_add_one]
  have h2 : (2 * i + 1) % 2 = 1 := by omega
  simp only [h2, ite_true]
  ring

/-! The residues of the two children -/

theorem mul_mod_left_eq (r k q : ℕ) : (r % q) * k % q = r * k % q := by
  rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]

theorem eRes_lt (q r : ℕ) (hq : 0 < q) : eRes q r < q := Nat.mod_lt _ hq

theorem eRes_iff (q r i : ℕ) (hq : q % 2 = 1) :
    (2 * i) % q = r % q ↔ i % q = eRes q r % q := by
  have hq0 : 0 < q := by omega
  rw [Nat.mod_eq_of_lt (eRes_lt q r hq0)]
  have := Collatz.L7778.stE_iff q (r % q) hq (Nat.mod_lt _ hq0) i
  rw [mul_mod_left_eq] at this
  exact this

theorem oRes_lt (q r : ℕ) (hq : 0 < q) : oRes q r < 3 * q := Nat.mod_lt _ (by omega)

theorem oRes_mod_three (q r : ℕ) (hq : q % 2 = 1) : oRes q r % 3 = 2 :=
  Collatz.L7778.stO_mod3 q r hq

theorem oRes_iff (q r i : ℕ) (hq : q % 2 = 1) :
    (2 * i + 1) % q = r % q ↔ (3 * i + 2) % (3 * q) = oRes q r % (3 * q) := by
  have hq0 : 0 < q := by omega
  rw [Nat.mod_eq_of_lt (oRes_lt q r hq0)]
  have := Collatz.L7778.stO_iff q (r % q) hq (Nat.mod_lt _ hq0) i
  have h3 : ((3 * (r % q) + 1) * ((3 * q + 1) / 2)) % (3 * q) = oRes q r := by
    unfold oRes
    have e : 3 * (r % q) ≡ 3 * r [MOD 3 * q] := by
      have h1 : 3 * r % (3 * q) = 3 * (r % q) := Nat.mul_mod_mul_left 3 r q
      have h2 : 3 * (r % q) % (3 * q) = 3 * (r % q) :=
        Nat.mod_eq_of_lt (by have := Nat.mod_lt r hq0; omega)
      unfold Nat.ModEq
      rw [h1, h2]
    exact ((e.add_right 1).mul_right _)
  rw [h3] at this
  exact this

/-! The term-level recursions -/

theorem Aterm_even {q : ℕ} (hq : q % 2 = 1) (n r : ℕ) (z : ℝ) (i : ℕ) :
    Aterm (n + 1) r q z (2 * i) = bC * Aterm n (eRes q r) q (z / 2) i := by
  unfold Aterm
  rw [wt_even, theta_even]
  have hc : (1 ≤ 2 * i ∧ (2 * i) % q = r % q ∧ 2 * theta i n ≤ z) ↔
      (1 ≤ i ∧ i % q = eRes q r % q ∧ theta i n ≤ z / 2) := by
    rw [eRes_iff q r i hq]
    constructor
    · rintro ⟨h1, h2, h3⟩; exact ⟨by omega, h2, by linarith⟩
    · rintro ⟨h1, h2, h3⟩; exact ⟨by omega, h2, by linarith⟩
  rw [if_congr hc rfl rfl]
  split_ifs <;> simp

theorem Aterm_odd {q : ℕ} (hq : q % 2 = 1) (n r : ℕ) (z : ℝ) (i : ℕ) :
    Aterm (n + 1) r q z (2 * i + 1) =
      aC * Aterm n (oRes q r) (3 * q) (3 * z / 2) (3 * i + 2) := by
  unfold Aterm
  rw [wt_odd, theta_odd]
  have hc : (1 ≤ 2 * i + 1 ∧ (2 * i + 1) % q = r % q ∧ 2 / 3 * theta (3 * i + 2) n ≤ z) ↔
      (1 ≤ 3 * i + 2 ∧ (3 * i + 2) % (3 * q) = oRes q r % (3 * q) ∧
        theta (3 * i + 2) n ≤ 3 * z / 2) := by
    rw [oRes_iff q r i hq]
    constructor
    · rintro ⟨h1, h2, h3⟩; exact ⟨by omega, h2, by linarith⟩
    · rintro ⟨h1, h2, h3⟩; exact ⟨by omega, h2, by linarith⟩
  rw [if_congr hc rfl rfl]
  split_ifs <;> simp

theorem Fterm_even {q : ℕ} (hq : q % 2 = 1) (n r : ℕ) {z : ℝ} (hz : 0 < z) (i : ℕ) :
    Fterm (n + 1) r q z (2 * i) = bC / 4 * Fterm n (eRes q r) q (z / 2) i := by
  unfold Fterm
  rw [wt_even, theta_even]
  have hc : (1 ≤ 2 * i ∧ (2 * i) % q = r % q) ↔
      (1 ≤ i ∧ i % q = eRes q r % q) := by
    rw [eRes_iff q r i hq]
    constructor
    · rintro ⟨h1, h2⟩; exact ⟨by omega, h2⟩
    · rintro ⟨h1, h2⟩; exact ⟨by omega, h2⟩
  rw [if_congr hc rfl rfl]
  split_ifs
  · have hm : max z (2 * theta i n) = 2 * max (z / 2) (theta i n) := by
      rw [mul_max_of_nonneg _ _ (by norm_num : (0 : ℝ) ≤ 2)]
      congr 1; ring
    have hpos : 0 < max (z / 2) (theta i n) := lt_max_of_lt_left (by linarith)
    rw [hm]
    field_simp
    ring
  · simp

theorem Fterm_odd {q : ℕ} (hq : q % 2 = 1) (n r : ℕ) {z : ℝ} (hz : 0 < z) (i : ℕ) :
    Fterm (n + 1) r q z (2 * i + 1) =
      9 * aC / 4 * Fterm n (oRes q r) (3 * q) (3 * z / 2) (3 * i + 2) := by
  unfold Fterm
  rw [wt_odd, theta_odd]
  have hc : (1 ≤ 2 * i + 1 ∧ (2 * i + 1) % q = r % q) ↔
      (1 ≤ 3 * i + 2 ∧ (3 * i + 2) % (3 * q) = oRes q r % (3 * q)) := by
    rw [oRes_iff q r i hq]
    constructor
    · rintro ⟨h1, h2⟩; exact ⟨by omega, h2⟩
    · rintro ⟨h1, h2⟩; exact ⟨by omega, h2⟩
  rw [if_congr hc rfl rfl]
  split_ifs
  · have hm : max z (2 / 3 * theta (3 * i + 2) n) =
        2 / 3 * max (3 * z / 2) (theta (3 * i + 2) n) := by
      rw [mul_max_of_nonneg _ _ (by norm_num : (0 : ℝ) ≤ 2 / 3)]
      congr 1; ring
    have hpos : 0 < max (3 * z / 2) (theta (3 * i + 2) n) := lt_max_of_lt_left (by linarith)
    rw [hm]
    field_simp
    ring
  · simp

/-! The exact recursions -/

theorem tsum_reindex_three (g : ℕ → ℝ) (hg : ∀ k, g k ≠ 0 → k % 3 = 2) :
    ∑' i, g (3 * i + 2) = ∑' k, g k := by
  refine Function.Injective.tsum_eq (g := fun i : ℕ => 3 * i + 2)
    (fun a b h => by simp only at h; omega) ?_
  intro k hk
  exact ⟨k / 3, by have := hg k hk; simp only; omega⟩

theorem mod_three_of_oRes {q r k : ℕ} (hq : q % 2 = 1) (h : k % (3 * q) = oRes q r % (3 * q)) :
    k % 3 = 2 := by
  have h3 : k % 3 = (k % (3 * q)) % 3 := (Nat.mod_mod_of_dvd _ (dvd_mul_right 3 q)).symm
  rw [h3, h, Nat.mod_mod_of_dvd _ (dvd_mul_right 3 q)]
  exact oRes_mod_three q r hq

theorem Asum_succ {q : ℕ} (hq : q % 2 = 1) (n r : ℕ) (z : ℝ) :
    Asum (n + 1) r q z =
      bC * Asum n (eRes q r) q (z / 2) + aC * Asum n (oRes q r) (3 * q) (3 * z / 2) := by
  unfold Asum
  have hs := summable_Aterm (n + 1) r q z
  rw [← tsum_even_add_odd (hs.comp_injective (fun a b h => by omega))
    (hs.comp_injective (fun a b h => by omega))]
  simp_rw [Aterm_even hq, Aterm_odd hq]
  rw [tsum_mul_left, tsum_mul_left, tsum_reindex_three
    (fun k => Aterm n (oRes q r) (3 * q) (3 * z / 2) k) (fun k hk => by
      obtain ⟨-, h2, -⟩ := Aterm_ne_zero hk
      exact mod_three_of_oRes hq h2)]

theorem Fsum_succ {q : ℕ} (hq : q % 2 = 1) (n r : ℕ) {z : ℝ} (hz : 0 < z) :
    Fsum (n + 1) r q z =
      bC / 4 * Fsum n (eRes q r) q (z / 2) +
        9 * aC / 4 * Fsum n (oRes q r) (3 * q) (3 * z / 2) := by
  unfold Fsum
  have hs := summable_Fterm (n + 1) r q z
  rw [← tsum_even_add_odd (hs.comp_injective (fun a b h => by omega))
    (hs.comp_injective (fun a b h => by omega))]
  simp_rw [Fterm_even hq n r hz, Fterm_odd hq n r hz]
  rw [tsum_mul_left, tsum_mul_left, tsum_reindex_three
    (fun k => Fterm n (oRes q r) (3 * q) (3 * z / 2) k) (fun k hk => by
      obtain ⟨-, h2⟩ := Fterm_ne_zero hk
      exact mod_three_of_oRes hq h2)]

theorem Delta_succ {q : ℕ} (hq : q % 2 = 1) (n r : ℕ) (z : ℝ) :
    Delta (n + 1) r q z =
      bC * Delta n (eRes q r) q (z / 2) + aC * Delta n (oRes q r) (3 * q) (3 * z / 2) := by
  unfold Delta
  rw [Asum_succ hq, pow_succ, kappa_eq]
  have hq0 : (q : ℝ) ≠ 0 := by
    have : 0 < q := by omega
    exact_mod_cast this.ne'
  push_cast
  field_simp
  ring

theorem Gerr_succ {q : ℕ} (hq : q % 2 = 1) (n r : ℕ) {z : ℝ} (hz : 0 < z) :
    Gerr (n + 1) r q z =
      bC * Gerr n (eRes q r) q (z / 2) + aC * Gerr n (oRes q r) (3 * q) (3 * z / 2) := by
  unfold Gerr
  rw [Fsum_succ hq n r hz, pow_succ, kappa_eq]
  have hq0 : (q : ℝ) ≠ 0 := by
    have : 0 < q := by omega
    exact_mod_cast this.ne'
  push_cast
  field_simp
  ring

/-! The sandwich of the root norms -/

theorem Asum_le_Fsum (n r q : ℕ) {z : ℝ} (hz : 0 < z) :
    Asum n r q z ≤ z ^ 2 * Fsum n r q z := by
  unfold Asum Fsum
  rw [← tsum_mul_left]
  refine Summable.tsum_le_tsum (fun j => ?_) (summable_Aterm n r q z)
    ((summable_Fterm n r q z).mul_left _)
  by_cases hA : 1 ≤ j ∧ j % q = r % q ∧ theta j n ≤ z
  · have e1 : Aterm n r q z j = wt j n := by simp [Aterm, hA]
    have e2 : Fterm n r q z j = wt j n / z ^ 2 := by
      simp [Fterm, hA.1, hA.2.1, max_eq_left hA.2.2]
    rw [e1, e2]
    field_simp
    exact le_rfl
  · have e1 : Aterm n r q z j = 0 := by simp [Aterm, hA]
    rw [e1]
    exact mul_nonneg (sq_nonneg _) (Fterm_nonneg n r q z j)

theorem lintegral_Ioi_rpow {a : ℝ} (ha : a < -1) {m : ℝ} (hm : 0 < m) :
    ∫⁻ u in Set.Ioi m, ENNReal.ofReal (u ^ a) = ENNReal.ofReal (m ^ (a + 1) / (-(a + 1))) := by
  rw [← ofReal_integral_eq_lintegral_ofReal (integrableOn_Ioi_rpow_of_lt ha hm)]
  · rw [integral_Ioi_rpow_of_lt ha hm, neg_div, div_neg]
  · filter_upwards [ae_restrict_mem measurableSet_Ioi] with u hu
    exact (Real.rpow_pos_of_pos (hm.trans hu) _).le

theorem measurable_kernel (c : ℝ) (a : ℝ) :
    Measurable (fun u : ℝ => ENNReal.ofReal (c * u ^ a)) :=
  ENNReal.measurable_ofReal.comp (measurable_const.mul (measurable_id.pow_const _))

theorem lintegral_term (w θ z : ℝ) (hw : 0 ≤ w) (hz : 0 < z) :
    ENNReal.ofReal (w / max z θ ^ 2) =
      ∫⁻ u in Set.Ioi z, Set.indicator (Set.Ioi θ)
        (fun u : ℝ => ENNReal.ofReal (2 * w * u ^ (-3 : ℝ))) u := by
  have hm : 0 < max z θ := lt_max_of_lt_left hz
  have hs : Set.Ioi θ ∩ Set.Ioi z = Set.Ioi (max z θ) := by
    ext u; simp [max_lt_iff, and_comm]
  rw [lintegral_indicator measurableSet_Ioi, Measure.restrict_restrict measurableSet_Ioi, hs]
  have e : ∀ u : ℝ, ENNReal.ofReal (2 * w * u ^ (-3 : ℝ)) =
      ENNReal.ofReal (2 * w) * ENNReal.ofReal (u ^ (-3 : ℝ)) := fun u =>
    ENNReal.ofReal_mul (by positivity)
  simp_rw [e]
  rw [lintegral_const_mul _ (by simpa using measurable_kernel 1 (-3)),
    lintegral_Ioi_rpow (by norm_num) hm, ← ENNReal.ofReal_mul (by positivity)]
  congr 1
  have : max z θ ^ ((-3 : ℝ) + 1) = (max z θ ^ 2)⁻¹ := by
    rw [show (-3 : ℝ) + 1 = -((2 : ℕ) : ℝ) by norm_num, Real.rpow_neg hm.le, Real.rpow_natCast]
  rw [this]
  field_simp
  ring

theorem weighted_tail_le (w θ : ℕ → ℝ) (hw : ∀ j, 0 ≤ w j) {z C : ℝ} (hz : 0 < z) (hC : 0 ≤ C)
    (hs : Summable (fun j => w j / max z (θ j) ^ 2))
    (hA : ∀ u : ℝ, 0 < u → Summable (fun j => if θ j ≤ u then w j else 0) ∧
      ∑' j, (if θ j ≤ u then w j else 0) ≤ C * u) :
    ∑' j, w j / max z (θ j) ^ 2 ≤ 2 * C / z := by
  have h1 : ENNReal.ofReal (∑' j, w j / max z (θ j) ^ 2) =
      ∫⁻ u in Set.Ioi z, ∑' j, Set.indicator (Set.Ioi (θ j))
        (fun u : ℝ => ENNReal.ofReal (2 * w j * u ^ (-3 : ℝ))) u := by
    rw [ENNReal.ofReal_tsum_of_nonneg (fun j => div_nonneg (hw j) (sq_nonneg _)) hs,
      lintegral_tsum (fun j => ((measurable_kernel _ _).indicator
        measurableSet_Ioi).aemeasurable)]
    exact tsum_congr (fun j => lintegral_term _ _ _ (hw j) hz)
  have h2 : ∀ u ∈ Set.Ioi z, ∑' j, Set.indicator (Set.Ioi (θ j))
        (fun u : ℝ => ENNReal.ofReal (2 * w j * u ^ (-3 : ℝ))) u ≤
      ENNReal.ofReal (2 * C * u ^ (-2 : ℝ)) := by
    intro u hu
    have hu0 : 0 < u := hz.trans hu
    have hpt : ∀ j, Set.indicator (Set.Ioi (θ j))
        (fun u : ℝ => ENNReal.ofReal (2 * w j * u ^ (-3 : ℝ))) u =
        ENNReal.ofReal (2 * u ^ (-3 : ℝ)) * ENNReal.ofReal (if θ j < u then w j else 0) := by
      intro j
      by_cases h : θ j < u
      · have e : (if θ j < u then w j else 0) = w j := by simp [h]
        rw [Set.indicator_of_mem (show u ∈ Set.Ioi (θ j) from h), e,
          ← ENNReal.ofReal_mul (by positivity)]
        congr 1; ring
      · have e : (if θ j < u then w j else 0) = 0 := by simp [h]
        rw [Set.indicator_of_notMem (show u ∉ Set.Ioi (θ j) from h), e]
        simp
    have hsum : ∑' j, ENNReal.ofReal (if θ j < u then w j else 0) ≤ ENNReal.ofReal (C * u) := by
      calc _ ≤ ∑' j, ENNReal.ofReal (if θ j ≤ u then w j else 0) :=
            ENNReal.tsum_le_tsum (fun j => ENNReal.ofReal_le_ofReal (by
              by_cases h : θ j < u
              · have e1 : (if θ j < u then w j else 0) = w j := by simp [h]
                have e2 : (if θ j ≤ u then w j else 0) = w j := by simp [h.le]
                rw [e1, e2]
              · have e1 : (if θ j < u then w j else 0) = 0 := by simp [h]
                rw [e1]; split_ifs <;> simp [hw j]))
        _ = ENNReal.ofReal (∑' j, (if θ j ≤ u then w j else 0)) :=
            (ENNReal.ofReal_tsum_of_nonneg (fun j => by split_ifs <;> simp [hw j])
              (hA u hu0).1).symm
        _ ≤ _ := ENNReal.ofReal_le_ofReal (hA u hu0).2
    rw [tsum_congr hpt, ENNReal.tsum_mul_left]
    calc ENNReal.ofReal (2 * u ^ (-3 : ℝ)) * ∑' j, ENNReal.ofReal (if θ j < u then w j else 0)
        ≤ ENNReal.ofReal (2 * u ^ (-3 : ℝ)) * ENNReal.ofReal (C * u) := by gcongr
      _ = ENNReal.ofReal (2 * C * u ^ (-2 : ℝ)) := by
        rw [← ENNReal.ofReal_mul (by positivity)]
        congr 1
        have : u ^ (-2 : ℝ) = u ^ (-3 : ℝ) * u := by
          rw [← Real.rpow_add_one hu0.ne']; norm_num
        rw [this]; ring
  have h3 : ENNReal.ofReal (∑' j, w j / max z (θ j) ^ 2) ≤ ENNReal.ofReal (2 * C / z) := by
    calc _ = _ := h1
      _ ≤ ∫⁻ u in Set.Ioi z, ENNReal.ofReal (2 * C * u ^ (-2 : ℝ)) :=
          setLIntegral_mono' measurableSet_Ioi h2
      _ = ENNReal.ofReal (2 * C) * ∫⁻ u in Set.Ioi z, ENNReal.ofReal (u ^ (-2 : ℝ)) := by
          rw [← lintegral_const_mul _ (by simpa using measurable_kernel 1 (-2))]
          refine lintegral_congr (fun u => ?_)
          rw [← ENNReal.ofReal_mul (by positivity)]
      _ = ENNReal.ofReal (2 * C / z) := by
          rw [lintegral_Ioi_rpow (by norm_num) hz, ← ENNReal.ofReal_mul (by positivity)]
          congr 1
          rw [show (-2 : ℝ) + 1 = -((1 : ℕ) : ℝ) by norm_num, Real.rpow_neg hz.le,
            Real.rpow_natCast]
          field_simp
          ring
  exact (ENNReal.ofReal_le_ofReal_iff (by positivity)).1 h3

theorem Fsum_le_of_bound (n r q : ℕ) {z C : ℝ} (hz : 0 < z) (hC : 0 ≤ C)
    (h : ∀ u : ℝ, 0 < u → Asum n r q u ≤ C * u) : Fsum n r q z ≤ 2 * C / z := by
  set w : ℕ → ℝ := fun j => if 1 ≤ j ∧ j % q = r % q then wt j n else 0 with hw
  have hF : ∀ j, Fterm n r q z j = w j / max z (theta j n) ^ 2 := by
    intro j
    by_cases hP : 1 ≤ j ∧ j % q = r % q
    · simp [Fterm, hw, hP]
    · simp [Fterm, hw, hP]
  have hAe : ∀ u j, Aterm n r q u j = if theta j n ≤ u then w j else 0 := by
    intro u j
    by_cases hR : theta j n ≤ u <;> by_cases hP : 1 ≤ j ∧ j % q = r % q <;>
      simp [Aterm, hw, hR, hP]
  have hw0 : ∀ j, 0 ≤ w j := fun j => by simp only [hw]; split_ifs <;> simp [(wt_pos _ _).le]
  have := weighted_tail_le w (fun j => theta j n) hw0 hz hC
    (by
      have e : (fun j => w j / max z (theta j n) ^ 2) = Fterm n r q z := by
        funext j; rw [hF]
      rw [e]
      exact summable_Fterm n r q z)
    (fun u hu => by
      have e : (fun j => if theta j n ≤ u then w j else 0) = Aterm n r q u := by
        funext j; rw [hAe]
      rw [e]
      exact ⟨summable_Aterm n r q u, h u hu⟩)
  simpa only [Fsum, hF] using this

theorem sup_sandwich (n : ℕ) :
    (⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (Asum n 2 3 z / z)) ≤
        ⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (z * Fsum n 2 3 z) ∧
      (⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (z * Fsum n 2 3 z)) ≤
        2 * ⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (Asum n 2 3 z / z) := by
  constructor
  · refine iSup_mono (fun z => ENNReal.ofReal_le_ofReal ?_)
    have hz : 0 < (z : ℝ) := z.2
    have := Asum_le_Fsum n 2 3 hz
    rw [div_le_iff₀ hz]
    nlinarith
  · refine iSup_le (fun z => ?_)
    have hz : 0 < (z : ℝ) := z.2
    by_cases htop : (⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (Asum n 2 3 z / z)) = ⊤
    · rw [htop]; simp
    · set S := ⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (Asum n 2 3 z / z) with hS
      have hle : ∀ u : ℝ, 0 < u → Asum n 2 3 u ≤ S.toReal * u := by
        intro u hu
        have h1 : ENNReal.ofReal (Asum n 2 3 u / u) ≤ S := le_iSup (fun z : {z : ℝ // 0 < z} =>
          ENNReal.ofReal (Asum n 2 3 z / z)) ⟨u, hu⟩
        have h2 := (ENNReal.ofReal_le_iff_le_toReal htop).1 h1
        rw [div_le_iff₀ hu] at h2
        exact h2
      have hF := Fsum_le_of_bound n 2 3 hz ENNReal.toReal_nonneg hle
      calc ENNReal.ofReal ((z : ℝ) * Fsum n 2 3 z) ≤ ENNReal.ofReal (2 * S.toReal) := by
            refine ENNReal.ofReal_le_ofReal ?_
            calc (z : ℝ) * Fsum n 2 3 z ≤ z * (2 * S.toReal / z) :=
                  mul_le_mul_of_nonneg_left hF hz.le
              _ = 2 * S.toReal := by field_simp
        _ = 2 * S := by
            rw [ENNReal.ofReal_mul (by norm_num), ENNReal.ofReal_toReal htop]
            simp

/-! The consumers -/

theorem Asum_div_le_mul (n r q : ℕ) {z : ℝ} (hz : 0 < z) :
    Asum n r q z / z ≤ z * Fsum n r q z := by
  have := Asum_le_Fsum n r q hz
  rw [div_le_iff₀ hz]
  nlinarith

theorem energy_le_Asum {m : ℕ} (hm : m % 3 = 2) (n : ℕ) :
    energy m n ≤ Asum n 2 3 (theta m n) / theta m n := by
  have hm0 : 0 < m := by omega
  have hθ := theta_pos hm0 n
  have h1 : wt m n ≤ Asum n 2 3 (theta m n) := by
    have e : Aterm n 2 3 (theta m n) m = wt m n := by
      simp [Aterm, hm, show 1 ≤ m by omega]
    rw [← e]
    exact (summable_Aterm n 2 3 (theta m n)).le_tsum m (fun j _ => Aterm_nonneg _ _ _ _ _)
  rw [energy_eq_wt_div]
  exact div_le_div_of_nonneg_right h1 hθ.le

theorem exists_odd_orbit {n : ℕ} (hdiv : Collatz.L529.DivergentOrbit n) :
    ∃ k, collatzT^[k] n % 2 = 1 := by
  by_contra hno0
  have hno : ∀ k, collatzT^[k] n % 2 ≠ 1 := fun k hk => hno0 ⟨k, hk⟩
  have hle : ∀ k, collatzT^[k] n ≤ n := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Function.iterate_succ_apply']
      have h0 : collatzT^[k] n % 2 = 0 := by have := hno k; omega
      have key : ∀ x : ℕ, x % 2 = 0 → collatzT x = x / 2 := by
        intro x hx; unfold collatzT; simp [hx]
      have : collatzT (collatzT^[k] n) = collatzT^[k] n / 2 := key _ h0
      omega
  have := (Filter.tendsto_atTop.1 hdiv (n + 1)).exists
  obtain ⟨k, hk⟩ := this
  have := hle k
  omega

theorem consumer_core
    (h : ∀ m : ℕ, m % 3 = 2 → ∃ C : ℝ, ∀ n : ℕ, Asum n 2 3 (theta m n) / theta m n ≤ C) :
    Collatz.L529.statement := by
  intro n hn hdiv
  obtain ⟨k, hk⟩ := exists_odd_orbit hdiv
  obtain ⟨i, hi⟩ : ∃ i, collatzT^[k] n = 2 * i + 1 := ⟨collatzT^[k] n / 2, by omega⟩
  set m := 3 * i + 2 with hmdef
  have hm3 : m % 3 = 2 := by omega
  have hm0 : 0 < m := by omega
  have hmk : collatzT^[k + 1] n = m := by
    rw [Function.iterate_succ_apply', hi, collatzT_two_mul_add_one]
  have hdiv' : Filter.Tendsto (fun t => collatzT^[t] m) Filter.atTop Filter.atTop := by
    have := (Filter.tendsto_add_atTop_iff_nat (k + 1)).2 hdiv
    refine this.congr (fun t => ?_)
    rw [Function.iterate_add_apply, hmk]
  obtain ⟨C, hC⟩ := h m hm3
  have hbd : BoundedOrbit m :=
    ((Collatz.L10427.claim m hm0).2.2.2.1).1 ⟨C, fun t => (energy_le_Asum hm3 t).trans (hC t)⟩
  obtain ⟨Bd, hBd⟩ := hbd
  obtain ⟨t, ht⟩ := (Filter.tendsto_atTop.1 hdiv' (Bd + 1)).exists
  have := hBd t
  change collatzT^[t] m ≤ Bd at this
  omega

/-! The periodic lifts of the canonical sources -/

theorem wt_shift (n l k : ℕ) : wt (l + 3 * 2 ^ n * k) n = wt l n := by
  have e : l + 3 * 2 ^ n * k = l + 2 ^ n * (3 * k) := by ring
  unfold wt lam
  rw [e, (orbit_shift n l (3 * k)).2]

theorem theta_shift (n l k : ℕ) :
    theta (l + 3 * 2 ^ n * k) n = theta l n + 3 * 2 ^ n * k := by
  have e : l + 3 * 2 ^ n * k = l + 2 ^ n * (3 * k) := by ring
  obtain ⟨h1, h2⟩ := orbit_shift n l (3 * k)
  unfold theta lam
  rw [e, h1, h2]
  push_cast
  field_simp

theorem lt_of_mem_M {n l : ℕ} (hl : l ∈ M n) : l < 3 * 2 ^ n := by
  obtain ⟨k, hk, rfl⟩ := mem_M.1 hl
  omega

theorem mod_mem_M {n j : ℕ} (hj : j % 3 = 2) : j % (3 * 2 ^ n) ∈ M n := by
  have h3 : (j % (3 * 2 ^ n)) % 3 = 2 := by
    rw [Nat.mod_mod_of_dvd _ (dvd_mul_right 3 _)]; exact hj
  have hlt : j % (3 * 2 ^ n) < 3 * 2 ^ n := Nat.mod_lt _ (by positivity)
  exact mem_M.2 ⟨(j % (3 * 2 ^ n)) / 3, by omega, by omega⟩

/-- The lift of a canonical source by `k` periods. -/
def lift (n : ℕ) (p : M n × ℕ) : ℕ :=
  (p.1 : ℕ) + 3 * 2 ^ n * p.2

theorem lift_injective (n : ℕ) : Function.Injective (lift n) := by
  rintro ⟨⟨l, hl⟩, k⟩ ⟨⟨l', hl'⟩, k'⟩ h
  have hL : 0 < 3 * 2 ^ n := by positivity
  have h1 := lt_of_mem_M hl
  have h2 := lt_of_mem_M hl'
  simp only [lift] at h
  have e1 : l = (l + 3 * 2 ^ n * k) % (3 * 2 ^ n) := by
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt h1]
  have e2 : l' = (l' + 3 * 2 ^ n * k') % (3 * 2 ^ n) := by
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt h2]
  have e3 : k = (l + 3 * 2 ^ n * k) / (3 * 2 ^ n) := by
    rw [Nat.add_mul_div_left _ _ hL, Nat.div_eq_of_lt h1, zero_add]
  have e4 : k' = (l' + 3 * 2 ^ n * k') / (3 * 2 ^ n) := by
    rw [Nat.add_mul_div_left _ _ hL, Nat.div_eq_of_lt h2, zero_add]
  have hl2 : l = l' := by rw [e1, h, ← e2]
  have hk2 : k = k' := by rw [e3, h, ← e4]
  subst hl2; subst hk2; rfl

theorem lift_mem_range {n j : ℕ} (hj : j % 3 = 2) : j ∈ Set.range (lift n) := by
  have hL : 0 < 3 * 2 ^ n := by positivity
  refine ⟨(⟨j % (3 * 2 ^ n), mod_mem_M hj⟩, j / (3 * 2 ^ n)), ?_⟩
  simp only [lift]
  have := Nat.mod_add_div j (3 * 2 ^ n)
  omega

/-! The decomposition of the root series along the periods -/

/-- The summand of the root series at the `k`-th lift of the source `l`. -/
noncomputable def Gt (n : ℕ) (z : ℝ) (l k : ℕ) : ℝ :=
  wt l n / max z (theta l n + 3 * 2 ^ n * k) ^ 2

theorem Fterm_lift (n : ℕ) (z : ℝ) (p : M n × ℕ) :
    Fterm n 2 3 z (lift n p) = Gt n z p.1 p.2 := by
  obtain ⟨⟨l, hl⟩, k⟩ := p
  obtain ⟨k', -, hk'⟩ := mem_M.1 hl
  have h0 : 3 * 2 ^ n * k % 3 = 0 := by rw [mul_assoc]; exact Nat.mul_mod_right 3 _
  have hc : 1 ≤ l + 3 * 2 ^ n * k ∧ (l + 3 * 2 ^ n * k) % 3 = 2 % 3 := by
    constructor <;> omega
  have e : Fterm n 2 3 z (lift n (⟨l, hl⟩, k)) = Fterm n 2 3 z (l + 3 * 2 ^ n * k) := rfl
  rw [e]
  unfold Fterm Gt
  simp only [hc.1, hc.2, and_self, ite_true, wt_shift, theta_shift]

theorem summable_Gt_prod (n : ℕ) (z : ℝ) : Summable (fun p : M n × ℕ => Gt n z p.1 p.2) := by
  have := (summable_Fterm n 2 3 z).comp_injective (lift_injective n)
  exact this.congr (fun p => Fterm_lift n z p)

theorem Fsum_eq_sum_tsum (n : ℕ) (z : ℝ) :
    Fsum n 2 3 z = ∑ l ∈ M n, ∑' k : ℕ, Gt n z l k := by
  have hsupp : Function.support (Fterm n 2 3 z) ⊆ Set.range (lift n) := fun j hj =>
    lift_mem_range (by obtain ⟨-, h⟩ := Fterm_ne_zero hj; simpa using h)
  unfold Fsum
  rw [← (lift_injective n).tsum_eq hsupp]
  simp_rw [Fterm_lift]
  rw [(summable_Gt_prod n z).tsum_prod' (fun l => (summable_Gt_prod n z).prod_factor l)]
  exact Finset.tsum_subtype (M n) (fun l => ∑' k : ℕ, Gt n z l k)

theorem summable_Gt (n : ℕ) (z : ℝ) {l : ℕ} (hl : l ∈ M n) : Summable (fun k => Gt n z l k) :=
  (summable_Gt_prod n z).prod_factor ⟨l, hl⟩

/-! The companions of a canonical source -/

theorem theta_lt {n i : ℕ} (hi : i ∈ M n) : theta i n < 3 * 2 ^ n := by
  have := (tn_mem hi).2
  unfold tn at this
  rwa [div_lt_one (by positivity)] at this

theorem theta_pos_of_mem {n l : ℕ} (hl : l ∈ M n) : 0 < theta l n :=
  theta_pos (pos_of_mem_M hl) n

/-- The positive part of the companions of the canonical source `l`, seen from the
center `z`: the sum of the lifts by `k + 1` periods. -/
noncomputable def tail (n : ℕ) (z : ℝ) (l : ℕ) : ℝ :=
  ∑' k : ℕ, Gt n z l (k + 1)

theorem Gt_succ_eq {n i l : ℕ} (hi : i ∈ M n) (hl : l ∈ M n) (k : ℕ) :
    Gt n (theta i n) l (k + 1) = wt l n / (theta l n + 3 * 2 ^ n * ((k : ℝ) + 1)) ^ 2 := by
  have h1 := theta_lt hi
  have h2 := theta_pos_of_mem hl
  have h3 : (0 : ℝ) ≤ k := Nat.cast_nonneg k
  unfold Gt
  rw [max_eq_right (by push_cast; nlinarith [pow_pos (show (0 : ℝ) < 2 by norm_num) n])]
  push_cast
  rfl

theorem zeta_tail_le : ∑' k : ℕ, 1 / ((k : ℝ) + 1) ^ 2 ≤ 2 := by
  have h := (hasSum_nat_add_iff' 1).2 hasSum_zeta_two
  have e : ∑' k : ℕ, 1 / ((k : ℝ) + 1) ^ 2 = Real.pi ^ 2 / 6 := by
    have := h.tsum_eq
    simpa using this
  rw [e]
  have := Real.pi_lt_d2
  have := Real.pi_pos
  nlinarith

theorem summable_zeta_shift : Summable (fun k : ℕ => 1 / ((k : ℝ) + 1) ^ 2) := by
  have := (summable_nat_add_iff 1).2 (Real.summable_one_div_nat_pow.2 (by norm_num : 1 < 2))
  simpa using this

theorem tail_nonneg {n i l : ℕ} (hi : i ∈ M n) (hl : l ∈ M n) : 0 ≤ tail n (theta i n) l := by
  unfold tail
  refine tsum_nonneg (fun k => ?_)
  rw [Gt_succ_eq hi hl]
  have := wt_pos l n
  positivity

theorem tail_le {n i l : ℕ} (hi : i ∈ M n) (hl : l ∈ M n) :
    tail n (theta i n) l ≤ 2 * wt l n / (3 * 2 ^ n) ^ 2 := by
  have h2 := theta_pos_of_mem hl
  have hw := wt_pos l n
  have hL : (0 : ℝ) < 3 * 2 ^ n := by positivity
  unfold tail
  calc ∑' k : ℕ, Gt n (theta i n) l (k + 1)
      ≤ ∑' k : ℕ, wt l n / (3 * 2 ^ n) ^ 2 * (1 / ((k : ℝ) + 1) ^ 2) := by
        refine Summable.tsum_le_tsum (fun k => ?_) ?_ (summable_zeta_shift.mul_left _)
        · rw [Gt_succ_eq hi hl, mul_one_div, div_div]
          have hk : (0 : ℝ) ≤ k := Nat.cast_nonneg k
          refine div_le_div_of_nonneg_left hw.le (by positivity) ?_
          have : (3 * 2 ^ n : ℝ) * ((k : ℝ) + 1) ≤ theta l n + 3 * 2 ^ n * ((k : ℝ) + 1) := by
            linarith
          nlinarith [mul_pos hL (show (0 : ℝ) < (k : ℝ) + 1 by positivity)]
        · exact (summable_nat_add_iff 1).2 (summable_Gt n (theta i n) hl)
    _ = wt l n / (3 * 2 ^ n) ^ 2 * ∑' k : ℕ, 1 / ((k : ℝ) + 1) ^ 2 := tsum_mul_left
    _ ≤ wt l n / (3 * 2 ^ n) ^ 2 * 2 :=
        mul_le_mul_of_nonneg_left zeta_tail_le (by positivity)
    _ = 2 * wt l n / (3 * 2 ^ n) ^ 2 := by ring

/-! The cut energy as a double sum of weights -/

theorem ECut_formula (n B : ℕ) :
    ECut n B = 9 / 2 * ∑ i ∈ (M n).filter (fun i => i ≤ B),
        wt i n * ∑ l ∈ M n, wt l n / (max (theta i n) (theta l n)) ^ 2 - deltaN n B := by
  rw [ECut_eq_sum, Finset.mul_sum]
  have hrow : ∀ i ∈ M n, kappa ^ (2 * n) * ∑ j ∈ M n,
      cutW n B i * muWt n j * pairKer (tn n i) (tn n j) =
      if i ≤ B then 9 / 2 * (wt i n * ∑ l ∈ M n, wt l n / (max (theta i n) (theta l n)) ^ 2) -
        wt i n * kappa ^ n / 2 ^ (n + 1) else 0 := by
    intro i hi
    by_cases hB : i ≤ B
    · have hcut : cutW n B i = muWt n i := by simp [cutW, hB]
      have hterm : ∀ j ∈ M n, kappa ^ (2 * n) *
          (cutW n B i * muWt n j * pairKer (tn n i) (tn n j)) =
          9 / 2 * (wt i n * (wt j n / (max (theta i n) (theta j n)) ^ 2)) -
            wt i n * wt j n / (2 * (2 ^ n) ^ 2) := by
        intro j hj
        have hm : 0 < max (theta i n) (theta j n) :=
          lt_max_of_lt_left (theta_pos_of_mem hi)
        have h1 := kappa_mul_muWt n i
        have h2 := kappa_mul_muWt n j
        have e : kappa ^ (2 * n) * (muWt n i * muWt n j * pairKer (tn n i) (tn n j)) =
            (kappa ^ n * muWt n i) * (kappa ^ n * muWt n j) *
              pairKer (tn n i) (tn n j) := by
          rw [two_mul, pow_add]; ring
        rw [hcut, e, h1, h2]
        unfold pairKer
        rw [kernel_eq]
        field_simp
      simp only [hB, ite_true]
      rw [Finset.mul_sum, Finset.sum_congr rfl hterm, Finset.sum_sub_distrib, ← Finset.mul_sum,
        ← Finset.mul_sum, ← Finset.sum_div, ← Finset.mul_sum, sum_wt]
      field_simp
      ring
    · have hcut : cutW n B i = 0 := by simp [cutW, hB]
      simp [hcut, hB]
  rw [Finset.sum_congr rfl hrow, ← Finset.sum_filter, Finset.sum_sub_distrib, ← Finset.mul_sum]
  unfold deltaN Wsum
  rw [Finset.sum_mul, Finset.sum_div]

theorem Fsum_center (n i : ℕ) :
    Fsum n 2 3 (theta i n) = ∑ l ∈ M n, wt l n / (max (theta i n) (theta l n)) ^ 2 +
      ∑ l ∈ M n, tail n (theta i n) l := by
  rw [Fsum_eq_sum_tsum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun l hl => ?_)
  rw [(summable_Gt n _ hl).tsum_eq_zero_add]
  simp [tail, Gt]

theorem cut_identity (n B : ℕ) : ∃ ε : ℝ,
    ECut n B =
      9 / 2 * ∑ i ∈ (M n).filter (fun i => i ≤ B), wt i n * Fsum n 2 3 (theta i n) -
        deltaN n B - ε ∧
    0 ≤ ε ∧ ε ≤ 2 * deltaN n B := by
  refine ⟨9 / 2 * ∑ i ∈ (M n).filter (fun i => i ≤ B),
    wt i n * ∑ l ∈ M n, tail n (theta i n) l, ?_, ?_, ?_⟩
  · rw [ECut_formula]
    have : ∀ i ∈ (M n).filter (fun i => i ≤ B), wt i n * Fsum n 2 3 (theta i n) =
        wt i n * ∑ l ∈ M n, wt l n / (max (theta i n) (theta l n)) ^ 2 +
          wt i n * ∑ l ∈ M n, tail n (theta i n) l := by
      intro i hi
      rw [Fsum_center, mul_add]
    rw [Finset.sum_congr rfl this, Finset.sum_add_distrib]
    ring
  · refine mul_nonneg (by norm_num) (Finset.sum_nonneg (fun i hi => ?_))
    exact mul_nonneg (wt_pos _ _).le (Finset.sum_nonneg (fun l hl =>
      tail_nonneg (Finset.mem_filter.1 hi).1 hl))
  · have hL : (0 : ℝ) < 3 * 2 ^ n := by positivity
    have hbd : ∀ i ∈ (M n).filter (fun i => i ≤ B),
        wt i n * ∑ l ∈ M n, tail n (theta i n) l ≤
          wt i n * (2 * (2 ^ n * kappa ^ n) / (3 * 2 ^ n) ^ 2) := by
      intro i hi
      refine mul_le_mul_of_nonneg_left ?_ (wt_pos _ _).le
      calc ∑ l ∈ M n, tail n (theta i n) l
          ≤ ∑ l ∈ M n, 2 * wt l n / (3 * 2 ^ n) ^ 2 :=
            Finset.sum_le_sum (fun l hl => tail_le (Finset.mem_filter.1 hi).1 hl)
        _ = 2 * (2 ^ n * kappa ^ n) / (3 * 2 ^ n) ^ 2 := by
            rw [← Finset.sum_div, ← Finset.mul_sum, sum_wt]
    calc 9 / 2 * ∑ i ∈ (M n).filter (fun i => i ≤ B), wt i n * ∑ l ∈ M n, tail n (theta i n) l
        ≤ 9 / 2 * ∑ i ∈ (M n).filter (fun i => i ≤ B),
            wt i n * (2 * (2 ^ n * kappa ^ n) / (3 * 2 ^ n) ^ 2) :=
          mul_le_mul_of_nonneg_left (Finset.sum_le_sum hbd) (by norm_num)
      _ = 2 * deltaN n B := by
          rw [← Finset.sum_mul]
          unfold deltaN Wsum
          field_simp
          ring


/-! The claim -/

theorem claim : statement := by
  refine ⟨kappa_eq, ?_, fun B n => cut_identity n B, sup_sandwich, ?_, ?_, ?_, ?_⟩
  · intro n r q z hq hz
    exact ⟨summable_Aterm n r q z, summable_Fterm n r q z, Asum_succ hq n r z,
      Fsum_succ hq n r hz, Delta_succ hq n r z, Gerr_succ hq n r hz⟩
  · rintro ⟨C, hC⟩
    exact consumer_core (fun m hm => ⟨C, fun n =>
      hC n _ (theta_pos (by omega) n)⟩)
  · rintro ⟨C, hC⟩
    exact consumer_core (fun m hm => ⟨C, fun n =>
      (Asum_div_le_mul n 2 3 (theta_pos (by omega) n)).trans (hC n _ (theta_pos (by omega) n))⟩)
  · exact consumer_core
  · intro h
    refine consumer_core (fun m hm => ?_)
    obtain ⟨C, hC⟩ := h m hm
    exact ⟨C, fun n => (Asum_div_le_mul n 2 3 (theta_pos (by omega) n)).trans (hC n)⟩

end Collatz.L10696
