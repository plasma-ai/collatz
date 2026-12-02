/-
Collatz/G2Divergence/L4762_MovingCentreEnvelope/Proof.lean -- proof of
claim L4762.

Wiki claim: wiki/theory/g2_divergence/L4762_moving_centre_envelope (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Centres and valuations: every centre is a 3-adic unit, so the final
  letter determines `v_3(2 c_w - 1)`, and the ultrametric inequality
  bounds each word ending in a nonselected letter by the empty word's
  value (`centre_props`, `centre_tag`, `v_three`, `value_empty`,
  `compare_tags`, `value_wrong`).
* Greedy recurrence: the greedy inverse leads to a smaller integer at
  least 4, so induction gives the recurrence and an attaining greedy
  suffix (`inverse_two`, `inverse_three`, `greedy_induction`, `best_eq`,
  `extend_best`, `recurrence_part`).
* Blocks and the logarithmic bound: appending a letter gives the
  accepted-block inequality, and along a greedy suffix the valuation rises
  by each letter's depth while `3^d u <= 2^(d+1) z` gives the logarithmic
  bound (`value_snoc`, `block_part`, `step_log`, `greedy_values`,
  `suffix_part`).
* Complete past: at zero penalty the depth-two map fixes `-4` and the
  depth-three gain exceeds the empty value, so iterating to the root gives
  the identity (`H_zero_step`, `root_exists`, `value_from_root`,
  `complete_part`).
-/
import Collatz.G2Divergence.L4762_MovingCentreEnvelope.Statement
import Mathlib.Data.List.Induction
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Collatz.L4762

namespace Collatz.L4762

private abbrev A (z : ℤ) := padicValInt 3 (z + 4)
private abbrev r (z : ℤ) := padicValInt 3 (2 * z - 1)

private def gain (τ : ℝ) (b : Bool) : ℝ :=
  (depth b : ℝ) - ((depth b : ℝ) + 1) * τ

private theorem centre_snoc (w : List Bool) (b : Bool) :
    centre (w ++ [b]) = f (depth b) (centre w) := by
  simp [centre, fWord, List.foldl_append]

private theorem time_snoc (w : List Bool) (b : Bool) :
    timeCost (w ++ [b]) = timeCost w + (depth b + 1) := by
  simp [timeCost]

private theorem odd_snoc (w : List Bool) (b : Bool) :
    oddCount (w ++ [b]) = oddCount w + depth b := by
  simp [oddCount]

private theorem v_two : padicValRat 3 2 = 0 := by decide +kernel
private theorem v_three : padicValRat 3 3 = 1 := by decide +kernel

private theorem v_scale (d t : ℕ) {x : ℚ} (hx : x ≠ 0) :
    padicValRat 3 (3 ^ d * x / 2 ^ t) = (d : ℤ) + padicValRat 3 x := by
  rw [padicValRat.div (mul_ne_zero (by positivity) hx) (by positivity),
    padicValRat.mul (by positivity) hx, padicValRat.pow, padicValRat.pow, v_two, v_three]
  ring

private theorem tag_f (b : Bool) (x : ℚ) :
    2 * f (depth b) x - 1 = 3 ^ depth b * x / 2 ^ depth b := by
  cases b <;> norm_num [depth, f] <;> ring

private theorem f_sub (b : Bool) (x y : ℚ) :
    f (depth b) x - f (depth b) y = 3 ^ depth b * (x - y) / 2 ^ (depth b + 1) := by
  cases b <;> norm_num [depth, f] <;> ring

private theorem v_zero_of_tag_pos {x : ℚ} (hx : x ≤ -4) (ht : 0 < padicValRat 3 (2*x-1)) :
    padicValRat 3 x = 0 := by
  have h := padicValRat.add_eq_of_lt (p := 3) (q := 1) (r := 2*x-1)
    (by linarith) (by norm_num) (by linarith) (by simpa using ht)
  rw [show 1 + (2*x-1) = 2*x by ring, padicValRat.mul (by norm_num) (by linarith),
    v_two, padicValRat.one, zero_add] at h
  exact h

private theorem centre_props (w : List Bool) : centre w ≤ -4 ∧ padicValRat 3 (centre w) = 0 := by
  induction w using List.reverseRecOn with
  | nil =>
    change (-4 : ℚ) ≤ -4 ∧ padicValRat 3 (-4) = 0
    exact ⟨le_rfl, by decide +kernel⟩
  | append_singleton w b ih =>
    rw [centre_snoc]
    have hc := ih.1
    have hf : f (depth b) (centre w) ≤ -4 := by
      cases b <;> norm_num [f, depth] <;> linarith
    refine ⟨hf, v_zero_of_tag_pos hf ?_⟩
    rw [tag_f, v_scale _ _ (by linarith), ih.2, add_zero]
    cases b <;> decide

private theorem centre_tag (w : List Bool) (b : Bool) :
    padicValRat 3 (2 * centre (w ++ [b]) - 1) = (depth b : ℤ) := by
  obtain ⟨hc, hv⟩ := centre_props w
  rw [centre_snoc, tag_f, v_scale _ _ (by linarith), hv, add_zero]

private theorem tag_int (z : ℤ) : padicValRat 3 (2*(z : ℚ)-1) = (r z : ℤ) := by
  rw [← padicValRat.of_int]
  push_cast
  rfl

private theorem v_empty (z : ℤ) : padicValRat 3 ((z : ℚ) - (-4)) = (A z : ℤ) := by
  rw [← padicValRat.of_int]
  push_cast
  rw [sub_neg_eq_add]

private theorem value_empty (τ : ℝ) (z : ℤ) :
    wordValue τ z [] = (A z : ℝ) := by
  change ((padicValRat 3 ((z : ℚ) - (-4)) : ℤ) : ℝ) - τ * (0 : ℕ) = _
  rw [v_empty]
  simp

-- Compare two points by comparing their images under x ↦ 2x-1.
private theorem compare_tags {x c : ℚ} (hx : 4 ≤ x) (hc : c ≤ -4) :
    min (padicValRat 3 (2*x-1)) (padicValRat 3 (2*c-1)) ≤ padicValRat 3 (x-c) ∧
      (padicValRat 3 (2*x-1) ≠ padicValRat 3 (2*c-1) → padicValRat 3 (x-c) = min (padicValRat 3 (2*x-1)) (padicValRat 3 (2*c-1))) := by
  have hn : (2*x-1) + -(2*c-1) ≠ 0 := by linarith
  have he : padicValRat 3 ((2*x-1) + -(2*c-1)) = padicValRat 3 (x-c) := by
    rw [show (2*x-1) + -(2*c-1) = 2*(x-c) by ring,
      padicValRat.mul (by norm_num) (by linarith), v_two, zero_add]
  have hl := padicValRat.min_le_padicValRat_add (p := 3) hn
  rw [he, padicValRat.neg] at hl
  refine ⟨hl, fun h ↦ ?_⟩
  have heq := padicValRat.add_eq_min (p := 3) hn (by linarith) (by linarith)
    (by rwa [padicValRat.neg])
  rwa [he, padicValRat.neg] at heq

private theorem base_info {z : ℤ} (hz : 4 ≤ z) :
    min (r z) 2 ≤ A z ∧ (r z ≠ 2 → A z = min (r z) 2) := by
  have h := compare_tags (c := -4) (x := (z : ℚ)) (by exact_mod_cast hz) le_rfl
  rw [tag_int, v_empty, show padicValRat 3 (2*(-4)-1) = 2 by decide +kernel] at h
  omega

private theorem value_wrong {τ : ℝ} (hτ : 0 ≤ τ) {z : ℤ} (hz : 4 ≤ z)
    (w : List Bool) (b : Bool) (hne : r z ≠ depth b) :
    wordValue τ z (w ++ [b]) ≤ (min (r z) (depth b) : ℕ) := by
  have h := (compare_tags (x := (z : ℚ)) (by exact_mod_cast hz)
    (centre_props (w ++ [b])).1).2
  rw [tag_int, centre_tag] at h
  have hv := h (by exact_mod_cast hne)
  unfold wordValue
  rw [hv, ← Nat.cast_min]
  rw [Int.cast_natCast]
  exact sub_le_self _ (mul_nonneg hτ (Nat.cast_nonneg _))

private theorem value_snoc (τ : ℝ) {x : ℚ} (hx : 4 ≤ x) (w : List Bool) (b : Bool) :
    wordValue τ (f (depth b) x) (w ++ [b]) = gain τ b + wordValue τ x w := by
  have hc := (centre_props w).1
  unfold wordValue gain
  rw [centre_snoc, f_sub, v_scale _ _ (by linarith), time_snoc]
  push_cast
  ring

private theorem step_map {b : Bool} {z u : ℤ} (hs : GStep b z u) :
    f (depth b) (u : ℚ) = (z : ℚ) := by
  rcases hs with ⟨rfl, _, hu⟩ | ⟨rfl, _, hu⟩ <;>
    rw [hu] <;> norm_num [depth, f] <;> ring

private theorem step_balance {b : Bool} {z u : ℤ} (hs : GStep b z u) :
    (3 : ℤ) ^ depth b * u + 2 ^ depth b = z * 2 ^ (depth b + 1) := by
  have h := step_map hs
  unfold f at h
  have e := (div_eq_iff (by positivity)).mp h
  exact_mod_cast e

private theorem step_bounds {b : Bool} {z u : ℤ} (hz : 4 ≤ z) (hs : GStep b z u) :
    4 ≤ u ∧ u < z := by
  have h := step_balance hs
  cases b <;> norm_num [depth] at h <;> omega

private theorem inverse_two {z : ℤ} (hr : r z = 2) : ∃ u, GStep false z u := by
  have hd : (9 : ℤ) ∣ 2*z-1 := (padicValInt_dvd_iff (p := 3) 2 _).2 (Or.inr hr.ge)
  obtain ⟨k, hk⟩ := hd
  refine ⟨4*k, Or.inl ⟨rfl, hr, ?_⟩⟩
  have hk' : 2*(z : ℚ)-1 = 9*(k : ℚ) := by exact_mod_cast hk
  rw [hk']
  push_cast
  ring

private theorem inverse_three {z : ℤ} (hr : 3 ≤ r z) : ∃ u, GStep true z u := by
  have hd : (27 : ℤ) ∣ 2*z-1 := (padicValInt_dvd_iff (p := 3) 3 _).2 (Or.inr hr)
  obtain ⟨k, hk⟩ := hd
  refine ⟨8*k, Or.inr ⟨rfl, hr, ?_⟩⟩
  have hk' : 2*(z : ℚ)-1 = 27*(k : ℚ) := by exact_mod_cast hk
  rw [hk']
  push_cast
  ring

private theorem greedy_induction {P : ℤ → Prop}
    (root : ∀ z, 4 ≤ z → r z < 2 → P z)
    (step : ∀ b z u, 4 ≤ z → GStep b z u → P u → P z)
    (z : ℤ) (hz : 4 ≤ z) : P z := by
  by_cases hr : r z < 2
  · exact root z hz hr
  have hi : ∃ b u, GStep b z u := by
    by_cases he : r z = 2
    · exact ⟨false, inverse_two he⟩
    · exact ⟨true, inverse_three (by omega : 3 ≤ r z)⟩
  obtain ⟨b, u, hs⟩ := hi
  obtain ⟨hu, hlt⟩ := step_bounds hz hs
  exact step b z u hz hs (greedy_induction root step u hu)
termination_by z.toNat
decreasing_by omega

private theorem greedy_snoc (w : List Bool) (b : Bool) (s z : ℤ) :
    IsGreedy (w ++ [b]) s z ↔ ∃ u, IsGreedy w s u ∧ GStep b z u := by
  induction w generalizing s with
  | nil => simp [IsGreedy]
  | cons a w ih =>
    constructor
    · rintro ⟨v, ha, h⟩
      obtain ⟨u, hw, hb⟩ := (ih v).1 h
      exact ⟨u, ⟨v, ha, hw⟩, hb⟩
    · rintro ⟨u, ⟨v, ha, hw⟩, hb⟩
      exact ⟨v, ha, (ih v).2 ⟨u, hw, hb⟩⟩

private theorem value_step (τ : ℝ) {b : Bool} {z u : ℤ} (hz : 4 ≤ z)
    (hs : GStep b z u) (w : List Bool) :
    wordValue τ z (w ++ [b]) = gain τ b + wordValue τ u w := by
  have hu := (step_bounds hz hs).1
  simpa only [step_map hs] using
    (value_snoc τ (x := (u : ℚ)) (by exact_mod_cast hu) w b)

-- A maximum together with a greedy suffix realizing it.
private def Best (τ : ℝ) (z : ℤ) (m : ℝ) : Prop :=
  (∀ w, wordValue τ z w ≤ m) ∧
    ∃ u w, IsGreedy w u z ∧ wordValue τ z w = m

private theorem best_eq {τ m : ℝ} {z : ℤ} (h : Best τ z m) : H τ z = m := by
  obtain ⟨hub, _, w, _, hw⟩ := h
  apply IsGreatest.csSup_eq
  exact ⟨⟨w, hw⟩, by rintro _ ⟨v, rfl⟩; exact hub v⟩

private theorem root_best {τ : ℝ} (hτ : 0 ≤ τ) {z : ℤ} (hz : 4 ≤ z) (hr : r z < 2) :
    Best τ z (A z) := by
  have ha : A z = r z := (base_info hz).2 (by omega) |>.trans (min_eq_left hr.le)
  refine ⟨?_, ⟨z, [], rfl, value_empty τ z⟩⟩
  intro w
  induction w using List.reverseRecOn with
  | nil => exact (value_empty τ z).le
  | append_singleton w b _ =>
    have hd : 2 ≤ depth b := by cases b <;> decide
    have hv := value_wrong hτ hz w b (by omega)
    rw [ha]
    exact hv.trans (by exact_mod_cast min_le_left (r z) (depth b))

private theorem other_le_base {τ : ℝ} (hτ : 0 ≤ τ) {z u : ℤ} (hz : 4 ≤ z)
    {b c : Bool} (hs : GStep b z u) (hne : c ≠ b) (w : List Bool) :
    wordValue τ z (w ++ [c]) ≤ (A z : ℝ) := by
  have h : r z ≠ depth c ∧ min (r z) (depth c) ≤ min (r z) 2 := by
    rcases hs with ⟨rfl, he, _⟩ | ⟨rfl, he, _⟩ <;>
      cases c <;> simp_all [depth, r]
    omega
  exact (value_wrong hτ hz w c h.1).trans (by exact_mod_cast h.2.trans (base_info hz).1)

private theorem extend_best {τ m : ℝ} (hτ : 0 ≤ τ) {z u : ℤ} (hz : 4 ≤ z)
    {b : Bool} (hs : GStep b z u) (hm : Best τ u m) :
    Best τ z (max (A z : ℝ) (gain τ b + m)) := by
  constructor
  · intro w
    induction w using List.reverseRecOn with
    | nil => rw [value_empty]; exact le_max_left _ _
    | append_singleton w c _ =>
      by_cases he : c = b
      · subst c
        rw [value_step τ hz hs]
        exact (add_le_add le_rfl (hm.1 w)).trans (le_max_right _ _)
      · exact (other_le_base hτ hz hs he w).trans (le_max_left _ _)
  · rcases le_total (A z : ℝ) (gain τ b + m) with h | h
    · obtain ⟨s, w, hg, hv⟩ := hm.2
      exact ⟨s, w ++ [b], (greedy_snoc ..).2 ⟨u, hg, hs⟩, by
        rw [value_step τ hz hs, hv, max_eq_right h]⟩
    · exact ⟨z, [], rfl, by rw [value_empty, max_eq_left h]⟩

private theorem best_H {τ : ℝ} (hτ : 0 ≤ τ) {z : ℤ} (hz : 4 ≤ z) : Best τ z (H τ z) := by
  apply greedy_induction (P := fun z ↦ Best τ z (H τ z)) _ _ z hz
  · intro v hv hr
    have h := root_best hτ hv hr
    rwa [best_eq h]
  · intro b v u hv hs hu
    have h := extend_best hτ hv hs hu
    rwa [best_eq h]

private theorem finite_part {τ : ℝ} (hτ : 0 ≤ τ) : finiteAttained τ := by
  intro z hz
  obtain ⟨hub, _, w, _, hw⟩ := best_H hτ hz
  exact ⟨⟨H τ z, by rintro _ ⟨v, rfl⟩; exact hub v⟩, ⟨w, hw⟩⟩

private theorem H_step {τ : ℝ} (hτ : 0 ≤ τ) {z u : ℤ} {b : Bool}
    (hz : 4 ≤ z) (hs : GStep b z u) :
    H τ z = max (A z : ℝ) (gain τ b + H τ u) :=
  best_eq (extend_best hτ hz hs (best_H hτ (step_bounds hz hs).1))

private theorem large_A {z : ℤ} (hz : 4 ≤ z) (hr : 3 ≤ r z) : A z = 2 :=
  ((base_info hz).2 (by omega)).trans (min_eq_right (by omega))

private theorem recurrence_part {τ : ℝ} (hτ : 0 ≤ τ) : recurrence τ := by
  intro z hz
  refine ⟨fun hr ↦ ⟨best_eq (root_best hτ hz hr), ?_⟩, ?_, ?_⟩
  · exact ((base_info hz).2 (ne_of_lt hr)).trans (min_eq_left hr.le)
  · intro hr
    obtain ⟨u, hs⟩ := inverse_two hr
    have he := H_step hτ hz hs
    rcases hs with ⟨_, _, hq⟩ | ⟨h, _, _⟩
    · norm_num [gain, depth, hq] at he ⊢
      exact he
    · contradiction
  · intro hr
    obtain ⟨u, hs⟩ := inverse_three hr
    have he := H_step hτ hz hs
    rcases hs with ⟨h, _, _⟩ | ⟨_, _, hq⟩
    · contradiction
    · norm_num [gain, depth, hq, large_A hz hr] at he ⊢
      exact he

private theorem block_part {τ : ℝ} (hτ : 0 ≤ τ) : blockInequality τ := by
  intro z d hz hd hy
  obtain ⟨x, hx, hx4, hdv⟩ := hz
  have hxz : x = z := by exact_mod_cast hx
  subst x
  obtain ⟨b, hb⟩ : ∃ b, depth b = d := by
    rcases hdv with h | h
    · exact ⟨false, by change 2 = d; omega⟩
    · exact ⟨true, by change 3 = d; omega⟩
  obtain ⟨y, hy, hy4, _⟩ := hy
  obtain ⟨_, w, _, hw⟩ := (best_H hτ hx4).2
  have hub := (best_H hτ hy4).1 (w ++ [b])
  rw [hy, ← hb, value_snoc τ (by exact_mod_cast hx4), hw] at hub
  rw [← hb]
  unfold gain at hub
  linarith only [hub]

private theorem empty_log {z : ℤ} (hz : 4 ≤ z) :
    (A z : ℝ) ≤ Real.logb 3 (2*(z : ℝ)) := by
  have hp := Int.le_of_dvd (show 0 < z+4 by omega) (padicValInt_dvd (p := 3) (z+4))
  have hi : (3 : ℤ) ^ A z ≤ 2*z := hp.trans (by omega)
  have h : (3 : ℝ) ^ A z ≤ 2*(z : ℝ) := by exact_mod_cast hi
  have hl := Real.logb_le_logb_of_le (b := 3) (by norm_num) (by positivity) h
  simpa only [Real.logb_pow, Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 3), mul_one] using hl

private theorem step_log {b : Bool} {z u : ℤ} (hz : 4 ≤ z) (hs : GStep b z u) :
    (depth b : ℝ) + Real.logb 3 (2*(u : ℝ)) ≤
      Real.logb 3 (2*(z : ℝ)) + Real.logb 3 2 * ((depth b : ℝ) + 1) := by
  have hu := (step_bounds hz hs).1
  have hu' : 0 < (u : ℝ) := by exact_mod_cast (show 0 < u by omega)
  have hz' : 0 < (z : ℝ) := by exact_mod_cast (show 0 < z by omega)
  have he : (3 : ℝ) ^ depth b * (u : ℝ) + 2 ^ depth b = (z : ℝ) * 2 ^ (depth b + 1) := by
    exact_mod_cast step_balance hs
  have h : (3 : ℝ) ^ depth b * (2*(u : ℝ)) ≤ 2 ^ (depth b + 1) * (2*(z : ℝ)) := by
    linarith only [he, show 0 ≤ (2 : ℝ) ^ depth b by positivity]
  have hl := Real.logb_le_logb_of_le (b := 3) (by norm_num) (by positivity) h
  rw [Real.logb_mul (by positivity : (3 : ℝ) ^ depth b ≠ 0) (by positivity),
    Real.logb_mul (by positivity : (2 : ℝ) ^ (depth b+1) ≠ 0) (by positivity),
    Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 3),
    mul_one] at hl
  push_cast at hl
  linarith only [hl]

private theorem greedy_values (τ : ℝ) {z u : ℤ} (w : List Bool) (hz : 4 ≤ z)
    (hg : IsGreedy w u z) :
    wordValue τ z w = (oddCount w : ℝ) + (A u : ℝ) - τ * (timeCost w : ℝ) ∧
    wordValue τ z w ≤ Real.logb 3 (2*(z : ℝ)) + (Real.logb 3 2 - τ) * (timeCost w : ℝ) := by
  induction w using List.reverseRecOn generalizing z with
  | nil =>
    change u = z at hg
    subst u
    simp [value_empty, oddCount, timeCost, empty_log hz]
  | append_singleton w b ih =>
    obtain ⟨v, hw, hs⟩ := (greedy_snoc ..).1 hg
    obtain ⟨he, hl⟩ := ih (step_bounds hz hs).1 hw
    have hstep := step_log hz hs
    rw [value_step τ hz hs, odd_snoc, time_snoc]
    push_cast
    unfold gain
    constructor
    · linarith only [he]
    · linarith only [hl, hstep]

private theorem suffix_part {τ : ℝ} (hτ : 0 ≤ τ) : greedySuffix τ := by
  refine ⟨fun _ hz ↦ (best_H hτ hz).2, ?_⟩
  intro z u w hz hg hw
  rw [← hw]
  exact greedy_values τ w hz hg

-- At zero penalty the depth-two branch can realize the empty value at z,
-- because it fixes the empty centre. The depth-three branch gains at least 3.
private theorem H_zero_step {z u : ℤ} {b : Bool} (hz : 4 ≤ z) (hs : GStep b z u) :
    H 0 z = (depth b : ℝ) + H 0 u := by
  have hm := H_step (τ := 0) le_rfl hz hs
  have hu := (best_H (τ := 0) le_rfl (step_bounds hz hs).1).1 []
  rw [value_empty] at hu
  have hle : (A z : ℝ) ≤ gain 0 b + H 0 u := by
    rcases hs with ⟨rfl, he, hq⟩ | ⟨rfl, he, hq⟩
    · have hs' : GStep false z u := Or.inl ⟨rfl, he, hq⟩
      have h := value_step 0 hz hs' []
      have hc : centre ([] ++ [false]) = -4 := by
        rw [centre_snoc]
        norm_num [centre, fWord, depth, f]
      unfold wordValue at h
      rw [hc, v_empty] at h
      change _ = gain 0 false + wordValue 0 u [] at h
      rw [value_empty] at h
      simp only [Int.cast_natCast, zero_mul, sub_zero] at h
      rw [h]
      exact add_le_add le_rfl hu
    · have ha := large_A hz he
      have ha0 : 0 ≤ (A u : ℝ) := Nat.cast_nonneg _
      rw [ha]
      norm_num [gain, depth]
      linarith only [hu, ha0]
  rw [hm, max_eq_right hle]
  simp [gain]

private theorem root_exists {z : ℤ} (hz : 4 ≤ z) :
    ∃ R w, IsGreedy w R z ∧ r R < 2 := by
  apply greedy_induction (P := fun v ↦ ∃ R w, IsGreedy w R v ∧ r R < 2) _ _ z hz
  · intro v _ hr
    exact ⟨v, [], rfl, hr⟩
  · rintro b v u _ hs ⟨R, w, hw, hr⟩
    exact ⟨R, w ++ [b], (greedy_snoc ..).2 ⟨u, hw, hs⟩, hr⟩

private theorem value_from_root {z R : ℤ} (w : List Bool) (hz : 4 ≤ z)
    (hg : IsGreedy w R z) (hr : r R < 2) : H 0 z = (oddCount w : ℝ) + (r R : ℝ) := by
  induction w using List.reverseRecOn generalizing z with
  | nil =>
    change R = z at hg
    subst z
    rw [best_eq (root_best (τ := 0) le_rfl hz hr),
      (base_info hz).2 (ne_of_lt hr), min_eq_left hr.le]
    simp [oddCount]
  | append_singleton w b ih =>
    obtain ⟨v, hw, hs⟩ := (greedy_snoc ..).1 hg
    rw [H_zero_step hz hs, ih (step_bounds hz hs).1 hw, odd_snoc]
    push_cast
    ring

private theorem complete_part : completePast := by
  intro z hz
  refine ⟨root_exists hz, ?_⟩
  intro R w hg hr
  exact ⟨by omega, value_from_root w hz hg hr⟩

/-- Claim L4762. -/
theorem claim : statement :=
  ⟨fun _ hτ ↦ ⟨Collatz.L4762.finite_part hτ, Collatz.L4762.recurrence_part hτ, Collatz.L4762.block_part hτ,
    Collatz.L4762.suffix_part hτ⟩, Collatz.L4762.complete_part⟩

end Collatz.L4762
