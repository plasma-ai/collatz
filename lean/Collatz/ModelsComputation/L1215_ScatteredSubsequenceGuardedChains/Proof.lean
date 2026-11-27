/-
Collatz/ModelsComputation/L1215_ScatteredSubsequenceGuardedChains/Proof.lean -- proof of
claim L1215.

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains
(see Statement.lean for the statement transcription; the card's _proof.md page carries the
prose proof this module renders).

Proof route:

* Binary words: padded numerals `pad`, the balance `bal` and the suffix
  discrepancy `disc` (subadditive under concatenation, `disc_append`);
  `bin (2^S q + r) = bin q ++ pad S r` (`bin_two_pow_mul_add`).
* Subsequence counts: the recursion of `N_v` along `List.sublists'`
  (`subseqCount_cons`) and the deterministic estimate (SD)
  `|2^d N_v(w) - C(|w|,d)| ≤ 4^d disc(w) C(|w|,d-1)` (`sd`), proved
  by induction with the balance-corrected remainder (the prose's
  summation by parts). A length gain `g` beating the (SD) errors of
  two words of bounded discrepancy makes every count grow
  (`count_lt_of_growth`).
* The guarded wall: the cyclically 111-free block `11011011010`
  (eleven steps, seven odd, affine map `(2187 n + 3767) / 2^11`,
  `D = 2187 - 2^11 = 139`) replaces the prose's block `(110)^6 10`
  (`D = 545747`); any balanced rational wall serves. In the coordinate
  `Y n = 139 n + 3767` a block multiplies by `2187 / 2^11` whenever
  `2^22 ∣ Y` (`wall_block`, checked on the residue `2776059` modulo
  `2^22`), every point of the block stays off `7 mod 8` five steps
  ahead, units modulo 3 stay units, and points stay above the start
  divided by `2^11` (`wall_points`).
* The 2-adic tail: the low digits of every chain point are those of
  `-3767/139`, produced by the division carry; its digit balance is
  periodic of period 138 from step 11 with zero drift, so the tail has
  suffix discrepancy at most 17 (`disc_pad_carryR`; kernel-checked
  period and bound).
* Endpoints: `Y n_0 = 2^(44 + 11 R L) z` with `z = z0 + 417 (2^G + W)`
  (CRT residue `z0`, `n_0 = 1 mod 3`), `n_j = T^(11 R j) n_0`; each
  `n_j` splits as high part, `G` middle digits and the tail, with high
  and middle parts `M_j (2^G + W) + c_j` split at `2^G`, `M_j` odd
  (`chainPt_decomp`, `bin_chainPt`).
* The free parameter: instead of Chebyshev with a maximal inequality,
  an exact count. The fourth moment of the balance of a uniform word
  (`moments`) and a union bound over suffixes count the numerals of
  large discrepancy (`card_disc_large`); the middle digits run
  injectively over `W` (`card_low_le`) and the high part takes each
  value at most `2^G / M_j + 1` times (`card_high_le`). A union bound
  over the `L + 1` endpoints leaves a `W` for which every endpoint has
  discrepancy at most `2 lam0 + 17` (`exists_good`, `param_ok`).
* Growth: `Y n_(j+1) = (2187/2^11)^R Y n_j` with `2187^11 ≥ 2^122`
  gives `n_(j+1) ≥ 2^g n_j`, so every `N_v`, `1 ≤ |v| ≤ d`, strictly
  increases (`guardedChains_holds`).
* Consequences: weakness composes along guarded segments, so a strict
  increase of the lower coordinate forces a strict drop of a
  finite-range upper coordinate, impossible on chains longer than its
  range (PA, `no_lexWeak_of_chains`). A nonnegative nonconstant
  polynomial in the counts strictly increases with them
  (`eval_lt_eval`). An upper unitriangular automaton's letter matrix
  is `1 + N_e` with `N_e` strictly upper, so its value is
  `sum_v N_v(w) init·N_v·final` over words of length `< k`
  (`value_eq_sum_count`); nonconstancy leaves a nonempty word of
  positive weight, and the value strictly increases with the counts.
-/
import Collatz.ModelsComputation.L1215_ScatteredSubsequenceGuardedChains.Statement
import Mathlib

namespace Collatz.L1215

/-! ## Binary words: padded numerals, balance, suffix discrepancy -/
/-- The `t` low binary digits of `x`, most significant first. -/
def pad : ℕ → ℕ → List Bool
  | 0, _ => []
  | t + 1, x => x.testBit t :: pad t x

/-- The balance `#1 - #0` of a word. -/
def bal : List Bool → ℤ
  | [] => 0
  | b :: w => (if b then 1 else -1) + bal w

/-- The suffix discrepancy: the largest `|bal|` of a suffix. -/
def disc : List Bool → ℕ
  | [] => 0
  | b :: w => max (bal (b :: w)).natAbs (disc w)

theorem bal_append (x y : List Bool) : bal (x ++ y) = bal x + bal y := by
  induction x with
  | nil => simp [bal]
  | cons b x ih => simp only [List.cons_append, bal, ih]; ring

theorem natAbs_bal_le_disc (w : List Bool) : (bal w).natAbs ≤ disc w := by
  cases w with
  | nil => simp [bal, disc]
  | cons b w => exact le_max_left _ _

theorem disc_le_disc_cons (b : Bool) (w : List Bool) : disc w ≤ disc (b :: w) :=
  le_max_right _ _

theorem disc_append (x y : List Bool) : disc (x ++ y) ≤ disc x + disc y := by
  induction x with
  | nil => simp [disc]
  | cons b x ih =>
    simp only [List.cons_append]
    have h1 : (bal (b :: (x ++ y))).natAbs ≤ disc (b :: x) + disc y := by
      have : bal (b :: (x ++ y)) = bal (b :: x) + bal y := by
        rw [← List.cons_append, bal_append]
      rw [this]
      exact (Int.natAbs_add_le _ _).trans
        (Nat.add_le_add (natAbs_bal_le_disc _) (natAbs_bal_le_disc _))
    have h2 := disc_le_disc_cons b x
    show max _ _ ≤ _
    exact max_le h1 (ih.trans (by omega))

theorem pad_congr (t x y : ℕ) (h : ∀ i < t, x.testBit i = y.testBit i) : pad t x = pad t y := by
  induction t with
  | zero => rfl
  | succ t ih =>
    simp only [pad, h t (by omega), ih (fun i hi => h i (by omega))]

theorem pad_mod (t x : ℕ) : pad t (x % 2 ^ t) = pad t x :=
  pad_congr t _ _ fun i hi => by simp [Nat.testBit_mod_two_pow, hi]

theorem length_pad (t x : ℕ) : (pad t x).length = t := by
  induction t with
  | zero => rfl
  | succ t ih => simp [pad, ih]

theorem pad_add (A S x : ℕ) : pad (A + S) x = pad A (x / 2 ^ S) ++ pad S x := by
  induction A with
  | zero => simp [pad]
  | succ A ih =>
    rw [show A + 1 + S = (A + S) + 1 by omega, pad, ih, pad, List.cons_append,
      Nat.testBit_div_two_pow]

theorem pad_succ_bit (s : ℕ) (b : Bool) (n : ℕ) :
    pad (s + 1) (Nat.bit b n) = pad s n ++ [b] := by
  induction s with
  | zero => simp [pad]
  | succ s ih =>
    rw [pad, ih, pad, List.cons_append, Nat.testBit_bit_succ]

theorem bin_eq_pad (n : ℕ) : bin n = pad n.size n := by
  induction n using Nat.binaryRec' with
  | zero => simp [bin, pad]
  | bit b n hn ih =>
    have hne : Nat.bit b n ≠ 0 := by
      intro h0
      cases b <;> simp_all [Nat.bit]
    rw [Nat.size_bit hne, pad_succ_bit, ← ih, bin, bin, Nat.bits_append_bit n b hn]
    simp

theorem length_bin (n : ℕ) : (bin n).length = n.size := by
  rw [bin_eq_pad, length_pad]

theorem size_two_pow_mul_add (S q r : ℕ) (hq : 0 < q) (hr : r < 2 ^ S) :
    (2 ^ S * q + r).size = q.size + S := by
  apply le_antisymm
  · rw [Nat.size_le]
    have h1 : q < 2 ^ q.size := Nat.lt_size_self q
    rw [pow_add]
    have : 2 ^ S * q + r < 2 ^ S * (q + 1) := by rw [mul_add]; omega
    calc 2 ^ S * q + r < 2 ^ S * (q + 1) := this
      _ ≤ 2 ^ S * 2 ^ q.size := Nat.mul_le_mul_left _ h1
      _ = 2 ^ q.size * 2 ^ S := by ring
  · have hs : 0 < q.size := Nat.size_pos.mpr hq
    have h1 : 2 ^ (q.size - 1) ≤ q := Nat.lt_size.mp (by omega)
    have : q.size + S - 1 < (2 ^ S * q + r).size := by
      rw [Nat.lt_size]
      calc 2 ^ (q.size + S - 1) = 2 ^ S * 2 ^ (q.size - 1) := by
            rw [← pow_add]; congr 1; omega
        _ ≤ 2 ^ S * q := Nat.mul_le_mul_left _ h1
        _ ≤ _ := Nat.le_add_right _ _
    omega

theorem bin_two_pow_mul_add (S q r : ℕ) (hq : 0 < q) (hr : r < 2 ^ S) :
    bin (2 ^ S * q + r) = bin q ++ pad S r := by
  rw [bin_eq_pad, size_two_pow_mul_add S q r hq hr, pad_add, bin_eq_pad q]
  have h1 : (2 ^ S * q + r) / 2 ^ S = q := by
    rw [Nat.mul_comm, Nat.add_comm, Nat.add_mul_div_right _ _ (by positivity),
      Nat.div_eq_of_lt hr, zero_add]
  have h2 : (2 ^ S * q + r) % 2 ^ S = r := by
    rw [Nat.add_comm, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hr]
  rw [h1, ← pad_mod S (2 ^ S * q + r), h2]

theorem disc_pad_mono (x : ℕ) {s t : ℕ} (h : s ≤ t) : disc (pad s x) ≤ disc (pad t x) := by
  induction t with
  | zero => rw [Nat.le_zero.mp h]
  | succ t ih =>
    rcases Nat.lt_or_eq_of_le h with h | h
    · exact (ih (by omega)).trans (disc_le_disc_cons _ _)
    · rw [h]

theorem disc_bin_le_pad (h t : ℕ) (ht : h < 2 ^ t) : disc (bin h) ≤ disc (pad t h) := by
  rw [bin_eq_pad]
  exact disc_pad_mono h (Nat.size_le.mpr ht)

theorem exists_bal_of_disc (x : ℕ) (lam : ℕ) :
    ∀ t, lam < disc (pad t x) → ∃ s ≤ t, lam < (bal (pad s x)).natAbs := by
  intro t
  induction t with
  | zero => intro h; simp [pad, disc] at h
  | succ t ih =>
    intro h
    simp only [pad, disc] at h
    rcases lt_max_iff.mp h with h | h
    · exact ⟨t + 1, le_rfl, by simpa [pad] using h⟩
    · obtain ⟨s, hs, h⟩ := ih h
      exact ⟨s, by omega, h⟩

/-! ## Scattered subsequence counts -/

theorem subseqCount_eq (v w : List Bool) : subseqCount v w = w.sublists'.count v :=
  (List.sublists_perm_sublists' w).count_eq v

theorem subseqCount_nil (w : List Bool) : subseqCount [] w = 1 := by
  rw [subseqCount_eq]
  induction w with
  | nil => simp
  | cons b w ih =>
    rw [List.sublists'_cons, List.count_append, ih]
    simp [List.count_eq_zero]

theorem subseqCount_cons_nil (e : Bool) (u : List Bool) : subseqCount (e :: u) [] = 0 := by
  simp [subseqCount]

theorem subseqCount_cons (e b : Bool) (u w : List Bool) :
    subseqCount (e :: u) (b :: w) =
      subseqCount (e :: u) w + if e = b then subseqCount u w else 0 := by
  rw [subseqCount_eq, subseqCount_eq, subseqCount_eq, List.sublists'_cons, List.count_append]
  congr 1
  split_ifs with h
  · subst h
    exact List.count_map_of_injective _ _ (List.cons_injective) _
  · rw [List.count_eq_zero]
    simp only [List.mem_map, not_exists, not_and]
    intro x _ hx
    exact h (List.cons_eq_cons.mp hx).1.symm

/-! ## The subsequence-discrepancy estimate (SD) -/

/-- The signed balance of letter `e`: `#e - #(not e)`. -/
def sbal (e : Bool) (w : List Bool) : ℤ :=
  if e then bal w else -bal w

theorem natAbs_sbal (e : Bool) (w : List Bool) : (sbal e w).natAbs = (bal w).natAbs := by
  cases e <;> simp [sbal]

theorem abs_sbal_le_disc (e : Bool) (w : List Bool) : |sbal e w| ≤ disc w := by
  rw [Int.abs_eq_natAbs, natAbs_sbal]; exact_mod_cast natAbs_bal_le_disc _

theorem sbal_cons (e b : Bool) (w : List Bool) :
    sbal e (b :: w) = sbal e w + (if e = b then 1 else -1) := by
  cases e <;> cases b <;> simp [sbal, bal] <;> ring

theorem sd_single (e : Bool) (w : List Bool) :
    (2 * subseqCount [e] w : ℤ) - w.length = sbal e w := by
  induction w with
  | nil => simp [subseqCount_cons_nil, sbal, bal]
  | cons b w ih =>
    rw [subseqCount_cons, sbal_cons, ← ih, subseqCount_nil]
    split_ifs <;> push_cast [List.length_cons] <;> ring

theorem sd_step (e : Bool) (u : List Bool) (k c : ℕ)
    (ih : ∀ w : List Bool, |(2 ^ (k + 1) * subseqCount u w : ℤ) - (w.length.choose (k + 1))| ≤
      c * disc w * (w.length.choose k)) (w : List Bool) :
    |(2 ^ (k + 2) * subseqCount (e :: u) w : ℤ) - (w.length.choose (k + 2))| ≤
      (2 * c + 2) * disc w * (w.length.choose (k + 1)) := by
  -- the remainder after removing the balance term
  have hH : ∀ w : List Bool,
      |(2 ^ (k + 2) * subseqCount (e :: u) w : ℤ) - (w.length.choose (k + 2)) -
          sbal e w * (w.length.choose (k + 1))| ≤
        (2 * c + 1) * disc w * (w.length.choose (k + 1)) := by
    intro w
    induction w with
    | nil => simp [subseqCount_cons_nil, sbal, bal]
    | cons b w ihw =>
      have hF := ih w
      have hb' := abs_sbal_le_disc e (b :: w)
      have hdz : (disc w : ℤ) ≤ disc (b :: w) := by exact_mod_cast disc_le_disc_cons b w
      set n := w.length
      have hC1 : ((n + 1).choose (k + 2) : ℤ) = n.choose (k + 1) + n.choose (k + 2) := by
        rw [Nat.choose_succ_succ]; push_cast; ring
      have hC2 : ((n + 1).choose (k + 1) : ℤ) = n.choose k + n.choose (k + 1) := by
        rw [Nat.choose_succ_succ]; push_cast; ring
      set X := (2 ^ (k + 2) * subseqCount (e :: u) w : ℤ) - (n.choose (k + 2)) -
        sbal e w * (n.choose (k + 1)) with hX
      set F := (2 ^ (k + 1) * subseqCount u w : ℤ) - (n.choose (k + 1)) with hFdef
      -- the recursion of the remainder
      have hrec : (2 ^ (k + 2) * subseqCount (e :: u) (b :: w) : ℤ) -
            ((b :: w).length.choose (k + 2)) - sbal e (b :: w) * ((b :: w).length.choose (k + 1)) =
          X + (if e = b then 2 else 0) * F - sbal e (b :: w) * (n.choose k) := by
        rw [List.length_cons, hC1, hC2, hX, hFdef, subseqCount_cons, sbal_cons]
        split_ifs <;> push_cast <;> ring
      rw [hrec]
      have hCk : (0 : ℤ) ≤ n.choose k := by positivity
      have hCk1 : (0 : ℤ) ≤ n.choose (k + 1) := by positivity
      have hdisc0 : (0 : ℤ) ≤ disc w := by positivity
      have hc0 : (0 : ℤ) ≤ c := by positivity
      have t1 : |(if e = b then (2 : ℤ) else 0) * F| ≤ 2 * (c * disc w * (n.choose k)) := by
        rw [abs_mul]
        have : |(if e = b then (2 : ℤ) else 0)| ≤ 2 := by split_ifs <;> simp
        calc _ ≤ 2 * |F| := mul_le_mul_of_nonneg_right this (abs_nonneg _)
          _ ≤ _ := by linarith
      have t2 : |sbal e (b :: w) * (n.choose k)| ≤ disc (b :: w) * (n.choose k) := by
        rw [abs_mul, abs_of_nonneg hCk]
        exact mul_le_mul_of_nonneg_right hb' hCk
      have t3 := abs_sub (X + (if e = b then 2 else 0) * F) (sbal e (b :: w) * (n.choose k))
      have t4 := abs_add_le X ((if e = b then 2 else 0) * F)
      have e1 : (2 * c + 1) * (disc w : ℤ) * (n.choose (k + 1)) ≤
          (2 * c + 1) * disc (b :: w) * (n.choose (k + 1)) := by
        apply mul_le_mul_of_nonneg_right _ hCk1
        exact mul_le_mul_of_nonneg_left hdz (by positivity)
      have e2 : (c : ℤ) * disc w * (n.choose k) ≤ c * disc (b :: w) * (n.choose k) := by
        apply mul_le_mul_of_nonneg_right _ hCk
        exact mul_le_mul_of_nonneg_left hdz hc0
      have e3 : (0 : ℤ) ≤ disc (b :: w) * (n.choose k) := by positivity
      have goal : (2 * c + 1 : ℤ) * disc (b :: w) * ((n + 1).choose (k + 1)) =
          (2 * c + 1) * disc (b :: w) * (n.choose (k + 1)) + 2 * (c * disc (b :: w) * (n.choose k)) +
            disc (b :: w) * (n.choose k) := by
        rw [hC2]; ring
      show _ ≤ (2 * c + 1 : ℤ) * disc (b :: w) * ((n + 1).choose (k + 1))
      rw [goal]
      linarith
  have hw := hH w
  have hb := abs_sbal_le_disc e w
  have hCk1 : (0 : ℤ) ≤ w.length.choose (k + 1) := by positivity
  have t2 : |sbal e w * (w.length.choose (k + 1))| ≤ disc w * (w.length.choose (k + 1)) := by
    rw [abs_mul, abs_of_nonneg hCk1]
    exact mul_le_mul_of_nonneg_right hb hCk1
  have := abs_add_le ((2 ^ (k + 2) * subseqCount (e :: u) w : ℤ) - (w.length.choose (k + 2)) -
    sbal e w * (w.length.choose (k + 1))) (sbal e w * (w.length.choose (k + 1)))
  rw [sub_add_cancel] at this
  linarith

/-- (SD): `|2^d N_v(w) - C(|w|, d)| ≤ 4^d E(w) C(|w|, d-1)` for `|v| = d ≥ 1`. -/
theorem sd (v : List Bool) (hv : v ≠ []) (w : List Bool) :
    |(2 ^ v.length * subseqCount v w : ℤ) - (w.length.choose v.length)| ≤
      4 ^ v.length * disc w * (w.length.choose (v.length - 1)) := by
  induction v generalizing w with
  | nil => exact absurd rfl hv
  | cons e u ih =>
    rcases u with _ | ⟨e', u'⟩
    · have h := sd_single e w
      have hb := abs_sbal_le_disc e w
      simp only [List.length_singleton, pow_one, Nat.choose_one_right, Nat.sub_self,
        Nat.choose_zero_right, Nat.cast_one, mul_one]
      rw [h]
      have h0 : (0 : ℤ) ≤ disc w := by positivity
      linarith
    · have ih' : ∀ w : List Bool,
          |(2 ^ (u'.length + 1) * subseqCount (e' :: u') w : ℤ) -
            (w.length.choose (u'.length + 1))| ≤
          ((4 ^ (u'.length + 1) : ℕ) : ℤ) * disc w * (w.length.choose u'.length) := by
        intro w
        have := ih (List.cons_ne_nil _ _) w
        simpa using this
      have := sd_step e (e' :: u') u'.length (4 ^ (u'.length + 1)) ih' w
      have h1 : (1 : ℤ) ≤ 4 ^ (u'.length + 1) := by
        exact_mod_cast Nat.one_le_pow _ _ (by norm_num)
      simp only [List.length_cons] at this ⊢
      rw [show u'.length + 1 + 1 - 1 = u'.length + 1 by omega]
      refine this.trans ?_
      have h0 : (0 : ℤ) ≤ disc w * (w.length.choose (u'.length + 1)) := by positivity
      have h4 : (4 : ℤ) ^ (u'.length + 1 + 1) = 4 * 4 ^ (u'.length + 1) := by ring
      push_cast
      rw [h4]
      nlinarith
/-! ## Length growth dominates the (SD) errors -/

theorem choose_add_ge (n i d : ℕ) : n.choose (d + 1) + i * n.choose d ≤ (n + i).choose (d + 1) := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [show n + (i + 1) = (n + i) + 1 by omega, Nat.choose_succ_succ]
    have := Nat.choose_le_choose d (Nat.le_add_right n i)
    nlinarith

theorem choose_two_mul_le (n : ℕ) : ∀ k, 3 * k ≤ 2 * n → (2 * n).choose k ≤ 4 ^ k * n.choose k := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    intro hk
    have ih := ih (by omega)
    have e1 := Nat.choose_succ_right_eq (2 * n) k
    have e2 := Nat.choose_succ_right_eq n k
    have h3 : 2 * n - k ≤ 4 * (n - k) := by omega
    have : (2 * n).choose (k + 1) * (k + 1) ≤ 4 ^ (k + 1) * n.choose (k + 1) * (k + 1) := by
      rw [e1, mul_assoc, e2]
      calc (2 * n).choose k * (2 * n - k) ≤ 4 ^ k * n.choose k * (4 * (n - k)) :=
            Nat.mul_le_mul ih h3
        _ = 4 ^ (k + 1) * (n.choose k * (n - k)) := by ring
    exact Nat.le_of_mul_le_mul_right this (by omega)

/-- Strict growth of a fixed subsequence count, from a length gain `g`
beating the (SD) errors of two words of bounded discrepancy. -/
theorem count_lt_of_growth (v : List Bool) (hv : v ≠ []) (w w' : List Bool) (g lam : ℕ)
    (hg : w.length + g ≤ w'.length) (h2 : w'.length ≤ 2 * w.length)
    (hd : 2 * v.length ≤ w.length) (hw : disc w ≤ lam) (hw' : disc w' ≤ lam)
    (hlam : 2 * 16 ^ v.length * lam < g) :
    subseqCount v w < subseqCount v w' := by
  obtain ⟨k, hk⟩ : ∃ k, v.length = k + 1 := ⟨v.length - 1, by
    have := List.length_pos_of_ne_nil hv; omega⟩
  have s1 := sd v hv w
  have s2 := sd v hv w'
  rw [hk, show k + 1 - 1 = k by omega] at s1 s2
  rw [hk] at hd hlam
  set n := w.length
  set n' := w'.length
  have hC : 0 < n.choose k := Nat.choose_pos (by omega)
  -- the main-term gain
  have hgain : n.choose (k + 1) + g * n.choose k ≤ n'.choose (k + 1) :=
    (choose_add_ge n g k).trans (Nat.choose_le_choose _ hg)
  -- the error size at the longer word
  have hbig : n'.choose k ≤ 4 ^ k * n.choose k :=
    (Nat.choose_le_choose k h2).trans (choose_two_mul_le n k (by omega))
  have hl1 : (disc w : ℤ) ≤ lam := by exact_mod_cast hw
  have hl2 : (disc w' : ℤ) ≤ lam := by exact_mod_cast hw'
  have a1 := (abs_le.mp s1).2
  have a2 := (abs_le.mp s2).1
  have hgainZ : (n.choose (k + 1) : ℤ) + g * n.choose k ≤ n'.choose (k + 1) := by exact_mod_cast hgain
  have hbigZ : (n'.choose k : ℤ) ≤ 4 ^ k * n.choose k := by exact_mod_cast hbig
  have hCZ : (0 : ℤ) < n.choose k := by exact_mod_cast hC
  have hlamZ : (2 * 16 ^ (k + 1) * lam : ℤ) < g := by exact_mod_cast hlam
  have p4 : (0 : ℤ) < 4 ^ (k + 1) := by positivity
  have e1 : (4 : ℤ) ^ (k + 1) * disc w * n.choose k ≤ 4 ^ (k + 1) * lam * n.choose k := by
    apply mul_le_mul_of_nonneg_right _ hCZ.le
    exact mul_le_mul_of_nonneg_left hl1 p4.le
  have e2 : (4 : ℤ) ^ (k + 1) * disc w' * n'.choose k ≤ 4 ^ (k + 1) * lam * (4 ^ k * n.choose k) := by
    have h0 : (0 : ℤ) ≤ disc w' := by positivity
    have h0' : (0 : ℤ) ≤ n'.choose k := by positivity
    have hlam0 : (0 : ℤ) ≤ lam := h0.trans hl2
    calc (4 : ℤ) ^ (k + 1) * disc w' * n'.choose k ≤ 4 ^ (k + 1) * lam * n'.choose k := by
          apply mul_le_mul_of_nonneg_right _ h0'
          exact mul_le_mul_of_nonneg_left hl2 p4.le
      _ ≤ _ := mul_le_mul_of_nonneg_left hbigZ (by positivity)
  have e3 : (4 : ℤ) ^ (k + 1) * lam * (4 ^ k * n.choose k) + 4 ^ (k + 1) * lam * n.choose k ≤
      2 * 16 ^ (k + 1) * lam * n.choose k := by
    have hlam0 : (0 : ℤ) ≤ lam := (by positivity : (0 : ℤ) ≤ disc w).trans hl1
    have : (4 : ℤ) ^ (k + 1) * 4 ^ k + 4 ^ (k + 1) ≤ 2 * 16 ^ (k + 1) := by
      have h16 : (16 : ℤ) ^ (k + 1) = 16 * (4 ^ k * 4 ^ k) := by
        rw [show (16 : ℤ) = 4 * 4 by norm_num, mul_pow]; ring
      have h1 : (1 : ℤ) ≤ 4 ^ k := one_le_pow₀ (by norm_num)
      rw [h16, pow_succ]
      nlinarith
    have := mul_le_mul_of_nonneg_right this (mul_nonneg hlam0 hCZ.le)
    linarith
  have e4 : (2 * 16 ^ (k + 1) * lam : ℤ) * n.choose k < g * n.choose k :=
    mul_lt_mul_of_pos_right hlamZ hCZ
  have key : (2 : ℤ) ^ (k + 1) * subseqCount v w < 2 ^ (k + 1) * subseqCount v w' := by
    linarith
  have hp : (0 : ℤ) < 2 ^ (k + 1) := by positivity
  exact_mod_cast lt_of_mul_lt_mul_left key hp.le
/-! ## Counting numerals of large discrepancy -/

theorem pad_two_pow_add (s t x : ℕ) (h : s ≤ t) : pad s (2 ^ t + x) = pad s x := by
  rw [← pad_mod s (2 ^ t + x), ← pad_mod s x]
  congr 1
  obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le h
  rw [pow_add, Nat.add_comm, Nat.add_mul_mod_self_left]

theorem bal_pad_succ_low (s x : ℕ) (hx : x < 2 ^ s) : bal (pad (s + 1) x) = -1 + bal (pad s x) := by
  simp [pad, bal, Nat.testBit_eq_false_of_lt hx]

theorem bal_pad_succ_high (s x : ℕ) (hx : x < 2 ^ s) :
    bal (pad (s + 1) (2 ^ s + x)) = 1 + bal (pad s x) := by
  simp [pad, bal, Nat.testBit_two_pow_add_eq, Nat.testBit_eq_false_of_lt hx,
    pad_two_pow_add s s x le_rfl]

/-- The second and fourth moments of the balance of a uniform `s`-digit word. -/
theorem moments (s : ℕ) :
    (∑ x ∈ Finset.range (2 ^ s), (bal (pad s x)) ^ 2 = (s : ℤ) * 2 ^ s) ∧
    (∑ x ∈ Finset.range (2 ^ s), (bal (pad s x)) ^ 4 = (3 * (s : ℤ) ^ 2 - 2 * s) * 2 ^ s) := by
  induction s with
  | zero => simp [pad, bal]
  | succ s ih =>
    obtain ⟨ih2, ih4⟩ := ih
    have hsplit : ∀ f : ℤ → ℤ, ∑ x ∈ Finset.range (2 ^ (s + 1)), f (bal (pad (s + 1) x)) =
        ∑ x ∈ Finset.range (2 ^ s), (f (-1 + bal (pad s x)) + f (1 + bal (pad s x))) := by
      intro f
      rw [pow_succ, mul_two, Finset.sum_range_add, Finset.sum_add_distrib]
      congr 1
      · exact Finset.sum_congr rfl fun x hx => by
          rw [bal_pad_succ_low s x (Finset.mem_range.mp hx)]
      · exact Finset.sum_congr rfl fun x hx => by
          rw [bal_pad_succ_high s x (Finset.mem_range.mp hx)]
    refine ⟨?_, ?_⟩
    · rw [hsplit (fun y => y ^ 2)]
      have : ∀ y : ℤ, (-1 + y) ^ 2 + (1 + y) ^ 2 = 2 * y ^ 2 + 2 := fun y => by ring
      simp only [this]
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, ih2]
      simp
      ring
    · rw [hsplit (fun y => y ^ 4)]
      have : ∀ y : ℤ, (-1 + y) ^ 4 + (1 + y) ^ 4 = 2 * y ^ 4 + 12 * y ^ 2 + 2 := fun y => by ring
      simp only [this]
      rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
        ih2, ih4]
      simp
      ring

/-- A function of the low `s` digits, summed over all `t`-digit numbers. -/
theorem sum_pad_low (f : List Bool → ℤ) (s : ℕ) :
    ∀ i, ∑ x ∈ Finset.range (2 ^ (s + i)), f (pad s x) =
      2 ^ i * ∑ x ∈ Finset.range (2 ^ s), f (pad s x) := by
  intro i
  induction i with
  | zero => simp
  | succ i ih =>
    rw [show s + (i + 1) = (s + i) + 1 by omega, pow_succ, mul_two, Finset.sum_range_add, ih]
    have : ∑ x ∈ Finset.range (2 ^ (s + i)), f (pad s (2 ^ (s + i) + x)) =
        ∑ x ∈ Finset.range (2 ^ (s + i)), f (pad s x) :=
      Finset.sum_congr rfl fun x _ => by rw [pad_two_pow_add s (s + i) x (by omega)]
    rw [this, ih]
    ring

theorem card_bal_large (t s lam : ℕ) (hs : s ≤ t) :
    ((Finset.range (2 ^ t)).filter (fun x => lam < (bal (pad s x)).natAbs)).card * lam ^ 4 ≤
      3 * (t + 1) ^ 2 * 2 ^ t := by
  obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le hs
  have hsum := sum_pad_low (fun w => (bal w) ^ 4) s i
  rw [(moments s).2] at hsum
  have h1 : (((Finset.range (2 ^ (s + i))).filter
      (fun x => lam < (bal (pad s x)).natAbs)).card * lam ^ 4 : ℤ) ≤
      ∑ x ∈ Finset.range (2 ^ (s + i)), (bal (pad s x)) ^ 4 := by
    rw [Finset.card_eq_sum_ones, Nat.cast_sum, Finset.sum_mul]
    calc _ ≤ ∑ x ∈ (Finset.range (2 ^ (s + i))).filter (fun x => lam < (bal (pad s x)).natAbs),
            (bal (pad s x)) ^ 4 := by
          apply Finset.sum_le_sum
          intro x hx
          have hx := (Finset.mem_filter.mp hx).2
          have : (lam : ℤ) ^ 4 ≤ ((bal (pad s x)).natAbs : ℤ) ^ 4 := by
            have : (lam : ℤ) ≤ (bal (pad s x)).natAbs := by exact_mod_cast hx.le
            exact pow_le_pow_left₀ (by positivity) this 4
          rw [Int.natCast_natAbs, pow_abs, abs_of_nonneg (by positivity)] at this
          simpa using this
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          fun x _ _ => by positivity
  rw [hsum] at h1
  have h2 : (2 : ℤ) ^ i * ((3 * (s : ℤ) ^ 2 - 2 * s) * 2 ^ s) ≤ 3 * ((s + i : ℕ) + 1 : ℤ) ^ 2 * 2 ^ (s + i) := by
    rw [pow_add]
    have : (3 * (s : ℤ) ^ 2 - 2 * s) ≤ 3 * ((s + i : ℕ) + 1 : ℤ) ^ 2 := by push_cast; nlinarith
    have hp : (0 : ℤ) ≤ 2 ^ i * 2 ^ s := by positivity
    nlinarith
  exact_mod_cast h1.trans h2

/-- Numerals of `t` digits with suffix discrepancy above `lam` are few. -/
theorem card_disc_large (t lam : ℕ) :
    ((Finset.range (2 ^ t)).filter (fun x => lam < disc (pad t x))).card * lam ^ 4 ≤
      3 * (t + 1) ^ 3 * 2 ^ t := by
  have hsub : (Finset.range (2 ^ t)).filter (fun x => lam < disc (pad t x)) ⊆
      (Finset.range (t + 1)).biUnion
        (fun s => (Finset.range (2 ^ t)).filter (fun x => lam < (bal (pad s x)).natAbs)) := by
    intro x hx
    rw [Finset.mem_filter] at hx
    obtain ⟨s, hs, h⟩ := exists_bal_of_disc x lam t hx.2
    exact Finset.mem_biUnion.mpr ⟨s, Finset.mem_range.mpr (by omega), Finset.mem_filter.mpr ⟨hx.1, h⟩⟩
  calc _ ≤ ((Finset.range (t + 1)).biUnion
        (fun s => (Finset.range (2 ^ t)).filter (fun x => lam < (bal (pad s x)).natAbs))).card *
          lam ^ 4 := Nat.mul_le_mul_right _ (Finset.card_le_card hsub)
    _ ≤ (∑ s ∈ Finset.range (t + 1),
          ((Finset.range (2 ^ t)).filter (fun x => lam < (bal (pad s x)).natAbs)).card) * lam ^ 4 :=
        Nat.mul_le_mul_right _ Finset.card_biUnion_le
    _ = ∑ s ∈ Finset.range (t + 1),
          ((Finset.range (2 ^ t)).filter (fun x => lam < (bal (pad s x)).natAbs)).card * lam ^ 4 :=
        Finset.sum_mul _ _ _
    _ ≤ ∑ s ∈ Finset.range (t + 1), 3 * (t + 1) ^ 2 * 2 ^ t :=
        Finset.sum_le_sum fun s hs => card_bal_large t s lam (by
          have := Finset.mem_range.mp hs; omega)
    _ = 3 * (t + 1) ^ 3 * 2 ^ t := by simp; ring

/-- The low `G` digits of `M (2^G + W) + c` run injectively over `W < 2^G` (`M` odd). -/
theorem card_low_le (M c G : ℕ) (hM : Odd M) (P : ℕ → Prop) [DecidablePred P] :
    ((Finset.range (2 ^ G)).filter (fun W => P ((M * (2 ^ G + W) + c) % 2 ^ G))).card ≤
      ((Finset.range (2 ^ G)).filter P).card := by
  apply Finset.card_le_card_of_injOn (fun W => (M * (2 ^ G + W) + c) % 2 ^ G)
  · intro W hW
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hW ⊢
    exact ⟨Nat.mod_lt _ (by positivity), hW.2⟩
  · intro W1 hW1 W2 hW2 h
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hW1 hW2
    have hcop : Nat.Coprime (2 ^ G) M :=
      Nat.Coprime.pow_left _ (Nat.coprime_two_left.mpr hM)
    have h1 : M * (2 ^ G + W1) + c ≡ M * (2 ^ G + W2) + c [MOD 2 ^ G] := h
    have h2 := Nat.ModEq.cancel_left_of_coprime hcop (Nat.ModEq.add_right_cancel' c h1)
    have h3 := Nat.ModEq.add_left_cancel' (2 ^ G) h2
    have := Nat.ModEq.eq_of_lt_of_lt h3 hW1.1 hW2.1
    exact this

/-- The high part `(M (2^G + W) + c) / 2^G` takes each value at most
`2^G / M + 1` times. -/
theorem card_high_le (M c G t : ℕ) (hM : 0 < M) (P : ℕ → Prop) [DecidablePred P]
    (hbound : ∀ W < 2 ^ G, (M * (2 ^ G + W) + c) / 2 ^ G < 2 ^ t) :
    ((Finset.range (2 ^ G)).filter (fun W => P ((M * (2 ^ G + W) + c) / 2 ^ G))).card ≤
      (2 ^ G / M + 1) * ((Finset.range (2 ^ t)).filter P).card := by
  apply Finset.card_le_mul_card_image_of_maps_to (f := fun W => (M * (2 ^ G + W) + c) / 2 ^ G)
  · intro W hW
    rw [Finset.mem_filter, Finset.mem_range] at hW ⊢
    exact ⟨hbound W hW.1, hW.2⟩
  · intro h _
    set S := ((Finset.range (2 ^ G)).filter
      (fun W => P ((M * (2 ^ G + W) + c) / 2 ^ G))).filter
        (fun W => (M * (2 ^ G + W) + c) / 2 ^ G = h)
    rcases S.eq_empty_or_nonempty with hS | hS
    · rw [hS]; simp
    have hsub : S ⊆ Finset.Icc (S.min' hS) (S.min' hS + 2 ^ G / M) := by
      intro W hW
      have hm := S.min'_mem hS
      have hle := S.min'_le W hW
      set m0 := S.min' hS
      rw [Finset.mem_filter] at hW hm
      rw [Finset.mem_Icc]
      refine ⟨hle, ?_⟩
      obtain ⟨δ, rfl⟩ := Nat.exists_eq_add_of_le hle
      have hA := Nat.div_mul_le_self (M * (2 ^ G + m0) + c) (2 ^ G)
      have hB := Nat.lt_div_mul_add (a := M * (2 ^ G + (m0 + δ)) + c) (b := 2 ^ G) (by positivity)
      rw [hW.2] at hB
      rw [hm.2] at hA
      have hexp : M * (2 ^ G + (m0 + δ)) + c = M * (2 ^ G + m0) + c + δ * M := by ring
      have : δ * M ≤ 2 ^ G := by omega
      have := (Nat.le_div_iff_mul_le hM).mpr this
      omega
    calc S.card ≤ (Finset.Icc (S.min' hS) (S.min' hS + 2 ^ G / M)).card := Finset.card_le_card hsub
      _ = 2 ^ G / M + 1 := by rw [Nat.card_Icc]; generalize 2 ^ G / M = q; omega
/-! ## The guarded wall: the block `11011011010` and its affine map

The parity block `11011011010` (length 11, seven odd steps) has the
affine map `n -> (2187 n + 3767) / 2^11` and `D = 2187 - 2^11 = 139`.
In the coordinate `Y n = 139 n + 3767` one block multiplies by
`2187 / 2^11`. -/

/-- The block coordinate `Y n = D n + b`. -/
def wallY (n : ℕ) : ℕ := 139 * n + 3767

/-- The residue modulo `2^22` of two consecutive blocks. -/
def wallR : ℕ := 2776059

theorem collatzT_ge_half (n : ℕ) : n ≤ 2 * collatzT n := by
  unfold collatzT; split_ifs <;> omega

theorem collatzT_mod_three (n : ℕ) (h : n % 3 ≠ 0) : collatzT n % 3 ≠ 0 := by
  unfold collatzT; split_ifs <;> omega

theorem iterate_mod_three (n : ℕ) (h : n % 3 ≠ 0) : ∀ k, collatzT^[k] n % 3 ≠ 0 := by
  intro k
  induction k with
  | zero => exact h
  | succ k ih => rw [Function.iterate_succ_apply']; exact collatzT_mod_three _ ih

theorem two_pow_le_iterate (n : ℕ) : ∀ k, n ≤ 2 ^ k * collatzT^[k] n := by
  intro k
  induction k generalizing n with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply]
    have h1 := collatzT_ge_half n
    have h2 := ih (collatzT n)
    calc n ≤ 2 * collatzT n := h1
      _ ≤ 2 * (2 ^ k * collatzT^[k] (collatzT n)) := Nat.mul_le_mul_left _ h2
      _ = _ := by ring

theorem collatzT_affine (e C x t : ℕ) :
    collatzT (2 ^ (e + 1) * C * x + t) =
      2 ^ e * (if t % 2 = 1 then 3 * C else C) * x + collatzT t := by
  have hP : 2 ^ (e + 1) * C * x = 2 * (2 ^ e * C * x) := by ring
  rw [hP]
  generalize hq : 2 ^ e * C * x = q
  unfold collatzT
  split_ifs with h1 h2 h2 <;> first
    | omega
    | (have : 2 ^ e * (3 * C) * x = 3 * q := by rw [← hq]; ring
       omega)

/-- The odd-step multiplier accumulated along the orbit of `wallR`. -/
def wallCoeff : ℕ → ℕ
  | 0 => 1
  | k + 1 => if collatzT^[k] wallR % 2 = 1 then 3 * wallCoeff k else wallCoeff k

theorem wall_iterate (x : ℕ) : ∀ k ≤ 22,
    collatzT^[k] (2 ^ 22 * x + wallR) = 2 ^ (22 - k) * wallCoeff k * x + collatzT^[k] wallR := by
  intro k
  induction k with
  | zero => intro _; simp [wallCoeff]
  | succ k ih =>
    intro hk
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih (by omega),
      show 22 - k = (22 - (k + 1)) + 1 by omega, collatzT_affine]
    simp only [wallCoeff]

theorem wallCoeff_eleven : wallCoeff 11 = 2187 := by decide +kernel

theorem wall_eleven : collatzT^[11] wallR = 2964475 := by decide +kernel

theorem wall_guard : ∀ k ≤ 14, collatzT^[k] wallR % 8 ≠ 7 := by decide +kernel

/-- One guarded block: if `2^22` divides `Y n`, the next eleven steps
follow the block, multiply `Y` by `2187 / 2^11`, and every point among
them has its next five points off `7 mod 8`. -/
theorem wall_block (n : ℕ) (h : 2 ^ 22 ∣ wallY n) :
    2 ^ 11 * wallY (collatzT^[11] n) = 2187 * wallY n ∧
      ∀ i < 11, ∀ i' ≤ 4, collatzT^[i'] (collatzT^[i] n) % 8 ≠ 7 := by
  have hr : n % 2 ^ 22 = wallR := by
    have h1 : 139 * n + 3767 ≡ 139 * wallR + 3767 [MOD 2 ^ 22] := by
      have a : (139 * n + 3767) % 2 ^ 22 = 0 := Nat.mod_eq_zero_of_dvd h
      have b : (139 * wallR + 3767) % 2 ^ 22 = 0 := by decide +kernel
      unfold Nat.ModEq
      rw [a, b]
    have hcop : Nat.Coprime (2 ^ 22) 139 := by norm_num
    have h2 := Nat.ModEq.cancel_left_of_coprime hcop (Nat.ModEq.add_right_cancel' 3767 h1)
    have : wallR < 2 ^ 22 := by unfold wallR; norm_num
    rw [h2, Nat.mod_eq_of_lt this]
  have hn : n = 2 ^ 22 * (n / 2 ^ 22) + wallR := by rw [← hr, Nat.div_add_mod]
  set x := n / 2 ^ 22
  refine ⟨?_, ?_⟩
  · rw [hn, wall_iterate x 11 (by norm_num), wallCoeff_eleven, wall_eleven]
    unfold wallY wallR
    ring
  · intro i hi i' hi'
    rw [← Function.iterate_add_apply, hn, wall_iterate x (i' + i) (by omega)]
    have h8 : 2 ^ (22 - (i' + i)) = 8 * 2 ^ (19 - (i' + i)) := by
      rw [show 22 - (i' + i) = 3 + (19 - (i' + i)) by omega, pow_add]; norm_num
    rw [h8, show 8 * 2 ^ (19 - (i' + i)) * wallCoeff (i' + i) * x =
      8 * (2 ^ (19 - (i' + i)) * wallCoeff (i' + i) * x) by ring, Nat.mul_add_mod]
    exact wall_guard (i' + i) (by omega)

/-- Iterated blocks: `Y` is multiplied by `2187^β / 2^(11 β)`. -/
theorem wall_orbit : ∀ β n s c : ℕ, 22 ≤ s → wallY n = 2 ^ (s + 11 * β) * c →
    wallY (collatzT^[11 * β] n) = 2187 ^ β * 2 ^ s * c := by
  intro β
  induction β with
  | zero => intro n s c _ h; simpa using h
  | succ β ih =>
    intro n s c hs h
    have hdvd : 2 ^ 22 ∣ wallY n := by
      rw [h]
      exact Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) c
    have hb := (wall_block n hdvd).1
    have h1 : wallY (collatzT^[11] n) = 2 ^ (s + 11 * β) * (2187 * c) := by
      have : 2 ^ 11 * wallY (collatzT^[11] n) = 2 ^ 11 * (2 ^ (s + 11 * β) * (2187 * c)) := by
        rw [hb, h, show s + 11 * (β + 1) = 11 + (s + 11 * β) by ring, pow_add]; ring
      exact Nat.eq_of_mul_eq_mul_left (by positivity) this
    rw [show 11 * (β + 1) = 11 * β + 11 by ring, Function.iterate_add_apply,
      ih _ s _ hs h1]
    ring

/-- Every point of `B` blocks from a start with `2^(s + 11 B) ∣ Y`
(`s ≥ 22`) is guarded modulo 8 and at least the start divided by `2^11`. -/
theorem wall_points (n s c B : ℕ) (hs : 22 ≤ s) (h : wallY n = 2 ^ (s + 11 * B) * c) :
    ∀ k ≤ 11 * B, (∀ i' ≤ 4, collatzT^[i'] (collatzT^[k] n) % 8 ≠ 7) ∧
      n ≤ 2 ^ 11 * collatzT^[k] n := by
  intro k hk
  have hk' : k = 11 * (k / 11) + k % 11 := (Nat.div_add_mod k 11).symm
  set β := k / 11
  set ρ := k % 11
  have hβ : β ≤ B := by omega
  have hY := wall_orbit β n (s + 11 * (B - β)) c (by omega)
    (by rw [h]; congr 2; omega)
  have hdvd : 2 ^ 22 ∣ wallY (collatzT^[11 * β] n) := by
    rw [hY]
    exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (pow_dvd_pow 2 (by omega : 22 ≤ s + 11 * (B - β))) _) _
  have hρ : ρ < 11 := Nat.mod_lt _ (by norm_num)
  rw [hk', Nat.add_comm, Function.iterate_add_apply]
  refine ⟨(wall_block _ hdvd).2 ρ hρ, ?_⟩
  -- block starts do not decrease
  have hge : wallY n ≤ wallY (collatzT^[11 * β] n) := by
    rw [hY, h]
    have h2187 : 2 ^ (11 * β) ≤ 2187 ^ β := by
      rw [pow_mul]; exact Nat.pow_le_pow_left (by norm_num) β
    calc 2 ^ (s + 11 * B) * c = 2 ^ (11 * β) * 2 ^ (s + 11 * (B - β)) * c := by
          rw [← pow_add]; congr 2; omega
      _ ≤ 2187 ^ β * 2 ^ (s + 11 * (B - β)) * c := by
          apply Nat.mul_le_mul_right; exact Nat.mul_le_mul_right _ h2187
  have hge' : n ≤ collatzT^[11 * β] n := by unfold wallY at hge; omega
  have h2 := two_pow_le_iterate (collatzT^[11 * β] n) ρ
  have h3 : 2 ^ ρ ≤ 2 ^ 11 := Nat.pow_le_pow_right (by norm_num) hρ.le
  calc n ≤ 2 ^ ρ * collatzT^[ρ] (collatzT^[11 * β] n) := hge'.trans h2
    _ ≤ _ := Nat.mul_le_mul_right _ h3
/-! ## The 2-adic tail of the wall

The low digits of every chain point are those of the 2-adic fixed point
`-3767/139`, produced by the binary-division carry `u -> (u + 139 (u mod 2)) / 2`. -/

/-- One carry step of the binary division by `139`. -/
def carryStep (u : ℕ) : ℕ := (u + 139 * (u % 2)) / 2

/-- The carries `u_S`, from `u_0 = 3767`. -/
def carryU : ℕ → ℕ
  | 0 => 3767
  | S + 1 => carryStep (carryU S)

/-- The residues `r_S` of `-3767/139` modulo `2^S`. -/
def carryR : ℕ → ℕ
  | 0 => 0
  | S + 1 => carryR S + 2 ^ S * (carryU S % 2)

/-- The running balance of the digits `u_i mod 2`, `i < S`. -/
def tailBal : ℕ → ℤ
  | 0 => 0
  | S + 1 => (if carryU S % 2 = 1 then 1 else -1) + tailBal S

theorem carry_inv (S : ℕ) : 139 * carryR S + 3767 = 2 ^ S * carryU S ∧ carryR S < 2 ^ S := by
  induction S with
  | zero => simp [carryR, carryU]
  | succ S ih =>
    obtain ⟨h1, h2⟩ := ih
    have hb : carryU S % 2 ≤ 1 := by omega
    have he : carryU S + 139 * (carryU S % 2) = 2 * carryStep (carryU S) := by
      unfold carryStep; omega
    refine ⟨?_, ?_⟩
    · simp only [carryR, carryU, pow_succ]
      calc 139 * (carryR S + 2 ^ S * (carryU S % 2)) + 3767
          = 2 ^ S * (carryU S + 139 * (carryU S % 2)) := by rw [mul_add, add_right_comm, h1]; ring
        _ = _ := by rw [he]; ring
    · simp only [carryR, pow_succ]
      have : 2 ^ S * (carryU S % 2) ≤ 2 ^ S * 1 := Nat.mul_le_mul_left _ hb
      omega

theorem carryU_le (S : ℕ) (hS : 12 ≤ S) : carryU S ≤ 139 := by
  obtain ⟨h1, h2⟩ := carry_inv S
  have h12 : 2 ^ 12 ≤ 2 ^ S := Nat.pow_le_pow_right (by norm_num) hS
  by_contra hc
  have : 2 ^ S * 140 ≤ 2 ^ S * carryU S := Nat.mul_le_mul_left _ (by omega)
  have : 139 * carryR S < 139 * 2 ^ S := by omega
  omega

/-- Decomposition of a point with `2^S ∣ Y`: its low `S` digits are
`r_S`, and its high part is `(w - u_S) / 139`. -/
theorem decomp (n S w : ℕ) (h : wallY n = 2 ^ S * w) :
    n % 2 ^ S = carryR S ∧ 139 * (n / 2 ^ S) + carryU S = w := by
  obtain ⟨i1, i2⟩ := carry_inv S
  have hr : n % 2 ^ S = carryR S := by
    have h1 : 139 * n + 3767 ≡ 139 * carryR S + 3767 [MOD 2 ^ S] := by
      unfold Nat.ModEq
      have a : (139 * n + 3767) % 2 ^ S = 0 := by
        rw [show 139 * n + 3767 = wallY n from rfl, h, Nat.mul_mod_right]
      rw [a, i1, Nat.mul_mod_right]
    have hcop : Nat.Coprime (2 ^ S) 139 := Nat.Coprime.pow_left _ (by norm_num)
    have h2 := Nat.ModEq.cancel_left_of_coprime hcop (Nat.ModEq.add_right_cancel' 3767 h1)
    rw [h2, Nat.mod_eq_of_lt i2]
  refine ⟨hr, ?_⟩
  have hn : n = 2 ^ S * (n / 2 ^ S) + carryR S := by rw [← hr, Nat.div_add_mod]
  have : 2 ^ S * (139 * (n / 2 ^ S) + carryU S) = 2 ^ S * w := by
    rw [← h]
    unfold wallY
    conv_rhs => rw [hn]
    rw [mul_add, ← i1]; ring
  exact Nat.eq_of_mul_eq_mul_left (by positivity) this

theorem pad_carryR_succ (S : ℕ) :
    pad (S + 1) (carryR (S + 1)) = decide (carryU S % 2 = 1) :: pad S (carryR S) := by
  have i2 := (carry_inv S).2
  have hb : carryU S % 2 < 2 := Nat.mod_lt _ (by norm_num)
  rw [pad]
  congr 1
  · rw [Nat.testBit_eq_decide_div_mod_eq, carryR]
    have : (carryR S + 2 ^ S * (carryU S % 2)) / 2 ^ S = carryU S % 2 := by
      rw [Nat.add_comm, Nat.mul_add_div (by positivity), Nat.div_eq_of_lt i2, add_zero]
    rw [this, Nat.mod_eq_of_lt hb]
  · rw [← pad_mod S (carryR (S + 1)), carryR, Nat.add_mul_mod_self_left,
      Nat.mod_eq_of_lt i2]

theorem bal_pad_carryR (S : ℕ) : bal (pad S (carryR S)) = tailBal S := by
  induction S with
  | zero => simp [pad, bal, tailBal]
  | succ S ih =>
    rw [pad_carryR_succ, bal, ih, tailBal]
    by_cases h : carryU S % 2 = 1 <;> simp [h]

theorem carryU_period : ∀ i, carryU (11 + i + 138) = carryU (11 + i) := by
  intro i
  induction i with
  | zero => decide +kernel
  | succ i ih =>
    rw [show 11 + (i + 1) + 138 = (11 + i + 138) + 1 by omega, carryU, ih,
      show 11 + (i + 1) = (11 + i) + 1 by omega, carryU]

theorem tailBal_period : ∀ i, tailBal (11 + i + 138) = tailBal (11 + i) := by
  intro i
  induction i with
  | zero => decide +kernel
  | succ i ih =>
    rw [show 11 + (i + 1) + 138 = (11 + i + 138) + 1 by omega, tailBal, ih, carryU_period,
      show 11 + (i + 1) = (11 + i) + 1 by omega, tailBal]

theorem tailBal_small : ∀ s < 150, (tailBal s).natAbs ≤ 17 := by decide +kernel

theorem tailBal_bound (s : ℕ) : (tailBal s).natAbs ≤ 17 := by
  induction s using Nat.strong_induction_on with
  | _ s ih =>
    by_cases hs : s < 150
    · exact tailBal_small s hs
    · have := tailBal_period (s - 149)
      rw [show 11 + (s - 149) + 138 = s by omega] at this
      rw [this]
      exact ih _ (by omega)

/-- The 2-adic tail has bounded suffix discrepancy. -/
theorem disc_pad_carryR (S : ℕ) : disc (pad S (carryR S)) ≤ 17 := by
  induction S with
  | zero => simp [pad, disc]
  | succ S ih =>
    rw [pad_carryR_succ, disc, ← pad_carryR_succ, bal_pad_carryR]
    exact max_le (tailBal_bound _) ih
/-! ## A free parameter good for every endpoint at once -/

theorem card_bad_le (G M c t lam0 : ℕ) (hMo : Odd M) (hMG : M ≤ 2 ^ G) (ht8 : 2 ^ t ≤ 8 * M)
    (htG : t ≤ G) (hh : ∀ W < 2 ^ G, (M * (2 ^ G + W) + c) / 2 ^ G < 2 ^ t) :
    ((Finset.range (2 ^ G)).filter (fun W =>
        lam0 < disc (pad t ((M * (2 ^ G + W) + c) / 2 ^ G)) ∨
        lam0 < disc (pad G ((M * (2 ^ G + W) + c) % 2 ^ G)))).card * lam0 ^ 4 ≤
      51 * (G + 1) ^ 3 * 2 ^ G := by
  have hM0 : 0 < M := hMo.pos
  rw [Finset.filter_or]
  have hu := Finset.card_union_le
    ((Finset.range (2 ^ G)).filter (fun W => lam0 < disc (pad t ((M * (2 ^ G + W) + c) / 2 ^ G))))
    ((Finset.range (2 ^ G)).filter (fun W => lam0 < disc (pad G ((M * (2 ^ G + W) + c) % 2 ^ G))))
  have hA := card_high_le M c G t hM0 (fun h => lam0 < disc (pad t h)) hh
  have hB := card_low_le M c G hMo (fun x => lam0 < disc (pad G x))
  have cA := card_disc_large t lam0
  have cB := card_disc_large G lam0
  set a := ((Finset.range (2 ^ G)).filter
    (fun W => lam0 < disc (pad t ((M * (2 ^ G + W) + c) / 2 ^ G)))).card
  set b := ((Finset.range (2 ^ G)).filter
    (fun W => lam0 < disc (pad G ((M * (2 ^ G + W) + c) % 2 ^ G)))).card
  set A := ((Finset.range (2 ^ t)).filter (fun h => lam0 < disc (pad t h))).card
  set B := ((Finset.range (2 ^ G)).filter (fun x => lam0 < disc (pad G x))).card
  have hdm : 2 ^ G / M * M ≤ 2 ^ G := Nat.div_mul_le_self _ _
  have hq : (2 ^ G / M + 1) * 2 ^ t ≤ 16 * 2 ^ G := by
    calc (2 ^ G / M + 1) * 2 ^ t ≤ (2 ^ G / M + 1) * (8 * M) := Nat.mul_le_mul_left _ ht8
      _ = 8 * (2 ^ G / M * M + M) := by ring
      _ ≤ 8 * (2 ^ G + 2 ^ G) := by omega
      _ = 16 * 2 ^ G := by ring
  have ht3 : (t + 1) ^ 3 ≤ (G + 1) ^ 3 := Nat.pow_le_pow_left (by omega) 3
  have e1 : a * lam0 ^ 4 ≤ 48 * (G + 1) ^ 3 * 2 ^ G := by
    calc a * lam0 ^ 4 ≤ (2 ^ G / M + 1) * A * lam0 ^ 4 := Nat.mul_le_mul_right _ hA
      _ = (2 ^ G / M + 1) * (A * lam0 ^ 4) := by ring
      _ ≤ (2 ^ G / M + 1) * (3 * (t + 1) ^ 3 * 2 ^ t) := Nat.mul_le_mul_left _ cA
      _ = 3 * (t + 1) ^ 3 * ((2 ^ G / M + 1) * 2 ^ t) := by ring
      _ ≤ 3 * (G + 1) ^ 3 * (16 * 2 ^ G) := Nat.mul_le_mul (Nat.mul_le_mul_left _ ht3) hq
      _ = 48 * (G + 1) ^ 3 * 2 ^ G := by ring
  have e2 : b * lam0 ^ 4 ≤ 3 * (G + 1) ^ 3 * 2 ^ G :=
    (Nat.mul_le_mul_right _ hB).trans cB
  calc _ ≤ (a + b) * lam0 ^ 4 := Nat.mul_le_mul_right _ hu
    _ = a * lam0 ^ 4 + b * lam0 ^ 4 := by ring
    _ ≤ 48 * (G + 1) ^ 3 * 2 ^ G + 3 * (G + 1) ^ 3 * 2 ^ G := Nat.add_le_add e1 e2
    _ = 51 * (G + 1) ^ 3 * 2 ^ G := by ring

theorem exists_good (G L lam0 : ℕ) (M c t : ℕ → ℕ)
    (hMo : ∀ j ≤ L, Odd (M j)) (hMG : ∀ j ≤ L, M j ≤ 2 ^ G)
    (ht8 : ∀ j ≤ L, 2 ^ t j ≤ 8 * M j) (htG : ∀ j ≤ L, t j ≤ G)
    (hh : ∀ j ≤ L, ∀ W < 2 ^ G, (M j * (2 ^ G + W) + c j) / 2 ^ G < 2 ^ t j)
    (hC : 51 * (L + 1) * (G + 1) ^ 3 < lam0 ^ 4) :
    ∃ W < 2 ^ G, ∀ j ≤ L,
      disc (pad (t j) ((M j * (2 ^ G + W) + c j) / 2 ^ G)) ≤ lam0 ∧
      disc (pad G ((M j * (2 ^ G + W) + c j) % 2 ^ G)) ≤ lam0 := by
  set Bad := fun j => (Finset.range (2 ^ G)).filter (fun W =>
    lam0 < disc (pad (t j) ((M j * (2 ^ G + W) + c j) / 2 ^ G)) ∨
    lam0 < disc (pad G ((M j * (2 ^ G + W) + c j) % 2 ^ G)))
  set U := (Finset.range (L + 1)).biUnion Bad
  have hU : U.card * lam0 ^ 4 ≤ (L + 1) * (51 * (G + 1) ^ 3 * 2 ^ G) := by
    calc U.card * lam0 ^ 4 ≤ (∑ j ∈ Finset.range (L + 1), (Bad j).card) * lam0 ^ 4 :=
          Nat.mul_le_mul_right _ Finset.card_biUnion_le
      _ = ∑ j ∈ Finset.range (L + 1), (Bad j).card * lam0 ^ 4 := Finset.sum_mul _ _ _
      _ ≤ ∑ j ∈ Finset.range (L + 1), 51 * (G + 1) ^ 3 * 2 ^ G :=
          Finset.sum_le_sum fun j hj => by
            have hj : j ≤ L := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
            exact card_bad_le G (M j) (c j) (t j) lam0 (hMo j hj) (hMG j hj) (ht8 j hj) (htG j hj)
              (hh j hj)
      _ = _ := by simp
  have hlt : U.card < (Finset.range (2 ^ G)).card := by
    rw [Finset.card_range]
    have h1 : U.card * lam0 ^ 4 < 2 ^ G * lam0 ^ 4 := by
      calc U.card * lam0 ^ 4 ≤ (L + 1) * (51 * (G + 1) ^ 3 * 2 ^ G) := hU
        _ = 51 * (L + 1) * (G + 1) ^ 3 * 2 ^ G := by ring
        _ < lam0 ^ 4 * 2 ^ G := Nat.mul_lt_mul_of_pos_right hC (by positivity)
        _ = 2 ^ G * lam0 ^ 4 := by ring
    exact Nat.lt_of_mul_lt_mul_right h1
  obtain ⟨W, hW, hWU⟩ := Finset.exists_mem_notMem_of_card_lt_card hlt
  refine ⟨W, Finset.mem_range.mp hW, fun j hj => ?_⟩
  have : W ∉ Bad j := fun h =>
    hWU (Finset.mem_biUnion.mpr ⟨j, Finset.mem_range.mpr (by omega), h⟩)
  simp only [Bad, Finset.mem_filter, not_and, not_or, not_lt] at this
  exact this hW
/-! ## The chain points of the balanced wall -/

theorem exists_z0 (S : ℕ) : ∃ z0, 417 ≤ z0 ∧ z0 < 834 ∧ 2 ^ S * z0 % 417 = 153 := by
  refine ⟨2 ^ (137 * S) * 153 % 417 + 417, by omega, by omega, ?_⟩
  have h138 : 2 ^ 138 % 417 = 1 := by norm_num
  have hpow : 2 ^ (138 * S) % 417 = 1 := by
    rw [pow_mul, Nat.pow_mod, h138, one_pow]; norm_num
  rw [mul_add, Nat.add_mul_mod_self_right, Nat.mul_mod_mod, ← mul_assoc, ← pow_add,
    show S + 137 * S = 138 * S by ring, Nat.mul_mod, hpow]

/-- The free parameter `z = z0 + 417 (2^G + W)`. -/
def zW (z0 G W : ℕ) : ℕ := z0 + 417 * (2 ^ G + W)

/-- The chain start: `Y n_0 = 2^(44 + 11 R L) z`. -/
def startPt (R L z0 G W : ℕ) : ℕ := (2 ^ (44 + 11 * (R * L)) * zW z0 G W - 3767) / 139

/-- The chain endpoints `n_j = T^(11 R j) (n_0)`. -/
def chainPt (R L z0 G W j : ℕ) : ℕ := collatzT^[11 * (R * j)] (startPt R L z0 G W)

/-- The length of the 2-adic tail of `n_j`. -/
def lowLen (R L j : ℕ) : ℕ := 44 + 11 * (R * (L - j))

/-- The slope `M_j = 3 * 2187^(R j)` of the high part of `n_j` in the free parameter. -/
def slope (R j : ℕ) : ℕ := 3 * 2187 ^ (R * j)

/-- The offset `c_j` of the high part of `n_j`. -/
def offset (R L z0 j : ℕ) : ℕ := (2187 ^ (R * j) * z0 - carryU (lowLen R L j)) / 139

section chain

variable (R L z0 G W : ℕ)

theorem startPt_spec (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) :
    wallY (startPt R L z0 G W) = 2 ^ (44 + 11 * (R * L)) * zW z0 G W ∧
      startPt R L z0 G W % 3 = 1 := by
  set X := 2 ^ (44 + 11 * (R * L)) * zW z0 G W with hX
  have h1 : X % 417 = 153 := by
    rw [hX, zW, mul_add, show 2 ^ (44 + 11 * (R * L)) * (417 * (2 ^ G + W)) =
      417 * (2 ^ (44 + 11 * (R * L)) * (2 ^ G + W)) by ring, Nat.add_mul_mod_self_left, hz]
  have h2 : 3767 ≤ X := by
    have : 2 ^ 44 ≤ 2 ^ (44 + 11 * (R * L)) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have : 1 ≤ zW z0 G W := by
      have := Nat.one_le_two_pow (n := G); unfold zW; nlinarith
    calc 3767 ≤ 2 ^ 44 * 1 := by norm_num
      _ ≤ X := Nat.mul_le_mul (by assumption) this
  unfold startPt wallY
  rw [← hX]
  omega

theorem chainPt_Y (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) (j : ℕ) (hj : j ≤ L) :
    wallY (chainPt R L z0 G W j) = 2 ^ lowLen R L j * (2187 ^ (R * j) * zW z0 G W) := by
  have hRL : R * (L - j) + R * j = R * L := by rw [← Nat.mul_add, Nat.sub_add_cancel hj]
  have := wall_orbit (R * j) (startPt R L z0 G W) (lowLen R L j) (zW z0 G W)
    (by unfold lowLen; omega)
    (by rw [(startPt_spec R L z0 G W hz).1]; unfold lowLen; congr 2; omega)
  unfold chainPt
  rw [this]; ring

theorem chainPt_decomp (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) (hz0 : 417 ≤ z0)
    (j : ℕ) (hj : j ≤ L) :
    chainPt R L z0 G W j % 2 ^ lowLen R L j = carryR (lowLen R L j) ∧
      chainPt R L z0 G W j / 2 ^ lowLen R L j = slope R j * (2 ^ G + W) + offset R L z0 j := by
  obtain ⟨h1, h2⟩ := decomp _ _ _ (chainPt_Y R L z0 G W hz j hj)
  refine ⟨h1, ?_⟩
  have hu : carryU (lowLen R L j) ≤ 139 := carryU_le _ (by unfold lowLen; omega)
  have hA : 1 ≤ 2187 ^ (R * j) := Nat.one_le_pow _ _ (by norm_num)
  have hAz : 417 ≤ 2187 ^ (R * j) * z0 := by nlinarith
  have hexp : 2187 ^ (R * j) * zW z0 G W =
      2187 ^ (R * j) * z0 + 139 * (slope R j * (2 ^ G + W)) := by
    unfold zW slope; ring
  rw [hexp] at h2
  unfold offset
  generalize 2187 ^ (R * j) * z0 = P at h2 hAz ⊢
  generalize slope R j * (2 ^ G + W) = Q at h2 ⊢
  omega

theorem offset_lt (hz0 : z0 < 834) (j : ℕ) : offset R L z0 j < 2 * slope R j := by
  unfold offset slope
  have hA : 0 < 2187 ^ (R * j) := by positivity
  have : 2187 ^ (R * j) * z0 < 2187 ^ (R * j) * 834 := Nat.mul_lt_mul_of_pos_left hz0 hA
  rw [Nat.div_lt_iff_lt_mul (by norm_num)]
  omega

end chain
/-- The high part `h_j` of `n_j` above its `G` middle digits. -/
def hiPart (R L z0 G W j : ℕ) : ℕ := (slope R j * (2 ^ G + W) + offset R L z0 j) / 2 ^ G

/-- The `G` middle digits `l_j` of `n_j`. -/
def midPart (R L z0 G W j : ℕ) : ℕ := (slope R j * (2 ^ G + W) + offset R L z0 j) % 2 ^ G

/-- The digit budget of the high part. -/
def hiLen (R j : ℕ) : ℕ := Nat.size (4 * slope R j)

section chain2

variable (R L z0 G W : ℕ)

theorem slope_odd (j : ℕ) : Odd (slope R j) := by
  unfold slope; exact Odd.mul (by decide) (Odd.pow (by decide))

theorem four_slope_lt (j : ℕ) (hj : j ≤ L) : 4 * slope R j < 2 ^ (4 + 12 * (R * L)) := by
  unfold slope
  have h1 : 2187 ^ (R * j) ≤ 4096 ^ (R * L) :=
    (Nat.pow_le_pow_left (by norm_num) _).trans
      (Nat.pow_le_pow_right (by norm_num) (Nat.mul_le_mul_left R hj))
  have h2 : (4096 : ℕ) ^ (R * L) = 2 ^ (12 * (R * L)) := by
    rw [show (4096 : ℕ) = 2 ^ 12 by norm_num, ← pow_mul]
  have h3 : 0 < 2187 ^ (R * j) := by positivity
  rw [pow_add, ← h2]
  omega

theorem slope_le (hG : 48 + 23 * (R * L) ≤ G) (j : ℕ) (hj : j ≤ L) : slope R j ≤ 2 ^ G := by
  have h1 := four_slope_lt R L j hj
  have h2 : 2 ^ (4 + 12 * (R * L)) ≤ 2 ^ G := Nat.pow_le_pow_right (by norm_num) (by omega)
  omega

theorem hiPart_lt (hz1 : z0 < 834) (hG : 48 + 23 * (R * L) ≤ G) (hW : W < 2 ^ G) (j : ℕ)
    (hj : j ≤ L) : hiPart R L z0 G W j < 4 * slope R j := by
  unfold hiPart
  rw [Nat.div_lt_iff_lt_mul (by positivity)]
  have h1 := offset_lt R L z0 hz1 j
  have h2 := slope_le R L G hG j hj
  have h3 : slope R j * W ≤ slope R j * 2 ^ G := Nat.mul_le_mul_left _ hW.le
  have h4 : slope R j * 1 ≤ slope R j * 2 ^ G := Nat.mul_le_mul_left _ Nat.one_le_two_pow
  rw [mul_add]
  have : 4 * slope R j * 2 ^ G = 4 * (slope R j * 2 ^ G) := by ring
  rw [this]
  omega

theorem hiLen_spec (hz1 : z0 < 834) (hG : 48 + 23 * (R * L) ≤ G) (hW : W < 2 ^ G) (j : ℕ)
    (hj : j ≤ L) :
    hiPart R L z0 G W j < 2 ^ hiLen R j ∧ 2 ^ hiLen R j ≤ 8 * slope R j ∧
      hiLen R j ≤ 4 + 12 * (R * L) := by
  have hpos : 0 < 4 * slope R j := by unfold slope; positivity
  refine ⟨(hiPart_lt R L z0 G W hz1 hG hW j hj).trans (Nat.lt_size_self _), ?_,
    Nat.size_le.mpr (four_slope_lt R L j hj)⟩
  unfold hiLen
  have hs : 0 < (4 * slope R j).size := Nat.size_pos.mpr hpos
  have := Nat.lt_size.mp (show (4 * slope R j).size - 1 < (4 * slope R j).size by omega)
  calc 2 ^ (4 * slope R j).size = 2 * 2 ^ ((4 * slope R j).size - 1) := by
        rw [← pow_succ']; congr 1; omega
    _ ≤ 2 * (4 * slope R j) := Nat.mul_le_mul_left _ this
    _ = 8 * slope R j := by ring

theorem chainPt_eq (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) (hz0 : 417 ≤ z0) (j : ℕ)
    (hj : j ≤ L) :
    chainPt R L z0 G W j = 2 ^ lowLen R L j *
      (2 ^ G * hiPart R L z0 G W j + midPart R L z0 G W j) + carryR (lowLen R L j) := by
  obtain ⟨h1, h2⟩ := chainPt_decomp R L z0 G W hz hz0 j hj
  unfold hiPart midPart
  rw [Nat.div_add_mod, ← h2, ← h1, Nat.div_add_mod]

theorem one_le_hiPart (j : ℕ) : 1 ≤ hiPart R L z0 G W j := by
  unfold hiPart
  rw [Nat.le_div_iff_mul_le (by positivity), one_mul]
  have : 1 ≤ slope R j := (slope_odd R j).pos
  have : 2 ^ G ≤ slope R j * (2 ^ G + W) :=
    calc 2 ^ G = 1 * 2 ^ G := (one_mul _).symm
      _ ≤ slope R j * (2 ^ G + W) := Nat.mul_le_mul this (Nat.le_add_right _ _)
  omega

theorem bin_chainPt (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) (hz0 : 417 ≤ z0) (j : ℕ)
    (hj : j ≤ L) :
    bin (chainPt R L z0 G W j) = (bin (hiPart R L z0 G W j) ++ pad G (midPart R L z0 G W j)) ++
      pad (lowLen R L j) (carryR (lowLen R L j)) := by
  have hm : midPart R L z0 G W j < 2 ^ G := Nat.mod_lt _ (by positivity)
  have hh := one_le_hiPart R L z0 G W j
  rw [chainPt_eq R L z0 G W hz hz0 j hj, bin_two_pow_mul_add _ _ _ (by positivity)
    (carry_inv _).2, bin_two_pow_mul_add _ _ _ hh hm]

theorem size_chainPt (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) (hz0 : 417 ≤ z0) (j : ℕ)
    (hj : j ≤ L) :
    (chainPt R L z0 G W j).size = (hiPart R L z0 G W j).size + G + lowLen R L j := by
  have hm : midPart R L z0 G W j < 2 ^ G := Nat.mod_lt _ (by positivity)
  have hh := one_le_hiPart R L z0 G W j
  rw [chainPt_eq R L z0 G W hz hz0 j hj, size_two_pow_mul_add _ _ _ (by positivity)
    (carry_inv _).2, size_two_pow_mul_add _ _ _ hh hm]

theorem disc_chainPt (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) (hz0 : 417 ≤ z0)
    (hz1 : z0 < 834) (hG : 48 + 23 * (R * L) ≤ G) (hW : W < 2 ^ G) (j : ℕ) (hj : j ≤ L) :
    disc (bin (chainPt R L z0 G W j)) ≤
      disc (pad (hiLen R j) (hiPart R L z0 G W j)) + disc (pad G (midPart R L z0 G W j)) + 17 := by
  rw [bin_chainPt R L z0 G W hz hz0 j hj]
  have h1 := disc_append (bin (hiPart R L z0 G W j) ++ pad G (midPart R L z0 G W j))
    (pad (lowLen R L j) (carryR (lowLen R L j)))
  have h2 := disc_append (bin (hiPart R L z0 G W j)) (pad G (midPart R L z0 G W j))
  have h3 := disc_bin_le_pad _ _ (hiLen_spec R L z0 G W hz1 hG hW j hj).1
  have h4 := disc_pad_carryR (lowLen R L j)
  omega

theorem size_chainPt_bounds (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) (hz0 : 417 ≤ z0)
    (hz1 : z0 < 834) (hG : 48 + 23 * (R * L) ≤ G) (hW : W < 2 ^ G) (j : ℕ) (hj : j ≤ L) :
    G ≤ (chainPt R L z0 G W j).size ∧ (chainPt R L z0 G W j).size ≤ 2 * G := by
  rw [size_chainPt R L z0 G W hz hz0 j hj]
  have h1 := (hiLen_spec R L z0 G W hz1 hG hW j hj)
  have h2 : (hiPart R L z0 G W j).size ≤ hiLen R j := Nat.size_le.mpr h1.1
  have h3 : R * (L - j) ≤ R * L := Nat.mul_le_mul_left _ (Nat.sub_le _ _)
  unfold lowLen
  omega

theorem chainPt_growth (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) (g : ℕ)
    (hR : 2 ^ (11 * R + g) ≤ 2187 ^ R) (j : ℕ) (hj : j + 1 ≤ L) :
    2 ^ g * chainPt R L z0 G W j ≤ chainPt R L z0 G W (j + 1) := by
  have h1 := chainPt_Y R L z0 G W hz j (by omega)
  have h2 := chainPt_Y R L z0 G W hz (j + 1) hj
  have hlow : lowLen R L j = lowLen R L (j + 1) + 11 * R := by
    unfold lowLen
    have : R * (L - j) = R * (L - (j + 1)) + R := by
      rw [← Nat.mul_succ]; congr 1; omega
    omega
  -- `2^(11 R) Y(n_(j+1)) = 2187^R Y(n_j)`
  have hrel : 2 ^ (11 * R) * wallY (chainPt R L z0 G W (j + 1)) =
      2187 ^ R * wallY (chainPt R L z0 G W j) := by
    rw [h1, h2, hlow, pow_add]; ring
  have hge : 2 ^ (11 * R) * (2 ^ g * wallY (chainPt R L z0 G W j)) ≤
      2 ^ (11 * R) * wallY (chainPt R L z0 G W (j + 1)) := by
    rw [hrel, ← mul_assoc, ← pow_add]
    exact Nat.mul_le_mul_right _ hR
  have hY := Nat.le_of_mul_le_mul_left hge (by positivity)
  unfold wallY at hY
  have h1g : 1 ≤ 2 ^ g := Nat.one_le_two_pow
  have : 2 ^ g * (139 * chainPt R L z0 G W j + 3767) =
      139 * (2 ^ g * chainPt R L z0 G W j) + 3767 * 2 ^ g := by ring
  rw [this] at hY
  omega

theorem chainPt_omega (hz : 2 ^ (44 + 11 * (R * L)) * z0 % 417 = 153) (H : ℕ) (hHG : H ≤ G)
    (k : ℕ) (hk : k ≤ 11 * (R * L)) : InOmega H (collatzT^[k] (startPt R L z0 G W)) := by
  obtain ⟨hY, h3⟩ := startPt_spec R L z0 G W hz
  obtain ⟨hg, hle⟩ := wall_points (startPt R L z0 G W) 44 (zW z0 G W) (R * L) (by norm_num) hY k hk
  refine ⟨?_, ?_, fun i hi => hg i hi⟩
  · -- the start is at least `2^11 H`
    have hH : H < 2 ^ G := hHG.trans_lt (Nat.lt_two_pow_self)
    have hz : 417 * H ≤ zW z0 G W := by unfold zW; nlinarith
    have hp : 2 ^ 44 ≤ 2 ^ (44 + 11 * (R * L)) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have : 2 ^ 44 * (417 * H) ≤ 2 ^ (44 + 11 * (R * L)) * zW z0 G W := Nat.mul_le_mul hp hz
    unfold wallY at hY
    have : 2 ^ 11 * H ≤ startPt R L z0 G W := by omega
    have h2 : 2 ^ 11 * H ≤ 2 ^ 11 * collatzT^[k] (startPt R L z0 G W) := this.trans hle
    exact Nat.le_of_mul_le_mul_left h2 (by positivity)
  · have := iterate_mod_three (startPt R L z0 G W) (by omega) k
    omega

end chain2

/-! ## The guarded chains -/

theorem two_pow_le_2187_pow (g : ℕ) : 2 ^ (11 * (11 * g) + g) ≤ 2187 ^ (11 * g) := by
  have h : (2 : ℕ) ^ 122 ≤ 2187 ^ 11 := by norm_num
  calc 2 ^ (11 * (11 * g) + g) = (2 ^ 122) ^ g := by rw [← pow_mul]; ring_nf
    _ ≤ (2187 ^ 11) ^ g := Nat.pow_le_pow_left h g
    _ = 2187 ^ (11 * g) := by rw [← pow_mul]

/-- The chosen discrepancy budget beats the union bound over all endpoints. -/
theorem param_ok (E L H d K l : ℕ) (hK : K = 1012 * E * L + 253 * L * (34 * E + 1) + 49 + H + 2 * d)
    (hl : l = 51 * (L + 1) * K ^ 3) :
    51 * (L + 1) * (48 + 23 * (11 * (2 * E * (2 * (l + 1) + 17) + 1) * L) + H + 2 * d + 1) ^ 3 <
      (l + 1) ^ 4 := by
  have hG : 48 + 23 * (11 * (2 * E * (2 * (l + 1) + 17) + 1) * L) + H + 2 * d + 1 ≤ K * (l + 1) := by
    have e : 48 + 23 * (11 * (2 * E * (2 * (l + 1) + 17) + 1) * L) + H + 2 * d + 1 =
        1012 * E * L * (l + 1) + (253 * L * (34 * E + 1) + 49 + H + 2 * d) := by ring
    have : (253 * L * (34 * E + 1) + 49 + H + 2 * d) ≤
        (253 * L * (34 * E + 1) + 49 + H + 2 * d) * (l + 1) := Nat.le_mul_of_pos_right _ (by omega)
    rw [e]
    calc _ ≤ 1012 * E * L * (l + 1) + (253 * L * (34 * E + 1) + 49 + H + 2 * d) * (l + 1) :=
          Nat.add_le_add_left this _
      _ = K * (l + 1) := by rw [hK]; ring
  have h3 := Nat.pow_le_pow_left hG 3
  calc 51 * (L + 1) * (48 + 23 * (11 * (2 * E * (2 * (l + 1) + 17) + 1) * L) + H + 2 * d + 1) ^ 3
      ≤ 51 * (L + 1) * (K * (l + 1)) ^ 3 := Nat.mul_le_mul_left _ h3
    _ = l * (l + 1) ^ 3 := by rw [hl]; ring
    _ < (l + 1) * (l + 1) ^ 3 := Nat.mul_lt_mul_of_pos_right (by omega) (by positivity)
    _ = (l + 1) ^ 4 := by ring

theorem guardedChains_holds : guardedChains := by
  intro d L H hd hL hH
  obtain ⟨K, hK⟩ : ∃ K, K = 1012 * 16 ^ d * L + 253 * L * (34 * 16 ^ d + 1) + 49 + H + 2 * d :=
    ⟨_, rfl⟩
  obtain ⟨l, hl⟩ : ∃ l, l = 51 * (L + 1) * K ^ 3 := ⟨_, rfl⟩
  obtain ⟨g, hg⟩ : ∃ g, g = 2 * 16 ^ d * (2 * (l + 1) + 17) + 1 := ⟨_, rfl⟩
  obtain ⟨R, hR⟩ : ∃ R, R = 11 * g := ⟨_, rfl⟩
  obtain ⟨G, hGdef⟩ : ∃ G, G = 48 + 23 * (R * L) + H + 2 * d := ⟨_, rfl⟩
  have hC : 51 * (L + 1) * (G + 1) ^ 3 < (l + 1) ^ 4 := by
    have := param_ok (16 ^ d) L H d K l hK hl
    rw [hGdef, hR, hg]
    convert this using 4
  obtain ⟨z0, hz0, hz1, hz⟩ := exists_z0 (44 + 11 * (R * L))
  have hG : 48 + 23 * (R * L) ≤ G := by omega
  have hHG : H ≤ G := by omega
  have hpos : (0 : ℕ) < 2 ^ G := by positivity
  obtain ⟨W, hW, hgood⟩ := exists_good G L (l + 1) (slope R) (offset R L z0) (hiLen R)
    (fun j _ => slope_odd R j) (fun j hj => slope_le R L G hG j hj)
    (fun j hj => (hiLen_spec R L z0 G 0 hz1 hG hpos j hj).2.1)
    (fun j hj => by have := (hiLen_spec R L z0 G 0 hz1 hG hpos j hj).2.2; omega)
    (fun j hj W hW => (hiLen_spec R L z0 G W hz1 hG hW j hj).1) hC
  have hRpos : 0 < R := by omega
  -- every endpoint is a point of the orbit of the start
  have hend : ∀ j ≤ L, InOmega H (chainPt R L z0 G W j) := fun j hj =>
    chainPt_omega R L z0 G W hz H hHG _ (Nat.mul_le_mul_left 11 (Nat.mul_le_mul_left R hj))
  -- the discrepancy of every endpoint is at most `2 (l + 1) + 17`
  have hdisc : ∀ j ≤ L, disc (bin (chainPt R L z0 G W j)) ≤ 2 * (l + 1) + 17 := fun j hj => by
    have := disc_chainPt R L z0 G W hz hz0 hz1 hG hW j hj
    have h2 : disc (pad (hiLen R j) (hiPart R L z0 G W j)) ≤ l + 1 ∧
        disc (pad G (midPart R L z0 G W j)) ≤ l + 1 := hgood j hj
    omega
  refine ⟨chainPt R L z0 G W, fun _ => 11 * R, fun j hj => ?_, fun j hj => ⟨by show 0 < 11 * R; omega, ?_, ?_⟩, ?_⟩
  · exact lt_of_lt_of_le hH (hend j hj).1
  · unfold chainPt
    rw [← Function.iterate_add_apply]
    congr 1; ring
  · intro i hi
    have hi : i ≤ 11 * R := hi
    unfold chainPt
    rw [← Function.iterate_add_apply]
    apply chainPt_omega R L z0 G W hz H hHG
    have : R * (j + 1) ≤ R * L := Nat.mul_le_mul_left R hj
    have : R * (j + 1) = R * j + R := by ring
    omega
  · intro v hv1 hvd j hj
    have hv : v ≠ [] := List.ne_nil_of_length_pos (by omega)
    obtain ⟨s1, s2⟩ := size_chainPt_bounds R L z0 G W hz hz0 hz1 hG hW j hj.le
    obtain ⟨s3, s4⟩ := size_chainPt_bounds R L z0 G W hz hz0 hz1 hG hW (j + 1) hj
    have hgrow := chainPt_growth R L z0 G W hz g (hR ▸ two_pow_le_2187_pow g) j hj
    have hn0 : 0 < chainPt R L z0 G W j := lt_of_lt_of_le hH (hend j hj.le).1
    have hsz : (chainPt R L z0 G W j).size + g ≤ (chainPt R L z0 G W (j + 1)).size := by
      have := size_two_pow_mul_add g (chainPt R L z0 G W j) 0 hn0 (by positivity)
      rw [add_zero] at this
      rw [← this]
      exact Nat.size_le_size hgrow
    have h16 : 16 ^ v.length ≤ 16 ^ d := Nat.pow_le_pow_right (by norm_num) hvd
    apply count_lt_of_growth v hv _ _ g (2 * (l + 1) + 17)
    · rw [length_bin, length_bin]; omega
    · rw [length_bin, length_bin]; omega
    · rw [length_bin]; omega
    · exact hdisc j hj.le
    · exact hdisc (j + 1) hj
    · rw [hg]
      have : 2 * 16 ^ v.length * (2 * (l + 1) + 17) ≤ 2 * 16 ^ d * (2 * (l + 1) + 17) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ h16)
      omega

/-! ## The weak-pair obstruction (PA) -/

theorem lexWeak_segment {α β : Type} [LinearOrder α] [LinearOrder β] (H : ℕ) (U : ℕ → α)
    (Y : ℕ → β) (hw : LexWeakOnGuardedSteps H U Y) (n : ℕ) :
    ∀ ell, (∀ i ≤ ell, InOmega H (collatzT^[i] n)) →
      toLex (U (collatzT^[ell] n), Y (collatzT^[ell] n)) ≤ toLex (U n, Y n) := by
  intro ell
  induction ell with
  | zero => intro _; exact le_rfl
  | succ k ih =>
    intro h
    have h1 := hw (collatzT^[k] n) (h k (by omega))
      (by have := h (k + 1) le_rfl; rwa [Function.iterate_succ_apply'] at this)
    rw [Function.iterate_succ_apply']
    exact h1.trans (ih fun i hi => h i (by omega))

/-- (PA): a finite-range upper coordinate admits no arbitrarily long
guarded chains along which the lower coordinate strictly increases. -/
theorem no_lexWeak_of_chains {α β : Type} [LinearOrder α] [LinearOrder β] (H : ℕ) (U : ℕ → α)
    (Y : ℕ → β) (hU : (Set.range U).Finite)
    (hch : ∀ L, 0 < L → ∃ n ell : ℕ → ℕ,
      (∀ j < L, collatzT^[ell j] (n j) = n (j + 1) ∧
        ∀ i ≤ ell j, InOmega H (collatzT^[i] (n j))) ∧
      ∀ j < L, Y (n j) < Y (n (j + 1))) :
    ¬ LexWeakOnGuardedSteps H U Y := by
  intro hw
  set L := hU.toFinset.card + 1
  obtain ⟨n, ell, hseg, hY⟩ := hch L (by omega)
  -- each segment strictly lowers the upper coordinate
  have hdrop : ∀ j < L, U (n (j + 1)) < U (n j) := by
    intro j hj
    have h := lexWeak_segment H U Y hw (n j) (ell j) (hseg j hj).2
    rw [(hseg j hj).1, Prod.Lex.toLex_le_toLex] at h
    rcases h with h | ⟨_, h⟩
    · exact h
    · exact absurd (hY j hj) (not_lt.mpr h)
  have hanti : ∀ i j, i < j → j ≤ L → U (n j) < U (n i) := by
    intro i j hij hjL
    induction j with
    | zero => omega
    | succ j ih =>
      rcases Nat.lt_succ_iff_lt_or_eq.mp hij with h | h
      · exact (hdrop j (by omega)).trans (ih h (by omega))
      · rw [h]; exact hdrop j (by omega)
  have hinj : Set.InjOn (fun j => U (n j)) (Finset.range (L + 1)) := by
    intro i hi j hj hij
    simp only [Finset.coe_range, Set.mem_Iio] at hi hj
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with h | h
    · exact (hanti i j h (by omega)).ne hij.symm
    · exact (hanti j i h (by omega)).ne hij
  have hsub : (Finset.range (L + 1)).image (fun j => U (n j)) ⊆ hU.toFinset := by
    intro x hx
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hx
    exact hU.mem_toFinset.mpr ⟨n j, rfl⟩
  have := Finset.card_le_card hsub
  rw [Finset.card_image_of_injOn hinj, Finset.card_range] at this
  omega

/-- Chains for every positive `L` at every cutoff `H`, with all counts of length at most `d`
increasing. -/
theorem chains_for (d H : ℕ) (hd : 0 < d) (L : ℕ) (hL : 0 < L) :
    ∃ n ell : ℕ → ℕ,
      (∀ j < L, collatzT^[ell j] (n j) = n (j + 1) ∧ ∀ i ≤ ell j, InOmega H (collatzT^[i] (n j))) ∧
      ∀ v : List Bool, 1 ≤ v.length → v.length ≤ d → ∀ j < L,
        subseqCount v (bin (n j)) < subseqCount v (bin (n (j + 1))) := by
  obtain ⟨n, ell, -, hseg, hcnt⟩ := guardedChains_holds d L (max H 1) hd hL (by omega)
  refine ⟨n, ell, fun j hj => ⟨(hseg j hj).2.1, fun i hi => ?_⟩, hcnt⟩
  obtain ⟨h1, h2, h3⟩ := (hseg j hj).2.2 i hi
  exact ⟨le_trans (le_max_left _ _) h1, h2, h3⟩

/-! ## Polynomials with nonnegative coefficients -/

theorem prod_lt_prod_of_nonneg {ι : Type} (s : Finset ι) (f g : ι → ℝ) (hs : s.Nonempty)
    (h0 : ∀ i ∈ s, 0 ≤ f i) (hlt : ∀ i ∈ s, f i < g i) : ∏ i ∈ s, f i < ∏ i ∈ s, g i := by
  classical
  induction hs using Finset.Nonempty.cons_induction with
  | singleton a => simpa using hlt a (by simp)
  | cons a s ha hs ih =>
    rw [Finset.prod_cons, Finset.prod_cons]
    have hf0 : 0 ≤ ∏ i ∈ s, f i := Finset.prod_nonneg fun i hi => h0 i (by simp [hi])
    exact mul_lt_mul'' (hlt a (by simp)) (ih (fun i hi => h0 i (by simp [hi]))
      (fun i hi => hlt i (by simp [hi]))) (h0 a (by simp)) hf0

theorem eval_lt_eval (P : MvPolynomial (List Bool) ℝ) (hc : ∀ m, 0 ≤ P.coeff m)
    (hdeg : P.totalDegree ≠ 0) (x y : List Bool → ℝ) (hx : ∀ v ∈ P.vars, 0 ≤ x v)
    (hxy : ∀ v ∈ P.vars, x v < y v) : MvPolynomial.eval x P < MvPolynomial.eval y P := by
  classical
  rw [MvPolynomial.eval_eq, MvPolynomial.eval_eq]
  have hsupp : ∀ m ∈ P.support, ∀ v ∈ m.support, v ∈ P.vars := fun m hm v hv =>
    (MvPolynomial.mem_vars_iff_mem_support v).mpr ⟨m, hm, hv⟩
  have hterm : ∀ m ∈ P.support, ∏ v ∈ m.support, x v ^ m v ≤ ∏ v ∈ m.support, y v ^ m v :=
    fun m hm => Finset.prod_le_prod₀ (fun v hv => pow_nonneg (hx v (hsupp m hm v hv)) _)
      fun v hv => pow_le_pow_left₀ (hx v (hsupp m hm v hv)) (hxy v (hsupp m hm v hv)).le _
  obtain ⟨m0, hm0, hne⟩ : ∃ m ∈ P.support, m ≠ 0 := by
    by_contra hcon
    push Not at hcon
    apply hdeg
    rw [MvPolynomial.totalDegree]
    exact Nat.eq_zero_of_le_zero (Finset.sup_le fun m hm => by rw [hcon m hm]; simp)
  apply Finset.sum_lt_sum
  · intro m hm
    exact mul_le_mul_of_nonneg_left (hterm m hm) (hc m)
  · refine ⟨m0, hm0, ?_⟩
    have hcpos : 0 < P.coeff m0 :=
      lt_of_le_of_ne (hc m0) (Ne.symm (MvPolynomial.mem_support_iff.mp hm0))
    apply mul_lt_mul_of_pos_left _ hcpos
    apply prod_lt_prod_of_nonneg _ _ _ (Finsupp.support_nonempty_iff.mpr hne)
    · exact fun v hv => pow_nonneg (hx v (hsupp m0 hm0 v hv)) _
    · intro v hv
      exact pow_lt_pow_left₀ (hxy v (hsupp m0 hm0 v hv)) (hx v (hsupp m0 hm0 v hv))
        (Finsupp.mem_support_iff.mp hv)

theorem polynomialObstruction_holds : polynomialObstruction := by
  intro P hc hvars hdeg H α _ U hU
  apply no_lexWeak_of_chains H U _ hU
  intro L hL
  obtain ⟨n, ell, hseg, hcnt⟩ := chains_for (max 1 (P.vars.sup List.length)) H (by omega) L hL
  refine ⟨n, ell, hseg, fun j hj => eval_lt_eval P hc hdeg _ _ (fun v _ => by positivity)
    fun v hv => ?_⟩
  have h1 : 1 ≤ v.length := List.length_pos_of_ne_nil (hvars v hv)
  have h2 : v.length ≤ max 1 (P.vars.sup List.length) :=
    le_trans (Finset.le_sup (f := List.length) hv) (le_max_right _ _)
  exact_mod_cast hcnt v h1 h2 j hj

/-! ## Upper unitriangular automata as subsequence counts -/

/-- The strictly upper part `M_e - 1` of a letter matrix. -/
def strictPart {k : ℕ} (A : UnitriangularAutomaton k) (e : Bool) : Matrix (Fin k) (Fin k) ℕ :=
  fun i j => if i < j then A.letter e i j else 0

/-- The contribution `init ⬝ N_(v_1) ⋯ N_(v_r) ⬝ final` of a word `v`. -/
def pathWeight {k : ℕ} (A : UnitriangularAutomaton k) (v : List Bool) : ℕ :=
  dotProduct A.init (Matrix.mulVec (v.map (strictPart A)).prod A.final)

theorem letter_eq_one_add {k : ℕ} (A : UnitriangularAutomaton k) (e : Bool) :
    A.letter e = 1 + strictPart A e := by
  ext i j
  simp only [Matrix.add_apply, Matrix.one_apply, strictPart]
  rcases lt_trichotomy i j with h | rfl | h
  · simp [h, h.ne]
  · simp [A.diag_one]
  · simp [h.ne', not_lt.mpr h.le, A.below_zero e i j h]

/-- The noncommutative expansion `prod (1 + N_(w_i)) = sum over subsequences`. -/
theorem prod_letters_expand {k : ℕ} (A : UnitriangularAutomaton k) (w : List Bool) :
    (w.map A.letter).prod = (w.sublists'.map (fun u => (u.map (strictPart A)).prod)).sum := by
  induction w with
  | nil => simp
  | cons a w ih =>
    rw [List.map_cons, List.prod_cons, ih, List.sublists'_cons, List.map_append, List.sum_append,
      letter_eq_one_add, add_mul, one_mul, ← List.sum_map_mul_left, List.map_map]
    rfl

theorem prod_strict_apply {k : ℕ} (A : UnitriangularAutomaton k) :
    ∀ (u : List Bool) (i j : Fin k), (u.map (strictPart A)).prod i j ≠ 0 →
      i.val + u.length ≤ j.val := by
  intro u
  induction u with
  | nil =>
    intro i j h
    simp only [List.map_nil, List.prod_nil, Matrix.one_apply] at h
    split_ifs at h with hij
    · rw [hij]; simp
    · exact absurd rfl h
  | cons a u ih =>
    intro i j h
    simp only [List.map_cons, List.prod_cons, Matrix.mul_apply] at h
    obtain ⟨l, -, hl⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
    have h1 : strictPart A a i l ≠ 0 := left_ne_zero_of_mul hl
    have h2 := ih l j (right_ne_zero_of_mul hl)
    have h3 : i < l := by
      by_contra hc
      exact h1 (by simp [strictPart, hc])
    simp only [List.length_cons]
    have : i.val < l.val := h3
    omega

theorem pathWeight_eq_zero {k : ℕ} (A : UnitriangularAutomaton k) (v : List Bool)
    (hv : k ≤ v.length) : pathWeight A v = 0 := by
  have : (v.map (strictPart A)).prod = 0 := by
    ext i j
    by_contra h
    have := prod_strict_apply A v i j h
    have := j.isLt
    omega
  rw [pathWeight, this, Matrix.zero_mulVec, dotProduct_zero]

theorem value_eq_sum {k : ℕ} (A : UnitriangularAutomaton k) (w : List Bool) :
    A.value w = (w.sublists'.map (pathWeight A)).sum := by
  rw [UnitriangularAutomaton.value, prod_letters_expand]
  generalize w.sublists' = l
  induction l with
  | nil => simp [Matrix.zero_mulVec, dotProduct_zero]
  | cons u l ih =>
    rw [List.map_cons, List.sum_cons, Matrix.add_mulVec, dotProduct_add, ih, List.map_cons,
      List.sum_cons, pathWeight]

theorem value_const {k : ℕ} (A : UnitriangularAutomaton k)
    (h : ∀ v : List Bool, v ≠ [] → pathWeight A v = 0) (w : List Bool) :
    A.value w = pathWeight A [] := by
  rw [value_eq_sum]
  induction w with
  | nil => simp
  | cons a w ih =>
    rw [List.sublists'_cons, List.map_append, List.sum_append, ih, List.map_map]
    rw [List.sum_eq_zero]
    · simp
    · intro x hx
      obtain ⟨u, -, rfl⟩ := List.mem_map.mp hx
      exact h _ (List.cons_ne_nil _ _)

theorem value_eq_sum_count {k : ℕ} (A : UnitriangularAutomaton k) (w : List Bool)
    (S : Finset (List Bool)) (hS : w.sublists'.toFinset ⊆ S) :
    A.value w = ∑ v ∈ S, subseqCount v w * pathWeight A v := by
  rw [value_eq_sum, Finset.sum_list_map_count]
  refine (Finset.sum_subset hS ?_).trans (Finset.sum_congr rfl fun v _ => ?_)
  · intro v _ hv
    rw [List.mem_toFinset] at hv
    have h0 : List.count v w.sublists' = 0 := List.count_eq_zero.mpr hv
    rw [smul_eq_mul]
    convert zero_mul (pathWeight A v)
    convert h0 using 2
    exact lawful_beq_subsingleton _ _
  · rw [subseqCount_eq, smul_eq_mul]
    congr
    exact lawful_beq_subsingleton _ _

theorem automatonObstruction_holds : automatonObstruction := by
  intro k A hnc H α _ U hU
  obtain ⟨u0, hu0, hw0⟩ : ∃ u0 : List Bool, u0 ≠ [] ∧ pathWeight A u0 ≠ 0 := by
    by_contra hcon
    push Not at hcon
    obtain ⟨w, w', hne⟩ := hnc
    exact hne ((value_const A hcon w).trans (value_const A hcon w').symm)
  have hlen : u0.length < k := by
    by_contra hc
    exact hw0 (pathWeight_eq_zero A u0 (by omega))
  apply no_lexWeak_of_chains H U _ hU
  intro L hL
  obtain ⟨n, ell, hseg, hcnt⟩ := chains_for (max k 1) H (by omega) L hL
  refine ⟨n, ell, hseg, fun j hj => ?_⟩
  set S := (bin (n j)).sublists'.toFinset ∪ (bin (n (j + 1))).sublists'.toFinset ∪ {u0}
  show A.value (bin (n j)) < A.value (bin (n (j + 1)))
  rw [value_eq_sum_count A (bin (n j)) S (by intro x hx; simp [S, hx]),
    value_eq_sum_count A (bin (n (j + 1))) S (by intro x hx; simp [S, hx])]
  apply Finset.sum_lt_sum
  · intro v _
    by_cases hv : pathWeight A v = 0
    · simp [hv]
    · apply Nat.mul_le_mul_right
      have hvk : v.length < k := by
        by_contra hc
        exact hv (pathWeight_eq_zero A v (by omega))
      rcases v with _ | ⟨e, u⟩
      · rw [subseqCount_nil, subseqCount_nil]
      · exact (hcnt _ (by simp) (by simp only [List.length_cons] at hvk ⊢; omega) j hj).le
  · refine ⟨u0, by simp [S], ?_⟩
    apply Nat.mul_lt_mul_of_pos_right _ (Nat.pos_of_ne_zero hw0)
    have : 1 ≤ u0.length := List.length_pos_of_ne_nil hu0
    exact hcnt u0 this (by omega) j hj

/-- Claim L1215: the guarded chains with strictly increasing scattered
subsequence counts, the polynomial obstruction, and its automaton
special case. -/
theorem claim : statement :=
  ⟨guardedChains_holds, polynomialObstruction_holds, automatonObstruction_holds⟩

end Collatz.L1215
