/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Kron.lean -- the Kronecker packing
of small digit vectors for claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* Digit vectors with entries at most `2` are packed into one natural number in base `2^16`
  (`packN`, `packRev`); one multiplication and one digit extraction (`kdot`) then give a
  dot product (`kdot_spec`).
* The proof reads digits of a polynomial value (`digit_eval`) and bounds every coefficient of
  the product by `4 n` (`coeff_bound`).
-/
import Mathlib

namespace Collatz.L11745

open Polynomial

/-- The base of the packing of small digit vectors into one natural number. -/
def bs : ℕ := 65536

/-- The natural number with digits `f 0, ..., f (n-1)` in base `bs`. -/
def packN (f : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | n + 1 => packN f n + f n * bs ^ n

/-- The packing of the digits `f (n-1), ..., f 0`. -/
def packRev (f : ℕ → ℕ) (n : ℕ) : ℕ := packN (fun i => f (n - 1 - i)) n

/-- The digit `n - 1` of a product of packed numbers. -/
def kdot (P Q n : ℕ) : ℕ := (P * Q / bs ^ (n - 1)) % bs

/-- The polynomial with coefficients `f 0, ..., f (n-1)`. -/
noncomputable def upoly (f : ℕ → ℕ) (n : ℕ) : ℕ[X] := ∑ i ∈ Finset.range n, C (f i) * X ^ i

theorem upoly_eval (f : ℕ → ℕ) (n : ℕ) : (upoly f n).eval bs = packN f n := by
  induction n with
  | zero => simp [upoly, packN]
  | succ n ih =>
    rw [upoly, Finset.sum_range_succ, eval_add, ← upoly, ih, packN]
    simp

theorem upoly_coeff (f : ℕ → ℕ) (n i : ℕ) : (upoly f n).coeff i = if i < n then f i else 0 := by
  simp only [upoly, finset_sum_coeff, coeff_C_mul, coeff_X_pow, mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_eq]
  simp [Finset.mem_range]

theorem digit_eval (p : ℕ[X]) (hp : ∀ i, p.coeff i < bs) (m : ℕ) :
    (p.eval bs / bs ^ m) % bs = p.coeff m := by
  induction m generalizing p with
  | zero =>
    have h := divX_mul_X_add p
    have e : p.eval bs = (divX p).eval bs * bs + p.coeff 0 := by
      conv_lhs => rw [← h]
      simp
    rw [e]
    simp only [pow_zero, Nat.div_one]
    have := hp 0
    rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt this]
  | succ m ih =>
    have h := divX_mul_X_add p
    have e : p.eval bs = (divX p).eval bs * bs + p.coeff 0 := by
      conv_lhs => rw [← h]
      simp
    have hb : 0 < bs := by unfold bs; norm_num
    have h0 := hp 0
    rw [e, pow_succ', ← Nat.div_div_eq_div_mul]
    have : ((divX p).eval bs * bs + p.coeff 0) / bs = (divX p).eval bs := by
      rw [Nat.add_comm, Nat.add_mul_div_right _ _ hb, Nat.div_eq_of_lt h0, zero_add]
    rw [this, ih (divX p) (fun i => by rw [coeff_divX]; exact hp _)]
    rw [coeff_divX]

theorem coeff_bound (u w : ℕ → ℕ) (n : ℕ) (hu : ∀ i, u i ≤ 2) (hw : ∀ i, w i ≤ 2) (e : ℕ) :
    (upoly u n * upoly w n).coeff e ≤ 4 * n := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun a b => (upoly u n).coeff a * (upoly w n).coeff b)]
  have hterm : ∀ a ∈ Finset.range (e + 1), (upoly u n).coeff a * (upoly w n).coeff (e - a) ≤
      if a < n then 4 else 0 := by
    intro a _
    by_cases ha : a < n
    · rw [if_pos ha, upoly_coeff, upoly_coeff, if_pos ha]
      split_ifs
      · have := hu a; have := hw (e - a); nlinarith
      · simp
    · rw [if_neg ha, upoly_coeff, if_neg ha]; simp
  calc _ ≤ ∑ a ∈ Finset.range (e + 1), (if a < n then 4 else 0) := Finset.sum_le_sum hterm
    _ = ∑ a ∈ (Finset.range (e + 1)).filter (· < n), 4 := by rw [Finset.sum_filter]
    _ ≤ 4 * n := by
      rw [Finset.sum_const, smul_eq_mul]
      have hc : ((Finset.range (e + 1)).filter (· < n)).card ≤ n := by
        calc _ ≤ (Finset.range n).card := Finset.card_le_card (fun a ha => by
              simp only [Finset.mem_filter, Finset.mem_range] at ha ⊢; exact ha.2)
          _ = n := Finset.card_range n
      omega

theorem kdot_spec (u v : ℕ → ℕ) (n : ℕ) (hn : 1 ≤ n) (hu : ∀ i, u i ≤ 2) (hv : ∀ i, v i ≤ 2)
    (hB : 4 * n < bs) :
    kdot (packN u n) (packRev v n) n = ∑ i ∈ Finset.range n, u i * v i := by
  set w : ℕ → ℕ := fun i => v (n - 1 - i) with hwdef
  have hw : ∀ i, w i ≤ 2 := fun i => hv _
  have h1 : kdot (packN u n) (packRev v n) n = ((upoly u n * upoly w n).eval bs / bs ^ (n - 1)) % bs := by
    unfold kdot packRev
    rw [eval_mul, upoly_eval, upoly_eval]
  rw [h1, digit_eval _ (fun i => lt_of_le_of_lt (coeff_bound u w n hu hw i) hB)]
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun a b => (upoly u n).coeff a * (upoly w n).coeff b)]
  rw [Nat.succ_eq_add_one, show n - 1 + 1 = n by omega]
  refine Finset.sum_congr rfl fun a ha => ?_
  have ha' := Finset.mem_range.mp ha
  rw [upoly_coeff, upoly_coeff, if_pos ha', if_pos (by omega)]
  simp only [hwdef]
  congr 2
  omega

end Collatz.L11745
