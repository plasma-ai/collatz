/-
Collatz/G0Cycles/L2057_ConstantHeightDigitalClock/Proof.lean -- proof of claim L2057.

Wiki claim: wiki/theory/g0_cycles/L2057_constant_height_digital_clock (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Block equations: the antipodal pair `P`, `Q` of L2051 obeys the two block
  equations of L2051 (`block_eqs_r`), which give the exact `U` and `S`
  recurrences (`block_U`, `block_S`); the numerator bound
  `0 < R < 2^(A-H-n) 3^n` bounds each prefix sum by the block total
  (`prefix_le`) and sums the geometric series (`geom3`, `bR_bounds`).
* One-letter maps of `W`: direct substitution gives the affine maps
  (`step_W`), which compose along segments (`seg_W`) with the sign of the
  slope fixed by the parity of the number of reversals (`segLam_sign`).
* Digital clock: both `X + 1` and `Y + 1` are twice a 2-adic integer at the
  edge, the first with odd numerator, so `W = 2 * (odd / odd)`
  (`succ_form`, `fin_W`, `clock_zero`); `m` normal ones scale `W` by
  `(3/2)^m` (`clock_pow`), so `v2(W) = m + 1` (`clock_val`), and an
  integral source gives `|W| >= 2^(m+1)` (`clock_int`).
* Bounds `t + k H <= a < 2 t`: windows of normalized letters (`window_ge`);
  the product of the orbit equations and its strict inequality
  (`lt_two_t`).
* Anchors: one reversal per anchor segment gives `lambda < 0`
  (`cnt_anchor`); `W` is never zero, an odd cyclic list of nonzero values
  has an equal-sign edge (`equal_sign_edge`), and the sign and size of its
  endpoint follow from `W_next = mu + lambda W` (`edge_alg`, `anchors`).
-/
import Collatz.G0Cycles.L2057_ConstantHeightDigitalClock.Statement
import Collatz.G0Cycles.L2051_ConstantHeightIntegerDifferenceReturn.Proof

namespace Collatz.L2057

open Collatz.L2051

/-! ### The block equations -/

theorem geom3 (n : ℕ) : (∑ j ∈ Finset.range n, 3 ^ (n - 1 - j) * 2 ^ j) + 2 ^ n = 3 ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have h : ∑ j ∈ Finset.range n, 3 ^ (n + 1 - 1 - j) * 2 ^ j =
        3 * ∑ j ∈ Finset.range n, 3 ^ (n - 1 - j) * 2 ^ j := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j hj => ?_
      have := Finset.mem_range.mp hj
      rw [show n + 1 - 1 - j = (n - 1 - j) + 1 by omega, pow_succ]; ring
    rw [h, show n + 1 - 1 - n = 0 by omega, pow_succ 2 n, pow_succ 3 n]
    omega

section
variable {w : List ℕ} {t a H : ℕ} {r : ℕ → ℕ}

theorem r_succ_eq (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    r (m + 1) = r m + bn r m := by
  have := hr.1 (show m < m + 1 by omega)
  unfold bn; omega

/-- The partial sums of the block's letters stay `H + n - j` below its total. -/
theorem prefix_le (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) {j : ℕ}
    (hj : j < bn r m) :
    (∑ l ∈ Finset.range j, letter w (r m + 1 + l)) + H + bn r m ≤ bA w t a r m + j := by
  have hrs := r_succ_eq hr m
  have hS : ∑ l ∈ Finset.range j, letter w (r m + 1 + l) =
      ∑ l ∈ Finset.range j, alphaN w t a (r m + 1 + l) := by
    refine Finset.sum_congr rfl fun l hl => ?_
    have := Finset.mem_range.mp hl
    rw [alphaN_not_rev hp (enum_gap hr (i := m) (by omega) (by omega))]
  obtain ⟨q, hq⟩ : ∃ q, bn r m = j + (q + 1) := ⟨bn r m - j - 1, by omega⟩
  have hA : bA w t a r m = (∑ l ∈ Finset.range j, alphaN w t a (r m + 1 + l)) +
      ∑ l ∈ Finset.range (q + 1), alphaN w t a (r m + 1 + (j + l)) := by
    unfold bA
    rw [hq, Finset.sum_range_add]
  have hT : q + H + 1 ≤ ∑ l ∈ Finset.range (q + 1), alphaN w t a (r m + 1 + (j + l)) := by
    rw [Finset.sum_range_succ]
    have h1 : q ≤ ∑ l ∈ Finset.range q, alphaN w t a (r m + 1 + (j + l)) := by
      calc q = ∑ l ∈ Finset.range q, 1 := by simp
        _ ≤ _ := Finset.sum_le_sum fun l _ => alphaN_pos hp _
    have h2 : H + 1 ≤ alphaN w t a (r m + 1 + (j + q)) := by
      have := alphaN_rev hp (enum_rev hr (m + 1))
      rwa [hrs, show r m + bn r m = r m + 1 + (j + q) by omega] at this
    omega
  rw [hS, hA]
  omega

theorem bR_bounds (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    0 < bR w r m ∧ bR w r m * 2 ^ (H + bn r m) < 2 ^ (bA w t a r m) * 3 ^ (bn r m) := by
  obtain ⟨n', hn'⟩ : ∃ n', bn r m = n' + 1 := ⟨bn r m - 1, by have := bn_pos hr m; omega⟩
  refine ⟨by unfold bR; rw [hn']; exact rhoF_pos _ _ _, ?_⟩
  unfold bR rhoF
  rw [Finset.sum_mul]
  calc ∑ j ∈ Finset.range (bn r m), 3 ^ (bn r m - 1 - j) *
          2 ^ (∑ l ∈ Finset.range j, letter w (r m + 1 + l)) * 2 ^ (H + bn r m)
      ≤ ∑ j ∈ Finset.range (bn r m), 3 ^ (bn r m - 1 - j) * 2 ^ j * 2 ^ (bA w t a r m) := by
        refine Finset.sum_le_sum fun j hj => ?_
        have := prefix_le hp hr m (Finset.mem_range.mp hj)
        rw [mul_assoc, ← pow_add, mul_assoc, mul_comm (2 ^ j), ← pow_add]
        exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num) (by omega))
    _ = (∑ j ∈ Finset.range (bn r m), 3 ^ (bn r m - 1 - j) * 2 ^ j) * 2 ^ (bA w t a r m) :=
        (Finset.sum_mul ..).symm
    _ < 2 ^ (bA w t a r m) * 3 ^ (bn r m) := by
        have := geom3 (bn r m)
        have h2 : 0 < 2 ^ bn r m := by positivity
        have h3 : (∑ j ∈ Finset.range (bn r m), 3 ^ (bn r m - 1 - j) * 2 ^ j) < 3 ^ bn r m := by omega
        rw [mul_comm (2 ^ bA w t a r m)]
        exact Nat.mul_lt_mul_of_pos_right h3 (by positivity)

theorem bigU_eq (w : List ℕ) (t a H j : ℕ) :
    bigU w t a H j = P w t a H j - 2 ^ H * Q w t a H j := rfl

theorem bigS_eq (w : List ℕ) (t a H j : ℕ) :
    bigS w t a H j = P w t a H j + 2 ^ H * Q w t a H j := rfl

theorem block_U (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    bigU w t a H (r (m + 1) + 1) =
      (((2 : ℚ) ^ H - 1) * (blockNum w r m : ℚ) -
        (3 : ℚ) ^ blockLen r m * bigU w t a H (r m + 1)) / (2 : ℚ) ^ blockTotal w t a r m := by
  have h1 := B1 hp hr m
  have h2 := B2 hp hr m
  unfold Xs Ys at h1 h2
  rw [blockTotal_eq hp, zpow_natCast, pow_bA hp hr, blockNum_eq, blockLen_eq, bigU_eq, bigU_eq,
    eq_div_iff (mul_pos (by positivity) (Tn_pos w t a H r m)).ne']
  linear_combination (2 ^ H : ℚ) * h1 - h2

theorem block_S (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    bigS w t a H (r (m + 1) + 1) =
      ((3 : ℚ) ^ blockLen r m * bigS w t a H (r m + 1) +
        ((2 : ℚ) ^ H + 1) * (blockNum w r m : ℚ)) / (2 : ℚ) ^ blockTotal w t a r m := by
  have h1 := B1 hp hr m
  have h2 := B2 hp hr m
  unfold Xs Ys at h1 h2
  rw [blockTotal_eq hp, zpow_natCast, pow_bA hp hr, blockNum_eq, blockLen_eq, bigS_eq, bigS_eq,
    eq_div_iff (mul_pos (by positivity) (Tn_pos w t a H r m)).ne']
  linear_combination (2 ^ H : ℚ) * h1 + h2

theorem block_R (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) (m : ℕ) :
    0 < (blockNum w r m : ℚ) ∧
    (blockNum w r m : ℚ) <
      (2 : ℚ) ^ (blockTotal w t a r m - (H : ℤ) - (blockLen r m : ℤ)) * (3 : ℚ) ^ blockLen r m := by
  obtain ⟨h0, h1⟩ := bR_bounds hp hr m
  rw [blockNum_eq]
  refine ⟨by exact_mod_cast h0, ?_⟩
  rw [blockTotal_eq hp, blockLen_eq,
    show ((bA w t a r m : ℤ) - H - (bn r m : ℤ)) = (bA w t a r m : ℤ) - ((H + bn r m : ℕ) : ℤ) by
      push_cast; ring,
    zpow_sub₀ (by norm_num), zpow_natCast, zpow_natCast, div_mul_eq_mul_div,
    lt_div_iff₀ (by positivity)]
  exact_mod_cast h1

theorem blocks (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) : Blocks w t a H r := by
  intro i
  refine ⟨fun l h1 h2 => ⟨enum_gap hr h1 h2, normLetter_pos hp l⟩, enum_rev hr (i + 1), ?_,
    block_U hp hr i, block_S hp hr i, block_R hp hr i⟩
  have h1 := alphaN_rev hp (enum_rev hr (i + 1))
  have h2 := alphaN_cast hp (r (i + 1))
  omega

/-! ### The one-letter affine maps of `W` -/

theorem step_W (hp : Hyp w t a H) (j : ℕ) :
    bigW w t a H (j + 1) = stepMu w t a H j + stepLam w t a j * bigW w t a H j := by
  have hα : (2 : ℚ) ^ normLetter w t a j = 2 ^ alphaN w t a j := by
    rw [← alphaN_cast hp j, zpow_natCast]
  have h2 : (2 : ℚ) ^ alphaN w t a j ≠ 0 := by positivity
  unfold stepMu stepLam bigW
  rw [bigU_eq, bigU_eq]
  by_cases hr : IsReversal w t a j
  · obtain ⟨h1, h3⟩ := step_rev hp hr
    simp only [hr, ite_true, hα]
    field_simp
    linear_combination (-1 : ℚ) * h1 + h3
  · obtain ⟨h1, h3⟩ := step_normal hp hr
    simp only [hr, ite_false, hα]
    field_simp
    linear_combination (-1 : ℚ) * h1 + (2 ^ H : ℚ) * h3

theorem seg_W (hp : Hyp w t a H) (p n : ℕ) :
    bigW w t a H (p + n) = segMu w t a H p n + segLam w t a p n * bigW w t a H p := by
  induction n with
  | zero => simp [segMu, segLam]
  | succ n ih =>
    rw [← add_assoc, step_W hp, ih]
    simp only [segMu, segLam]
    ring

theorem stepLam_neg (j : ℕ) (h : IsReversal w t a j) : stepLam w t a j < 0 := by
  unfold stepLam
  simp only [h, ite_true]
  exact div_neg_of_neg_of_pos (by norm_num) (by positivity)

theorem stepLam_pos (j : ℕ) (h : ¬ IsReversal w t a j) : 0 < stepLam w t a j := by
  unfold stepLam
  simp only [h, ite_false]
  exact div_pos (by norm_num) (by positivity)

theorem segLam_sign (p n : ℕ) :
    (Odd (cnt w t a p n) → segLam w t a p n < 0) ∧
      (Even (cnt w t a p n) → 0 < segLam w t a p n) := by
  induction n with
  | zero => simp [segLam, cnt]
  | succ n ih =>
    rw [cnt_succ]
    simp only [segLam]
    by_cases hr : IsReversal w t a (p + n)
    · have hn := stepLam_neg (p + n) hr
      simp only [hr, ite_true]
      refine ⟨fun h => ?_, fun h => ?_⟩
      · have h' : Even (cnt w t a p n) := by
          rcases Nat.even_or_odd (cnt w t a p n) with h1 | h1
          · exact h1
          · exact absurd h (by rw [Nat.not_odd_iff_even]; exact h1.add_one)
        exact mul_neg_of_neg_of_pos hn (ih.2 h')
      · have h' : Odd (cnt w t a p n) := by
          rcases Nat.even_or_odd (cnt w t a p n) with h1 | h1
          · exact absurd h (by rw [Nat.not_even_iff_odd]; exact h1.add_one)
          · exact h1
        exact mul_pos_of_neg_of_neg hn (ih.1 h')
    · have hn := stepLam_pos (p + n) hr
      simp only [hr, ite_false, Nat.add_zero]
      exact ⟨fun h => mul_neg_of_pos_of_neg hn (ih.1 h), fun h => mul_pos hn (ih.2 h)⟩

theorem cnt_zero_gap (hr : IsReversalEnumeration w t a r) {i s n : ℕ} (h1 : r i < s)
    (h2 : s + n ≤ r (i + 1)) : cnt w t a s n = 0 := by
  unfold cnt
  refine Finset.sum_eq_zero fun l hl => ?_
  have := Finset.mem_range.mp hl
  simp [enum_gap hr (i := i) (m := s + l) (by omega) (by omega)]

theorem cnt_one (hr : IsReversalEnumeration w t a r) {b n : ℕ} (h1 : 1 ≤ n)
    (h2 : r b + n ≤ r (b + 1)) : cnt w t a (r b) n = 1 := by
  obtain ⟨n', rfl⟩ : ∃ n', n = 1 + n' := ⟨n - 1, by omega⟩
  rw [cnt_add, cnt_zero_gap hr (i := b) (s := r b + 1) (n := n') (by omega) (by omega)]
  unfold cnt
  simp only [Finset.sum_range_one, Nat.add_zero, enum_rev hr b, ite_true]

theorem cnt_anchor (hr : IsReversalEnumeration w t a r) {p : ℕ → ℕ}
    (hpr : ∀ i, r i < p i ∧ p i ≤ r (i + 1)) (i : ℕ) :
    cnt w t a (p i) (p (i + 1) - p i) = 1 := by
  obtain ⟨a1, a2⟩ := hpr i
  obtain ⟨b1, b2⟩ := hpr (i + 1)
  have hmono := hr.1 (show i + 1 < i + 1 + 1 by omega)
  rw [show p (i + 1) - p i = (r (i + 1) - p i) + (p (i + 1) - r (i + 1)) by omega, cnt_add,
    cnt_zero_gap hr (i := i) (s := p i) (n := r (i + 1) - p i) a1 (by omega),
    show p i + (r (i + 1) - p i) = r (i + 1) by omega, cnt_one hr (b := i + 1) (by omega) (by omega)]

/-! ### The digital clock: the valuation of `W` -/

/-- A rational with odd denominator. -/
def TI (q : ℚ) : Prop := ∃ z d : ℤ, Odd d ∧ q * d = z

/-- A rational with odd numerator and odd denominator. -/
def OO (q : ℚ) : Prop := ∃ z d : ℤ, Odd z ∧ Odd d ∧ q * d = z

theorem TI_mul_int {q : ℚ} (h : TI q) (n : ℤ) : TI ((n : ℚ) * q) := by
  obtain ⟨z, d, hd, h⟩ := h
  exact ⟨n * z, d, hd, by push_cast; rw [← h]; ring⟩

theorem TI_source (hp : Hyp w t a H) (i : ℕ) : TI (source w t a i) := by
  obtain ⟨z, hz⟩ := source_dd hp i
  exact ⟨z, (delta t a : ℤ), (Int.odd_coe_nat _).mpr (delta_odd hp), hz⟩

theorem TI_P (hp : Hyp w t a H) (i : ℕ) : TI (P w t a H i) := by
  unfold P; split_ifs
  · exact TI_source hp _
  · exact TI_source hp _

theorem TI_Q (hp : Hyp w t a H) (i : ℕ) : TI (Q w t a H i) := by
  unfold Q; split_ifs
  · exact TI_source hp _
  · exact TI_source hp _

theorem succ_form {X Z : ℚ} {k : ℕ} (hZ : TI Z) (h : 2 ^ (k + 1) * Z = 3 * X + 1) :
    ∃ q, TI q ∧ X + 1 = 2 * q ∧ (1 ≤ k → OO q) := by
  obtain ⟨z, d, hd, hz⟩ := hZ
  refine ⟨(2 ^ k * Z + 1) / 3, ⟨2 ^ k * z + d, 3 * d, Odd.mul (by decide) hd, ?_⟩, ?_, ?_⟩
  · push_cast
    rw [← hz]; ring
  · rw [pow_succ] at h
    linarith
  · intro hk
    refine ⟨2 ^ k * z + d, 3 * d, ?_, Odd.mul (by decide) hd, ?_⟩
    · exact (Even.mul_right (Int.even_pow.mpr ⟨even_two, by omega⟩) z).add_odd hd
    · push_cast
      rw [← hz]; ring

theorem OO_two_mul_sub {q o : ℚ} (hq : TI q) (ho : OO o) : OO (2 * q - o) := by
  obtain ⟨zq, dq, hdq, hq⟩ := hq
  obtain ⟨zo, dO, hzo, hdo, ho⟩ := ho
  refine ⟨2 * zq * dO - zo * dq, dq * dO, ?_, hdq.mul hdo, ?_⟩
  · exact (Even.mul_right (even_two_mul zq) dO).sub_odd (hzo.mul hdq)
  · push_cast
    rw [← hq, ← ho]; ring

theorem fin_W {P Q o1 q2 : ℚ} (hH : 1 ≤ H) (hP : P + 1 = 2 * o1) (hQ : Q + 1 = 2 * q2)
    (ho : OO o1) (hq : TI q2) :
    ∃ z d : ℤ, Odd z ∧ Odd d ∧
      (((2 : ℚ) ^ H - 1) - (P - 2 ^ H * Q)) * d = 2 * z := by
  obtain ⟨H', rfl⟩ : ∃ H', H = H' + 1 := ⟨H - 1, by omega⟩
  obtain ⟨z, d, hz, hd, e⟩ := OO_two_mul_sub (TI_mul_int hq (2 ^ H')) ho
  refine ⟨z, d, hz, hd, ?_⟩
  have : ((2 : ℚ) ^ (H' + 1) - 1) - (P - 2 ^ (H' + 1) * Q) =
      2 * (2 * (((2 ^ H' : ℤ) : ℚ) * q2) - o1) := by
    push_cast
    rw [pow_succ]
    linear_combination (-1 : ℚ) * hP + (2 ^ H' * 2 : ℚ) * hQ
  rw [this, mul_assoc, e]

theorem clock_zero (hp : Hyp w t a H) (j : ℕ)
    (h : IsReversal w t a j ∨ 2 ≤ normLetter w t a j) :
    ∃ z d : ℤ, Odd z ∧ Odd d ∧ bigW w t a H j * d = 2 * z := by
  have hH := hp.H1
  have hP' := TI_P hp (w := w) (t := t) (a := a) (H := H) (j + 1)
  have hQ' := TI_Q hp (w := w) (t := t) (a := a) (H := H) (j + 1)
  unfold bigW
  rw [bigU_eq]
  by_cases hr : IsReversal w t a j
  · obtain ⟨e1, e2⟩ := step_rev hp hr
    have hα := alphaN_rev hp hr
    obtain ⟨k, hk⟩ : ∃ k, alphaN w t a j = H + (k + 1) := ⟨alphaN w t a j - H - 1, by omega⟩
    obtain ⟨o1, -, hP, hoo⟩ := succ_form (k := alphaN w t a j + H - 1) hQ' (X := P w t a H j)
      (by
        rw [show alphaN w t a j + H - 1 + 1 = alphaN w t a j + H by omega, pow_add, mul_assoc]
        exact e2)
    obtain ⟨q2, hq2, hQ, -⟩ := succ_form (k := k) hP' (X := Q w t a H j)
      (by
        rw [hk, pow_add] at e1
        have h2 : (2 : ℚ) ^ H ≠ 0 := by positivity
        apply mul_left_cancel₀ h2
        linear_combination e1)
    exact fin_W hH hP hQ (hoo (by omega)) hq2
  · have h2 : 2 ≤ normLetter w t a j := h.resolve_left hr
    obtain ⟨e1, e2⟩ := step_normal hp hr
    have hα := alphaN_cast hp j
    obtain ⟨k, hk⟩ : ∃ k, alphaN w t a j = k + 1 := ⟨alphaN w t a j - 1, by omega⟩
    rw [hk] at e1 e2
    obtain ⟨o1, -, hP, hoo⟩ := succ_form (k := k) hP' (X := P w t a H j) e1
    obtain ⟨q2, hq2, hQ, -⟩ := succ_form (k := k) hQ' (X := Q w t a H j) e2
    exact fin_W hH hP hQ (hoo (by omega)) hq2

theorem clock_pow (hp : Hyp w t a H) (i m : ℕ)
    (h : ∀ l, l < m → ¬ IsReversal w t a (i + l) ∧ normLetter w t a (i + l) = 1) :
    2 ^ m * bigW w t a H (i + m) = 3 ^ m * bigW w t a H i := by
  induction m with
  | zero => simp
  | succ m ih =>
    have ih' := ih (fun l hl => h l (by omega))
    obtain ⟨hr, h1⟩ := h m (by omega)
    rw [← add_assoc, step_W hp]
    have hm : stepMu w t a H (i + m) = 0 := by unfold stepMu; simp [hr, h1]
    have hl : stepLam w t a (i + m) = 3 / 2 := by unfold stepLam; simp [hr, h1]
    rw [hm, hl, pow_succ, pow_succ]
    linear_combination 3 * ih'

theorem clock (hp : Hyp w t a H) (i m : ℕ)
    (h1 : ∀ l, l < m → ¬ IsReversal w t a (i + l) ∧ normLetter w t a (i + l) = 1)
    (h2 : IsReversal w t a (i + m) ∨ 2 ≤ normLetter w t a (i + m)) :
    ∃ z d : ℤ, Odd z ∧ Odd d ∧ bigW w t a H i * d = 2 ^ (m + 1) * z := by
  obtain ⟨z, d, hz, hd, e⟩ := clock_zero hp (i + m) h2
  refine ⟨z, 3 ^ m * d, hz, (Odd.pow (by decide)).mul hd, ?_⟩
  have := clock_pow hp i m h1
  push_cast
  rw [pow_succ]
  linear_combination (d : ℚ) * (-1 : ℚ) * this * 1 + (2 ^ m : ℚ) * e

theorem clock_val (hp : Hyp w t a H) (i m : ℕ)
    (h1 : ∀ l, l < m → ¬ IsReversal w t a (i + l) ∧ normLetter w t a (i + l) = 1)
    (h2 : IsReversal w t a (i + m) ∨ 2 ≤ normLetter w t a (i + m)) :
    bigW w t a H i ≠ 0 ∧ padicValRat 2 (bigW w t a H i) = (m : ℤ) + 1 := by
  obtain ⟨z, d, hz, hd, e⟩ := clock hp i m h1 h2
  have hz0 : (z : ℚ) ≠ 0 := by
    have : z ≠ 0 := by rintro rfl; exact absurd hz (by decide)
    exact_mod_cast this
  have hd0 : (d : ℚ) ≠ 0 := by
    have : d ≠ 0 := by rintro rfl; exact absurd hd (by decide)
    exact_mod_cast this
  have hW : bigW w t a H i = 2 ^ (m + 1) * z / d := by
    rw [eq_div_iff hd0]; exact e
  have h2m : (2 : ℚ) ^ (m + 1) ≠ 0 := by positivity
  have h22 : padicValRat 2 (2 : ℚ) = 1 := by
    exact_mod_cast padicValRat.self (p := 2) (by norm_num)
  refine ⟨by rw [hW]; exact div_ne_zero (mul_ne_zero h2m hz0) hd0, ?_⟩
  rw [hW, padicValRat.div (mul_ne_zero h2m hz0) hd0, padicValRat.mul h2m hz0,
    padicValRat.pow (2 : ℚ), h22, padicValRat.of_int,
    padicValRat.of_int,
    padicValInt.eq_zero_of_not_dvd (by
      intro h; have := (even_iff_two_dvd.mpr (by exact_mod_cast h) : Even z)
      exact (Int.not_even_iff_odd.mpr hz) this),
    padicValInt.eq_zero_of_not_dvd (by
      intro h; have := (even_iff_two_dvd.mpr (by exact_mod_cast h) : Even d)
      exact (Int.not_even_iff_odd.mpr hd) this)]
  simp

theorem clock_int (hp : Hyp w t a H) (i m : ℕ)
    (h1 : ∀ l, l < m → ¬ IsReversal w t a (i + l) ∧ normLetter w t a (i + l) = 1)
    (h2 : IsReversal w t a (i + m) ∨ 2 ≤ normLetter w t a (i + m))
    (hint : ∀ j, ∃ z : ℤ, source w t a j = z) :
    (2 : ℚ) ^ (m + 1) ≤ |bigW w t a H i| := by
  obtain ⟨z, d, hz, hd, e⟩ := clock hp i m h1 h2
  obtain ⟨hne, -⟩ := clock_val hp i m h1 h2
  have hPint : ∀ j, ∃ z : ℤ, P w t a H j = z := by
    intro j; unfold P; split_ifs
    · exact hint _
    · exact hint _
  have hQint : ∀ j, ∃ z : ℤ, Q w t a H j = z := by
    intro j; unfold Q; split_ifs
    · exact hint _
    · exact hint _
  obtain ⟨x, hx⟩ := hPint i
  obtain ⟨y, hy⟩ := hQint i
  have hWi : bigW w t a H i = (((2 : ℤ) ^ H - 1 - (x - 2 ^ H * y) : ℤ) : ℚ) := by
    unfold bigW; rw [bigU_eq, hx, hy]; push_cast; ring
  set Wz : ℤ := (2 : ℤ) ^ H - 1 - (x - 2 ^ H * y) with hWz
  rw [hWi] at e hne ⊢
  have e' : Wz * d = 2 ^ (m + 1) * z := by exact_mod_cast e
  have hdvd : (2 : ℤ) ^ (m + 1) ∣ Wz := by
    have : (2 : ℤ) ^ (m + 1) ∣ Wz * d := ⟨z, e'⟩
    exact (isCoprime_two_pow_odd hd (m + 1)).dvd_of_dvd_mul_right this
  have hW0 : Wz ≠ 0 := by exact_mod_cast hne
  have := Int.le_of_dvd (abs_pos.mpr hW0) ((dvd_abs _ _).mpr hdvd)
  rw [← Int.cast_abs]
  exact_mod_cast this

/-! ### The bounds `t + k H <= a < 2 t` -/

theorem window_ge (hp : Hyp w t a H) : t + numReversals w t a * H ≤ a := by
  have h := sum_alphaN_window hp 0
  rw [← cnt_t hp 0]
  unfold cnt
  have e : t + (∑ l ∈ Finset.range t, if IsReversal w t a (0 + l) then 1 else 0) * H =
      ∑ l ∈ Finset.range t, (1 + if IsReversal w t a (0 + l) then H else 0) := by
    rw [Finset.sum_add_distrib, Finset.sum_mul]
    simp only [Finset.sum_const, Finset.card_range, smul_eq_mul, mul_one]
    congr 1
    refine Finset.sum_congr rfl fun l _ => ?_
    split_ifs <;> simp
  rw [e]
  refine le_trans (Finset.sum_le_sum fun l _ => ?_) h.le
  split_ifs with hr
  · have := alphaN_rev hp hr
    omega
  · have := alphaN_pos hp (0 + l)
    omega

theorem lt_two_t (hp : Hyp w t a H) (hint : ∀ j, ∃ z : ℤ, source w t a j = z) : a < 2 * t := by
  have ht := hp.t_pos
  have hH := hp.H1
  have hpos := source_pos hp (w := w) (t := t) (a := a) (H := H)
  -- some source value exceeds one
  have hex : ∃ i ∈ Finset.range (2 * t), (3 : ℚ) * source w t a i + 1 < 4 * source w t a i := by
    by_contra hcon
    push Not at hcon
    have hone : ∀ i, source w t a i = 1 := by
      intro i
      obtain ⟨z, hz⟩ := hint i
      have h1 := hpos i
      rw [hz] at h1 ⊢
      have h2 : (0 : ℤ) < z := by exact_mod_cast h1
      have h3 := hcon (i % (2 * t)) (Finset.mem_range.mpr (Nat.mod_lt _ (by omega)))
      have h4 : source w t a (i % (2 * t)) = source w t a i := by
        conv_rhs => rw [← Nat.mod_add_div i (2 * t)]
        clear h3
        induction (i / (2 * t)) with
        | zero => simp
        | succ q ih => rw [Nat.mul_succ, ← add_assoc, source_periodic hp, ih]
      rw [h4, hz] at h3
      have h6 : (z : ℚ) ≥ 1 := by exact_mod_cast h2
      have h7 : (z : ℚ) ≤ 1 := by linarith
      have : (z : ℚ) = 1 := le_antisymm h7 h6
      exact this
    have hlet : ∀ i, letter w i = 2 := by
      intro i
      have := source_step hp i
      rw [hone i, hone (i + 1)] at this
      have h4 : (2 : ℚ) ^ letter w i = 2 ^ 2 := by linarith
      have : letter w i = 2 := by
        have h5 : (2 : ℕ) ^ letter w i = 2 ^ 2 := by exact_mod_cast h4
        exact Nat.pow_right_injective (le_refl 2) h5
      exact this
    have hs := sum_window_letter hp 0
    simp only [zero_add, hlet] at hs
    simp at hs
    have h0 : height w t a 0 = 0 := by
      unfold height
      simp only [zero_add, hlet]
      simp
      omega
    have := hp.hH 0
    rw [h0] at this
    simp at this
    omega
  obtain ⟨i0, hi0, hlt⟩ := hex
  have hprod : (2 : ℚ) ^ (2 * a) * ∏ i ∈ Finset.range (2 * t), source w t a i =
      ∏ i ∈ Finset.range (2 * t), (3 * source w t a i + 1) := by
    have h1 : ∏ i ∈ Finset.range (2 * t), ((2 : ℚ) ^ letter w i * source w t a (i + 1)) =
        ∏ i ∈ Finset.range (2 * t), (3 * source w t a i + 1) :=
      Finset.prod_congr rfl fun i _ => source_step hp i
    rw [Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum] at h1
    have h2 : ∑ i ∈ Finset.range (2 * t), letter w i = 2 * a := by
      simpa using sum_window_letter hp 0
    have h3 : ∏ i ∈ Finset.range (2 * t), source w t a (i + 1) =
        ∏ i ∈ Finset.range (2 * t), source w t a i := by
      have e1 := Finset.prod_range_succ (fun i => source w t a i) (2 * t)
      have e2 := Finset.prod_range_succ' (fun i => source w t a i) (2 * t)
      have e3 : source w t a (2 * t) = source w t a 0 := by
        simpa using source_periodic hp 0
      rw [e1, e3] at e2
      exact mul_right_cancel₀ (hpos 0).ne' (e2.symm)
    rw [h2, h3] at h1
    exact h1
  have hP : 0 < ∏ i ∈ Finset.range (2 * t), source w t a i :=
    Finset.prod_pos fun i _ => hpos i
  have hlt2 : ∏ i ∈ Finset.range (2 * t), (3 * source w t a i + 1) <
      ∏ i ∈ Finset.range (2 * t), (4 * source w t a i) := by
    refine Finset.prod_lt_prod₀ (fun i _ => by have := hpos i; positivity)
      (fun i _ => ?_) ⟨i0, hi0, hlt⟩
    have : (1 : ℚ) ≤ source w t a i := by
      obtain ⟨z, hz⟩ := hint i
      have h1 := hpos i
      rw [hz] at h1 ⊢
      have h2 : (0 : ℤ) < z := by exact_mod_cast h1
      have : (1 : ℤ) ≤ z := h2
      exact_mod_cast this
    linarith
  rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_range, ← hprod] at hlt2
  have h4 : (2 : ℚ) ^ (2 * a) < 2 ^ (4 * t) := by
    have : (4 : ℚ) ^ (2 * t) = 2 ^ (4 * t) := by
      rw [show (4 : ℚ) = 2 ^ 2 by norm_num, ← pow_mul]; ring_nf
    rw [this] at hlt2
    exact lt_of_mul_lt_mul_right hlt2 hP.le
  have := (pow_lt_pow_iff_right₀ (by norm_num : (1 : ℚ) < 2)).mp h4
  omega

/-! ### The anchors: signs and the equal-sign edge -/

theorem bigW_add_t (hp : Hyp w t a H) (j : ℕ) : bigW w t a H (j + t) = bigW w t a H j := by
  unfold bigW
  rw [bigU_eq, bigU_eq, P_add_t hp, Q_add_t hp]

theorem clock_exists (hp : Hyp w t a H) (i : ℕ) :
    ∃ m, (∀ l, l < m → ¬ IsReversal w t a (i + l) ∧ normLetter w t a (i + l) = 1) ∧
      (IsReversal w t a (i + m) ∨ 2 ≤ normLetter w t a (i + m)) := by
  classical
  have hk := numReversals_odd hp
  have ht := hp.t_pos
  obtain ⟨j0, hj0⟩ : ∃ j0, IsReversal w t a j0 := by
    have : 0 < numReversals w t a := hk.pos
    unfold numReversals at this
    obtain ⟨j, hj⟩ := Finset.card_pos.mp this
    exact ⟨j, (Finset.mem_filter.mp hj).2⟩
  have hrev : ∀ c, IsReversal w t a (j0 + 2 * t * c) := by
    intro c
    induction c with
    | zero => simpa using hj0
    | succ c ih => rw [Nat.mul_succ, ← add_assoc]; exact (rev_add_len hp _).mpr ih
  have hi : i ≤ j0 + 2 * t * i := by
    have : i ≤ 2 * t * i := Nat.le_mul_of_pos_left i (by omega)
    omega
  have hex : ∃ m, IsReversal w t a (i + m) ∨ 2 ≤ normLetter w t a (i + m) :=
    ⟨j0 + 2 * t * i - i, Or.inl (by
      rw [show i + (j0 + 2 * t * i - i) = j0 + 2 * t * i by omega]; exact hrev i)⟩
  refine ⟨Nat.find hex, fun l hl => ?_, Nat.find_spec hex⟩
  have h : ¬ (IsReversal w t a (i + l) ∨ 2 ≤ normLetter w t a (i + l)) := Nat.find_min hex hl
  rw [not_or] at h
  have := normLetter_pos hp (i + l)
  exact ⟨h.1, by omega⟩

theorem bigW_ne (hp : Hyp w t a H) (i : ℕ) : bigW w t a H i ≠ 0 := by
  obtain ⟨m, h1, h2⟩ := clock_exists hp i
  exact (clock_val hp i m h1 h2).1

theorem prod_sign (f : ℕ → ℚ) (hf : ∀ i, f i < 0) (n : ℕ) :
    (Even n → 0 < ∏ i ∈ Finset.range n, f i) ∧ (Odd n → ∏ i ∈ Finset.range n, f i < 0) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.prod_range_succ]
    refine ⟨fun h => ?_, fun h => ?_⟩
    · have h' : Odd n := by
        rcases Nat.even_or_odd n with h1 | h1
        · exact absurd h (by rw [Nat.not_even_iff_odd]; exact h1.add_one)
        · exact h1
      exact mul_pos_of_neg_of_neg (ih.2 h') (hf n)
    · have h' : Even n := by
        rcases Nat.even_or_odd n with h1 | h1
        · exact h1
        · exact absurd h (by rw [Nat.not_odd_iff_even]; exact h1.add_one)
      exact mul_neg_of_pos_of_neg (ih.1 h') (hf n)

theorem equal_sign_edge (W : ℕ → ℚ) (k : ℕ) (hk : Odd k) (hne : ∀ i, W i ≠ 0)
    (hper : W k = W 0) : ∃ i, i < k ∧ 0 < W i * W (i + 1) := by
  by_contra hcon
  push Not at hcon
  have hneg : ∀ i, i < k → W i * W (i + 1) < 0 := fun i hi =>
    lt_of_le_of_ne (hcon i hi) (mul_ne_zero (hne i) (hne (i + 1)))
  have h1 : ∏ i ∈ Finset.range k, (W i * W (i + 1)) < 0 := by
    have := (prod_sign (fun i => W (i % k) * W (i % k + 1)) (fun i => ?_) k).2 hk
    · refine lt_of_eq_of_lt (Finset.prod_congr rfl fun i hi => ?_) this
      have := Finset.mem_range.mp hi
      simp [Nat.mod_eq_of_lt this]
    · exact hneg _ (Nat.mod_lt _ (by have := hk.pos; omega))
  have h2 : ∏ i ∈ Finset.range k, W (i + 1) = ∏ i ∈ Finset.range k, W i := by
    have e1 := Finset.prod_range_succ (fun i => W i) k
    have e2 := Finset.prod_range_succ' (fun i => W i) k
    rw [e1, hper] at e2
    exact mul_right_cancel₀ (hne 0) e2.symm
  rw [Finset.prod_mul_distrib, h2, ← sq] at h1
  have hP : ∏ i ∈ Finset.range k, W i ≠ 0 := Finset.prod_ne_zero_iff.mpr fun i _ => hne i
  have : 0 < (∏ i ∈ Finset.range k, W i) ^ 2 := by positivity
  linarith

theorem edge_alg {x y μ l : ℚ} (hl : l < 0) (hy : y = μ + l * x) (hxy : 0 < x * y) :
    0 < y * μ ∧ |y| < |μ| := by
  rcases lt_trichotomy x 0 with hx | hx | hx
  · have hy0 : y < 0 := by nlinarith
    have hlx : 0 < l * x := mul_pos_of_neg_of_neg hl hx
    have hμ : μ < y := by linarith
    refine ⟨mul_pos_of_neg_of_neg hy0 (by linarith), ?_⟩
    rw [abs_of_neg hy0, abs_of_neg (by linarith)]
    linarith
  · rw [hx] at hxy; simp at hxy
  · have hy0 : 0 < y := by nlinarith
    have hlx : l * x < 0 := mul_neg_of_neg_of_pos hl hx
    have hμ : y < μ := by linarith
    refine ⟨mul_pos hy0 (by linarith), ?_⟩
    rw [abs_of_pos hy0, abs_of_pos (by linarith)]
    exact hμ

theorem anchors (hp : Hyp w t a H) (hr : IsReversalEnumeration w t a r) {p : ℕ → ℕ}
    (hpr : ∀ i, r i < p i ∧ p i ≤ r (i + 1))
    (hper : ∀ i, p (i + numReversals w t a) = p i + t) : Anchors w t a H p := by
  have hseg : ∀ i, segLam w t a (p i) (p (i + 1) - p i) < 0 ∧
      bigW w t a H (p (i + 1)) =
        segMu w t a H (p i) (p (i + 1) - p i) +
          segLam w t a (p i) (p (i + 1) - p i) * bigW w t a H (p i) := by
    intro i
    have hle : p i ≤ p (i + 1) := by
      have := (hpr i).2
      have := (hpr (i + 1)).1
      have := hr.1 (show i + 1 < i + 1 + 1 by omega)
      have := hr.1.monotone (show i + 1 ≤ i + 1 by omega)
      omega
    refine ⟨(segLam_sign (p i) (p (i + 1) - p i)).1 (by rw [cnt_anchor hr hpr i]; exact odd_one), ?_⟩
    have := seg_W hp (p i) (p (i + 1) - p i)
    rwa [show p i + (p (i + 1) - p i) = p (i + 1) by omega] at this
  refine ⟨hseg, ?_, ?_, ?_⟩
  · refine equal_sign_edge (fun i => bigW w t a H (p i)) _ (numReversals_odd hp)
      (fun i => bigW_ne hp _) ?_
    show bigW w t a H (p (numReversals w t a)) = bigW w t a H (p 0)
    rw [← Nat.zero_add (numReversals w t a), hper]
    exact bigW_add_t hp _
  · intro i hi
    exact edge_alg (hseg i).1 (hseg i).2 hi
  · intro hμ i hi
    have h := (edge_alg (hseg i).1 (hseg i).2 hi).1
    have h1 : 0 < bigW w t a H (p (i + 1)) := by
      by_contra hc
      push Not at hc
      nlinarith [hμ i]
    refine ⟨?_, h1⟩
    by_contra hc
    push Not at hc
    nlinarith

theorem claim : statement := by
  intro w t a H hlen hsum hpos hlt hH hh
  have hp : Hyp w t a H := ⟨hlen, hsum, hpos, hlt, hH, hh⟩
  refine ⟨numReversals_odd hp, fun r hr => blocks hp hr, fun i m h1 h2 => ?_,
    fun hint => ⟨window_ge hp, lt_two_t hp hint⟩, fun r p hr hpr hper => anchors hp hr hpr hper⟩
  obtain ⟨hne, hv⟩ := clock_val hp i m h1 h2
  exact ⟨hne, hv, clock_int hp i m h1 h2⟩

end

end Collatz.L2057
