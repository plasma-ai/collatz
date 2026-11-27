/-
Collatz/SpinePotential/L11425_NormalWidthOriginalKernel/Statement.lean --
the statement of claim L11425 (normal widths for the original
changing-core kernel).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel.
Statement field: Use X_n,O_n,b_n of L11424. For h>=1,K>=1 define
A_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h,j<=K.
Every nonzero integer c with Ac=0 has 16^h dividing S_0=sum c_j X_j and
|S_0|<(K+1)||c||_infinity(m+1)(81/16)^K, with endpoint X_(h+K).
If sigma(m)=infinity, every h admits some finite K and c with S_0!=0.
Moreover there are unbounded h with det(Y_(i+j))_(0<=i,j<=h)!=0;
at each such h, K=h gives rank A=h and a unique primitive kernel
generator up to sign whose source value is nonzero. If v_j are the
signed maximal minors of the primitive-row A and D=gcd(v_j), its
minimum nonzero integer relation height is M_h=max|v_j|/D.
The square augmented raw matrix C with first row (X_0,...,X_h)
satisfies det C=16^h 3^(sum_(k=0)^(2h)O_k)det(Y_(i+j)).

Rendering notes:

* `X_n, O_n, b_n, Y_n, sigma` are the definitions of claim L11424
  (`blockX`, `blockO`, `blockB`, `seriesY`, `sigma`), for a fixed positive
  integer `m` (`0 < m`, universally quantified); `m` is the `m` of
  "(m+1)" in the bound.
* `A_(i,j)` is `bigA m h K`, an integer matrix with rows `i : Fin h` and
  columns `j : Fin (K+1)`, entry `b_(i+j) * 3^e` with the exponent
  `e = O_(i+K+1)+O_j-O_(i+j+1)` computed with natural subtraction (it is
  a true difference since `O` is nondecreasing and `j ≤ K`). A vector
  `c = (c_0,...,c_K)` is `c : Fin (K+1) → ℤ`; `Ac = 0` is
  `(bigA m h K).mulVec c = 0`, and "nonzero" is `c ≠ 0`.
* `S_0 = sum_j c_j X_j` is `sourceValue m c` (an integer). `||c||_infinity`
  is `supNorm c`, the largest `|c_j|` as a natural number. The strict
  bound is read in ℚ.
* The first three parts (the divisibility, the bound, and the transport
  identity) and the determinant identity for `C` are stated for every
  positive `m`; the clauses beginning "If sigma(m)=infinity" (the
  finite existence, the unbounded nonvanishing indices, and the
  primitive-kernel and height clauses at those indices) are stated under
  the hypothesis `sigma m = ⊤`. The sentence "Moreover there are
  unbounded h ..." and everything after it up to the `C` identity are
  read as belonging to the survivor hypothesis; the `C` identity, which
  holds for every `m`, is stated without it.
* "with endpoint X_(h+K)" is read as the transport identity that ends at
  the state `X_(h+K)`: with `S_i = sum_j c_j 3^(O_i+O_j-O_(i+j)) X_(i+j)`
  (`transportState m c i`, in ℚ, using states up to `X_(h+K)`), the
  conclusion `16^h S_h = 3^(O_h) S_0` is part of the conclusion of
  the first clause (`16 ^ h * transportState m c h = 3 ^ O_h * S_0`).
* "every h admits some finite K and c with S_0!=0" is: for every `h ≥ 1`
  there are `K ≥ 1` and an integer vector `c` with `Ac = 0` (all `h` rows
  of `A` at width `K`) and `S_0 ≠ 0`.
* "unbounded h with det(Y_(i+j))!=0" is `∀ N, ∃ h, N ≤ h ∧ det ≠ 0`, the
  determinant of the `(h+1)×(h+1)` rational matrix `hankel m (h+1)` with
  entries `Y_(i+j)`. "At each such h" is read for every `h ≥ 1` with the
  determinant nonzero, which is the stronger reading.
* "K=h gives rank A=h" is `Matrix.rank` of the rational cast of
  `bigA m h h` equal to `h`. "A unique primitive kernel generator up to
  sign whose source value is nonzero" is a vector `c` with `gcd c_j = 1`,
  `Ac = 0`, every integer kernel vector an integer multiple of `c`
  (generator), source value nonzero, and every primitive kernel vector
  equal to `c` or `-c` (uniqueness up to sign).
* The primitive-row matrix is `primRows m h` (width `K = h`): each row of
  `bigA m h h` divided by the gcd of its entries. `v_j` is
  `(-1)^j` times the determinant of `primRows m h` with column `j`
  removed (`minor m h j`), `D = gcd v_j` and
  `M_h = max |v_j| / D` is `minHeight m h` (natural-number division,
  exact since `D` divides every `v_j`). "Minimum nonzero integer
  relation height" is: `minHeight m h` is the least `||c||_infinity`
  among nonzero integer `c` with `Ac = 0` (`IsLeast`).
* `C` is `augmented m h`: the `(h+1)×(h+1)` integer matrix whose first
  row is `(X_0,...,X_h)` followed by the `h` rows of the raw matrix
  `bigA m h h`; its determinant is read in ℚ. The sum over
  `k = 0..2h` is `∑ k ∈ range (2*h+1), O_k`.
-/
import Mathlib
import Collatz.Core
import Collatz.SpinePotential.L11424_NonrationalNormalizedSurvivor.Statement

namespace Collatz.L11425

open Collatz.L11424

/-- `A_(i,j) = b_(i+j) 3^(O_(i+K+1)+O_j-O_(i+j+1))`, rows `i < h`,
columns `j ≤ K`. -/
def bigA (m h K : ℕ) : Matrix (Fin h) (Fin (K + 1)) ℤ :=
  Matrix.of fun i j =>
    blockB m (i + j) * 3 ^ (blockO m (i + K + 1) + blockO m j - blockO m (i + j + 1))

/-- The source value `S_0 = ∑ c_j X_j`. -/
def sourceValue (m : ℕ) {K : ℕ} (c : Fin (K + 1) → ℤ) : ℤ :=
  ∑ j, c j * (blockX m j : ℤ)

/-- `||c||_∞`: the largest `|c_j|`. -/
def supNorm {n : ℕ} (c : Fin n → ℤ) : ℕ :=
  Finset.univ.sup fun j => (c j).natAbs

/-- The transport state `S_i = ∑_j c_j 3^(O_i+O_j-O_(i+j)) X_(i+j)`. -/
def transportState (m : ℕ) {K : ℕ} (c : Fin (K + 1) → ℤ) (i : ℕ) : ℚ :=
  ∑ j : Fin (K + 1), (c j : ℚ) * (3 ^ blockO m i * 3 ^ blockO m j / 3 ^ blockO m (i + j)) *
    (blockX m (i + j) : ℚ)

/-- The Hankel matrix `(Y_(i+j))_(i,j<n)`. -/
def hankel (m n : ℕ) : Matrix (Fin n) (Fin n) ℚ :=
  Matrix.of fun i j => seriesY m (i + j)

/-- The square augmented raw matrix `C`: first row `(X_0,...,X_h)`, then the
rows of `A` at width `K = h`. -/
def augmented (m h : ℕ) : Matrix (Fin (h + 1)) (Fin (h + 1)) ℤ :=
  Matrix.vecCons (fun j => (blockX m j : ℤ)) (bigA m h h)

/-- The primitive-row matrix: each row of `A` (width `K = h`) divided by the
gcd of its entries. -/
def primRows (m h : ℕ) : Matrix (Fin h) (Fin (h + 1)) ℤ :=
  Matrix.of fun i j => bigA m h h i j / Finset.univ.gcd (bigA m h h i)

/-- The signed maximal minor `v_j`. -/
def minor (m h : ℕ) (j : Fin (h + 1)) : ℤ :=
  (-1) ^ (j : ℕ) * ((primRows m h).submatrix id j.succAbove).det

/-- `M_h = max |v_j| / gcd v_j`. -/
def minHeight (m h : ℕ) : ℕ :=
  (Finset.univ.sup fun j => (minor m h j).natAbs) / (Finset.univ.gcd (minor m h)).natAbs

/-- The full claim. -/
def statement : Prop :=
  ∀ m : ℕ, 0 < m →
    (∀ h K : ℕ, 1 ≤ h → 1 ≤ K → ∀ c : Fin (K + 1) → ℤ, c ≠ 0 →
      (bigA m h K).mulVec c = 0 →
        (16 : ℤ) ^ h ∣ sourceValue m c ∧
        ((|sourceValue m c| : ℤ) : ℚ) <
          (K + 1) * (supNorm c : ℚ) * (m + 1) * (81 / 16) ^ K ∧
        16 ^ h * transportState m c h = 3 ^ blockO m h * (sourceValue m c : ℚ)) ∧
    (∀ h : ℕ, 1 ≤ h →
      (((augmented m h).det : ℤ) : ℚ) =
        16 ^ h * 3 ^ (∑ k ∈ Finset.range (2 * h + 1), blockO m k) *
          (hankel m (h + 1)).det) ∧
    (sigma m = ⊤ →
      (∀ h : ℕ, 1 ≤ h → ∃ K : ℕ, 1 ≤ K ∧ ∃ c : Fin (K + 1) → ℤ,
        (bigA m h K).mulVec c = 0 ∧ sourceValue m c ≠ 0) ∧
      (∀ N : ℕ, ∃ h : ℕ, N ≤ h ∧ (hankel m (h + 1)).det ≠ 0) ∧
      (∀ h : ℕ, 1 ≤ h → (hankel m (h + 1)).det ≠ 0 →
        ((bigA m h h).map (Int.cast : ℤ → ℚ)).rank = h ∧
        (∃ c : Fin (h + 1) → ℤ, Finset.univ.gcd c = 1 ∧ (bigA m h h).mulVec c = 0 ∧
          (∀ c' : Fin (h + 1) → ℤ, (bigA m h h).mulVec c' = 0 → ∃ k : ℤ, c' = k • c) ∧
          sourceValue m c ≠ 0 ∧
          ∀ c' : Fin (h + 1) → ℤ, Finset.univ.gcd c' = 1 → (bigA m h h).mulVec c' = 0 →
            c' = c ∨ c' = -c) ∧
        IsLeast {n : ℕ | ∃ c : Fin (h + 1) → ℤ, c ≠ 0 ∧ (bigA m h h).mulVec c = 0 ∧
          supNorm c = n} (minHeight m h)))

end Collatz.L11425
