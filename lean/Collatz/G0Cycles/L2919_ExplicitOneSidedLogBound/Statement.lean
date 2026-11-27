/-
Collatz/G0Cycles/L2919_ExplicitOneSidedLogBound/Statement.lean -- the
statement of claim L2919 (explicit one-sided logarithm bound).

Wiki claim: wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound.
Statement field: Let n,c be integers with n>=2^65536, 0<c<n/2, and
Lambda=c log(4/3)-n log(9/8)>0. Then
Lambda>(37/42) exp(-12288) n^(-14/3).
All constants and the threshold are explicit. The proof uses
elementary factorial bounds and symmetric rational integrals;
it assumes no external effective logarithm estimate.

Rendering notes:

* `n` and `c` are integers (`ℤ`); `n >= 2^65536` is `(2:ℤ) ^ 65536 ≤ n`
  and `0 < c < n/2` is `0 < c` together with `(c : ℝ) < (n : ℝ) / 2`,
  the half read in ℝ, so `n/2` is not rounded.
* `log` is the natural logarithm `Real.log`, and `Lambda` is
  `linForm n c = c log(4/3) - n log(9/8)`, a real number.
* `exp(-12288)` is `Real.exp (-12288)`, and `n^(-14/3)` is the real power
  `(n : ℝ) ^ (-(14/3 : ℝ))` (`Real.rpow`; here `n > 0`).
* The last two sentences of the field describe the constants and the proof
  method rather than assert a further mathematical property, so they are
  not part of `statement`; the proof module renders that method (elementary
  factorial bounds, the symmetric rational integrals) and uses no
  linear-forms-in-logarithms estimate.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Collatz.L2919

/-- The linear form `Lambda = c log(4/3) - n log(9/8)`. -/
noncomputable def linForm (n c : ℤ) : ℝ :=
  (c : ℝ) * Real.log (4 / 3) - (n : ℝ) * Real.log (9 / 8)

/-- The full claim: for integers `n ≥ 2^65536` and `0 < c < n/2` with
`Lambda > 0`, `Lambda > (37/42) exp(-12288) n^(-14/3)`. -/
def statement : Prop :=
  ∀ n c : ℤ, (2 : ℤ) ^ 65536 ≤ n → 0 < c → (c : ℝ) < (n : ℝ) / 2 → 0 < linForm n c →
    (37 / 42 : ℝ) * Real.exp (-12288) * (n : ℝ) ^ (-(14 / 3 : ℝ)) < linForm n c

end Collatz.L2919
