/-
Collatz/G2Divergence/L1011_FullTapePrimitiveSeedHankel/Statement.lean -- the
statement of claim L1011 (full-tape primitive seed-Hankel forms).

Wiki claim: wiki/theory/g2_divergence/L1011_full_tape_primitive_seed_hankel.
Statement field: Let x_t=T^t(n) for the shortcut 3x+1 map and one fixed positive
integer n, with parity omega_t, odd count O_t=sum_(j<t)omega_j,
and depth d_t=v_2(x_t+1). Set b_t=3^(-O_t), c_t=(1-omega_t)b_t,
h_t(Z)=Z+sum_(j<t)2^j c_j. For s>=2 let H_s(Z)=det(h_(i+j)(Z)),
D_s=3^O_(2s-2), and define the s by s matrix N_s(Z) by
N[0,0]=Z, N[0,j]=N[j,0]=c_(j-1) for j>=1, and
N[i,j]=2c_(i+j-1)-c_(i+j-2) for i,j>=1.
Write det(D_s N_s(Z))=alpha_s Z+beta_s. Whenever these are not
both zero put g_s=gcd(alpha_s,beta_s)>0,
a_s=alpha_s/g_s, b_s'=(alpha_s+beta_s)/g_s,
L_s(n)=a_s n+b_s', and
nu_s=2s-2+min_(pi in Sym(s))sum_i d_(i+pi(i))-v_2(g_s).
Then L_s is primitive integral and
g_s L_s(n)=D_s^s 2^(-(s-1)(s-2)) H_s(n+1),
with v_2(L_s(n))>=nu_s when L_s(n)!=0.
If x_t tends to infinity, L_s(n)!=0 at unbounded indices s.
Consequently a height bound nu_s-log_2(|a_s|+|b_s'|)->infinity
through all nontrivial-form indices would exclude that realizer.
It also suffices along an unbounded sequence with nonvanishing on
that same sequence. No such height bound is asserted.

Rendering notes:

* `x n t` is `T^t(n)` for `collatzT`; the seed `n` is a positive natural
  number (`0 < n`), quantified once at the front of `statement`.
  `omega`, `oddCount`, `depth` are `x t % 2`, the sum over `j < t`, and
  `padicValNat 2 (x t + 1)`. `b`, `c`, `h` are rational-valued, `h` in the
  rational variable `Z`. Matrix indices run over `Fin s` (zero-based, as the
  card says), and `H s Z` is the determinant of the Hankel matrix.
* `N[i, j]` is read by cases on `i = 0`, `j = 0` (the `Fin` values are cast to
  `ℕ`, where `j - 1`, `i + j - 2` are exact because the branches that use
  them have `i, j ≥ 1`).
* The prose "write det(D_s N_s(Z)) = alpha_s Z + beta_s" presupposes that the
  determinant is an integer-coefficient affine function of `Z`. It is
  rendered as part of the claim: for every `s ≥ 2` there exist integers
  `alpha, beta` with `det (D_s • N_s(Z)) = alpha Z + beta` for all rational
  `Z` (`IsCoeffs`); they are unique, and all later clauses quantify over
  such a pair, so `g_s = gcd(alpha, beta)` is a natural number and `a_s`,
  `b_s'` are exact integer quotients.
* "Whenever these are not both zero" is the hypothesis `alpha ≠ 0 ∨ beta ≠ 0`
  (`nontrivial`); "g_s > 0" is automatic for `Int.gcd` of a nonzero pair.
  `L_s is primitive integral` is: `a_s`, `b_s'` are integers (the integer
  division is exact) and `gcd(a_s, b_s') = 1`. `L_s(n)` is `Lval`.
* `min over Sym(s)` is the `Finset.inf'` over `Equiv.Perm (Fin s)` of the
  summed depths `∑ i, d_(i + π i)`; `nu` is an integer. "v_2(L) ≥ nu" is
  `nu ≤ padicValInt 2 L` as integers, asserted for `L ≠ 0`. The identity
  `g L = D^s 2^(-(s-1)(s-2)) H_s(n+1)` is in `ℚ` with `Z = n + 1`.
* "x_t tends to infinity" is `Tendsto (x n) atTop atTop`. "L_s(n) ≠ 0 at
  unbounded indices s" is: for every `S` there is `s ≥ S` (and `s ≥ 2`) with
  a nontrivial pair `(alpha, beta)` and `Lval ≠ 0`.
* "Height bound ... -> infinity through all nontrivial-form indices would
  exclude that realizer" is rendered as: if for every real `M` there is `S`
  such that every nontrivial-form index `s ≥ max 2 S` has
  `M ≤ nu - log_2(|a_s| + |b_s'|)`, then `x_t` does not tend to infinity.
* "It also suffices along an unbounded sequence with nonvanishing on that
  same sequence" is rendered for every index sequence `σ` tending to
  infinity, with a nontrivial pair `(alpha k, beta k)` at `σ k` and
  `Lval ≠ 0` for all `k`: the surplus `nu - log_2(|a| + |b'|)` along `σ`
  does not tend to infinity.
* "No such height bound is asserted" is not a mathematical assertion and has
  no rendering; no height bound is a hypothesis or conclusion of any clause
  other than the two conditionals above.
-/
import Collatz.Core
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Order.Filter.AtTopBot.Basic

namespace Collatz.L1011

/-- The shortcut orbit `x_t = T^t(n)`. -/
def x (n t : ℕ) : ℕ := collatzT^[t] n

/-- The parity `omega_t = x_t mod 2`. -/
def omega (n t : ℕ) : ℕ := x n t % 2

/-- The odd count `O_t = sum_(j<t) omega_j`. -/
def oddCount (n t : ℕ) : ℕ := ∑ j ∈ Finset.range t, omega n j

/-- The depth `d_t = v_2(x_t + 1)`. -/
def depth (n t : ℕ) : ℕ := padicValNat 2 (x n t + 1)

/-- `b_t = 3^(-O_t)`. -/
def b (n t : ℕ) : ℚ := ((3 : ℚ) ^ oddCount n t)⁻¹

/-- `c_t = (1 - omega_t) b_t`. -/
def c (n t : ℕ) : ℚ := (1 - (omega n t : ℚ)) * b n t

/-- `h_t(Z) = Z + sum_(j<t) 2^j c_j`. -/
def h (n t : ℕ) (Z : ℚ) : ℚ := Z + ∑ j ∈ Finset.range t, (2 : ℚ) ^ j * c n j

/-- The `s × s` Hankel matrix `(h_(i+j)(Z))`. -/
def hankelMat (n s : ℕ) (Z : ℚ) : Matrix (Fin s) (Fin s) ℚ :=
  Matrix.of fun i j => h n (i + j) Z

/-- `H_s(Z) = det (h_(i+j)(Z))`. -/
def H (n s : ℕ) (Z : ℚ) : ℚ := (hankelMat n s Z).det

/-- `D_s = 3^(O_(2s-2))`. -/
def D (n s : ℕ) : ℕ := 3 ^ oddCount n (2 * s - 2)

/-- The `s × s` matrix `N_s(Z)`. -/
def Nmat (n s : ℕ) (Z : ℚ) : Matrix (Fin s) (Fin s) ℚ :=
  Matrix.of fun i j =>
    if (i : ℕ) = 0 then (if (j : ℕ) = 0 then Z else c n ((j : ℕ) - 1))
    else if (j : ℕ) = 0 then c n ((i : ℕ) - 1)
    else 2 * c n ((i : ℕ) + j - 1) - c n ((i : ℕ) + j - 2)

/-- `alpha, beta` are the coefficients of `det (D_s N_s(Z)) = alpha Z + beta`. -/
def IsCoeffs (n s : ℕ) (α β : ℤ) : Prop :=
  ∀ Z : ℚ, ((D n s : ℚ) • Nmat n s Z).det = α * Z + β

/-- The pair `(alpha, beta)` is not both zero. -/
def nontrivial (α β : ℤ) : Prop := α ≠ 0 ∨ β ≠ 0

/-- The content `g = gcd (alpha, beta)`. -/
def content (α β : ℤ) : ℤ := (Int.gcd α β : ℤ)

/-- `a_s = alpha / g`. -/
def formA (α β : ℤ) : ℤ := α / content α β

/-- `b_s' = (alpha + beta) / g`. -/
def formB (α β : ℤ) : ℤ := (α + β) / content α β

/-- `L_s(n) = a_s n + b_s'`. -/
def Lval (n : ℕ) (α β : ℤ) : ℤ := formA α β * n + formB α β

/-- `min over pi in Sym(s)` of `sum_i d_(i + pi(i))`. -/
def minDepth (n s : ℕ) : ℕ :=
  Finset.univ.inf' Finset.univ_nonempty
    (fun π : Equiv.Perm (Fin s) => ∑ i : Fin s, depth n ((i : ℕ) + (π i : ℕ)))

/-- `nu_s = 2s - 2 + min_pi sum_i d_(i + pi(i)) - v_2(g_s)`. -/
def nu (n s : ℕ) (α β : ℤ) : ℤ :=
  2 * (s : ℤ) - 2 + (minDepth n s : ℤ) - (padicValNat 2 (Int.gcd α β) : ℤ)

/-- The height surplus `nu_s - log_2(|a_s| + |b_s'|)`. -/
noncomputable def surplus (n s : ℕ) (α β : ℤ) : ℝ :=
  (nu n s α β : ℝ) - Real.logb 2 ((|formA α β| : ℤ) + (|formB α β| : ℤ))

/-- The statement of claim L1011. -/
def statement : Prop :=
  ∀ n : ℕ, 0 < n →
    (∀ s : ℕ, 2 ≤ s → ∃ α β : ℤ, IsCoeffs n s α β) ∧
    (∀ s : ℕ, 2 ≤ s → ∀ α β : ℤ, IsCoeffs n s α β → nontrivial α β →
      Int.gcd (formA α β) (formB α β) = 1 ∧
      content α β * (Lval n α β : ℚ) =
        (D n s : ℚ) ^ s * ((2 : ℚ) ^ ((s - 1) * (s - 2)))⁻¹ * H n s ((n : ℚ) + 1) ∧
      (Lval n α β ≠ 0 → nu n s α β ≤ (padicValInt 2 (Lval n α β) : ℤ))) ∧
    (Filter.Tendsto (x n) Filter.atTop Filter.atTop →
      ∀ S : ℕ, ∃ s : ℕ, S ≤ s ∧ 2 ≤ s ∧ ∃ α β : ℤ, IsCoeffs n s α β ∧ nontrivial α β ∧
        Lval n α β ≠ 0) ∧
    ((∀ M : ℝ, ∃ S : ℕ, ∀ s : ℕ, S ≤ s → 2 ≤ s → ∀ α β : ℤ, IsCoeffs n s α β →
        nontrivial α β → M ≤ surplus n s α β) →
      ¬ Filter.Tendsto (x n) Filter.atTop Filter.atTop) ∧
    (∀ (σ : ℕ → ℕ) (α β : ℕ → ℤ), Filter.Tendsto σ Filter.atTop Filter.atTop →
      (∀ k, 2 ≤ σ k ∧ IsCoeffs n (σ k) (α k) (β k) ∧ nontrivial (α k) (β k) ∧
        Lval n (α k) (β k) ≠ 0) →
      ¬ Filter.Tendsto (fun k => surplus n (σ k) (α k) (β k)) Filter.atTop Filter.atTop)

end Collatz.L1011
