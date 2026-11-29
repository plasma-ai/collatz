/-
Collatz/ModelsComputation/L9893_CompleteWindowOddLift/Proof.lean -- proof of
claim L9893.

Wiki claim: wiki/theory/models_computation/L9893_complete_window_odd_lift (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Complete-window transport: a window of `m / 2` is the window of `m`
  when `m` is longer than the window (`win_half`); halving every
  ternary truncation deletes exactly the truncations of length
  `h + w - 1` (`histCount_sub_half`), of which there is at most one
  (`card_final_le_one`, successive positive truncations shrink by a
  factor three); at an odd source the truncations of `(3n+1)/2` are
  `(3n+1)/2` itself and the halved truncations of `n`
  (`histCount_odd`). This gives the deletion/insertion identity.
* Pair moments and peaks: the pair counts are natural
  (`Nat.cast_choose_two`) and monotone in the histogram, and on an
  even edge each histogram coordinate can only decrease.
* The exact odd-run clock: every `n ≥ 1` reaches an even orbit point
  (`exists_even_iterate`, induction on the 2-adic valuation of
  `n + 1`), the run length drops by one along an odd edge with the
  exit unchanged (`oddRunLength_odd`, `oddRunExit_odd`), and the
  exit is `1` or a positive even number.
* The reserve `R = S(E) + k` is nonnegative, clears with the same
  denominator, pays one at each odd edge, and pays an even edge
  exactly when `S(n) - S(E(n/2)) > k(n/2)`.
-/
import Mathlib
import Collatz.ModelsComputation.L9893_CompleteWindowOddLift.Statement

namespace Collatz.L9893

/-! ## Binary length and complete windows -/

theorem size_div_two (m : ℕ) : Nat.size (m / 2) = Nat.size m - 1 := by
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · simp
  have h1 : 2 ^ (Nat.size m - 1) ≤ m := Nat.lt_size.mp (by have := Nat.size_pos.mpr hm; omega)
  have h2 : m < 2 ^ Nat.size m := Nat.lt_size_self m
  apply le_antisymm
  · apply Nat.size_le.mpr
    have hs : 2 ^ Nat.size m = 2 * 2 ^ (Nat.size m - 1) := by
      have := Nat.size_pos.mpr hm
      rw [← pow_succ']; congr 1; omega
    rw [Nat.div_lt_iff_lt_mul (by norm_num)]
    omega
  · rcases Nat.eq_zero_or_pos (Nat.size m - 1) with h0 | h0
    · omega
    · have : Nat.size m - 1 - 1 < Nat.size (m / 2) := by
        apply Nat.lt_size.mpr
        rw [Nat.le_div_iff_mul_le (by norm_num)]
        have hs : 2 ^ (Nat.size m - 1) = 2 ^ (Nat.size m - 1 - 1) * 2 := by
          rw [← pow_succ]; congr 1; omega
        omega
      omega

/-- The complete window of `m` at position `h` (width `w`) is the word `s`. -/
abbrev Win (w s h m : ℕ) : Prop :=
  h + w - 1 ≤ Nat.size m ∧ (m / 2 ^ (Nat.size m - (h + w - 1))) % 2 ^ w = s

theorem not_win_zero {w s h : ℕ} (hw : 0 < h + w - 1) : ¬ Win w s h 0 := by
  simp [Win]
  omega

theorem win_half {w s h : ℕ} (hw : 0 < h + w - 1) (m : ℕ) :
    Win w s h (m / 2) ↔ Win w s h m ∧ h + w - 1 < Nat.size m := by
  unfold Win
  rw [size_div_two]
  constructor
  · rintro ⟨h1, h2⟩
    have h3 : Nat.size m - (h + w - 1) = (Nat.size m - 1 - (h + w - 1)) + 1 := by omega
    rw [Nat.div_div_eq_div_mul, ← pow_succ'] at h2
    refine ⟨⟨by omega, ?_⟩, by omega⟩
    rw [h3]; exact h2
  · rintro ⟨⟨h1, h2⟩, h3⟩
    have h3 : Nat.size m - (h + w - 1) = (Nat.size m - 1 - (h + w - 1)) + 1 := by omega
    refine ⟨by omega, ?_⟩
    rw [Nat.div_div_eq_div_mul, ← pow_succ']
    rw [h3] at h2; exact h2

/-! ## Counting over ternary truncations -/

/-- The number of exponents `b ≤ n` whose truncation `n / 3 ^ b` satisfies `P`. -/
def cnt (P : ℕ → Prop) [DecidablePred P] (n : ℕ) : ℕ :=
  ((Finset.range (n + 1)).filter fun b => P (n / 3 ^ b)).card

theorem cnt_ext (P : ℕ → Prop) [DecidablePred P] (hP : ¬ P 0) {x M : ℕ} (hM : x ≤ M) :
    ((Finset.range (M + 1)).filter fun b => P (x / 3 ^ b)).card = cnt P x := by
  unfold cnt
  congr 1
  ext b
  simp only [Finset.mem_filter, Finset.mem_range]
  constructor
  · rintro ⟨hb, hp⟩
    refine ⟨?_, hp⟩
    by_contra hbx
    have : x / 3 ^ b = 0 := Nat.div_eq_of_lt (lt_of_lt_of_le (by omega : x < b)
      (Nat.lt_pow_self (by norm_num : 1 < 3)).le)
    rw [this] at hp
    exact hP hp
  · rintro ⟨hb, hp⟩
    exact ⟨by omega, hp⟩

theorem card_filter_succ (p : ℕ → Prop) [DecidablePred p] (k : ℕ) :
    ((Finset.range (k + 1)).filter p).card =
      ((Finset.range k).filter fun c => p (c + 1)).card + (if p 0 then 1 else 0) := by
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ']

theorem histCount_eq (w s h n : ℕ) (hs : s < 2 ^ w) :
    histCount w ⟨s, hs⟩ h n = cnt (Win w s h) n := rfl

theorem trunc_half (n b : ℕ) : n / 2 / 3 ^ b = n / 3 ^ b / 2 := by
  rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, mul_comm]

/-- The count of halved truncations. -/
def halfCnt (w s h n : ℕ) : ℕ := cnt (fun x => Win w s h (x / 2)) n

theorem cnt_half (w s h n : ℕ) (hw : 0 < h + w - 1) :
    cnt (Win w s h) (n / 2) = halfCnt w s h n := by
  rw [← cnt_ext (Win w s h) (not_win_zero hw) (Nat.div_le_self n 2 : n / 2 ≤ n)]
  simp only [trunc_half]
  rfl

/-- The final-window predicate: length exactly `h + w - 1` and window `s`. -/
abbrev Fin' (w s h m : ℕ) : Prop :=
  Nat.size m = h + w - 1 ∧ m % 2 ^ w = s

theorem cnt_split (w s h n : ℕ) (hw : 0 < h + w - 1) :
    cnt (Win w s h) n = halfCnt w s h n +
      ((Finset.range (n + 1)).filter fun b => Fin' w s h (n / 3 ^ b)).card := by
  unfold cnt halfCnt cnt
  rw [← Finset.card_filter_add_card_filter_not
    (s := (Finset.range (n + 1)).filter fun b => Win w s h (n / 3 ^ b))
    (fun b => h + w - 1 < Nat.size (n / 3 ^ b))]
  congr 2
  · rw [Finset.filter_filter]
    apply Finset.filter_congr
    intro b _
    exact (win_half hw _).symm
  · rw [Finset.filter_filter]
    apply Finset.filter_congr
    intro b _
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩
      have h4 : Nat.size (n / 3 ^ b) = h + w - 1 := by omega
      refine ⟨h4, ?_⟩
      rw [h4, Nat.sub_self] at h2
      simpa using h2
    · rintro ⟨h1, h2⟩
      refine ⟨⟨by omega, ?_⟩, by omega⟩
      rw [h1, Nat.sub_self]
      simpa using h2

theorem size_third_lt {x : ℕ} (hx : 0 < x) : Nat.size (x / 3) < Nat.size x := by
  have h1 : x / 3 ≤ x / 2 := Nat.div_le_div_left (by norm_num) (by norm_num)
  have h2 := Nat.size_le_size h1
  rw [size_div_two] at h2
  have := Nat.size_pos.mpr hx
  omega

theorem fin_unique (w s h n : ℕ) (hw : 0 < h + w - 1) {b1 b2 : ℕ}
    (h1 : Fin' w s h (n / 3 ^ b1)) (h2 : Fin' w s h (n / 3 ^ b2)) : b1 = b2 := by
  have key : ∀ {c d : ℕ}, c < d → Nat.size (n / 3 ^ c) = h + w - 1 →
      Nat.size (n / 3 ^ d) = h + w - 1 → False := by
    intro c d hcd hc hd
    obtain ⟨e, rfl⟩ := Nat.exists_eq_add_of_lt hcd
    have hx : 0 < n / 3 ^ c := Nat.size_pos.mp (by omega)
    have h3 : n / 3 ^ (c + e + 1) ≤ n / 3 ^ c / 3 := by
      rw [Nat.div_div_eq_div_mul]
      apply Nat.div_le_div_left _ (by positivity)
      rw [← pow_succ]
      exact Nat.pow_le_pow_right (by norm_num) (by omega)
    have := Nat.size_le_size h3
    have := size_third_lt hx
    omega
  rcases lt_trichotomy b1 b2 with hlt | heq | hgt
  · exact (key hlt h1.1 h2.1).elim
  · exact heq
  · exact (key hgt h2.1 h1.1).elim

theorem card_final (w s h n : ℕ) (hw : 0 < h + w - 1) (hs : s < 2 ^ w) :
    ((Finset.range (n + 1)).filter fun b => Fin' w s h (n / 3 ^ b)).card =
      finalWindowIndicator w ⟨s, hs⟩ h n := by
  classical
  unfold finalWindowIndicator
  split_ifs with hex
  · rw [Finset.card_eq_one]
    obtain ⟨b, hb, hb2⟩ := hex
    refine ⟨b, ?_⟩
    ext c
    simp only [Finset.mem_filter, Finset.mem_singleton]
    constructor
    · rintro ⟨_, hc⟩
      exact fin_unique w s h n hw hc hb2
    · rintro rfl
      exact ⟨hb, hb2⟩
  · rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
    intro b hb hfb
    exact hex ⟨b, hb, hfb⟩

theorem trunc_odd {n : ℕ} (hn : n % 2 = 1) (c : ℕ) :
    (3 * n + 1) / 2 / 3 ^ (c + 1) = n / 3 ^ c / 2 := by
  have h3 : (3 * n + 1) / 2 / 3 = n / 2 := by omega
  have h4 : (3 * n + 1) / 2 / 3 ^ (c + 1) = (3 * n + 1) / 2 / 3 / 3 ^ c := by
    rw [pow_succ', Nat.div_div_eq_div_mul ((3 * n + 1) / 2) 3 (3 ^ c)]
  rw [h4, h3, trunc_half]

theorem cnt_odd (w s h n : ℕ) (hw : 0 < h + w - 1) (hn : n % 2 = 1) (hn1 : 1 < n) :
    cnt (Win w s h) ((3 * n + 1) / 2) =
      halfCnt w s h n + (if Win w s h ((3 * n + 1) / 2) then 1 else 0) := by
  unfold cnt
  rw [card_filter_succ]
  simp only [pow_zero, Nat.div_one]
  congr 1
  have hM : n ≤ (3 * n + 1) / 2 - 1 := by omega
  have hm : (3 * n + 1) / 2 - 1 + 1 = (3 * n + 1) / 2 := by omega
  have := cnt_ext (fun x => Win w s h (x / 2)) (by simpa using not_win_zero hw) hM
  rw [hm] at this
  unfold halfCnt
  rw [← this]
  congr 1
  ext c
  simp only [Finset.mem_filter]
  rw [trunc_odd hn]

theorem histCount_sub (w s h n : ℕ) (hw : 0 < h + w - 1) (hs : s < 2 ^ w) :
    cnt (Win w s h) n = halfCnt w s h n + finalWindowIndicator w ⟨s, hs⟩ h n := by
  rw [cnt_split w s h n hw, card_final w s h n hw hs]

theorem windowIndicator_eq (w s h m : ℕ) (hs : s < 2 ^ w) :
    windowIndicator w ⟨s, hs⟩ h m = if Win w s h m then 1 else 0 := rfl

theorem transport : transportIdentity := by
  intro w hw ⟨s, hs⟩ h hh n hn
  have hpos : 0 < h + w - 1 := by omega
  have hA := histCount_sub w s h n hpos hs
  rcases Nat.mod_two_eq_zero_or_one n with he | ho
  · have hT : collatzT n = n / 2 := collatzT_of_even he
    have : histCount w ⟨s, hs⟩ h (collatzT n) = halfCnt w s h n := by
      rw [hT, histCount_eq, cnt_half w s h n hpos]
    have hne : ¬ n % 2 = 1 := by omega
    rw [this]
    simp only [hne, ↓reduceIte]
    rw [histCount_eq, hA]
    push_cast; ring
  · have hT : collatzT n = (3 * n + 1) / 2 := collatzT_of_odd ho
    have : histCount w ⟨s, hs⟩ h (collatzT n) =
        halfCnt w s h n + windowIndicator w ⟨s, hs⟩ h (collatzT n) := by
      rw [hT, histCount_eq, cnt_odd w s h n hpos ho hn, windowIndicator_eq]
    rw [this]
    simp only [ho, ↓reduceIte]
    rw [histCount_eq, hA]
    push_cast; ring

/-! ## Pair moments and peaks -/

theorem hist_mono_even (w : ℕ) (hw : 1 ≤ w) (s : Fin (2 ^ w)) (h : ℕ) (hh : 1 ≤ h) (n : ℕ)
    (he : n % 2 = 0) : histCount w s h (collatzT n) ≤ histCount w s h n := by
  obtain ⟨s, hs⟩ := s
  have hpos : 0 < h + w - 1 := by omega
  rw [collatzT_of_even he, histCount_eq, histCount_eq, cnt_half w s h n hpos,
    histCount_sub w s h n hpos hs]
  omega

/-- The natural-number form of the pair count `c_(s,t)`. -/
def pairCountNat (w : ℕ) (s t : Fin (2 ^ w)) (h n : ℕ) : ℕ :=
  if s = t then (histCount w s h n).choose 2 else histCount w s h n * histCount w t h n

theorem pairCount_eq (w : ℕ) (s t : Fin (2 ^ w)) (h n : ℕ) :
    pairCount w s t h n = (pairCountNat w s t h n : ℚ) := by
  unfold pairCount pairCountNat
  split_ifs
  · rw [Nat.cast_choose_two]
  · push_cast; rfl

theorem pairCountNat_mono (w : ℕ) (s t : Fin (2 ^ w)) (h n n' : ℕ)
    (hs : histCount w s h n' ≤ histCount w s h n) (ht : histCount w t h n' ≤ histCount w t h n) :
    pairCountNat w s t h n' ≤ pairCountNat w s t h n := by
  unfold pairCountNat
  split_ifs
  · exact Nat.choose_le_choose 2 hs
  · exact Nat.mul_le_mul hs ht

/-- The natural-number form of the pair moment. -/
def pairMomentNat (w : ℕ) (s t : Fin (2 ^ w)) (p n : ℕ) : ℕ :=
  ∑ h ∈ Finset.Icc 2 n, h ^ p * pairCountNat w s t h n

theorem pairMoment_eq (w : ℕ) (s t : Fin (2 ^ w)) (p n : ℕ) :
    pairMoment w s t p n = (pairMomentNat w s t p n : ℚ) := by
  unfold pairMoment pairMomentNat
  push_cast
  simp only [pairCount_eq]

theorem pairMomentNat_mono (w : ℕ) (hw : 1 ≤ w) (s t : Fin (2 ^ w)) (p n : ℕ)
    (he : n % 2 = 0) : pairMomentNat w s t p (collatzT n) ≤ pairMomentNat w s t p n := by
  have hT : collatzT n = n / 2 := collatzT_of_even he
  unfold pairMomentNat
  calc ∑ h ∈ Finset.Icc 2 (collatzT n), h ^ p * pairCountNat w s t h (collatzT n)
      ≤ ∑ h ∈ Finset.Icc 2 (collatzT n), h ^ p * pairCountNat w s t h n := by
        apply Finset.sum_le_sum
        intro h hh
        have hh1 : 1 ≤ h := by have := (Finset.mem_Icc.mp hh).1; omega
        exact Nat.mul_le_mul_left _ (pairCountNat_mono w s t h n (collatzT n)
          (hist_mono_even w hw s h hh1 n he) (hist_mono_even w hw t h hh1 n he))
    _ ≤ ∑ h ∈ Finset.Icc 2 n, h ^ p * pairCountNat w s t h n := by
        apply Finset.sum_le_sum_of_subset
        intro h hh
        rw [Finset.mem_Icc] at hh ⊢
        omega

theorem momentCombination_mono (w : ℕ) (hw : 1 ≤ w) (α : Fin (2 ^ w) → Fin (2 ^ w) → ℕ → ℚ)
    (hα : ∀ s t p, 0 ≤ α s t p) (n : ℕ) (he : n % 2 = 0) :
    momentCombination w α (collatzT n) ≤ momentCombination w α n := by
  unfold momentCombination
  apply Finset.sum_le_sum; intro s _
  apply Finset.sum_le_sum; intro t _
  apply Finset.sum_le_sum; intro p _
  split_ifs
  · rw [pairMoment_eq, pairMoment_eq]
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast pairMomentNat_mono w hw s t p n he)
      (hα s t p)
  · exact le_rfl

theorem pairMoments : pairMomentsNaturalMonotone := by
  intro w hw
  refine ⟨fun s t _ p _ n => ⟨pairMomentNat w s t p n, pairMoment_eq w s t p n⟩, ?_⟩
  intro α hα n _ he
  exact momentCombination_mono w hw α hα n he

theorem peak_term_mono (w : ℕ) (hw : 1 ≤ w) (v : Fin (2 ^ w) → ℚ≥0) (p h n : ℕ) (hh : 1 ≤ h)
    (he : n % 2 = 0) :
    (h : ℚ≥0) ^ p * (∑ s : Fin (2 ^ w), v s * (histCount w s h (collatzT n) : ℚ≥0)) ^ 2 ≤
      (h : ℚ≥0) ^ p * (∑ s : Fin (2 ^ w), v s * (histCount w s h n : ℚ≥0)) ^ 2 := by
  gcongr with s _
  exact_mod_cast hist_mono_even w hw s h hh n he

theorem peak_mono (w : ℕ) (hw : 1 ≤ w) (v : Fin (2 ^ w) → ℚ≥0) (p n : ℕ) (he : n % 2 = 0) :
    peak w v p (collatzT n) ≤ peak w v p n := by
  have hT : collatzT n = n / 2 := collatzT_of_even he
  unfold peak
  calc (Finset.Icc 2 (collatzT n)).sup (fun h =>
        (h : ℚ≥0) ^ p * (∑ s : Fin (2 ^ w), v s * (histCount w s h (collatzT n) : ℚ≥0)) ^ 2)
      ≤ (Finset.Icc 2 (collatzT n)).sup (fun h =>
        (h : ℚ≥0) ^ p * (∑ s : Fin (2 ^ w), v s * (histCount w s h n : ℚ≥0)) ^ 2) := by
        apply Finset.sup_mono_fun
        intro h hh
        have hh1 : 1 ≤ h := by have := (Finset.mem_Icc.mp hh).1; omega
        exact peak_term_mono w hw v p h n hh1 he
    _ ≤ _ := by
        apply Finset.sup_mono
        intro h hh
        rw [Finset.mem_Icc] at hh ⊢
        omega

theorem sup_natCast (S : Finset ℕ) (f : ℕ → ℕ) : ∃ k : ℕ, S.sup (fun h => (f h : ℚ≥0)) = k := by
  induction S using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | insert a S _ ih =>
    obtain ⟨k, hk⟩ := ih
    refine ⟨max (f a) k, ?_⟩
    rw [Finset.sup_insert, hk, Nat.cast_max]

theorem peaks : peaksNaturalMonotone := by
  intro w hw
  refine ⟨?_, fun v p _ n _ he => peak_mono w hw v p n he⟩
  intro u p _ n
  have := sup_natCast (Finset.Icc 2 n)
    (fun h => h ^ p * (∑ s : Fin (2 ^ w), u s * histCount w s h n) ^ 2)
  obtain ⟨k, hk⟩ := this
  refine ⟨k, ?_⟩
  rw [← hk]
  unfold peak
  push_cast
  rfl

/-! ## The odd-run clock -/

theorem collatzT_pos {x : ℕ} (hx : 0 < x) : 0 < collatzT x := by
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · rw [collatzT_of_even h]; omega
  · rw [collatzT_of_odd h]; omega

theorem iterate_pos {x : ℕ} (hx : 0 < x) (j : ℕ) : 0 < collatzT^[j] x := by
  induction j with
  | zero => simpa using hx
  | succ j ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

theorem exists_even_aux (k : ℕ) :
    ∀ n u : ℕ, u % 2 = 1 → n + 1 = 2 ^ k * u → ∃ j, Even (collatzT^[j] n) := by
  induction k with
  | zero =>
    intro n u hu h
    refine ⟨0, ?_⟩
    simp only [Function.iterate_zero, id_eq, pow_zero, one_mul] at h ⊢
    rw [Nat.even_iff]; omega
  | succ k ih =>
    intro n u hu h
    have hA : n + 1 = 2 * (2 ^ k * u) := by rw [h]; ring
    have hodd : n % 2 = 1 := by omega
    have hT : collatzT n = (3 * n + 1) / 2 := collatzT_of_odd hodd
    obtain ⟨j, hj⟩ := ih (collatzT n) (3 * u) (by omega) (by
      rw [hT]
      have h2 : 2 ^ k * (3 * u) = 3 * (2 ^ k * u) := by ring
      omega)
    exact ⟨j + 1, by rwa [Function.iterate_succ_apply]⟩

theorem exists_even_iterate {n : ℕ} (hn : 0 < n) : ∃ j, Even (collatzT^[j] n) := by
  obtain ⟨k, u, hu, h⟩ := Nat.exists_eq_two_pow_mul_odd (n := n + 1) (by omega)
  exact exists_even_aux k n u (Nat.odd_iff.mp hu) h

theorem oddRunLength_even {n : ℕ} (he : n % 2 = 0) (hn : n ≠ 1) : oddRunLength n = 0 := by
  unfold oddRunLength
  simp only [hn, ↓reduceIte]
  apply Nat.eq_zero_of_le_zero
  apply Nat.sInf_le
  simp [Nat.even_iff, he]

theorem oddRunExit_even {n : ℕ} (he : n % 2 = 0) (hn : n ≠ 1) : oddRunExit n = n := by
  unfold oddRunExit
  simp only [hn, ↓reduceIte]
  rw [oddRunLength_even he hn]
  rfl

theorem even_oddRunExit {n : ℕ} (hn : 1 < n) : Even (collatzT^[oddRunLength n] n) := by
  have hne : n ≠ 1 := by omega
  have hmem : sInf {j : ℕ | Even (collatzT^[j] n)} ∈ {j : ℕ | Even (collatzT^[j] n)} :=
    Nat.sInf_mem (exists_even_iterate (by omega))
  unfold oddRunLength
  simp only [hne, ↓reduceIte]
  exact hmem

theorem oddRunLength_odd {n : ℕ} (hn : 1 < n) (ho : n % 2 = 1) :
    oddRunLength n = oddRunLength (collatzT n) + 1 := by
  have hT : collatzT n = (3 * n + 1) / 2 := collatzT_of_odd ho
  have hT1 : 1 < collatzT n := by omega
  have hne : n ≠ 1 := by omega
  have hTne : collatzT n ≠ 1 := by omega
  have hmemT := even_oddRunExit hT1
  have hmem : Even (collatzT^[oddRunLength (collatzT n) + 1] n) := by
    rw [Function.iterate_succ_apply]; exact hmemT
  have hne2 : {j : ℕ | Even (collatzT^[j] n)}.Nonempty := exists_even_iterate (by omega)
  have hsmem : sInf {j : ℕ | Even (collatzT^[j] n)} ∈ {j : ℕ | Even (collatzT^[j] n)} :=
    Nat.sInf_mem hne2
  apply le_antisymm
  · unfold oddRunLength
    simp only [hne, ↓reduceIte]
    exact Nat.sInf_le hmem
  · have hk : oddRunLength n = sInf {j : ℕ | Even (collatzT^[j] n)} := by
      unfold oddRunLength; simp only [hne, ↓reduceIte]
    rw [hk]
    obtain ⟨i, hi⟩ : ∃ i, sInf {j : ℕ | Even (collatzT^[j] n)} = i + 1 := by
      rcases h0 : sInf {j : ℕ | Even (collatzT^[j] n)} with _ | i
      · rw [h0] at hsmem
        simp [Nat.even_iff, ho] at hsmem
      · exact ⟨i, rfl⟩
    rw [hi]
    have hsmem' := hsmem
    rw [hi] at hsmem'
    have hi2 : Even (collatzT^[i] (collatzT n)) := by
      simpa only [Set.mem_ofPred_eq, Function.iterate_succ_apply] using hsmem'
    have : oddRunLength (collatzT n) ≤ i := by
      unfold oddRunLength
      simp only [hTne, ↓reduceIte]
      exact Nat.sInf_le hi2
    omega

theorem oddRunExit_odd {n : ℕ} (hn : 1 < n) (ho : n % 2 = 1) :
    oddRunExit n = oddRunExit (collatzT n) := by
  have hT : collatzT n = (3 * n + 1) / 2 := collatzT_of_odd ho
  have hne : n ≠ 1 := by omega
  have hTne : collatzT n ≠ 1 := by omega
  unfold oddRunExit
  simp only [hne, hTne, ↓reduceIte]
  rw [oddRunLength_odd hn ho, Function.iterate_succ_apply]

theorem oddRunExit_mem {n : ℕ} (hn : 0 < n) :
    oddRunExit n = 1 ∨ (0 < oddRunExit n ∧ oddRunExit n % 2 = 0) := by
  by_cases h1 : n = 1
  · left; subst h1; simp [oddRunExit]
  · right
    unfold oddRunExit
    simp only [h1, ↓reduceIte]
    exact ⟨iterate_pos hn _, Nat.even_iff.mp (even_oddRunExit (by omega))⟩

/-! ## The reserve -/

theorem lift : oddLift := by
  intro S D hD hS1 hS
  have hE : ∀ n : ℕ, 0 < n → 0 ≤ S (oddRunExit n) ∧ ∃ z : ℤ, (D : ℚ) * S (oddRunExit n) = z :=
    fun n hn => hS _ (by
      rcases oddRunExit_mem hn with h | h
      · exact Or.inl h
      · exact Or.inr h)
  have hR : ∀ n : ℕ, 0 < n → 0 ≤ reserve S n := fun n hn => by
    unfold reserve
    have := (hE n hn).1
    positivity
  refine ⟨⟨0, hR⟩, ?_, ?_, ?_⟩
  · intro n hn
    obtain ⟨hS0, z, hz⟩ := hE n hn
    have hz0 : 0 ≤ z := by
      have : (0 : ℚ) ≤ z := by rw [← hz]; positivity
      exact_mod_cast this
    refine ⟨z.toNat + D * oddRunLength n, ?_⟩
    unfold reserve
    push_cast
    have hzz : ((z.toNat : ℕ) : ℚ) = (z : ℚ) := by exact_mod_cast Int.toNat_of_nonneg hz0
    rw [hzz, mul_add, hz]
  · intro n hn ho
    have hT1 : 0 < collatzT n := collatzT_pos (by omega)
    unfold reserve
    rw [oddRunExit_odd hn ho, oddRunLength_odd hn ho]
    push_cast
    ring
  · intro n hn he
    have hn1 : n ≠ 1 := by omega
    have hT : collatzT n = n / 2 := collatzT_of_even he
    unfold reserve
    rw [hT, oddRunExit_even he hn1, oddRunLength_even he hn1]
    constructor
    · intro h
      push_cast at h ⊢
      linarith
    · intro h
      push_cast at h ⊢
      linarith

theorem claim : statement :=
  ⟨transport, pairMoments, peaks, lift⟩

end Collatz.L9893
