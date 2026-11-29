/-
Collatz/G1Tower/L3165_WeightedConvexClock/Statement.lean -- the
statement of claim L3165 (weighted convex clock).

Wiki claim: wiki/theory/g1_tower/L3165_weighted_convex_clock.
Statement field: For any infinite positive-depth, positive-gap reset tape, let S,T,E be its
original-bank coordinates, L_j(X)=3^S_j X+E_j, and rho its compatible
dyadic bank. For n>=2 and any strictly convex integer clock W on 0..2n-2,
F_W=det(2^(W_(i+j)-T_(i+j)) L_(i+j)) satisfies
v2(F_W(rho))=nW_(n-1). Its ell-th Hasse coefficient at rho has valuation
at least nW_(n-1)-ell*T_(2n-2). If Z=W-T is also strictly convex,
F_W has degree n and coefficient valuation nZ_(n-1), so its fully
primitive integer normalization has exact value precision nT_(n-1).
Both convexities can always be arranged on a finite prefix. These facts
do not assert small primitive height or nonvanishing of lattice combinations.

Rendering notes:

* The tape is `d g : ℕ → ℕ` with `0 < d j` and `0 < g j` for every `j`;
  `S`, `T`, `E` and `rho` are those of claim L3162 (`Collatz.L3162.S`,
  `T`, `E`, `rho`, whose depth and gap are `d` and `g`): `S_(j+1) = S_j + d_j`,
  `T_(j+1) = T_j + g_j + d_(j+1)`, `E_(j+1) = 3^d_j E_j + (2^g_j - 1) 2^T_j`,
  and `rho = -∑_(j≥0) (2^g_j - 1) 2^T_j / 3^S_(j+1)` in `ℚ_[2]`, the
  compatible dyadic bank (`v2(3^S_j rho + E_j) = T_j`).
* "Strictly convex integer clock `W` on `0..m`" is `StrictConvexClock W m`
  for `W : ℕ → ℤ`: `W_(l+1) - W_l < W_(l+2) - W_(l+1)` whenever
  `l + 2 ≤ m`; only the values `W_0, …, W_m` are used. The clock of the
  claim has `m = 2n - 2`, and `Z = W - T` is `fun j => W j - T j` in `ℤ`.
  `W` may take negative values.
* `L_j` is `chainL`, a polynomial over `ℚ`, and `F_W` is `clockDet`, the
  determinant over `ℚ[X]` of the `n × n` matrix `clockMatrix` with entries
  `2^(W_(i+j) - T_(i+j)) L_(i+j)` (indices read as natural numbers `i + j`,
  the power of `2` an integer power in `ℚ`).
* Valuations are `Padic.valuation` of `ℚ_[2]`, which is `0` at `0`, so
  nonvanishing is stated separately for `F_W(rho)` (`aeval rho`, into
  `ℚ_[2]`) and a lower bound on a valuation that may be vacuous because the
  quantity is `0` reads `q = 0 ∨ bound ≤ q.valuation` (the valuation of `0`
  being `+∞`).
* The `ell`-th Hasse coefficient of `F_W` at `rho` is `hasseCoeff`: the
  coefficient of `Y^ell` in `F_W(rho + Y)`, that is the `ell`-th coefficient
  of `Polynomial.taylor rho` of the image of `F_W` in `ℚ_[2][X]`. It is
  asserted for every natural `ell`.
* "`F_W` has degree `n` and coefficient valuation `n Z_(n-1)`" is
  `natDegree = n`, the leading coefficient (the `X^n` coefficient) has
  valuation exactly `n Z_(n-1)` (it is nonzero), and every coefficient is `0`
  or has valuation at least `n Z_(n-1)`, so `n Z_(n-1)` is the least
  coefficient valuation.
* "Fully primitive integer normalization" is `IsPrimitiveNormalization`:
  `P ∈ ℤ[X]` is primitive (the coefficient gcd is a unit) and `F_W` is a
  nonzero rational multiple of `P`, which determines `P` up to sign. The
  statement asserts that one exists and that for every such `P`, `P(rho) ≠ 0`
  and `v2(P(rho)) = n T_(n-1)` (`aeval rho`, into `ℚ_[2]`, with `T` a
  natural number cast to `ℤ`).
* "Both convexities can always be arranged on a finite prefix" is the last
  conjunct: for every `m` there is a clock `W` with `W` and `W - T` strictly
  convex on `0..m`.
* The final sentence of the field disclaims claims (a small primitive height,
  nonvanishing of lattice combinations); it asserts nothing and has no
  rendering.
-/
import Mathlib
import Collatz.G1Tower.L3162_ConvexTailNormalization.Statement

namespace Collatz.L3165

open Polynomial

/-- `W` is a strictly convex integer clock on `0..m`. -/
def StrictConvexClock (W : ℕ → ℤ) (m : ℕ) : Prop :=
  ∀ l, l + 2 ≤ m → W (l + 1) - W l < W (l + 2) - W (l + 1)

/-- `L_j(X) = 3^S_j X + E_j`. -/
noncomputable def chainL (d g : ℕ → ℕ) (j : ℕ) : ℚ[X] :=
  C ((3 : ℚ) ^ Collatz.L3162.S d j) * X + C ((Collatz.L3162.E d g j : ℤ) : ℚ)

/-- The matrix `(2^(W_(i+j) - T_(i+j)) L_(i+j))_(i,j<n)`. -/
noncomputable def clockMatrix (d g : ℕ → ℕ) (W : ℕ → ℤ) (n : ℕ) : Matrix (Fin n) (Fin n) ℚ[X] :=
  Matrix.of fun i j : Fin n =>
    C ((2 : ℚ) ^ (W ((i : ℕ) + (j : ℕ)) - (Collatz.L3162.T d g ((i : ℕ) + (j : ℕ)) : ℤ))) *
      chainL d g ((i : ℕ) + (j : ℕ))

/-- `F_W = det (2^(W_(i+j) - T_(i+j)) L_(i+j))_(i,j<n)`. -/
noncomputable def clockDet (d g : ℕ → ℕ) (W : ℕ → ℤ) (n : ℕ) : ℚ[X] :=
  (clockMatrix d g W n).det

/-- The `ell`-th Hasse coefficient of `F` at `x`: the coefficient of `Y^ell` in `F(x + Y)`. -/
noncomputable def hasseCoeff (F : ℚ[X]) (x : ℚ_[2]) (ell : ℕ) : ℚ_[2] :=
  (taylor x (F.map (algebraMap ℚ ℚ_[2]))).coeff ell

/-- `P ∈ ℤ[X]` is a primitive integer normalization of `F`. -/
def IsPrimitiveNormalization (F : ℚ[X]) (P : ℤ[X]) : Prop :=
  P.IsPrimitive ∧ ∃ c : ℚ, c ≠ 0 ∧ F = C c * P.map (Int.castRingHom ℚ)

/-- The full claim. -/
def statement : Prop :=
  ∀ d g : ℕ → ℕ, (∀ j, 0 < d j) → (∀ j, 0 < g j) →
    (∀ n : ℕ, 2 ≤ n → ∀ W : ℕ → ℤ, StrictConvexClock W (2 * n - 2) →
      aeval (Collatz.L3162.rho d g) (clockDet d g W n) ≠ 0 ∧
      (aeval (Collatz.L3162.rho d g) (clockDet d g W n)).valuation = (n : ℤ) * W (n - 1) ∧
      (∀ ell : ℕ,
        hasseCoeff (clockDet d g W n) (Collatz.L3162.rho d g) ell = 0 ∨
          (n : ℤ) * W (n - 1) - (ell : ℤ) * Collatz.L3162.T d g (2 * n - 2) ≤
            (hasseCoeff (clockDet d g W n) (Collatz.L3162.rho d g) ell).valuation) ∧
      (StrictConvexClock (fun j => W j - (Collatz.L3162.T d g j : ℤ)) (2 * n - 2) →
        (clockDet d g W n).natDegree = n ∧
        (clockDet d g W n).coeff n ≠ 0 ∧
        (((clockDet d g W n).coeff n : ℚ) : ℚ_[2]).valuation =
          (n : ℤ) * (W (n - 1) - Collatz.L3162.T d g (n - 1)) ∧
        (∀ k : ℕ, (((clockDet d g W n).coeff k : ℚ) : ℚ_[2]) = 0 ∨
          (n : ℤ) * (W (n - 1) - Collatz.L3162.T d g (n - 1)) ≤
            (((clockDet d g W n).coeff k : ℚ) : ℚ_[2]).valuation) ∧
        (∃ P : ℤ[X], IsPrimitiveNormalization (clockDet d g W n) P) ∧
        ∀ P : ℤ[X], IsPrimitiveNormalization (clockDet d g W n) P →
          aeval (Collatz.L3162.rho d g) P ≠ 0 ∧
          (aeval (Collatz.L3162.rho d g) P).valuation =
            (n : ℤ) * Collatz.L3162.T d g (n - 1))) ∧
    (∀ m : ℕ, ∃ W : ℕ → ℤ, StrictConvexClock W m ∧
      StrictConvexClock (fun j => W j - (Collatz.L3162.T d g j : ℤ)) m)

end Collatz.L3165
