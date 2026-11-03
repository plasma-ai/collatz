/-
Collatz/G1Tower/L833_InverseWeightHeightObstruction/Statement.lean -- the
statement of claim L833 (inverse weight height obstruction).

Wiki claim: wiki/theory/g1_tower/L833_inverse_weight_height_obstruction.
Statement field: For s>0 and a finite positive function phi on the positive integers,
define (L_s phi)(z)=2^(-s)phi(2z)
+1_(z=2 mod3)(3/2)^s phi((2z-1)/3), omitting the second term
when its guard fails. There are no real t, constants 0<c<=C<infinity,
and such a phi for which, at every positive integer z,
c(z+1)^t<=phi(z)<=C(z+1)^t and L_s phi(z)<=phi(z).
This concerns exactly the stated operator and two-sided uniform
height comparison. [map: positive inverse branches of shortcut T]

Rendering notes:

* A finite positive function on the positive integers is `φ : ℕ → ℝ`
  with `0 < φ z` for every `z ≥ 1`; its value at `0` is unconstrained
  and never read (`2 z ≥ 2`, and `(2z-1)/3 ≥ 1` under the guard).
* `L_s φ` is `opL s φ`. The guard `z = 2 mod 3` is `z % 3 = 2`, and the
  second term is `0` when it fails, which is "omitting the second
  term". Under the guard `2z - 1` is divisible by 3, so the ℕ quotient
  `(2 * z - 1) / 3` is the exact integer `(2z-1)/3`.
* Powers are real powers (`Real.rpow`): `2^(-s)`, `(3/2)^s` and
  `(z+1)^t` with `t` an arbitrary real.
* The constants are reals with `0 < c ≤ C`; `C < ∞` is that `C` is a
  real number. "There are no real t, constants and such a phi" is
  read as: for every `s > 0` and every such `φ`, no `t, c, C` satisfy
  the three inequalities at every positive integer `z`.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Collatz.L833

/-- The operator `(L_s φ)(z) = 2^(-s) φ(2z) + 1_(z=2 mod 3) (3/2)^s φ((2z-1)/3)`. -/
noncomputable def opL (s : ℝ) (φ : ℕ → ℝ) (z : ℕ) : ℝ :=
  (2 : ℝ) ^ (-s) * φ (2 * z) +
    if z % 3 = 2 then (3 / 2 : ℝ) ^ s * φ ((2 * z - 1) / 3) else 0

/-- The full claim: for `s > 0` and a positive `φ` on the positive
integers, no real `t` and constants `0 < c ≤ C` give the two-sided
height comparison `c (z+1)^t ≤ φ z ≤ C (z+1)^t` together with
`L_s φ z ≤ φ z` at every positive integer `z`. -/
def statement : Prop :=
  ∀ s : ℝ, 0 < s → ∀ φ : ℕ → ℝ, (∀ z : ℕ, 1 ≤ z → 0 < φ z) →
    ¬ ∃ t c C : ℝ, 0 < c ∧ c ≤ C ∧
      ∀ z : ℕ, 1 ≤ z →
        c * ((z : ℝ) + 1) ^ t ≤ φ z ∧ φ z ≤ C * ((z : ℝ) + 1) ^ t ∧
          opL s φ z ≤ φ z

end Collatz.L833
