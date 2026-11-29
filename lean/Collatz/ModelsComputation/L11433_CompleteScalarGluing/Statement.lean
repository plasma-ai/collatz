/-
Collatz/ModelsComputation/L11433_CompleteScalarGluing/Statement.lean -- the
statement of claim L11433 (gluing complete integral scalar lifts).

Wiki claim: wiki/theory/models_computation/burst_compression/L11433_complete_scalar_gluing.
Statement field: Let A(Y) be an integral n by m polynomial matrix, m>n,
and q=8/s with s=9 or 25. For each selected n-column pivot, suppose a
common polynomial factor of its determinant and all one-column
replacement minors has integral quotients of degree at most L_i and does
not vanish at q. Write d_i=s^L_i det(A_Bi)(q)/f_i(q), and assume these
integers are not all zero. If g=gcd_i(d_i)>0 and L=max_i L_i, then
g(ker A(q) intersect Z^m) is contained in {s^L R(q): R in Z[Y]^m, AR=0,
deg R<=L}. In particular g=1 gives equality with the integral kernel, and
odd g preserves every specified odd coordinate.

Rendering notes:

* `A` is `Matrix (Fin n) (Fin m) ℤ[X]` with `n < m`; `q = 8/s` is the
  rational `(8 : ℚ) / s` with `s : ℕ`, `s = 9 ∨ s = 25`.
* The selected pivots are a finite family indexed by a `Fintype`
  `ι : Type`; the pivot `B i` is an order embedding `Fin n ↪o Fin m`
  (an n-column subset in increasing order), and `A_Bi` is
  `A.submatrix id (B i)`. `f i`, `L i` are the common factor and the
  degree bound.
* "A common polynomial factor of its determinant and all one-column
  replacement minors has integral quotients of degree at most `L_i`" is
  `quotients`: the determinant, and for every position `j : Fin n` and
  column `k : Fin m` the determinant of `A_Bi` with column `j` replaced
  by column `k` of `A`, equal `f i * P` with `P : ℤ[X]` of `natDegree`
  at most `L i`. "Does not vanish at q" is `aeval q (f i) ≠ 0`.
* `d i` is the rational `s ^ L i * det(A_Bi)(q) / f_i(q)` required to
  equal the integer `d i : ℤ`: that these quotients are integers is a
  consequence of the degree bound, not an added hypothesis. "Not all
  zero" is `∃ i, d i ≠ 0`; `g` is `Finset.univ.gcd d` (the nonnegative
  gcd) with `0 < g`, and `L` is `Finset.univ.sup L`.
* `ker A(q) ∩ ℤ^m` is `kerInt`: the integer vectors `r` with the
  evaluated matrix `A(q)` killing `r` over ℚ, viewed in `ℚ^m`;
  `{s^L R(q)}` is `lifts`, with `R : Fin m → ℤ[X]`, `A *ᵥ R = 0` over
  `ℤ[X]` and `natDegree (R k) ≤ L`; "contained" for `g(...)` is the
  pointwise statement that `g • r` (cast to ℚ) is in `lifts`.
* "g = 1 gives equality with the integral kernel" is set equality
  `lifts = kerInt`.
* "Odd g preserves every specified odd coordinate": for odd `g`, every
  kernel vector `r` has a lift `R` (with `s^L R(q) = g r`, whose
  coordinates are the integers `w k`) such that `w k` is odd exactly when
  `r k` is odd, for every coordinate `k`.
-/
import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.Algebra.Polynomial.AlgebraMap

namespace Collatz.L11433

open Polynomial Matrix

/-- The integral kernel `ker A(q) ∩ ℤ^m` of the matrix `A` evaluated at
`q = 8 / s`, as a set of vectors in `ℚ^m`. -/
def kerInt {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℤ[X]) (s : ℕ) : Set (Fin m → ℚ) :=
  {v | ∃ r : Fin m → ℤ,
    (A.map (aeval ((8 : ℚ) / s))) *ᵥ (fun k => (r k : ℚ)) = 0 ∧ v = fun k => (r k : ℚ)}

/-- The set `{s^L R(q) : R ∈ ℤ[Y]^m, A R = 0, deg R ≤ L}` of evaluated
degree-`L` integral polynomial kernel vectors, in `ℚ^m`. -/
def lifts {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℤ[X]) (s L : ℕ) : Set (Fin m → ℚ) :=
  {v | ∃ R : Fin m → ℤ[X], A *ᵥ R = 0 ∧ (∀ k, (R k).natDegree ≤ L) ∧
    v = fun k => (s : ℚ) ^ L * aeval ((8 : ℚ) / s) (R k)}

/-- The quotient hypothesis at a pivot `B` with factor `f` and degree
bound `Li`: `f` divides the determinant of `A_B` and every one-column
replacement minor, with polynomial quotients of degree at most `Li`. -/
def quotients {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℤ[X]) (B : Fin n ↪o Fin m)
    (f : ℤ[X]) (Li : ℕ) : Prop :=
  (∃ P : ℤ[X], (A.submatrix id B).det = f * P ∧ P.natDegree ≤ Li) ∧
  ∀ (j : Fin n) (k : Fin m), ∃ P : ℤ[X],
    ((A.submatrix id B).updateCol j (fun a => A a k)).det = f * P ∧ P.natDegree ≤ Li

/-- The statement of claim L11433. -/
def statement : Prop :=
  ∀ (n m : ℕ) (A : Matrix (Fin n) (Fin m) ℤ[X]) (s : ℕ), n < m → (s = 9 ∨ s = 25) →
  ∀ (ι : Type) [Fintype ι] (B : ι → (Fin n ↪o Fin m)) (f : ι → ℤ[X]) (Ls : ι → ℕ),
    (∀ i, aeval ((8 : ℚ) / s) (f i) ≠ 0) → (∀ i, quotients A (B i) (f i) (Ls i)) →
  ∀ d : ι → ℤ,
    (∀ i, (d i : ℚ) = (s : ℚ) ^ Ls i * aeval ((8 : ℚ) / s) (A.submatrix id (B i)).det
      / aeval ((8 : ℚ) / s) (f i)) → (∃ i, d i ≠ 0) →
  ∀ g : ℤ, ∀ L : ℕ, g = Finset.univ.gcd d → 0 < g → L = Finset.univ.sup Ls →
    (∀ v ∈ kerInt A s, (g : ℚ) • v ∈ lifts A s L) ∧
    (g = 1 → lifts A s L = kerInt A s) ∧
    (Odd g → ∀ r : Fin m → ℤ,
      (A.map (aeval ((8 : ℚ) / s))) *ᵥ (fun k => (r k : ℚ)) = 0 →
      ∃ (R : Fin m → ℤ[X]) (w : Fin m → ℤ), A *ᵥ R = 0 ∧ (∀ k, (R k).natDegree ≤ L) ∧
        (∀ k, (s : ℚ) ^ L * aeval ((8 : ℚ) / s) (R k) = (w k : ℚ)) ∧
        (∀ k, (w k : ℚ) = (g : ℚ) * (r k : ℚ)) ∧ ∀ k, (Odd (w k) ↔ Odd (r k)))

end Collatz.L11433
