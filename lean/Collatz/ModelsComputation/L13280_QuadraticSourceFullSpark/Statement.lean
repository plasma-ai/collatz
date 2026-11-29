/-
Collatz/ModelsComputation/L13280_QuadraticSourceFullSpark/Statement.lean
-- the statement of claim L13280 (nonzero minors and the binary pivot of
the quadratic source matrix).

Wiki claim: wiki/theory/models_computation/L13280_quadratic_source_full_spark.
Statement field: For a binary tape epsilon_k in {0,1} (k>=0) put
E_k=sum_(i=0..k)epsilon_i, r=2/3, q=2^10/3^8, z0=2^38/3^27,
z1=(32/27)z0, c0=-51/5, c1=(56/5)(32/27)^5 and
h_k=r^E_k(c0*z0^k+c1*z1^k), the source coefficients of L11178.
For an integer J>=0 put A_(t,j)=q^(tj)h_(J+t+j) for all integers
t,j>=0. Then v2(A_(t,j))=10tj+38(J+t+j)+E_(J+t+j). For every k>=1,
rows t_1<...<t_k and columns j_1<...<j_k, the reversing assignment
t_i->j_(k+1-i) is the unique assignment of least 2-adic valuation
in the determinant of that square submatrix, so the determinant is
nonzero with that valuation. For n>=1 the block B on rows and
columns 0,...,n-1 has v2(det B)=10A_n+38n(J+n-1)+n*E_(J+n-1), where
A_n=n(n-1)(n-2)/6, and every other n-minor on rows 0,...,n-1 has
strictly larger 2-adic valuation. Hence B^(-1)A_j lies in Z_2^n for
every column A_j, j>=0.

Rendering notes:

* A binary tape is `ε : ℕ → Bool` (as in L11178), `ε_i` being `1` when
  `ε i = true` and `0` otherwise; `tapeSum ε k` is `E_k`. All of
  `r, q, z0, z1, c0, c1, h_k, A_(t,j)` are rationals, `h_k` is
  `sourceCoeff`, `A_(t,j)` is `entry ε J t j`, and `v2` is
  `padicValRat 2`.
* The first assertion also states `A_(t,j) ≠ 0`, since `v2` is only
  meaningful (and `padicValRat` is `0` on `0`) for nonzero values.
* Rows `t_1 < … < t_k` and columns `j_1 < … < j_k` are `StrictMono`
  maps `Fin k → ℕ`; the square submatrix is `minor ε J t j`. An
  "assignment" is a permutation `σ` of `Fin k` sending row index `i` to
  column index `σ i`, the valuation of its determinant term is
  `termVal` (the sum of the entry valuations), and the reversing
  assignment `t_i -> j_(k+1-i)` is `Fin.revPerm`. "Unique assignment of
  least valuation" is that the reversing term has strictly smaller
  valuation than the term of every other assignment. "The determinant
  is nonzero with that valuation" is `det ≠ 0` and
  `padicValRat 2 det = termVal … Fin.revPerm`.
* `B` is the block `minor ε J (fun i => (i : ℕ)) (fun i => (i : ℕ))` of
  size `n`; `A_n = n(n-1)(n-2)/6` is natural-number division (the
  quotient is exact). The valuation identity is an equation in ℤ.
* "Every other n-minor on rows `0,…,n-1`" is the minor with rows
  `0,…,n-1` and columns an increasing `j : Fin n → ℕ` different from
  the identity columns; it is stated nonzero with `v2 (det B)` strictly
  smaller than its valuation.
* "`B^(-1)A_j` lies in `Z_2^n`" is that every coordinate of the
  rational vector `B⁻¹ *ᵥ (A_(a,j))_(a<n)` has `padicNorm 2 ≤ 1`
  (so is a 2-adic integer), for every `j : ℕ`.
-/
import Mathlib

namespace Collatz.L13280

/-- `E_k = ∑_{i=0..k} ε_i` for the binary tape `ε`. -/
def tapeSum (ε : ℕ → Bool) (k : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (k + 1), if ε i then 1 else 0

/-- `r = 2/3`. -/
def rr : ℚ := 2 / 3

/-- `q = 2^10/3^8`. -/
def qq : ℚ := 2 ^ 10 / 3 ^ 8

/-- `z0 = 2^38/3^27`. -/
def z0 : ℚ := 2 ^ 38 / 3 ^ 27

/-- `z1 = (32/27) z0`. -/
def z1 : ℚ := 32 / 27 * z0

/-- `c0 = -51/5`. -/
def c0 : ℚ := -51 / 5

/-- `c1 = (56/5)(32/27)^5`. -/
def c1 : ℚ := 56 / 5 * (32 / 27) ^ 5

/-- The source coefficient `h_k = r^(E_k) (c0 z0^k + c1 z1^k)`. -/
def sourceCoeff (ε : ℕ → Bool) (k : ℕ) : ℚ :=
  rr ^ tapeSum ε k * (c0 * z0 ^ k + c1 * z1 ^ k)

/-- The matrix entry `A_(t,j) = q^(tj) h_(J+t+j)`. -/
def entry (ε : ℕ → Bool) (J t j : ℕ) : ℚ :=
  qq ^ (t * j) * sourceCoeff ε (J + t + j)

/-- The square submatrix of `A` on rows `t_i` and columns `j_i`. -/
def minor (ε : ℕ → Bool) (J : ℕ) {k : ℕ} (t j : Fin k → ℕ) :
    Matrix (Fin k) (Fin k) ℚ :=
  Matrix.of fun a b => entry ε J (t a) (j b)

/-- The 2-adic valuation of the determinant term of the assignment
`σ`, the sum of the valuations of the entries `A_(t_i, j_(σ i))`. -/
def termVal (ε : ℕ → Bool) (J : ℕ) {k : ℕ} (t j : Fin k → ℕ)
    (σ : Equiv.Perm (Fin k)) : ℤ :=
  ∑ i, padicValRat 2 (entry ε J (t i) (j (σ i)))

/-- The full claim. -/
def statement : Prop :=
  ∀ (ε : ℕ → Bool) (J : ℕ),
    (∀ t j : ℕ, entry ε J t j ≠ 0 ∧
      padicValRat 2 (entry ε J t j) =
        10 * (t * j : ℕ) + 38 * (J + t + j : ℕ) + tapeSum ε (J + t + j)) ∧
    (∀ (k : ℕ) (t j : Fin k → ℕ), 1 ≤ k → StrictMono t → StrictMono j →
      (∀ σ : Equiv.Perm (Fin k), σ ≠ Fin.revPerm →
        termVal ε J t j Fin.revPerm < termVal ε J t j σ) ∧
      (minor ε J t j).det ≠ 0 ∧
      padicValRat 2 (minor ε J t j).det = termVal ε J t j Fin.revPerm) ∧
    (∀ n : ℕ, 1 ≤ n →
      padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ))
          (fun i : Fin n => (i : ℕ))).det =
        10 * (n * (n - 1) * (n - 2) / 6 : ℕ) + 38 * (n * (J + n - 1) : ℕ) +
          n * tapeSum ε (J + n - 1) ∧
      (∀ j : Fin n → ℕ, StrictMono j → j ≠ (fun i : Fin n => (i : ℕ)) →
        (minor ε J (fun i : Fin n => (i : ℕ)) j).det ≠ 0 ∧
        padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ))
            (fun i : Fin n => (i : ℕ))).det <
          padicValRat 2 (minor ε J (fun i : Fin n => (i : ℕ)) j).det) ∧
      (∀ (j : ℕ) (i : Fin n),
        padicNorm 2 (((minor ε J (fun i : Fin n => (i : ℕ))
            (fun i : Fin n => (i : ℕ)))⁻¹.mulVec
          (fun a : Fin n => entry ε J a j)) i) ≤ 1))

end Collatz.L13280
