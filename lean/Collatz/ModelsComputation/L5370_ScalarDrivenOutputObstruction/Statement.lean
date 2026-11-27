/-
Collatz/ModelsComputation/L5370_ScalarDrivenOutputObstruction/Statement.lean -- the
statement of claim L5370 (scalar-driven output obstruction).

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5370_scalar_driven_output_obstruction.
Statement field: Fix f,t>0, k0,k1,c>=0, y1 real, and z1>0. Define Y(1)=y1,
Z(1)=z1, Y(2n+b)=Y(n)+kb Z(n), and Z(2n+b)=rho_b Z(n),
where rho_0=f and rho_1=t. Put H(n)=Y(n)+c Z(n).
If H(2n)>=H(n) and H(2n+1)>=H(3n+2) for every n>=1,
then H is constant on the positive integers. Consequently a matrix
certificate under the coefficient conditions of proof Section 6, with
F=((P,u),(0,f)), T=((Q,v),(0,t)), u,v>=0, and nonnegative output
r=(ell,c) with ell P=ell Q=ell, cannot have a strict
dynamic parity. This covers a cyclic permutation P and any permutation Q,
because the certificate's even row forces ell to be constant on P's cycle.

Rendering notes:

* The claim is the conjunction `scalarDriven ∧ matrixProjection ∧
  permProjection`: the scalar theorem, the matrix consequence, and the
  permutation family.
* `scalarDriven`: `Y` and `Z` are arbitrary functions `ℕ → ℝ` satisfying
  the stated recursions for every `n ≥ 1` (they determine `Y` and `Z` on
  the positive integers; the values at `0` are unconstrained and never
  used). `ρ_0 = f`, `ρ_1 = t`; `H(n) = Y n + c * Z n`; the conclusion is
  `H m = H n` for all positive `m, n`.
* "The coefficient conditions of proof Section 6" are read from the
  proof: `F, T, A, B, C` nonnegative, `a > 0`, `r ≥ 0` nonzero, `F` and
  `T` with positive row sums, the six carry comparisons
  `AF ≥ FA, BF ≥ TA, CF ≥ FB, AT ≥ TB, BT ≥ FC, CT ≥ TC` (entrywise),
  the three leading-unit comparisons `Aa ≥ Ta, Ba ≥ F²a, Ca ≥ TFa`, and
  `e = rF - r ≥ 0`, `o = rT - rC ≥ 0` (`IsCertificate`, without the
  strictness requirement `e + o ≠ 0`, which is what the claim excludes).
  Matrices are indexed by `Fin d ⊕ Unit` (the phase coordinates and the
  driven coordinate); `a` acts on the right and `r` on the left.
* `F = ((P,u),(0,f))` is `triBlock P u f`: the block upper triangular
  matrix with phase block `P : Matrix (Fin d) (Fin d) ℝ`, column `u`, zero
  bottom-left block, and corner `f`; `T = triBlock Q v t` likewise, and
  `r = (ell, c)` is `outRow ell c`. "u, v ≥ 0" is `0 ≤ u i`, `0 ≤ v i`;
  "ell P = ell Q = ell" is `ell ᵥ* P = ell` and `ell ᵥ* Q = ell`.
* "Cannot have a strict dynamic parity" is the conclusion that neither
  dynamic row is nonzero: `r ᵥ* F - r = 0` and `r ᵥ* T - r ᵥ* C = 0`
  (for nonnegative rows this says `e + o = 0`).
* "A cyclic permutation P" is the permutation matrix `permMat σ` of a
  permutation `σ` of `Fin d` acting transitively
  (`∀ i j, ∃ k, (σ ^ k) i = j`, a single cycle, including `d = 1`), and
  "any permutation Q" is `permMat τ` of an arbitrary permutation `τ`; in
  `permProjection` the condition `ell P = ell Q = ell` is not assumed,
  only the certificate conditions.
-/
import Mathlib.Data.Matrix.Block
import Mathlib.Basic.Real.Basic
import Mathlib.GroupTheory.Perm.Basic

namespace Collatz.L5370

open Matrix

/-- Every entry of the matrix is nonnegative. -/
def IsNonneg {ι : Type} (M : Matrix ι ι ℝ) : Prop :=
  ∀ i j, 0 ≤ M i j

/-- Every row of the matrix has positive sum. -/
def HasPosRowSums {ι : Type} [Fintype ι] (M : Matrix ι ι ℝ) : Prop :=
  ∀ i, 0 < ∑ j, M i j

/-- The block upper triangular matrix `((P, u), (0, f))` on the phase
coordinates `Fin d` and one driven coordinate. -/
def triBlock {d : ℕ} (P : Matrix (Fin d) (Fin d) ℝ) (u : Fin d → ℝ) (f : ℝ) :
    Matrix (Fin d ⊕ Unit) (Fin d ⊕ Unit) ℝ :=
  Matrix.fromBlocks P (Matrix.of fun i _ => u i) 0 (Matrix.of fun _ _ => f)

/-- The output row `(ell, c)`. -/
def outRow {d : ℕ} (ell : Fin d → ℝ) (c : ℝ) : Fin d ⊕ Unit → ℝ :=
  Sum.elim ell fun _ => c

/-- The permutation matrix of `σ`: entry `(i, j)` is `1` when `σ i = j`. -/
def permMat {d : ℕ} (σ : Equiv.Perm (Fin d)) : Matrix (Fin d) (Fin d) ℝ :=
  Matrix.of fun i j => if σ i = j then 1 else 0

/-- The weak certificate conditions of proof Section 6: a positive column
`a` and a nonnegative nonzero row `r` with the six carry comparisons, the
three leading-unit comparisons, `e = rF - r ≥ 0` and `o = rT - rC ≥ 0`,
all entrywise; strictness of a dynamic row is not part of it. -/
def IsCertificate {ι : Type} [Fintype ι] [DecidableEq ι] (F T A B C : Matrix ι ι ℝ)
    (a r : ι → ℝ) : Prop :=
  (∀ i, 0 < a i) ∧ (∀ i, 0 ≤ r i) ∧ r ≠ 0 ∧
  (∀ i j, (F * A) i j ≤ (A * F) i j) ∧
  (∀ i j, (T * A) i j ≤ (B * F) i j) ∧
  (∀ i j, (F * B) i j ≤ (C * F) i j) ∧
  (∀ i j, (T * B) i j ≤ (A * T) i j) ∧
  (∀ i j, (F * C) i j ≤ (B * T) i j) ∧
  (∀ i j, (T * C) i j ≤ (C * T) i j) ∧
  (∀ i, (T *ᵥ a) i ≤ (A *ᵥ a) i) ∧
  (∀ i, ((F ^ 2) *ᵥ a) i ≤ (B *ᵥ a) i) ∧
  (∀ i, ((T * F) *ᵥ a) i ≤ (C *ᵥ a) i) ∧
  (∀ i, 0 ≤ (r ᵥ* F - r) i) ∧
  (∀ i, 0 ≤ (r ᵥ* T - r ᵥ* C) i)

/-- The scalar theorem: a nonnegative accumulator `Y` driven by one
positive scalar `Z` with both weak Collatz comparisons has constant
output `H = Y + c Z`. -/
def scalarDriven : Prop :=
  ∀ (f t k0 k1 c y1 z1 : ℝ) (Y Z : ℕ → ℝ),
    0 < f → 0 < t → 0 ≤ k0 → 0 ≤ k1 → 0 ≤ c → 0 < z1 →
    Y 1 = y1 → Z 1 = z1 →
    (∀ n, 1 ≤ n → Y (2 * n) = Y n + k0 * Z n) →
    (∀ n, 1 ≤ n → Y (2 * n + 1) = Y n + k1 * Z n) →
    (∀ n, 1 ≤ n → Z (2 * n) = f * Z n) →
    (∀ n, 1 ≤ n → Z (2 * n + 1) = t * Z n) →
    (∀ n, 1 ≤ n → Y n + c * Z n ≤ Y (2 * n) + c * Z (2 * n)) →
    (∀ n, 1 ≤ n →
      Y (3 * n + 2) + c * Z (3 * n + 2) ≤ Y (2 * n + 1) + c * Z (2 * n + 1)) →
    ∀ m n, 1 ≤ m → 1 ≤ n → Y m + c * Z m = Y n + c * Z n

/-- The matrix consequence: a certificate with `F = ((P,u),(0,f))`,
`T = ((Q,v),(0,t))`, `u, v ≥ 0`, output `r = (ell, c)` and
`ell P = ell Q = ell` has no nonzero dynamic row. -/
def matrixProjection : Prop :=
  ∀ (d : ℕ) (P Q : Matrix (Fin d) (Fin d) ℝ) (u v ell : Fin d → ℝ) (f t c : ℝ)
    (A B C : Matrix (Fin d ⊕ Unit) (Fin d ⊕ Unit) ℝ) (a : Fin d ⊕ Unit → ℝ),
    IsNonneg (triBlock P u f) → IsNonneg (triBlock Q v t) →
    IsNonneg A → IsNonneg B → IsNonneg C →
    HasPosRowSums (triBlock P u f) → HasPosRowSums (triBlock Q v t) →
    (∀ i, 0 ≤ u i) → (∀ i, 0 ≤ v i) →
    ell ᵥ* P = ell → ell ᵥ* Q = ell →
    IsCertificate (triBlock P u f) (triBlock Q v t) A B C a (outRow ell c) →
    outRow ell c ᵥ* triBlock P u f - outRow ell c = 0 ∧
      outRow ell c ᵥ* triBlock Q v t - outRow ell c ᵥ* C = 0

/-- The permutation family: for a cyclic permutation `σ` and any
permutation `τ`, the same conclusion holds without assuming
`ell P = ell Q = ell`. -/
def permProjection : Prop :=
  ∀ (d : ℕ) (σ τ : Equiv.Perm (Fin d)), (∀ i j, ∃ k : ℕ, (σ ^ k) i = j) →
    ∀ (u v ell : Fin d → ℝ) (f t c : ℝ)
      (A B C : Matrix (Fin d ⊕ Unit) (Fin d ⊕ Unit) ℝ) (a : Fin d ⊕ Unit → ℝ),
    IsNonneg (triBlock (permMat σ) u f) → IsNonneg (triBlock (permMat τ) v t) →
    IsNonneg A → IsNonneg B → IsNonneg C →
    HasPosRowSums (triBlock (permMat σ) u f) → HasPosRowSums (triBlock (permMat τ) v t) →
    (∀ i, 0 ≤ u i) → (∀ i, 0 ≤ v i) →
    IsCertificate (triBlock (permMat σ) u f) (triBlock (permMat τ) v t) A B C a
      (outRow ell c) →
    outRow ell c ᵥ* triBlock (permMat σ) u f - outRow ell c = 0 ∧
      outRow ell c ᵥ* triBlock (permMat τ) v t - outRow ell c ᵥ* C = 0

/-- The full claim: the scalar theorem, its matrix consequence, and the
cyclic-permutation family. -/
def statement : Prop :=
  scalarDriven ∧ matrixProjection ∧ permProjection

end Collatz.L5370
