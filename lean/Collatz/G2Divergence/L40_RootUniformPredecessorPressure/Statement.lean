/-
Collatz/G2Divergence/L40_RootUniformPredecessorPressure/Statement.lean -- the
statement of claim L40 (root-uniform predecessor pressure).

Wiki claim: wiki/theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure.
Statement field: Charter map C on the positive integers: C(n) = n/2 for even n,
C(n) = 3n + 1 for odd n. For m in Z+ let
Pred(m) = {n in Z+ : C^k(n) = m for some k >= 0} and
P_m(x) = #(Pred(m) cap [1, x]). Then for EVERY m in Z+ with 3 not
dividing m and every real x >= m:
P_m(x) >= (1/4) (x/m)^(9/40). In normal form: theta = 9/40 =
0.225, c = 1/4, K = 1 (threshold x >= m, linear), all constants
absolute (independent of m). No exceptional roots, no averaging,
no convergence input. [map: C]

Rendering notes:

* `C` is the corpus charter map `collatzC` on `ℕ`, and `C^k` is the
  iterate `collatzC^[k]` (`k = 0` is the identity, so `m ∈ Pred(m)`).
  `Z+` is `{n : ℕ | 1 ≤ n}`, so `Pred m` carries `1 ≤ n` and every
  root is quantified with `1 ≤ m`.
* `[1, x]` is the real interval: `P_m(x)` is `predCount m x`, the
  `Set.ncard` of the `n ∈ Pred m` with `1 ≤ (n : ℝ) ≤ x`; the set is
  finite (it lies below `x`), so `ncard` is its cardinality.
* "3 not dividing m" is `¬ 3 ∣ m`; "every real x >= m" is
  `∀ x : ℝ, (m : ℝ) ≤ x`.
* `(x/m)^(9/40)` is the real power `Real.rpow` with exponent
  `(9 : ℝ) / 40`; its base is at least 1 on the range `x ≥ m`.
* The normal form (theta = 9/40, c = 1/4, K = 1 with threshold
  `x ≥ m`) restates the inequality: the constants are the literals
  `9 / 40` and `1 / 4` and the threshold is `(m : ℝ) ≤ x`, so they are
  absolute (independent of `m`), and "no exceptional roots" is the universal
  quantifier over every `m` with `¬ 3 ∣ m`. "No averaging, no
  convergence input" describes the proof, not the statement, and adds
  no hypothesis.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Set.Card
import Collatz.Core

namespace Collatz.L40

/-- `Pred(m) = {n in Z+ : C^k(n) = m for some k >= 0}`: the positive
integers whose charter-map orbit visits `m`. -/
def Pred (m : ℕ) : Set ℕ :=
  {n : ℕ | 1 ≤ n ∧ ∃ k : ℕ, collatzC^[k] n = m}

/-- `P_m(x) = #(Pred(m) cap [1, x])` for real `x`. -/
noncomputable def predCount (m : ℕ) (x : ℝ) : ℕ :=
  (Pred m ∩ {n : ℕ | 1 ≤ (n : ℝ) ∧ (n : ℝ) ≤ x}).ncard

/-- The full claim: "for EVERY m in Z+ with 3 not dividing m and every
real x >= m: P_m(x) >= (1/4) (x/m)^(9/40)". -/
def statement : Prop :=
  ∀ m : ℕ, 1 ≤ m → ¬ 3 ∣ m → ∀ x : ℝ, (m : ℝ) ≤ x →
    (1 / 4 : ℝ) * (x / m) ^ ((9 : ℝ) / 40) ≤ (predCount m x : ℝ)

end Collatz.L40
