/-
Collatz/Wall/L260_ScheduleRigidity/Words.lean -- schedule-word
vocabulary: the c-signed q-analog shortcut map on ℤ, parity words
and their affine data (ones count, affine constant, denominator),
realization semantics, periodic-word prefixes, the rational fixed
point, and the odd-step counter.

Shared-vocabulary staging: plain `namespace Collatz` (mathlib
naming), consumed by claims L260 and L261; it lives in this claim
folder as the first consumer's leaf until the area manager promotes
it to area-shared vocabulary at a third consumer. The rational
fixed point `xwQ`/`affineA` and the odd-step counter `oddCount`
live here with the word vocabulary so the Statement leaf can read
them.
-/
import Collatz.Core
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Finset.Card
import Mathlib.Data.List.GetD
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Collatz

/-! ## The c-signed q-analog shortcut map on ℤ -/

/-- `T_{q,c}` on `ℤ`: `(qx + c)/2` on odd `x`, `x/2` on even `x`.
For odd `q`, `c` and odd `x` the division is exact. -/
def TInt (q c : ℤ) (x : ℤ) : ℤ :=
  if Odd x then (q * x + c) / 2 else x / 2

/-- Cleared form of the odd step: `2 T(x) = qx + c`. -/
theorem TInt_of_odd {q c x : ℤ} (hq : Odd q) (hc : Odd c) (hx : Odd x) :
    2 * TInt q c x = q * x + c := by
  have h2 : (2 : ℤ) ∣ q * x + c := by
    obtain ⟨r, hr⟩ := (hq.mul hx).add_odd hc
    exact ⟨r, by omega⟩
  rw [TInt, if_pos hx]
  exact Int.mul_ediv_cancel' h2

/-- Cleared form of the even step: `2 T(x) = x`. -/
theorem TInt_of_even {q c x : ℤ} (hx : ¬ Odd x) :
    2 * TInt q c x = x := by
  have h2 : (2 : ℤ) ∣ x := by
    rcases Int.even_or_odd x with ⟨r, hr⟩ | ho
    · exact ⟨r, by omega⟩
    · exact absurd ho hx
  rw [TInt, if_neg hx]
  exact Int.mul_ediv_cancel' h2

/-- Positivity is preserved on `ℤ_{≥1}` for `q ≥ 3`, `c = ±1`. -/
theorem TInt_pos {q c x : ℤ} (hq : Odd q) (hq3 : 3 ≤ q)
    (hc : c = 1 ∨ c = -1) (hx : 1 ≤ x) : 1 ≤ TInt q c x := by
  by_cases hodd : Odd x
  · have hcodd : Odd c := by
      rcases hc with rfl | rfl
      · exact ⟨0, by norm_num⟩
      · exact ⟨-1, by norm_num⟩
    have h := TInt_of_odd hq hcodd hodd
    have h3 : 3 * x ≤ q * x := mul_le_mul_of_nonneg_right hq3 (by omega)
    rcases hc with rfl | rfl <;> omega
  · have h := TInt_of_even (q := q) (c := c) hodd
    have he : Even x := by
      rcases Int.even_or_odd x with he | ho
      · exact he
      · exact absurd ho hodd
    obtain ⟨r, hr⟩ := he
    omega

/-- Orbit form of `TInt_pos`. -/
theorem TInt_iterate_pos {q c x : ℤ} (hq : Odd q) (hq3 : 3 ≤ q)
    (hc : c = 1 ∨ c = -1) (hx : 1 ≤ x) (n : ℕ) : 1 ≤ (TInt q c)^[n] x := by
  induction n with
  | zero => simpa using hx
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    exact TInt_pos hq hq3 hc ih

/-- On `ℕ`, `T_{3,1}` is the frozen core's `collatzT` (the row's
T-normalization names the charter shortcut map). -/
theorem TInt_three_one_eq_collatzT (n : ℕ) :
    TInt 3 1 (n : ℤ) = (collatzT n : ℤ) := by
  have hq : Odd (3 : ℤ) := ⟨1, by norm_num⟩
  have hc : Odd (1 : ℤ) := ⟨0, by norm_num⟩
  rcases Nat.even_or_odd n with ⟨m, hm⟩ | ⟨m, hm⟩
  · have hne : ¬ Odd ((n : ℤ)) := by
      rw [Int.not_odd_iff_even]
      exact ⟨(m : ℤ), by push_cast [hm]; ring⟩
    have h1 := TInt_of_even (q := 3) (c := 1) hne
    have h2 : collatzT n = m := by
      unfold collatzT
      rw [if_pos (by omega : n % 2 = 0)]
      omega
    have h3 : (n : ℤ) = (m : ℤ) + (m : ℤ) := by push_cast [hm]; ring
    rw [h2]
    omega
  · have hno : Odd ((n : ℤ)) := ⟨(m : ℤ), by push_cast [hm]; ring⟩
    have h1 := TInt_of_odd hq hc hno
    have h2 : collatzT n = 3 * m + 2 := by
      unfold collatzT
      rw [if_neg (by omega : ¬ n % 2 = 0)]
      omega
    have h3 : (n : ℤ) = 2 * (m : ℤ) + 1 := by push_cast [hm]; ring
    rw [h2]
    push_cast
    omega

/-! ## Parity words and their affine data -/

/-- Ones count `k` of a parity word (number of odd letters). -/
def wordK (w : List Bool) : ℕ := w.count true

/-- Base case: the empty word has ones count `0`. -/
@[simp] theorem wordK_nil : wordK [] = 0 := rfl

/-- Unfolding lemma: a leading `1`-letter bumps the ones count. -/
@[simp] theorem wordK_cons_true (v : List Bool) :
    wordK (true :: v) = wordK v + 1 := by
  simp [wordK]

/-- Unfolding lemma: a leading `0`-letter keeps the ones count. -/
@[simp] theorem wordK_cons_false (v : List Bool) :
    wordK (false :: v) = wordK v := by
  simp [wordK]

/-- The ones count is additive under concatenation. -/
theorem wordK_append (u v : List Bool) :
    wordK (u ++ v) = wordK u + wordK v := by
  simp [wordK, List.count_append]

/-- The affine constant `c_w`, by the letter fold: a `1`-step maps
`(a, c, b) ↦ (a+1, qc + 2^b, b+1)`, a `0`-step only advances `b`.
The row's displayed closed form is `wordC_eq_sum`. -/
def wordC (q : ℤ) : List Bool → ℤ
  | [] => 0
  | true :: v => q ^ wordK v + 2 * wordC q v
  | false :: v => 2 * wordC q v

/-- Base case: the empty word's affine constant is `0`. -/
@[simp] theorem wordC_nil (q : ℤ) : wordC q [] = 0 := rfl

/-- Unfolding lemma for the `wordC` fold, `1`-letter case. -/
theorem wordC_cons_true (q : ℤ) (v : List Bool) :
    wordC q (true :: v) = q ^ wordK v + 2 * wordC q v := rfl

/-- Unfolding lemma for the `wordC` fold, `0`-letter case. -/
theorem wordC_cons_false (q : ℤ) (v : List Bool) :
    wordC q (false :: v) = 2 * wordC q v := rfl

/-- `c_w ≥ 0` for `q ≥ 0` (every fold summand is nonnegative). -/
theorem wordC_nonneg {q : ℤ} (hq : 0 ≤ q) : ∀ w : List Bool, 0 ≤ wordC q w
  | [] => le_refl 0
  | true :: v => by
    have h1 : (0 : ℤ) ≤ q ^ wordK v := pow_nonneg hq _
    have h2 := wordC_nonneg hq v
    rw [wordC_cons_true]
    linarith
  | false :: v => by
    have h2 := wordC_nonneg hq v
    rw [wordC_cons_false]
    linarith

/-- `c_w ≥ 1` for `q ≥ 1` once the word has an odd letter. -/
theorem wordC_pos {q : ℤ} (hq : 1 ≤ q) :
    ∀ {w : List Bool}, 1 ≤ wordK w → 1 ≤ wordC q w
  | [], h => by simp at h
  | true :: v, _ => by
    have h1 : (1 : ℤ) ≤ q ^ wordK v := by
      have := pow_le_pow_left₀ (by norm_num : (0:ℤ) ≤ 1) hq (wordK v)
      simpa using this
    have h2 := wordC_nonneg (by omega : (0:ℤ) ≤ q) v
    rw [wordC_cons_true]
    linarith
  | false :: v, h => by
    have hk : 1 ≤ wordK v := by simpa using h
    have h1 := wordC_pos hq hk
    rw [wordC_cons_false]
    linarith

/-- All-even words have `c_w = 0` (the fold never adds a term). -/
theorem wordC_eq_zero_of_wordK_eq_zero (q : ℤ) :
    ∀ {w : List Bool}, wordK w = 0 → wordC q w = 0
  | [], _ => rfl
  | true :: v, h => by simp at h
  | false :: v, h => by
    have hv : wordK v = 0 := by simpa using h
    rw [wordC_cons_false, wordC_eq_zero_of_wordK_eq_zero q hv]
    ring

/-- Parity of `c_w` is the first letter (only the `i = 0` term of the
sum is odd). -/
theorem wordC_odd_iff {q : ℤ} (hq : Odd q) (b : Bool) (v : List Bool) :
    Odd (wordC q (b :: v)) ↔ b = true := by
  cases b with
  | true =>
    rw [wordC_cons_true]
    exact iff_of_true ((hq.pow).add_even ⟨wordC q v, (two_mul _)⟩) rfl
  | false =>
    rw [wordC_cons_false]
    constructor
    · intro h
      have h2 : Even (2 * wordC q v) := ⟨wordC q v, (two_mul _)⟩
      exact absurd h (Int.not_odd_iff_even.mpr h2)
    · intro h
      exact absurd h (by simp)

/-- The row's displayed closed form:
`c_w = ∑_{i : w_i = 1} q^{k_i} 2^i` with `k_i = #{j > i : w_j = 1}`. -/
theorem wordC_eq_sum (q : ℤ) (w : List Bool) :
    wordC q w = ∑ i ∈ Finset.range w.length,
      (if w.getD i false = true then q ^ ((w.drop (i + 1)).count true) * 2 ^ i else 0) := by
  induction w with
  | nil => simp
  | cons b v ih =>
    rw [List.length_cons, Finset.sum_range_succ']
    have hterm : ∀ i ∈ Finset.range v.length,
        (if (b :: v).getD (i + 1) false = true then
          q ^ (((b :: v).drop (i + 1 + 1)).count true) * 2 ^ (i + 1) else 0) =
        2 * (if v.getD i false = true then
          q ^ ((v.drop (i + 1)).count true) * 2 ^ i else 0) := by
      intro i _
      rw [List.getD_cons_succ, List.drop_succ_cons]
      split
      · ring
      · ring
    rw [Finset.sum_congr rfl hterm, ← Finset.mul_sum, ← ih]
    have h0 : (if (b :: v).getD 0 false = true then
        q ^ (((b :: v).drop (0 + 1)).count true) * 2 ^ (0 : ℕ) else 0) =
        (if b = true then q ^ wordK v else 0) := by
      rw [List.getD_cons_zero, List.drop_succ_cons, List.drop_zero, pow_zero]
      cases b <;> simp [wordK]
    rw [h0]
    cases b with
    | true =>
      rw [wordC_cons_true]
      simp
      ring
    | false =>
      rw [wordC_cons_false]
      simp

/-- Appending a trailing `1` multiplies every term by `q` and adds
the new top term `2^{|v|}`. -/
theorem wordC_append_true (q : ℤ) (v : List Bool) :
    wordC q (v ++ [true]) = q * wordC q v + 2 ^ v.length := by
  induction v with
  | nil => simp [wordC_cons_true]
  | cons b u ih =>
    have hk : wordK (u ++ [true]) = wordK u + 1 := by
      rw [wordK_append]
      simp [wordK]
    cases b with
    | true =>
      rw [List.cons_append, wordC_cons_true, wordC_cons_true, ih, hk,
        List.length_cons]
      ring
    | false =>
      rw [List.cons_append, wordC_cons_false, wordC_cons_false, ih,
        List.length_cons]
      ring

/-- Appending a trailing `0` leaves `c_w` unchanged. -/
theorem wordC_append_false (q : ℤ) (v : List Bool) :
    wordC q (v ++ [false]) = wordC q v := by
  induction v with
  | nil => simp [wordC_cons_false]
  | cons b u ih =>
    have hk : wordK (u ++ [false]) = wordK u := by
      rw [wordK_append]
      simp [wordK]
    cases b with
    | true =>
      rw [List.cons_append, wordC_cons_true, wordC_cons_true, ih, hk]
    | false =>
      rw [List.cons_append, wordC_cons_false, wordC_cons_false, ih]

/-- The realizer denominator `D = 2^p - q^k` (odd, hence nonzero). -/
def wordD (q : ℤ) (w : List Bool) : ℤ := 2 ^ w.length - q ^ wordK w

/-- `D` is odd for odd `q` and nonempty `w` (even minus odd). -/
theorem wordD_odd {q : ℤ} (hq : Odd q) {w : List Bool} (hw : w ≠ []) :
    Odd (wordD q w) := by
  obtain ⟨b, v, rfl⟩ := List.exists_cons_of_ne_nil hw
  have h2 : Even ((2 : ℤ) ^ (b :: v).length) := by
    rw [List.length_cons]
    exact ⟨2 ^ v.length, by rw [pow_succ]; ring⟩
  exact h2.sub_odd hq.pow

/-- `D ≠ 0` for odd `q` and nonempty `w` (it is odd). -/
theorem wordD_ne_zero {q : ℤ} (hq : Odd q) {w : List Bool} (hw : w ≠ []) :
    wordD q w ≠ 0 := by
  have h := Int.odd_iff.mp (wordD_odd hq hw)
  omega

/-- `wordD` is rotation-invariant (length and ones count are). -/
theorem wordD_rotate (q : ℤ) (b : Bool) (v : List Bool) :
    wordD q (v ++ [b]) = wordD q (b :: v) := by
  unfold wordD
  rw [List.length_append, List.length_cons, wordK_append]
  cases b <;> simp [wordK]

/-- No power of 2 with positive exponent equals a power of an odd `q`
(the row's "equality 3^k = 2^p is impossible" threshold fact, here
for all odd `q` and all `p ≥ 1`). -/
theorem two_pow_ne_q_pow {q : ℤ} (hq : Odd q) {p : ℕ} (hp : 1 ≤ p) (k : ℕ) :
    (2 : ℤ) ^ p ≠ q ^ k := by
  intro h
  obtain ⟨p', rfl⟩ := Nat.exists_eq_add_of_le hp
  have h2 : Even ((2 : ℤ) ^ (1 + p')) := ⟨2 ^ p', by rw [pow_add, pow_one]; ring⟩
  rw [h] at h2
  exact (Int.not_odd_iff_even.mpr h2) hq.pow

/-- Rotation identity, `1`-letter (cleared form): rotating a leading
`1` to the back obeys `2 c_rot = q c_w + D`. -/
theorem wordC_rotate_true (q : ℤ) (v : List Bool) :
    2 * wordC q (v ++ [true]) = q * wordC q (true :: v) + wordD q (true :: v) := by
  rw [wordC_append_true, wordC_cons_true, wordD, List.length_cons,
    wordK_cons_true]
  ring

/-- Rotation identity, `0`-letter (cleared form): `2 c_rot = c_w`. -/
theorem wordC_rotate_false (q : ℤ) (v : List Bool) :
    2 * wordC q (v ++ [false]) = wordC q (false :: v) := by
  rw [wordC_append_false, wordC_cons_false]

/-! ## Realization semantics -/

/-- `x` realizes the finite parity word `u` under `T_{q,c}`: letter
`i` is the parity of the orbit value before step `i` (`true` = odd). -/
def RealizesWord (q c : ℤ) : ℤ → List Bool → Prop
  | _, [] => True
  | x, b :: v => (Odd x ↔ b = true) ∧ RealizesWord q c (TInt q c x) v

/-- Base case: every `x` realizes the empty word. -/
@[simp] theorem realizesWord_nil (q c x : ℤ) : RealizesWord q c x [] := True.intro

/-- Unfolding lemma for the `RealizesWord` recursion. -/
theorem realizesWord_cons {q c x : ℤ} {b : Bool} {v : List Bool} :
    RealizesWord q c x (b :: v) ↔
      ((Odd x ↔ b = true) ∧ RealizesWord q c (TInt q c x) v) := Iff.rfl

/-- `RealizesWord` is decidable (finitely many parity checks), so
the census sweeps can be kernel-decided. -/
instance instDecidableRealizesWord (q c : ℤ) :
    ∀ (x : ℤ) (u : List Bool), Decidable (RealizesWord q c x u)
  | _, [] => isTrue True.intro
  | x, b :: v =>
    haveI : Decidable (RealizesWord q c (TInt q c x) v) :=
      instDecidableRealizesWord q c (TInt q c x) v
    inferInstanceAs (Decidable ((Odd x ↔ b = true) ∧ RealizesWord q c (TInt q c x) v))

/-- Indexed characterization of `RealizesWord`. -/
theorem realizesWord_iff_forall (q c : ℤ) :
    ∀ (u : List Bool) (x : ℤ), RealizesWord q c x u ↔
      ∀ i < u.length, (Odd ((TInt q c)^[i] x) ↔ u.getD i false = true)
  | [], x => by simp
  | b :: v, x => by
    rw [realizesWord_cons, realizesWord_iff_forall q c v (TInt q c x)]
    constructor
    · rintro ⟨hb, hv⟩ i hi
      cases i with
      | zero => simpa using hb
      | succ i =>
        rw [Function.iterate_succ_apply, List.getD_cons_succ]
        exact hv i (by simpa using hi)
    · intro h
      refine ⟨by simpa using h 0 (by simp), fun i hi => ?_⟩
      have := h (i + 1) (by simpa using hi)
      rwa [Function.iterate_succ_apply, List.getD_cons_succ] at this

/-- Splitting realization along an append. -/
theorem realizesWord_append (q c : ℤ) :
    ∀ (u v : List Bool) (x : ℤ), RealizesWord q c x (u ++ v) ↔
      RealizesWord q c x u ∧ RealizesWord q c ((TInt q c)^[u.length] x) v
  | [], v, x => by simp
  | b :: u, v, x => by
    rw [List.cons_append, realizesWord_cons, realizesWord_cons,
      realizesWord_append q c u v (TInt q c x), List.length_cons,
      Function.iterate_succ_apply, and_assoc]

/-- Odd factors transfer out of powers of two (Bezout, constructive). -/
theorem odd_dvd_transfer {q m : ℤ} (hq : Odd q) (n : ℕ)
    (h : (2 : ℤ) ^ n ∣ q * m) : (2 : ℤ) ^ n ∣ m := by
  obtain ⟨r, hr⟩ := hq
  have hcop : IsCoprime ((2 : ℤ) ^ n) q :=
    IsCoprime.pow_left ⟨-r, 1, by rw [hr]; ring⟩
  exact hcop.dvd_of_dvd_mul_left h

/-- Uniqueness half of the residue bijection: two realizers of the
same length-`l` word are congruent mod `2^l`. -/
theorem two_pow_dvd_sub_of_realizes {q c : ℤ} (hq : Odd q) (hc : Odd c) :
    ∀ (u : List Bool) (x y : ℤ), RealizesWord q c x u → RealizesWord q c y u →
      (2 : ℤ) ^ u.length ∣ x - y
  | [], x, y, _, _ => by simp
  | b :: v, x, y, hx, hy => by
    rw [realizesWord_cons] at hx hy
    obtain ⟨hbx, hvx⟩ := hx
    obtain ⟨hby, hvy⟩ := hy
    obtain ⟨t, ht⟩ :=
      two_pow_dvd_sub_of_realizes hq hc v (TInt q c x) (TInt q c y) hvx hvy
    rw [List.length_cons]
    cases b with
    | true =>
      have hox : Odd x := hbx.mpr rfl
      have hoy : Odd y := hby.mpr rfl
      have e1 := TInt_of_odd hq hc hox
      have e2 := TInt_of_odd hq hc hoy
      have key : q * (x - y) = 2 ^ (v.length + 1) * t := by
        have h2 : 2 * (TInt q c x - TInt q c y) = q * (x - y) := by
          linear_combination e1 - e2
        linear_combination 2 * ht - h2
      exact odd_dvd_transfer hq (v.length + 1) ⟨t, key⟩
    | false =>
      have hox : ¬ Odd x := fun h => by simpa using hbx.mp h
      have hoy : ¬ Odd y := fun h => by simpa using hby.mp h
      have e1 := TInt_of_even (q := q) (c := c) hox
      have e2 := TInt_of_even (q := q) (c := c) hoy
      exact ⟨t, by linear_combination 2 * ht - e1 + e2⟩

/-- Realization is stable under shifting by `2^{|u|} ℤ` (the realizer
set of a length-`l` word is a full residue class mod `2^l`). -/
theorem realizes_add_two_pow {q c : ℤ} (hq : Odd q) (hc : Odd c) :
    ∀ (u : List Bool) (x t : ℤ), RealizesWord q c x u →
      RealizesWord q c (x + 2 ^ u.length * t) u
  | [], _, _, _ => True.intro
  | b :: v, x, t, h => by
    rw [realizesWord_cons] at h ⊢
    obtain ⟨hb, hv⟩ := h
    have heven : Even ((2 : ℤ) ^ (b :: v).length * t) := by
      rw [List.length_cons]
      exact ⟨2 ^ v.length * t, by rw [pow_succ]; ring⟩
    have hpar : Odd (x + 2 ^ (b :: v).length * t) ↔ Odd x := by
      constructor
      · intro h1
        have h2 := h1.sub_even heven
        simpa using h2
      · intro h1
        exact h1.add_even heven
    refine ⟨hpar.trans hb, ?_⟩
    rw [List.length_cons] at *
    by_cases hox : Odd x
    · have e1 := TInt_of_odd hq hc hox
      have e2 := TInt_of_odd hq hc (hpar.mpr hox)
      have hstep : TInt q c (x + 2 ^ (v.length + 1) * t) =
          TInt q c x + 2 ^ v.length * (q * t) := by
      -- cleared: 2 T(x + 2^{l+1} t) = q x + c + q 2^{l+1} t = 2 T x + 2^{l+1} q t
        have h2 : 2 * TInt q c (x + 2 ^ (v.length + 1) * t) =
            2 * (TInt q c x + 2 ^ v.length * (q * t)) := by
          linear_combination e2 - e1
        omega
      rw [hstep]
      exact realizes_add_two_pow hq hc v (TInt q c x) (q * t) hv
    · have e1 := TInt_of_even (q := q) (c := c) hox
      have e2 := TInt_of_even (q := q) (c := c) (fun h => hox (hpar.mp h))
      have hstep : TInt q c (x + 2 ^ (v.length + 1) * t) =
          TInt q c x + 2 ^ v.length * t := by
        have h2 : 2 * TInt q c (x + 2 ^ (v.length + 1) * t) =
            2 * (TInt q c x + 2 ^ v.length * t) := by
          linear_combination e2 - e1
        omega
      rw [hstep]
      exact realizes_add_two_pow hq hc v (TInt q c x) t hv

/-- Existence half of the residue bijection: every finite word has an
integer realizer. -/
theorem exists_realizer {q c : ℤ} (hq : Odd q) (hc : Odd c) :
    ∀ u : List Bool, ∃ x : ℤ, RealizesWord q c x u
  | [] => ⟨0, True.intro⟩
  | b :: v => by
    obtain ⟨y, hy⟩ := exists_realizer hq hc v
    cases b with
    | false =>
      refine ⟨2 * y, ?_⟩
      rw [realizesWord_cons]
      have hne : ¬ Odd (2 * y) := by
        rw [Int.not_odd_iff_even]
        exact ⟨y, (two_mul y)⟩
      have hstep : TInt q c (2 * y) = y := by
        have := TInt_of_even (q := q) (c := c) hne
        omega
      exact ⟨by simp [hne], by rw [hstep]; exact hy⟩
    | true =>
      obtain ⟨e, he⟩ : ∃ e : ℤ, q + c = 2 * e := by
        obtain ⟨s, hs⟩ := hq.add_odd hc
        exact ⟨s, by omega⟩
      obtain ⟨r, hr⟩ := id hq
      have hcop : IsCoprime q ((2 : ℤ) ^ v.length) :=
        IsCoprime.pow_right ⟨1, -r, by rw [hr]; ring⟩
      obtain ⟨a, b', hab⟩ := hcop
      refine ⟨2 * (a * (y - e)) + 1, ?_⟩
      rw [realizesWord_cons]
      have hox : Odd (2 * (a * (y - e)) + 1) := ⟨a * (y - e), by ring⟩
      have e1 := TInt_of_odd hq hc hox
      have hstep : TInt q c (2 * (a * (y - e)) + 1) =
          y + 2 ^ v.length * (-(b' * (y - e))) := by
        have h2 : 2 * TInt q c (2 * (a * (y - e)) + 1) =
            2 * (y + 2 ^ v.length * (-(b' * (y - e)))) := by
          linear_combination e1 + he + 2 * (y - e) * hab
        omega
      refine ⟨by simp [hox], ?_⟩
      rw [hstep]
      exact realizes_add_two_pow hq hc v y _ hy

/-! ## Periodic words: prefixes of `w^∞` -/

/-- The length-`n` prefix of the periodic infinite word `w^∞`. -/
def infPrefix (w : List Bool) (n : ℕ) : List Bool :=
  (List.range n).map (fun i => w.getD (i % w.length) false)

/-- The length-`n` prefix of `w^∞` has length `n`. -/
@[simp] theorem infPrefix_length (w : List Bool) (n : ℕ) :
    (infPrefix w n).length = n := by
  simp [infPrefix]

/-- Letter `i` of the prefix of `w^∞` is letter `i mod |w|` of `w`. -/
theorem infPrefix_getD {w : List Bool} {n i : ℕ} (h : i < n) :
    (infPrefix w n).getD i false = w.getD (i % w.length) false := by
  rw [List.getD_eq_getElem _ _ (by simpa using h)]
  simp [infPrefix]

/-- One full period of `w^∞` is `w` itself. -/
theorem infPrefix_self (w : List Bool) : infPrefix w w.length = w := by
  apply List.ext_getElem (by simp)
  intro i h1 h2
  have h3 : i % w.length = i := Nat.mod_eq_of_lt h2
  simp only [infPrefix, List.getElem_map, List.getElem_range, h3]
  exact List.getD_eq_getElem w false h2

/-- Index arithmetic for the head-rotation step of `w^∞`. -/
theorem getD_cons_rotate (b : Bool) (v : List Bool) (i : ℕ) :
    (b :: v).getD ((i + 1) % (v.length + 1)) false =
      (v ++ [b]).getD (i % (v.length + 1)) false := by
  have hp : 0 < v.length + 1 := Nat.succ_pos _
  have hdm := Nat.div_add_mod i (v.length + 1)
  have hr : i % (v.length + 1) < v.length + 1 := Nat.mod_lt _ hp
  by_cases hcase : i % (v.length + 1) = v.length
  · have h1 : (i + 1) % (v.length + 1) = 0 := by
      have he : i + 1 = (v.length + 1) * (i / (v.length + 1) + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
        omega
      rw [he, Nat.mul_mod_right]
    rw [h1, hcase, List.getD_cons_zero]
    rw [List.getD_eq_getElem _ _
      (by simp only [List.length_append, List.length_singleton]; omega)]
    rw [List.getElem_append_right (by omega)]
    simp
  · have h1 : (i + 1) % (v.length + 1) = i % (v.length + 1) + 1 := by
      have he : i + 1 =
          (i % (v.length + 1) + 1) + (v.length + 1) * (i / (v.length + 1)) := by
        omega
      rw [he, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]
    have hlt : i % (v.length + 1) < v.length := by omega
    rw [h1, List.getD_cons_succ,
      List.getD_eq_getElem _ _ hlt,
      List.getD_eq_getElem _ _ (by simpa using Nat.lt_succ_of_lt hlt),
      List.getElem_append_left hlt]

/-- Structural step: the length-`(n+1)` prefix of `(b :: v)^∞` is `b`
followed by the length-`n` prefix of the rotated word `(v ++ [b])^∞`. -/
theorem infPrefix_cons_succ (b : Bool) (v : List Bool) (n : ℕ) :
    infPrefix (b :: v) (n + 1) = b :: infPrefix (v ++ [b]) n := by
  unfold infPrefix
  rw [List.range_succ_eq_map, List.map_cons, List.map_map]
  refine congrArg₂ List.cons ?_ ?_
  · show (b :: v).getD (0 % (b :: v).length) false = b
    rw [Nat.zero_mod, List.getD_cons_zero]
  · refine List.map_congr_left fun i _ => ?_
    simp only [Function.comp_apply, List.length_cons, Nat.succ_eq_add_one]
    rw [show (v ++ [b]).length = v.length + 1 by simp]
    exact getD_cons_rotate b v i

/-- `x` agrees with `w^∞` to length `n` (the row's "word agrees with
`w^∞` to length `l`"). -/
def AgreesTo (q c x : ℤ) (w : List Bool) (n : ℕ) : Prop :=
  ∀ i < n, (Odd ((TInt q c)^[i] x) ↔ w.getD (i % w.length) false = true)

/-- Unfolding lemma for `AgreesTo`. -/
theorem agreesTo_def {q c x : ℤ} {w : List Bool} {n : ℕ} :
    AgreesTo q c x w n ↔
      ∀ i < n, (Odd ((TInt q c)^[i] x) ↔ w.getD (i % w.length) false = true) :=
  Iff.rfl

/-- Agreeing to `n` letters of `w^∞` IS realizing its length-`n`
prefix (the bridge between the two word semantics). -/
theorem agreesTo_iff_realizes {q c x : ℤ} {w : List Bool} {n : ℕ} :
    AgreesTo q c x w n ↔ RealizesWord q c x (infPrefix w n) := by
  rw [realizesWord_iff_forall, agreesTo_def]
  constructor
  · intro h i hi
    rw [infPrefix_length] at hi
    rw [infPrefix_getD hi]
    exact h i hi
  · intro h i hi
    have := h i (by simpa using hi)
    rwa [infPrefix_getD hi] at this

/-- `x` realizes the full infinite word `w^∞`. -/
def RealizesInf (q c x : ℤ) (w : List Bool) : Prop :=
  ∀ n, AgreesTo q c x w n

/-- Realizing `w^∞` is stable under one full period of the orbit. -/
theorem realizesInf_shift {q c x : ℤ} {w : List Bool}
    (h : RealizesInf q c x w) :
    RealizesInf q c ((TInt q c)^[w.length] x) w := by
  intro n i hi
  have h1 := h (i + w.length + 1) (i + w.length) (by omega)
  rw [Nat.add_mod_right] at h1
  rw [← Function.iterate_add_apply]
  exact h1

/-- One agreed period plus a period-`p` return gives full realization
(used for the census witness legs). -/
theorem realizesInf_of_period {q c x : ℤ} {w : List Bool} (hw : w ≠ [])
    (hcyc : (TInt q c)^[w.length] x = x) (h1 : RealizesWord q c x w) :
    RealizesInf q c x w := by
  have hper : ∀ a : ℕ, (TInt q c)^[w.length * a] x = x := by
    intro a
    induction a with
    | zero => simp
    | succ a ih =>
      rw [Nat.mul_succ, Function.iterate_add_apply, hcyc, ih]
  intro n i hi
  have hpos : 0 < w.length := List.length_pos_iff_ne_nil.mpr hw
  have hsplit : (TInt q c)^[i] x = (TInt q c)^[i % w.length] x := by
    conv_lhs => rw [← Nat.mod_add_div i w.length]
    rw [Function.iterate_add_apply, hper]
  rw [hsplit]
  exact (realizesWord_iff_forall q c w x).mp h1 (i % w.length)
    (Nat.mod_lt _ hpos)


/-! ## The rational fixed point `x_w(c)` (the T1 rational layer's
carrier; its fixed-point lemmas live in `Proof.lean`) -/

/-- The c-signed realizer `x_w(c) = c c_w / (2^p - q^k)` in `ℚ`. -/
def xwQ (q c : ℤ) (w : List Bool) : ℚ :=
  ((c : ℚ) * (wordC q w : ℚ)) / ((wordD q w : ℚ))

/-- The affine composite `A^c_w` as a map on `ℚ`. -/
def affineA (q c : ℤ) (w : List Bool) (t : ℚ) : ℚ :=
  ((q : ℚ) ^ wordK w * t + (c : ℚ) * (wordC q w : ℚ)) / 2 ^ w.length

/-! ## The odd-step counter (the T3 window legs' clock; its
recurrence and the ledger live in `Proof.lean`) -/

/-- Number of odd steps in the first `j` steps of the orbit of `x`. -/
def oddCount (q c x : ℤ) (j : ℕ) : ℕ :=
  ((Finset.range j).filter (fun i => Odd ((TInt q c)^[i] x))).card

end Collatz
