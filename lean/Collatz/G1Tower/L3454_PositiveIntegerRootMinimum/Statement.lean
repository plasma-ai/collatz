/-
Collatz/G1Tower/L3454_PositiveIntegerRootMinimum/Statement.lean -- the
statement of claim L3454 (positive integer root minimum).

Wiki claim: wiki/theory/g1_tower/L3454_positive_integer_root_minimum.
Statement field: Let Lambda be a rank-two sublattice of Z^2 and let S,T,d
be nonnegative integers and E a nonnegative integer. Set a=2^T,
b=3^d(E+3^S), and W_(A,B)(Z)=2^T A+3^d E B+3^(S+d)BZ. In the norm
sqrt((aA)^2+(bB)^2), let v,w be an ordered Gauss-reduced basis. The exact
minimum norm among nonzero rows for which W has no positive integer root
is ||v|| if W_v has no such root, and ||w|| otherwise. In the second case
W_w has no real root at least one. The same rule holds in the norm with
squared length (aA)^2+(bB)^2+kappa^2(A-fB)^2 for every kappa>=0 and
0<=af<=b. This optimizes raw norm, not norm after row-dependent removal of
bank content. For an actual original bank M>=1 with 2^(e+T) dividing
W(M), a guarded row gives M>=2^(e+T)/(a|A|+b|B|). Two independent rows
give the analogous bound with the maximum of their paid norms, without a
separate residue guard. [map: shortcut T]

Rendering notes:

* Rows are `ℤ × ℤ` (the pair `(A, B)`); `Λ` is a `Submodule ℤ (ℤ × ℤ)`
  of `Module.finrank ℤ Λ = 2`. `S, T, d, E` are naturals. `a` is
  `weightA T`, `b` is `weightB S d E`, both real.
* `W_(A,B)(Z)` is `bankForm S T d E (A, B) Z`, over any commutative
  ring: at `Z : ℝ` for real roots, at `Z : ℤ` for the bank values.
  "Positive integer root" is `HasPosIntRoot` (a natural `m ≥ 1`);
  "real root at least one" is `HasRealRootGeOne`.
* The norm is `rowNorm`, the square root of `gram r r`, with
  `gram κ f` the inner product of the squared length
  `(aA)^2+(bB)^2+κ^2(A-fB)^2`; the first norm is `κ = 0`, `f = 0`
  (the statement's first rule is stated at `gram 0 0`, and the
  generalization is stated for every real `κ ≥ 0` and real `f` with
  `0 ≤ a f ≤ b`).
* "Ordered Gauss-reduced basis" is `IsGaussBasis`: `v, w ∈ Λ`
  spanning `Λ`, independent (nonzero determinant), `‖v‖ ≤ ‖w‖` and
  `|⟨v,w⟩| ≤ ‖v‖²/2`, written `2 |⟨v,w⟩| ≤ ⟨v,v⟩`, all in the metric
  of the rule being stated.
* "The exact minimum norm is X" is `IsLeast` of the set of norms of
  nonzero rows of `Λ` whose `W` has no positive integer root. The
  case split "if W_v has no such root, ‖v‖, and ‖w‖ otherwise" is two
  implications, with "in the second case W_w has no real root at least
  one" as the third conjunct of `MinimumRule`; the rule and that
  clause are stated in both metrics.
* The original bank `M ≥ 1` is a natural number, evaluated at
  `(M : ℤ)`; `e` is a natural number. "Guarded row" is a row with no
  positive integer root (`¬ HasPosIntRoot`). `a|A| + b|B|` is the
  paid norm; the bound is stated in `ℝ`. "Two independent rows" are
  rows with nonzero determinant; each is divisible at the same `M`;
  the paid norm is the maximum of the two paid norms.
* The prose sentence "optimizes raw norm, not norm after row-dependent
  removal of bank content" is a comment on scope, not a mathematical
  assertion.
-/
import Mathlib

namespace Collatz.L3454

/-- `a = 2^T`. -/
noncomputable def weightA (T : ℕ) : ℝ := 2 ^ T

/-- `b = 3^d (E + 3^S)`. -/
noncomputable def weightB (S d E : ℕ) : ℝ := 3 ^ d * ((E : ℝ) + 3 ^ S)

/-- `W_(A,B)(Z) = 2^T A + 3^d E B + 3^(S+d) B Z` over a commutative ring. -/
def bankForm {R : Type} [CommRing R] (S T d E : ℕ) (r : ℤ × ℤ) (Z : R) : R :=
  2 ^ T * (r.1 : R) + 3 ^ d * (E : R) * (r.2 : R) + 3 ^ (S + d) * (r.2 : R) * Z

/-- `W_r` has a positive integer root. -/
def HasPosIntRoot (S T d E : ℕ) (r : ℤ × ℤ) : Prop :=
  ∃ m : ℕ, 1 ≤ m ∧ bankForm S T d E r (m : ℤ) = 0

/-- `W_r` has a real root at least one. -/
def HasRealRootGeOne (S T d E : ℕ) (r : ℤ × ℤ) : Prop :=
  ∃ Z : ℝ, 1 ≤ Z ∧ bankForm S T d E r Z = 0

/-- The inner product of the squared length
`(aA)^2 + (bB)^2 + κ^2 (A - f B)^2`. -/
noncomputable def gram (S T d E : ℕ) (κ f : ℝ) (x y : ℤ × ℤ) : ℝ :=
  (weightA T * x.1) * (weightA T * y.1) + (weightB S d E * x.2) * (weightB S d E * y.2) +
    κ ^ 2 * (x.1 - f * x.2) * (y.1 - f * y.2)

/-- The norm of a row in the metric `gram κ f`. -/
noncomputable def rowNorm (S T d E : ℕ) (κ f : ℝ) (x : ℤ × ℤ) : ℝ :=
  Real.sqrt (gram S T d E κ f x x)

/-- `v, w` is an ordered Gauss-reduced basis of `Λ` in the metric
`gram κ f`. -/
def IsGaussBasis (S T d E : ℕ) (κ f : ℝ) (Λ : Submodule ℤ (ℤ × ℤ)) (v w : ℤ × ℤ) : Prop :=
  v ∈ Λ ∧ w ∈ Λ ∧ Submodule.span ℤ {v, w} = Λ ∧ v.1 * w.2 - v.2 * w.1 ≠ 0 ∧
    rowNorm S T d E κ f v ≤ rowNorm S T d E κ f w ∧
    2 * |gram S T d E κ f v w| ≤ gram S T d E κ f v v

/-- The minimum rule for the basis `v, w` of `Λ` in the metric
`gram κ f`. -/
def MinimumRule (S T d E : ℕ) (κ f : ℝ) (Λ : Submodule ℤ (ℤ × ℤ)) (v w : ℤ × ℤ) : Prop :=
  (¬ HasPosIntRoot S T d E v →
    IsLeast {t : ℝ | ∃ x ∈ Λ, x ≠ 0 ∧ ¬ HasPosIntRoot S T d E x ∧ t = rowNorm S T d E κ f x}
      (rowNorm S T d E κ f v)) ∧
  (HasPosIntRoot S T d E v →
    IsLeast {t : ℝ | ∃ x ∈ Λ, x ≠ 0 ∧ ¬ HasPosIntRoot S T d E x ∧ t = rowNorm S T d E κ f x}
      (rowNorm S T d E κ f w)) ∧
  (HasPosIntRoot S T d E v → ¬ HasRealRootGeOne S T d E w)

/-- The paid norm `a|A| + b|B|` of a row. -/
noncomputable def paidNorm (S T d E : ℕ) (r : ℤ × ℤ) : ℝ :=
  weightA T * |(r.1 : ℝ)| + weightB S d E * |(r.2 : ℝ)|

/-- Claim L3454: the minimum rule in the raw norm and in every
source-aligned stretch, and the original-bank bounds. -/
def statement : Prop :=
  (∀ S T d E : ℕ, ∀ Λ : Submodule ℤ (ℤ × ℤ), Module.finrank ℤ Λ = 2 →
    (∀ v w : ℤ × ℤ, IsGaussBasis S T d E 0 0 Λ v w → MinimumRule S T d E 0 0 Λ v w) ∧
    (∀ κ f : ℝ, 0 ≤ κ → 0 ≤ weightA T * f → weightA T * f ≤ weightB S d E →
      ∀ v w : ℤ × ℤ, IsGaussBasis S T d E κ f Λ v w → MinimumRule S T d E κ f Λ v w)) ∧
  (∀ S T d E e M : ℕ, ∀ r : ℤ × ℤ, 1 ≤ M → ¬ HasPosIntRoot S T d E r →
    (2 : ℤ) ^ (e + T) ∣ bankForm S T d E r (M : ℤ) →
    (2 : ℝ) ^ (e + T) / paidNorm S T d E r ≤ M) ∧
  (∀ S T d E e M : ℕ, ∀ r₁ r₂ : ℤ × ℤ, 1 ≤ M → r₁.1 * r₂.2 - r₁.2 * r₂.1 ≠ 0 →
    (2 : ℤ) ^ (e + T) ∣ bankForm S T d E r₁ (M : ℤ) →
    (2 : ℤ) ^ (e + T) ∣ bankForm S T d E r₂ (M : ℤ) →
    (2 : ℝ) ^ (e + T) / max (paidNorm S T d E r₁) (paidNorm S T d E r₂) ≤ M)

end Collatz.L3454
