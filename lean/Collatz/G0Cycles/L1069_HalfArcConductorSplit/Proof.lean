/-
Collatz/G0Cycles/L1069_HalfArcConductorSplit/Proof.lean -- proof of
claim L1069.

Wiki claim: wiki/theory/g0_cycles/L1069_half_arc_conductor_split (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Words: the prefix-sum `rho` satisfies the front recursion and the
  concatenation law `rho(uv) = 3^|v| rho(u) + 2^(E(u)) rho(v)`
  (`rho_cons`, `rho_append`), and `T^u x = (3^|u| x + rho(u)) / 2^(E(u))`
  (`wordMap_eq`); cyclic segments split, shift and wrap with period
  `2t` (`seg_succ`, `seg_succ'`, `seg_add`, `sum_seg_length`).
* Conductors: `D` and `M` are prime to 2 and 3, hence coprime to each
  other (`isCoprime_cycD_cycM`), and `D, Delta` are nonzero.
* Cycle step: `2^(e_k) rho_(k+1) = 3 rho_k + Delta` (`Hyp.rho_step`),
  so `x_(k+1) = (3 x_k + 1) / 2^(e_k)` and `x_(k+2t) = x_k`.
* Exponents: `h_(k+t) = -h_k` and `h_(k+1) = h_k + e_(k+t) - e_k`
  give the two recurrences and the twisted boundaries by substitution
  (`diffR_step`, `sumS_step`, `diffR_add`, `sumS_add`); the inverse
  coordinates are addition and subtraction.
* Half split: `rho_k = 3^t p_k + 2^(S_k) q_k` and
  `rho_(k+t) = 3^t q_k + 2^(S_(k+t)) p_k` give
  `R_k = (2^(h_k) q_k - p_k) / M` and `s_k = (p_k + 2^(h_k) q_k) / D`
  at every phase (`diffR_eq`, `sumS_eq`), the cut formulas at `k = 0`.
* Integrality: divisibility of `rho_0` by a divisor of `Delta` prime to
  2 passes to every rotation (`dvd_rhoK`); at the cut,
  `rho_0 = 3^t (p -+ 2^(h_0) q) + 2^(h_0) q (M or D)` and the coprime
  split give the CRT equivalence (`cut_integral_iff`). At every phase
  `2^max(0,-h_k) R_k = (2^(h_k^+) q_k - 2^(h_k^-) p_k) / M`, whose
  numerator is congruent to `rho_k` up to the units `2`, `3` modulo
  `M` (`normR_iff`); with `dvd_rhoK` this is the `M`-part equivalence.
* Affine return: the chain `T^(seg k l) x_k = x_(k+l)`
  (`wordMap_seg`) gives `T^Q(x_t) = x_0 = 2^(h_0) x_t + R_0`, and
  `wordMap_eq` rearranges it to `D y = q - 2^(a-h_0) R_0`
  (`cut_return`, `cut_y`).
-/
import Collatz.G0Cycles.L1069_HalfArcConductorSplit.Statement

namespace Collatz.L1069

/-! Words: `rho`, `T^u` and cyclic segments -/

theorem rho_nil : rho [] = 0 := by
  simp [rho]

theorem rho_cons (e : ℕ) (u : List ℕ) : rho (e :: u) = 3 ^ u.length + 2 ^ e * rho u := by
  unfold rho
  rw [List.length_cons, Finset.sum_range_succ', Finset.mul_sum]
  simp only [List.take_succ_cons, List.sum_cons, List.take_zero, List.sum_nil, pow_zero,
    mul_one, Nat.add_sub_cancel, Nat.sub_zero]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [pow_add, show u.length - (j + 1) = u.length - 1 - j by omega]
  ring

theorem rho_append (u v : List ℕ) :
    rho (u ++ v) = 3 ^ v.length * rho u + 2 ^ u.sum * rho v := by
  induction u with
  | nil => simp [rho_nil]
  | cons e u ih =>
    rw [List.cons_append, rho_cons, rho_cons, ih, List.length_append, List.sum_cons, pow_add,
      pow_add]
    ring

theorem wordMap_eq (u : List ℕ) (x : ℚ) :
    wordMap u x = (3 ^ u.length * x + (rho u : ℚ)) / 2 ^ u.sum := by
  induction u generalizing x with
  | nil => simp [wordMap, rho_nil]
  | cons e u ih =>
    rw [wordMap, ih, rho_cons, List.length_cons, List.sum_cons]
    push_cast
    field_simp
    ring

theorem length_seg (w : List ℕ) (k l : ℕ) : (seg w k l).length = l := by
  simp [seg]

theorem seg_succ (w : List ℕ) (k l : ℕ) : seg w k (l + 1) = letter w k :: seg w (k + 1) l := by
  simp only [seg, List.range_succ_eq_map, List.map_cons, List.map_map, Nat.add_zero]
  congr 1
  refine List.map_congr_left fun i _ => ?_
  simp only [Function.comp]
  congr 1
  omega

theorem seg_succ' (w : List ℕ) (k l : ℕ) :
    seg w k (l + 1) = seg w k l ++ [letter w (k + l)] := by
  simp [seg, List.range_succ]

theorem seg_add (w : List ℕ) (k l m : ℕ) : seg w k (l + m) = seg w k l ++ seg w (k + l) m := by
  simp only [seg, List.range_add, List.map_append, List.map_map]
  congr 1
  refine List.map_congr_left fun i _ => ?_
  simp only [Function.comp]
  congr 1
  omega

theorem letter_add_length (w : List ℕ) (k : ℕ) : letter w (k + w.length) = letter w k := by
  simp [letter]

theorem seg_add_length (w : List ℕ) (k l : ℕ) : seg w (k + w.length) l = seg w k l := by
  simp only [seg]
  refine List.map_congr_left fun i _ => ?_
  rw [show k + w.length + i = k + i + w.length by omega, letter_add_length]

theorem seg_zero_length (w : List ℕ) : seg w 0 w.length = w := by
  refine List.ext_getElem (length_seg _ _ _) fun i h₁ h₂ => ?_
  simp [seg, letter, Nat.mod_eq_of_lt h₂, List.getElem?_eq_getElem h₂]

theorem sum_seg_length (w : List ℕ) (k : ℕ) : (seg w k w.length).sum = w.sum := by
  induction k with
  | zero => rw [seg_zero_length]
  | succ k ih =>
    have h₁ := seg_succ w k w.length
    rw [seg_succ', letter_add_length] at h₁
    have h₂ := congrArg List.sum h₁
    simp only [List.sum_append, List.sum_cons, List.sum_nil] at h₂
    omega

/-! The conductors `D`, `M`, `Delta` -/

theorem cycDelta_eq (a t : ℕ) : cycDelta a t = 2 ^ a * 2 ^ a - 3 ^ t * 3 ^ t := by
  unfold cycDelta cycD cycM
  ring

theorem isCoprime_cycD_two {a : ℕ} (t : ℕ) (ha : 1 ≤ a) : IsCoprime (cycD a t) 2 := by
  refine ((Int.prime_two.coprime_iff_not_dvd).2 fun h => ?_).symm
  have h₂ : (2 : ℤ) ∣ 3 ^ t := by
    have h₁ : (2 : ℤ) ∣ 2 ^ a := dvd_pow_self 2 (by omega)
    have := dvd_sub h₁ h
    simpa [cycD] using this
  have := Int.prime_two.dvd_of_dvd_pow h₂
  norm_num at this

theorem isCoprime_cycM_two {a : ℕ} (t : ℕ) (ha : 1 ≤ a) : IsCoprime (cycM a t) 2 := by
  refine ((Int.prime_two.coprime_iff_not_dvd).2 fun h => ?_).symm
  have h₂ : (2 : ℤ) ∣ 3 ^ t := by
    have h₁ : (2 : ℤ) ∣ 2 ^ a := dvd_pow_self 2 (by omega)
    have := dvd_sub h h₁
    simpa [cycM] using this
  have := Int.prime_two.dvd_of_dvd_pow h₂
  norm_num at this

theorem isCoprime_cycD_three (a : ℕ) {t : ℕ} (ht : 1 ≤ t) : IsCoprime (cycD a t) 3 := by
  refine ((Int.prime_three.coprime_iff_not_dvd).2 fun h => ?_).symm
  have h₂ : (3 : ℤ) ∣ 2 ^ a := by
    have h₁ : (3 : ℤ) ∣ 3 ^ t := dvd_pow_self 3 (by omega)
    have := dvd_add h h₁
    simpa [cycD] using this
  have := Int.prime_three.dvd_of_dvd_pow h₂
  norm_num at this

theorem isCoprime_cycM_three (a : ℕ) {t : ℕ} (ht : 1 ≤ t) : IsCoprime (cycM a t) 3 := by
  refine ((Int.prime_three.coprime_iff_not_dvd).2 fun h => ?_).symm
  have h₂ : (3 : ℤ) ∣ 2 ^ a := by
    have h₁ : (3 : ℤ) ∣ 3 ^ t := dvd_pow_self 3 (by omega)
    have := dvd_sub h h₁
    simpa [cycM] using this
  have := Int.prime_three.dvd_of_dvd_pow h₂
  norm_num at this

theorem isCoprime_cycD_cycM {a t : ℕ} (ha : 1 ≤ a) (ht : 1 ≤ t) :
    IsCoprime (cycD a t) (cycM a t) := by
  have h : cycM a t = 2 * 3 ^ t + cycD a t * 1 := by
    unfold cycM cycD
    ring
  rw [h]
  exact (((isCoprime_cycD_two t ha).mul_right
    ((isCoprime_cycD_three a ht).pow_right))).add_mul_left_right 1

theorem isCoprime_cycDelta_two {a : ℕ} (t : ℕ) (ha : 1 ≤ a) : IsCoprime (cycDelta a t) 2 :=
  (isCoprime_cycD_two t ha).mul_left (isCoprime_cycM_two t ha)

theorem cycD_ne_zero {a : ℕ} (t : ℕ) (ha : 1 ≤ a) : cycD a t ≠ 0 := fun h => by
  have := isCoprime_cycD_two t ha
  rw [h] at this
  exact absurd (isCoprime_zero_left.mp this) (by decide)

theorem cycM_pos (a t : ℕ) : 0 < cycM a t := by
  unfold cycM
  positivity

theorem cycDelta_ne_zero {a : ℕ} (t : ℕ) (ha : 1 ≤ a) : cycDelta a t ≠ 0 :=
  mul_ne_zero (cycD_ne_zero t ha) (cycM_pos a t).ne'

/-! The word hypotheses -/

/-- The hypotheses of the claim on the word `w`: `2t` positive letters
of total `2a`, with `t ≥ 1`. -/
structure Hyp (w : List ℕ) (a t : ℕ) : Prop where
  ht : 0 < t
  hlen : w.length = 2 * t
  hpos : ∀ e ∈ w, 0 < e
  hsum : w.sum = 2 * a

namespace Hyp

variable {w : List ℕ} {a t : ℕ} (H : Hyp w a t)
include H

theorem ne_nil : w ≠ [] := by
  intro h
  have := H.hlen
  have := H.ht
  rw [h] at *
  simp at *
  omega

theorem one_le_a : 1 ≤ a := by
  have := List.length_le_sum_of_one_le w fun e he => H.hpos e he
  have := H.hlen
  have := H.hsum
  have := H.ht
  omega

theorem sum_seg (k : ℕ) : (seg w k (2 * t)).sum = 2 * a := by
  rw [← H.hlen, sum_seg_length, H.hsum]

theorem letter_period (k : ℕ) : letter w (k + 2 * t) = letter w k := by
  rw [← H.hlen, letter_add_length]

theorem seg_period (k l : ℕ) : seg w (k + 2 * t) l = seg w k l := by
  rw [← H.hlen, seg_add_length]

theorem rhoK_period (k : ℕ) : rhoK w t (k + 2 * t) = rhoK w t k := by
  unfold rhoK
  rw [H.seg_period]

/-- One cycle step on the numerators:
`2^(e_k) rho_(k+1) = 3 rho_k + Delta`. -/
theorem rho_step (k : ℕ) :
    2 ^ letter w k * rhoK w t (k + 1) = 3 * rhoK w t k + cycDelta a t := by
  have hn : 2 * t = (2 * t - 1) + 1 := by
    have := H.ht
    omega
  have h₁ : seg w k (2 * t) = letter w k :: seg w (k + 1) (2 * t - 1) := by
    have := seg_succ w k (2 * t - 1)
    rwa [← hn] at this
  have h₂ : seg w (k + 1) (2 * t) = seg w (k + 1) (2 * t - 1) ++ [letter w k] := by
    have := seg_succ' w (k + 1) (2 * t - 1)
    rwa [← hn, show k + 1 + (2 * t - 1) = k + 2 * t by omega, H.letter_period] at this
  have hs : letter w k + (seg w (k + 1) (2 * t - 1)).sum = 2 * a := by
    have := H.sum_seg k
    rw [h₁, List.sum_cons] at this
    exact this
  have h₃ : (2 : ℤ) ^ letter w k * 2 ^ (seg w (k + 1) (2 * t - 1)).sum = 2 ^ a * 2 ^ a := by
    rw [← pow_add, ← pow_add, hs]
    ring
  have h₄ : (3 : ℤ) * 3 ^ (2 * t - 1) = 3 ^ t * 3 ^ t := by
    rw [← pow_succ', ← pow_add]
    congr 1
    omega
  unfold rhoK
  rw [h₁, h₂, rho_cons, rho_append, rho_cons, rho_nil, length_seg, cycDelta_eq]
  simp only [List.length_singleton, List.length_nil, pow_one, pow_zero, mul_zero, add_zero,
    mul_one]
  linear_combination h₃ - h₄

theorem cycDelta_cast_ne_zero : (cycDelta a t : ℚ) ≠ 0 := by
  exact_mod_cast cycDelta_ne_zero t H.one_le_a

/-! The rational cycle values -/

/-- `x_(k+1) = (3 x_k + 1) / 2^(e_k)`, multiplied out. -/
theorem cx_step' (k : ℕ) : 2 ^ letter w k * cx w a t (k + 1) = 3 * cx w a t k + 1 := by
  have hq : (2 : ℚ) ^ letter w k * (rhoK w t (k + 1) : ℚ) =
      3 * (rhoK w t k : ℚ) + (cycDelta a t : ℚ) := by
    exact_mod_cast H.rho_step k
  have hΔ := H.cycDelta_cast_ne_zero
  unfold cx
  field_simp
  linear_combination hq

theorem cx_step (k : ℕ) : cx w a t (k + 1) = (3 * cx w a t k + 1) / 2 ^ letter w k := by
  rw [← H.cx_step' k]
  field_simp

theorem cx_period (k : ℕ) : cx w a t (k + 2 * t) = cx w a t k := by
  unfold cx
  rw [H.rhoK_period]

/-! Half sums and the exponents `h_k` -/

theorem halfSum_add (k : ℕ) : halfSum w t k + halfSum w t (k + t) = 2 * a := by
  have := H.sum_seg k
  rw [two_mul, seg_add, List.sum_append] at this
  unfold halfSum
  omega

omit H in
theorem halfSum_succ (k : ℕ) :
    halfSum w t (k + 1) + letter w k = halfSum w t k + letter w (k + t) := by
  have h := congrArg List.sum ((seg_succ w k t).symm.trans (seg_succ' w k t))
  simp only [List.sum_cons, List.sum_append, List.sum_cons, List.sum_nil] at h
  unfold halfSum
  omega

theorem halfExp_add (k : ℕ) : halfExp w a t (k + t) = -halfExp w a t k := by
  have := H.halfSum_add k
  unfold halfExp
  omega

omit H in
theorem halfExp_succ (k : ℕ) :
    halfExp w a t (k + 1) = halfExp w a t k + letter w (k + t) - letter w k := by
  have := halfSum_succ (w := w) (t := t) k
  unfold halfExp
  omega

omit H in
theorem zpow_halfExp_succ (k : ℕ) :
    (2 : ℚ) ^ halfExp w a t (k + 1) * 2 ^ letter w k =
      (2 : ℚ) ^ halfExp w a t k * 2 ^ letter w (k + t) := by
  rw [← zpow_natCast, ← zpow_natCast, ← zpow_add₀ two_ne_zero, ← zpow_add₀ two_ne_zero,
    halfExp_succ (w := w) (a := a) (t := t) k]
  congr 1
  ring

/-! The coordinate recurrences and twisted boundaries -/

theorem diffR_step (k : ℕ) :
    2 ^ letter w k * diffR w a t (k + 1) =
      3 * diffR w a t k + 1 - (2 : ℚ) ^ halfExp w a t k := by
  have hA := H.cx_step' k
  have hB := H.cx_step' (k + t)
  have hC := zpow_halfExp_succ (w := w) (a := a) (t := t) k
  unfold diffR
  rw [show k + 1 + t = k + t + 1 by omega]
  linear_combination hA - cx w a t (k + t + 1) * hC - (2 : ℚ) ^ halfExp w a t k * hB

theorem sumS_step (k : ℕ) :
    2 ^ letter w k * sumS w a t (k + 1) =
      3 * sumS w a t k + 1 + (2 : ℚ) ^ halfExp w a t k := by
  have hA := H.cx_step' k
  have hB := H.cx_step' (k + t)
  have hC := zpow_halfExp_succ (w := w) (a := a) (t := t) k
  unfold sumS
  rw [show k + 1 + t = k + t + 1 by omega]
  linear_combination hA + cx w a t (k + t + 1) * hC + (2 : ℚ) ^ halfExp w a t k * hB

theorem diffR_add (k : ℕ) :
    diffR w a t (k + t) = -(2 : ℚ) ^ (-halfExp w a t k) * diffR w a t k := by
  unfold diffR
  rw [show k + t + t = k + 2 * t by omega, H.cx_period, H.halfExp_add, zpow_neg]
  have : (2 : ℚ) ^ halfExp w a t k ≠ 0 := zpow_ne_zero _ two_ne_zero
  field_simp
  ring

theorem sumS_add (k : ℕ) :
    sumS w a t (k + t) = (2 : ℚ) ^ (-halfExp w a t k) * sumS w a t k := by
  unfold sumS
  rw [show k + t + t = k + 2 * t by omega, H.cx_period, H.halfExp_add, zpow_neg]
  have : (2 : ℚ) ^ halfExp w a t k ≠ 0 := zpow_ne_zero _ two_ne_zero
  field_simp
  ring

/-! The half split: `rho_k = 3^t p_k + 2^(S_k) q_k` -/

omit H in
theorem rhoK_split (k : ℕ) :
    rhoK w t k = 3 ^ t * rho (seg w k t) + 2 ^ halfSum w t k * rho (seg w (k + t) t) := by
  unfold rhoK halfSum
  rw [two_mul, seg_add, rho_append, length_seg]

theorem rhoK_split_add (k : ℕ) :
    rhoK w t (k + t) =
      3 ^ t * rho (seg w (k + t) t) + 2 ^ halfSum w t (k + t) * rho (seg w k t) := by
  unfold rhoK halfSum
  rw [two_mul, seg_add, rho_append, length_seg, show k + t + t = k + 2 * t by omega,
    H.seg_period]

omit H in
theorem two_pow_halfSum (k : ℕ) :
    (2 : ℚ) ^ halfSum w t k = 2 ^ a * (2 : ℚ) ^ halfExp w a t k := by
  rw [← zpow_natCast, ← zpow_natCast, ← zpow_add₀ two_ne_zero]
  unfold halfExp
  congr 1
  ring

theorem zpow_halfExp_mul_halfSum_add (k : ℕ) :
    (2 : ℚ) ^ halfExp w a t k * 2 ^ halfSum w t (k + t) = 2 ^ a := by
  have := H.halfSum_add k
  rw [← zpow_natCast, ← zpow_natCast, ← zpow_add₀ two_ne_zero]
  unfold halfExp
  congr 1
  omega

/-- `R_k = (2^(h_k) q_k - p_k) / M` at every phase. -/
theorem diffR_eq (k : ℕ) :
    diffR w a t k =
      ((2 : ℚ) ^ halfExp w a t k * (rho (seg w (k + t) t) : ℚ) - (rho (seg w k t) : ℚ)) /
        (cycM a t : ℚ) := by
  have hN : (rhoK w t k : ℚ) - (2 : ℚ) ^ halfExp w a t k * (rhoK w t (k + t) : ℚ) =
      (cycD a t : ℚ) * ((2 : ℚ) ^ halfExp w a t k * (rho (seg w (k + t) t) : ℚ) -
        (rho (seg w k t) : ℚ)) := by
    rw [rhoK_split k, H.rhoK_split_add k]
    push_cast [cycD]
    linear_combination (rho (seg w (k + t) t) : ℚ) * two_pow_halfSum (a := a) k -
      (rho (seg w k t) : ℚ) * H.zpow_halfExp_mul_halfSum_add k
  have hD : (cycD a t : ℚ) ≠ 0 := by exact_mod_cast cycD_ne_zero t H.one_le_a
  have hM : (cycM a t : ℚ) ≠ 0 := by exact_mod_cast (cycM_pos a t).ne'
  unfold diffR cx
  rw [mul_div_assoc', ← sub_div, hN, cycDelta]
  push_cast
  field_simp

/-- `s_k = (p_k + 2^(h_k) q_k) / D` at every phase. -/
theorem sumS_eq (k : ℕ) :
    sumS w a t k =
      ((rho (seg w k t) : ℚ) + (2 : ℚ) ^ halfExp w a t k * (rho (seg w (k + t) t) : ℚ)) /
        (cycD a t : ℚ) := by
  have hN : (rhoK w t k : ℚ) + (2 : ℚ) ^ halfExp w a t k * (rhoK w t (k + t) : ℚ) =
      (cycM a t : ℚ) * ((rho (seg w k t) : ℚ) +
        (2 : ℚ) ^ halfExp w a t k * (rho (seg w (k + t) t) : ℚ)) := by
    rw [rhoK_split k, H.rhoK_split_add k]
    push_cast [cycM]
    linear_combination (rho (seg w (k + t) t) : ℚ) * two_pow_halfSum (a := a) k +
      (rho (seg w k t) : ℚ) * H.zpow_halfExp_mul_halfSum_add k
  have hD : (cycD a t : ℚ) ≠ 0 := by exact_mod_cast cycD_ne_zero t H.one_le_a
  have hM : (cycM a t : ℚ) ≠ 0 := by exact_mod_cast (cycM_pos a t).ne'
  unfold sumS cx
  rw [mul_div_assoc', ← add_div, hN, cycDelta]
  push_cast
  field_simp

/-! Integrality: the coprime split and the normalized `M`-part -/

/-- Divisibility of `rho_0` by a divisor of `Delta` prime to `2` passes
to every rotation. -/
theorem dvd_rhoK (d : ℤ) (hd : IsCoprime d 2) (hdΔ : d ∣ cycDelta a t)
    (h0 : d ∣ rhoK w t 0) (k : ℕ) : d ∣ rhoK w t k := by
  induction k with
  | zero => exact h0
  | succ k ih =>
    have h : d ∣ rhoK w t (k + 1) * 2 ^ letter w k := by
      rw [mul_comm, H.rho_step k]
      exact dvd_add (dvd_mul_of_dvd_right ih 3) hdΔ
    exact hd.pow_right.dvd_of_dvd_mul_right h

theorem cx_integral_iff :
    (∀ k : ℕ, ∃ n : ℤ, cx w a t k = n) ↔ cycDelta a t ∣ rhoK w t 0 := by
  have hΔ := H.cycDelta_cast_ne_zero
  constructor
  · intro h
    obtain ⟨n, hn⟩ := h 0
    unfold cx at hn
    rw [div_eq_iff hΔ] at hn
    exact ⟨n, by rw [mul_comm]; exact_mod_cast hn⟩
  · intro h k
    obtain ⟨c, hc⟩ := H.dvd_rhoK _ (isCoprime_cycDelta_two t H.one_le_a) dvd_rfl h k
    refine ⟨c, ?_⟩
    unfold cx
    rw [hc]
    push_cast
    field_simp

/-- At a cut with `h_0 ≥ 0`: the cycle is integral exactly when
`M ∣ p - 2^(h_0) q` and `D ∣ p + 2^(h_0) q`. -/
theorem cut_integral_iff (h0 : 0 ≤ halfExp w a t 0) :
    ((∀ k : ℕ, ∃ n : ℤ, cx w a t k = n) ↔
      cycM a t ∣ rho (seg w 0 t) - 2 ^ (halfExp w a t 0).toNat * rho (seg w t t) ∧
        cycD a t ∣ rho (seg w 0 t) + 2 ^ (halfExp w a t 0).toNat * rho (seg w t t)) := by
  have hS : halfSum w t 0 = a + (halfExp w a t 0).toNat := by
    have h₁ := Int.toNat_of_nonneg h0
    have h₂ : halfExp w a t 0 = (halfSum w t 0 : ℤ) - a := rfl
    omega
  have hρ : rhoK w t 0 = 3 ^ t * rho (seg w 0 t) +
      2 ^ a * 2 ^ (halfExp w a t 0).toNat * rho (seg w t t) := by
    rw [rhoK_split, hS, pow_add, zero_add]
  generalize rho (seg w 0 t) = p at hρ ⊢
  generalize rho (seg w t t) = q at hρ ⊢
  generalize (halfExp w a t 0).toNat = n at hρ ⊢
  have hρM : rhoK w t 0 = 3 ^ t * (p - 2 ^ n * q) + 2 ^ n * q * cycM a t := by
    rw [hρ]
    unfold cycM
    ring
  have hρD : rhoK w t 0 = 3 ^ t * (p + 2 ^ n * q) + 2 ^ n * q * cycD a t := by
    rw [hρ]
    unfold cycD
    ring
  have hM3 : IsCoprime (cycM a t) (3 ^ t) := (isCoprime_cycM_three a H.ht).pow_right
  have hD3 : IsCoprime (cycD a t) (3 ^ t) := (isCoprime_cycD_three a H.ht).pow_right
  have hMρ : cycM a t ∣ rhoK w t 0 ↔ cycM a t ∣ p - 2 ^ n * q := by
    rw [hρM, dvd_add_left (dvd_mul_left _ _)]
    exact ⟨hM3.dvd_of_dvd_mul_left, fun h => dvd_mul_of_dvd_right h _⟩
  have hDρ : cycD a t ∣ rhoK w t 0 ↔ cycD a t ∣ p + 2 ^ n * q := by
    rw [hρD, dvd_add_left (dvd_mul_left _ _)]
    exact ⟨hD3.dvd_of_dvd_mul_left, fun h => dvd_mul_of_dvd_right h _⟩
  rw [H.cx_integral_iff, ← hMρ, ← hDρ]
  unfold cycDelta
  constructor
  · intro h
    exact ⟨dvd_trans (dvd_mul_left _ _) h, dvd_trans (dvd_mul_right _ _) h⟩
  · rintro ⟨hM, hD⟩
    exact (isCoprime_cycD_cycM H.one_le_a H.ht).mul_dvd hD hM

/-- Normalized integrality at one phase: `2^max(0,-h_k) R_k` is an
integer exactly when `M ∣ rho_k`. -/
theorem normR_iff (k : ℕ) :
    (∃ n : ℤ, (2 : ℚ) ^ max 0 (-halfExp w a t k) * diffR w a t k = n) ↔
      cycM a t ∣ rhoK w t k := by
  have hu : max 0 (-halfExp w a t k) = ((a - halfSum w t k : ℕ) : ℤ) := by
    unfold halfExp
    omega
  have huv : ((a - halfSum w t k : ℕ) : ℤ) + halfExp w a t k =
      ((halfSum w t k - a : ℕ) : ℤ) := by
    unfold halfExp
    omega
  have h2 : (2 : ℚ) ^ (a - halfSum w t k) * 2 ^ halfExp w a t k =
      2 ^ (halfSum w t k - a) := by
    rw [← zpow_natCast, ← zpow_natCast, ← zpow_add₀ two_ne_zero, huv]
  have hM : (cycM a t : ℚ) ≠ 0 := by exact_mod_cast (cycM_pos a t).ne'
  have hN : (2 : ℚ) ^ max 0 (-halfExp w a t k) * diffR w a t k =
      ((2 ^ (halfSum w t k - a) * rho (seg w (k + t) t) -
        2 ^ (a - halfSum w t k) * rho (seg w k t) : ℤ) : ℚ) / (cycM a t : ℚ) := by
    rw [H.diffR_eq k, hu, zpow_natCast, ← mul_div_assoc]
    congr 1
    push_cast
    linear_combination (rho (seg w (k + t) t) : ℚ) * h2
  have hρ : 2 ^ (a - halfSum w t k) * rhoK w t k =
      -(3 ^ t * (2 ^ (halfSum w t k - a) * rho (seg w (k + t) t) -
        2 ^ (a - halfSum w t k) * rho (seg w k t))) +
        2 ^ (halfSum w t k - a) * rho (seg w (k + t) t) * cycM a t := by
    have h : (2 : ℤ) ^ (a - halfSum w t k) * 2 ^ halfSum w t k =
        2 ^ a * 2 ^ (halfSum w t k - a) := by
      rw [← pow_add, ← pow_add]
      congr 1
      omega
    rw [rhoK_split]
    unfold cycM
    linear_combination rho (seg w (k + t) t) * h
  generalize 2 ^ (halfSum w t k - a) * rho (seg w (k + t) t) -
    2 ^ (a - halfSum w t k) * rho (seg w k t) = N at hN hρ
  rw [hN]
  constructor
  · rintro ⟨n, hn⟩
    rw [div_eq_iff hM] at hn
    have hMN : cycM a t ∣ N := ⟨n, by rw [mul_comm]; exact_mod_cast hn⟩
    have : cycM a t ∣ 2 ^ (a - halfSum w t k) * rhoK w t k := by
      rw [hρ]
      exact dvd_add (dvd_neg.mpr (dvd_mul_of_dvd_right hMN _)) (dvd_mul_left _ _)
    exact (isCoprime_cycM_two t H.one_le_a).pow_right.dvd_of_dvd_mul_left this
  · intro h
    have : cycM a t ∣ 2 ^ (a - halfSum w t k) * rhoK w t k := dvd_mul_of_dvd_right h _
    rw [hρ, dvd_add_left (dvd_mul_left _ _), dvd_neg] at this
    obtain ⟨c, hc⟩ := (isCoprime_cycM_three a H.ht).pow_right.dvd_of_dvd_mul_left this
    refine ⟨c, ?_⟩
    rw [hc]
    push_cast
    field_simp

/-! The affine return of the half word `Q` -/

theorem wordMap_seg (k l : ℕ) : wordMap (seg w k l) (cx w a t k) = cx w a t (k + l) := by
  induction l generalizing k with
  | zero => simp [seg, wordMap]
  | succ l ih =>
    rw [seg_succ, wordMap, ← H.cx_step, ih, show k + 1 + l = k + (l + 1) by omega]

theorem cut_return :
    wordMap (seg w t t) (cx w a t t) =
      (2 : ℚ) ^ halfExp w a t 0 * cx w a t t + diffR w a t 0 := by
  rw [H.wordMap_seg, show t + t = 0 + 2 * t by omega, H.cx_period]
  unfold diffR
  rw [zero_add]
  ring

theorem cut_y :
    cx w a t t =
      ((rho (seg w t t) : ℚ) - (2 : ℚ) ^ ((a : ℤ) - halfExp w a t 0) * diffR w a t 0) /
        (cycD a t : ℚ) := by
  have hret := H.cut_return
  have hG : (2 : ℚ) ^ (seg w t t).sum = (2 : ℚ) ^ ((a : ℤ) - halfExp w a t 0) := by
    have := H.halfSum_add 0
    rw [← zpow_natCast]
    congr 1
    unfold halfExp
    unfold halfSum at this ⊢
    rw [zero_add] at this
    omega
  have hGE : (2 : ℚ) ^ ((a : ℤ) - halfExp w a t 0) * 2 ^ halfExp w a t 0 = 2 ^ a := by
    rw [← zpow_add₀ two_ne_zero]
    simp
  rw [wordMap_eq, length_seg, hG, div_eq_iff (zpow_ne_zero _ two_ne_zero)] at hret
  have hD : (cycD a t : ℚ) ≠ 0 := by exact_mod_cast cycD_ne_zero t H.one_le_a
  rw [eq_div_iff hD]
  push_cast [cycD]
  linear_combination -hret - cx w a t t * hGE

end Hyp

/-! The inverse coordinates -/

theorem cx_eq_sumS_diffR (w : List ℕ) (a t k : ℕ) :
    cx w a t k = (sumS w a t k + diffR w a t k) / 2 := by
  unfold sumS diffR
  ring

theorem cx_add_eq_sumS_diffR (w : List ℕ) (a t k : ℕ) :
    cx w a t (k + t) = (sumS w a t k - diffR w a t k) / (2 : ℚ) ^ (halfExp w a t k + 1) := by
  unfold sumS diffR
  rw [zpow_add_one₀ two_ne_zero]
  have : (2 : ℚ) ^ halfExp w a t k ≠ 0 := zpow_ne_zero _ two_ne_zero
  field_simp
  ring

/-! The claim -/

theorem claim : statement := by
  intro t a w ht hlen hpos hsum
  have H : Hyp w a t := ⟨ht, hlen, hpos, hsum⟩
  refine ⟨Int.isCoprime_iff_gcd_eq_one.mp (isCoprime_cycD_cycM H.one_le_a ht), H.cx_step,
    H.diffR_step, H.sumS_step, fun k => ⟨H.diffR_add k, H.sumS_add k⟩, ?_, ?_,
    fun k => ⟨cx_eq_sumS_diffR w a t k, cx_add_eq_sumS_diffR w a t k⟩⟩
  · intro h0
    refine ⟨?_, ?_, H.cut_integral_iff h0, H.cut_return, H.cut_y⟩
    · simpa using H.diffR_eq 0
    · simpa using H.sumS_eq 0
  · have hw : rho w = rhoK w t 0 := by
      unfold rhoK
      rw [← hlen, seg_zero_length]
    rw [hw]
    constructor
    · intro h k
      exact (H.normR_iff k).2
        (H.dvd_rhoK _ (isCoprime_cycM_two t H.one_le_a) (dvd_mul_left _ _) h k)
    · intro h
      exact (H.normR_iff 0).1 (h 0)

end Collatz.L1069
