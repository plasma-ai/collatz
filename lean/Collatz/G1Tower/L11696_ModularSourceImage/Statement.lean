/-
Collatz/G1Tower/L11696_ModularSourceImage/Statement.lean -- the statement of
claim L11696 (modular source image).

Wiki claim: wiki/theory/g1_tower/L11696_modular_source_image.
Statement field: Put d=16, alpha=log2(3), c_i=i(i-1)/2+sum_(j=0)^i floor(sqrt(j)),
F(X)=sum_(i>=0)(2/3)^c_i X^i and z=2^(d+2)/3^(d+1).
For each integer r>=1 set m=3r, n=2r, L=m+n+1,
E=m(m+1)/2+mn+(d+2)L, H=[m(m-1)+n(n+1)]/2+(d+1)m
  +sum_(j=0)^m floor(sqrt(j)),
C=n(m+d+2)-(alpha/6)n(3m+n+3d+2), and
G_r=E-alpha(H+d)-1-log2(n+1)-C.
There exist coprime integers A_r,B_r, not both zero, and an integer e_r,
independent of the source, such that every ordinary integer source u_0
realizing the complete unit-gap prefix d_i=d+i+floor(sqrt(i)), 0<=i<=L,
satisfies v2(A_r u_0+B_r)>=e_r, with v2(0)=infinity, and
e_r-log2 max(abs(A_r),abs(B_r))>=G_r.
Here G_r=[(27-17alpha)/6]r^2-O(r^(3/2)+r+log r) tends to infinity.
The pairs arise from coefficient vectors q_j=2^(mj)a_j/3^[j(m+n-j)],
a_j integer, and P=[QF]_(<=m), followed only by removal of common
evaluated factors 1-X/z with the specified dyadic rescaling, full
ternary clearing and full primitive division.
No assertion that A_r u_0+B_r is nonzero is included.

Rendering notes:

* `d = 16` is `dd`; `c_i` is `cexp i` (natural-number division is exact
  for `i(i-1)/2`), the coefficient of `X^i` in `F` is `fcoef i = (2/3)^(c_i)`
  and `z` is `zz : ℚ`. `B_i = ∑_{j=0}^i ⌊√j⌋` is `sqrtSum i`.
* `m, n, L, E, H, C, G_r` are `3r, 2r, 5r+1, Eex, Hex, Cval, Gval r`; `E`
  and `H` are natural numbers (all divisions by 2 are exact).
  `alpha = log_2 3` and `log2` is `Real.logb 2`.
* "Complete unit-gap prefix `d_i`, `0 ≤ i ≤ L`" of an ordinary integer
  source `u_0` is `Realizes L u_0`: odd integers `u_0, ..., u_L` with
  `3^(d_i) u_i + 1 = 2^(d_(i+1)+1) u_(i+1)` for `i < L`, that is the native
  rows with depth `d_i` at the anchor `2^(d_i) u_i - 1` followed by one even
  step. The source may be any integer; no positivity is assumed.
* `v2(x) ≥ e` with `v2(0) = ∞` is `v2Ge x e`: `x = 0` or `e ≤ padicValInt 2 x`.
  `e_r` is an integer and `A_r, B_r, e_r` are chosen before `u_0`.
* "Coprime, not both zero" is `Int.gcd A B = 1` and `A ≠ 0 ∨ B ≠ 0`.
* The big-O bound is read two-sided: `|G_r - [(27-17alpha)/6] r^2| ≤
  K (r^(3/2) + r + log r)` for one constant `K` and all `r ≥ 1`
  (`Real.rpow` for `r^(3/2)`, natural logarithm for `log r`), and "tends to
  infinity" is `Filter.Tendsto Gval atTop atTop`.
* The provenance sentence is `Provenance r A B`: an integer vector `a`
  gives `Q = ∑_{j ≤ n} q_j X^j` (`coeffQ`, `q_j = 2^(mj) a_j / 3^(j(m+n-j))`)
  and `P = [QF]_(≤ m)` (`truncProd`, with `QF` coefficients `gcoef`). A
  chain `Q_0 = Q, Q_1, ..., Q_t` removes, at each step `i < t` where
  `Q_i(z) = 0` and `P_i(z) = 0` (`P_i = [Q_i F]_(≤ m-i)`), the common
  evaluated factor: `Q_i = (1 - X/z) * 2^s * Q_(i+1)`, with the dyadic
  rescaling `2^(-s)`, `s = m + d + 2`. The final pair is
  `(A, B) = lam * (3^d Q_t(z), P_t(z))` for a rational `lam > 0`; since
  `(A, B)` is coprime this is exactly full ternary clearing followed by
  division by the whole positive content. The lattice conditions on `a`
  are not part of this sentence and are not stated. The three families of
  statements (asymptotics, pair with bound, provenance) are conjoined in
  `statement`.
-/
import Mathlib

namespace Collatz.L11696

open Polynomial

/-- The fixed depth `d = 16`. -/
def dd : ℕ := 16

/-- `alpha = log_2 3`. -/
noncomputable def alpha : ℝ := Real.logb 2 3

/-- `B_i = ∑_{j=0}^i ⌊√j⌋`. -/
def sqrtSum (i : ℕ) : ℕ := ∑ j ∈ Finset.range (i + 1), Nat.sqrt j

/-- `c_i = i(i-1)/2 + B_i`. -/
def cexp (i : ℕ) : ℕ := i * (i - 1) / 2 + sqrtSum i

/-- The coefficient `(2/3)^(c_i)` of `X^i` in `F`. -/
def fcoef (i : ℕ) : ℚ := (2 / 3 : ℚ) ^ cexp i

/-- `z = 2^(d+2) / 3^(d+1)`. -/
def zz : ℚ := (2 : ℚ) ^ (dd + 2) / 3 ^ (dd + 1)

/-- The unit-gap depth `d_i = d + i + ⌊√i⌋`. -/
def depth (i : ℕ) : ℕ := dd + i + Nat.sqrt i

/-- `u_0` realizes the complete unit-gap prefix `d_0, ..., d_L`. -/
def Realizes (L : ℕ) (u0 : ℤ) : Prop :=
  ∃ u : ℕ → ℤ, u 0 = u0 ∧ (∀ i, i ≤ L → Odd (u i)) ∧
    ∀ i, i < L → 3 ^ depth i * u i + 1 = 2 ^ (depth (i + 1) + 1) * u (i + 1)

/-- `v2(x) ≥ e` with `v2(0) = ∞`. -/
def v2Ge (x e : ℤ) : Prop := x = 0 ∨ e ≤ (padicValInt 2 x : ℤ)

/-- `E = m(m+1)/2 + mn + (d+2)L`, `L = m+n+1`. -/
def Eex (m n : ℕ) : ℕ := m * (m + 1) / 2 + m * n + (dd + 2) * (m + n + 1)

/-- `H = [m(m-1)+n(n+1)]/2 + (d+1)m + ∑_{j=0}^m ⌊√j⌋`. -/
def Hex (m n : ℕ) : ℕ := (m * (m - 1) + n * (n + 1)) / 2 + (dd + 1) * m + sqrtSum m

/-- `C = n(m+d+2) - (alpha/6) n (3m+n+3d+2)`. -/
noncomputable def Cval (m n : ℕ) : ℝ :=
  (n : ℝ) * (m + dd + 2) - alpha / 6 * n * (3 * m + n + 3 * dd + 2)

/-- `G_r = E - alpha(H+d) - 1 - log_2(n+1) - C` at `m = 3r, n = 2r`. -/
noncomputable def Gval (r : ℕ) : ℝ :=
  (Eex (3 * r) (2 * r) : ℝ) - alpha * (Hex (3 * r) (2 * r) + dd) - 1
    - Real.logb 2 (2 * r + 1) - Cval (3 * r) (2 * r)

/-- The polynomial `Q = ∑_{j ≤ n} q_j X^j`, `q_j = 2^(mj) a_j / 3^(j(m+n-j))`. -/
noncomputable def coeffQ (m n : ℕ) (a : ℕ → ℤ) : ℚ[X] :=
  ∑ j ∈ Finset.range (n + 1),
    C ((2 : ℚ) ^ (m * j) * a j / 3 ^ (j * (m + n - j))) * X ^ j

/-- The coefficient of `X^k` in `Q F`. -/
def gcoef (Q : ℚ[X]) (k : ℕ) : ℚ :=
  ∑ j ∈ Finset.range (k + 1), Q.coeff j * fcoef (k - j)

/-- The truncation `[Q F]_(≤ M)`. -/
noncomputable def truncProd (M : ℕ) (Q : ℚ[X]) : ℚ[X] :=
  ∑ k ∈ Finset.range (M + 1), C (gcoef Q k) * X ^ k

/-- The pair `(A, B)` arises from a coefficient vector by a chain of common
evaluated root removals, full clearing and primitive division. -/
def Provenance (r : ℕ) (A B : ℤ) : Prop :=
  ∃ (a : ℕ → ℤ) (t : ℕ) (Qs : ℕ → ℚ[X]),
    Qs 0 = coeffQ (3 * r) (2 * r) a ∧
    (∀ i, i < t →
      (Qs i).eval zz = 0 ∧ (truncProd (3 * r - i) (Qs i)).eval zz = 0 ∧
      Qs i = (1 - C zz⁻¹ * X) * (C ((2 : ℚ) ^ (3 * r + dd + 2)) * Qs (i + 1))) ∧
    ∃ lam : ℚ, 0 < lam ∧
      (A : ℚ) = lam * 3 ^ dd * (Qs t).eval zz ∧
      (B : ℚ) = lam * (truncProd (3 * r - t) (Qs t)).eval zz

/-- The full claim. -/
def statement : Prop :=
  (∃ K : ℝ, ∀ r : ℕ, 1 ≤ r →
    |Gval r - (27 - 17 * alpha) / 6 * (r : ℝ) ^ 2|
      ≤ K * ((r : ℝ) ^ ((3 : ℝ) / 2) + r + Real.log r)) ∧
  Filter.Tendsto Gval Filter.atTop Filter.atTop ∧
  ∀ r : ℕ, 1 ≤ r → ∃ A B e : ℤ, Int.gcd A B = 1 ∧ (A ≠ 0 ∨ B ≠ 0) ∧
    Provenance r A B ∧
    (∀ u0 : ℤ, Realizes (3 * r + 2 * r + 1) u0 → v2Ge (A * u0 + B) e) ∧
    Gval r ≤ (e : ℝ) - Real.logb 2 ((max |A| |B| : ℤ) : ℝ)

end Collatz.L11696
