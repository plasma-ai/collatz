/-
Collatz/G0Cycles/L375_C1Kernel/Fidelity.lean --
statement-fidelity suite for claim L375 (C1 necklace coprimality and
the loophole cells).

Wiki claim: wiki/theory/g0_cycles/L375_c1_kernel. Pin taxonomy:

* Display-form pin: the statement field defines rho by the prefix-sum
  display `rho(w) = SUM_{i<|w|} 3^{|w|-1-i} 2^{E_i}`; `wordRho` is a
  front recursion, and `wordRho_display` proves the general identity
  (all words, not samples).
* Bridge pin: part (iii)'s "Christoffel word" is the tree-defined
  `IsChristoffel`; the two-way bridge `isChristoffel_iff_exists_mech`
  (restated below) identifies these with the floor words `mech p q`
  of reduced slopes exactly as part (i) introduces them.
* Evaluation pins: `mech` on the three host slopes and the card's
  calibration slope 11/7 (rho = 3767, D = -139, gcd = 1); rotation
  pins (`rotate 0` is the word itself, a nontrivial rotation sample).
* Cycle replays: the three classical hosts satisfy the accumulation
  identity `D(w) * x = rho(w)` at their witnesses.
* Boundary and junk documentation: Christoffel words are nonempty
  with positive letters (why part (iii) never sees the empty word);
  the degenerate cell (p,q) = (1,0) has |2^1 - 3^0| = 1 and is
  excluded by (ii)'s `q >= 1` hypothesis; `mech p 0`, `wordRho []`,
  `wordDenom []`, and `ExactChain []` junk values.
* Projection pins: the four named parts project out of `claim` in
  card order.
-/
import Collatz.G0Cycles.L375_C1Kernel.Proof

namespace Collatz

/-! ### Display-form pin (statement field: "rho(w) =
SUM_{i<|w|} 3^{|w|-1-i} 2^{E_i} (E_i the letter prefix sums)") -/

/-- The front recursion `wordRho` equals the card's prefix-sum
display form, for every word: the `i`-th summand is
`3 ^ (|w| - 1 - i) * 2 ^ E_i` with `E_i = (w.take i).sum` the letter
prefix sum. -/
theorem wordRho_display (w : List ℕ) :
    wordRho w = ∑ i ∈ Finset.range w.length,
      3 ^ (w.length - 1 - i) * 2 ^ ((w.take i).sum) := by
  induction w with
  | nil => simp [wordRho]
  | cons e t ih =>
    rw [wordRho, ih, List.length_cons, Finset.sum_range_succ']
    have h0 : (3:ℤ) ^ (t.length + 1 - 1 - 0) * 2 ^ (((e :: t).take 0).sum)
        = 3 ^ t.length := by simp
    rw [h0, Finset.mul_sum, add_comm]
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    have hexp : t.length + 1 - 1 - (i + 1) = t.length - 1 - i := by omega
    rw [List.take_succ_cons, List.sum_cons, hexp, pow_add]
    ring

-- Display sample on the host word [1, 2]:
-- rho = 3^1 * 2^0 + 3^0 * 2^1 = 5.
#guard wordRho [1, 2] = 3 ^ 1 * 2 ^ 0 + 3 ^ 0 * 2 ^ 1

/-! ### Bridge pin (part (iii)'s "Christoffel word" vs part (i)'s
"lower Christoffel word mech(p,q)") -/

-- The tree-defined Christoffel words are exactly the floor words of
-- reduced slopes in [1,2] -- both directions, so (iii)'s quantifier
-- ranges over precisely the words (i) introduces.
private theorem pin_1 (w : List ℕ) :
    IsChristoffel w ↔ ∃ p q : ℕ, 0 < q ∧ q ≤ p ∧ p ≤ 2 * q ∧
      Nat.gcd p q = 1 ∧ w = mech p q :=
  isChristoffel_iff_exists_mech w

/-! ### Evaluation pins: mech on the host slopes and the calibration
slope 11/7 -/

#guard mech 1 1 = [1]
#guard mech 2 1 = [2]
#guard mech 3 2 = [1, 2]
#guard mech 11 7 = [1, 2, 1, 2, 1, 2, 2]
#guard wordRho (mech 11 7) = 3767
#guard wordDenom (mech 11 7) = -139
#guard wordDenom (mech 11 7) = 2 ^ 11 - 3 ^ 7
#guard Int.gcd (wordRho (mech 11 7)) (2 ^ 11 - 3 ^ 7) = 1

/-! ### Rotation pins (statement field: "and so does every rotation
of it") -/

-- `j = 0` in `necklaceCoprime` is the word `mech p q` itself.
private theorem pin_2 (p q : ℕ) : (mech p q).rotate 0 = mech p q :=
  List.rotate_zero (mech p q)

-- A nontrivial rotation sample at the reduced slope 5/3.
#guard mech 5 3 = [1, 2, 2]
#guard (mech 5 3).rotate 1 = [2, 2, 1]
#guard Int.gcd (wordRho ((mech 5 3).rotate 1)) (2 ^ 5 - 3 ^ 3) = 1

/-! ### Cycle replays: the three classical hosts satisfy the
accumulation identity D(w) * x = rho(w) at their witnesses -/

#guard wordDenom [2] = 1
#guard wordRho [2] = 1
#guard wordDenom [1] = -1
#guard wordRho [1] = 1
#guard wordDenom [1, 2] = -1
#guard wordRho [1, 2] = 5

private theorem pin_3 : wordDenom [2] * 1 = wordRho [2] :=
  ExactChain.denom_mul_eq L375.claim.2.2.2.1
private theorem pin_4 : wordDenom [1] * (-1) = wordRho [1] :=
  ExactChain.denom_mul_eq L375.claim.2.2.2.2.1
private theorem pin_5 : wordDenom [1, 2] * (-5) = wordRho [1, 2] :=
  ExactChain.denom_mul_eq L375.claim.2.2.2.2.2

/-! ### Boundary and junk documentation -/

-- Christoffel words are nonempty with positive letters (the prose's
-- "finite sequences of positive integers"): part (iii) never sees
-- the empty word or a zero letter.
private theorem pin_6 (w : List ℕ) (h : IsChristoffel w) : w ≠ [] ∧ ∀ e ∈ w, 1 ≤ e :=
  h.isStepWord

-- The degenerate cell (p, q) = (1, 0) has |2^1 - 3^0| = 1; part
-- (ii)'s `1 ≤ q` hypothesis excludes it, and no Christoffel word
-- reaches it (`mech 1 0` is the empty word, of length q = 0).
#guard ((2:ℤ) ^ 1 - 3 ^ 0).natAbs = 1
#guard mech 1 0 = []

-- A non-cell value for contrast: (5, 3) is not a loophole cell.
#guard ((2:ℤ) ^ 5 - 3 ^ 3).natAbs = 5

-- Junk values of the vocabulary on the empty word -- the statement
-- never quantifies over it (`1 ≤ d` and Christoffel words nonempty).
#guard wordRho ([] : List ℕ) = 0
#guard wordDenom ([] : List ℕ) = 0
private theorem pin_7 (x : ℤ) : ExactChain [] x x := rfl

/-! ### Projection pins: the named parts in card order -/

private theorem pin_8 : L375.necklaceCoprime := L375.claim.1
private theorem pin_9 : L375.unitCells := L375.claim.2.1
private theorem pin_10 : L375.cycleHosts := L375.claim.2.2.1
private theorem pin_11 : L375.hostsAttained := L375.claim.2.2.2

end Collatz
