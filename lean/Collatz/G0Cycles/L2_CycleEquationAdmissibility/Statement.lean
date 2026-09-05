/-
Collatz/G0Cycles/L2_CycleEquationAdmissibility/Statement.lean -- the
statement of claim L2 (cycle equation + admissibility).

Wiki claim: collatz/theory/g0_cycles/L2_cycle_equation_admissibility.
Statement field: for the shortcut map T(x) = x/2 (x even), (3x+1)/2
(x odd) on the nonzero integers: a T-cycle traversal x_0, x_1, ...,
x_n = x_0 of period n >= 1 (not necessarily minimal) with k odd
steps at positions 0 <= q_1 < q_2 < ... < q_k <= n - 1 satisfies the
exact cycle equation x_0 (2^n - 3^k) = rho_n = sum_{i=1}^{k} 3^{k-i}
2^{q_i}. Consequences: (a) k >= 1 and n >= 1 for every cycle on the
nonzero integers; (b) positive cycles force 2^n > 3^k (all elements
negative forces 2^n < 3^k); (c) for any admissible position set,
3^k - 2^k <= rho_n <= 2^{n-k} (3^k - 2^k), with equality on the left
iff q_i = i - 1 (all odd steps first) and on the right iff
q_i = n - k + i - 1 (all odd steps last); (d) a minimal-period cycle
on Z+ rotated to start at its least element x_min has x_min odd,
q_1 = 0, and x_min = rho_n / (2^n - 3^k) within the bounds
transported from (c). The equation is a necessary condition;
realizability of an arbitrary parity word by an actual positive
cycle is not claimed sufficient from integrality alone.
[map: shortcut T]

Rendering notes (the fidelity file pins these):

* The traversal lives on ℤ (the prose's nonzero integers; negative
  cousin cycles are instances), so `collatzTZ` is the ℤ-side shortcut
  map. Both branch divisions are exact (x even; 3x+1 even for odd x),
  so `Int.ediv` introduces no floor junk. On ℤ+ it agrees with Core's
  ℕ-side `collatzT` (pinned in the fidelity file).
* "Period n (not necessarily minimal)" is the bare `T^[n] x = x`; the
  equation part carries no `n ≥ 1` or `x ≠ 0` hypothesis -- per the
  wiki card, the packaging covers the formal statement at n = 0 and
  non-minimal periods, a documented strict superset of the prose.
* The prose's positions q_1 < ⋯ < q_k are the increasing enumeration
  `oddPosEmb` of the odd-step position set; `k = a_n = oddStepsZ x n`
  counts the odd steps. rho over the sorted positions is Core's
  `cycleRho`; admissibility is Core's `AdmissiblePositions`, and the
  equation x (2^n − 3^k) = rho is Core's `CycleEquation`.
* Consequence (a)'s "n ≥ 1" half is definitional in this encoding (a
  cycle traversal has positive period by construction), so only
  "k ≥ 1" carries content; it takes `0 < n` as hypothesis.
* Consequence (b)'s negative half takes the start `x < 0` as the
  rendering of "all elements negative": the two are equivalent on a
  periodic traversal (x is itself an element, and T preserves sign;
  the fidelity file pins the all-elements form).
* Consequence (d) is stated division-free, through the equation
  x (2^n − 3^k) = rho together with positivity of the bracket, rather
  than as a quotient -- the wiki card's intended kernel form. Its
  minimality-of-period hypothesis is dropped (superset, per the
  card); the rotation to the least element is hypothesis-level
  (`x ≤ T^[j] x` for `j < n`).
* Realizability (the final caveat) asserts nothing and has no formal
  counterpart -- the equation parts are necessary conditions only.
-/
import Collatz.Core
import Mathlib.Data.Finset.Sort

namespace Collatz

/-- The **shortcut map on ℤ** (the wiki statement's map, on the
prose's nonzero-integer domain extended by the junk value
`T 0 = 0`): `T(x) = x/2` for even `x`, `(3x+1)/2` for odd `x`. Both
branch divisions are exact over ℤ. Restricted to ℤ+ this is Core's
`collatzT` (ℕ side). -/
def collatzTZ (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- The parity indicator `v(x)`: 1 if `x` is odd, 0 if `x` is even
(as a ℕ so it can sit in exponents). -/
def parityZ (x : ℤ) : ℕ :=
  if x % 2 = 0 then 0 else 1

/-- `a_j`: the number of odd steps among the first `j` shortcut steps
of `x`, `a_j = v_0 + ⋯ + v_{j−1}`. The statement's `k` is `a_n`. -/
def oddStepsZ (x : ℤ) (j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range j, parityZ (collatzTZ^[i] x)

/-- The set of odd-step positions among the first `n` shortcut steps
of `x`: `{0 ≤ i < n : v_i = 1}` (the statement's `q`-set, unsorted). -/
def oddPositions (x : ℤ) (n : ℕ) : Finset ℕ :=
  (Finset.range n).filter fun i => parityZ (collatzTZ^[i] x) = 1

/-- The parity indicator is 0/1-valued: `v(x) ≤ 1`. -/
theorem parityZ_le_one (x : ℤ) : parityZ x ≤ 1 := by
  unfold parityZ
  split <;> omega

private theorem sum_parityZ_eq_card' (x : ℤ) (s : Finset ℕ) :
    ∑ i ∈ s, parityZ (collatzTZ^[i] x) =
      (s.filter fun i => parityZ (collatzTZ^[i] x) = 1).card := by
  rw [← Finset.sum_filter_add_sum_filter_not s
    (fun i => parityZ (collatzTZ^[i] x) = 1)]
  have h1 : ∑ i ∈ s.filter (fun i => parityZ (collatzTZ^[i] x) = 1),
      parityZ (collatzTZ^[i] x) =
      (s.filter fun i => parityZ (collatzTZ^[i] x) = 1).card := by
    rw [Finset.card_eq_sum_ones]
    exact Finset.sum_congr rfl fun i hi => (Finset.mem_filter.1 hi).2
  have h2 : ∑ i ∈ s.filter (fun i => ¬parityZ (collatzTZ^[i] x) = 1),
      parityZ (collatzTZ^[i] x) = 0 := by
    refine Finset.sum_eq_zero fun i hi => ?_
    have hne := (Finset.mem_filter.1 hi).2
    have := parityZ_le_one (collatzTZ^[i] x)
    omega
  omega

/-- `|{odd positions}| = a_n`: the parity sum counts the odd
positions (this is what lets the increasing enumeration below be
indexed by `Fin (oddStepsZ x n)`). -/
theorem card_oddPositions (x : ℤ) (n : ℕ) :
    (oddPositions x n).card = oddStepsZ x n :=
  (sum_parityZ_eq_card' x (Finset.range n)).symm

/-- The statement's `q_1 < ⋯ < q_k`, 0-indexed (`q ⟨i−1⟩` is the
prose's `q_i`): the increasing enumeration of the odd-step positions,
as an order embedding `Fin a_n ↪o ℕ`. -/
def oddPosEmb (x : ℤ) (n : ℕ) : Fin (oddStepsZ x n) ↪o ℕ :=
  (oddPositions x n).orderEmbOfFin (card_oddPositions x n)

end Collatz

namespace Collatz.L2

/-- "A T-cycle traversal of period n with k odd steps at positions
0 ≤ q_1 < ⋯ < q_k ≤ n − 1 satisfies the exact cycle equation
x_0 (2^n − 3^k) = rho_n = Σ_{i=1}^{k} 3^{k−i} 2^{q_i}": the odd-step
positions, increasingly enumerated, are admissible in Core's sense,
and Core's cycle equation holds over them. -/
def exactCycleEquation : Prop :=
  ∀ (x : ℤ) (n : ℕ), collatzTZ^[n] x = x →
    AdmissiblePositions n (oddStepsZ x n) (oddPosEmb x n) ∧
      CycleEquation x n (oddStepsZ x n) (oddPosEmb x n)

/-- "(a) k ≥ 1 and n ≥ 1 for every cycle on the nonzero integers"
(the n ≥ 1 half is definitional -- a cycle has positive period by
construction -- so it enters as the hypothesis `0 < n`). -/
def oddStepsPositive : Prop :=
  ∀ (x : ℤ) (n : ℕ), x ≠ 0 → 0 < n → collatzTZ^[n] x = x →
    0 < oddStepsZ x n

/-- "(b) positive cycles force 2^n > 3^k". -/
def positiveCycleBracket : Prop :=
  ∀ (x : ℤ) (n : ℕ), 0 < x → 0 < n → collatzTZ^[n] x = x →
    3 ^ oddStepsZ x n < 2 ^ n

/-- "(b) ... (all elements negative forces 2^n < 3^k)" -- with the
start `x < 0` rendering "all elements negative" (equivalent on a
periodic traversal; the fidelity file pins the all-elements form). -/
def negativeCycleBracket : Prop :=
  ∀ (x : ℤ) (n : ℕ), x < 0 → 0 < n → collatzTZ^[n] x = x →
    2 ^ n < 3 ^ oddStepsZ x n

/-- "(c) for any admissible position set, 3^k − 2^k ≤ rho_n ≤
2^{n−k} (3^k − 2^k), with equality on the left iff q_i = i − 1 (all
odd steps first) and on the right iff q_i = n − k + i − 1 (all odd
steps last)" (0-indexed: `q i = i`, `q i = n − k + i`). -/
def rhoBounds : Prop :=
  ∀ (n k : ℕ) (q : Fin k → ℕ), AdmissiblePositions n k q →
    ((3 : ℤ) ^ k - 2 ^ k ≤ cycleRho k q ∧
      cycleRho k q ≤ 2 ^ (n - k) * (3 ^ k - 2 ^ k)) ∧
    (cycleRho k q = 3 ^ k - 2 ^ k ↔ ∀ i : Fin k, q i = i.val) ∧
    (cycleRho k q = 2 ^ (n - k) * (3 ^ k - 2 ^ k) ↔
      ∀ i : Fin k, q i = n - k + i.val)

/-- "(d) a minimal-period cycle on Z+ rotated to start at its least
element x_min has x_min odd, q_1 = 0, and
x_min = rho_n / (2^n − 3^k) within the bounds transported from (c)"
-- division-free (the wiki card's intended kernel form): the bracket
`2^n − 3^k` is positive and the value pinning runs through the
equation `x (2^n − 3^k) = rho` bounded by (c)'s sharp bounds. -/
def minNormalization : Prop :=
  ∀ (x : ℤ) (n : ℕ), 0 < x → 0 < n → collatzTZ^[n] x = x →
    (∀ j < n, x ≤ collatzTZ^[j] x) →
    x % 2 = 1 ∧
    (∀ hk : 0 < oddStepsZ x n, oddPosEmb x n ⟨0, hk⟩ = 0) ∧
    0 < 2 ^ n - (3 : ℤ) ^ oddStepsZ x n ∧
    (3 : ℤ) ^ oddStepsZ x n - 2 ^ oddStepsZ x n
        ≤ x * (2 ^ n - 3 ^ oddStepsZ x n) ∧
    x * (2 ^ n - 3 ^ oddStepsZ x n)
        ≤ 2 ^ (n - oddStepsZ x n)
            * ((3 : ℤ) ^ oddStepsZ x n - 2 ^ oddStepsZ x n)

/-- **L2 (cycle equation + admissibility).** The exact T-cycle
equation `x (2^n − 3^k) = rho_n = Σ_{i=1}^{k} 3^{k−i} 2^{q_i}` over
the admissible increasing enumeration of the odd-step positions, with
the admissibility consequences: (a) `k ≥ 1` on the nonzero integers;
(b) positive cycles force `2^n > 3^k`, all-negative cycles force
`2^n < 3^k`; (c) sharp rho bounds with both equality
characterizations, for any admissible position set; (d) minimum
normalization (odd minimum, `q_1 = 0`, positive bracket,
division-free value bounds). -/
def statement : Prop :=
  exactCycleEquation ∧ oddStepsPositive ∧ positiveCycleBracket ∧
    negativeCycleBracket ∧ rhoBounds ∧ minNormalization

end Collatz.L2
