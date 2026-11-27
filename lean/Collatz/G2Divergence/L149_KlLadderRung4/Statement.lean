/-
Collatz/G2Divergence/L149_KlLadderRung4/Statement.lean -- the statement of
claim L149 (KL ladder rung 4).

Wiki claim: wiki/theory/g2_divergence/b1/L149_kl_ladder_rung4.
Statement field: Charter map C on the positive integers: C(n) = n/2 for even n,
C(n) = 3n + 1 for odd n. For m in Z+ let
Pred(m) = {n in Z+ : C^k(n) = m for some k >= 0} and
P_m(x) = #(Pred(m) cap [1, x]). Then for EVERY m in Z+ with 3 not
dividing m and every real x >= m:
P_m(x) >= c_4 (x/m)^(41/64), where
c_4 = 236623599/222935164968095780060 (~1.0614e-12) is an
explicit certified rational. In normal form:
theta_4 = 41/64 = 0.640625, c = c_4, K = 1 (threshold x >= m,
linear), all constants absolute (independent of m). Same
quantifiers as L40/L52/L148: cycle members and even roots
included, no exceptional roots, no averaging, no convergence
input. [map: C]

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
* `c_4` is the real number given by the displayed rational literal
  `236623599 / 222935164968095780060`; "~1.0614e-12" and "explicit
  certified rational" describe it and add nothing.
* `(x/m)^(41/64)` is the real power `Real.rpow` with exponent
  `(41 : ℝ) / 64`; its base is at least 1 on the range `x ≥ m`.
* The normal form (theta_4 = 41/64, c = c_4, K = 1 with threshold
  `x ≥ m`) restates the inequality: the constants are literals and the
  threshold is `(m : ℝ) ≤ x`, so they are absolute (independent of
  `m`). "Same quantifiers as L40/L52/L148: cycle members and even roots
  included, no exceptional roots" is the universal quantifier over every
  `m` with `1 ≤ m` and `¬ 3 ∣ m`, with no parity or cycle hypothesis.
  "No averaging, no convergence input" describes the proof, not the
  statement, and adds no hypothesis.
-/
import Collatz.G2Divergence.L40_RootUniformPredecessorPressure.Statement

namespace Collatz.L149

/-- The full claim: "for EVERY m in Z+ with 3 not dividing m and every
real x >= m: P_m(x) >= c_4 (x/m)^(41/64)" with the displayed rational
`c_4`. -/
def statement : Prop :=
  ∀ m : ℕ, 1 ≤ m → ¬ 3 ∣ m → ∀ x : ℝ, (m : ℝ) ≤ x →
    (236623599 / 222935164968095780060 : ℝ) * (x / m) ^ ((41 : ℝ) / 64) ≤
      (Collatz.L40.predCount m x : ℝ)

end Collatz.L149
