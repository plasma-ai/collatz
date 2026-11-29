/-
Collatz/ModelsComputation/L9962_PaidConstantAndEdgeGhosts/Statement.lean --
the statement of claim L9962 (paid constant-window and edge-defect
polynomial families).

Wiki claim: wiki/theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts.
Statement field: For n>=2 and T defined in the proof, every constant
binary local window has n+1 integral polynomial kernel rows with
independent values at 8/9, degree at most n^2 and coordinate
coefficient-sum norm at most 2^n. The local window 1 followed by 3n-2
zeros has such a family of degree at most (3n^2-n-2)/2 and
coefficient-sum norm at most 2^(2n-1). With E=68n^2+46n and
V=120n^2+75n+7, direct homogenization gives complete positive quadratic
surplus V-log2(5||r||3^E). These are restricted families, not an
arbitrary-word supplier.

Rendering notes:

* The binary word is `eps : ℕ → ℕ`, indexed from 0, and `wordSum eps j`
  is `C_j = sum_(a<j) eps_a`. No binarity is imposed beyond the window
  hypotheses (the claim is for every binary word, so this only
  strengthens it). `phi eps n h` is `Phi(h) = h(h-1)/2 + C_(M+h) - C_M`
  with `M = 8n`, on integers `h` (`h(h-1)/2` is an exact integer
  division); `M + h` is read through `Int.toNat`, which is exact on the
  range `1-2n <= h <= n` that `T` uses.
* `kernelMatrix eps n` is `T_(i,k) = Y^Phi(i-k)` for `1 <= i <= n`,
  `0 <= k <= 2n`, as an `n x (2n+1)` matrix over `Polynomial ℤ` with the
  row index `i` stored as `i - 1`; the exponent `Phi(i-k)` is read through
  `Int.toNat` (it is a natural number on the whole range).
* The local window is the index range `6n+1 <= a <= 9n-1`. "Every
  constant binary local window" is every `s in {0,1}` with
  `eps a = s` on the window. "1 followed by 3n-2 zeros" is
  `eps (6n+1) = 1` and `eps a = 0` for `6n+2 <= a <= 9n-1`. The word
  outside the window is arbitrary.
* A family (`Family eps n K H alpha beta gamma`) is a polynomial matrix
  `R` with `n+1` rows `R j`, each a vector of `2n+1` integral polynomials
  with `T (R j) = 0` over `Polynomial ℤ`, every coordinate of degree at
  most `K` and coefficient-sum norm (`coeffNorm`, the sum of the absolute
  values of the coefficients) at most `H`, whose values at `8/9` are
  linearly independent over `ℚ`.
* Direct homogenization: for each row `R j` the vector
  `r = 9^K R j (8/9)` is an integer vector (stated as the existence of
  an integer vector `r` with those cast values), it lies in the kernel of
  `T` evaluated at `8/9` (the original kernel), and its price
  `V - log2(5 ||r||_infinity 3^E)` (`||r||_infinity` is the maximum of
  `|r k|`) is at least `alpha n^2 + beta n + gamma`, where the
  quadratic is the explicit one of the proof and `alpha, beta, gamma`
  are positive. For the constant windows `K = n^2`, `H = 2^n`,
  `(alpha, beta, gamma) = (120 - 70 log2 3, 74 - 46 log2 3, 7 - log2 5)`;
  for the edge window `K = (3n^2-n-2)/2` (an exact natural division for
  `n >= 2`), `H = 2^(2n-1)` and
  `(alpha, beta, gamma) = (120 - 71 log2 3, 73 - 45 log2 3,
  8 + 2 log2 3 - log2 5)`.
* The closing sentence of the statement field ("restricted families, not
  an arbitrary-word supplier") is a scope remark and states no
  further proposition.
-/
import Mathlib

namespace Collatz.L9962

/-- The prefix count `C_j = sum_(a<j) eps_a` of a word. -/
def wordSum (eps : ℕ → ℕ) (j : ℕ) : ℤ :=
  ∑ a ∈ Finset.range j, (eps a : ℤ)

/-- The exponent `Phi(h) = h(h-1)/2 + C_(M+h) - C_M` with `M = 8n`. -/
def phi (eps : ℕ → ℕ) (n : ℕ) (h : ℤ) : ℤ :=
  h * (h - 1) / 2 + wordSum eps (8 * n + h).toNat - wordSum eps (8 * n)

/-- The matrix `T_(i,k) = Y^Phi(i-k)`, `1 <= i <= n`, `0 <= k <= 2n`
(the row index is `i - 1`). -/
noncomputable def kernelMatrix (eps : ℕ → ℕ) (n : ℕ) (i : Fin n) (k : Fin (2 * n + 1)) :
    Polynomial ℤ :=
  Polynomial.X ^ (phi eps n ((i : ℤ) + 1 - (k : ℤ))).toNat

/-- The coefficient-sum norm of an integral polynomial. -/
noncomputable def coeffNorm (p : Polynomial ℤ) : ℤ :=
  ∑ m ∈ p.support, |p.coeff m|

/-- The quadratic surplus target and the family of `n+1` kernel rows with
degree bound `K`, coefficient-sum bound `H` and surplus at least
`alpha n^2 + beta n + gamma`, where `E = 68n^2+46n` and
`V = 120n^2+75n+7`. -/
def Family (eps : ℕ → ℕ) (n K H : ℕ) (α β γ : ℝ) : Prop :=
  0 < α ∧ 0 < β ∧ 0 < γ ∧
  ∃ R : Fin (n + 1) → Fin (2 * n + 1) → Polynomial ℤ,
    (∀ j i, ∑ k, kernelMatrix eps n i k * R j k = 0) ∧
    (∀ j k, (R j k).natDegree ≤ K) ∧
    (∀ j k, coeffNorm (R j k) ≤ (H : ℤ)) ∧
    LinearIndependent ℚ (fun j k => Polynomial.aeval (8 / 9 : ℚ) (R j k)) ∧
    ∀ j, ∃ r : Fin (2 * n + 1) → ℤ,
      (∀ k, (r k : ℚ) = 9 ^ K * Polynomial.aeval (8 / 9 : ℚ) (R j k)) ∧
      (∀ i, ∑ k, Polynomial.aeval (8 / 9 : ℚ) (kernelMatrix eps n i k)
        * (r k : ℚ) = 0) ∧
      α * (n : ℝ) ^ 2 + β * n + γ ≤
        (120 * (n : ℝ) ^ 2 + 75 * n + 7) -
          Real.logb 2 (5 * ((Finset.univ.sup fun k => (r k).natAbs : ℕ) : ℝ)
            * 3 ^ (68 * n ^ 2 + 46 * n))

/-- Claim L9962: the paid constant-window and edge-defect families. -/
def statement : Prop :=
  ∀ n : ℕ, 2 ≤ n → ∀ eps : ℕ → ℕ,
    (∀ s : ℕ, s ≤ 1 → (∀ a, 6 * n + 1 ≤ a → a ≤ 9 * n - 1 → eps a = s) →
      Family eps n (n ^ 2) (2 ^ n)
        (120 - 70 * Real.logb 2 3) (74 - 46 * Real.logb 2 3)
        (7 - Real.logb 2 5)) ∧
    ((eps (6 * n + 1) = 1 ∧ ∀ a, 6 * n + 2 ≤ a → a ≤ 9 * n - 1 → eps a = 0) →
      Family eps n ((3 * n ^ 2 - n - 2) / 2) (2 ^ (2 * n - 1))
        (120 - 71 * Real.logb 2 3) (73 - 45 * Real.logb 2 3)
        (8 + 2 * Real.logb 2 3 - Real.logb 2 5))

end Collatz.L9962
