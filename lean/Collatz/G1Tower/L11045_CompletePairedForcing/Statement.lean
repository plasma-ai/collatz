/-
Collatz/G1Tower/L11045_CompletePairedForcing/Statement.lean -- the
statement of claim L11045 (complete paired forcing).

Wiki claim: wiki/theory/g1_tower/L11045_complete_paired_forcing.
Statement field: For r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
c0=-51/5, c1=(56/5)(32/27)^5, c=16r^7, epsilon_k=popcount(k) mod2,
E_j=sum_(i=0..j)epsilon_i and f_j=r^E_j q^binom(j,2)(c0 z0^j+c1 z1^j),
set qbar=q^4, Q=1/qbar, t_k=(-1)^epsilon_k, alpha=(1+r)/2,
beta=(1-r)/2, (a0,a1,a2,a3)=(rqz0^2,rqz1^2,rq^3z0^2,rq^3z1^2),
A_k=beta(c0 a0^k+c1 a1^k), and
B_k=alpha(c0 a0^k+c1 a1^k)+rc0z0 a2^k+rc1z1 a3^k.
Then f_(2k)+f_(2k+1)=qbar^binom(k,2)g_k with g_k=B_k+t_k A_k.
The real sequence g has no eventual nonzero constant-coefficient
linear recurrence. The complete heads U_k(X)=Q^binom(k,2)
(27X+35+c sum_(j<2k)f_j)/c obey U_(k+1)=Q^k(U_k+g_k).
For the formal recurrence with Q independent and all a_i fixed,
the coefficient of Q^[N(a+N-2)] in det(U_(a+i+j)) is
det(g_(a+i+j-1)) for every N>=1 and a>=3.

Rendering notes:

* All constants and sequences are real numbers; `epsilon k` is
  `popcount(k) mod 2` as `(Nat.digits 2 k).sum % 2`, and `E j` is the
  prefix sum over `i = 0..j`.
* The statement is the conjunction of five parts: (1) the paired
  identity for every `k`; (2) the no-recurrence assertion; (3) the
  head recurrence for the real polynomials `U k`; (4) the formal
  recurrence `Uf` agrees with the real heads at the actual `Q`; (5) the
  formal determinant coefficient identity.
* "No eventual nonzero constant-coefficient linear recurrence" is
  rendered as: for every order `s` and every coefficient vector
  `p 0, ..., p s` that is not identically zero (some `p j ≠ 0`, `j ≤ s`),
  there is no `K` with `sum_(j<=s) p_j g_(k+j) = 0` for all `k ≥ K`.
* `U k` is the real polynomial in `X`; the head recurrence is
  `U (k+1) = Q^k (U k + g k)` with `g k` a constant polynomial.
* "The formal recurrence with Q independent and all a_i fixed" is
  `Uf : ℕ → ℝ[X][X]`, a polynomial in the outer variable (the formal
  `Q`) over the real polynomials in `X`, unrolled from the original
  linear head `Uf 0 = (27 X + 35) / c` (the `h_0 = 0` head) by
  `Uf (k+1) = Q^k (Uf k + g k)`, with the real constants `g k` of the
  fixed nodes `a_i`. Part (4) is the prose remark that this formal
  recurrence evaluates at the actual `Q` to the real heads.
* Part (5) quantifies over `N ≥ 1`, `a ≥ 3`; the matrices are indexed
  by `i, j < N` (`Fin N`), the coefficient is taken at the outer
  variable's degree `N * (a + N - 2)`, and the right side is the
  constant `det (g (a+i+j-1))` (natural subtraction is exact as
  `a ≥ 3`).
-/
import Mathlib

namespace Collatz.L11045

open Polynomial

/-- `r = 2/3`. -/
noncomputable def r : ℝ := 2 / 3

/-- `q = 2^10 / 3^8`. -/
noncomputable def q : ℝ := 2 ^ 10 / 3 ^ 8

/-- `z0 = 2^38 / 3^27`. -/
noncomputable def z0 : ℝ := 2 ^ 38 / 3 ^ 27

/-- `z1 = (32/27) z0`. -/
noncomputable def z1 : ℝ := 32 / 27 * z0

/-- `c0 = -51/5`. -/
noncomputable def c0 : ℝ := -51 / 5

/-- `c1 = (56/5) (32/27)^5`. -/
noncomputable def c1 : ℝ := 56 / 5 * (32 / 27) ^ 5

/-- `c = 16 r^7`. -/
noncomputable def c : ℝ := 16 * r ^ 7

/-- `epsilon_k = popcount(k) mod 2`. -/
def epsilon (k : ℕ) : ℕ := (Nat.digits 2 k).sum % 2

/-- `E_j = sum_(i=0..j) epsilon_i`. -/
def E (j : ℕ) : ℕ := ∑ i ∈ Finset.range (j + 1), epsilon i

/-- `f_j = r^E_j q^binom(j,2) (c0 z0^j + c1 z1^j)`. -/
noncomputable def f (j : ℕ) : ℝ :=
  r ^ E j * q ^ j.choose 2 * (c0 * z0 ^ j + c1 * z1 ^ j)

/-- `qbar = q^4`. -/
noncomputable def qbar : ℝ := q ^ 4

/-- `Q = 1 / qbar`. -/
noncomputable def Q : ℝ := 1 / qbar

/-- `t_k = (-1)^epsilon_k`. -/
def t (k : ℕ) : ℝ := (-1) ^ epsilon k

/-- `alpha = (1 + r) / 2`. -/
noncomputable def alpha : ℝ := (1 + r) / 2

/-- `beta = (1 - r) / 2`. -/
noncomputable def beta : ℝ := (1 - r) / 2

/-- `a0 = r q z0^2`. -/
noncomputable def a0 : ℝ := r * q * z0 ^ 2

/-- `a1 = r q z1^2`. -/
noncomputable def a1 : ℝ := r * q * z1 ^ 2

/-- `a2 = r q^3 z0^2`. -/
noncomputable def a2 : ℝ := r * q ^ 3 * z0 ^ 2

/-- `a3 = r q^3 z1^2`. -/
noncomputable def a3 : ℝ := r * q ^ 3 * z1 ^ 2

/-- `A_k = beta (c0 a0^k + c1 a1^k)`. -/
noncomputable def A (k : ℕ) : ℝ := beta * (c0 * a0 ^ k + c1 * a1 ^ k)

/-- `B_k = alpha (c0 a0^k + c1 a1^k) + r c0 z0 a2^k + r c1 z1 a3^k`. -/
noncomputable def B (k : ℕ) : ℝ :=
  alpha * (c0 * a0 ^ k + c1 * a1 ^ k) + r * c0 * z0 * a2 ^ k + r * c1 * z1 * a3 ^ k

/-- `g_k = B_k + t_k A_k`. -/
noncomputable def g (k : ℕ) : ℝ := B k + t k * A k

/-- The complete head `U_k(X) = Q^binom(k,2) (27 X + 35 + c sum_(j<2k) f_j) / c`
as a real polynomial in `X`. -/
noncomputable def U (k : ℕ) : ℝ[X] :=
  C (Q ^ k.choose 2 / c) * (27 * X + 35 + C (c * ∑ j ∈ Finset.range (2 * k), f j))

/-- The formal recurrence with `Q` independent: a polynomial in the outer
variable (the formal `Q`) over `ℝ[X]`, unrolled from the original linear head
`(27 X + 35) / c` by `Uf (k+1) = Q^k (Uf k + g k)`. -/
noncomputable def Uf : ℕ → ℝ[X][X]
  | 0 => C (C c⁻¹ * (27 * X + 35))
  | k + 1 => X ^ k * (Uf k + C (C (g k)))

/-- The statement of claim L11045. -/
def statement : Prop :=
  (∀ k : ℕ, f (2 * k) + f (2 * k + 1) = qbar ^ k.choose 2 * g k) ∧
  (∀ (s : ℕ) (p : ℕ → ℝ), (∃ j ≤ s, p j ≠ 0) →
    ¬ ∃ K : ℕ, ∀ k ≥ K, ∑ j ∈ Finset.range (s + 1), p j * g (k + j) = 0) ∧
  (∀ k : ℕ, U (k + 1) = C (Q ^ k) * (U k + C (g k))) ∧
  (∀ k : ℕ, (Uf k).eval (C Q) = U k) ∧
  (∀ N a : ℕ, 1 ≤ N → 3 ≤ a →
    (Matrix.det (Matrix.of fun i j : Fin N => Uf (a + i + j))).coeff (N * (a + N - 2)) =
      C (Matrix.det (Matrix.of fun i j : Fin N => g (a + i + j - 1))))

end Collatz.L11045
