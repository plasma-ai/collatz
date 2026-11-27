/-
Collatz/G2Divergence/L52_PredecessorFloorSharpened/Statement.lean -- the
statement of claim L52 (predecessor floor sharpened).

Wiki claim: wiki/theory/g2_divergence/b1/L52_predecessor_floor_sharpened.
Statement field: Charter map C on the positive integers: C(n) = n/2 for even n,
C(n) = 3n + 1 for odd n. For m in Z+ let
Pred(m) = {n in Z+ : C^k(n) = m for some k >= 0} and
P_m(x) = #(Pred(m) cap [1, x]). Then for EVERY m in Z+ with 3 not
dividing m and every real x >= m:
P_m(x) >= c_* (x/m)^(27/64), where
c_* = 8095023335726428583502783/2166063406385685928716795904
(~3.74e-3) is an explicit certified rational. In normal form:
theta = 27/64 = 0.421875, c = c_*, K = 1 (threshold x >= m,
linear), all constants absolute (independent of m). Same
quantifiers as L40: cycle members and even roots included, no
exceptional roots, no averaging, no convergence input. [map: C]

Rendering notes:

* `C` is the corpus charter map `collatzC` on `ℕ`, and `C^k` is the
  iterate `collatzC^[k]`. `Pred(m)` and `P_m(x)` are the definitions
  claim L40 states with the same wording, `Collatz.L40.Pred` and
  `Collatz.L40.predCount`: `Pred m` is the set of `n` with `1 ≤ n` and
  `collatzC^[k] n = m` for some `k` (`k = 0` is the identity, so
  `m ∈ Pred(m)`), and `predCount m x` is the `Set.ncard` of the
  `n ∈ Pred m` with `1 ≤ (n : ℝ) ≤ x` (a finite set, so `ncard` is its
  cardinality).
* `Z+` is `{n : ℕ | 1 ≤ n}`, so every root is quantified with `1 ≤ m`;
  "3 not dividing m" is `¬ 3 ∣ m`; "every real x >= m" is
  `∀ x : ℝ, (m : ℝ) ≤ x`.
* `c_*` is the real number given by the displayed rational literal
  `8095023335726428583502783 / 2166063406385685928716795904`; "~3.74e-3"
  and "explicit certified rational" describe it and add nothing.
* `(x/m)^(27/64)` is the real power `Real.rpow` with exponent
  `(27 : ℝ) / 64`; its base is at least 1 on the range `x ≥ m`.
* The normal form (theta = 27/64, c = c_*, K = 1 with threshold
  `x ≥ m`) restates the inequality: the constants are literals and the
  threshold is `(m : ℝ) ≤ x`, so they are absolute (independent of
  `m`). "Same quantifiers as L40: cycle members and even roots
  included, no exceptional roots" is the universal quantifier over every
  `m` with `1 ≤ m` and `¬ 3 ∣ m`, with no parity or cycle hypothesis.
  "No averaging, no convergence input" describes the proof, not the
  statement, and adds no hypothesis.
-/
import Collatz.G2Divergence.L40_RootUniformPredecessorPressure.Statement

namespace Collatz.L52

/-- The full claim: "for EVERY m in Z+ with 3 not dividing m and every
real x >= m: P_m(x) >= c_* (x/m)^(27/64)" with the displayed rational
`c_*`. -/
def statement : Prop :=
  ∀ m : ℕ, 1 ≤ m → ¬ 3 ∣ m → ∀ x : ℝ, (m : ℝ) ≤ x →
    (8095023335726428583502783 / 2166063406385685928716795904 : ℝ) *
        (x / m) ^ ((27 : ℝ) / 64) ≤ (Collatz.L40.predCount m x : ℝ)

end Collatz.L52
