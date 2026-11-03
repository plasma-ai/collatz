/-
Collatz/G2Divergence/L438_BlindMainTerm/Proof.lean -- proof of claim L438.

Wiki claim: wiki/theory/g2_divergence/zeta/L438_blind_main_term (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The shortcut frame: `half` is exact halving of an even element of
  `Z_2`, `parity` reads the letter through `PadicInt.toZMod` (with
  `two_dvd_iff`: `2 ∣ z` iff `z` maps to `0` in `ZMod 2`), `shortcut d`
  is `T_d`, and `itin d y` is the parity itinerary `W(y)`.
* Word calculus: peeling the first letter, `ones_cons`, `sigma_cons_zero`,
  `sigma_cons_succ` and `wordC_cons` give
  `C(b :: V) = b 3^{k(V)} + 2 C(V)` (the reindexing of `_proof.md`
  Lemma 0), and `disc_cons` writes the composite numerator
  `disc d V y = 3^k y + d C(V)` of the longer word.
* The composite law (Lemma 0): a letter that follows the parity of `y`
  halves the numerator onto `T_d(y)` (`disc_cons_follow`), so a word
  followed for `A` steps has `3^k y + d C(V) = 2^A T_d^A(y)`
  (`composite_law`).
* The itinerary step (Lemma I, one letter at a time): a letter against
  the parity of `y` leaves the numerator odd (`disc_cons_off`), since
  `3` and `d` are odd.
* The halo law (Lemma P2'), in the prefix form the count consumes:
  for `j ≤ A`, `2^j ∣ 3^k y + d C(V)` iff the first `j` letters of `V`
  are those of `W(y)` (`halo_prefix`); since
  `Delta(V) y - d C(V) = 2^A y - (3^k y + d C(V))`
  (`discrepancy_eq`), this reads
  `v2(Delta(V) y - d C(V)) ≥ j` iff `V` and `W(y)` agree on the first
  `j` letters (`halo_law`).
* The count: words with a prescribed `j`-prefix number `2^(A-j)`
  (`prefix_count`), and `claim` transports the halo law through
  `Nat.card_congr`.
-/
import Collatz.G2Divergence.L438_BlindMainTerm.Statement
import Mathlib

namespace Collatz.L438

open PadicInt

/-! The shortcut frame -/

theorem two_dvd_iff (z : ℤ_[2]) : (2 : ℤ_[2]) ∣ z ↔ toZMod z = 0 := by
  rw [← RingHom.mem_ker, ker_toZMod, maximalIdeal_eq_span_p, Ideal.mem_span_singleton]
  norm_num

theorem zmod_two_cases (x : ZMod 2) : x = 0 ∨ x = 1 := by
  revert x
  decide

/-- Exact halving in `Z_2`: `half z` is an `m` with `2 m = z` when
`z` is even. -/
noncomputable def half (z : ℤ_[2]) : ℤ_[2] :=
  if h : toZMod z = 0 then ((two_dvd_iff z).2 h).choose else 0

theorem two_mul_half {z : ℤ_[2]} (h : (2 : ℤ_[2]) ∣ z) : 2 * half z = z := by
  have h' : toZMod z = 0 := (two_dvd_iff z).1 h
  simp only [half, h', ↓reduceDIte]
  exact ((two_dvd_iff z).2 h').choose_spec.symm

/-- The parity letter of `z ∈ Z_2`: `true` (the letter 1) iff `z` is
odd. -/
noncomputable def parity (z : ℤ_[2]) : Bool :=
  decide (toZMod z = 1)

/-- The shortcut map `T_d(n) = n/2` (`n` even), `(3n + d)/2` (`n` odd)
on `Z_2`. -/
noncomputable def shortcut (d : ℤ) (z : ℤ_[2]) : ℤ_[2] :=
  if parity z then half (3 * z + d) else half z

/-- The parity itinerary `W(y)`: letter `t` is the parity of
`T_d^t(y)`. -/
noncomputable def itin (d : ℤ) (y : ℤ_[2]) (t : ℕ) : Bool :=
  parity ((shortcut d)^[t] y)

theorem itin_zero (d : ℤ) (y : ℤ_[2]) : itin d y 0 = parity y := rfl

theorem itin_succ (d : ℤ) (y : ℤ_[2]) (t : ℕ) :
    itin d y (t + 1) = itin d (shortcut d y) t := by
  simp only [itin, Function.iterate_succ_apply]

/-- The numerator of the depth-`A` composite along `V`:
`3^k y + d C(V)`. -/
noncomputable def disc (d : ℤ) {A : ℕ} (V : Fin A → Bool) (y : ℤ_[2]) : ℤ_[2] :=
  3 ^ ones V * y + (d : ℤ_[2]) * (wordC V : ℤ_[2])

/-! Word calculus -/

theorem ones_cons {n : ℕ} (b : Bool) (V : Fin n → Bool) :
    ones (Fin.cons b V : Fin (n + 1) → Bool) = b.toNat + ones V := by
  simp only [ones, Finset.card_filter, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ]
  cases b <;> simp

theorem sigma_cons_zero {n : ℕ} (b : Bool) (V : Fin n → Bool) :
    sigma (Fin.cons b V : Fin (n + 1) → Bool) 0 = ones V := by
  simp only [sigma, ones, Finset.card_filter, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ]
  simp [Fin.succ_pos]

theorem sigma_cons_succ {n : ℕ} (b : Bool) (V : Fin n → Bool) (i : Fin n) :
    sigma (Fin.cons b V : Fin (n + 1) → Bool) i.succ = sigma V i := by
  simp only [sigma, Finset.card_filter, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ,
    Fin.succ_lt_succ_iff]
  simp

theorem wordC_cons {n : ℕ} (b : Bool) (V : Fin n → Bool) :
    wordC (Fin.cons b V : Fin (n + 1) → Bool) = b.toNat * 3 ^ ones V + 2 * wordC V := by
  rw [wordC, Fin.sum_univ_succ, sigma_cons_zero, wordC, Finset.mul_sum]
  simp only [Fin.cons_zero, Fin.cons_succ, sigma_cons_succ, Fin.val_succ, Fin.val_zero,
    pow_zero, mul_one, pow_succ]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

theorem disc_cons (d : ℤ) {n : ℕ} (b : Bool) (V : Fin n → Bool) (y : ℤ_[2]) :
    disc d (Fin.cons b V : Fin (n + 1) → Bool) y =
      3 ^ ones V * (3 ^ b.toNat * y + (d : ℤ_[2]) * (b.toNat : ℤ_[2])) +
        2 * ((d : ℤ_[2]) * (wordC V : ℤ_[2])) := by
  rw [disc, ones_cons, wordC_cons]
  push_cast
  ring

/-! The composite law (Lemma 0) -/

theorem toZMod_three : toZMod (3 : ℤ_[2]) = 1 := by
  rw [show (3 : ℤ_[2]) = ((3 : ℕ) : ℤ_[2]) by norm_num, map_natCast]
  decide

theorem toZMod_two : toZMod (2 : ℤ_[2]) = 0 := by
  rw [show (2 : ℤ_[2]) = ((2 : ℕ) : ℤ_[2]) by norm_num, map_natCast]
  decide

/-- The odd sign: `d` maps to `1` in `ZMod 2`. -/
theorem toZMod_sign {d : ℤ} (hd : d = 1 ∨ d = -1) : toZMod (d : ℤ_[2]) = 1 := by
  rcases hd with rfl | rfl
  · simp
  · simp only [Int.reduceNeg, Int.cast_neg, Int.cast_one, map_neg, map_one]
    decide

/-- The branch that follows the parity of `y` lands on `2 T_d(y)`. -/
theorem branch_follow {d : ℤ} (hd : d = 1 ∨ d = -1) (y : ℤ_[2]) :
    3 ^ (parity y).toNat * y + (d : ℤ_[2]) * ((parity y).toNat : ℤ_[2]) =
      2 * shortcut d y := by
  have hs := toZMod_sign hd
  unfold shortcut parity
  rcases zmod_two_cases (toZMod y) with h | h
  · have hp : decide (toZMod y = 1) = false := by simp [h]
    simp only [hp, Bool.false_eq_true, ↓reduceIte]
    rw [two_mul_half ((two_dvd_iff y).2 h)]
    simp
  · have hp : decide (toZMod y = 1) = true := by simp [h]
    have h2 : (2 : ℤ_[2]) ∣ 3 * y + d := by
      rw [two_dvd_iff, map_add, map_mul, h, hs, toZMod_three]
      decide
    simp only [hp, ↓reduceIte]
    rw [two_mul_half h2]
    simp

/-- One letter of the composite law: a first letter that follows the
parity of `y` halves the numerator onto `T_d(y)`. -/
theorem disc_cons_follow {d : ℤ} (hd : d = 1 ∨ d = -1) {n : ℕ} (V : Fin n → Bool)
    (y : ℤ_[2]) :
    disc d (Fin.cons (parity y) V : Fin (n + 1) → Bool) y = 2 * disc d V (shortcut d y) := by
  rw [disc_cons, branch_follow hd, disc]
  ring

/-- Lemma 0 (the composite law): if `y` follows the branch word `V`
for its first `A` steps, then `3^k y + d C(V) = 2^A T_d^A(y)`. -/
theorem composite_law {d : ℤ} (hd : d = 1 ∨ d = -1) :
    ∀ {A : ℕ} (V : Fin A → Bool) (y : ℤ_[2]), (∀ i : Fin A, V i = itin d y i) →
      disc d V y = 2 ^ A * (shortcut d)^[A] y := by
  intro A
  induction A with
  | zero =>
    intro V y _
    simp [disc, ones, wordC]
  | succ n ih =>
    intro V y hV
    have h0 : V 0 = parity y := hV 0
    have ht : ∀ i : Fin n, Fin.tail V i = itin d (shortcut d y) i := by
      intro i
      rw [Fin.tail, hV i.succ, Fin.val_succ, itin_succ]
    rw [← Fin.cons_self_tail V, h0, disc_cons_follow hd, ih _ _ ht,
      Function.iterate_succ_apply]
    ring

/-! The itinerary step (Lemma I) -/

/-- A first letter against the parity of `y` leaves the numerator
odd: the valuation of the discrepancy stops at the first differing
letter. -/
theorem disc_cons_off {d : ℤ} (hd : d = 1 ∨ d = -1) {n : ℕ} (b : Bool) (V : Fin n → Bool)
    (y : ℤ_[2]) (hb : b ≠ parity y) :
    ¬ (2 : ℤ_[2]) ∣ disc d (Fin.cons b V : Fin (n + 1) → Bool) y := by
  have hs := toZMod_sign hd
  rw [disc_cons, two_dvd_iff]
  unfold parity at hb
  simp only [map_add, map_mul, map_pow, map_natCast, hs]
  rw [toZMod_three, toZMod_two]
  rcases zmod_two_cases (toZMod y) with h | h <;> rw [h] at hb ⊢ <;> cases b <;> simp_all

/-! The halo law (Lemma P2') -/

/-- The halo law in prefix form: for `j ≤ A`, `2^j` divides the
composite numerator iff the first `j` letters of `V` are those of the
itinerary `W(y)`. -/
theorem halo_prefix {d : ℤ} (hd : d = 1 ∨ d = -1) :
    ∀ (j : ℕ) {A : ℕ} (V : Fin A → Bool) (y : ℤ_[2]), j ≤ A →
      ((2 : ℤ_[2]) ^ j ∣ disc d V y ↔ ∀ i : Fin A, (i : ℕ) < j → V i = itin d y i) := by
  intro j
  induction j with
  | zero =>
    intro A V y _
    simp
  | succ j ih =>
    intro A V y hj
    obtain ⟨n, rfl⟩ : ∃ n, A = n + 1 := ⟨A - 1, by omega⟩
    rw [← Fin.cons_self_tail V]
    by_cases h0 : V 0 = parity y
    · rw [h0, disc_cons_follow hd, pow_succ', mul_dvd_mul_iff_left two_ne_zero,
        ih (Fin.tail V) (shortcut d y) (by omega), Fin.forall_fin_succ]
      simp only [Fin.cons_zero, Fin.cons_succ, Fin.val_zero, Fin.val_succ, itin_zero, itin_succ,
        Nat.zero_lt_succ, Nat.succ_lt_succ_iff, true_implies, true_and]
    · constructor
      · intro h
        exact absurd (dvd_trans (dvd_pow_self 2 (Nat.succ_ne_zero j)) h)
          (disc_cons_off hd _ _ y h0)
      · intro h
        have h0' := h 0 (Nat.zero_lt_succ j)
        simp only [Fin.cons_zero] at h0'
        exact absurd h0' h0

/-- `Delta(V) y - d C(V) = 2^A y - (3^k y + d C(V))`. -/
theorem discrepancy_eq (d : ℤ) {A : ℕ} (V : Fin A → Bool) (y : ℤ_[2]) :
    (wordDelta V : ℤ_[2]) * y - (d : ℤ_[2]) * (wordC V : ℤ_[2]) = 2 ^ A * y - disc d V y := by
  rw [wordDelta, disc]
  push_cast
  ring

/-- Lemma P2' at depth `j ≤ A`: `v2(Delta(V) y - d C(V)) ≥ j` iff `V`
and `W(y)` agree on their first `j` letters. -/
theorem halo_law {d : ℤ} (hd : d = 1 ∨ d = -1) {A : ℕ} (V : Fin A → Bool) (y : ℤ_[2])
    {j : ℕ} (hj : j ≤ A) :
    (j : ℕ∞) ≤ v2 ((wordDelta V : ℤ_[2]) * y - (d : ℤ_[2]) * (wordC V : ℤ_[2])) ↔
      ∀ i : Fin A, (i : ℕ) < j → V i = itin d y i := by
  rw [v2, ← pow_dvd_iff_le_emultiplicity, discrepancy_eq,
    dvd_sub_right (dvd_mul_of_dvd_left (pow_dvd_pow 2 hj) y), halo_prefix hd j V y hj]

/-! The count -/

/-- Words of length `A` with a prescribed `j`-prefix number
`2^(A-j)`. -/
theorem prefix_count :
    ∀ (j : ℕ) {A : ℕ} (w : ℕ → Bool), j ≤ A →
      Nat.card {V : Fin A → Bool // ∀ i : Fin A, (i : ℕ) < j → V i = w i} = 2 ^ (A - j) := by
  intro j
  induction j with
  | zero =>
    intro A w _
    rw [Nat.card_congr (Equiv.subtypeUnivEquiv (fun (V : Fin A → Bool) (i : Fin A)
      (h : (i : ℕ) < 0) => absurd h (Nat.not_lt_zero _))), Nat.card_eq_fintype_card,
      Fintype.card_fun]
    simp
  | succ j ih =>
    intro A w hj
    obtain ⟨n, rfl⟩ : ∃ n, A = n + 1 := ⟨A - 1, by omega⟩
    have e : {V : Fin (n + 1) → Bool // ∀ i : Fin (n + 1), (i : ℕ) < j + 1 → V i = w i} ≃
        {V : Fin n → Bool // ∀ i : Fin n, (i : ℕ) < j → V i = w (i + 1)} :=
      { toFun := fun V => ⟨Fin.tail V.1, fun i hi => by
          simpa [Fin.tail] using V.2 i.succ (by simp; omega)⟩
        invFun := fun V => ⟨Fin.cons (w 0) V.1, by
          intro i hi
          refine Fin.cases ?_ (fun i hi => ?_) i hi
          · simp
          · simpa using V.2 i (by simpa using hi)⟩
        left_inv := fun V => by
          apply Subtype.ext
          have h0 : V.1 0 = w 0 := by simpa using V.2 0 (Nat.zero_lt_succ j)
          simp only
          rw [← h0, Fin.cons_self_tail]
        right_inv := fun V => by
          apply Subtype.ext
          simp }
    rw [Nat.card_congr e, ih (fun i => w (i + 1)) (by omega), Nat.add_sub_add_right]

/-- The claim: the halo law turns the valuation condition into a
prescribed `j`-prefix, `W(y)`'s, and the remaining `A - j` letters are
free. -/
theorem claim : statement := by
  intro d hd y A _ j hj
  rw [Nat.card_congr (Equiv.subtypeEquivRight (fun V => halo_law hd V y hj)),
    prefix_count j (itin d y) hj]

end Collatz.L438
