import Mathlib

/-!
# Computability facts for the eight-generator landing

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface. Mathlib's `Primrec`
library covers `ℕ` and lists but not the integer operations, so this module
proves that integer arithmetic is primitive recursive for Mathlib's encoding
of `ℤ` (`Equiv.intEquivNat`: `n ↦ 2 n`, `-[n+1] ↦ 2 n + 1`): the positive and
negative parts (`primrec_int_toNat`, `primrec_int_negPart`), the difference of
two naturals (`primrec_int_natSub`), and from these addition, negation,
subtraction, multiplication, Euclidean division and remainder, and the order.
`computable_find` is unbounded search for a computable relation that always
has a witness.
-/

namespace Collatz.CtFiniteOrbits

open Encodable Denumerable

section intEncoding

lemma encode_int_ofNat (n : ℕ) : encode (n : ℤ) = 2 * n := by
  change Equiv.intEquivNat (Int.ofNat n) = 2 * n
  simp [Equiv.intEquivNat, Equiv.intEquivNatSumNat]
  rfl

lemma encode_int_negSucc (n : ℕ) : encode (Int.negSucc n) = 2 * n + 1 := by
  change Equiv.intEquivNat (Int.negSucc n) = 2 * n + 1
  simp [Equiv.intEquivNat, Equiv.intEquivNatSumNat]

/-- The integer a natural number codes. -/
lemma ofNat_int (n : ℕ) :
    ofNat ℤ n = if n % 2 = 0 then ((n / 2 : ℕ) : ℤ) else Int.negSucc (n / 2) := by
  rcases Nat.even_or_odd' n with ⟨k, rfl | rfl⟩
  · have h : ofNat ℤ (2 * k) = k := by rw [← encode_int_ofNat, ofNat_encode]
    rw [h]
    split_ifs with hk
    · congr 1
      omega
    · omega
  · have h : ofNat ℤ (2 * k + 1) = Int.negSucc k := by rw [← encode_int_negSucc, ofNat_encode]
    rw [h]
    split_ifs with hk
    · omega
    · congr 1
      omega

end intEncoding

section intPrimrec

open Primrec

theorem primrec_int_toNat : Primrec Int.toNat := by
  refine Primrec.ofNat_iff.2 ?_
  have hc : PrimrecPred fun n : ℕ => n % 2 = 0 :=
    Primrec.eq.comp (Primrec.nat_mod.comp Primrec.id (Primrec.const 2)) (Primrec.const 0)
  refine (Primrec.ite hc (Primrec.nat_div.comp Primrec.id (Primrec.const 2))
    (Primrec.const 0)).of_eq fun n => ?_
  rw [ofNat_int]
  split_ifs <;> rfl

theorem primrec_int_negPart : Primrec fun z : ℤ => (-z).toNat := by
  refine Primrec.ofNat_iff.2 ?_
  have hc : PrimrecPred fun n : ℕ => n % 2 = 0 :=
    Primrec.eq.comp (Primrec.nat_mod.comp Primrec.id (Primrec.const 2)) (Primrec.const 0)
  refine (Primrec.ite hc (Primrec.const 0)
    (Primrec.succ.comp (Primrec.nat_div.comp Primrec.id (Primrec.const 2)))).of_eq fun n => ?_
  rw [ofNat_int]
  split_ifs
  · exact (Int.toNat_eq_zero.2 (by omega)).symm
  · rw [Int.neg_negSucc]
    rfl

/-- The difference of two naturals, as an integer. -/
theorem primrec_int_natSub : Primrec₂ fun a b : ℕ => (a : ℤ) - b := by
  refine Primrec₂.encode_iff.1 ?_
  refine (Primrec.ite Primrec.nat_le.swap
    (Primrec.nat_mul.comp (Primrec.const 2) Primrec.nat_sub)
    (Primrec.succ.comp (Primrec.nat_mul.comp (Primrec.const 2)
      (Primrec.nat_sub.comp (Primrec.nat_sub.comp Primrec.snd Primrec.fst)
        (Primrec.const 1))))).of_eq fun p => ?_
  obtain ⟨a, b⟩ := p
  dsimp only [Function.swap]
  split_ifs with h
  · rw [show (a : ℤ) - b = ((a - b : ℕ) : ℤ) by omega, encode_int_ofNat]
  · rw [show (a : ℤ) - b = Int.negSucc (b - a - 1) by rw [Int.negSucc_eq]; omega,
      encode_int_negSucc]

theorem primrec_int_natCast : Primrec fun n : ℕ => (n : ℤ) :=
  (primrec_int_natSub.comp Primrec.id (Primrec.const 0)).of_eq fun n => by simp

lemma int_eq_toNat_sub (z : ℤ) : z = (z.toNat : ℤ) - ((-z).toNat : ℤ) :=
  (Int.toNat_sub_toNat_neg z).symm

theorem primrec_int_add : Primrec₂ ((· + ·) : ℤ → ℤ → ℤ) := by
  have h1 := primrec_int_toNat
  have h2 := primrec_int_negPart
  refine (primrec_int_natSub.comp
    (Primrec.nat_add.comp (h1.comp Primrec.fst) (h1.comp Primrec.snd))
    (Primrec.nat_add.comp (h2.comp Primrec.fst) (h2.comp Primrec.snd))).of_eq fun p => ?_
  obtain ⟨x, y⟩ := p
  dsimp only
  conv_rhs => rw [int_eq_toNat_sub x, int_eq_toNat_sub y]
  push_cast
  ring

theorem primrec_int_neg : Primrec fun z : ℤ => -z :=
  (primrec_int_natSub.comp primrec_int_negPart primrec_int_toNat).of_eq fun z => by
    omega

theorem primrec_int_sub : Primrec₂ ((· - ·) : ℤ → ℤ → ℤ) :=
  (primrec_int_add.comp Primrec.fst (primrec_int_neg.comp Primrec.snd)).of_eq fun p => by
    simp [sub_eq_add_neg]

theorem primrec_int_mul : Primrec₂ ((· * ·) : ℤ → ℤ → ℤ) := by
  have h1 := primrec_int_toNat
  have h2 := primrec_int_negPart
  refine (primrec_int_natSub.comp
    (Primrec.nat_add.comp
      (Primrec.nat_mul.comp (h1.comp Primrec.fst) (h1.comp Primrec.snd))
      (Primrec.nat_mul.comp (h2.comp Primrec.fst) (h2.comp Primrec.snd)))
    (Primrec.nat_add.comp
      (Primrec.nat_mul.comp (h1.comp Primrec.fst) (h2.comp Primrec.snd))
      (Primrec.nat_mul.comp (h2.comp Primrec.fst) (h1.comp Primrec.snd)))).of_eq fun p => ?_
  obtain ⟨x, y⟩ := p
  dsimp only
  conv_rhs => rw [int_eq_toNat_sub x, int_eq_toNat_sub y]
  push_cast
  ring

/-- Euclidean division by a natural number, by cases on the sign. -/
lemma int_ediv_natCast (x : ℤ) (m : ℕ) :
    x / (m : ℤ) = if (-x).toNat = 0 then ((x.toNat / m : ℕ) : ℤ)
      else if m = 0 then 0 else -(((-x).toNat - 1) / m + 1 : ℕ) := by
  rcases x with k | k
  · simp
  · have hk : (-Int.negSucc k).toNat = k + 1 := by rw [Int.neg_negSucc]; rfl
    simp only [hk, Nat.add_one_ne_zero, ↓reduceIte]
    rcases m with _ | m
    · simp
    · simp only [Nat.add_one_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
      change Int.negSucc (k / (m + 1)) = _
      rw [Int.negSucc_eq]
      push_cast
      ring

theorem primrec_int_ediv_natCast : Primrec₂ fun (x : ℤ) (m : ℕ) => x / (m : ℤ) := by
  have h2 : Primrec fun p : ℤ × ℕ => (-p.1).toNat := primrec_int_negPart.comp Primrec.fst
  have hc1 : PrimrecPred fun p : ℤ × ℕ => (-p.1).toNat = 0 :=
    Primrec.eq.comp h2 (Primrec.const 0)
  have hc2 : PrimrecPred fun p : ℤ × ℕ => p.2 = 0 :=
    Primrec.eq.comp Primrec.snd (Primrec.const 0)
  refine (Primrec.ite hc1
    (primrec_int_natCast.comp
      (Primrec.nat_div.comp (primrec_int_toNat.comp Primrec.fst) Primrec.snd))
    (Primrec.ite hc2 (Primrec.const 0)
      (primrec_int_neg.comp (primrec_int_natCast.comp (Primrec.succ.comp
        (Primrec.nat_div.comp (Primrec.nat_sub.comp h2 (Primrec.const 1)) Primrec.snd))))))
    |>.of_eq fun p => (int_ediv_natCast p.1 p.2).symm

theorem primrec_int_ediv : Primrec₂ ((· / ·) : ℤ → ℤ → ℤ) := by
  have hc : PrimrecPred fun p : ℤ × ℤ => (-p.2).toNat = 0 :=
    Primrec.eq.comp (primrec_int_negPart.comp Primrec.snd) (Primrec.const 0)
  refine (Primrec.ite hc
    (primrec_int_ediv_natCast.comp Primrec.fst (primrec_int_toNat.comp Primrec.snd))
    (primrec_int_neg.comp (primrec_int_ediv_natCast.comp Primrec.fst
      (primrec_int_negPart.comp Primrec.snd)))).of_eq fun p => ?_
  obtain ⟨x, y⟩ := p
  dsimp only
  split_ifs with h
  · rw [Int.toNat_of_nonneg (by omega)]
  · rw [Int.toNat_of_nonneg (by omega), Int.ediv_neg, neg_neg]

theorem primrec_int_emod : Primrec₂ ((· % ·) : ℤ → ℤ → ℤ) :=
  (primrec_int_sub.comp Primrec.fst (primrec_int_mul.comp Primrec.snd primrec_int_ediv)).of_eq
    fun p => (Int.emod_def p.1 p.2).symm

theorem primrec_int_le : PrimrecRel ((· ≤ ·) : ℤ → ℤ → Prop) :=
  (Primrec.eq.comp (primrec_int_toNat.comp primrec_int_sub) (Primrec.const 0)).of_eq
    fun p => by simp only [Int.toNat_eq_zero]; omega

end intPrimrec

/-- Unbounded search for a computable relation that always has a witness is
computable (Mathlib's `Computable.find`). -/
theorem computable_find {α : Type} [Primcodable α] {p : α → ℕ → Prop} [DecidableRel p]
    (hp : ComputablePred fun q : α × ℕ => p q.1 q.2) (h : ∀ a, ∃ n, p a n) :
    Computable fun a => Nat.find (h a) :=
  Computable.find hp h

end Collatz.CtFiniteOrbits
