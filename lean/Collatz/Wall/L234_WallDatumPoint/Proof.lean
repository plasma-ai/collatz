/-
Collatz/Wall/L234_WallDatumPoint/Proof.lean -- proof of claim L234.

Wiki claim: wiki/theory/wall/chains/L234_wall_datum_point.
Proof route:

* Integer layer: the letter `v_2(q x + c)` and the block step divide
  exactly; letters are `>= 1` and the step is odd on odd `x`; `(3, +1)` is
  `Collatz.syracuse`.
* Tower identity (CHAN, F3, PROD anchored identity): the partial-sum identity
  `2^{E_k} y_k = q^k y_0 + c sum q^{k-1-i} 2^{E_i}` by induction along any
  sequence satisfying the exact step equations, then the reflection
  `i -> r - 1 - i` of the channel sum; the word polynomial is evaluated
  term by term at `1/q` and `-1/q` in `ℚ`.
* Two-adic layer: norm/divisibility/valuation bridges between `ℤ_[2]` and
  integers, the point `p = -c * q^{-1}` with `q p = -c`, the coordinate
  identity from `q (x - p) = q x + c` and `‖q‖ = 1`, the shell as a mod-4
  reduction (`PadicInt.toZModPow 2`), pole separation (ultrametric step
  by reduction mod 4), anchors, displacement, ray accumulation
  (pointwise congruence, then the orbit statement), the sigma ray by
  `sigma x - p = 4 (x - p)`.
* Ray accumulation on orbits: halving lemmas along the charter orbit,
  the back-trace to the last odd term (or to `2^{B+k} ∣ n₀`), and the
  characterization of `0 ∈ closure` by divisibility, giving the L29(iv)
  equivalences.
* Order arithmetic (ADJ): letter-1 steps ascend, letter `>= 2` steps
  descend at `q = 3`, the letter flip from `4 ∣ q x - 1`, and the explicit
  witness `x = 5 q` (letter `2`, ascent) at every odd `q >= 5`; mirror
  shell, anchoring census and twin conjugation.
* Anchor product (PROD): negation intertwines steps with the same letters;
  the bar criterion by the identity `(q - 2) bar_q(r) = q^r - 2^r`, cancelling
  the units `2` and `q - 2` modulo `q^r` in one direction, and building the
  chain explicitly from the numerators `a 2^{k+m} - c bar_q(m)` (divisible by
  `q^m` by downward induction) in the other.
-/
import Collatz.Wall.L234_WallDatumPoint.Statement
import Mathlib.NumberTheory.Padics.RingHoms
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Zify

namespace Collatz.L234

/-! ### Integer letters and the block step -/

theorem IsFamily.three_le {q : ℕ} {c : ℤ} (h : IsFamily q c) : 3 ≤ q := h.2.1

theorem IsFamily.odd {q : ℕ} {c : ℤ} (h : IsFamily q c) : Odd q := h.1

theorem IsFamily.sign {q : ℕ} {c : ℤ} (h : IsFamily q c) : c = 1 ∨ c = -1 := h.2.2

theorem IsFamily.neg {q : ℕ} {c : ℤ} (h : IsFamily q c) : IsFamily q (-c) :=
  ⟨h.1, h.2.1, by rcases h.2.2 with h' | h' <;> simp [h']⟩

theorem IsFamily.one_of_sign {q : ℕ} (hq : Odd q) (h3 : 3 ≤ q) {c : ℤ}
    (hc : c = 1 ∨ c = -1) : IsFamily q c := ⟨hq, h3, hc⟩

/-- `q x + c ≠ 0`. -/
theorem lin_ne_zero_all {q : ℕ} {c : ℤ} (h : IsFamily q c) (x : ℤ) :
    (q : ℤ) * x + c ≠ 0 := by
  have h3 : (3 : ℤ) ≤ q := by exact_mod_cast h.three_le
  intro h0
  rcases h.sign with rfl | rfl
  · have : (q : ℤ) * x = -1 := by linarith
    rcases lt_trichotomy x 0 with hk | hk | hk
    · nlinarith
    · subst hk; omega
    · nlinarith
  · have : (q : ℤ) * x = 1 := by linarith
    rcases lt_trichotomy x 0 with hk | hk | hk
    · nlinarith
    · subst hk; omega
    · nlinarith

theorem lin_ne_zero {q : ℕ} {c : ℤ} (h : IsFamily q c) {x : ℤ} (_hx : Odd x) :
    (q : ℤ) * x + c ≠ 0 := lin_ne_zero_all h x

theorem pow_letter_dvd (q : ℕ) (c x : ℤ) : (2 : ℤ) ^ letter q c x ∣ (q : ℤ) * x + c := by
  have := padicValInt_dvd_iff (p := 2) (letter q c x) ((q : ℤ) * x + c)
  simpa using this.mpr (Or.inr le_rfl)

theorem pow_letter_mul_blockStep (q : ℕ) (c x : ℤ) :
    2 ^ letter q c x * blockStep q c x = (q : ℤ) * x + c := by
  unfold blockStep
  exact Int.mul_ediv_cancel' (pow_letter_dvd q c x)

theorem letter_ge_iff' {q : ℕ} {c : ℤ} (h : IsFamily q c) (x : ℤ) (n : ℕ) :
    n ≤ letter q c x ↔ (2 : ℤ) ^ n ∣ (q : ℤ) * x + c := by
  have := padicValInt_dvd_iff (p := 2) n ((q : ℤ) * x + c)
  simp only [Nat.cast_ofNat] at this
  rw [this]
  simp [letter, lin_ne_zero_all h x]

theorem letter_ge_iff {q : ℕ} {c : ℤ} (h : IsFamily q c) {x : ℤ} (_hx : Odd x) (n : ℕ) :
    n ≤ letter q c x ↔ (2 : ℤ) ^ n ∣ (q : ℤ) * x + c := letter_ge_iff' h x n

theorem letter_pos {q : ℕ} {c : ℤ} (h : IsFamily q c) {x : ℤ} (hx : Odd x) :
    1 ≤ letter q c x := by
  rw [letter_ge_iff h hx]
  obtain ⟨k, rfl⟩ := hx
  obtain ⟨m, hm⟩ := h.odd
  rcases h.sign with rfl | rfl
  · exact ⟨2 * m * k + m + k + 1, by push_cast [hm]; ring⟩
  · exact ⟨2 * m * k + m + k, by push_cast [hm]; ring⟩

theorem blockStep_odd {q : ℕ} {c : ℤ} (h : IsFamily q c) {x : ℤ} (hx : Odd x) :
    Odd (blockStep q c x) := by
  by_contra hodd
  rw [Int.not_odd_iff_even] at hodd
  obtain ⟨b, hb⟩ := hodd
  have hmul := pow_letter_mul_blockStep q c x
  have hdvd : (2 : ℤ) ^ (letter q c x + 1) ∣ (q : ℤ) * x + c := by
    rw [← hmul, hb, pow_succ]
    exact ⟨b, by ring⟩
  have := (letter_ge_iff h hx (letter q c x + 1)).mpr hdvd
  omega

theorem blockStep_syracuse (n : ℕ) : blockStep 3 1 (n : ℤ) = (syracuse n : ℤ) := by
  unfold blockStep letter syracuse oddPart
  have h1 : ((3 : ℕ) : ℤ) * (n : ℤ) + 1 = ((3 * n + 1 : ℕ) : ℤ) := by push_cast; ring
  rw [h1, padicValInt.of_nat]
  push_cast
  rfl

theorem blockStepConventions_proof : blockStepConventions :=
  ⟨fun _ _ _ x => pow_letter_mul_blockStep _ _ x,
   fun _ _ h _ hx => ⟨letter_pos h hx, blockStep_odd h hx⟩,
   fun n _ => blockStep_syracuse n⟩

/-! ### The tower identity -/

theorem tower_prefix {q : ℕ} {c : ℤ} {r : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ}
    (hstep : ∀ j < r, (q : ℤ) * y j + c = 2 ^ e j * y (j + 1)) :
    ∀ k ≤ r, (2 : ℤ) ^ wE e k * y k
      = (q : ℤ) ^ k * y 0 + c * ∑ i ∈ Finset.range k, (q : ℤ) ^ (k - 1 - i) * 2 ^ wE e i := by
  intro k
  induction k with
  | zero => intro _; simp [wE]
  | succ n ih =>
    intro hn1
    have hs := hstep n (by omega)
    have ihn := ih (by omega)
    have hsplit : (∑ i ∈ Finset.range (n + 1), (q : ℤ) ^ (n - i) * 2 ^ wE e i)
        = (q : ℤ) * (∑ i ∈ Finset.range n, (q : ℤ) ^ (n - 1 - i) * 2 ^ wE e i)
          + 2 ^ wE e n := by
      rw [Finset.sum_range_succ, Nat.sub_self, pow_zero, one_mul, Finset.mul_sum]
      congr 1
      refine Finset.sum_congr rfl fun i hi => ?_
      have hlt := Finset.mem_range.mp hi
      have hni : n - i = (n - 1 - i) + 1 := by omega
      rw [hni, pow_succ]
      ring
    simp only [Nat.add_sub_cancel]
    rw [wE_succ, pow_add, hsplit]
    linear_combination (-(2 : ℤ) ^ wE e n) * hs + (q : ℤ) * ihn

theorem chanR_eq_reflect (q r : ℕ) (e : ℕ → ℕ) :
    chanR q r e = ∑ i ∈ Finset.range r, (q : ℤ) ^ (r - 1 - i) * 2 ^ wE e i := by
  unfold chanR
  have hrefl := Finset.sum_range_reflect (fun i => (q : ℤ) ^ (r - 1 - i) * 2 ^ wE e i) r
  rw [← hrefl]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hlt := Finset.mem_range.mp hi
  have : r - 1 - (r - 1 - i) = i := by omega
  simp only [this]

/-- The tower identity along any sequence satisfying the exact step equations. -/
theorem tower_of_steps {q : ℕ} {c : ℤ} {r : ℕ} {y : ℕ → ℤ} {e : ℕ → ℕ}
    (hstep : ∀ j < r, (q : ℤ) * y j + c = 2 ^ e j * y (j + 1)) :
    (q : ℤ) ^ r * y 0 = 2 ^ wE e r * y r - c * chanR q r e := by
  have h := tower_prefix hstep r le_rfl
  rw [chanR_eq_reflect]
  linarith

theorem IsSegment.step {q : ℕ} {c : ℤ} {r : ℕ} {y : ℕ → ℤ} (h : IsSegment q c r y) :
    ∀ j < r, (q : ℤ) * y j + c = 2 ^ segWord q c y j * y (j + 1) := by
  intro j hj
  rw [h.2 j hj]
  exact (pow_letter_mul_blockStep q c (y j)).symm

theorem IsSegment.odd {q : ℕ} {c : ℤ} (hf : IsFamily q c) {r : ℕ} {y : ℕ → ℤ}
    (h : IsSegment q c r y) : ∀ j ≤ r, Odd (y j) := by
  intro j
  induction j with
  | zero => intro _; exact h.1
  | succ n ih =>
    intro hn
    rw [h.2 n (by omega)]
    exact blockStep_odd hf (ih (by omega))

theorem IntoChain.step {q : ℕ} {c a : ℤ} {r : ℕ} {v : ℕ → ℤ} (h : IntoChain q c a r v) :
    ∀ j < r, (q : ℤ) * v j + c = 2 ^ segWord q c v j * v (j + 1) := by
  intro j hj
  rw [h.2.2 j hj]
  exact (pow_letter_mul_blockStep q c (v j)).symm

theorem segment_tower {q : ℕ} {c : ℤ} {r : ℕ} {y : ℕ → ℤ}
    (h : IsSegment q c r y) :
    (q : ℤ) ^ r * y 0 = 2 ^ wE (segWord q c y) r * y r - c * chanR q r (segWord q c y) :=
  tower_of_steps h.step

theorem closedChain_proof : faceClosedChain := by
  intro q c _ r y h hc
  have := segment_tower h
  rw [hc] at this
  linear_combination -this

/-! ### Point = channel: the word polynomial -/

theorem aeval_wordPoly (r : ℕ) (e : ℕ → ℕ) (t : ℚ) :
    Polynomial.aeval t (wordPoly r e)
      = ∑ i ∈ Finset.range r, (2 : ℚ) ^ wE e (r - 1 - i) * t ^ (r - 1 - i) := by
  simp [wordPoly, map_sum, map_ofNat]

theorem pow_mul_one_div_pow (x : ℚ) (hx : x ≠ 0) (n i : ℕ) (hi : i ≤ n) :
    x ^ n * (1 / x) ^ (n - i) = x ^ i := by
  have h : x ^ n = x ^ i * x ^ (n - i) := by rw [← pow_add]; congr 1; omega
  rw [h, mul_assoc, ← mul_pow, mul_one_div_cancel hx, one_pow, mul_one]

theorem chanR_eval (q r : ℕ) (e : ℕ → ℕ) (hr : 1 ≤ r) (hq : q ≠ 0) :
    ((chanR q r e : ℤ) : ℚ)
      = (q : ℚ) ^ (r - 1) * Polynomial.aeval (1 / (q : ℚ)) (wordPoly r e) := by
  have hq' : (q : ℚ) ≠ 0 := by exact_mod_cast hq
  rw [aeval_wordPoly, Finset.mul_sum]
  unfold chanR
  push_cast
  refine Finset.sum_congr rfl fun i hi => ?_
  have hlt := Finset.mem_range.mp hi
  have := pow_mul_one_div_pow (q : ℚ) hq' (r - 1) i (by omega)
  calc (q : ℚ) ^ i * 2 ^ wE e (r - 1 - i)
      = ((q : ℚ) ^ (r - 1) * (1 / (q : ℚ)) ^ (r - 1 - i)) * 2 ^ wE e (r - 1 - i) := by
        rw [this]
    _ = _ := by ring

theorem chanRAlt_eval (q r : ℕ) (e : ℕ → ℕ) (hr : 1 ≤ r) (hq : q ≠ 0) :
    ((chanRAlt q r e : ℤ) : ℚ)
      = (q : ℚ) ^ (r - 1) * Polynomial.aeval (-1 / (q : ℚ)) (wordPoly r e) := by
  have hq' : (q : ℚ) ≠ 0 := by exact_mod_cast hq
  rw [aeval_wordPoly, Finset.mul_sum]
  unfold chanRAlt
  push_cast
  refine Finset.sum_congr rfl fun i hi => ?_
  have hlt := Finset.mem_range.mp hi
  have := pow_mul_one_div_pow (q : ℚ) hq' (r - 1) i (by omega)
  have hneg : (-1 / (q : ℚ)) ^ (r - 1 - i) = (-1) ^ (r - 1 - i) * (1 / (q : ℚ)) ^ (r - 1 - i) := by
    rw [← mul_pow]; congr 1; ring
  rw [hneg]
  calc (-1 : ℚ) ^ (r - 1 - i) * (q : ℚ) ^ i * 2 ^ wE e (r - 1 - i)
      = (-1) ^ (r - 1 - i) * ((q : ℚ) ^ (r - 1) * (1 / (q : ℚ)) ^ (r - 1 - i))
          * 2 ^ wE e (r - 1 - i) := by rw [this]
    _ = _ := by ring

theorem chanRNeg_eval (q r : ℕ) (e : ℕ → ℕ) (hr : 1 ≤ r) (hq : q ≠ 0) :
    ((chanRNeg q r e : ℤ) : ℚ)
      = (-(q : ℚ)) ^ (r - 1) * Polynomial.aeval (-1 / (q : ℚ)) (wordPoly r e) := by
  have hq' : -(q : ℚ) ≠ 0 := by simpa using hq
  rw [aeval_wordPoly, Finset.mul_sum]
  unfold chanRNeg
  push_cast
  refine Finset.sum_congr rfl fun i hi => ?_
  have hlt := Finset.mem_range.mp hi
  have := pow_mul_one_div_pow (-(q : ℚ)) hq' (r - 1) i (by omega)
  have hneg : (-1 / (q : ℚ)) = 1 / (-(q : ℚ)) := by
    rw [neg_div, one_div, one_div, neg_inv]
  rw [hneg]
  calc (-(q : ℚ)) ^ i * 2 ^ wE e (r - 1 - i)
      = ((-(q : ℚ)) ^ (r - 1) * (1 / (-(q : ℚ))) ^ (r - 1 - i)) * 2 ^ wE e (r - 1 - i) := by
        rw [this]
    _ = _ := by ring

theorem chanR_three (r : ℕ) (e : ℕ → ℕ) : chanR 3 r e = (rho r e : ℤ) := by
  rw [chanR_eq_reflect]
  unfold rho
  push_cast
  rfl

theorem pointChannel_proof : pointChannel := by
  refine ⟨fun _ _ _ _ _ h => segment_tower h, fun q hq h3 r e hr => ?_, chanR_three⟩
  have hq0 : q ≠ 0 := by omega
  exact ⟨chanR_eval q r e hr hq0, chanRAlt_eval q r e hr hq0, chanRNeg_eval q r e hr hq0⟩


/-! ### Two-adic integers: divisibility, norms and valuations -/

theorem norm_le_two_pow_iff (y : ℤ_[2]) (n : ℕ) :
    ‖y‖ ≤ (1 / 2 : ℝ) ^ n ↔ (2 : ℤ_[2]) ^ n ∣ y := by
  have := PadicInt.norm_le_pow_iff_mem_span_pow (p := 2) y n
  rw [Ideal.mem_span_singleton] at this
  simpa [zpow_neg, inv_pow] using this

theorem two_pow_dvd_int_iff (n : ℕ) (k : ℤ) :
    (2 : ℤ_[2]) ^ n ∣ (k : ℤ_[2]) ↔ (2 : ℤ) ^ n ∣ k := by
  rw [← norm_le_two_pow_iff]
  have := PadicInt.norm_int_le_pow_iff_dvd (p := 2) (k := k) (n := n)
  simpa [zpow_neg, inv_pow] using this

theorem two_pow_dvd_iff_le_val (y : ℤ_[2]) (hy : y ≠ 0) (n : ℕ) :
    (2 : ℤ_[2]) ^ n ∣ y ↔ n ≤ y.valuation := by
  have := PadicInt.mem_span_pow_iff_le_valuation (p := 2) y hy n
  rw [Ideal.mem_span_singleton] at this
  simpa using this

theorem val_int (k : ℤ) (hk : k ≠ 0) : (k : ℤ_[2]).valuation = padicValInt 2 k := by
  have hk' : (k : ℤ_[2]) ≠ 0 := by exact_mod_cast hk
  have hdvd : (2 : ℤ) ^ padicValInt 2 k ∣ k := by
    simpa using padicValInt_dvd (p := 2) k
  apply le_antisymm
  · have h1 := (two_pow_dvd_iff_le_val _ hk' _).mpr le_rfl
    rw [two_pow_dvd_int_iff] at h1
    have := (padicValInt_dvd_iff (p := 2) _ k).mp (by simpa using h1)
    rcases this with h0 | h0
    · exact absurd h0 hk
    · exact h0
  · rw [← two_pow_dvd_iff_le_val _ hk', two_pow_dvd_int_iff]
    exact hdvd
theorem norm_nat_odd {q : ℕ} (hq : Odd q) : ‖(q : ℤ_[2])‖ = 1 := by
  apply le_antisymm (PadicInt.norm_le_one _)
  by_contra hlt
  rw [not_le, PadicInt.norm_lt_one_iff_dvd] at hlt
  have h2 : (2 : ℤ_[2]) ∣ ((q : ℤ) : ℤ_[2]) := by simpa using hlt
  have := (two_pow_dvd_int_iff 1 (q : ℤ)).mp (by simpa using h2)
  have h3 : (2 : ℤ) ∣ q := by simpa using this
  obtain ⟨k, hk⟩ := hq
  omega

theorem val_eq_of_norm_eq {a b : ℤ_[2]} (h : ‖a‖ = ‖b‖) : a.valuation = b.valuation := by
  by_cases ha : a = 0
  · subst ha
    have hb : b = 0 := by simpa using h.symm
    subst hb; rfl
  · have hb : b ≠ 0 := by
      rintro rfl
      exact ha (by simpa using h)
    rw [PadicInt.norm_eq_zpow_neg_valuation ha, PadicInt.norm_eq_zpow_neg_valuation hb] at h
    have h2 : (-(a.valuation : ℤ)) = -(b.valuation : ℤ) := by
      refine zpow_right_injective₀ (a := ((2 : ℕ) : ℝ)) (by norm_num) (by norm_num) ?_
      simpa using h
    omega

/-! ### The point -/

theorem q_mul_pt {q : ℕ} (hq : Odd q) (c : ℤ) : (q : ℤ_[2]) * pt q c = -(c : ℤ_[2]) := by
  unfold pt
  have := PadicInt.mul_inv (norm_nat_odd hq)
  calc (q : ℤ_[2]) * (-(c : ℤ_[2]) * PadicInt.inv (q : ℤ_[2]))
      = -(c : ℤ_[2]) * ((q : ℤ_[2]) * PadicInt.inv (q : ℤ_[2])) := by ring
    _ = -(c : ℤ_[2]) := by rw [this, mul_one]

theorem pt_coe {q : ℕ} (hq : Odd q) (c : ℤ) :
    ((pt q c : ℤ_[2]) : ℚ_[2]) = -(c : ℚ_[2]) / q := by
  have h := congrArg (fun z : ℤ_[2] => (z : ℚ_[2])) (q_mul_pt hq c)
  simp only [PadicInt.coe_mul, PadicInt.coe_neg] at h
  have hq0 : (q : ℚ_[2]) ≠ 0 := by
    have : q ≠ 0 := by rintro rfl; simp at hq
    exact_mod_cast this
  rw [eq_div_iff hq0]
  simpa [mul_comm] using h

theorem pt_neg (q : ℕ) (c : ℤ) : pt q (-c) = -pt q c := by
  unfold pt
  push_cast
  ring

theorem pt_inj {q q' : ℕ} (hq : Odd q) (hq' : Odd q') {c c' : ℤ}
    (h : pt q c = pt q' c') : c * q' = c' * q := by
  have h1 := q_mul_pt hq c
  have h2 := q_mul_pt hq' c'
  have h3 : ((c * q' : ℤ) : ℤ_[2]) = ((c' * q : ℤ) : ℤ_[2]) := by
    push_cast
    rw [h] at h1
    linear_combination (q' : ℤ_[2]) * h1 - (q : ℤ_[2]) * h2
  exact_mod_cast h3

theorem thePoint_proof : thePoint := by
  have h3 : Odd 3 := by decide
  have h5 : Odd 5 := by decide
  refine ⟨fun q c hf => q_mul_pt hf.odd c, ?_, ?_, ?_, ?_, ?_⟩
  · rw [pt_coe h3]; push_cast; ring
  · rw [pt_coe h3]; push_cast; ring
  · rw [pt_coe h5]; push_cast; ring
  · rw [pt_coe h5]; push_cast; ring
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
  · intro h
    have := pt_inj (by decide) (by decide) h
    omega

/-! ### The coordinate identity -/

theorem sub_pt_norm {q : ℕ} (hq : Odd q) (c : ℤ) (x : ℤ_[2]) :
    ‖x - pt q c‖ = ‖(q : ℤ_[2]) * x + (c : ℤ_[2])‖ := by
  have h : (q : ℤ_[2]) * x + (c : ℤ_[2]) = (q : ℤ_[2]) * (x - pt q c) := by
    linear_combination (q_mul_pt hq c)
  rw [h, norm_mul, norm_nat_odd hq, one_mul]

theorem coordinateIdentity_proof : coordinateIdentity := by
  intro q c hf
  refine ⟨fun x => ⟨sub_pt_norm hf.odd c x,
    val_eq_of_norm_eq (sub_pt_norm hf.odd c x)⟩, fun x hx => ?_⟩
  rw [val_eq_of_norm_eq (sub_pt_norm hf.odd c (x : ℤ_[2]))]
  have : (q : ℤ_[2]) * (x : ℤ_[2]) + (c : ℤ_[2]) = (((q : ℤ) * x + c : ℤ) : ℤ_[2]) := by
    push_cast; rfl
  rw [this, val_int _ (lin_ne_zero hf hx)]
  rfl

/-! ### The shell -/

theorem isUnit_int_iff (x : ℤ) : IsUnit (x : ℤ_[2]) ↔ Odd x := by
  rw [PadicInt.isUnit_iff]
  constructor
  · intro h
    by_contra hx
    rw [Int.not_odd_iff_even] at hx
    have h2 : (2 : ℤ) ∣ x := even_iff_two_dvd.mp hx
    have : ‖(x : ℤ_[2])‖ < 1 := by
      rw [PadicInt.norm_lt_one_iff_dvd]
      simpa using (two_pow_dvd_int_iff 1 x).mpr (by simpa using h2)
    linarith
  · intro hx
    apply le_antisymm (PadicInt.norm_le_one _)
    by_contra hlt
    rw [not_le, PadicInt.norm_lt_one_iff_dvd] at hlt
    have := (two_pow_dvd_int_iff 1 x).mp (by simpa using hlt)
    have h3 : (2 : ℤ) ∣ x := by simpa using this
    obtain ⟨k, hk⟩ := hx
    omega

theorem shell_int {q : ℕ} {a : ℤ} (hf : IsFamily q a) (x : ℤ) :
    (x : ℤ_[2]) ∈ shell q a ↔ Odd x ∧ letter q a x = 1 := by
  unfold shell
  show IsUnit (x : ℤ_[2]) ∧ _ ↔ _
  rw [isUnit_int_iff]
  constructor
  · rintro ⟨hx, hv⟩
    refine ⟨hx, ?_⟩
    have : (q : ℤ_[2]) * (x : ℤ_[2]) + (a : ℤ_[2]) = (((q : ℤ) * x + a : ℤ) : ℤ_[2]) := by
      push_cast; rfl
    rw [this, val_int _ (lin_ne_zero hf hx)] at hv
    exact hv
  · rintro ⟨hx, hv⟩
    refine ⟨hx, ?_⟩
    have : (q : ℤ_[2]) * (x : ℤ_[2]) + (a : ℤ_[2]) = (((q : ℤ) * x + a : ℤ) : ℤ_[2]) := by
      push_cast; rfl
    rw [this, val_int _ (lin_ne_zero hf hx)]
    exact hv

theorem letter_eq_one_iff {q : ℕ} {c : ℤ} (h : IsFamily q c) {x : ℤ} (hx : Odd x) :
    letter q c x = 1 ↔ (2 : ℤ) ∣ (q : ℤ) * x + c ∧ ¬ (4 : ℤ) ∣ (q : ℤ) * x + c := by
  have h1 := letter_ge_iff h hx 1
  have h2 := letter_ge_iff h hx 2
  have hp := letter_pos h hx
  simp only [pow_one] at h1
  norm_num at h2
  omega

theorem anchorsOnShell_proof : anchorsOnShell := by
  intro t w ht
  have hf : IsFamily 3 1 := ⟨by decide, le_rfl, Or.inl rfl⟩
  rw [shell_int hf]
  obtain ⟨s, rfl⟩ : ∃ s, t = s + 2 := ⟨t - 2, by omega⟩
  have hA : (2 : ℤ) ^ (s + 2) * (2 * (w : ℤ) + 1) = 4 * (2 ^ s * (2 * (w : ℤ) + 1)) := by ring
  rw [hA]
  generalize 2 ^ s * (2 * (w : ℤ) + 1) = A
  have hodd : Odd (4 * A - 1) := ⟨2 * A - 1, by ring⟩
  refine ⟨hodd, ?_⟩
  rw [letter_eq_one_iff hf hodd]
  push_cast
  omega

theorem val_eq_one_iff (y : ℤ_[2]) : y.valuation = 1 ↔ (2 : ℤ_[2]) ∣ y ∧ ¬ (4 : ℤ_[2]) ∣ y := by
  by_cases hy : y = 0
  · subst hy
    simp
  · have h1 := two_pow_dvd_iff_le_val y hy 1
    have h2 := two_pow_dvd_iff_le_val y hy 2
    norm_num at h1 h2
    rw [h1, h2]
    omega

theorem norm_half_iff (y : ℤ_[2]) : ‖y‖ = 1 / 2 ↔ y.valuation = 1 := by
  constructor
  · intro h
    have hy : y ≠ 0 := by
      rintro rfl
      simp at h
    rw [PadicInt.norm_eq_zpow_neg_valuation hy] at h
    have h2 : (-(y.valuation : ℤ)) = -1 := by
      refine zpow_right_injective₀ (a := ((2 : ℕ) : ℝ)) (by norm_num) (by norm_num) ?_
      simpa using h
    omega
  · intro h
    have hy : y ≠ 0 := by
      rintro rfl
      simp at h
    rw [PadicInt.norm_eq_zpow_neg_valuation hy, h]
    simp

/-- Reduction mod 4. -/
noncomputable def red4 : ℤ_[2] →+* ZMod (2 ^ 2) := PadicInt.toZModPow 2

theorem four_dvd_iff (y : ℤ_[2]) : (4 : ℤ_[2]) ∣ y ↔ red4 y = 0 := by
  rw [red4, ← RingHom.mem_ker, PadicInt.ker_toZModPow, Ideal.mem_span_singleton]
  norm_num

theorem red4_two_dvd {y : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ y) : red4 y = 0 ∨ red4 y = 2 := by
  obtain ⟨w, rfl⟩ := h
  rw [map_mul, map_ofNat]
  generalize red4 w = a
  revert a
  decide

theorem red4_four : red4 (4 : ℤ_[2]) = 0 := (four_dvd_iff 4).mp dvd_rfl

theorem shell_three :
    shell 3 1 = {x : ℤ_[2] | IsUnit x ∧ ∃ z : ℤ_[2], x = 3 + 4 * z} := by
  ext x
  show IsUnit x ∧ _ ↔ IsUnit x ∧ _
  refine and_congr_right fun _ => ?_
  rw [val_eq_one_iff]
  constructor
  · rintro ⟨h2, h4⟩
    have hf : red4 ((3 : ℕ) * x + ((1 : ℤ) : ℤ_[2])) = 2 := by
      rcases red4_two_dvd h2 with h | h
      · exact absurd ((four_dvd_iff _).mpr h) h4
      · exact h
    simp only [map_add, map_mul, map_natCast, Int.cast_one, map_one] at hf
    have hx : red4 x = 3 := by
      generalize red4 x = a at hf
      revert a
      decide
    have : (4 : ℤ_[2]) ∣ x - 3 := by
      rw [four_dvd_iff, map_sub, hx, map_ofNat]
      decide
    obtain ⟨z, hz⟩ := this
    exact ⟨z, by linear_combination hz⟩
  · rintro ⟨z, hz⟩
    refine ⟨⟨5 + 6 * z, by rw [hz]; push_cast; ring⟩, ?_⟩
    rw [four_dvd_iff]
    have hx : red4 x = 3 := by
      rw [hz, map_add, map_mul, red4_four, zero_mul, add_zero, map_ofNat]
    simp only [map_add, map_mul, map_natCast, Int.cast_one, map_one, hx]
    decide

theorem shell_one_eq {q : ℕ} (hq : Odd q) :
    shell q 1 = {x | IsUnit x ∧ ‖x - pt q 1‖ = 1 / 2} := by
  ext x
  show IsUnit x ∧ _ ↔ IsUnit x ∧ _
  refine and_congr_right fun _ => ?_
  rw [sub_pt_norm hq, norm_half_iff]

theorem shellDescription_proof : shellDescription :=
  ⟨fun _ hf => shell_one_eq hf.odd, shell_three⟩

/-! ### Pole separation -/

theorem norm_two_div_nat {q : ℕ} (hq : Odd q) : ‖(2 : ℚ_[2]) / q‖ = 1 / 2 := by
  have h2 : ‖(2 : ℚ_[2])‖ = 1 / 2 := by
    have := Padic.norm_p (p := 2)
    simpa using this
  have hq1 : ‖(q : ℚ_[2])‖ = 1 := by
    have := norm_nat_odd hq
    rw [PadicInt.norm_def] at this
    simpa using this
  rw [norm_div, h2, hq1]
  norm_num

theorem poleSeparation_proof : poleSeparation := by
  refine ⟨fun q hf => ⟨?_, norm_two_div_nat hf.odd⟩, ?_, ?_⟩
  · rw [pt_coe hf.odd, pt_coe hf.odd]
    have : -((1 : ℤ) : ℚ_[2]) / q - -(((-1 : ℤ)) : ℚ_[2]) / q = -((2 : ℚ_[2]) / q) := by
      push_cast; ring
    rw [this, norm_neg]
  · intro q c hf x hx
    rw [sub_pt_norm hf.odd, norm_half_iff, val_eq_one_iff] at hx
    obtain ⟨h2, h4⟩ := hx
    have hy : red4 ((q : ℤ_[2]) * x + (c : ℤ_[2])) = 2 := by
      rcases red4_two_dvd h2 with h | h
      · exact absurd ((four_dvd_iff _).mpr h) h4
      · exact h
    have hgoal : red4 ((q : ℤ_[2]) * x + ((-c : ℤ) : ℤ_[2])) = 0 := by
      rcases hf.sign with rfl | rfl
      · simp only [map_add, map_neg, map_one, Int.cast_one, Int.cast_neg] at hy ⊢
        generalize red4 ((q : ℤ_[2]) * x) = a at hy ⊢
        revert a
        decide
      · simp only [map_add, map_neg, map_one, Int.cast_one, Int.cast_neg, neg_neg] at hy ⊢
        generalize red4 ((q : ℤ_[2]) * x) = a at hy ⊢
        revert a
        decide
    rw [sub_pt_norm hf.odd, show (1 / 4 : ℝ) = (1 / 2) ^ 2 by norm_num, norm_le_two_pow_iff]
    rw [show (2 : ℤ_[2]) ^ 2 = 4 by norm_num]
    exact (four_dvd_iff _).mpr hgoal
  · intro q hf x hx
    obtain ⟨hodd, hl⟩ := (shell_int hf x).mp hx
    have h1 := (letter_eq_one_iff hf hodd).mp hl
    refine ⟨hl, ?_⟩
    have hf' : IsFamily q (-1) := hf.neg
    rw [letter_ge_iff hf' hodd]
    omega

theorem faceDisplacement_proof : faceDisplacement := by
  intro q c hf u z hz
  rw [pt_coe hf.odd]
  have hq0 : (q : ℚ_[2]) ≠ 0 := by
    have : q ≠ 0 := by have := hf.three_le; omega
    exact_mod_cast this
  subst hz
  push_cast
  field_simp
  ring

theorem faceRayAccumulation_pointwise : (∀ q c, IsFamily q c → ∀ (j : ℕ) (u : ℤ_[2]),
    (2 : ℤ_[2]) ^ j ∣ (q : ℤ_[2]) * u + (c : ℤ_[2]) ↔ (2 : ℤ_[2]) ^ j ∣ u - pt q c) ∧
  (∀ q c, IsFamily q c → ∀ (j : ℕ) (u : ℤ),
    j ≤ letter q c u ↔ (2 : ℤ_[2]) ^ j ∣ (u : ℤ_[2]) - pt q c) := by
  have key : ∀ q c, IsFamily q c → ∀ (j : ℕ) (u : ℤ_[2]),
      (2 : ℤ_[2]) ^ j ∣ (q : ℤ_[2]) * u + (c : ℤ_[2]) ↔ (2 : ℤ_[2]) ^ j ∣ u - pt q c := by
    intro q c hf j u
    have h : (q : ℤ_[2]) * u + (c : ℤ_[2]) = (q : ℤ_[2]) * (u - pt q c) := by
      linear_combination (q_mul_pt hf.odd c)
    have hu : IsUnit (q : ℤ_[2]) := PadicInt.isUnit_iff.mpr (norm_nat_odd hf.odd)
    rw [h]
    exact hu.dvd_mul_left
  refine ⟨key, fun q c hf j u => ?_⟩
  rw [letter_ge_iff' hf u j, ← two_pow_dvd_int_iff, ← key q c hf]
  push_cast
  rfl

theorem twin_letter {q : ℕ} (c x : ℤ) : letter q c (-x) = letter q (-c) x := by
  unfold letter padicValInt
  have : (q : ℤ) * -x + c = -((q : ℤ) * x + -c) := by ring
  rw [this, Int.natAbs_neg]

theorem twin_blockStep {q : ℕ} {c : ℤ} (x : ℤ) :
    -blockStep q c (-x) = blockStep q (-c) x := by
  unfold blockStep
  rw [twin_letter]
  have : (q : ℤ) * -x + c = -((q : ℤ) * x + -c) := by ring
  rw [this, Int.neg_ediv_of_dvd (pow_letter_dvd q (-c) x), neg_neg]

theorem twin_blockStep_neg {q : ℕ} {c : ℤ} (x : ℤ) :
    blockStep q (-c) (-x) = -blockStep q c x := by
  have := twin_blockStep (q := q) (c := c) (-x)
  rw [neg_neg] at this
  rw [← this]

theorem twinTransport_proof : twinTransport :=
  ⟨fun _ _ _ x _ => twin_blockStep x, fun q c _ => pt_neg q c,
    fun c x => by unfold sigma; push_cast; ring⟩

/-! ### The sigma ray -/

theorem sigma_sub_pt {c : ℤ} (x : ℤ_[2]) :
    sigma c x - pt 3 c = 4 * (x - pt 3 c) := by
  have h3 := q_mul_pt (q := 3) (by decide) c
  push_cast at h3
  unfold sigma
  linear_combination h3

theorem sigma_iter_sub_pt (c : ℤ) (N : ℕ) (x : ℤ_[2]) :
    (sigma c)^[N] x - pt 3 c = 4 ^ N * (x - pt 3 c) := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', sigma_sub_pt, ih]
    ring

theorem norm_four : ‖(4 : ℤ_[2])‖ = 1 / 4 := by
  have h2 : ‖(2 : ℤ_[2])‖ = 1 / 2 := by
    have := PadicInt.norm_p (p := 2)
    simpa using this
  have : (4 : ℤ_[2]) = 2 ^ 2 := by norm_num
  rw [this, norm_pow, h2]
  norm_num

theorem sigma_int_iter (c : ℤ) (N : ℕ) (x : ℤ) :
    3 * (sigma c)^[N] x + c = 4 ^ N * (3 * x + c) := by
  induction N with
  | zero => simp
  | succ n ih =>
    have hs : sigma c ((sigma c)^[n] x) = 4 * (sigma c)^[n] x + c := rfl
    rw [Function.iterate_succ_apply', hs]
    linear_combination 4 * ih

theorem padicValInt_four_pow_mul (N : ℕ) {m : ℤ} (hm : m ≠ 0) :
    padicValInt 2 (4 ^ N * m) = 2 * N + padicValInt 2 m := by
  have h4 : padicValInt 2 ((4 : ℤ) ^ N) = 2 * N := by
    unfold padicValInt
    have : ((4 : ℤ) ^ N).natAbs = 2 ^ (2 * N) := by
      rw [Int.natAbs_pow, pow_mul]; norm_num
    rw [this, padicValNat.prime_pow]
  rw [padicValInt.mul (pow_ne_zero _ (by norm_num)) hm, h4]

theorem faceSigmaRay_proof : faceSigmaRay := by
  intro c hc
  refine ⟨sigma_iter_sub_pt c, fun N x => ?_, fun x => ?_, fun N x => ?_⟩
  · rw [sigma_iter_sub_pt, norm_mul, norm_pow, norm_four]
  · rw [tendsto_iff_norm_sub_tendsto_zero]
    have h : ∀ N : ℕ, ‖(sigma c)^[N] x - pt 3 c‖ = (1 / 4 : ℝ) ^ N * ‖x - pt 3 c‖ := by
      intro N
      rw [sigma_iter_sub_pt, norm_mul, norm_pow, norm_four]
    simp only [h]
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (r := (1 / 4 : ℝ)) (by norm_num)
      (by norm_num)).mul_const ‖x - pt 3 c‖
  · rw [sigma_int_iter, padicValInt_four_pow_mul]
    rcases hc with rfl | rfl <;> omega

/-! ### Selector adjudication: the order laws and the flip -/

theorem letter_flip_on_shell {q : ℕ} (hf : IsFamily q 1) {x : ℤ}
    (hx : (x : ℤ_[2]) ∈ shell q 1) : letter q 1 x = 1 ∧ 2 ≤ letter q (-1) x := by
  obtain ⟨hodd, hl⟩ := (shell_int hf x).mp hx
  have h1 := (letter_eq_one_iff hf hodd).mp hl
  refine ⟨hl, ?_⟩
  rw [letter_ge_iff hf.neg hodd]
  omega

theorem ascend_letter_one {q : ℕ} {c : ℤ} (hf : IsFamily q c) {x : ℤ} (hx3 : 3 ≤ x)
    (hl : letter q c x = 1) : x < blockStep q c x := by
  have h := pow_letter_mul_blockStep q c x
  rw [hl, pow_one] at h
  have hq : (3 : ℤ) ≤ q := by exact_mod_cast hf.three_le
  have hc : -1 ≤ c := by rcases hf.sign with rfl | rfl <;> norm_num
  nlinarith

theorem descend_letter_ge_two {c : ℤ} (hf : IsFamily 3 c) {x : ℤ} (hx1 : 1 < x)
    (hl : 2 ≤ letter 3 c x) : blockStep 3 c x < x := by
  have h := pow_letter_mul_blockStep 3 c x
  have hc : c ≤ 1 := by rcases hf.sign with rfl | rfl <;> norm_num
  have hc' : -1 ≤ c := by rcases hf.sign with rfl | rfl <;> norm_num
  have h4 : (4 : ℤ) ≤ 2 ^ letter 3 c x := by
    calc (4 : ℤ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ letter 3 c x := pow_le_pow_right₀ (by norm_num) hl
  have hpos : 0 < 2 ^ letter 3 c x * blockStep 3 c x := by
    push_cast at h
    rw [h]
    omega
  have hb : 0 < blockStep 3 c x := by
    by_contra hb
    rw [not_lt] at hb
    have : 2 ^ letter 3 c x * blockStep 3 c x ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by positivity) hb
    omega
  push_cast at h
  nlinarith

theorem witness_five_mul {q : ℕ} (hf : IsFamily q 1) (h5 : 5 ≤ q) :
    0 < (5 * q : ℤ) ∧ ((5 * q : ℤ) : ℤ_[2]) ∈ shell q 1 ∧ letter q (-1) (5 * q) = 2 ∧
      (5 * q : ℤ) < blockStep q (-1) (5 * q) := by
  obtain ⟨m, hm⟩ := hf.odd
  have hq : (q : ℤ) = 2 * m + 1 := by exact_mod_cast hm
  have hodd : Odd (5 * (q : ℤ)) := ⟨5 * m + 2, by rw [hq]; ring⟩
  have e1 : (q : ℤ) * (5 * q) + 1 = 4 * (5 * ((m : ℤ) * m) + 5 * m + 1) + 2 := by rw [hq]; ring
  have e2 : (q : ℤ) * (5 * q) + -1 = 4 * (5 * ((m : ℤ) * m + m) + 1) := by rw [hq]; ring
  have hev : Even ((m : ℤ) * m + m) := by
    have := Int.even_mul_succ_self (m : ℤ)
    simpa [mul_add, mul_one] using this
  obtain ⟨t, ht⟩ := hev
  have hl1 : letter q 1 (5 * q) = 1 := by
    rw [letter_eq_one_iff hf hodd]
    omega
  have hl2 : letter q (-1) (5 * q) = 2 := by
    have hf' : IsFamily q (-1) := hf.neg
    have a2 := letter_ge_iff hf' hodd 2
    have a3 := letter_ge_iff hf' hodd 3
    norm_num at a2 a3
    have : (4 : ℤ) ∣ (q : ℤ) * (5 * q) + -1 := ⟨_, e2⟩
    have : ¬ (8 : ℤ) ∣ (q : ℤ) * (5 * q) + -1 := by omega
    omega
  refine ⟨by positivity, (shell_int hf _).mpr ⟨hodd, hl1⟩, hl2, ?_⟩
  have h := pow_letter_mul_blockStep q (-1) (5 * q)
  rw [hl2] at h
  have hq5 : (5 : ℤ) ≤ q := by exact_mod_cast h5
  nlinarith

theorem selectorOrderLaws_proof : selectorOrderLaws := by
  refine ⟨fun q c hf x hx3 _ hl => ascend_letter_one hf hx3 hl,
    fun c hc x hx1 _ hl => ?_, fun q hf => ?_, fun q hf h5 => ?_⟩
  · exact descend_letter_ge_two ⟨by decide, le_rfl, hc⟩ hx1 hl
  · constructor
    · intro h
      by_contra hq
      have h5 : 5 ≤ q := by
        have := hf.three_le
        obtain ⟨m, hm⟩ := hf.odd
        omega
      obtain ⟨hx0, hxs, hl2, hlt⟩ := witness_five_mul hf h5
      have := (h _ hx0 hxs).2
      omega
    · intro hq x hx0 hxs
      have h3 : q = 3 := by
        have := hf.three_le
        omega
      subst h3
      obtain ⟨hodd, hl⟩ := (shell_int hf x).mp hxs
      have h1 := (letter_eq_one_iff hf hodd).mp hl
      have hx3 : 3 ≤ x := by omega
      refine ⟨ascend_letter_one hf hx3 hl, ?_⟩
      exact descend_letter_ge_two hf.neg (by omega) (letter_flip_on_shell hf hxs).2
  · have := witness_five_mul hf h5
    exact ⟨_, this⟩

/-! ### The mirror anchoring -/

theorem val_neg (y : ℤ_[2]) : (-y).valuation = y.valuation :=
  val_eq_of_norm_eq (norm_neg y)

theorem shell_neg {q : ℕ} (x : ℤ_[2]) : x ∈ shell q 1 ↔ -x ∈ shell q (-1) := by
  show IsUnit x ∧ _ ↔ IsUnit (-x) ∧ _
  refine and_congr (by simp) ?_
  have : (q : ℤ_[2]) * -x + ((-1 : ℤ) : ℤ_[2]) = -((q : ℤ_[2]) * x + ((1 : ℤ) : ℤ_[2])) := by
    push_cast; ring
  rw [this, val_neg]

theorem letter_three_one_one : letter 3 1 1 = 2 := by
  have hf : IsFamily 3 1 := ⟨by decide, le_rfl, Or.inl rfl⟩
  have a2 := letter_ge_iff' hf 1 2
  have a3 := letter_ge_iff' hf 1 3
  norm_num at a2 a3
  omega

theorem letter_three_neg_one_one : letter 3 (-1) 1 = 1 := by
  have hf : IsFamily 3 (-1) := ⟨by decide, le_rfl, Or.inr rfl⟩
  have a1 := letter_ge_iff' hf 1 1
  have a2 := letter_ge_iff' hf 1 2
  norm_num at a1 a2
  omega

theorem mirrorAnchoring_proof : mirrorAnchoring := by
  have hf1 : IsFamily 3 1 := ⟨by decide, le_rfl, Or.inl rfl⟩
  have hf2 : IsFamily 3 (-1) := ⟨by decide, le_rfl, Or.inr rfl⟩
  refine ⟨fun x hx1 hx => ?_, ⟨?_, ?_, ?_⟩, fun q hf x => shell_neg x⟩
  · obtain ⟨hodd, hl⟩ := (shell_int hf2 x).mp hx
    have h1 := (letter_eq_one_iff hf2 hodd).mp hl
    have h4 : 2 ≤ letter 3 1 x := by
      rw [letter_ge_iff hf1 hodd]
      norm_num
      omega
    exact ⟨hl, ascend_letter_one hf2 (by obtain ⟨k, hk⟩ := hodd; omega) hl, h4,
      descend_letter_ge_two hf1 hx1 h4⟩
  · have : ((1 : ℤ) : ℤ_[2]) ∈ shell 3 (-1) :=
      (shell_int hf2 1).mpr ⟨odd_one, letter_three_neg_one_one⟩
    simpa using this
  · unfold blockStep
    rw [letter_three_one_one]
    norm_num
  · unfold blockStep
    rw [letter_three_neg_one_one]
    norm_num

/-! ### Ray accumulation along a positive orbit -/

theorem collatzC_iter_pos {n₀ : ℕ} (h : 0 < n₀) (k : ℕ) : 0 < collatzC^[k] n₀ := by
  induction k with
  | zero => simpa using h
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    by_cases h2 : collatzC^[k] n₀ % 2 = 0
    · rw [collatzC_of_even h2]
      omega
    · rw [collatzC_of_odd (by omega)]
      omega

theorem collatzC_iter_halve (n₀ k : ℕ) :
    ∀ i : ℕ, 2 ^ i ∣ collatzC^[k] n₀ → collatzC^[k + i] n₀ = collatzC^[k] n₀ / 2 ^ i := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro h
    have h1 : 2 ^ i ∣ collatzC^[k] n₀ := (pow_dvd_pow 2 (Nat.le_succ i)).trans h
    have h2 : 2 ∣ collatzC^[k] n₀ / 2 ^ i := by
      apply Nat.dvd_div_of_mul_dvd
      rw [← pow_succ]
      exact h
    rw [← Nat.add_assoc, Function.iterate_succ_apply', ih h1, collatzC_of_even (by omega),
      Nat.div_div_eq_div_mul, ← pow_succ]

theorem orbit_halving_back (n₀ : ℕ) :
    ∀ k B : ℕ, 2 ^ B ∣ collatzC^[k] n₀ →
      (∃ u ∈ oddTerms n₀, B ≤ padicValNat 2 (3 * u + 1)) ∨ 2 ^ (B + k) ∣ n₀ := by
  intro k
  induction k with
  | zero => intro B h; right; simpa using h
  | succ k ih =>
    intro B h
    rw [Function.iterate_succ_apply'] at h
    by_cases hev : collatzC^[k] n₀ % 2 = 0
    · rw [collatzC_of_even hev] at h
      have h2 : 2 ^ (B + 1) ∣ collatzC^[k] n₀ := by
        have : collatzC^[k] n₀ = 2 * (collatzC^[k] n₀ / 2) := by omega
        rw [this, pow_succ, mul_comm]
        exact Nat.mul_dvd_mul_left 2 h
      rcases ih (B + 1) h2 with h3 | h3
      · obtain ⟨u, hu, hB⟩ := h3
        exact Or.inl ⟨u, hu, by omega⟩
      · right
        have : B + 1 + k = B + (k + 1) := by omega
        rwa [this] at h3
    · have hodd : collatzC^[k] n₀ % 2 = 1 := by omega
      rw [collatzC_of_odd hodd] at h
      left
      refine ⟨collatzC^[k] n₀, ⟨hodd, k, rfl⟩, ?_⟩
      exact (padicValNat_dvd_iff_le (by omega)).mp h

theorem unbounded_orbit_hits (n₀ : ℕ)
    (hU : ∀ B : ℕ, ∃ u ∈ oddTerms n₀, B ≤ padicValNat 2 (3 * u + 1)) (m B : ℕ) :
    ∃ k, m ≤ k ∧ 2 ^ B ∣ collatzC^[k] n₀ := by
  obtain ⟨u, ⟨hodd, j, rfl⟩, hB⟩ := hU (B + m)
  have h1 : collatzC^[j + 1] n₀ = 3 * collatzC^[j] n₀ + 1 := by
    rw [Function.iterate_succ_apply', collatzC_of_odd hodd]
  have h2 : 2 ^ (B + m) ∣ collatzC^[j + 1] n₀ := by
    rw [h1]
    exact (padicValNat_dvd_iff_le (by omega)).mpr hB
  have h3 : 2 ^ m ∣ collatzC^[j + 1] n₀ :=
    (pow_dvd_pow 2 (Nat.le_add_left m B)).trans h2
  refine ⟨j + 1 + m, by omega, ?_⟩
  rw [collatzC_iter_halve n₀ (j + 1) m h3]
  apply Nat.dvd_div_of_mul_dvd
  rw [← pow_add, add_comm]
  exact h2

theorem zero_mem_closure_iff (n₀ m : ℕ) :
    (0 : ℤ_[2]) ∈ closure ((fun k : ℕ => ((collatzC^[k] n₀ : ℕ) : ℤ_[2])) '' Set.Ici m) ↔
      ∀ B : ℕ, ∃ k, m ≤ k ∧ 2 ^ B ∣ collatzC^[k] n₀ := by
  have hdvd : ∀ (B k : ℕ), ‖((collatzC^[k] n₀ : ℕ) : ℤ_[2])‖ ≤ (1 / 2 : ℝ) ^ B ↔
      2 ^ B ∣ collatzC^[k] n₀ := by
    intro B k
    rw [norm_le_two_pow_iff]
    have := two_pow_dvd_int_iff B ((collatzC^[k] n₀ : ℕ) : ℤ)
    simp only [Int.cast_natCast] at this
    rw [this]
    exact_mod_cast Iff.rfl
  rw [Metric.mem_closure_iff]
  constructor
  · intro h B
    obtain ⟨b, ⟨k, hk, rfl⟩, hb⟩ := h ((1 / 2 : ℝ) ^ B) (by positivity)
    refine ⟨k, hk, (hdvd B k).mp ?_⟩
    rw [dist_eq_norm, zero_sub, norm_neg] at hb
    exact hb.le
  · intro h ε hε
    obtain ⟨B, hB⟩ := exists_pow_lt_of_lt_one hε (by norm_num : (1 / 2 : ℝ) < 1)
    obtain ⟨k, hk, hk2⟩ := h B
    refine ⟨_, ⟨k, hk, rfl⟩, ?_⟩
    rw [dist_eq_norm, zero_sub, norm_neg]
    exact lt_of_le_of_lt ((hdvd B k).mpr hk2) hB

theorem unbounded_iff_zero_mem {n₀ : ℕ} (h0 : 0 < n₀) :
    (∀ B : ℕ, ∃ u ∈ oddTerms n₀, B ≤ padicValNat 2 (3 * u + 1)) ↔ (0 : ℤ_[2]) ∈ omegaSet n₀ := by
  unfold omegaSet
  rw [Set.mem_iInter]
  constructor
  · intro hU m
    rw [zero_mem_closure_iff]
    exact unbounded_orbit_hits n₀ hU m
  · intro h B
    have := (zero_mem_closure_iff n₀ n₀).mp (h n₀) B
    obtain ⟨k, hk, hdvd⟩ := this
    rcases orbit_halving_back n₀ k B hdvd with h1 | h1
    · exact h1
    · exfalso
      have h2 := Nat.le_of_dvd h0 h1
      have h3 : n₀ < 2 ^ n₀ := Nat.lt_two_pow_self
      have h4 : 2 ^ n₀ ≤ 2 ^ (B + k) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega

theorem letter_nat (u : ℕ) : letter 3 1 (u : ℤ) = padicValNat 2 (3 * u + 1) := by
  unfold letter
  have : ((3 : ℕ) : ℤ) * (u : ℤ) + 1 = ((3 * u + 1 : ℕ) : ℤ) := by push_cast; ring
  rw [this, padicValInt.of_nat]

theorem accPt_iff_unbounded (n₀ : ℕ) :
    AccPt (pt 3 1) (Filter.principal ((fun u : ℕ => (u : ℤ_[2])) '' oddTerms n₀)) ↔
      ∀ B : ℕ, ∃ u ∈ oddTerms n₀, B ≤ padicValNat 2 (3 * u + 1) := by
  have hf : IsFamily 3 1 := ⟨by decide, le_rfl, Or.inl rfl⟩
  have key : ∀ (B u : ℕ), B ≤ padicValNat 2 (3 * u + 1) ↔
      ‖(u : ℤ_[2]) - pt 3 1‖ ≤ (1 / 2 : ℝ) ^ B := by
    intro B u
    rw [norm_le_two_pow_iff, ← letter_nat, faceRayAccumulation_pointwise.2 3 1 hf B (u : ℤ)]
    simp
  rw [accPt_iff_nhds]
  constructor
  · intro h B
    obtain ⟨y, ⟨hyU, u, hu, rfl⟩, -⟩ :=
      h (Metric.closedBall (pt 3 1) ((1 / 2 : ℝ) ^ B))
        (Metric.closedBall_mem_nhds _ (by positivity))
    refine ⟨u, hu, (key B u).mpr ?_⟩
    rw [Metric.mem_closedBall, dist_eq_norm] at hyU
    exact hyU
  · intro h U hU
    obtain ⟨ε, hε, hball⟩ := Metric.mem_nhds_iff.mp hU
    obtain ⟨B, hB⟩ := exists_pow_lt_of_lt_one hε (by norm_num : (1 / 2 : ℝ) < 1)
    obtain ⟨u, hu, hBu⟩ := h B
    refine ⟨(u : ℤ_[2]), ⟨hball ?_, u, hu, rfl⟩, ?_⟩
    · rw [Metric.mem_ball, dist_eq_norm]
      exact lt_of_le_of_lt ((key B u).mp hBu) hB
    · intro hup
      have h3 := q_mul_pt (q := 3) (by decide) 1
      rw [← hup] at h3
      have : ((3 * (u : ℤ) : ℤ) : ℤ_[2]) = ((-1 : ℤ) : ℤ_[2]) := by
        push_cast at h3 ⊢
        exact h3
      have := Int.cast_injective this
      omega

theorem faceRayAccumulation_proof : faceRayAccumulation := by
  refine ⟨faceRayAccumulation_pointwise.1, faceRayAccumulation_pointwise.2,
    fun n₀ h0 => ⟨accPt_iff_unbounded n₀, unbounded_iff_zero_mem h0⟩⟩

/-! ### The anchor-product law -/

theorem barQ_zero (q : ℕ) : barQ q 0 = 0 := by simp [barQ]

theorem barQ_succ (q r : ℕ) : barQ q (r + 1) = (q : ℤ) ^ r + 2 * barQ q r := by
  unfold barQ
  rw [Finset.sum_range_succ', Finset.mul_sum]
  simp only [Nat.sub_zero, pow_zero, mul_one, add_comm]
  congr 1
  refine Finset.sum_congr rfl fun i hi => ?_
  have hlt := Finset.mem_range.mp hi
  have : r + 1 - 1 - (i + 1) = r - 1 - i := by omega
  rw [this, pow_succ]
  ring

theorem barQ_mul (q r : ℕ) : ((q : ℤ) - 2) * barQ q r = (q : ℤ) ^ r - 2 ^ r := by
  induction r with
  | zero => simp [barQ_zero]
  | succ n ih =>
    rw [barQ_succ]
    linear_combination 2 * ih

theorem barQ_odd {q : ℕ} (hq : Odd q) {m : ℕ} (hm : 1 ≤ m) : Odd (barQ q m) := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  rw [barQ_succ]
  have : Odd ((q : ℤ) ^ n) := (Int.odd_coe_nat q |>.mpr hq).pow
  exact this.add_even (even_two_mul _)

/-- The numerators along the backward chain from `a`: after `m` steps of letter one
preceded by the last letter `k + 1`. -/
def chainNum (q : ℕ) (c a : ℤ) (k m : ℕ) : ℤ := a * 2 ^ (k + m) - c * barQ q m

theorem chainNum_succ (q : ℕ) (c a : ℤ) (k m : ℕ) :
    chainNum q c a k (m + 1) = 2 * chainNum q c a k m - c * (q : ℤ) ^ m := by
  unfold chainNum
  rw [barQ_succ]
  ring

theorem chainNum_odd {q : ℕ} {c : ℤ} (hq : Odd q) (hc : Odd c) (a : ℤ) (k : ℕ) {m : ℕ}
    (hm : 1 ≤ m) : Odd (chainNum q c a k m) := by
  unfold chainNum
  have h1 : Even (a * 2 ^ (k + m)) := by
    have : 2 ∣ (2 : ℤ) ^ (k + m) := dvd_pow_self 2 (by omega)
    exact even_iff_two_dvd.mpr (dvd_mul_of_dvd_right this a)
  exact h1.sub_odd (hc.mul (barQ_odd hq hm))

theorem coprime_two_odd {q : ℕ} (hq : Odd q) : Nat.Coprime 2 q := by
  rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
  obtain ⟨k, hk⟩ := hq
  omega

theorem coprime_self_add_two {m : ℕ} (hm : Odd m) : Nat.Coprime m (m + 2) := by
  have h1 : Nat.Coprime m 2 := (coprime_two_odd hm).symm
  unfold Nat.Coprime at h1 ⊢
  rw [add_comm, Nat.gcd_add_self_right]
  exact h1

theorem coprime_sub_two {q : ℕ} (hq : Odd q) (h3 : 3 ≤ q) : Nat.Coprime (q - 2) q := by
  have hq2 : Odd (q - 2) := by
    obtain ⟨k, hk⟩ := hq
    exact ⟨k - 1, by omega⟩
  have := coprime_self_add_two hq2
  rwa [Nat.sub_add_cancel (by omega)] at this

theorem isUnit_sub_two {q : ℕ} (hq : Odd q) (h3 : 3 ≤ q) (r : ℕ) :
    IsUnit ((q : ZMod (q ^ r)) - 2) := by
  have h := (ZMod.isUnit_iff_coprime (q - 2) (q ^ r)).mpr
    ((coprime_sub_two hq h3).pow_right r)
  rwa [Nat.cast_sub (by omega), Nat.cast_ofNat] at h

theorem isUnit_two_zmod {q : ℕ} (hq : Odd q) (r : ℕ) : IsUnit (2 : ZMod (q ^ r)) := by
  have h := (ZMod.isUnit_iff_coprime 2 (q ^ r)).mpr ((coprime_two_odd hq).pow_right r)
  simpa using h

theorem letter_blockStep_of {q : ℕ} {c : ℤ} (hf : IsFamily q c) {x b : ℤ} {e : ℕ}
    (hb : Odd b) (h : (q : ℤ) * x + c = 2 ^ e * b) :
    letter q c x = e ∧ blockStep q c x = b := by
  have hl : letter q c x = e := by
    apply le_antisymm
    · by_contra hlt
      rw [not_le] at hlt
      have h1 := (letter_ge_iff' hf x (e + 1)).mp hlt
      rw [h, pow_succ] at h1
      have h2 : (2 : ℤ) ∣ b := (mul_dvd_mul_iff_left (pow_ne_zero e (by norm_num))).mp h1
      obtain ⟨k, hk⟩ := hb
      omega
    · exact (letter_ge_iff' hf x e).mpr ⟨b, h⟩
  refine ⟨hl, ?_⟩
  have := pow_letter_mul_blockStep q c x
  rw [hl, h] at this
  exact mul_left_cancel₀ (pow_ne_zero _ (by norm_num)) this

theorem isCoprime_pow_two {q : ℕ} (hq : Odd q) (m : ℕ) : IsCoprime ((q : ℤ) ^ m) 2 := by
  have h : IsCoprime (q : ℤ) ((2 : ℕ) : ℤ) :=
    Nat.isCoprime_iff_coprime.mpr (coprime_two_odd hq).symm
  have := h.pow_left (m := m)
  simpa using this

theorem isCoprime_pow_sub_two {q : ℕ} (hq : Odd q) (h3 : 3 ≤ q) (r : ℕ) :
    IsCoprime ((q : ℤ) ^ r) ((q : ℤ) - 2) := by
  have h : IsCoprime (q : ℤ) (((q - 2 : ℕ)) : ℤ) :=
    Nat.isCoprime_iff_coprime.mpr (coprime_sub_two hq h3).symm
  have := h.pow_left (m := r)
  rwa [Nat.cast_sub (by omega), Nat.cast_ofNat] at this

theorem chainNum_dvd_down {q : ℕ} (hq : Odd q) (c a : ℤ) (k r : ℕ)
    (h : (q : ℤ) ^ r ∣ chainNum q c a k r) :
    ∀ d, d ≤ r → (q : ℤ) ^ (r - d) ∣ chainNum q c a k (r - d) := by
  intro d
  induction d with
  | zero => intro _; simpa using h
  | succ d ih =>
    intro hd
    have h1 := ih (by omega)
    obtain ⟨m, hm⟩ : ∃ m, r - d = m + 1 := ⟨r - (d + 1), by omega⟩
    have hm' : r - (d + 1) = m := by omega
    rw [hm, chainNum_succ] at h1
    rw [hm']
    have h2 : (q : ℤ) ^ m ∣ 2 * chainNum q c a k m - c * (q : ℤ) ^ m :=
      (pow_dvd_pow _ (Nat.le_succ m)).trans h1
    have h3 : (q : ℤ) ^ m ∣ 2 * chainNum q c a k m := by
      have := dvd_add h2 (dvd_mul_left ((q : ℤ) ^ m) c)
      simpa using this
    exact (isCoprime_pow_two hq m).dvd_of_dvd_mul_left h3

/-- The explicit chain realizing the bar: values `chainNum / q^m`, ending at `a`. -/
def chainVal (q : ℕ) (c a : ℤ) (k r j : ℕ) : ℤ :=
  if j < r then chainNum q c a k (r - j) / (q : ℤ) ^ (r - j) else a

theorem barQ_one (q : ℕ) : barQ q 1 = 1 := by
  rw [barQ_succ, barQ_zero]; simp

theorem bar_attained_of {q : ℕ} {c a : ℤ} (hf : IsFamily q c) (ha : a = 1 ∨ a = -1)
    {r : ℕ} (k : ℕ)
    (hdvd : (q : ℤ) ^ r ∣ chainNum q c a k r) :
    ∃ v : ℕ → ℤ, IntoChain q c a r v ∧ chanR q r (segWord q c v) = barQ q r := by
  have hdown := chainNum_dvd_down hf.odd c a k r hdvd
  have hdown' : ∀ m, m ≤ r → (q : ℤ) ^ m ∣ chainNum q c a k m := by
    intro m hm
    have := hdown (r - m) (by omega)
    rwa [show r - (r - m) = m by omega] at this
  have hqodd : Odd (q : ℤ) := (Int.odd_coe_nat q).mpr hf.odd
  have hqne : ∀ m : ℕ, (q : ℤ) ^ m ≠ 0 := fun m => pow_ne_zero m (by
    have := hf.three_le
    have : (q : ℤ) ≠ 0 := by omega
    exact this)
  have haodd : Odd a := by rcases ha with rfl | rfl <;> decide
  have hcodd : Odd c := by rcases hf.sign with rfl | rfl <;> decide
  set v : ℕ → ℤ := chainVal q c a k r with hv
  have hmul : ∀ j, j < r → (q : ℤ) ^ (r - j) * v j = chainNum q c a k (r - j) := by
    intro j hj
    simp only [hv, chainVal, hj, ↓reduceIte]
    exact Int.mul_ediv_cancel' (hdown' (r - j) (by omega))
  have hvr : v r = a := by simp [hv, chainVal]
  have hodd : ∀ j, j ≤ r → Odd (v j) := by
    intro j hj
    rcases Nat.lt_or_ge j r with hlt | hge
    · have h1 := hmul j hlt
      have h2 : Odd ((q : ℤ) ^ (r - j) * v j) := by
        rw [h1]; exact chainNum_odd hf.odd hcodd a k (by omega)
      exact (Int.odd_mul.mp h2).2
    · have : j = r := by omega
      rw [this, hvr]; exact haodd
  have hinfo : ∀ j, j < r →
      letter q c (v j) = (if j + 1 = r then k + 1 else 1) ∧ v (j + 1) = blockStep q c (v j) := by
    intro j hj
    by_cases hjr : j + 1 = r
    · have hv1 : v (j + 1) = a := by rw [hjr, hvr]
      have h1 := hmul j hj
      have hm : r - j = 1 := by omega
      rw [hm, pow_one, chainNum, barQ_one] at h1
      have h2 : (q : ℤ) * v j + c = 2 ^ (k + 1) * a := by
        rw [show k + 1 = k + 1 from rfl]
        linear_combination h1
      have := letter_blockStep_of hf haodd h2
      rw [hv1]
      refine ⟨?_, this.2.symm⟩
      simp [hjr, this.1]
    · have hj1 : j + 1 < r := by omega
      have h1 := hmul j hj
      have h2 := hmul (j + 1) hj1
      have hm : r - j = (r - (j + 1)) + 1 := by omega
      rw [hm, chainNum_succ] at h1
      rw [pow_succ] at h1
      have hodd1 : Odd (v (j + 1)) := hodd (j + 1) (by omega)
      have h3 : (q : ℤ) * v j + c = 2 ^ 1 * v (j + 1) := by
        apply mul_left_cancel₀ (hqne (r - (j + 1)))
        rw [← h2] at h1
        linear_combination h1
      have := letter_blockStep_of hf hodd1 h3
      refine ⟨?_, this.2.symm⟩
      simp [hjr, this.1]
  refine ⟨v, ⟨hodd, hvr, fun j hj => (hinfo j hj).2⟩, ?_⟩
  rw [chanR_eq_reflect]
  unfold barQ
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' := Finset.mem_range.mp hi
  have hwE : wE (segWord q c v) i = i := by
    unfold wE
    rw [Finset.sum_congr rfl (g := fun _ => 1)]
    · simp
    · intro j hj
      have hj' := Finset.mem_range.mp hj
      unfold segWord
      rw [(hinfo j (by omega)).1]
      simp [show ¬ (j + 1 = r) by omega]
  rw [hwE]

theorem wE_ge_of_letters {q : ℕ} {c a : ℤ} (hf : IsFamily q c) {r : ℕ} {v : ℕ → ℤ}
    (h : IntoChain q c a r v) : r ≤ wE (segWord q c v) r := by
  calc r = ∑ _j ∈ Finset.range r, 1 := by simp
    _ ≤ wE (segWord q c v) r := Finset.sum_le_sum fun j hj =>
        letter_pos hf (h.1 j (Finset.mem_range.mp hj).le)

theorem bar_attained_imp {q : ℕ} {c a : ℤ} (hf : IsFamily q c) (ha : a = 1 ∨ a = -1)
    {r : ℕ} {v : ℕ → ℤ} (hv : IntoChain q c a r v)
    (hbar : chanR q r (segWord q c v) = barQ q r) :
    -((c * a : ℤ) : ZMod (q ^ r)) * ((q : ZMod (q ^ r)) - 2)⁻¹ ∈
      Submonoid.powers (2 : ZMod (q ^ r)) := by
  rw [Submonoid.mem_powers_iff]
  have hE := wE_ge_of_letters hf hv
  obtain ⟨k, hk⟩ : ∃ k, wE (segWord q c v) r = r + k := ⟨wE (segWord q c v) r - r, by omega⟩
  have hm := tower_of_steps hv.step
  rw [hv.2.1, hbar, hk] at hm
  have hm' := congrArg (Int.cast : ℤ → ZMod (q ^ r)) hm
  push_cast at hm'
  have hq0 : (q : ZMod (q ^ r)) ^ r = 0 := by
    have := ZMod.natCast_self (q ^ r)
    push_cast at this
    exact this
  rw [hq0, zero_mul] at hm'
  have hB := congrArg (Int.cast : ℤ → ZMod (q ^ r)) (barQ_mul q r)
  push_cast at hB
  rw [hq0, zero_sub] at hB
  have hu := isUnit_sub_two hf.odd hf.three_le r
  have hu2 : IsUnit ((2 : ZMod (q ^ r)) ^ r) := (isUnit_two_zmod hf.odd r).pow r
  have haa : (a : ZMod (q ^ r)) * a = 1 := by
    rcases ha with rfl | rfl <;> simp
  have step1 : (2 : ZMod (q ^ r)) ^ r *
      ((a : ZMod (q ^ r)) * 2 ^ k * ((q : ZMod (q ^ r)) - 2) + c) = 0 := by
    linear_combination (-((q : ZMod (q ^ r)) - 2)) * hm' + (c : ZMod (q ^ r)) * hB
  have step2 := (hu2.mul_right_eq_zero).mp step1
  have step3 : (2 : ZMod (q ^ r)) ^ k * ((q : ZMod (q ^ r)) - 2) = -((c : ZMod (q ^ r)) * a) := by
    linear_combination (a : ZMod (q ^ r)) * step2 - (2 ^ k * ((q : ZMod (q ^ r)) - 2)) * haa
  refine ⟨k, ?_⟩
  have hinv := ZMod.mul_inv_of_unit _ hu
  push_cast
  calc (2 : ZMod (q ^ r)) ^ k
      = 2 ^ k * (((q : ZMod (q ^ r)) - 2) * ((q : ZMod (q ^ r)) - 2)⁻¹) := by rw [hinv, mul_one]
    _ = (2 ^ k * ((q : ZMod (q ^ r)) - 2)) * ((q : ZMod (q ^ r)) - 2)⁻¹ := by ring
    _ = _ := by rw [step3]

theorem bar_of_mem_powers {q : ℕ} {c a : ℤ} (hf : IsFamily q c) (ha : a = 1 ∨ a = -1)
    {r : ℕ}
    (hmem : -((c * a : ℤ) : ZMod (q ^ r)) * ((q : ZMod (q ^ r)) - 2)⁻¹ ∈
      Submonoid.powers (2 : ZMod (q ^ r))) :
    ∃ v : ℕ → ℤ, IntoChain q c a r v ∧ chanR q r (segWord q c v) = barQ q r := by
  rw [Submonoid.mem_powers_iff] at hmem
  obtain ⟨k, hk⟩ := hmem
  apply bar_attained_of hf ha k
  have hu := isUnit_sub_two hf.odd hf.three_le r
  have h1 : ((q : ZMod (q ^ r)) - 2) * 2 ^ k = -((c * a : ℤ) : ZMod (q ^ r)) := by
    have hinv := ZMod.mul_inv_of_unit _ hu
    rw [hk]
    calc ((q : ZMod (q ^ r)) - 2) * (-((c * a : ℤ) : ZMod (q ^ r)) * ((q : ZMod (q ^ r)) - 2)⁻¹)
        = -((c * a : ℤ) : ZMod (q ^ r)) * (((q : ZMod (q ^ r)) - 2) * ((q : ZMod (q ^ r)) - 2)⁻¹) := by
          ring
      _ = _ := by rw [hinv, mul_one]
  have h2 : ((((q : ℤ) - 2) * 2 ^ k + c * a : ℤ) : ZMod (q ^ r)) = 0 := by
    push_cast at h1 ⊢
    linear_combination h1
  have h3 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ (q ^ r)).mp h2
  obtain ⟨w, hw⟩ := h3
  push_cast at hw
  have haa : a * a = 1 := by rcases ha with rfl | rfl <;> norm_num
  have h4 : (q : ℤ) ^ r ∣ chainNum q c a k r * ((q : ℤ) - 2) := by
    refine ⟨a * 2 ^ r * w - c, ?_⟩
    unfold chainNum
    have hb := barQ_mul q r
    linear_combination (-c) * hb + (a * 2 ^ r) * hw - (c * 2 ^ r) * haa
  exact (isCoprime_pow_sub_two hf.odd hf.three_le r).dvd_of_dvd_mul_right h4

theorem into_neg {q : ℕ} {c a : ℤ} {r : ℕ} {v : ℕ → ℤ} (h : IntoChain q c a r v) :
    IntoChain q (-c) (-a) r (fun j => -v j) := by
  refine ⟨fun j hj => (h.1 j hj).neg, by simp [h.2.1], fun j hj => ?_⟩
  have := twin_blockStep (q := q) (c := c) (-v j)
  simp only [neg_neg] at this
  show -v (j + 1) = _
  rw [h.2.2 j hj, ← this]

theorem anchorProduct_proof : anchorProduct := by
  refine ⟨fun q c a hf ha r v hv => ?_, fun q c a hf ha r hr => ⟨?_, ?_⟩, fun q c a hf ha r v => ?_⟩
  · have := tower_of_steps hv.step
    rw [hv.2.1] at this
    linear_combination this
  · rintro ⟨v, hv, hbar⟩
    exact bar_attained_imp hf ha hv hbar
  · exact bar_of_mem_powers hf ha
  · refine ⟨⟨into_neg, fun h => ?_⟩, fun j => ?_⟩
    · have := into_neg h
      simpa using this
    · have := twin_letter (q := q) (-c) (v j)
      rw [neg_neg] at this
      exact this

theorem shell_neg_all {q : ℕ} (a : ℤ) (x : ℤ_[2]) : x ∈ shell q a ↔ -x ∈ shell q (-a) := by
  show IsUnit x ∧ _ ↔ IsUnit (-x) ∧ _
  refine and_congr (by simp) ?_
  have : (q : ℤ_[2]) * -x + ((-a : ℤ) : ℤ_[2]) = -((q : ℤ_[2]) * x + (a : ℤ_[2])) := by
    push_cast; ring
  rw [this, val_neg]

theorem anchoringCensus_proof : anchoringCensus := by
  have hf1 : IsFamily 3 1 := ⟨by decide, le_rfl, Or.inl rfl⟩
  have hf2 : IsFamily 3 (-1) := ⟨by decide, le_rfl, Or.inr rfl⟩
  refine ⟨fun a ha => ?_, fun q a hf c _ x => ⟨?_, twin_blockStep_neg x⟩⟩
  · rcases ha with rfl | rfl
    · refine ⟨fun x hx1 hx => ?_, 3, by norm_num, ?_⟩
      · obtain ⟨hodd, hl⟩ := (shell_int hf1 x).mp hx
        have h1 := (letter_eq_one_iff hf1 hodd).mp hl
        have hx3 : 3 ≤ x := by omega
        exact ⟨ascend_letter_one hf1 hx3 hl,
          descend_letter_ge_two hf2 hx1 (letter_flip_on_shell hf1 hx).2⟩
      · rw [shell_int hf1]
        refine ⟨by decide, ?_⟩
        rw [letter_eq_one_iff hf1 (by decide)]
        norm_num
    · refine ⟨fun x hx1 hx => ?_, 5, by norm_num, ?_⟩
      · obtain ⟨hodd, hl⟩ := (shell_int hf2 x).mp hx
        have h1 := (letter_eq_one_iff hf2 hodd).mp hl
        have h4 : 2 ≤ letter 3 1 x := by
          rw [letter_ge_iff hf1 hodd]
          norm_num
          omega
        have hx3 : 3 ≤ x := by obtain ⟨k, hk⟩ := hodd; omega
        simp only [neg_neg]
        exact ⟨ascend_letter_one hf2 hx3 hl, descend_letter_ge_two hf1 hx1 h4⟩
      · rw [shell_int hf2]
        refine ⟨by decide, ?_⟩
        rw [letter_eq_one_iff hf2 (by decide)]
        norm_num
  · have := shell_neg_all (q := q) a (x : ℤ_[2])
    simpa using this

theorem claim : statement :=
  ⟨blockStepConventions_proof, thePoint_proof, coordinateIdentity_proof,
    shellDescription_proof, poleSeparation_proof, anchorsOnShell_proof,
    faceDisplacement_proof, faceRayAccumulation_proof, closedChain_proof,
    faceSigmaRay_proof, pointChannel_proof, selectorOrderLaws_proof,
    mirrorAnchoring_proof, anchoringCensus_proof, anchorProduct_proof, twinTransport_proof⟩

end Collatz.L234
