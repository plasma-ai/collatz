/-
Collatz/G1Tower/L3483_EvaluationFiberQuotient/Statement.lean -- the
statement of claim L3483 (primitive cone bounds and the shared
evaluation fiber).

Wiki claim: wiki/theory/g1_tower/L3483_evaluation_fiber_quotient.
Statement field: Let K be a finite-rank free abelian group, E:K->Gamma a
surjection onto an integer lattice, F=ker E, and ell:K->Z^r. Choose lifts
k_i of a basis gamma_i of Gamma. Then E(ker ell) consists exactly of sum
a_i gamma_i with sum a_i ell(k_i) in ell(F); the least positive scalar
transporting such a direction is the order of that residual class in
Z^r/ell(F), when torsion. For rank-two Gamma contained in
Lambda_T(alpha)={(a,b):a alpha+b=0 mod 2^T}, alpha in Z_2, define
Q_T(Gamma)=sup 2^T gcd(a,b)_odd/(a+b) over nonzero a,b>=0 in Gamma.
Odd saturation preserves Q_T. If det Gamma=2^d o with o odd, its odd
saturation is Gamma+2^d Z^2, and Q_T is 2^T divided by the least
nonzero positive-cone norm in that saturation. Every such bound is at
most the least positive representative of alpha modulo 2^T. A fixed
direction with w=v2(a alpha+b)<infinity has bound at most
2^w gcd(a,b)_odd/(|a|+|b|) under every scalar transport into Lambda_T.

Rendering notes:

* `K` is a `Type` with `Module.Free ℤ K` and `Module.Finite ℤ K`; the
  integer lattice `Γ` is a `Type` with an `AddCommGroup` structure
  carrying a `ℤ`-basis `γ : Module.Basis (Fin n) ℤ Γ`, so it is
  isomorphic to `ℤ^n`; `E` and `ℓ : K →+ (Fin r → ℤ)` are additive
  homomorphisms, `E` surjective, and the lifts are `k : Fin n → K` with
  `E (k i) = γ i`. `F = ker E` is `AddMonoidHom.ker E`.
* "`E(ker ℓ)` consists exactly of `∑ aᵢ γᵢ` with `∑ aᵢ ℓ(kᵢ) ∈ ℓ(F)`" is
  the equivalence for every coefficient vector `a`, which covers every
  element of `Γ`, the basis expansion being unique. The residual
  `∑ aᵢ ℓ(kᵢ)` is `liftResidual`, and the class in `ℤ^r / ℓ(F)` is its
  image in the `AddSubgroup` quotient.
* "The least positive scalar transporting the direction" is the least
  positive natural `m` with `m • y ∈ E(ker ℓ)`; the claim is that this
  is `IsLeast` of the additive order of the residual class, under the
  hypothesis `IsOfFinAddOrder` that the class is torsion.
* The rank-two lattice `Γ` of the second half is an `AddSubgroup (ℤ × ℤ)`
  of finite index (the rank-two sublattices of `ℤ^2`), and `det Γ` is its
  index `Γ.index`. `α ∈ ℤ_2` is `PadicInt 2`, and "`aα + b ≡ 0 mod 2^T`"
  is `2^T ∣ aα + b` in `PadicInt 2`: `lambdaT α T`.
* `Q_T` is `Qbound T`, the real supremum of the values
  `primStat T a b = 2^T gcd(a,b)_odd/(|a|+|b|)` over the nonzero `(a, b)`
  with `a, b ≥ 0` in the lattice (the `ℕ` pairs `a, b` with cast pair in
  the set); `gcd(a,b)_odd` is `oddPart (Int.gcd a b)`, the quotient by the
  power of two exactly dividing it.
* "Odd saturation" is `oddSat Γ = {y | ∃ m odd, m y ∈ Γ}`; "preserves
  `Q_T`" is `Qbound T (oddSat Γ) = Qbound T Γ`. "`Γ + 2^d ℤ^2`" is
  `plusLattice Γ d`. The least nonzero positive-cone norm is an `IsLeast`
  natural `μ` of the set `a + b` over the nonzero cone points of the
  saturation, and the asserted value of `Q_T` is `2^T / μ`.
* "The least positive representative of `α` modulo `2^T`" is any
  `N₀ : ℕ` with `1 ≤ N₀ ≤ 2^T` and `2^T ∣ N₀ - α` in `ℤ_2` (it is
  unique); the bound is stated as `Qbound ≤ N₀` together with
  `BddAbove` of the values, so the supremum is not a junk value.
* "A fixed direction with `w = v2(aα+b) < ∞`" is a nonzero integer pair
  `(a, b)` and `w : ℕ` with `2^w ∣ aα+b` but `¬ 2^(w+1) ∣ aα+b`
  (which excludes `aα+b = 0`). "Every scalar transport into `Λ_T`" is
  every nonzero integer `k` with `k (a, b) ∈ Λ_T`, of either sign, and the
  bound reads off `primStat T (k a) (k b)`.
-/
import Mathlib

namespace Collatz.L3483

/-- The odd part `n_odd` of a natural number: `n` divided by the power of
two exactly dividing it. -/
def oddPart (n : ℕ) : ℕ :=
  n / 2 ^ padicValNat 2 n

/-- The primitive statistic `2^T gcd(a,b)_odd / (|a|+|b|)`. -/
noncomputable def primStat (T : ℕ) (a b : ℤ) : ℝ :=
  (2 : ℝ) ^ T * (oddPart (Int.gcd a b) : ℝ) / (|(a : ℝ)| + |(b : ℝ)|)

/-- `Λ_T(α) = {(a,b) : a α + b ≡ 0 mod 2^T}` for `α ∈ ℤ_2`. -/
def lambdaT (α : PadicInt 2) (T : ℕ) : Set (ℤ × ℤ) :=
  {y | (2 : PadicInt 2) ^ T ∣ (y.1 : PadicInt 2) * α + (y.2 : PadicInt 2)}

/-- The values of the statistic over the nonzero `(a, b)` with
`a, b ≥ 0` in `S`. -/
def boundValues (T : ℕ) (S : Set (ℤ × ℤ)) : Set ℝ :=
  {v | ∃ a b : ℕ, (a ≠ 0 ∨ b ≠ 0) ∧ ((a : ℤ), (b : ℤ)) ∈ S ∧
    v = primStat T a b}

/-- `Q_T(S) = sup 2^T gcd(a,b)_odd/(a+b)` over the nonzero cone points
of `S`. -/
noncomputable def Qbound (T : ℕ) (S : Set (ℤ × ℤ)) : ℝ :=
  sSup (boundValues T S)

/-- The norms `a + b` of the nonzero cone points `(a, b)` of `S`. -/
def coneNorms (S : Set (ℤ × ℤ)) : Set ℕ :=
  {n | ∃ a b : ℕ, (a ≠ 0 ∨ b ≠ 0) ∧ ((a : ℤ), (b : ℤ)) ∈ S ∧ n = a + b}

/-- The odd saturation `{y : m y ∈ Γ for some odd m}`. -/
def oddSat (Γ : AddSubgroup (ℤ × ℤ)) : Set (ℤ × ℤ) :=
  {y | ∃ m : ℕ, Odd m ∧ m • y ∈ Γ}

/-- `Γ + 2^d ℤ^2`. -/
def plusLattice (Γ : AddSubgroup (ℤ × ℤ)) (d : ℕ) : Set (ℤ × ℤ) :=
  {y | ∃ g ∈ Γ, ∃ z : ℤ × ℤ, y = g + (2 ^ d : ℤ) • z}

/-- The residual `∑ aᵢ ℓ(kᵢ)` of the direction `∑ aᵢ γᵢ` through the
lifts `kᵢ`. -/
def liftResidual {K : Type} [AddCommGroup K] {n r : ℕ}
    (ℓ : K →+ (Fin r → ℤ)) (k : Fin n → K) (a : Fin n → ℤ) : Fin r → ℤ :=
  ∑ i, a i • ℓ (k i)

/-- The first half: the image of `ker ℓ` is cut out by the residual
class in `ℤ^r / ℓ(F)`, and the least positive transporting scalar of a
direction is the order of that class when torsion. -/
def fiberQuotient : Prop :=
  ∀ (K : Type) [AddCommGroup K] [Module.Free ℤ K] [Module.Finite ℤ K]
    (Γ : Type) [AddCommGroup Γ] (n r : ℕ) (E : K →+ Γ),
    Function.Surjective E →
    ∀ (ℓ : K →+ (Fin r → ℤ)) (γ : Module.Basis (Fin n) ℤ Γ)
      (k : Fin n → K), (∀ i, E (k i) = γ i) →
    ∀ a : Fin n → ℤ,
      ((∑ i, a i • γ i) ∈ (AddMonoidHom.ker ℓ).map E ↔
        liftResidual ℓ k a ∈ (AddMonoidHom.ker E).map ℓ) ∧
      (IsOfFinAddOrder
          (QuotientAddGroup.mk (s := (AddMonoidHom.ker E).map ℓ)
            (liftResidual ℓ k a)) →
        IsLeast {m : ℕ | 0 < m ∧ m • (∑ i, a i • γ i) ∈
            (AddMonoidHom.ker ℓ).map E}
          (addOrderOf (QuotientAddGroup.mk (s := (AddMonoidHom.ker E).map ℓ)
            (liftResidual ℓ k a))))

/-- The second half: the primitive cone bounds `Q_T` of rank-two lattices
in `Λ_T(α)`: odd saturation, the exact cone optimum, the residue ceiling,
and the fixed-direction ceiling. -/
def primitiveCone : Prop :=
  ∀ (α : PadicInt 2) (T : ℕ) (Γ : AddSubgroup (ℤ × ℤ)), Γ.FiniteIndex →
    (∀ y ∈ Γ, y ∈ lambdaT α T) →
    Qbound T (oddSat Γ) = Qbound T Γ ∧
    (∀ d o : ℕ, Odd o → Γ.index = 2 ^ d * o →
      oddSat Γ = plusLattice Γ d ∧
      ∃ μ : ℕ, IsLeast (coneNorms (plusLattice Γ d)) μ ∧
        Qbound T Γ = (2 : ℝ) ^ T / μ) ∧
    (∀ N₀ : ℕ, 1 ≤ N₀ → N₀ ≤ 2 ^ T →
      (2 : PadicInt 2) ^ T ∣ (N₀ : PadicInt 2) - α →
      BddAbove (boundValues T Γ) ∧ Qbound T Γ ≤ N₀)

/-- The fixed-direction ceiling: a nonzero integer direction `(a, b)`
with `w = v2(aα + b)` finite has `primStat` at most
`2^w gcd(a,b)_odd/(|a|+|b|)` under every nonzero scalar `k` carrying it
into `Λ_T(α)`. -/
def fixedDirection : Prop :=
  ∀ (α : PadicInt 2) (T : ℕ) (a b : ℤ), (a ≠ 0 ∨ b ≠ 0) →
    ∀ w : ℕ, (2 : PadicInt 2) ^ w ∣ (a : PadicInt 2) * α + (b : PadicInt 2) →
      ¬ (2 : PadicInt 2) ^ (w + 1) ∣ (a : PadicInt 2) * α + (b : PadicInt 2) →
      ∀ k : ℤ, k ≠ 0 → (k * a, k * b) ∈ lambdaT α T →
        primStat T (k * a) (k * b) ≤
          (2 : ℝ) ^ w * (oddPart (Int.gcd a b) : ℝ) / (|(a : ℝ)| + |(b : ℝ)|)

/-- The full claim: the evaluation-fiber quotient, the primitive cone
bounds of rank-two lattices in `Λ_T(α)`, and the fixed-direction
ceiling. -/
def statement : Prop :=
  fiberQuotient ∧ primitiveCone ∧ fixedDirection

end Collatz.L3483
