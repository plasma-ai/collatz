/-
Collatz/ModelsComputation/L5351_InvertibleExactCarryObstruction/Statement.lean -- the statement of
claim L5351 (invertible exact carry obstruction).

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction.
Statement field: Let F,T,A,B,C be invertible d by d real matrices, for a positive finite
integer d, satisfying AF=FA, BF=TA, CF=FB, AT=TB, BT=FC and CT=TC.
For real column vectors a and r define x(1)=a, x(2n)=F x(n) and
x(2n+1)=T x(n) for n>=1, and g(n)=r^T x(n). If g(n)>=g(n/2) for
every even n>=2 and g(n)>=g((3n+1)/2) for every odd n>=3, then g is
constant on the positive integers. In particular these exact carry
representations cannot provide strict scalar descent on either all
even steps or all odd steps above 1. No sign, positivity, order-cone,
margin or well-foundedness hypothesis is imposed on the matrices.
The same conclusion holds if the five matrices are nonnegative and
invertible, the six displayed equalities are replaced by entrywise
>=, and (A+B+C)(F+T) is irreducible.

Rendering notes:

* Matrices are `Matrix (Fin d) (Fin d) ℝ` with `0 < d`; "invertible"
  is `IsUnit`. Column vectors are `Fin d → ℝ`, `F x` is `F.mulVec x`
  and `r^T x` is `dotProduct r x`.
* The recursion defining `x` is rendered as the hypothesis
  `IsDigitOrbit F T a x` on an arbitrary `x : ℕ → Fin d → ℝ`
  (`x 1 = a`, `x (2n) = F x(n)`, `x (2n+1) = T x(n)` for `n ≥ 1`);
  these equations determine `x` on the positive integers, so
  quantifying over every such `x` is the prose's definition. `g` is
  `fun n => dotProduct r (x n)`.
* `n/2` and `(3n+1)/2` are ℕ division, exact on the even and odd
  arguments where they are used.
* "g is constant on the positive integers" is
  `∀ n m, 1 ≤ n → 1 ≤ m → g n = g m`.
* "In particular ... cannot provide strict scalar descent on either
  all even steps or all odd steps above 1" is read under the same
  hypotheses: it is not the case that `g (n/2) < g n` for every even
  `n ≥ 2`, and it is not the case that `g ((3n+1)/2) < g n` for every
  odd `n ≥ 3` (`NoStrictDescent`). The sentence "No sign, positivity,
  order-cone, margin or well-foundedness hypothesis is imposed" is
  reflected by `exactPart` carrying no such hypothesis.
* In the nonnegative variant, "nonnegative" is entrywise `0 ≤`, the
  six equalities are replaced by entrywise `≥` read from left to
  right (`AF ≥ FA`, `BF ≥ TA`, `CF ≥ FB`, `AT ≥ TB`, `BT ≥ FC`,
  `CT ≥ TC`; `WeakCarries`), and "irreducible" is Mathlib's
  `Matrix.IsIrreducible` (nonnegative with strongly connected
  positive-entry graph). The conclusion is the same as in
  `exactPart`: constancy and `NoStrictDescent`.
-/
import Mathlib

namespace Collatz.L5351

/-- The six exact carry identities `AF=FA, BF=TA, CF=FB, AT=TB, BT=FC,
CT=TC`. -/
def ExactCarries {d : ℕ} (F T A B C : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  A * F = F * A ∧ B * F = T * A ∧ C * F = F * B ∧
    A * T = T * B ∧ B * T = F * C ∧ C * T = T * C

/-- The six carry identities with each equality replaced by an
entrywise `≥`, read from left to right. -/
def WeakCarries {d : ℕ} (F T A B C : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  ∀ i j : Fin d,
    (F * A) i j ≤ (A * F) i j ∧ (T * A) i j ≤ (B * F) i j ∧
      (F * B) i j ≤ (C * F) i j ∧ (T * B) i j ≤ (A * T) i j ∧
        (F * C) i j ≤ (B * T) i j ∧ (T * C) i j ≤ (C * T) i j

/-- `x(1) = a`, `x(2n) = F x(n)` and `x(2n+1) = T x(n)` for `n ≥ 1`. -/
def IsDigitOrbit {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (a : Fin d → ℝ)
    (x : ℕ → Fin d → ℝ) : Prop :=
  x 1 = a ∧ ∀ n : ℕ, 1 ≤ n → x (2 * n) = F.mulVec (x n) ∧ x (2 * n + 1) = T.mulVec (x n)

/-- The two weak Collatz inequalities: `g(n) ≥ g(n/2)` for every even
`n ≥ 2` and `g(n) ≥ g((3n+1)/2)` for every odd `n ≥ 3`. -/
def WeakDescent (g : ℕ → ℝ) : Prop :=
  (∀ n : ℕ, 2 ≤ n → Even n → g (n / 2) ≤ g n) ∧
    (∀ n : ℕ, 3 ≤ n → Odd n → g ((3 * n + 1) / 2) ≤ g n)

/-- Strict scalar descent holds neither on all even steps nor on all
odd steps above 1. -/
def NoStrictDescent (g : ℕ → ℝ) : Prop :=
  ¬ (∀ n : ℕ, 2 ≤ n → Even n → g (n / 2) < g n) ∧
    ¬ (∀ n : ℕ, 3 ≤ n → Odd n → g ((3 * n + 1) / 2) < g n)

/-- The conclusion: `g` is constant on the positive integers, and in
particular gives no strict descent on all even or all odd steps. -/
def CarryConclusion (g : ℕ → ℝ) : Prop :=
  (∀ n m : ℕ, 1 ≤ n → 1 ≤ m → g n = g m) ∧ NoStrictDescent g

/-- The exact-carry obstruction for invertible real matrices. -/
def exactPart : Prop :=
  ∀ d : ℕ, 0 < d → ∀ F T A B C : Matrix (Fin d) (Fin d) ℝ,
    IsUnit F → IsUnit T → IsUnit A → IsUnit B → IsUnit C →
    ExactCarries F T A B C →
    ∀ (a r : Fin d → ℝ) (x : ℕ → Fin d → ℝ), IsDigitOrbit F T a x →
      WeakDescent (fun n => dotProduct r (x n)) → CarryConclusion (fun n => dotProduct r (x n))

/-- The nonnegative variant: nonnegative invertible matrices, weak
entrywise carries, and `(A+B+C)(F+T)` irreducible. -/
def nonnegPart : Prop :=
  ∀ d : ℕ, 0 < d → ∀ F T A B C : Matrix (Fin d) (Fin d) ℝ,
    (∀ i j, 0 ≤ F i j) → (∀ i j, 0 ≤ T i j) → (∀ i j, 0 ≤ A i j) →
    (∀ i j, 0 ≤ B i j) → (∀ i j, 0 ≤ C i j) →
    IsUnit F → IsUnit T → IsUnit A → IsUnit B → IsUnit C →
    WeakCarries F T A B C → ((A + B + C) * (F + T)).IsIrreducible →
    ∀ (a r : Fin d → ℝ) (x : ℕ → Fin d → ℝ), IsDigitOrbit F T a x →
      WeakDescent (fun n => dotProduct r (x n)) → CarryConclusion (fun n => dotProduct r (x n))

/-- The full claim: the exact invertible case and the nonnegative
weak-carry variant. -/
def statement : Prop :=
  exactPart ∧ nonnegPart

end Collatz.L5351
