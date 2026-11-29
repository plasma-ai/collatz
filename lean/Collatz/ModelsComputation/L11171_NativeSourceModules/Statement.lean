/-
Collatz/ModelsComputation/L11171_NativeSourceModules/Statement.lean -- the
statement of claim L11171 (complete native contact modules and nonzero
differentials).

Wiki claim: wiki/theory/models_computation/L11171_native_source_modules.
Statement field: Let a be 3 or 5, b in {-1,1}, and x_0,...,x_M be one positive
integer shortcut path, M>=1. Put e_j=x_j mod 2, o_j=sum_(i<j)e_i.
Use either z_j=x_j, c_j=e_j((a-1)x_j+b), or
z_j=x_j/a^o_j, c_j=b e_j/a^o_(j+1), and E_M=sum_(j<M)c_j X^j.
The Q[X] module of (A,P) with AE_M-P=0 mod X^M and
x_0 A(2)+P(2)=0 has basis (1,E_M-z_M X^M),(0,(X-2)X^M).
Determinant-preserving row reduction to distinct leading positions
gives pivot degrees summing to M+1.
The differential of its rows has source value -2^M and contact M-1;
its module remainder has each pivot component below that pivot degree.
After complete denominator clearing and polynomial-content division it
is an integral primitive pair with nonzero value divisible by 2^(M-1).
For its entire original affine content h, division gives a primitive
nonzero original value with valuation at least M-1-v2(h), and its
ordinary triangle price pays that divisor whenever this exponent is nonnegative.

Rendering notes:

* The path is `x : ℕ → ℤ`, positive for `j ≤ M`, with
  `2 x_(j+1) = x_j + e_j ((a-1) x_j + b)` for `j < M` (the literal
  shortcut map: `x_j/2` for even and `(a x_j + b)/2` for odd `x_j`);
  `e_j = x_j mod 2` is the natural number `e x j`, `o_j` is `o x j`.
* "Either representation" is a hypothesis `NativeRep ∨ NormalizedRep` on
  the rational sequences `z, c`; the claim is proved for each of them.
* The module is the set of pairs `(A, P) ∈ Q[X]²` cut out by `inModule`
  (`X^M ∣ A E_M - P` and `x_0 A(2) + P(2) = 0`); "has basis `U, V`" is:
  both lie in it, every member is a `Q[X]`-combination `s U + t V`, and
  `s U + t V = 0` forces `s = t = 0`.
* "Determinant-preserving row reduction to distinct leading positions" is
  `Reduced`: the rows are `Q[X]`-combinations of `U, V` through a matrix
  of determinant 1, they have leading positions (degree, then column,
  with the second column the larger) `(δ_i, k_i)` that are in distinct
  columns `k_1 ≠ k_2`. The claim asserts that such a reduced pair exists
  and, for every reduced pair, the later conclusions; the pivot degrees
  are `δ_1, δ_2` and the pivot component of row `i` is column `k_i`.
* The differential of the rows `(A_1,P_1), (A_2,P_2)` is the pair
  `(C, D)` with `C = A_2 A_1' - A_1 A_2'`, `D = A_2 P_1' - A_1 P_2'`
  (`diffC`, `diffD`); its source value is `x_0 C(2) + D(2)` and
  "contact M-1" is `X^(M-1) ∣ C E_M - D`.
* The module remainder (`IsRemainder`) is `(C, D) - q_1 R_1 - q_2 R_2`
  whose component `k_i` has degree below `δ_i` (the zero polynomial
  included); the claim asserts that one exists and that the following
  holds for every such remainder.
* The complete clearing (`IsCleared`) of a remainder `r` is a positive
  natural `D0` and a positive natural `g` (the entire coefficient
  content) with `D0 r = g (A, P)` for an integral pair `(A, P) ∈ Z[X]²`
  whose polynomial contents have gcd 1; `t = D0/g`. The claim asserts
  that such data exist and, for all such data, that
  `x_0 A(2) + P(2) = -t 2^M`, it is nonzero, divisible by `2^(M-1)`, and
  `2 t` is a positive integer.
* The entire original affine content is `h = gcd(A(2), P(2))`, with
  `(u, v) = (A(2)/h, P(2)/h)`; `K = M - 1 - v_2(h)` is an integer, `v_2`
  is `padicValNat`/`padicValInt`. "Primitive" is `gcd(u, v) = 1`; the
  valuation clause is `K ≤ v_2(u x_0 + v)`. "Its ordinary triangle price"
  is `x_0 |u| + |v|`, and "pays that divisor when K ≥ 0" is
  `|u x_0 + v| ≤ x_0 |u| + |v|` together with `2^K ≤ |u x_0 + v|`
  (so `2^K ≤ x_0 |u| + |v|`) for `K ≥ 0`.
-/
import Mathlib

namespace Collatz.L11171

open Polynomial

/-- `e_j = x_j mod 2`. -/
def e (x : ℕ → ℤ) (j : ℕ) : ℕ :=
  (x j % 2).toNat

/-- `o_j = ∑_{i<j} e_i`. -/
def o (x : ℕ → ℤ) (j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range j, e x i

/-- `x_0, …, x_M` is a positive integer path of the shortcut map
`2 x_(j+1) = x_j + e_j ((a-1) x_j + b)`. -/
def IsShortcutPath (a b : ℤ) (M : ℕ) (x : ℕ → ℤ) : Prop :=
  (∀ j ≤ M, 0 < x j) ∧
    ∀ j < M, 2 * x (j + 1) = x j + (e x j : ℤ) * ((a - 1) * x j + b)

/-- The first representation: `z_j = x_j`, `c_j = e_j ((a-1) x_j + b)`. -/
def NativeRep (a b : ℤ) (x : ℕ → ℤ) (z c : ℕ → ℚ) : Prop :=
  ∀ j, z j = x j ∧ c j = (e x j : ℚ) * ((a - 1) * x j + b)

/-- The second representation: `z_j = x_j / a^o_j`,
`c_j = b e_j / a^o_(j+1)`. -/
def NormalizedRep (a b : ℤ) (x : ℕ → ℤ) (z c : ℕ → ℚ) : Prop :=
  ∀ j, z j = x j / (a : ℚ) ^ o x j ∧
    c j = b * (e x j : ℚ) / (a : ℚ) ^ o x (j + 1)

/-- `E_M = ∑_{j<M} c_j X^j`. -/
noncomputable def seriesE (M : ℕ) (c : ℕ → ℚ) : ℚ[X] :=
  ∑ j ∈ Finset.range M, C (c j) * X ^ j

/-- The module of pairs `(A, P)` with `A E_M - P ≡ 0 mod X^M` and
`x_0 A(2) + P(2) = 0`. -/
def inModule (M : ℕ) (x0 : ℤ) (E : ℚ[X]) (p : ℚ[X] × ℚ[X]) : Prop :=
  X ^ M ∣ p.1 * E - p.2 ∧ (x0 : ℚ) * p.1.eval 2 + p.2.eval 2 = 0

/-- The basis row `U = (1, E_M - z_M X^M)`. -/
noncomputable def rowU (M : ℕ) (E : ℚ[X]) (zM : ℚ) : ℚ[X] × ℚ[X] :=
  (1, E - C zM * X ^ M)

/-- The basis row `V = (0, (X - 2) X^M)`. -/
noncomputable def rowV (M : ℕ) : ℚ[X] × ℚ[X] :=
  (0, (X - C 2) * X ^ M)

/-- The component of a row in column `k` (`false` the first, `true` the
second). -/
def comp (r : ℚ[X] × ℚ[X]) (k : Bool) : ℚ[X] :=
  cond k r.2 r.1

/-- `(δ, k)` is the leading position of the row `r`: the largest nonzero
term by degree, then by column (the second column is larger). -/
def IsLead (r : ℚ[X] × ℚ[X]) (δ : ℕ) (k : Bool) : Prop :=
  comp r k ≠ 0 ∧ (comp r k).natDegree = δ ∧
    ∀ j : Bool, comp r j ≠ 0 →
      (comp r j).natDegree < δ ∨ ((comp r j).natDegree = δ ∧ j ≤ k)

/-- `R1, R2` are obtained from `U, V` by a determinant-one row
transformation and have leading positions `(δ1, k1), (δ2, k2)` in
distinct columns. -/
def Reduced (U V R1 R2 : ℚ[X] × ℚ[X]) (δ1 δ2 : ℕ) (k1 k2 : Bool) : Prop :=
  (∃ s t u w : ℚ[X], R1 = s • U + t • V ∧ R2 = u • U + w • V ∧
      s * w - t * u = 1) ∧
    IsLead R1 δ1 k1 ∧ IsLead R2 δ2 k2 ∧ k1 ≠ k2

/-- `C = A_2 A_1' - A_1 A_2'` for the rows `(A_1, P_1), (A_2, P_2)`. -/
noncomputable def diffC (R1 R2 : ℚ[X] × ℚ[X]) : ℚ[X] :=
  R2.1 * derivative R1.1 - R1.1 * derivative R2.1

/-- `D = A_2 P_1' - A_1 P_2'` for the rows `(A_1, P_1), (A_2, P_2)`. -/
noncomputable def diffD (R1 R2 : ℚ[X] × ℚ[X]) : ℚ[X] :=
  R2.1 * derivative R1.2 - R1.1 * derivative R2.2

/-- `r` is a module remainder of `(C, D)` by the rows `R1, R2`: it differs
from `(C, D)` by a combination of the rows and its pivot components are
below the pivot degrees. -/
def IsRemainder (C D : ℚ[X]) (R1 R2 : ℚ[X] × ℚ[X]) (δ1 δ2 : ℕ)
    (k1 k2 : Bool) (r : ℚ[X] × ℚ[X]) : Prop :=
  (∃ q1 q2 : ℚ[X], r = (C, D) - q1 • R1 - q2 • R2) ∧
    (comp r k1).degree < δ1 ∧ (comp r k2).degree < δ2

/-- `(A, P)` is the complete clearing of `r`: `D0` clears every
denominator, `g` is the entire coefficient content, and `(A, P)` is the
integral primitive pair with `D0 r = g (A, P)`. -/
def IsCleared (r : ℚ[X] × ℚ[X]) (D0 g : ℕ) (A P : ℤ[X]) : Prop :=
  0 < D0 ∧ 0 < g ∧
    (D0 : ℚ[X]) * r.1 = (g : ℚ[X]) * A.map (Int.castRingHom ℚ) ∧
    (D0 : ℚ[X]) * r.2 = (g : ℚ[X]) * P.map (Int.castRingHom ℚ) ∧
    Int.gcd A.content P.content = 1

/-- The full claim. -/
def statement : Prop :=
  ∀ (a b : ℤ) (x : ℕ → ℤ) (M : ℕ) (z c : ℕ → ℚ),
    (a = 3 ∨ a = 5) → (b = -1 ∨ b = 1) → 1 ≤ M →
    IsShortcutPath a b M x →
    (NativeRep a b x z c ∨ NormalizedRep a b x z c) →
    (inModule M (x 0) (seriesE M c) (rowU M (seriesE M c) (z M)) ∧
      inModule M (x 0) (seriesE M c) (rowV M) ∧
      (∀ p, inModule M (x 0) (seriesE M c) p →
        ∃ s t : ℚ[X], p = s • rowU M (seriesE M c) (z M) + t • rowV M) ∧
      (∀ s t : ℚ[X], s • rowU M (seriesE M c) (z M) + t • rowV M = 0 →
        s = 0 ∧ t = 0)) ∧
    (∃ (R1 R2 : ℚ[X] × ℚ[X]) (δ1 δ2 : ℕ) (k1 k2 : Bool),
      Reduced (rowU M (seriesE M c) (z M)) (rowV M) R1 R2 δ1 δ2 k1 k2) ∧
    ∀ (R1 R2 : ℚ[X] × ℚ[X]) (δ1 δ2 : ℕ) (k1 k2 : Bool),
      Reduced (rowU M (seriesE M c) (z M)) (rowV M) R1 R2 δ1 δ2 k1 k2 →
      δ1 + δ2 = M + 1 ∧
      (x 0 : ℚ) * (diffC R1 R2).eval 2 + (diffD R1 R2).eval 2 = -2 ^ M ∧
      X ^ (M - 1) ∣ diffC R1 R2 * seriesE M c - diffD R1 R2 ∧
      (∃ r, IsRemainder (diffC R1 R2) (diffD R1 R2) R1 R2 δ1 δ2 k1 k2 r) ∧
      ∀ r, IsRemainder (diffC R1 R2) (diffD R1 R2) R1 R2 δ1 δ2 k1 k2 r →
        (∃ (D0 g : ℕ) (A P : ℤ[X]), IsCleared r D0 g A P) ∧
        ∀ (D0 g : ℕ) (A P : ℤ[X]), IsCleared r D0 g A P →
          ((x 0 : ℚ) * (A.eval 2 : ℤ) + (P.eval 2 : ℤ) =
              -((D0 : ℚ) / g) * 2 ^ M ∧
            (x 0 * A.eval 2 + P.eval 2 : ℤ) ≠ 0 ∧
            (2 : ℤ) ^ (M - 1) ∣ x 0 * A.eval 2 + P.eval 2 ∧
            ∃ n : ℕ, 0 < n ∧ (n : ℚ) = 2 * ((D0 : ℚ) / g)) ∧
          (let h : ℕ := Int.gcd (A.eval 2) (P.eval 2)
           let u : ℤ := A.eval 2 / h
           let v : ℤ := P.eval 2 / h
           u * x 0 + v ≠ 0 ∧ Int.gcd u v = 1 ∧
           (M : ℤ) - 1 - padicValNat 2 h ≤ padicValInt 2 (u * x 0 + v) ∧
           |u * x 0 + v| ≤ x 0 * |u| + |v| ∧
           (0 ≤ (M : ℤ) - 1 - padicValNat 2 h →
             (2 : ℤ) ^ ((M : ℤ) - 1 - padicValNat 2 h).toNat ≤ |u * x 0 + v| ∧
             (2 : ℤ) ^ ((M : ℤ) - 1 - padicValNat 2 h).toNat ≤
               x 0 * |u| + |v|))

end Collatz.L11171
