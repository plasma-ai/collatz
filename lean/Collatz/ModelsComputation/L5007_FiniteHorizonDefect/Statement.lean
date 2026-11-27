/-
Collatz/ModelsComputation/L5007_FiniteHorizonDefect/Statement.lean --
the statement of claim L5007 (exact finite-horizon defect).

Wiki claim: wiki/theory/models_computation/annular_gluing/L5007_finite_horizon_defect.
Statement field: For the positive odd 3n+1 map, fix an integer c>=8 and
define H_c, Lambda_c, V_c, and X_c by the finite valuation horizons
below, with rho=19/10. Then V_c>=0, X_c(1)=0, 0<=X_c(n)<=9(c+1)/10, and
X_c(n)>0 implies v2(3n+1)=1. For every orbit prefix before its first
hit of 1, T<=V_c(m)-V_c(S^T m)+7 sum_(t<T) X_c(S^t m). For each
positive odd m, the series sum_(t>=0) X_c(S^t m) is finite if and only
if its orbit reaches 1.

Rendering notes:

* Positive odd integers are `n : ℕ` with `Odd n`. `S` is Core's
  `syracuse` (`S(n) = (3n+1)/2^{a(n)}`, with `S(1) = 1`) and
  `a(n) = v2(3n+1)` is `padicValNat 2 (3 * n + 1)`, named `valuation`.
* The card's body definitions are rendered as written, with
  `rho = 19/10` as the literal `19 / 10`: `H_c(n) = floor(c log2 n)`
  is `horizon` (a natural floor of the real `c * logb 2 n`, which is
  nonnegative for `n ≥ 1`); `A_s(n) = sum_{i<s} a(S^i n)` is
  `partialSum`; `J_c(n) = max{s : A_s(n) <= H_c(n)}` is `lastIndex`,
  the supremum of that set of naturals; `Lambda_c(n)` is `finiteMax`,
  the maximum of `19 s/10 - A_s(n)` over `0 <= s <= J_c(n)` (a finite
  supremum over `Finset.range (J + 1)`); `V_c(n) = 7 (log2 n +
  Lambda_c(n))` is `potential`; and `X_c(n) = [19/10 - a(n) +
  Lambda_c(S n) - Lambda_c(n)]^+` is `defect`, the positive part taken
  as `max 0 _`. All are real-valued where the card is.
* "Fix an integer c >= 8" is quantified for every natural `c` with
  `8 ≤ c`, in each of the three parts below.
* The pointwise part states, for every odd `n`: `0 ≤ V_c(n)`,
  `0 ≤ X_c(n) ≤ 9 (c+1)/10`, and `0 < X_c(n)` implies `v2(3n+1) = 1`;
  and `X_c(1) = 0`.
* "Every orbit prefix before its first hit of 1" is `T` with
  `S^t m ≠ 1` for every `t < T` (so `S^T m` may itself be 1), for odd
  `m`; the inequality is in ℝ with the sum over `Finset.range T`.
* "The series is finite" is `Summable` over ℝ (its terms are
  nonnegative, so this is finiteness of the sum); "its orbit reaches 1"
  is Core's `ReachesOne syracuse m`.
-/
import Collatz.Core
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Algebra.Order.Floor.Semiring
import Mathlib.Topology.Algebra.InfiniteSum.Real

namespace Collatz.L5007

/-- `a(n) = v2(3n+1)`, the 2-adic valuation of `3n+1`. -/
def valuation (n : ℕ) : ℕ :=
  padicValNat 2 (3 * n + 1)

/-- `A_s(n) = sum_{i<s} a(S^i n)`. -/
def partialSum (n s : ℕ) : ℕ :=
  ∑ i ∈ Finset.range s, valuation (syracuse^[i] n)

/-- `H_c(n) = floor(c log2 n)`. -/
noncomputable def horizon (c n : ℕ) : ℕ :=
  ⌊(c : ℝ) * Real.logb 2 n⌋₊

/-- `J_c(n) = max{s : A_s(n) <= H_c(n)}`. -/
noncomputable def lastIndex (c n : ℕ) : ℕ :=
  sSup {s : ℕ | partialSum n s ≤ horizon c n}

/-- `Lambda_c(n) = max_{0 <= s <= J_c(n)} (19 s/10 - A_s(n))`. -/
noncomputable def finiteMax (c n : ℕ) : ℝ :=
  (Finset.range (lastIndex c n + 1)).sup' ⟨0, by simp⟩
    (fun s => 19 * (s : ℝ) / 10 - (partialSum n s : ℝ))

/-- `V_c(n) = 7 (log2 n + Lambda_c(n))`. -/
noncomputable def potential (c n : ℕ) : ℝ :=
  7 * (Real.logb 2 n + finiteMax c n)

/-- `X_c(n) = [19/10 - a(n) + Lambda_c(S n) - Lambda_c(n)]^+`. -/
noncomputable def defect (c n : ℕ) : ℝ :=
  max 0 (19 / 10 - (valuation n : ℝ) + finiteMax c (syracuse n) - finiteMax c n)

/-- "Then V_c>=0, X_c(1)=0, 0<=X_c(n)<=9(c+1)/10, and X_c(n)>0 implies
v2(3n+1)=1" -- for every `c >= 8` and positive odd `n`. -/
def pointwise : Prop :=
  ∀ c : ℕ, 8 ≤ c → defect c 1 = 0 ∧ ∀ n : ℕ, Odd n →
    0 ≤ potential c n ∧ 0 ≤ defect c n ∧ defect c n ≤ 9 * ((c : ℝ) + 1) / 10 ∧
      (0 < defect c n → padicValNat 2 (3 * n + 1) = 1)

/-- "For every orbit prefix before its first hit of 1,
T<=V_c(m)-V_c(S^T m)+7 sum_(t<T) X_c(S^t m)". -/
def cumulative : Prop :=
  ∀ c : ℕ, 8 ≤ c → ∀ m : ℕ, Odd m → ∀ T : ℕ, (∀ t < T, syracuse^[t] m ≠ 1) →
    (T : ℝ) ≤ potential c m - potential c (syracuse^[T] m) +
      7 * ∑ t ∈ Finset.range T, defect c (syracuse^[t] m)

/-- "For each positive odd m, the series sum_(t>=0) X_c(S^t m) is finite
if and only if its orbit reaches 1". -/
def summability : Prop :=
  ∀ c : ℕ, 8 ≤ c → ∀ m : ℕ, Odd m →
    (Summable (fun t : ℕ => defect c (syracuse^[t] m)) ↔ ReachesOne syracuse m)

/-- The full claim: the pointwise bounds, the cumulative inequality along
orbit prefixes, and the summability equivalence. -/
def statement : Prop :=
  pointwise ∧ cumulative ∧ summability

end Collatz.L5007
