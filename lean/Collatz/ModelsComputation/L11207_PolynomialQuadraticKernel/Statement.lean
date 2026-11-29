/-
Collatz/ModelsComputation/L11207_PolynomialQuadraticKernel/Statement.lean -- the
statement of claim L11207 (polynomial kernels for the complete quadratic source).

Wiki claim: wiki/theory/models_computation/L11207_polynomial_quadratic_kernel.
Statement field: Use L11178's binary quadratic source and write h_k=z0^k*w_k,
q0=1024/6561, z0=2^38/3^27. For n>=1, d>=n+1, J>=0, set
K_(t,j)(Q)=Q^(tj)w_(J+t+j), 0<=t<n, 0<=j<=d, k=d+1-n,
C(j)=j(j-1)/2 and A_n=n(n-1)(n-2)/6. If delta_i are the
row degrees of a reduced Q[Q]-basis of ker K, then
sum delta_i<=d*C(n)-2*A_n, and the dimension of its degree-D
part is sum_i max(D-delta_i+1,0)>=k(D+1)-d*C(n)+2*A_n.
At d=ceil(3n/2), J=floor(9n/4), D=ceil(21n^2/25),
N=(d+1)(D+1), B=2^[7(J+n+d)+34], there is a nonzero
P in Z[Q]^(d+1) of degree at most D, K*P=0,
with coefficient supremum at most (3*N*B)^377 and P(q0)!=0.
For any such integral polynomial relation of degree at most D and
coefficient supremum H, lambda_j=2^(38d)*6561^D*z0^(-j)*P_j(q0)
is an integral vector in L11178's Gamma and satisfies
max_j|q0^(-C(j)-Jj)*lambda_j|
<=H*6561^D*3^(27d)*q0^(-C(d)-Jd)/(1-q0).
No useful binary coordinate or nonzero source value is asserted.

Rendering notes:

* The source is L11178's: a binary tape is `ε : ℕ → Bool`, `hk ε k` is
  `h_k`, `z0` is `z0`, `triC` is `C(k) = k(k-1)/2`, `qR` is
  `q = 2^10/3^8 = 1024/6561`, `kerGamma ε J n d` is `Gamma`. The weights are
  `w_k = h_k / z0^k` (`wk`, ℚ valued, nonzero for every tape); `q0` is the
  rational `1024/6561` (it equals `qR`). `A_n = n(n-1)(n-2)/6` is `AA n`
  (ℕ division, exact), `k = d+1-n` is the natural subtraction (exact since
  `d >= n+1`). The variable `Q` of the polynomial ring is the indeterminate
  `X` of `ℚ[X]`.
* `K` is `Kmat ε J n d : Matrix (Fin n) (Fin (d+1)) ℚ[X]`, entries
  `X^(t*j) * C (w_(J+t+j))`. "Row degree" `delta_i` of a vector of
  polynomials is `vdeg`, the largest `natDegree` of an entry. "A reduced
  `Q[Q]`-basis of `ker K`" is `IsReducedBasis K b` for a family
  `b : Fin r → Fin (d+1) → ℚ[X]`: its members lie in the kernel, are
  `ℚ[X]`-linearly independent, span the kernel, and their leading coefficient
  rows (`leadRow`, the coefficients of the entries at degree `vdeg`) are
  `ℚ`-linearly independent. The number `r` of rows is arbitrary (the proof
  shows `r = k`).
* "The degree-`D` part" of the kernel is the `ℚ`-subspace `kerSpace K D` of
  kernel vectors all of whose entries have degree at most `D`; its dimension is
  `Module.finrank ℚ`. The sums and the inequalities are stated in ℤ
  (`max (D - delta_i + 1) 0` with integer subtraction). The first part
  quantifies over the tape, `n >= 1`, `d >= n+1`, `J` and every reduced basis.
* The specialization is `dOf n = ceil(3n/2)`, `JOf n = floor(9n/4)`,
  `DOf n = ceil(21n^2/25)` (ceilings and floors of ℚ values), `N = (d+1)(D+1)`
  is `Nunk`, `B` is `Bcoef`, and `(3*N*B)^377` is `Hbound`. The existence part
  is stated for every tape and every `n >= 1`. `P` is a family
  `Fin (d+1) → ℤ[X]` (the card's `Z[Q]^(d+1)`), "nonzero" is `P ≠ 0`,
  "degree at most `D`" is `natDegree`, "`K*P = 0`" is the matrix-vector
  product of `K` with the image of `P` in `ℚ[X]^(d+1)`, "coefficient supremum
  at most" is the bound on every coefficient of every `P_j`, and
  "`P(q0) != 0`" is that some coordinate has nonzero value at `q0`.
* The last part is stated for every tape, `n >= 1`, `d >= n+1`, `J`, `D` and
  every integral relation `P` of degree at most `D` with `K*P = 0` and every
  coefficient bounded in absolute value by the natural number `H`; this
  includes (and is stronger than) the specialization of the previous part.
  `lambda` is an integer vector `l` whose entries equal
  `2^(38d) 6561^D z0^(-j) P_j(q0)` in ℚ, it lies in `kerGamma ε J n d`, and
  the weighted bound is stated for every `j`
  (`max_j` is `∀ j`) with `q0^(-C(j)-Jj)` as `(q0 ^ (C(j) + J j))⁻¹`.
-/
import Mathlib
import Collatz.ModelsComputation.L11178_QuadraticSourceOddConductor.Statement

namespace Collatz.L11207

open Polynomial Collatz.L11178

/-- `A_n = n(n-1)(n-2)/6`. -/
def AA (n : ℕ) : ℕ := n * (n - 1) * (n - 2) / 6

/-- `q0 = 1024/6561`. -/
def q0 : ℚ := 1024 / 6561

/-- The weight `w_k = h_k / z0^k`. -/
def wk (ε : ℕ → Bool) (k : ℕ) : ℚ := hk ε k / z0 ^ k

/-- The matrix `K_(t,j) = Q^(tj) w_(J+t+j)`, `0 <= t < n`, `0 <= j <= d`, over
`ℚ[X]` (`X` is the card's `Q`). -/
noncomputable def Kmat (ε : ℕ → Bool) (J n d : ℕ) : Matrix (Fin n) (Fin (d + 1)) ℚ[X] :=
  fun t j => X ^ ((t : ℕ) * (j : ℕ)) * C (wk ε (J + (t : ℕ) + (j : ℕ)))

/-- The row degree of a polynomial vector: the largest degree of an entry. -/
def vdeg {m : ℕ} (v : Fin m → ℚ[X]) : ℕ := Finset.univ.sup fun j => (v j).natDegree

/-- The leading coefficient row of a polynomial vector. -/
def leadRow {m : ℕ} (v : Fin m → ℚ[X]) : Fin m → ℚ := fun j => (v j).coeff (vdeg v)

/-- `b` is a reduced `ℚ[X]`-basis of the kernel of `K`: a basis of `ker K` whose
leading coefficient rows are linearly independent over `ℚ`. -/
def IsReducedBasis {n m r : ℕ} (K : Matrix (Fin n) (Fin m) ℚ[X])
    (b : Fin r → Fin m → ℚ[X]) : Prop :=
  (∀ i, Matrix.mulVec K (b i) = 0) ∧ LinearIndependent ℚ[X] b ∧
    (∀ y : Fin m → ℚ[X], Matrix.mulVec K y = 0 →
      ∃ f : Fin r → ℚ[X], y = ∑ i, f i • b i) ∧
    LinearIndependent ℚ (fun i => leadRow (b i))

/-- The degree-`D` part of the kernel: kernel vectors whose entries have degree at
most `D`, a `ℚ`-subspace. -/
noncomputable def kerSpace {n m : ℕ} (K : Matrix (Fin n) (Fin m) ℚ[X]) (D : ℕ) :
    Submodule ℚ (Fin m → ℚ[X]) :=
  (LinearMap.ker (Matrix.mulVecLin K)).restrictScalars ℚ ⊓
    ⨅ k, Submodule.comap (LinearMap.proj (R := ℚ) k) (Polynomial.degreeLE ℚ (D : WithBot ℕ))

/-- `d = ceil(3n/2)`. -/
noncomputable def dOf (n : ℕ) : ℕ := ⌈(3 * (n : ℚ) / 2)⌉₊

/-- `J = floor(9n/4)`. -/
noncomputable def JOf (n : ℕ) : ℕ := ⌊(9 * (n : ℚ) / 4)⌋₊

/-- `D = ceil(21 n^2 / 25)`. -/
noncomputable def DOf (n : ℕ) : ℕ := ⌈(21 * (n : ℚ) ^ 2 / 25)⌉₊

/-- `N = (d+1)(D+1)`. -/
def Nunk (d D : ℕ) : ℕ := (d + 1) * (D + 1)

/-- `B = 2^[7(J+n+d)+34]`. -/
def Bcoef (J n d : ℕ) : ℕ := 2 ^ (7 * (J + n + d) + 34)

/-- `(3*N*B)^377`. -/
def Hbound (J n d D : ℕ) : ℕ := (3 * Nunk d D * Bcoef J n d) ^ 377

/-- The statement of claim L11207. -/
def statement : Prop :=
  (∀ (ε : ℕ → Bool) (n : ℕ), 1 ≤ n → ∀ d : ℕ, n + 1 ≤ d → ∀ (J r : ℕ)
      (b : Fin r → Fin (d + 1) → ℚ[X]), IsReducedBasis (Kmat ε J n d) b →
    (((∑ i, vdeg (b i) : ℕ) : ℤ) ≤ (d : ℤ) * triC n - 2 * AA n) ∧
    ∀ D : ℕ,
      ((Module.finrank ℚ (kerSpace (Kmat ε J n d) D) : ℕ) : ℤ) =
          ∑ i, max ((D : ℤ) - vdeg (b i) + 1) 0 ∧
      ((d + 1 - n : ℕ) : ℤ) * (D + 1) - (d : ℤ) * triC n + 2 * AA n ≤
          ((Module.finrank ℚ (kerSpace (Kmat ε J n d) D) : ℕ) : ℤ)) ∧
  (∀ (ε : ℕ → Bool) (n : ℕ), 1 ≤ n →
    ∃ P : Fin (dOf n + 1) → ℤ[X], P ≠ 0 ∧
      (∀ j, (P j).natDegree ≤ DOf n) ∧
      Matrix.mulVec (Kmat ε (JOf n) n (dOf n))
        (fun j => (P j).map (Int.castRingHom ℚ)) = 0 ∧
      (∀ j i, |(P j).coeff i| ≤ (Hbound (JOf n) n (dOf n) (DOf n) : ℤ)) ∧
      ∃ j, ((P j).map (Int.castRingHom ℚ)).eval q0 ≠ 0) ∧
  (∀ (ε : ℕ → Bool) (n : ℕ), 1 ≤ n → ∀ d : ℕ, n + 1 ≤ d → ∀ (J D : ℕ)
      (P : Fin (d + 1) → ℤ[X]) (H : ℕ),
    (∀ j, (P j).natDegree ≤ D) →
    Matrix.mulVec (Kmat ε J n d) (fun j => (P j).map (Int.castRingHom ℚ)) = 0 →
    (∀ j i, |(P j).coeff i| ≤ (H : ℤ)) →
    ∃ l : Fin (d + 1) → ℤ,
      (∀ j, (l j : ℚ) = 2 ^ (38 * d) * 6561 ^ D * (z0 ^ (j : ℕ))⁻¹ *
        ((P j).map (Int.castRingHom ℚ)).eval q0) ∧
      l ∈ kerGamma ε J n d ∧
      ∀ j : Fin (d + 1), |(q0 ^ (triC j + J * (j : ℕ)))⁻¹ * (l j : ℚ)| ≤
        H * 6561 ^ D * 3 ^ (27 * d) * (q0 ^ (triC d + J * d))⁻¹ / (1 - q0))

end Collatz.L11207
