/-
Collatz/ModelsComputation/L5326_ReducedJointCarrySystem/Statement.lean -- the
statement of claim L5326 (reduced joint carry system).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system.
Statement field: A real value W on positive integers that tends to positive infinity and satisfies W(2m)>=W(m), W(2m+1)>=W(3m+2) for all m>=1 bounds every shortcut Collatz orbit; conversely boundedness supplies such a value without a finite representation requirement. For a d-dimensional row series W(n)=alpha A_b(n) beta, these two differences are linear functionals on the explicit 4d-dimensional reachable system J(m)=(z(m),z(3m),z(3m+1),z(3m+2)); an invariant cone containing J(1) and lying in their nonnegative half-spaces certifies weakness. A d-dimensional quadratic state has symmetric-square dimension h=d(d+1)/2 and joint dimension 4h.

Rendering notes:

* The shortcut map is the corpus's `collatzT`; "bounds every shortcut
  Collatz orbit" is `∀ n ≥ 1, ∃ B, ∀ k, collatzT^[k] n ≤ B`, the orbit
  including `n` itself. A value `W` on positive integers is
  `W : ℕ → ℝ`, its value at 0 never being read; "tends to positive
  infinity" is `Tendsto W atTop atTop`, and the two inequalities for all
  `m ≥ 1` are `IsWeak W` ("weak"; `W(2m+1) ≥ W(3m+2)` is
  `W(3m+2) ≤ W(2m+1)`).
* "Conversely boundedness supplies such a value" is read as: if every
  shortcut orbit of a positive integer is bounded, then some `W` is
  proper (tends to infinity) and weak. "Without a finite representation
  requirement" is the absence of any matrix presentation of `W`.
* A `d`-dimensional row series is stated over an arbitrary finite
  index type `ι` of cardinality `d` (`ι : Type`, `Fintype`,
  `DecidableEq`), with states row vectors `ι → ℝ` and `A_0 = F`,
  `A_1 = T` matrices over `ℝ`. `A_b(n)` is `abMat F T n`: the product
  of the matrices of the binary digits of `n` after the leading 1, in
  reading order (`abMat 1 = 1`, `abMat (2m) = abMat m * F`,
  `abMat (2m+1) = abMat m * T`); `z(n) = α A_b(n)` is `rowState`,
  `W(n) = α A_b(n) β` is `rowSeries`. The `d`-index case is
  `ι = Fin d`.
* The joint state space is `Fin 4 → ι → ℝ`, a block of four row
  vectors; `J(m)` is `jointState` (the `ι`-indexed rows `z(m)`,
  `z(3m)`, `z(3m+1)`, `z(3m+2)`). "Two differences are linear
  functionals" is: `E(m) = W(2m)-W(m)` equals `jointE F β (J m)` and
  `O(m) = W(2m+1)-W(3m+2)` equals `jointO T β (J m)`, both functionals
  being `IsLinearMap`s, for all `m ≥ 1`. "The explicit reachable
  system" is: `J(1)` is the displayed initial state
  `(α, αT, αFF, αFT)`, `J(2m) = jointMap0 (J m)` and
  `J(2m+1) = jointMap1 (J m)` (the two linear joint maps, also stated
  `IsLinearMap`) for `m ≥ 1`, and the joint space has dimension `4d`
  (`finrank = 4 * card ι`).
* "An invariant cone containing `J(1)` and lying in their nonnegative
  half-spaces certifies weakness" is stated for every set `C` of joint
  states with `J(1) ∈ C`, `C` closed under both joint maps, and both
  functionals nonnegative on `C`: then `IsWeak (rowSeries α F T β)`.
  Being a (convex) cone is not used, so the statement covers every
  cone and is formally stronger. "Weakness" is `IsWeak`, the two
  inequalities; properness is not part of what a cone certifies.
* "A `d`-dimensional quadratic state": `W(n) = z H z^T` for a matrix
  `H` over `ℝ`, `z(n) = α A_b(n)` as above with `ι = Fin d`. The
  symmetric-square index type is `UpperIdx d`, pairs `(i, j)` with
  `i ≤ j` (the monomials `z_i z_j`); `h = d(d+1)/2` is
  `Fintype.card (UpperIdx d) = d * (d + 1) / 2`. "Form a linear
  series" is: there are `α₂, β₂` and matrices `F₂, T₂` on `UpperIdx d`
  with `α₂ A_b(n) = (z_i z_j)_{i ≤ j}` and `W(n) = α₂ A_b(n) β₂` for
  all `n ≥ 1` (the matrices `abMat F₂ T₂`). "Joint dimension `4h`" is
  the dimension of the joint space over `UpperIdx d` (the joint
  construction of the previous bullet, quantified over every index
  type, applies to this lifted series): `finrank = 4 * h`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5326

open Matrix Filter

/-- The two inequalities of a weak value on positive integers:
`W(2m) ≥ W(m)` and `W(2m+1) ≥ W(3m+2)` for all `m ≥ 1`. -/
def IsWeak (W : ℕ → ℝ) : Prop :=
  ∀ m : ℕ, 1 ≤ m → W m ≤ W (2 * m) ∧ W (3 * m + 2) ≤ W (2 * m + 1)

/-- Every shortcut Collatz orbit of a positive integer is bounded. -/
def AllOrbitsBounded : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∃ B : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ B

/-- The reduced consumer: a proper weak value bounds every orbit, and
bounded orbits supply a proper weak value. -/
def ReducedConsumer : Prop :=
  (∀ W : ℕ → ℝ, Tendsto W atTop atTop → IsWeak W →
      ∀ n : ℕ, 1 ≤ n → ∃ B : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ B) ∧
    (AllOrbitsBounded → ∃ W : ℕ → ℝ, Tendsto W atTop atTop ∧ IsWeak W)

section Joint

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- `A_b(n)`: the product of the matrices of the binary digits of `n`
after its leading 1, `A_0 = F` and `A_1 = T`, in reading order. -/
def abMat (F T : Matrix ι ι ℝ) (n : ℕ) : Matrix ι ι ℝ :=
  if n ≤ 1 then 1 else abMat F T (n / 2) * (if n % 2 = 0 then F else T)
termination_by n
decreasing_by omega

/-- The row state `z(n) = α A_b(n)`. -/
def rowState (α : ι → ℝ) (F T : Matrix ι ι ℝ) (n : ℕ) : ι → ℝ :=
  α ᵥ* abMat F T n

/-- The row series `W(n) = α A_b(n) β`. -/
def rowSeries (α β : ι → ℝ) (F T : Matrix ι ι ℝ) (n : ℕ) : ℝ :=
  rowState α F T n ⬝ᵥ β

/-- The joint state space: four row blocks. -/
abbrev JointSpace (ι : Type) : Type :=
  Fin 4 → ι → ℝ

/-- The joint state `J(m) = (z(m), z(3m), z(3m+1), z(3m+2))`. -/
def jointState (α : ι → ℝ) (F T : Matrix ι ι ℝ) (m : ℕ) : JointSpace ι :=
  ![rowState α F T m, rowState α F T (3 * m), rowState α F T (3 * m + 1),
    rowState α F T (3 * m + 2)]

/-- Appending bit 0: `(z, Z₀, Z₁, Z₂) ↦ (zF, Z₀F, Z₀T, Z₁F)`. -/
def jointMap0 (F T : Matrix ι ι ℝ) (v : JointSpace ι) : JointSpace ι :=
  ![v 0 ᵥ* F, v 1 ᵥ* F, v 1 ᵥ* T, v 2 ᵥ* F]

/-- Appending bit 1: `(z, Z₀, Z₁, Z₂) ↦ (zT, Z₁T, Z₂F, Z₂T)`. -/
def jointMap1 (F T : Matrix ι ι ℝ) (v : JointSpace ι) : JointSpace ι :=
  ![v 0 ᵥ* T, v 2 ᵥ* T, v 3 ᵥ* F, v 3 ᵥ* T]

/-- The functional `E = z (F - I) β` on the joint state. -/
def jointE (F : Matrix ι ι ℝ) (β : ι → ℝ) (v : JointSpace ι) : ℝ :=
  (v 0 ᵥ* (F - 1)) ⬝ᵥ β

/-- The functional `O = z T β - Z₂ β` on the joint state. -/
def jointO (T : Matrix ι ι ℝ) (β : ι → ℝ) (v : JointSpace ι) : ℝ :=
  (v 0 ᵥ* T) ⬝ᵥ β - v 3 ⬝ᵥ β

/-- The exact joint representation of a `d`-dimensional row series
(`d = card ι`). -/
def JointRepresentation : Prop :=
  ∀ (ι : Type) [Fintype ι] [DecidableEq ι] (α β : ι → ℝ) (F T : Matrix ι ι ℝ),
    (∀ m : ℕ, 1 ≤ m →
      rowSeries α β F T (2 * m) - rowSeries α β F T m
          = jointE F β (jointState α F T m) ∧
        rowSeries α β F T (2 * m + 1) - rowSeries α β F T (3 * m + 2)
          = jointO T β (jointState α F T m)) ∧
    IsLinearMap ℝ (jointE F β) ∧ IsLinearMap ℝ (jointO T β) ∧
    IsLinearMap ℝ (jointMap0 F T) ∧ IsLinearMap ℝ (jointMap1 F T) ∧
    jointState α F T 1 = ![α, α ᵥ* T, (α ᵥ* F) ᵥ* F, (α ᵥ* F) ᵥ* T] ∧
    (∀ m : ℕ, 1 ≤ m →
      jointState α F T (2 * m) = jointMap0 F T (jointState α F T m) ∧
        jointState α F T (2 * m + 1) = jointMap1 F T (jointState α F T m)) ∧
    Module.finrank ℝ (JointSpace ι) = 4 * Fintype.card ι ∧
    (∀ C : Set (JointSpace ι), jointState α F T 1 ∈ C →
      (∀ v ∈ C, jointMap0 F T v ∈ C ∧ jointMap1 F T v ∈ C) →
      (∀ v ∈ C, 0 ≤ jointE F β v ∧ 0 ≤ jointO T β v) →
      IsWeak (rowSeries α β F T))

end Joint

/-- The symmetric-square index type: pairs `i ≤ j`, the monomials
`z_i z_j`. -/
abbrev UpperIdx (d : ℕ) : Type :=
  {p : Fin d × Fin d // p.1 ≤ p.2}

/-- The symmetric-square lift of a `d`-dimensional quadratic state:
dimension `h = d(d+1)/2`, a linear series of the monomials, and joint
dimension `4h`. -/
def QuadraticLift : Prop :=
  ∀ (d : ℕ) (α : Fin d → ℝ) (F T H : Matrix (Fin d) (Fin d) ℝ),
    Fintype.card (UpperIdx d) = d * (d + 1) / 2 ∧
      (∃ (α₂ β₂ : UpperIdx d → ℝ) (F₂ T₂ : Matrix (UpperIdx d) (UpperIdx d) ℝ),
        ∀ n : ℕ, 1 ≤ n →
          rowState α₂ F₂ T₂ n
              = (fun p : UpperIdx d => rowState α F T n p.1.1 * rowState α F T n p.1.2) ∧
            rowSeries α₂ β₂ F₂ T₂ n = (rowState α F T n ᵥ* H) ⬝ᵥ rowState α F T n) ∧
      Module.finrank ℝ (JointSpace (UpperIdx d)) = 4 * (d * (d + 1) / 2)

/-- Claim L5326. -/
def statement : Prop :=
  ReducedConsumer ∧ JointRepresentation ∧ QuadraticLift

end Collatz.L5326
