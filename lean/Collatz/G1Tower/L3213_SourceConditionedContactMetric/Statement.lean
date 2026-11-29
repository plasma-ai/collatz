/-
Collatz/G1Tower/L3213_SourceConditionedContactMetric/Statement.lean -- the
statement of claim L3213 (source-conditioned contact metric).

Wiki claim: wiki/theory/g1_tower/L3213_source_conditioned_contact_metric.
Statement field: Let G be positive definite, E have two independent columns, and let the
columns of Delta impose independent linear conditions on ker(E^t).
The quadratic quotient for E^t c=z has H0=(E^t G^-1 E)^-1.
Put R=Delta^t G^-1 E H0 and
S=Delta^t G^-1 Delta-R H0^-1 R^t. Then S is positive definite and
imposing Delta^t c=0 changes the quotient metric to
H=H0+R^t S^-1 R. For any positive definite two-dimensional old metric
G_old and invertible source matrix Y, tau=tr(G_old^-1 Y^t H Y)
satisfies C2^2<=tau<=2 C2^2, where C2 is the corresponding quadratic
operator norm. If S=L diag(d_i)L^t and Z=L^-1 RY, its correction
trace is sum_i Z_i G_old^-1 Z_i^t/d_i. A linear least-quadratic lift
into p coefficients has l1 operator norm at most sqrt(p tau) from
any old norm dominating the quadratic norm G_old. Empty contact sets
contribute zero correction.

Rendering notes:

* All matrices are real, `Matrix (Fin _) (Fin _) ℝ`; `G` is `n x n`, `E`
  is `n x 2`, `Delta` is `n x m`, with `n m : ℕ` arbitrary, and
  `G_old`, `Y` are `2 x 2`. "Independent columns of `E`" is
  `LinearIndependent ℝ Eᵀ` (the rows of `Eᵀ` are the columns of `E`).
  "The columns of `Delta` impose independent linear conditions on
  `ker(E^t)`" is `ContactIndependent`: the functionals
  `k ↦ (Delta^t k)_j` are linearly independent on `{k | E^t k = 0}`,
  i.e. a coefficient vector `a` with `(Delta a) . k = 0` for every
  `k` in the kernel is zero.
* Inverses are Mathlib's `Matrix` inverse (`⁻¹`); the claim's own
  conclusions force the relevant matrices to be invertible.
* "The quadratic quotient for `E^t c = z` has `H0`" is
  `IsQuotientMetric G E (fun _ => True) (baseMetric G E)`: the minimum of
  `c^t G c` over `c` with `E^t c = z` exists and equals `z^t H0 z`
  for every `z`. "Imposing `Delta^t c = 0` changes the quotient metric
  to `H`" is the same predicate with the extra feasibility condition
  `Delta^t c = 0` and the matrix `fullMetric = H0 + R^t S^-1 R`.
  `baseMetric`, `contactRows`, `innovation`, `fullMetric` are `H0`, `R`, `S`,
  `H`.
* "`C2` is the corresponding quadratic operator norm" is the least
  `C ≥ 0` with `(Y w)^t H (Y w) ≤ C^2 w^t G_old w` for all `w`; the
  conclusion asserts that this least element exists and obeys
  `C2^2 ≤ tau ≤ 2 C2^2` (`tau` is `tau`).
* "`S = L diag(d_i) L^t`" takes `L` unit lower triangular
  (`IsUnitLower`); the conclusion asserts that such `L` and positive
  `d` exist, and that for every such factorization the correction trace,
  `tr(G_old^-1 Y^t (H - H0) Y)` (`correctionTrace`), equals the sum over
  `i` of `Z_i G_old^-1 Z_i^t / d_i`, `Z_i` the `i`-th row of
  `Z = L^-1 R Y`.
* The lift is rendered through its coefficient matrix: a matrix
  `W : p x 2` with `W^t W = H` (squared Euclidean cost of the
  coefficients equals the quadratic cost), for any `p`. "Any old norm
  dominating the quadratic norm `G_old`" is any `g` with `g w ≥ 0` and
  `w^t G_old w ≤ (g w)^2`; the bound is `‖W Y w‖_1 ≤ sqrt(p tau) g w`
  for all `w`, which is the statement that the `l1` operator norm of
  `W Y` from `g` is at most `sqrt(p tau)`.
* "Empty contact sets contribute zero correction": `correctionTrace`
  vanishes when `Delta` has no columns (`m = 0`).
-/
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Real.Sqrt

open Matrix

namespace Collatz.L3213

/-- `H0 = (E^t G^-1 E)^-1`, the quotient metric of `E^t c = z`. -/
noncomputable def baseMetric {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ)
    (E : Matrix (Fin n) (Fin 2) ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  (Eᵀ * G⁻¹ * E)⁻¹

/-- `R = Delta^t G^-1 E H0`. -/
noncomputable def contactRows {n m : ℕ} (G : Matrix (Fin n) (Fin n) ℝ)
    (E : Matrix (Fin n) (Fin 2) ℝ) (Δ : Matrix (Fin n) (Fin m) ℝ) :
    Matrix (Fin m) (Fin 2) ℝ :=
  Δᵀ * G⁻¹ * E * baseMetric G E

/-- `S = Delta^t G^-1 Delta - R H0^-1 R^t`, the contact innovation. -/
noncomputable def innovation {n m : ℕ} (G : Matrix (Fin n) (Fin n) ℝ)
    (E : Matrix (Fin n) (Fin 2) ℝ) (Δ : Matrix (Fin n) (Fin m) ℝ) :
    Matrix (Fin m) (Fin m) ℝ :=
  Δᵀ * G⁻¹ * Δ - contactRows G E Δ * (baseMetric G E)⁻¹ * (contactRows G E Δ)ᵀ

/-- `H = H0 + R^t S^-1 R`, the claimed metric after the contacts. -/
noncomputable def fullMetric {n m : ℕ} (G : Matrix (Fin n) (Fin n) ℝ)
    (E : Matrix (Fin n) (Fin 2) ℝ) (Δ : Matrix (Fin n) (Fin m) ℝ) :
    Matrix (Fin 2) (Fin 2) ℝ :=
  baseMetric G E + (contactRows G E Δ)ᵀ * (innovation G E Δ)⁻¹ * contactRows G E Δ

/-- The columns of `Δ` impose linearly independent conditions on
`ker(E^t)`: a combination of the conditions that vanishes on the whole
kernel is trivial. -/
def ContactIndependent {n m : ℕ} (E : Matrix (Fin n) (Fin 2) ℝ)
    (Δ : Matrix (Fin n) (Fin m) ℝ) : Prop :=
  ∀ a : Fin m → ℝ, (∀ k : Fin n → ℝ, Eᵀ *ᵥ k = 0 → (Δ *ᵥ a) ⬝ᵥ k = 0) → a = 0

/-- `M` is the quotient metric of the cost `c^t G c` along `E^t c = z`
among the feasible vectors: for every `z` the least cost is `z^t M z`. -/
def IsQuotientMetric {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ)
    (E : Matrix (Fin n) (Fin 2) ℝ) (feasible : (Fin n → ℝ) → Prop)
    (M : Matrix (Fin 2) (Fin 2) ℝ) : Prop :=
  ∀ z : Fin 2 → ℝ,
    IsLeast {x : ℝ | ∃ c : Fin n → ℝ, Eᵀ *ᵥ c = z ∧ feasible c ∧ x = c ⬝ᵥ G *ᵥ c}
      (z ⬝ᵥ M *ᵥ z)

/-- A unit lower triangular matrix. -/
def IsUnitLower {m : ℕ} (L : Matrix (Fin m) (Fin m) ℝ) : Prop :=
  (∀ i, L i i = 1) ∧ ∀ i j, i < j → L i j = 0

/-- `tau = tr(G_old^-1 Y^t H Y)`. -/
noncomputable def tau {n m : ℕ} (G : Matrix (Fin n) (Fin n) ℝ)
    (E : Matrix (Fin n) (Fin 2) ℝ) (Δ : Matrix (Fin n) (Fin m) ℝ)
    (Gold Y : Matrix (Fin 2) (Fin 2) ℝ) : ℝ :=
  trace (Gold⁻¹ * Yᵀ * fullMetric G E Δ * Y)

/-- The correction trace `tr(G_old^-1 Y^t (H - H0) Y)`. -/
noncomputable def correctionTrace {n m : ℕ} (G : Matrix (Fin n) (Fin n) ℝ)
    (E : Matrix (Fin n) (Fin 2) ℝ) (Δ : Matrix (Fin n) (Fin m) ℝ)
    (Gold Y : Matrix (Fin 2) (Fin 2) ℝ) : ℝ :=
  trace (Gold⁻¹ * Yᵀ * (fullMetric G E Δ - baseMetric G E) * Y)

/-- Claim L3213. -/
def statement : Prop :=
  (∀ (n m : ℕ) (G : Matrix (Fin n) (Fin n) ℝ) (E : Matrix (Fin n) (Fin 2) ℝ)
      (Δ : Matrix (Fin n) (Fin m) ℝ),
      G.PosDef → LinearIndependent ℝ Eᵀ → ContactIndependent E Δ →
      IsQuotientMetric G E (fun _ => True) (baseMetric G E) ∧
      (innovation G E Δ).PosDef ∧
      IsQuotientMetric G E (fun c => Δᵀ *ᵥ c = 0) (fullMetric G E Δ) ∧
      ∀ Gold Y : Matrix (Fin 2) (Fin 2) ℝ, Gold.PosDef → IsUnit Y.det →
        (∃ C2 : ℝ,
          IsLeast {C : ℝ | 0 ≤ C ∧ ∀ w : Fin 2 → ℝ,
            (Y *ᵥ w) ⬝ᵥ fullMetric G E Δ *ᵥ (Y *ᵥ w) ≤ C ^ 2 * (w ⬝ᵥ Gold *ᵥ w)} C2 ∧
          C2 ^ 2 ≤ tau G E Δ Gold Y ∧ tau G E Δ Gold Y ≤ 2 * C2 ^ 2) ∧
        (∃ (L : Matrix (Fin m) (Fin m) ℝ) (d : Fin m → ℝ),
          IsUnitLower L ∧ (∀ i, 0 < d i) ∧ innovation G E Δ = L * diagonal d * Lᵀ) ∧
        (∀ (L : Matrix (Fin m) (Fin m) ℝ) (d : Fin m → ℝ),
          IsUnitLower L → innovation G E Δ = L * diagonal d * Lᵀ →
          correctionTrace G E Δ Gold Y =
            ∑ i, ((L⁻¹ * contactRows G E Δ * Y) i ⬝ᵥ
              Gold⁻¹ *ᵥ (L⁻¹ * contactRows G E Δ * Y) i) / d i) ∧
        (∀ (p : ℕ) (W : Matrix (Fin p) (Fin 2) ℝ), Wᵀ * W = fullMetric G E Δ →
          ∀ g : (Fin 2 → ℝ) → ℝ, (∀ w, 0 ≤ g w ∧ w ⬝ᵥ Gold *ᵥ w ≤ g w ^ 2) →
          ∀ w : Fin 2 → ℝ,
            ∑ i, |(W *ᵥ (Y *ᵥ w)) i| ≤ Real.sqrt (p * tau G E Δ Gold Y) * g w)) ∧
  ∀ (n : ℕ) (G : Matrix (Fin n) (Fin n) ℝ) (E : Matrix (Fin n) (Fin 2) ℝ)
    (Δ : Matrix (Fin n) (Fin 0) ℝ) (Gold Y : Matrix (Fin 2) (Fin 2) ℝ),
    correctionTrace G E Δ Gold Y = 0

end Collatz.L3213
