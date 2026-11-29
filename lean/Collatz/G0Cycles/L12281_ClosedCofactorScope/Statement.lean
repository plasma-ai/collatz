/-
Collatz/G0Cycles/L12281_ClosedCofactorScope/Statement.lean -- the
statement of claim L12281 (closed affine word: exact integral cofactor
interface and the scope of its norm).

Wiki claim: wiki/theory/g0_cycles/L12281_closed_cofactor_scope.
Statement field: Let mu be an odd positive integer, c an integer, a_j
positive integers, K their number, A their sum, B_j the prefix sums, and
D=2^A-mu^K nonzero. Define S(X)=c sum_j 2^B_j X^(K-1-j),
x_0=S(mu)/D and the closed labels x_(j+1)=(mu*x_j+c)/2^a_j. Then
T(X)=sum_j 2^B_j*x_j*X^(K-1-j) satisfies (X-mu)T=S+x_0(X^K-2^A), and T
has integer coefficients if and only if all labels are ordinary
integers. For R=Z[X]/(X^K-2^A), R/(X-mu) is Z/DZ. If theta=2^(A/K),
y_j=2^B_j*x_j/theta^j and C_(r,s)=y_((s-r) mod K), then the rank-K
algebra norm satisfies N(T)=(-1)^(K-1)*2^(A*(K-1))*det(C) and
det(C)=N(S)/(D*2^(A*(K-1))). If gcd(A,K)=1 this is a field norm. Even at
coprime totals, D dividing N(S) need not imply D dividing S(mu):
mu=3,c=1,w=(1,1,1,1,2,2,1,4) is a primitive positive rational
counterexample.

Rendering notes:

* The word is `w : List ℕ` with `K = w.length`, `A = w.sum`,
  `a_j = w.getD j 0`, and `B_j = (w.take j).sum` (so `B_0 = 0`, the
  reading the proof's closing row `2^A x_0 = mu t_(K-1) + c 2^B_(K-1)`
  fixes). The letters are positive: `∀ a ∈ w, 0 < a`. `mu c : ℤ` with
  `0 < mu`, `Odd mu`; `D = denom mu w` is hypothesised nonzero (this
  forces `K ≥ 1`, since the empty word has `D = 0`).
* `S` is `numerator c w : ℤ[X]`; `S(mu)` is its evaluation at `mu`, and
  over `ℚ[X]` it is the image under `Int.castRingHom ℚ`. `x_0` is
  `labels mu c w 0 = S(mu) / D` in `ℚ`, `labels` carrying the recursion
  `x_(j+1) = (mu x_j + c) / 2^(a_j)` (only `j < K` is claimed about;
  the getD value past the end is never used). "All labels are ordinary
  integers" ranges over `j < K`.
* `T` is `cofactor mu c w : ℚ[X]`; "integer coefficients" is
  `∀ n, ∃ z : ℤ, T.coeff n = z`.
* `R = ℤ[X]/(X^K - 2^A)` is `AdjoinRoot (relationZ w)`; "R/(X-mu) is
  Z/DZ" is a ring isomorphism of `R ⧸ span{[X - mu]}` with
  `ℤ ⧸ span{D}`.
* The rank-K algebra over `ℚ` is `AdjoinRoot (relationQ w)`, and `N` is
  `Algebra.norm ℚ` of the class of a polynomial (`algNorm`), cast to `ℝ`
  in the real identities. `theta = 2^(A/K)` is the positive real root,
  `y_j = 2^B_j x_j / theta^j`, and `C` is the `K × K` real matrix with
  `C_(r,s) = y_((s - r) mod K)` for `r, s : Fin K` with their natural
  values (so `(s - r) mod K` is `(s + K - r) % K`).
* "If gcd(A,K)=1 this is a field norm" is rendered as: the relation
  polynomial is irreducible over `ℚ` and the algebra `AdjoinRoot
  (relationQ w)` is a field, so `algNorm` is the field norm of that
  degree-`K` extension.
* The counterexample is stated at the explicit data `mu = 3`, `c = 1`,
  `w = [1,1,1,1,2,2,1,4]`: coprime totals (`K = 8`, `A = 13`), `D ≠ 0`,
  `N(S)` an integer divisible by `D` while `D` does not divide `S(mu)`;
  "positive" is every label positive; "rational" is that not every label
  is an integer; "primitive" is that the word is not a proper repetition
  (`w = v^d` with `d ≥ 2`) and that the closed label cycle has no
  proper cyclic period.
-/
import Mathlib.RingTheory.AdjoinRoot
import Mathlib.RingTheory.Norm.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

namespace Collatz.L12281

open Polynomial

/-- The prefix sum `B_j = a_0 + ... + a_(j-1)` of the word. -/
def prefixSum (w : List ℕ) (j : ℕ) : ℕ :=
  (w.take j).sum

/-- `S(X) = c * sum_{j<K} 2^(B_j) X^(K-1-j)`. -/
noncomputable def numerator (c : ℤ) (w : List ℕ) : ℤ[X] :=
  C c * ∑ j ∈ Finset.range w.length, C ((2 : ℤ) ^ prefixSum w j) * X ^ (w.length - 1 - j)

/-- `D = 2^A - mu^K`. -/
def denom (mu : ℤ) (w : List ℕ) : ℤ :=
  2 ^ w.sum - mu ^ w.length

/-- The closed labels: `x_0 = S(mu) / D` and
`x_(j+1) = (mu x_j + c) / 2^(a_j)`. -/
noncomputable def labels (mu c : ℤ) (w : List ℕ) : ℕ → ℚ
  | 0 => (((numerator c w).eval mu : ℤ) : ℚ) / (denom mu w : ℚ)
  | j + 1 => ((mu : ℚ) * labels mu c w j + c) / 2 ^ (w.getD j 0)

/-- `T(X) = sum_{j<K} 2^(B_j) x_j X^(K-1-j)`. -/
noncomputable def cofactor (mu c : ℤ) (w : List ℕ) : ℚ[X] :=
  ∑ j ∈ Finset.range w.length,
    C ((2 : ℚ) ^ prefixSum w j * labels mu c w j) * X ^ (w.length - 1 - j)

/-- The relation `X^K - 2^A` over `ℤ`. -/
noncomputable def relationZ (w : List ℕ) : ℤ[X] :=
  X ^ w.length - C ((2 : ℤ) ^ w.sum)

/-- The relation `X^K - 2^A` over `ℚ`. -/
noncomputable def relationQ (w : List ℕ) : ℚ[X] :=
  X ^ w.length - C ((2 : ℚ) ^ w.sum)

/-- The rank-`K` algebra norm over `ℚ` of the class of `f` in
`ℚ[X]/(X^K - 2^A)`. -/
noncomputable def algNorm (w : List ℕ) (f : ℚ[X]) : ℚ :=
  Algebra.norm ℚ (AdjoinRoot.mk (relationQ w) f)

/-- `theta = 2^(A/K)`. -/
noncomputable def theta (w : List ℕ) : ℝ :=
  (2 : ℝ) ^ ((w.sum : ℝ) / (w.length : ℝ))

/-- `y_j = 2^(B_j) x_j / theta^j`. -/
noncomputable def yvec (mu c : ℤ) (w : List ℕ) (j : ℕ) : ℝ :=
  (2 : ℝ) ^ prefixSum w j * (labels mu c w j : ℝ) / theta w ^ j

/-- `C_(r,s) = y_((s-r) mod K)`. -/
noncomputable def lagMatrix (mu c : ℤ) (w : List ℕ) :
    Matrix (Fin w.length) (Fin w.length) ℝ :=
  Matrix.of fun r s => yvec mu c w ((s.val + w.length - r.val) % w.length)

/-- The general interface: for every odd positive `mu`, integer `c` and
positive word with `D ≠ 0`, the cofactor identity, integrality
criterion, quotient ring, norm identities and field-norm case. -/
def generalPart : Prop :=
  ∀ (mu c : ℤ) (w : List ℕ), 0 < mu → Odd mu → (∀ a ∈ w, 0 < a) → denom mu w ≠ 0 →
    ((X - C (mu : ℚ)) * cofactor mu c w
        = (numerator c w).map (Int.castRingHom ℚ)
          + C (labels mu c w 0) * (X ^ w.length - C ((2 : ℚ) ^ w.sum))) ∧
    ((∀ n : ℕ, ∃ z : ℤ, (cofactor mu c w).coeff n = z) ↔
      ∀ j < w.length, ∃ z : ℤ, labels mu c w j = z) ∧
    Nonempty (AdjoinRoot (relationZ w) ⧸ Ideal.span {AdjoinRoot.mk (relationZ w) (X - C mu)}
      ≃+* ℤ ⧸ Ideal.span {denom mu w}) ∧
    ((algNorm w (cofactor mu c w) : ℝ)
        = (-1) ^ (w.length - 1) * 2 ^ (w.sum * (w.length - 1)) * (lagMatrix mu c w).det) ∧
    ((lagMatrix mu c w).det
        = (algNorm w ((numerator c w).map (Int.castRingHom ℚ)) : ℝ)
          / ((denom mu w : ℝ) * 2 ^ (w.sum * (w.length - 1)))) ∧
    (Nat.gcd w.sum w.length = 1 →
      Irreducible (relationQ w) ∧ IsField (AdjoinRoot (relationQ w)))

/-- The word `w = (1,1,1,1,2,2,1,4)` of the counterexample. -/
def exampleWord : List ℕ :=
  [1, 1, 1, 1, 2, 2, 1, 4]

/-- At `mu = 3`, `c = 1`, `w = (1,1,1,1,2,2,1,4)` the totals are coprime,
`D` divides the norm `N(S)` but not `S(mu)`, and the source is a primitive
positive rational one. -/
def counterexample : Prop :=
  Nat.gcd exampleWord.sum exampleWord.length = 1 ∧
    denom 3 exampleWord ≠ 0 ∧
    (∃ n : ℤ, algNorm exampleWord ((numerator 1 exampleWord).map (Int.castRingHom ℚ)) = n ∧
      denom 3 exampleWord ∣ n) ∧
    ¬ denom 3 exampleWord ∣ (numerator 1 exampleWord).eval 3 ∧
    (∀ j < exampleWord.length, 0 < labels 3 1 exampleWord j) ∧
    ¬ (∀ j < exampleWord.length, ∃ z : ℤ, labels 3 1 exampleWord j = z) ∧
    (¬ ∃ (v : List ℕ) (d : ℕ), 2 ≤ d ∧ exampleWord = (List.replicate d v).flatten) ∧
    (∀ p : ℕ, 0 < p → p < exampleWord.length →
      ∃ j < exampleWord.length,
        labels 3 1 exampleWord ((j + p) % exampleWord.length) ≠ labels 3 1 exampleWord j)

/-- The full claim: the general closed-cofactor interface together with
the coprime-total point-versus-norm counterexample. -/
def statement : Prop :=
  generalPart ∧ counterexample

end Collatz.L12281
