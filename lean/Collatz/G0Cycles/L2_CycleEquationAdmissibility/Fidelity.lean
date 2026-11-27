/-
Collatz/G0Cycles/L2_CycleEquationAdmissibility/Fidelity.lean --
statement-fidelity suite for claim L2 (cycle equation +
admissibility).

Wiki claim: wiki/theory/g0_cycles/L2_cycle_equation_admissibility. The
restatement pins transcribe the PROSE forms -- including the prose's
DIVISION forms x_j = (3^{a_j} x_0 + ρ_j)/2^j and
x_min = ρ_n/(2^n − 3^k), which the statement renders division-free
(the divisions are exact, so nothing is lost either way). The
cycle-equation pin takes the prose-shaped hypothesis "q_1 < ⋯ < q_k
are THE odd-step positions" for an arbitrary enumeration q and
reduces it to the canonical `oddPosEmb` by uniqueness of monotone
enumerations. The all-elements-negative pin closes the negative
half of consequence (b) in the prose's own hypothesis shape.
Definition pins run the ℤ-side map on the trivial cycle and the −5
negative cousin (the prose's own instances); consequence probes
instantiate (a)/(b); non-vacuity witnesses satisfy (d)'s
minimum-rotation hypotheses on the trivial cycle. Realizability (the
statement's final caveat) asserts nothing and correctly has no pin.
-/
import Collatz.G0Cycles.L2_CycleEquationAdmissibility.Proof
import Mathlib.Tactic.NormNum

namespace Collatz

/-! ### The ℤ-side map and the parity indicator (statement
conventions) -/

-- Restatement pins: "T(x) = x/2 (x even), (3x+1)/2 (x odd)" and the
-- parity indicator's two values.
private theorem pin_1 (x : ℤ) (h : x % 2 = 0) : collatzTZ x = x / 2 :=
  collatzTZ_of_even h

private theorem pin_2 (x : ℤ) (h : x % 2 = 1) : collatzTZ x = (3 * x + 1) / 2 :=
  collatzTZ_of_odd h

private theorem pin_3 (x : ℤ) (h : x % 2 = 0) : parityZ x = 0 := parityZ_of_even h

private theorem pin_4 (x : ℤ) (h : x % 2 = 1) : parityZ x = 1 := parityZ_of_odd h

-- The unified step identity "T(x) = (3^{v(x)} x + v(x)) / 2", in the
-- prose's own division form (the division is exact; derived from the
-- division-free `two_mul_collatzTZ`).
private theorem pin_5 (x : ℤ) : collatzTZ x = (3 ^ parityZ x * x + (parityZ x : ℤ)) / 2 := by
  rw [← two_mul_collatzTZ x, Int.mul_ediv_cancel_left _ (by norm_num)]

-- Domain-agreement pin: on ℤ+ the ℤ-side map agrees with Core's
-- ℕ-side `collatzT` (the wiki statement's "shortcut map" is one map;
-- the ℤ domain is the prose's nonzero integers).
private theorem pin_6 (n : ℕ) : collatzTZ (n : ℤ) = (collatzT n : ℤ) := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · rw [collatzTZ_of_even (by omega), collatzT_of_even h]
    omega
  · rw [collatzTZ_of_odd (by omega), collatzT_of_odd h]
    omega

-- Definition pins: both branches, positive and negative; the −5
-- cousin cycle −5 → −7 → −10 → −5 traversed step by step.
#guard collatzTZ 3 = 5
#guard collatzTZ 8 = 4
#guard collatzTZ (-1) = -1
#guard collatzTZ (-5) = -7
#guard collatzTZ (-7) = -10
#guard collatzTZ (-10) = -5
#guard parityZ 4 = 0
#guard parityZ (-5) = 1
#guard parityZ 0 = 0

/-! ### Lemma A: the orbit formula (proof-page scaffolding, pinned
because the statement's ρ is defined through it) -/

-- Restatement pins: "a_j := v_0 + … + v_{j−1}" and the ρ_j defining
-- sum's exponent in the prose's second display form
-- "ρ_j = Σ_{0 ≤ i < j} v_i · 3^{a_j − a_{i+1}} · 2^i" (Proof.lean
-- writes the exponent as the Ico-sum "#odd steps strictly after i,
-- before j"; the two agree).
private theorem pin_7 (x : ℤ) (j : ℕ) :
    oddStepsZ x j = ∑ i ∈ Finset.range j, parityZ (collatzTZ^[i] x) :=
  rfl

private theorem pin_8 (x : ℤ) (j : ℕ) :
    cycleRhoZ x j =
      ∑ i ∈ Finset.range j,
        (parityZ (collatzTZ^[i] x) : ℤ)
          * 3 ^ (oddStepsZ x j - oddStepsZ x (i + 1)) * 2 ^ i := by
  unfold cycleRhoZ
  refine Finset.sum_congr rfl fun i hi => ?_
  have hij : i + 1 ≤ j := Finset.mem_range.1 hi
  have hsplit : oddStepsZ x (i + 1) +
      (∑ m ∈ Finset.Ico (i + 1) j, parityZ (collatzTZ^[m] x)) =
        oddStepsZ x j :=
    Finset.sum_range_add_sum_Ico _ hij
  have hexp : (∑ m ∈ Finset.Ico (i + 1) j, parityZ (collatzTZ^[m] x))
      = oddStepsZ x j - oddStepsZ x (i + 1) := by omega
  rw [hexp]

-- **Lemma A**, in the prose's own division form
-- "x_j = (3^{a_j} x_0 + ρ_j) / 2^j" (exact division; derived from
-- the division-free `orbit_formula`).
private theorem pin_9 (x : ℤ) (j : ℕ) :
    collatzTZ^[j] x = (3 ^ oddStepsZ x j * x + cycleRhoZ x j) / 2 ^ j := by
  rw [← orbit_formula x j, Int.mul_ediv_cancel_left _ (by positivity)]

-- Definition pins for a_j and ρ_j: the trivial cycle (x = 1, n = 2:
-- parities 1, 0) and the −5 cousin (period 3: parities 1, 1, 0).
#guard oddStepsZ 1 2 = 1
#guard oddStepsZ (-5) 3 = 2
#guard cycleRhoZ 1 2 = 1
#guard cycleRhoZ (-5) 3 = 5

/-! ### The exact cycle equation -/

-- Each named statement part is carried by the claim.
private theorem pin_10 : L2.exactCycleEquation := L2.claim.1
private theorem pin_11 : L2.oddStepsPositive := L2.claim.2.1
private theorem pin_12 : L2.positiveCycleBracket := L2.claim.2.2.1
private theorem pin_13 : L2.negativeCycleBracket := L2.claim.2.2.2.1
private theorem pin_14 : L2.rhoBounds := L2.claim.2.2.2.2.1
private theorem pin_15 : L2.minNormalization := L2.claim.2.2.2.2.2

-- Traversal form: "x_0 · (2^n − 3^k) = ρ_n" for a period-n
-- traversal ("not necessarily minimal" = bare `T^[n] x = x`).
private theorem pin_16 (x : ℤ) (n : ℕ) (hper : collatzTZ^[n] x = x) :
    x * (2 ^ n - 3 ^ oddStepsZ x n) = cycleRhoZ x n :=
  cycle_equation_of_periodic hper

-- The q-set: "at positions 0 ≤ q_1 < q_2 < … < q_k ≤ n − 1 (i.e.
-- v_{q_i} = 1)" -- membership pin for the unsorted position set and
-- the admissibility of its increasing enumeration.
private theorem pin_17 (x : ℤ) (n q : ℕ) :
    q ∈ oddPositions x n ↔ q < n ∧ parityZ (collatzTZ^[q] x) = 1 := by
  simp [oddPositions]

private theorem pin_18 (x : ℤ) (n : ℕ) :
    StrictMono (oddPosEmb x n) ∧
      ∀ i : Fin (oddStepsZ x n), oddPosEmb x n i ≤ n - 1 := by
  refine ⟨(admissiblePositions_oddPosEmb x n).1, fun i => ?_⟩
  have := (admissiblePositions_oddPosEmb x n).2 i
  omega

-- **The cycle equation, prose-shaped**: for ANY increasing
-- enumeration q of the odd-step positions of a period-n traversal
-- (the prose fixes q as THE positions, in increasing order),
-- x·(2^n − 3^k) = Σ_{i=1}^{k} 3^{k−i}·2^{q_i} (0-indexed: the
-- prose's q_i is q ⟨i−1⟩ and 3^{k−i} is 3^{k−1−(i−1)}). Any such q
-- IS the canonical enumeration, by uniqueness of monotone
-- enumerations of a finset.
private theorem pin_19 (x : ℤ) (n : ℕ) (hper : collatzTZ^[n] x = x)
    (q : Fin (oddStepsZ x n) → ℕ) (hmono : StrictMono q)
    (hq : ∀ i, q i ∈ oddPositions x n) :
    x * (2 ^ n - 3 ^ oddStepsZ x n)
      = ∑ i : Fin (oddStepsZ x n),
          3 ^ (oddStepsZ x n - 1 - i.val) * 2 ^ (q i) := by
  have hu : q = ⇑(oddPosEmb x n) :=
    Finset.orderEmbOfFin_unique (card_oddPositions x n) hq hmono
  rw [hu]
  exact (L2.claim.1 x n hper).2

-- Consequence probe: the −5 cousin cycle (period 3, k = 2)
-- instantiates the equation exactly: −5·(2^3 − 3^2) = 5 = ρ_3.
private theorem pin_20 : collatzTZ^[3] (-5) = -5 := by decide

private theorem pin_21 : (-5 : ℤ) * (2 ^ 3 - 3 ^ oddStepsZ (-5) 3) = cycleRhoZ (-5) 3 :=
  cycle_equation_of_periodic (by decide)

/-! ### Consequences (a) and (b) -/

-- (a) "k ≥ 1 … for every cycle on the nonzero integers", plus the
-- prose's own contrapositive reading "if k = 0 the equation reads
-- x_0(2^n − 1) = 0, so n = 0 (as x_0 ≠ 0)". (The prose's "n ≥ 1"
-- half is definitional -- a cycle has positive length by
-- construction -- exactly as the statement's rendering notes record.)
private theorem pin_22 (x : ℤ) (n : ℕ) (hx : x ≠ 0) (hn : 0 < n)
    (hper : collatzTZ^[n] x = x) : 1 ≤ oddStepsZ x n :=
  L2.claim.2.1 x n hx hn hper

private theorem pin_23 (x : ℤ) (n : ℕ) (hx : x ≠ 0) (hper : collatzTZ^[n] x = x)
    (hk : oddStepsZ x n = 0) : n = 0 := by
  by_contra hn
  have := oddStepsZ_pos_of_periodic hx (by omega) hper
  omega

-- (b) "Positive cycles force 2^n > 3^k."
private theorem pin_24 (x : ℤ) (n : ℕ) (hx : 0 < x) (hn : 0 < n)
    (hper : collatzTZ^[n] x = x) : 3 ^ oddStepsZ x n < 2 ^ n :=
  L2.claim.2.2.1 x n hx hn hper

-- (b) "(all elements negative forces 2^n < 3^k)", in the prose's own
-- all-elements hypothesis shape: the start is an element (j = 0), so
-- the statement part applies directly.
private theorem pin_25 (x : ℤ) (n : ℕ) (hn : 0 < n)
    (hneg : ∀ j < n, collatzTZ^[j] x < 0)
    (hper : collatzTZ^[n] x = x) : 2 ^ n < 3 ^ oddStepsZ x n :=
  L2.claim.2.2.2.1 x n (by simpa using hneg 0 hn) hn hper

-- ... and conversely a negative start makes all elements negative
-- (T preserves sign), so the statement part's `x < 0` hypothesis
-- says no more than the prose.
private theorem pin_26 (x : ℤ) (hx : x < 0) (j : ℕ) : collatzTZ^[j] x < 0 :=
  iterate_collatzTZ_neg hx j

-- (b) instance on the trivial cycle (x = 1, n = 2, k = 1: 3 < 4)...
private theorem pin_27 : 3 ^ oddStepsZ 1 2 < 2 ^ 2 :=
  two_pow_gt_three_pow_of_pos_periodic (x := 1) (n := 2) (by norm_num)
    (by norm_num) (by decide)

-- ... and the negative half on the −5 cousin: 2^3 < 3^2 (8 < 9).
private theorem pin_28 : 2 ^ 3 < 3 ^ oddStepsZ (-5) 3 :=
  two_pow_lt_three_pow_of_neg_periodic (x := -5) (n := 3) (by norm_num)
    (by norm_num) (by decide)

/-! ### Consequence (c): sharp ρ bounds -/

-- "For any admissible position set … 3^k − 2^k ≤ ρ_n ≤
-- 2^{n−k}(3^k − 2^k), with equality on the left iff q_i = i − 1
-- (all odd steps first) and on the right iff q_i = n − k + i − 1
-- (all odd steps last)" (0-indexed: q i = i, q i = n − k + i).
private theorem pin_29 (n k : ℕ) (q : Fin k → ℕ) (h : AdmissiblePositions n k q) :
    (3 : ℤ) ^ k - 2 ^ k ≤ cycleRho k q ∧
      cycleRho k q ≤ 2 ^ (n - k) * (3 ^ k - 2 ^ k) :=
  (L2.claim.2.2.2.2.1 n k q h).1

private theorem pin_30 (n k : ℕ) (q : Fin k → ℕ) (h : AdmissiblePositions n k q) :
    (cycleRho k q = 3 ^ k - 2 ^ k ↔ ∀ i : Fin k, q i = i.val) ∧
      (cycleRho k q = 2 ^ (n - k) * (3 ^ k - 2 ^ k) ↔
        ∀ i : Fin k, q i = n - k + i.val) :=
  ⟨(L2.claim.2.2.2.2.1 n k q h).2.1, (L2.claim.2.2.2.2.1 n k q h).2.2⟩

-- The prose's factorization identity
-- "Σ_{i=1}^{k} 3^{k−i} 2^{i−1} = (3^k − 2^k)/(3 − 2) = 3^k − 2^k".
private theorem pin_31 (k : ℕ) :
    ∑ i : Fin k, (3 : ℤ) ^ (k - 1 - i.val) * 2 ^ i.val = 3 ^ k - 2 ^ k :=
  sum_three_pow_mul_two_pow k

-- Consequence probe: the sorted-positions bridge on the −5 cousin --
-- ρ via traversal = ρ via sorted positions = 5, with positions
-- {0, 1} (both odd steps first, so the LEFT sharpness bound is
-- attained: 3^2 − 2^2 = 5).
#guard oddPositions (-5) 3 = {0, 1}

private theorem pin_32 : cycleRhoZ (-5) 3 = 3 ^ 2 - 2 ^ 2 := by decide

/-! ### Consequence (d): minimum normalization -/

-- (d) in the prose's own division form: the minimum x of a positive
-- period-n cycle is odd, q_1 = 0, and "x_min = ρ_n / (2^n − 3^k),
-- with (3^k − 2^k)/(2^n − 3^k) ≤ x_min ≤ 2^{n−k}(3^k − 2^k)/(2^n −
-- 3^k)" -- derived from the division-free statement part (the
-- bracket is positive by (b) and the cycle equation makes the
-- division exact, so the prose divisions lose nothing).
private theorem pin_33 (x : ℤ) (n : ℕ) (hx : 0 < x) (hn : 0 < n)
    (hper : collatzTZ^[n] x = x) (hmin : ∀ j < n, x ≤ collatzTZ^[j] x) :
    x % 2 = 1 ∧
      (∀ hk : 0 < oddStepsZ x n, oddPosEmb x n ⟨0, hk⟩ = 0) ∧
      x = cycleRhoZ x n / (2 ^ n - 3 ^ oddStepsZ x n) ∧
      ((3 : ℤ) ^ oddStepsZ x n - 2 ^ oddStepsZ x n)
          / (2 ^ n - 3 ^ oddStepsZ x n) ≤ x ∧
      x ≤ 2 ^ (n - oddStepsZ x n)
            * ((3 : ℤ) ^ oddStepsZ x n - 2 ^ oddStepsZ x n)
          / (2 ^ n - 3 ^ oddStepsZ x n) := by
  obtain ⟨hodd, hq1, hbr, hlow, hup⟩ :=
    L2.claim.2.2.2.2.2 x n hx hn hper hmin
  have heq : x * (2 ^ n - 3 ^ oddStepsZ x n) = cycleRhoZ x n :=
    cycle_equation_of_periodic hper
  have hbrne : (2 ^ n - 3 ^ oddStepsZ x n : ℤ) ≠ 0 := ne_of_gt hbr
  refine ⟨hodd, hq1, ?_, ?_, ?_⟩
  · rw [← heq, Int.mul_ediv_cancel _ hbrne]
  · calc ((3 : ℤ) ^ oddStepsZ x n - 2 ^ oddStepsZ x n)
          / (2 ^ n - 3 ^ oddStepsZ x n)
        ≤ x * (2 ^ n - 3 ^ oddStepsZ x n) / (2 ^ n - 3 ^ oddStepsZ x n) :=
          Int.ediv_le_ediv hbr hlow
      _ = x := Int.mul_ediv_cancel _ hbrne
  · calc x
        = x * (2 ^ n - 3 ^ oddStepsZ x n) / (2 ^ n - 3 ^ oddStepsZ x n) :=
          (Int.mul_ediv_cancel _ hbrne).symm
      _ ≤ _ := Int.ediv_le_ediv hbr hup

-- Non-vacuity witness for (d): its four hypotheses are jointly
-- satisfiable -- the trivial T-cycle at its minimum (x = 1, n = 2).
private theorem pin_34 : (0 : ℤ) < 1 ∧ 0 < 2 ∧ collatzTZ^[2] 1 = 1 ∧
    ∀ j < 2, (1 : ℤ) ≤ collatzTZ^[j] 1 := by
  refine ⟨by norm_num, by norm_num, by decide, fun j hj => ?_⟩
  have hcases : j = 0 ∨ j = 1 := by omega
  rcases hcases with rfl | rfl <;> decide

-- Consequence probe for (d) on that witness: the minimum of the
-- trivial cycle is odd and q_1 = 0.
private theorem pin_35 : (1 : ℤ) % 2 = 1 ∧
    ∀ hk : 0 < oddStepsZ 1 2, oddPosEmb 1 2 ⟨0, hk⟩ = 0 := by
  have h := min_normalization (x := 1) (n := 2) (by norm_num) (by norm_num)
    (by decide) (fun j hj => by
      have hcases : j = 0 ∨ j = 1 := by omega
      rcases hcases with rfl | rfl <;> decide)
  exact ⟨h.1, h.2.1⟩

end Collatz
