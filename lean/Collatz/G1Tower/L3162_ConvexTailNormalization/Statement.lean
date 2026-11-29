/-
Collatz/G1Tower/L3162_ConvexTailNormalization/Statement.lean -- the
statement of claim L3162 (convex tail normalization).

Wiki claim: wiki/theory/g1_tower/L3162_convex_tail_normalization.
Statement field: Let d_j,g_j be positive integers, A_j=2^g_j-1, S_0=T_0=E_0=0,
S_(j+1)=S_j+d_j, T_(j+1)=T_j+g_j+d_(j+1), and
E_(j+1)=3^d_j E_j+A_j 2^T_j. Set u_j=E_j/3^S_j and
rho=-sum_(j>=0) A_j 2^T_j/3^S_(j+1) in Q_2. Choose increasing
nonnegative indices t_l such that W_l=T_(t_l) has strictly increasing
successive differences. For n>=2, H_n(X)=det(X+u_(t_(i+j)))_(i,j<n)
is affine a_n X+b_n, with v2(H_n(rho))=n W_(n-1) and
v2(a_n)=v2(b_n)=(n-1)W_(n-2). After clearing odd denominators and
full coefficient-gcd division, P_n=A_n X+B_n has both coefficients odd
and exact valuation V_n=n W_(n-1)-(n-1)W_(n-2) at rho. A positive
integer M realizing the entire reset tape equals rho in Q_2 and obeys
2^V_n <= M (|A_n|+|B_n|). Such convex samples always exist.
If g_j=1 for every j>=0, t_0=0, and J_l=S_(t_l) is also strictly
convex, the minimal denominator is 3^D, D=sum_(i<n) J_(2i), the
primitive slope is a 3-adic unit and the primitive intercept is
divisible by 3. On such a tape, restart at a reset s>=1 with local
samples starting at s whose local clocks W and J are strictly
convex, and let A X+B be the local P_n, with exact valuation
V_local. Then the original-bank pullback A 3^S_s X+(A E_s+B 2^T_s)
is primitive, has valuation T_s+V_local at the compatible original
bank, and has coefficient 1-norm at least 3^S_s |A|.

Rendering notes:

* The depths and gaps are `d g : ℕ → ℕ` with `0 < d j` and `0 < g j`
  for every `j`; `A_j`, `S`, `T`, `E`, `u` are `aGap`, `S`, `T`, `E`,
  `u` (`A_j` and `E_j` are integers, `S_j`, `T_j` naturals, `u_j` a
  rational), and `rho` is `rho d g`, the `tsum` in `ℚ_[2]` (the series
  converges because its terms tend to zero).
* A sample is `t : ℕ → ℕ` with `StrictMono t`; "`W_l = T_(t_l)` has
  strictly increasing successive differences" is `StrictConvex` of
  `l ↦ T (t l)`, i.e. `W_(l+1) - W_l < W_(l+2) - W_(l+1)` for every `l`
  (differences taken in `ℤ`). Likewise `J_l = S_(t_l)` strictly convex.
* `H_n(X)` is `hankelPoly d g t n`, the determinant over `ℚ[X]` of the
  `n × n` matrix with entries `X + u_(t_(i+j))` (indices read as natural
  numbers `i + j`, not in `Fin n`). "Affine" is `natDegree ≤ 1`, and
  `a_n`, `b_n` are `slope` and `icept`, its coefficients of `X^1` and
  `X^0`. `H_n(rho)` is `aeval rho` into `ℚ_[2]`. Valuations are
  `Padic.valuation` of `ℚ_[2]`, which is `0` at `0`, so the statement
  asserts non-vanishing separately (`a_n ≠ 0`, `b_n ≠ 0`,
  `H_n(rho) ≠ 0`, `P_n(rho) ≠ 0`).
* "After clearing odd denominators and full coefficient-gcd division" is
  `IsPrimitiveOf a b A B`: there is an odd natural `D` and integers
  `α = D a`, `β = D b` with `A = α / gcd(α, β)` and `B = β / gcd(α, β)`.
  The statement asserts that such a `D` exists (the denominators of
  `a_n`, `b_n` are odd) and that for every such primitive pair `(A, B)`
  both are odd and `A rho + B` has valuation `V_n`, written
  `vPrec W n = n W_(n-1) - (n-1) W_(n-2)` in `ℤ`.
* "A positive integer `M` realizing the entire reset tape" is
  `Realizes d g M`: `M` is a natural number with `0 < M` and every local
  bank `m_j = (3^S_j M + E_j)/2^T_j` is an integer, i.e.
  `2^T_j ∣ 3^S_j M + E_j` for all `j`. Its conclusions are
  `(M : ℚ_[2]) = rho` and `2^V_n ≤ M (|A_n| + |B_n|)` in `ℚ` (integer
  power of `2` via `zpow`).
* "Such convex samples always exist" is the first conjunct: for all
  positive tapes there is a strictly increasing `t` whose clock
  `W_l = T_(t_l)` is strictly convex.
* The 3-adic part reads, for such a sample with `g_j = 1` for all `j`,
  `t_0 = 0` and `J` strictly convex: "the minimal denominator is `3^D`"
  is `IsLeast` of `3^D` among positive naturals `c` with `c a_n` and
  `c b_n` integers, where `D = ∑_(i<n) J_(2i) = ∑_(i<n) S_(t_(2i))`; and
  every primitive pair `(A, B)` has `3 ∤ A` and `3 ∣ B`. The part is
  stated for `n ≥ 2`, as the first part is.
* The restart part is stated for the tape with `g_j = 1` for all `j`
  without the global sample hypotheses (`t_0 = 0`, `J` convex), which it
  does not use, so it is the stronger statement. The local tape at a
  restart `s ≥ 1` is the tape `d'_j = d_(s+j)`, `g'_j = g_(s+j)`
  (`shiftSeq`), with its own `S`, `T`, `E`, `u`, `rho`; local samples are
  `t'` with `t'_0 = 0`, `StrictMono t'`, and the local clocks
  `l ↦ T' (t' l)` and `l ↦ S' (t' l)` strictly convex. `(A, B)` is the
  local primitive pair (`IsPrimitiveOf` for the local `a_n`, `b_n`),
  `V_local` is `vPrec` of the local clock. The original-bank pullback
  `F` has coefficients `A 3^S_s` and `A E_s + B 2^T_s`; "primitive" is
  that the gcd of these coefficients is `1`; "has valuation
  `T_s + V_local` at the compatible original bank" is that `F` evaluated
  at the original `rho d g` is nonzero with valuation `T_s + V_local`;
  the coefficient `1`-norm bound is
  `3^S_s |A| ≤ |A 3^S_s| + |A E_s + B 2^T_s|` (over `ℤ`).
-/
import Mathlib

namespace Collatz.L3162

open Polynomial

/-- `A_j = 2^g_j - 1`. -/
def aGap (g : ℕ → ℕ) (j : ℕ) : ℤ := 2 ^ g j - 1

/-- `S_0 = 0`, `S_(j+1) = S_j + d_j`. -/
def S (d : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | j + 1 => S d j + d j

/-- `T_0 = 0`, `T_(j+1) = T_j + g_j + d_(j+1)`. -/
def T (d g : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | j + 1 => T d g j + g j + d (j + 1)

/-- `E_0 = 0`, `E_(j+1) = 3^d_j E_j + A_j 2^T_j`. -/
def E (d g : ℕ → ℕ) : ℕ → ℤ
  | 0 => 0
  | j + 1 => 3 ^ d j * E d g j + aGap g j * 2 ^ T d g j

/-- `u_j = E_j / 3^S_j`. -/
def u (d g : ℕ → ℕ) (j : ℕ) : ℚ := (E d g j : ℚ) / 3 ^ S d j

/-- `rho = -∑_(j≥0) A_j 2^T_j / 3^S_(j+1)` in `ℚ_[2]`. -/
noncomputable def rho (d g : ℕ → ℕ) : ℚ_[2] :=
  -∑' j, (aGap g j : ℚ_[2]) * 2 ^ T d g j / 3 ^ S d (j + 1)

/-- Strictly increasing successive differences. -/
def StrictConvex (f : ℕ → ℕ) : Prop :=
  ∀ l, (f (l + 1) : ℤ) - f l < (f (l + 2) : ℤ) - f (l + 1)

/-- `H_n(X) = det (X + u_(t_(i+j)))_(i,j<n)`. -/
noncomputable def hankelPoly (d g : ℕ → ℕ) (t : ℕ → ℕ) (n : ℕ) : ℚ[X] :=
  (Matrix.of fun i j : Fin n => (X + C (u d g (t ((i : ℕ) + (j : ℕ)))) : ℚ[X])).det

/-- The coefficient `a_n` of `X` in `H_n`. -/
noncomputable def slope (d g : ℕ → ℕ) (t : ℕ → ℕ) (n : ℕ) : ℚ :=
  (hankelPoly d g t n).coeff 1

/-- The constant coefficient `b_n` of `H_n`. -/
noncomputable def icept (d g : ℕ → ℕ) (t : ℕ → ℕ) (n : ℕ) : ℚ :=
  (hankelPoly d g t n).coeff 0

/-- The primitive integer pair `(A, B)` obtained from `(a, b)` by clearing an
odd denominator `D` and dividing by the full coefficient gcd. -/
def IsPrimitiveOf (a b : ℚ) (A B : ℤ) : Prop :=
  ∃ D : ℕ, Odd D ∧ ∃ α β : ℤ, (α : ℚ) = D * a ∧ (β : ℚ) = D * b ∧
    A = α / (Int.gcd α β : ℤ) ∧ B = β / (Int.gcd α β : ℤ)

/-- `V_n = n W_(n-1) - (n-1) W_(n-2)`. -/
def vPrec (W : ℕ → ℕ) (n : ℕ) : ℤ :=
  (n : ℤ) * W (n - 1) - ((n - 1 : ℕ) : ℤ) * W (n - 2)

/-- A positive integer `M` realizes the entire reset tape: every
`m_j = (3^S_j M + E_j)/2^T_j` is an integer. -/
def Realizes (d g : ℕ → ℕ) (M : ℕ) : Prop :=
  0 < M ∧ ∀ j, (2 : ℤ) ^ T d g j ∣ 3 ^ S d j * M + E d g j

/-- The tail `j ↦ f (s + j)`. -/
def shiftSeq (f : ℕ → ℕ) (s : ℕ) : ℕ → ℕ := fun j => f (s + j)

/-- The full claim. -/
def statement : Prop :=
  ∀ d g : ℕ → ℕ, (∀ j, 0 < d j) → (∀ j, 0 < g j) →
    (∃ t : ℕ → ℕ, StrictMono t ∧ StrictConvex (fun l => T d g (t l))) ∧
    (∀ t : ℕ → ℕ, StrictMono t → StrictConvex (fun l => T d g (t l)) →
      ∀ n : ℕ, 2 ≤ n →
        (hankelPoly d g t n).natDegree ≤ 1 ∧
        slope d g t n ≠ 0 ∧ icept d g t n ≠ 0 ∧
        aeval (rho d g) (hankelPoly d g t n) ≠ 0 ∧
        (aeval (rho d g) (hankelPoly d g t n)).valuation =
          (n : ℤ) * T d g (t (n - 1)) ∧
        ((slope d g t n : ℚ) : ℚ_[2]).valuation =
          ((n - 1 : ℕ) : ℤ) * T d g (t (n - 2)) ∧
        ((icept d g t n : ℚ) : ℚ_[2]).valuation =
          ((n - 1 : ℕ) : ℤ) * T d g (t (n - 2)) ∧
        (∃ A B : ℤ, IsPrimitiveOf (slope d g t n) (icept d g t n) A B) ∧
        ∀ A B : ℤ, IsPrimitiveOf (slope d g t n) (icept d g t n) A B →
          Odd A ∧ Odd B ∧ (A : ℚ_[2]) * rho d g + B ≠ 0 ∧
          ((A : ℚ_[2]) * rho d g + B).valuation =
            vPrec (fun l => T d g (t l)) n ∧
          ∀ M : ℕ, Realizes d g M →
            (M : ℚ_[2]) = rho d g ∧
            (2 : ℚ) ^ vPrec (fun l => T d g (t l)) n ≤ M * (|A| + |B|)) ∧
    ((∀ j, g j = 1) →
      ∀ t : ℕ → ℕ, StrictMono t → t 0 = 0 →
        StrictConvex (fun l => T d g (t l)) → StrictConvex (fun l => S d (t l)) →
        ∀ n : ℕ, 2 ≤ n →
          IsLeast {c : ℕ | 0 < c ∧ (∃ z : ℤ, (z : ℚ) = c * slope d g t n) ∧
              ∃ z : ℤ, (z : ℚ) = c * icept d g t n}
            (3 ^ ∑ i ∈ Finset.range n, S d (t (2 * i))) ∧
          ∀ A B : ℤ, IsPrimitiveOf (slope d g t n) (icept d g t n) A B →
            ¬ (3 : ℤ) ∣ A ∧ (3 : ℤ) ∣ B) ∧
    ((∀ j, g j = 1) →
      ∀ s : ℕ, 1 ≤ s →
      ∀ t : ℕ → ℕ, StrictMono t → t 0 = 0 →
        StrictConvex (fun l => T (shiftSeq d s) (shiftSeq g s) (t l)) →
        StrictConvex (fun l => S (shiftSeq d s) (t l)) →
        ∀ n : ℕ, 2 ≤ n →
        ∀ A B : ℤ, IsPrimitiveOf (slope (shiftSeq d s) (shiftSeq g s) t n)
            (icept (shiftSeq d s) (shiftSeq g s) t n) A B →
          Int.gcd (A * 3 ^ S d s) (A * E d g s + B * 2 ^ T d g s) = 1 ∧
          ((A * 3 ^ S d s : ℤ) * rho d g + ((A * E d g s + B * 2 ^ T d g s : ℤ) : ℚ_[2]) ≠ 0 ∧
            ((A * 3 ^ S d s : ℤ) * rho d g +
              ((A * E d g s + B * 2 ^ T d g s : ℤ) : ℚ_[2])).valuation =
              (T d g s : ℤ) +
                vPrec (fun l => T (shiftSeq d s) (shiftSeq g s) (t l)) n) ∧
          (3 : ℤ) ^ S d s * |A| ≤ |A * 3 ^ S d s| + |A * E d g s + B * 2 ^ T d g s|)

end Collatz.L3162
