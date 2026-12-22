import Collatz.Paper.Common
import Collatz.Paper.Marks

/-!
# Rigidity of first-visit counts

These definitions state the rigidity theorem without proof. Each clock charges
for even and odd departures up to the first shortcut visit, including a visit
at time zero. Dates and their shifts are integers.
-/

namespace Collatz.Paper.Rigidity

open Filter

/-- A miss has no finite cost. Either departure charge may be zero. -/
def FirstVisitCost (x y : ℕ) (c : ℕ × ℕ) (N : ℤ) : Prop :=
  ∃ t : ℕ, FirstVisit x y t ∧
    let j := oddSteps x t
    let cost : ℕ := c.1 * (t - j) + c.2 * j
    (cost : ℤ) = N

open scoped Classical in
/-- The sum at one start and date over all entries using clock `d`. -/
noncomputable def clockCount {k : ℕ} (y : Fin k → ℕ) (f : ℕ → Fin k → ℝ)
    (h : Fin k → ℤ) (c : Fin k → ℕ × ℕ) (d : ℕ × ℕ) (N : ℤ) (x : ℕ) : ℝ :=
  ∑ i : Fin k, if c i = d ∧ FirstVisitCost x (y i) d (N + h i) then f x i else 0

/-- One threshold works for all clocks and dates. The bound counts each
exceptional start once, including starts divisible by three. -/
def Cancellation (A : ℕ × ℕ → ℤ → ℕ → ℝ) : Prop :=
  let cancels (x : ℕ) : Prop := ∀ (d : ℕ × ℕ) (N : ℤ), A d N x = 0
  (∀ᶠ x : ℕ in atTop, U3 x → cancels x) ∧
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ X : ℝ in atTop,
      (count (starts X) (fun x => ¬ cancels x) : ℝ) ≤ C * (1 + Real.log X)

/-- Each fixed interval and residue class admits two positive constants
that work at every sufficiently large real cutoff. -/
def ManyDates (s : ℕ) (A : ℤ → ℕ → ℝ) : Prop :=
  ∀ l u : ℝ, l < u → ∀ m r : ℤ, 0 < m →
    ∃ c d : ℝ, 0 < c ∧ 0 < d ∧ ∀ᶠ X : ℝ in atTop,
      let v := log2 X
      let w := Real.sqrt (Real.log X)
      ∃ D : Finset ℤ, c * w ≤ (D.card : ℝ) ∧
        ∀ N ∈ D, Int.ModEq m N r ∧
          ((N : ℝ) - (s : ℝ) * v / (2 * gamma)) / Real.sqrt v ∈ Set.Ioo l u ∧
          d * X / w ≤ |∑ x ∈ starts X, A N x|

/-- Exactly one alternative holds. The total uses each distinct clock
once, and the second alternative fixes one charge sum for all windows. -/
def DateCounts : Prop :=
  ∀ (k : ℕ) (y : Fin k → ℕ) (f : ℕ → Fin k → ℝ) (h : Fin k → ℤ) (c : Fin k → ℕ × ℕ),
    (∀ i : Fin k, 1 ≤ y i) → Marks.IsMarkVector f →
    (∀ i : Fin k, Nat.Coprime (c i).1 (c i).2) →
      let A := clockCount y f h c
      let total (N : ℤ) (x : ℕ) : ℝ := ∑ d ∈ Finset.univ.image c, A d N x
      Xor (Cancellation A) (∃ i : Fin k, ManyDates ((c i).1 + (c i).2) total)

end Collatz.Paper.Rigidity
