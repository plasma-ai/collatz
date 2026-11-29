/-
Collatz/G2Divergence/L4316_TwoFailureForkPrecision/Proof.lean -- proof of
claim L4316.

Wiki claim: wiki/theory/g2_divergence/L4316_two_failure_fork_precision (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Branch bits and plateaus: while two orbit segments share their branch
  bits, the difference of the orbit values and of the prefix forms is
  multiplied by `3^(ones)/2^j` (`orbit_diff_iter`, `prefix_diff_iter`);
  contacts `v2(x - y) = m` give agreement of the first `m` bits and a
  disagreement at bit `m` (`bits_agree_lt`, `bit_ne_at`).
* The rows `F_j`: the original coefficient vector gives
  `F_j = 3^(o_E(j)) alpha U - 3^(o_O(j)) beta V` on the plateau
  (`shifted_eq`, `shifted_plateau`), whence `F_0`, `F_1` and the formulas
  for `1 <= j <= r`.
* First internal separation: the actual branch at `t = a + d + r` adds
  `epsilon alpha W_t` to the baseline (`shifted_second`).
* Valuations: the correction evaluates to `2^(M+r) epsilon alpha (2 z_t - 1)`
  of exact valuation `L - 1` while the baseline has valuation at least `L`;
  hence primitive precision `L - 1` and `v2 det = L - 1`.
* The two-row lattice: the `Z_2` span is the evaluation lattice by Cramer's
  rule, and the `Z`-span is dense in it; the adjugate identity gives every
  primitive direction.
-/
import Collatz.G2Divergence.L4316_TwoFailureForkPrecision.Statement
import Collatz.G2Divergence.L4315_CofinalGenuinePdForks.Proof
import Mathlib.NumberTheory.Padics.RingHoms

namespace Collatz.L4316

open Collatz.L4314 Collatz.L4315

/-! Branch bits and plateaus -/

theorem bit_cases (z₀ : ℤ) (t : ℕ) : bit z₀ t = 0 ∨ bit z₀ t = 1 := by
  unfold bit
  split_ifs <;> simp

theorem bit_of_even {z₀ : ℤ} {t : ℕ} (h : Even (orbit z₀ t)) : bit z₀ t = 1 := by
  simp [bit, h]

theorem bit_of_odd {z₀ : ℤ} {t : ℕ} (h : Odd (orbit z₀ t)) : bit z₀ t = 0 := by
  have h' : ¬ Even (orbit z₀ t) := Int.not_even_iff_odd.mpr h
  simp [bit, h']

theorem even_iff_bit {z₀ : ℤ} {t : ℕ} : Even (orbit z₀ t) ↔ bit z₀ t = 1 := by
  unfold bit
  split_ifs with h <;> simp [h]

theorem orbit_diff_step {z₀ : ℤ} {t t' : ℕ} (h : bit z₀ t = bit z₀ t') :
    2 * (orbit z₀ (t + 1) - orbit z₀ (t' + 1)) = 3 ^ bit z₀ t * (orbit z₀ t - orbit z₀ t') := by
  by_cases he : Even (orbit z₀ t)
  · have he' : Even (orbit z₀ t') := even_iff_bit.mpr (h ▸ even_iff_bit.mp he)
    have h1 : 2 * orbit z₀ (t + 1) = 3 * orbit z₀ t := shortcut_even he
    have h2 : 2 * orbit z₀ (t' + 1) = 3 * orbit z₀ t' := shortcut_even he'
    rw [bit_of_even he]
    linear_combination h1 - h2
  · have ho : Odd (orbit z₀ t) := Int.not_even_iff_odd.mp he
    have ho' : Odd (orbit z₀ t') := by
      refine Int.not_even_iff_odd.mp fun hh => ?_
      have := even_iff_bit.mp hh
      rw [← h] at this
      exact he (even_iff_bit.mpr this)
    have h1 : 2 * orbit z₀ (t + 1) = orbit z₀ t + 1 := shortcut_odd ho
    have h2 : 2 * orbit z₀ (t' + 1) = orbit z₀ t' + 1 := shortcut_odd ho'
    rw [bit_of_odd ho]
    linear_combination h1 - h2

theorem orbit_diff_iter {z₀ : ℤ} (u w : ℕ) :
    ∀ i, (∀ k < i, bit z₀ (u + k) = bit z₀ (w + k)) →
      2 ^ i * (orbit z₀ (u + i) - orbit z₀ (w + i)) =
        3 ^ (∑ k ∈ Finset.range i, bit z₀ (u + k)) * (orbit z₀ u - orbit z₀ w) := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hk
    have h1 := ih fun k hk' => hk k (by omega)
    have h2 := orbit_diff_step (z₀ := z₀) (hk i (by omega))
    rw [Finset.sum_range_succ, pow_add, pow_succ]
    calc 2 ^ i * 2 * (orbit z₀ (u + (i + 1)) - orbit z₀ (w + (i + 1)))
        = 2 ^ i * (2 * (orbit z₀ (u + i + 1) - orbit z₀ (w + i + 1))) := by
          rw [← add_assoc, ← add_assoc]; ring
      _ = 3 ^ bit z₀ (u + i) * (2 ^ i * (orbit z₀ (u + i) - orbit z₀ (w + i))) := by
          rw [h2]; ring
      _ = _ := by rw [h1]; ring

theorem bit_eq_of_even_iff {z₀ : ℤ} {t t' : ℕ}
    (h : Even (orbit z₀ t) ↔ Even (orbit z₀ t')) : bit z₀ t = bit z₀ t' := by
  unfold bit
  by_cases he : Even (orbit z₀ t)
  · simp [he, h.mp he]
  · have he' : ¬ Even (orbit z₀ t') := fun h' => he (h.mpr h')
    simp [he, he']

theorem bits_agree_lt {z₀ : ℤ} (u w : ℕ) :
    ∀ k < padicValInt 2 (orbit z₀ u - orbit z₀ w), bit z₀ (u + k) = bit z₀ (w + k) := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro hk
    by_cases h0 : orbit z₀ u - orbit z₀ w = 0
    · rw [h0, v2_zero] at hk; omega
    have hdvd : (2 : ℤ) ^ (k + 1) ∣ orbit z₀ u - orbit z₀ w :=
      two_pow_dvd_of_le (by omega)
    have h1 := orbit_diff_iter (z₀ := z₀) u w k fun k' hk' => ih k' hk' (by omega)
    have h2 : (2 : ℤ) ^ k * 2 ∣ 2 ^ k * (orbit z₀ (u + k) - orbit z₀ (w + k)) := by
      rw [h1, ← pow_succ]
      exact hdvd.mul_left _
    have h3 : (2 : ℤ) ∣ orbit z₀ (u + k) - orbit z₀ (w + k) :=
      (mul_dvd_mul_iff_left (by positivity)).mp h2
    have h4 := Int.even_sub.mp (even_iff_two_dvd.mpr h3)
    exact bit_eq_of_even_iff h4

theorem bit_ne_at {z₀ : ℤ} (u w : ℕ) (hne : orbit z₀ u ≠ orbit z₀ w) :
    bit z₀ (u + padicValInt 2 (orbit z₀ u - orbit z₀ w)) ≠
      bit z₀ (w + padicValInt 2 (orbit z₀ u - orbit z₀ w)) := by
  have hd : orbit z₀ u - orbit z₀ w ≠ 0 := sub_ne_zero.mpr hne
  have h1 := orbit_diff_iter (z₀ := z₀) u w (padicValInt 2 (orbit z₀ u - orbit z₀ w))
    fun k hk => bits_agree_lt u w k hk
  intro hbit
  set m := padicValInt 2 (orbit z₀ u - orbit z₀ w) with hm
  have hev : Even (orbit z₀ (u + m) - orbit z₀ (w + m)) :=
    Int.even_sub.mpr (by rw [even_iff_bit, even_iff_bit, hbit])
  have h0 : orbit z₀ (u + m) - orbit z₀ (w + m) ≠ 0 := by
    intro h0
    rw [h0, mul_zero] at h1
    exact (mul_ne_zero (by positivity) hd) h1.symm
  have h2 := congrArg (padicValInt 2) h1
  rw [v2_mul (by positivity) h0, v2_mul (by positivity) hd, v2_two_pow, v2_three_pow] at h2
  have h3 : 1 ≤ padicValInt 2 (orbit z₀ (u + m) - orbit z₀ (w + m)) :=
    le_v2_of_dvd h0 (r := 1) (by simpa using even_iff_two_dvd.mp hev)
  omega

/-! Prefix forms along plateaus -/

theorem prefix_diff_step {z₀ : ℤ} {t t' : ℕ} (h : bit z₀ t = bit z₀ t') :
    prefixForm z₀ (t + 1) - prefixForm z₀ (t' + 1) =
      ((3 : ℚ) ^ bit z₀ t / 2) • (prefixForm z₀ t - prefixForm z₀ t') := by
  by_cases he : Even (orbit z₀ t)
  · have he' : Even (orbit z₀ t') := even_iff_bit.mpr (h ▸ even_iff_bit.mp he)
    rw [prefixForm_succ_even he, prefixForm_succ_even he', bit_of_even he]
    ext <;> simp <;> ring
  · have ho : Odd (orbit z₀ t) := Int.not_even_iff_odd.mp he
    have ho' : Odd (orbit z₀ t') := by
      refine Int.not_even_iff_odd.mp fun hh => ?_
      have := even_iff_bit.mp hh
      rw [← h] at this
      exact he (even_iff_bit.mpr this)
    rw [prefixForm_succ_odd ho, prefixForm_succ_odd ho', bit_of_odd ho]
    ext <;> simp <;> ring

theorem prefix_diff_iter {z₀ : ℤ} (u w : ℕ) :
    ∀ i, (∀ k < i, bit z₀ (u + k) = bit z₀ (w + k)) →
      (2 : ℚ) ^ i • (prefixForm z₀ (u + i) - prefixForm z₀ (w + i)) =
        (3 : ℚ) ^ (∑ k ∈ Finset.range i, bit z₀ (u + k)) •
          (prefixForm z₀ u - prefixForm z₀ w) := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hk
    have h1 := ih fun k hk' => hk k (by omega)
    have h2 := prefix_diff_step (z₀ := z₀) (hk i (by omega))
    rw [show u + (i + 1) = u + i + 1 by ring, show w + (i + 1) = w + i + 1 by ring, h2,
      Finset.sum_range_succ, pow_add (3 : ℚ), smul_smul]
    have h3 : (2 : ℚ) ^ (i + 1) * (3 ^ bit z₀ (u + i) / 2) = 3 ^ bit z₀ (u + i) * 2 ^ i := by
      rw [pow_succ]; ring
    rw [h3, mul_smul, h1, smul_smul]
    congr 1
    ring

/-! The first `d` steps of a start are `3z/2` steps -/

theorem even_run {z₀ : ℤ} (t j : ℕ) (h : (2 : ℤ) ^ (j + 1) ∣ orbit z₀ t) :
    Even (orbit z₀ (t + j)) := by
  have h1 := orbit_add_even (z₀ := z₀) t j ((pow_dvd_pow 2 (Nat.le_succ j)).trans h)
  have h2 : (2 : ℤ) ^ (j + 1) ∣ 2 ^ j * orbit z₀ (t + j) := by
    rw [h1]
    exact h.trans (dvd_mul_left _ _)
  have h3 : (2 : ℤ) ∣ orbit z₀ (t + j) := by
    rw [pow_succ] at h2
    exact (mul_dvd_mul_iff_left (by positivity)).mp h2
  exact even_iff_two_dvd.mpr h3

theorem prefix_run {z₀ : ℤ} (t : ℕ) :
    ∀ j, (2 : ℤ) ^ j ∣ orbit z₀ t → prefixForm z₀ (t + j) = ((3 : ℚ) / 2) ^ j • prefixForm z₀ t := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro h
    have h1 := ih ((pow_dvd_pow 2 (Nat.le_succ j)).trans h)
    rw [← add_assoc, prefixForm_succ_even (even_run t j h), h1, pow_succ]
    ext <;> simp <;> ring

/-! The rows `F_j` of the original coefficient vector -/

theorem shifted_eq (z₀ : ℤ) (d a b c j : ℕ) :
    shiftedForm z₀ d a b c j =
      (alphaStar z₀ d a b c : ℚ) •
          ((2 : ℚ) ^ (c + 1 + d + j) • (prefixForm z₀ (a + d + j) - prefixForm z₀ (b + d + j))) -
        (betaStar z₀ d a b c : ℚ) •
          ((2 : ℚ) ^ (c + 1 + d + j) •
            (prefixForm z₀ (b + d + 1 + j) - prefixForm z₀ (c + d + 1 + j))) := by
  have e1 : b + 1 + d + j = b + d + 1 + j := by ring
  have e2 : c + 1 + d + j = c + d + 1 + j := by ring
  unfold shiftedForm
  simp only [Fin.sum_univ_four, tau, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val, e1,
    e2, kappa, alphaStar, betaStar]
  ext <;> simp <;> ring

theorem shifted_plateau {z₀ : ℤ} {d a b c r j : ℕ} (hj : j ≤ r)
    (hE : ∀ k < r, bit z₀ (a + d + k) = bit z₀ (b + d + k))
    (hO : ∀ k < j, bit z₀ (b + d + 1 + k) = bit z₀ (c + d + 1 + k)) :
    shiftedForm z₀ d a b c j =
      ((3 : ℚ) ^ (oCount z₀ d b j) * (alphaStar z₀ d a b c : ℚ)) • alignedU z₀ d a b c -
        ((3 : ℚ) ^ (∑ k ∈ Finset.range j, bit z₀ (b + d + 1 + k)) *
          (betaStar z₀ d a b c : ℚ)) • alignedV z₀ d b c := by
  have hE' : ∀ k < j, bit z₀ (a + d + k) = bit z₀ (b + d + k) := fun k hk => hE k (by omega)
  have h1 := prefix_diff_iter (z₀ := z₀) (a + d) (b + d) j hE'
  have h2 := prefix_diff_iter (z₀ := z₀) (b + d + 1) (c + d + 1) j hO
  have hs : ∑ k ∈ Finset.range j, bit z₀ (a + d + k) = oCount z₀ d b j :=
    Finset.sum_congr rfl fun k hk => hE' k (Finset.mem_range.mp hk)
  rw [hs] at h1
  rw [shifted_eq, pow_add (2 : ℚ) (c + 1 + d) j, mul_smul, mul_smul, h1, h2]
  unfold alignedU alignedV
  simp only [smul_smul]
  congr 1 <;> congr 1 <;> ring

/-! The bits of a canonical bank -/

theorem bank_bits {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s) :
    (∀ k < r, bit z₀ (a + d + k) = bit z₀ (b + d + k)) ∧
      bit z₀ (a + d + r) ≠ bit z₀ (b + d + r) ∧
      (∀ k < r + 1, bit z₀ (b + d + 1 + k) = bit z₀ (c + d + 1 + k)) ∧
      bit z₀ (b + d) = 1 ∧ bit z₀ (b + d + 1) = 0 := by
  obtain ⟨hz, hab, hbc, ha, hbS, hcS, hrE, hrE', hr, hsE, hrs⟩ := hb
  have h : 0 < z₀ := by omega
  obtain ⟨-, -, fb3, fb4, fb5, fb6⟩ := start_facts h hbS
  obtain ⟨-, -, fc3, fc4, fc5, fc6⟩ := start_facts h hcS
  have hEb : Even (orbit z₀ (b + d)) := even_of_depth_pos (t := b + d) (by omega)
  have hEc : Even (orbit z₀ (c + d)) := even_of_depth_pos (t := c + d) (by omega)
  have hne : orbit z₀ (a + d) ≠ orbit z₀ (b + d) := by
    intro h0
    have : e z₀ d a - e z₀ d b = 0 := sub_eq_zero.mpr h0
    rw [this, v2_zero] at hrE
    omega
  have hbc0 : orbit z₀ (b + d) - orbit z₀ (c + d) ≠ 0 := by
    intro h0
    have : e z₀ d b - e z₀ d c = 0 := h0
    rw [this, v2_zero] at hsE
    omega
  have hD0 : orbit z₀ (b + d + 1) - orbit z₀ (c + d + 1) ≠ 0 := by
    intro h0
    apply hbc0
    omega
  have hv : padicValInt 2 (orbit z₀ (b + d + 1) - orbit z₀ (c + d + 1)) + 1 = s := by
    have h2 : 2 * (orbit z₀ (b + d + 1) - orbit z₀ (c + d + 1)) =
        3 * (orbit z₀ (b + d) - orbit z₀ (c + d)) := by omega
    have hv := congrArg (padicValInt 2) h2
    rw [v2_mul (by norm_num) hD0, v2_mul (by norm_num) hbc0, v2_two, v2_three] at hv
    have : s = padicValInt 2 (orbit z₀ (b + d) - orbit z₀ (c + d)) := hsE
    omega
  refine ⟨fun k hk => bits_agree_lt (a + d) (b + d) k (by
      have : r = padicValInt 2 (orbit z₀ (a + d) - orbit z₀ (b + d)) := hrE
      omega), ?_, fun k hk => bits_agree_lt (b + d + 1) (c + d + 1) k (by omega),
    bit_of_even hEb, bit_of_odd (odd_of_depth_zero h fb5)⟩
  have := bit_ne_at (z₀ := z₀) (a + d) (b + d) hne
  rwa [show padicValInt 2 (orbit z₀ (a + d) - orbit z₀ (b + d)) = r from hrE.symm] at this

theorem bank_alpha {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s) :
    ∃ α β : ℤ, alphaStar z₀ d a b c = α ∧ betaStar z₀ d a b c = β ∧
      kappa z₀ d a b c = ![α, -α, -β, β] ∧ Odd β ∧ α ≠ 0 ∧ padicValInt 2 α + r + 1 = s := by
  obtain ⟨hz, hab, hbc, ha, hbS, hcS, hrE, hrE', hr, hsE, hrs⟩ := hb
  have h : 0 < z₀ := by omega
  obtain ⟨α, β, hκ, hβodd, hα0, hvα, -⟩ := fork_data h ha hbS hcS hr hrE hsE hrs
  have h0 := congrFun hκ 0
  have h3 := congrFun hκ 3
  simp only [kappa, Matrix.cons_val_zero, Matrix.cons_val] at h0 h3
  exact ⟨α, β, h0, h3, hκ, hβodd, hα0, hvα⟩

/-! The plateau rows -/

theorem sum_shift (z₀ : ℤ) (d b j : ℕ) :
    (∑ k ∈ Finset.range j, bit z₀ (b + d + 1 + k)) + bit z₀ (b + d) =
      oCount z₀ d b j + bit z₀ (b + d + j) := by
  have h1 := Finset.sum_range_succ (fun k => bit z₀ (b + d + k)) j
  have h2 := Finset.sum_range_succ' (fun k => bit z₀ (b + d + k)) j
  simp only [add_zero] at h2
  unfold oCount
  rw [h1] at h2
  have e : ∑ k ∈ Finset.range j, bit z₀ (b + d + (k + 1)) =
      ∑ k ∈ Finset.range j, bit z₀ (b + d + 1 + k) :=
    Finset.sum_congr rfl fun k _ => by rw [show b + d + (k + 1) = b + d + 1 + k by ring]
  rw [e] at h2
  omega

theorem rows_zero_one {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s) :
    shiftedForm z₀ d a b c 0 =
        (alphaStar z₀ d a b c : ℚ) • alignedU z₀ d a b c -
          (betaStar z₀ d a b c : ℚ) • alignedV z₀ d b c ∧
      shiftedForm z₀ d a b c 1 =
        (3 * (alphaStar z₀ d a b c : ℚ)) • alignedU z₀ d a b c -
          (betaStar z₀ d a b c : ℚ) • alignedV z₀ d b c := by
  obtain ⟨hE, -, hO, hb1, hb2⟩ := bank_bits hb
  have hr : 2 ≤ r := hb.2.2.2.2.2.2.2.2.1
  constructor
  · have := shifted_plateau (z₀ := z₀) (d := d) (a := a) (b := b) (c := c) (r := r) (j := 0)
      (by omega) hE (fun k hk => by omega)
    simpa [oCount] using this
  · have := shifted_plateau (z₀ := z₀) (d := d) (a := a) (b := b) (c := c) (r := r) (j := 1)
      (by omega) hE (fun k hk => hO k (by omega))
    simpa [oCount, hb1, hb2] using this

theorem rows_plateau {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s)
    {j : ℕ} (hjr : j ≤ r) :
    (bit z₀ (b + d + j) = 0 →
      shiftedForm z₀ d a b c j =
        (3 : ℚ) ^ ((oCount z₀ d b j : ℤ) - 1) • shiftedForm z₀ d a b c 1) ∧
    (bit z₀ (b + d + j) ≠ 0 →
      shiftedForm z₀ d a b c j =
        (3 : ℚ) ^ (oCount z₀ d b j) • shiftedForm z₀ d a b c 0) := by
  obtain ⟨hE, -, hO, hb1, hb2⟩ := bank_bits hb
  obtain ⟨h0, h1⟩ := rows_zero_one hb
  have hpl := shifted_plateau (z₀ := z₀) (d := d) (a := a) (b := b) (c := c) (r := r) (j := j)
    hjr hE (fun k hk => hO k (by omega))
  have hsh := sum_shift z₀ d b j
  rw [hb1] at hsh
  constructor
  · intro hbj
    rw [hbj] at hsh
    obtain ⟨k, hk⟩ : ∃ k, oCount z₀ d b j = k + 1 := ⟨oCount z₀ d b j - 1, by omega⟩
    have hk' : ∑ k ∈ Finset.range j, bit z₀ (b + d + 1 + k) = k := by omega
    rw [hpl, hk', hk, h1]
    rw [show (((k + 1 : ℕ) : ℤ) - 1) = (k : ℤ) by push_cast; ring, zpow_natCast, smul_sub,
      smul_smul, smul_smul]
    congr 1
    congr 1
    ring
  · intro hbj
    have hbj1 : bit z₀ (b + d + j) = 1 := by
      rcases bit_cases z₀ (b + d + j) with h | h
      · exact absurd h hbj
      · exact h
    rw [hbj1] at hsh
    have hk' : ∑ k ∈ Finset.range j, bit z₀ (b + d + 1 + k) = oCount z₀ d b j := by omega
    rw [hpl, hk', h0, smul_sub, smul_smul, smul_smul]

theorem shifted_zero_init {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s) :
    shiftedForm z₀ d a b c 0 = (3 : ℚ) ^ d • initialForm z₀ d a b c := by
  obtain ⟨hz, hab, hbc, ha, hbS, hcS, hrE, hrE', hr, hsE, hrs⟩ := hb
  have hdvd : ∀ i, (2 : ℤ) ^ d ∣ orbit z₀ (tau a b c i) := by
    intro i
    have : d ≤ depth z₀ (tau a b c i) := by
      fin_cases i
      · have h1 := ha.2.2.1
        show d ≤ depth z₀ a
        omega
      · have h1 := hbS.2.2.1
        show d ≤ depth z₀ b
        omega
      · have h1 := hbS.2.2.2
        show d ≤ depth z₀ (b + 1)
        omega
      · have h1 := hcS.2.2.2
        show d ≤ depth z₀ (c + 1)
        omega
    exact two_pow_dvd_of_le this
  unfold shiftedForm initialForm
  rw [Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [add_zero]
  rw [prefix_run (tau a b c i) d (hdvd i), smul_smul, smul_smul]
  congr 1
  rw [pow_add (2 : ℚ), div_pow]
  field_simp

/-! The second row -/

theorem split_step {z₀ : ℤ} {x y : ℕ} (hne : bit z₀ x ≠ bit z₀ y) (M r o : ℕ) (U₀ : ℚ × ℚ)
    (hrel : (2 : ℚ) ^ r • (prefixForm z₀ x - prefixForm z₀ y) = (3 : ℚ) ^ o • U₀) :
    (2 : ℚ) ^ (M + r + 1) • (prefixForm z₀ (x + 1) - prefixForm z₀ (y + 1)) =
      (3 : ℚ) ^ (o + bit z₀ y) • ((2 : ℚ) ^ M • U₀) +
        (((bit z₀ x : ℤ) - bit z₀ y : ℤ) : ℚ) •
          ((2 : ℚ) ^ (M + r) • (2 * (prefixForm z₀ x).1, 2 * (prefixForm z₀ x).2 - 1)) := by
  have hP := congrArg Prod.fst hrel
  have hR := congrArg Prod.snd hrel
  simp only [Prod.smul_fst, Prod.smul_snd, Prod.fst_sub, Prod.snd_sub, smul_eq_mul] at hP hR
  by_cases he : Even (orbit z₀ x)
  · have hy : Odd (orbit z₀ y) := by
      refine Int.not_even_iff_odd.mp fun hh => hne ?_
      rw [bit_of_even he, bit_of_even hh]
    rw [prefixForm_succ_even he, prefixForm_succ_odd hy, bit_of_even he, bit_of_odd hy]
    ext
    · simp only [Prod.smul_fst, Prod.fst_sub, Prod.fst_add, smul_eq_mul]
      push_cast
      linear_combination (2 : ℚ) ^ M * hP
    · simp only [Prod.smul_snd, Prod.snd_sub, Prod.snd_add, smul_eq_mul]
      push_cast
      linear_combination (2 : ℚ) ^ M * hR
  · have hx : Odd (orbit z₀ x) := Int.not_even_iff_odd.mp he
    have hy : Even (orbit z₀ y) := by
      by_contra hh
      exact hne (by rw [bit_of_odd hx, bit_of_odd (Int.not_even_iff_odd.mp hh)])
    rw [prefixForm_succ_odd hx, prefixForm_succ_even hy, bit_of_odd hx, bit_of_even hy]
    ext
    · simp only [Prod.smul_fst, Prod.fst_sub, Prod.fst_add, smul_eq_mul]
      push_cast
      linear_combination 3 * (2 : ℚ) ^ M * hP
    · simp only [Prod.smul_snd, Prod.snd_sub, Prod.snd_add, smul_eq_mul]
      push_cast
      linear_combination 3 * (2 : ℚ) ^ M * hR

theorem shifted_second {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s) :
    shiftedForm z₀ d a b c (r + 1) =
      ((3 : ℚ) ^ (oCount z₀ d b (r + 1)) * (alphaStar z₀ d a b c : ℚ)) • alignedU z₀ d a b c +
        ((((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r) : ℤ) : ℚ) *
            (alphaStar z₀ d a b c : ℚ)) • corrW z₀ d a c r -
        ((3 : ℚ) ^ (∑ k ∈ Finset.range (r + 1), bit z₀ (b + d + 1 + k)) *
          (betaStar z₀ d a b c : ℚ)) • alignedV z₀ d b c := by
  obtain ⟨hE, hne, hO, hb1, hb2⟩ := bank_bits hb
  have h1 := prefix_diff_iter (z₀ := z₀) (a + d) (b + d) r hE
  have h2 := prefix_diff_iter (z₀ := z₀) (b + d + 1) (c + d + 1) (r + 1) hO
  have hs : ∑ k ∈ Finset.range r, bit z₀ (a + d + k) = ∑ k ∈ Finset.range r, bit z₀ (b + d + k) :=
    Finset.sum_congr rfl fun k hk => hE k (Finset.mem_range.mp hk)
  rw [hs] at h1
  have h3 := split_step hne (c + 1 + d) r _ _ h1
  have ho : oCount z₀ d b (r + 1) = (∑ k ∈ Finset.range r, bit z₀ (b + d + k)) + bit z₀ (b + d + r) := by
    unfold oCount
    exact Finset.sum_range_succ _ _
  rw [shifted_eq, ho]
  have h4 : (2 : ℚ) ^ (c + 1 + d + (r + 1)) =  (2 : ℚ) ^ (c + 1 + d) * 2 ^ (r + 1) := pow_add _ _ _
  rw [show c + 1 + d + (r + 1) = c + 1 + d + r + 1 by ring] at h4 ⊢
  rw [show a + d + (r + 1) = a + d + r + 1 by ring, show b + d + (r + 1) = b + d + r + 1 by ring,
    h3, h4, mul_smul, h2, smul_comm ((2 : ℚ) ^ (c + 1 + d))]
  unfold alignedU alignedV corrW
  module

theorem second_row {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s) :
    (bit z₀ (b + d + r + 1) = 0 →
        shiftedForm z₀ d a b c (r + 1) =
          (3 : ℚ) ^ ((∑ i ∈ Finset.range (r + 1), bit z₀ (b + d + i) : ℕ) - 1 : ℤ) •
              shiftedForm z₀ d a b c 1 +
            (((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r) : ℤ) *
                (alphaStar z₀ d a b c : ℚ)) • corrW z₀ d a c r) ∧
      (bit z₀ (b + d + r + 1) = 1 →
        shiftedForm z₀ d a b c (r + 1) =
          (3 : ℚ) ^ (∑ i ∈ Finset.range (r + 1), bit z₀ (b + d + i)) •
              shiftedForm z₀ d a b c 0 +
            (((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r) : ℤ) *
                (alphaStar z₀ d a b c : ℚ)) • corrW z₀ d a c r) := by
  obtain ⟨-, -, -, hb1, -⟩ := bank_bits hb
  obtain ⟨h0, h1⟩ := rows_zero_one hb
  have h2 := shifted_second hb
  have hsh := sum_shift z₀ d b (r + 1)
  rw [hb1] at hsh
  unfold oCount at h2 hsh
  change _ + 1 = _ + bit z₀ (b + d + r + 1) at hsh
  constructor
  · intro hq
    rw [hq] at hsh
    obtain ⟨k, hk⟩ : ∃ k, ∑ i ∈ Finset.range (r + 1), bit z₀ (b + d + i) = k + 1 :=
      ⟨(∑ i ∈ Finset.range (r + 1), bit z₀ (b + d + i)) - 1, by omega⟩
    have hk' : ∑ k ∈ Finset.range (r + 1), bit z₀ (b + d + 1 + k) = k := by omega
    rw [h2, hk', hk, h1]
    rw [show (((k + 1 : ℕ) : ℤ) - 1) = (k : ℤ) by push_cast; ring, zpow_natCast]
    module
  · intro hq
    rw [hq] at hsh
    have hk' : ∑ k ∈ Finset.range (r + 1), bit z₀ (b + d + 1 + k) =
        ∑ i ∈ Finset.range (r + 1), bit z₀ (b + d + i) := by omega
    rw [h2, hk', h0]
    module

/-! Valuations of the second row -/

theorem corrW_value (z₀ : ℤ) (d a c r : ℕ) :
    formValue z₀ (corrW z₀ d a c r) =
      (2 : ℚ) ^ (c + 1 + d + r) * (2 * (orbit z₀ (a + d + r) : ℚ) - 1) := by
  have h := formValue_prefixForm z₀ (a + d + r)
  unfold formValue at h ⊢
  unfold corrW
  simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  rw [← h]
  ring

theorem formValue_add_smul (z₀ : ℤ) (u v : ℚ) (H K : ℚ × ℚ) :
    formValue z₀ (u • H + v • K) = u * formValue z₀ H + v * formValue z₀ K := by
  simp only [formValue, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  ring

theorem bank_fork {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s) :
    ForkProperties z₀ d a b c r s := by
  obtain ⟨hz, hab, hbc, ha, hbS, hcS, hrE, hrE', hr, hsE, hrs⟩ := hb
  exact fork_properties (by omega) ha hbS hcS hab hbc hr hrE hsE hrs

theorem zero_value {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s) :
    formValue z₀ (shiftedForm z₀ d a b c 0) = 0 := by
  obtain ⟨-, ⟨l, -, -, hl⟩, -⟩ := bank_fork hb
  rw [shifted_zero_init hb, hl]
  simp only [formValue, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  ring

theorem second_value {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s)
    {A₁ B₁ A₂ B₂ : ℤ} (hF1 : shiftedForm z₀ d a b c 1 = ((A₁ : ℚ), (B₁ : ℚ)))
    (hF2 : shiftedForm z₀ d a b c (r + 1) = ((A₂ : ℚ), (B₂ : ℚ)))
    (hdiv : (2 : ℤ) ^ (c + 1 + d + s) ∣ A₁ * z₀ + B₁) :
    ∃ Y : ℤ, (2 : ℤ) ^ (c + 1 + d + s) ∣ Y ∧
      A₂ * z₀ + B₂ =
        ((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r)) * alphaStar z₀ d a b c *
            2 ^ (c + 1 + d + r) * (2 * orbit z₀ (a + d + r) - 1) + Y := by
  obtain ⟨hq0, hq1⟩ := second_row hb
  obtain ⟨-, -, -, hb1, -⟩ := bank_bits hb
  have hW := corrW_value z₀ d a c r
  have hF0 := zero_value hb
  rcases bit_cases z₀ (b + d + r + 1) with hq | hq
  · have h := hq0 hq
    rw [hF2, hF1] at h
    have hsh := sum_shift z₀ d b (r + 1)
    rw [hb1] at hsh
    unfold oCount at hsh
    change _ + 1 = _ + bit z₀ (b + d + r + 1) at hsh
    rw [hq] at hsh
    obtain ⟨k, hk⟩ : ∃ k, ∑ i ∈ Finset.range (r + 1), bit z₀ (b + d + i) = k + 1 :=
      ⟨(∑ i ∈ Finset.range (r + 1), bit z₀ (b + d + i)) - 1, by omega⟩
    rw [hk, show (((k + 1 : ℕ) : ℤ) - 1) = (k : ℤ) by push_cast; ring, zpow_natCast] at h
    have h' := congrArg (formValue z₀) h
    rw [formValue_add_smul, hW] at h'
    refine ⟨3 ^ k * (A₁ * z₀ + B₁), hdiv.mul_left _, ?_⟩
    have hz : ((A₂ * z₀ + B₂ : ℤ) : ℚ) = ((((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r)) *
        alphaStar z₀ d a b c * 2 ^ (c + 1 + d + r) * (2 * orbit z₀ (a + d + r) - 1) +
        3 ^ k * (A₁ * z₀ + B₁) : ℤ) : ℚ) := by
      push_cast
      unfold formValue at h'
      simp only at h'
      push_cast at h'
      linear_combination h'
    exact_mod_cast hz
  · have h := hq1 hq
    rw [hF2] at h
    have h' := congrArg (formValue z₀) h
    rw [formValue_add_smul, hW, hF0] at h'
    refine ⟨0, dvd_zero _, ?_⟩
    have hz : ((A₂ * z₀ + B₂ : ℤ) : ℚ) = ((((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r)) *
        alphaStar z₀ d a b c * 2 ^ (c + 1 + d + r) * (2 * orbit z₀ (a + d + r) - 1) +
        0 : ℤ) : ℚ) := by
      push_cast
      unfold formValue at h'
      simp only at h'
      push_cast at h'
      linear_combination h'
    exact_mod_cast hz

theorem v2_add_of_dvd {X Y : ℤ} {n : ℕ} (hX0 : X ≠ 0) (hX : padicValInt 2 X = n)
    (hY : (2 : ℤ) ^ (n + 1) ∣ Y) : X + Y ≠ 0 ∧ padicValInt 2 (X + Y) = n := by
  obtain ⟨x, hx⟩ : (2 : ℤ) ^ n ∣ X := two_pow_dvd_of_le hX.ge
  obtain ⟨y, hy⟩ := hY
  have hx0 : x ≠ 0 := by rintro rfl; simp at hx; exact hX0 hx
  have hxo : Odd x := by
    have := congrArg (padicValInt 2) hx
    rw [v2_mul (by positivity) hx0, v2_two_pow] at this
    exact odd_of_v2_eq_zero hx0 (by omega)
  have hodd : Odd (x + 2 * y) := hxo.add_even ⟨y, by ring⟩
  have hs : X + Y = 2 ^ n * (x + 2 * y) := by rw [hx, hy]; ring
  have hne : x + 2 * y ≠ 0 := by
    intro h0; rw [h0] at hodd; simp at hodd
  refine ⟨by rw [hs]; exact mul_ne_zero (by positivity) hne, ?_⟩
  rw [hs, v2_mul (by positivity) hne, v2_two_pow, v2_odd hodd]
  rfl

theorem prim_v2 {p q z : ℤ} (hp : Odd p) (hV : p * z + q ≠ 0) :
    padicValInt 2 ((p * z + q) / (Int.gcd p q : ℤ)) = padicValInt 2 (p * z + q) := by
  have hn : ((Int.gcd p q : ℕ) : ℤ) ∣ p * z + q :=
    dvd_add (dvd_mul_of_dvd_left (Int.gcd_dvd_left p q) _) (Int.gcd_dvd_right p q)
  obtain ⟨w, hw⟩ := hn
  have hn0 : ((Int.gcd p q : ℕ) : ℤ) ≠ 0 := by
    have := (odd_gcd_of_odd (q := q) hp).pos
    exact_mod_cast this.ne'
  have hw0 : w ≠ 0 := by
    rintro rfl
    exact hV (by simpa using hw)
  have hdiv : (p * z + q) / ((Int.gcd p q : ℕ) : ℤ) = w := by
    rw [hw]; exact Int.mul_ediv_cancel_left _ hn0
  rw [hdiv]
  have hvw := congrArg (padicValInt 2) hw
  rw [v2_mul hn0 hw0, v2_odd (x := ((Int.gcd p q : ℕ) : ℤ))
    (by exact_mod_cast (odd_gcd_of_odd (q := q) hp))] at hvw
  omega

theorem row_data {z₀ : ℤ} {d a b c r s : ℕ} (hb : CanonicalBank z₀ d a b c r s) :
    ∃ A₁ B₁ A₂ B₂ : ℤ, shiftedForm z₀ d a b c 1 = ((A₁ : ℚ), (B₁ : ℚ)) ∧
      shiftedForm z₀ d a b c (r + 1) = ((A₂ : ℚ), (B₂ : ℚ)) ∧ Odd A₁ ∧ Odd A₂ ∧
      A₁ * z₀ + B₁ ≠ 0 ∧ padicValInt 2 (A₁ * z₀ + B₁) = c + 1 + d + s ∧
      A₂ * z₀ + B₂ ≠ 0 ∧ padicValInt 2 (A₂ * z₀ + B₂) = c + 1 + d + s - 1 := by
  obtain ⟨-, -, hshift, ⟨p₁, q₁, hF1, -, hne1, hprec1⟩, -⟩ := bank_fork hb
  obtain ⟨p', q', hF1', hp1, -⟩ := hshift 1
  obtain ⟨A₂, B₂, hF2, hA2, -⟩ := hshift (r + 1)
  have hpq := hF1.symm.trans hF1'
  have hp : (p₁ : ℚ) = p' := (Prod.mk.inj hpq).1
  have hp1' : p₁ = p' := by exact_mod_cast hp
  have hp1o : Odd p₁ := hp1' ▸ hp1
  have hV1 := prim_v2 (z := z₀) hp1o hne1
  rw [hprec1] at hV1
  have hdiv : (2 : ℤ) ^ (c + 1 + d + s) ∣ p₁ * z₀ + q₁ := two_pow_dvd_of_le hV1.le
  obtain ⟨Y, hY, hval⟩ := second_value hb hF1 hF2 hdiv
  obtain ⟨α, β, hα, -, -, -, hα0, hvα⟩ := bank_alpha hb
  obtain ⟨-, hne, -⟩ := bank_bits hb
  have hz : 0 < z₀ := by have := hb.1; omega
  have hε : ((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r) = 1) ∨
      ((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r) = -1) := by
    rcases bit_cases z₀ (a + d + r) with h1 | h1 <;> rcases bit_cases z₀ (b + d + r) with h2 | h2 <;>
      simp_all
  have hε0 : ((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r)) ≠ 0 := by
    rcases hε with h | h <;> rw [h] <;> norm_num
  have hodd : Odd (2 * orbit z₀ (a + d + r) - 1) := ⟨orbit z₀ (a + d + r) - 1, by ring⟩
  have hodd0 : 2 * orbit z₀ (a + d + r) - 1 ≠ 0 := by
    intro h0; rw [h0] at hodd; simp at hodd
  have hX0 : ((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r)) * alphaStar z₀ d a b c *
      2 ^ (c + 1 + d + r) * (2 * orbit z₀ (a + d + r) - 1) ≠ 0 := by
    rw [hα]
    exact mul_ne_zero (mul_ne_zero (mul_ne_zero hε0 hα0) (by positivity)) hodd0
  have hX : padicValInt 2 (((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r)) *
      alphaStar z₀ d a b c * 2 ^ (c + 1 + d + r) * (2 * orbit z₀ (a + d + r) - 1)) =
        c + 1 + d + s - 1 := by
    rw [hα, v2_mul (mul_ne_zero (mul_ne_zero hε0 hα0) (by positivity)) hodd0,
      v2_mul (mul_ne_zero hε0 hα0) (by positivity), v2_mul hε0 hα0, v2_two_pow, v2_odd hodd]
    have hε1 : padicValInt 2 ((bit z₀ (a + d + r) : ℤ) - bit z₀ (b + d + r)) = 0 := by
      rcases hε with h | h <;> rw [h]
      · exact v2_odd (by decide)
      · exact v2_odd (by decide)
    rw [hε1]
    omega
  have hY' : (2 : ℤ) ^ (c + 1 + d + s - 1 + 1) ∣ Y := by
    have : c + 1 + d + s - 1 + 1 = c + 1 + d + s := by omega
    rw [this]; exact hY
  obtain ⟨hne2, hv2⟩ := v2_add_of_dvd hX0 hX hY'
  rw [← hval] at hne2 hv2
  exact ⟨p₁, q₁, A₂, B₂, hF1, hF2, hp1o, hA2, hne1, hV1.symm, hne2, hv2⟩

/-! The two-adic lattice -/

theorem isUnit_odd_sub {a : ℤ} (ha : Odd a) (t : ℤ_[2]) : IsUnit ((a : ℤ_[2]) - 2 * t) := by
  rw [PadicInt.isUnit_iff]
  refine le_antisymm (PadicInt.norm_le_one _) (not_lt.mp fun hlt => ?_)
  have h1 : (2 : ℤ_[2]) ∣ (a : ℤ_[2]) - 2 * t := by
    have := (PadicInt.norm_lt_one_iff_dvd _).mp hlt
    simpa using this
  have h2 : (2 : ℤ_[2]) ∣ (a : ℤ_[2]) := by
    have := dvd_add h1 (dvd_mul_right (2 : ℤ_[2]) t)
    simpa using this
  have h3 : ‖(a : ℤ_[2])‖ < 1 := (PadicInt.norm_lt_one_iff_dvd _).mpr (by simpa using h2)
  have h4 : ((2 : ℕ) : ℤ) ∣ a := (PadicInt.norm_int_lt_one_iff_dvd a).mp h3
  exact (Int.not_even_iff_odd.mpr ha) (even_iff_two_dvd.mpr (by exact_mod_cast h4))

theorem isClosed_lattice (z : ℤ) (n : ℕ) :
    IsClosed {x : ℤ_[2] × ℤ_[2] | (2 : ℤ_[2]) ^ n ∣ x.1 * (z : ℤ_[2]) + x.2} := by
  have : {x : ℤ_[2] × ℤ_[2] | (2 : ℤ_[2]) ^ n ∣ x.1 * (z : ℤ_[2]) + x.2} =
      (fun x : ℤ_[2] × ℤ_[2] => ‖x.1 * (z : ℤ_[2]) + x.2‖) ⁻¹' Set.Iic ((2 : ℝ) ^ (-(n : ℤ))) := by
    ext x
    have := PadicInt.norm_le_pow_iff_mem_span_pow (p := 2) (x.1 * (z : ℤ_[2]) + x.2) n
    simp only [Set.mem_ofPred_eq, Set.mem_preimage, Set.mem_Iic]
    rw [show ((2 : ℕ) : ℝ) = 2 by norm_num, Ideal.mem_span_singleton] at this
    simpa using this.symm
  rw [this]
  exact isClosed_Iic.preimage (by fun_prop)

/-- The evaluation lattice `{(A, B) : 2^n ∣ A z + B}` as a `ℤ`-submodule. -/
def latticeSub (z : ℤ) (n : ℕ) : Submodule ℤ (ℤ_[2] × ℤ_[2]) where
  carrier := {x | (2 : ℤ_[2]) ^ n ∣ x.1 * (z : ℤ_[2]) + x.2}
  add_mem' := by
    intro x y hx hy
    have := dvd_add hx hy
    simp only [Set.mem_ofPred_eq, Prod.fst_add, Prod.snd_add] at this ⊢
    convert this using 1
    ring
  zero_mem' := by simp
  smul_mem' := by
    intro c x hx
    have := hx.mul_left (c : ℤ_[2])
    simp only [Set.mem_ofPred_eq, Prod.smul_fst, Prod.smul_snd]
    simp only [zsmul_eq_mul] at this ⊢
    convert this using 1
    ring

theorem lattice_eq {A₁ B₁ A₂ B₂ z : ℤ} {n : ℕ} (hA1 : Odd A₁)
    (hd1 : (2 : ℤ) ^ (n + 1) ∣ A₁ * z + B₁) {v₂ : ℤ} (hv₂ : Odd v₂)
    (h2 : A₂ * z + B₂ = 2 ^ n * v₂) :
    closure (Submodule.span ℤ {((A₁ : ℤ_[2]), (B₁ : ℤ_[2])), ((A₂ : ℤ_[2]), (B₂ : ℤ_[2]))} :
        Set (ℤ_[2] × ℤ_[2])) =
      {x : ℤ_[2] × ℤ_[2] | (2 : ℤ_[2]) ^ n ∣ x.1 * (z : ℤ_[2]) + x.2} := by
  obtain ⟨v₁, hv₁⟩ := hd1
  apply Set.Subset.antisymm
  · refine closure_minimal ?_ (isClosed_lattice z n)
    have : Submodule.span ℤ {((A₁ : ℤ_[2]), (B₁ : ℤ_[2])), ((A₂ : ℤ_[2]), (B₂ : ℤ_[2]))} ≤
        latticeSub z n := by
      rw [Submodule.span_le]
      intro y hy
      rcases hy with rfl | rfl
      · show (2 : ℤ_[2]) ^ n ∣ (A₁ : ℤ_[2]) * (z : ℤ_[2]) + (B₁ : ℤ_[2])
        have : (A₁ : ℤ_[2]) * (z : ℤ_[2]) + (B₁ : ℤ_[2]) = 2 ^ n * (2 * v₁) := by
          have := congrArg (Int.cast : ℤ → ℤ_[2]) hv₁
          push_cast at this
          rw [this]; ring
        rw [this]; exact dvd_mul_right _ _
      · show (2 : ℤ_[2]) ^ n ∣ (A₂ : ℤ_[2]) * (z : ℤ_[2]) + (B₂ : ℤ_[2])
        have : (A₂ : ℤ_[2]) * (z : ℤ_[2]) + (B₂ : ℤ_[2]) = 2 ^ n * v₂ := by
          have := congrArg (Int.cast : ℤ → ℤ_[2]) h2
          push_cast at this
          exact this
        rw [this]; exact dvd_mul_right _ _
    exact this
  · intro x hx
    obtain ⟨w, hw⟩ : (2 : ℤ_[2]) ^ n ∣ x.1 * (z : ℤ_[2]) + x.2 := hx
    obtain ⟨vi, hvi⟩ := (by simpa using isUnit_odd_sub hv₂ 0 : IsUnit (v₂ : ℤ_[2])).exists_right_inv
    obtain ⟨ki, hki⟩ := (isUnit_odd_sub hA1 ((v₁ : ℤ_[2]) * vi * (A₂ : ℤ_[2]))).exists_right_inv
    have hV1 : (A₁ : ℤ_[2]) * z + B₁ = 2 ^ (n + 1) * v₁ := by
      have := congrArg (Int.cast : ℤ → ℤ_[2]) hv₁
      push_cast at this
      exact this
    have hV2 : (A₂ : ℤ_[2]) * z + B₂ = 2 ^ n * v₂ := by
      have := congrArg (Int.cast : ℤ → ℤ_[2]) h2
      push_cast at this
      exact this
    set u : ℤ_[2] := ki * (x.1 - vi * A₂ * w) with hu
    set v : ℤ_[2] := vi * (w - 2 * v₁ * u) with hv
    have E1 : u * A₁ + v * A₂ = x.1 := by
      have h1 : u * ((A₁ : ℤ_[2]) - 2 * (v₁ * vi * A₂)) = x.1 - vi * A₂ * w := by
        rw [hu]
        linear_combination (x.1 - vi * A₂ * w) * hki
      rw [hv]
      linear_combination h1
    have E2 : 2 * v₁ * u + v₂ * v = w := by
      rw [hv]
      linear_combination (w - 2 * v₁ * u) * hvi
    have E3 : u * B₁ + v * B₂ = x.2 := by
      have h3 : (u * A₁ + v * A₂) * z + (u * B₁ + v * B₂) = 2 ^ n * (2 * v₁ * u + v₂ * v) := by
        linear_combination u * hV1 + v * hV2
      rw [E1, E2] at h3
      linear_combination h3 - hw
    have hψ : Continuous fun p : ℤ_[2] × ℤ_[2] =>
        (p.1 * (A₁ : ℤ_[2]) + p.2 * (A₂ : ℤ_[2]), p.1 * (B₁ : ℤ_[2]) + p.2 * (B₂ : ℤ_[2])) := by
      fun_prop
    have hD : DenseRange (Prod.map (Int.cast : ℤ → ℤ_[2]) (Int.cast : ℤ → ℤ_[2])) :=
      PadicInt.denseRange_intCast.prodMap PadicInt.denseRange_intCast
    have hxu : x = (u * A₁ + v * A₂, u * B₁ + v * B₂) := by
      ext
      · exact E1.symm
      · exact E3.symm
    have h1 : (u * A₁ + v * A₂, u * B₁ + v * B₂) ∈
        (fun p : ℤ_[2] × ℤ_[2] =>
          (p.1 * (A₁ : ℤ_[2]) + p.2 * (A₂ : ℤ_[2]), p.1 * (B₁ : ℤ_[2]) + p.2 * (B₂ : ℤ_[2]))) ''
          closure (Set.range (Prod.map (Int.cast : ℤ → ℤ_[2]) (Int.cast : ℤ → ℤ_[2]))) :=
      ⟨(u, v), by rw [hD.closure_range]; trivial, rfl⟩
    have h2' := image_closure_subset_closure_image hψ h1
    rw [hxu]
    refine closure_mono ?_ h2'
    rintro y ⟨_, ⟨⟨m, k⟩, rfl⟩, rfl⟩
    have : ((m : ℤ_[2]) * A₁ + (k : ℤ_[2]) * A₂, (m : ℤ_[2]) * B₁ + (k : ℤ_[2]) * B₂) =
        m • ((A₁ : ℤ_[2]), (B₁ : ℤ_[2])) + k • ((A₂ : ℤ_[2]), (B₂ : ℤ_[2])) := by
      ext <;> simp [zsmul_eq_mul]
    show ((m : ℤ_[2]) * A₁ + (k : ℤ_[2]) * A₂, (m : ℤ_[2]) * B₁ + (k : ℤ_[2]) * B₂) ∈ _
    rw [this]
    exact Submodule.add_mem _ (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
      (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))

theorem direction_lemma {A₁ B₁ A₂ B₂ : ℤ} (hD : A₁ * B₂ - A₂ * B₁ ≠ 0) (w₁ w₂ : ℤ)
    (hw : Int.gcd w₁ w₂ = 1) :
    ∃ u v : ℤ, (u * A₁ + v * A₂, u * B₁ + v * B₂) ≠ (0, 0) ∧
      (((u * A₁ + v * A₂) / (Int.gcd (u * A₁ + v * A₂) (u * B₁ + v * B₂) : ℤ),
          (u * B₁ + v * B₂) / (Int.gcd (u * A₁ + v * A₂) (u * B₁ + v * B₂) : ℤ)) = (w₁, w₂) ∨
        ((u * A₁ + v * A₂) / (Int.gcd (u * A₁ + v * A₂) (u * B₁ + v * B₂) : ℤ),
          (u * B₁ + v * B₂) / (Int.gcd (u * A₁ + v * A₂) (u * B₁ + v * B₂) : ℤ)) =
            (-w₁, -w₂)) := by
  set D := A₁ * B₂ - A₂ * B₁ with hDdef
  refine ⟨B₂ * w₁ - A₂ * w₂, -B₁ * w₁ + A₁ * w₂, ?_⟩
  have e1 : (B₂ * w₁ - A₂ * w₂) * A₁ + (-B₁ * w₁ + A₁ * w₂) * A₂ = D * w₁ := by
    rw [hDdef]; ring
  have e2 : (B₂ * w₁ - A₂ * w₂) * B₁ + (-B₁ * w₁ + A₁ * w₂) * B₂ = D * w₂ := by
    rw [hDdef]; ring
  rw [e1, e2]
  have hg : Int.gcd (D * w₁) (D * w₂) = D.natAbs := by
    rw [Int.gcd_mul_left, hw, mul_one]
  have hn : ((D.natAbs : ℕ) : ℤ) ≠ 0 := by exact_mod_cast Int.natAbs_ne_zero.mpr hD
  rw [hg]
  refine ⟨fun h => ?_, ?_⟩
  · have h1 := (Prod.mk.inj h).1
    have h2 := (Prod.mk.inj h).2
    rcases mul_eq_zero.mp h1 with h1 | h1
    · exact hD h1
    rcases mul_eq_zero.mp h2 with h2 | h2
    · exact hD h2
    subst h1; subst h2
    simp at hw
  · have hcases := Int.natAbs_eq D
    generalize D.natAbs = n at hn hcases ⊢
    rcases hcases with h | h
    · left
      ext
      · simp only
        rw [h, Int.mul_ediv_cancel_left _ hn]
      · simp only
        rw [h, Int.mul_ediv_cancel_left _ hn]
    · right
      ext
      · simp only
        rw [h, show -(n : ℤ) * w₁ = (n : ℤ) * -w₁ by ring, Int.mul_ediv_cancel_left _ hn]
      · simp only
        rw [h, show -(n : ℤ) * w₂ = (n : ℤ) * -w₂ by ring, Int.mul_ediv_cancel_left _ hn]

theorem exists_odd_part {X : ℤ} (hX0 : X ≠ 0) :
    ∃ x : ℤ, Odd x ∧ X = 2 ^ padicValInt 2 X * x := by
  obtain ⟨x, hx⟩ : (2 : ℤ) ^ padicValInt 2 X ∣ X := two_pow_dvd_of_le le_rfl
  have hx0 : x ≠ 0 := by rintro rfl; simp at hx; exact hX0 hx
  refine ⟨x, ?_, hx⟩
  have := congrArg (padicValInt 2) hx
  rw [v2_mul (by positivity) hx0, v2_two_pow] at this
  exact odd_of_v2_eq_zero hx0 (by omega)

theorem claim : statement := by
  intro z₀ d a b c r s hb
  obtain ⟨h0, h1⟩ := rows_zero_one hb
  refine ⟨⟨?_, h1⟩, fun j _ hjr => rows_plateau hb hjr, second_row hb, ?_⟩
  · obtain ⟨-, ⟨l, hlo, hl0, hl⟩, -⟩ := bank_fork hb
    refine ⟨l, hlo, hl0, hl, h0, ?_⟩
    rw [shifted_zero_init hb, hl]
    ext <;> simp [smul_eq_mul]
  · obtain ⟨A₁, B₁, A₂, B₂, hF1, hF2, hA1, hA2, hne1, hv1, hne2, hv2⟩ := row_data hb
    have hV2 : (2 : ℤ) ^ (c + 1 + d + s - 1 + 1) ∣ A₁ * z₀ + B₁ := by
      have : c + 1 + d + s - 1 + 1 = c + 1 + d + s := by omega
      rw [this]; exact two_pow_dvd_of_le hv1.ge
    -- the determinant
    have hdet : A₁ * B₂ - A₂ * B₁ = A₁ * (A₂ * z₀ + B₂) + (-(A₂ * (A₁ * z₀ + B₁))) := by ring
    have hX0 : A₁ * (A₂ * z₀ + B₂) ≠ 0 := mul_ne_zero (by rintro rfl; simp at hA1) hne2
    have hXv : padicValInt 2 (A₁ * (A₂ * z₀ + B₂)) = c + 1 + d + s - 1 := by
      rw [v2_mul (by rintro rfl; simp at hA1) hne2, v2_odd hA1, hv2]; omega
    have hY : (2 : ℤ) ^ (c + 1 + d + s - 1 + 1) ∣ -(A₂ * (A₁ * z₀ + B₁)) := by
      rw [dvd_neg]; exact hV2.mul_left _
    obtain ⟨hDne, hDv⟩ := v2_add_of_dvd hX0 hXv hY
    rw [← hdet] at hDne hDv
    refine ⟨A₁, B₁, A₂, B₂, hF1, hF2, ?_, ?_, hDv, ?_, ?_⟩
    · intro h
      have := (Prod.mk.inj h).1
      rw [this] at hA2
      simp at hA2
    · rw [prim_v2 hA2 hne2, hv2]
    · obtain ⟨x, hxo, hx⟩ := exists_odd_part hne2
      rw [hv2] at hx
      exact lattice_eq hA1 hV2 hxo hx
    · exact fun w₁ w₂ hw => direction_lemma hDne w₁ w₂ hw

end Collatz.L4316
