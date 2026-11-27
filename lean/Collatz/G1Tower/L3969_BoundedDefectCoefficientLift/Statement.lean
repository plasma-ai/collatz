/-
Collatz/G1Tower/L3969_BoundedDefectCoefficientLift/Statement.lean -- the
statement of claim L3969 (bounded defect coefficient lift).

Wiki claim: wiki/theory/g1_tower/L3969_bounded_defect_coefficient_lift.
Statement field: Let B>=0 be an integer, epsilon_i (i>=0) any sequence in {0,...,B}, and concatenate
the complete shortcut parity blocks 1^(7+5i+epsilon_i)0(11010)^(5+i).
Put r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
c0=-51/5, c1=(56/5)(32/27)^5, E_i=sum_(0<=j<=i)epsilon_j and
f_i=r^E_i q^binom(i,2)(c0 z0^i+c1 z1^i). The original two-adic
source is xi=-(35+16r^7 sum_i f_i)/27 after the complete prefix
s=(27xi+19)/16. Choose L=1 for B<=1 and L=B for B>=2; set
mu_i=sum_(0<=h<L)f_(Li+h) and a_i=v2(mu_i)=5L^2 i^2+33Li+E_(Li).
For n>=2, m=4n, k=3n, use the n by (2n+1) contact matrix
C_(i,j)=mu_(m+i-j), 1<=i<=n, 0<=j<=2n, original image columns
E_j=(27,35+16r^7 sum_(0<=l<=m-j)mu_l), and weights W_j=||E_j||_1.
The rational kernel section supported on columns n-1,...,2n has a
basis with unit free coordinates at n-1,n and images v^-,v^0.
Put beta_n=v^-_2/v^-_1>0 and tau_n=det(v^-,v^0)/v^-_1.
Every rational image z=(U,V) has a unique lift b in this section, whose
price h_n(z)=sum_j W_j|b_j| satisfies
2(|U|+|V-beta_n U|/|tau_n|)<=h_n(z)<=250(|U|+|V-beta_n U|/|tau_n|).
The section and complete kernel have the same Z_(2)-image
{(U,V): U xi+V=0 mod 2^H_n}, H_n=11+(n+1)a_(k+1)-n a_k.
For T_N(k)=det(mu_(k+i-j))_(0<=i,j<N),
|det(v^-,v^0)|=432r^7 T_(n+1)(k+1)/T_n(k) and
40^(-N)mu_k^N<=T_N(k)<=3^N mu_k^N for N>=1 and k>=N-1.
Uniformly over epsilon for fixed B,L, H_n=75L^2 n^2+O(n) and
log2|tau_n|=(75-60log2(3))L^2 n^2+O(n).
For a nonzero integer image z, rational coefficient clearing followed
by full primitive image division gives exactly h_n(z)/gcd(U,V).
Cofinal nonzero affine values with unbounded valuation minus log price
exist in these kernels if and only if xi is irrational. Irrationality
itself is not asserted. Every displayed word has formal tending H1;
no positive integer realization or arbitrary-H1 supplier is asserted.

Rendering notes:

* `ε : ℕ → ℕ` with `ε i ≤ B`; all of `r, q, z₀, z₁, c₀, c₁, E, f, μ, a`
  are exact rationals (naturals for `E`, `a`); `ξ` is the element
  `-(35+16 r^7 ∑' f_i)/27` of `ℚ_[2]`, the sum taken in `ℚ_[2]`.
* "The original two-adic source ... after the complete prefix
  `s=(27ξ+19)/16`" is rendered as: the shortcut orbit of `ξ` under
  `x ↦ (3x+1)/2` (odd) and `x ↦ x/2` (even) on `ℤ_[2]` (inside `ℚ_[2]`)
  stays integral and follows the parity word `1110` followed by the
  concatenated displayed blocks, with the fourth iterate equal to
  `(27ξ+19)/16`.  "Odd" is `‖x-1‖<1`, "even" is `‖x‖<1`.
* `a_i = v2(μ_i) = 5L²i²+33Li+E_(Li)` is `padicValRat 2 (μ i) = a i`
  with `a` the closed form.
* Columns are indexed by `j : ℕ`; a coefficient vector is `b : ℕ → ℚ`
  supported on `j ≤ 2n` (the kernel) and on `n-1 ≤ j ≤ 2n` (the
  section).  The basis `b⁻, b⁰` is any pair of section vectors with
  free coordinates `(1,0)` and `(0,1)` at columns `n-1, n`; existence is
  asserted, and every such pair satisfies the claims about
  `β_n, τ_n` (so `v⁻, v⁰` are their images).
* `W_j = ‖E_j‖_1 = 27+|35+16r^7 ∑ μ_l|`; the price of a lift is
  `∑_j W_j |b_j|`.
* `T_N(k)` is the determinant of the `N×N` rational matrix
  `(μ_(k+i-j))` with `0 ≤ i,j < N` (natural subtraction is exact since
  `k ≥ N-1`).
* The `ℤ_(2)`-images are sets of rational pairs `(U,V)`, images of
  vectors `b` with every coordinate `2`-integral (`0 ≤ padicValRat 2`);
  "complete kernel" is the kernel of the contact matrix on columns
  `0..2n`; "`Uξ+V ≡ 0 mod 2^H`" is `‖Uξ+V‖ ≤ (1/2)^H` in `ℚ_[2]`
  together with `U, V` `2`-integral.  `H_n` is natural-number valued
  (the truncated subtraction is exact).
* `O(n)` uniform over `ε`: for each `B` one constant `C` serves all `ε`
  with values `≤ B` and all `n ≥ 2` (and all admissible `b⁻, b⁰`):
  `|H_n - 75L²n²| ≤ C n` and
  `|log₂|τ_n| - (75-60 log₂ 3)L²n²| ≤ C n`.
* Primitive price: for an integer pair `z=(U,V)≠0` with lift `b`, and
  any positive integer `T` clearing the denominators of `b`, the cleared
  integer vector `T b` has integer image `(TU,TV)`; dividing the
  weighted cost `∑ W_j |T b_j|` by the full content `gcd(TU,TV)` of this
  image equals `h_n(z)/gcd(U,V)`.
* "Cofinal nonzero affine values with unbounded valuation minus log
  price exist in these kernels" is read for the section price `h_n`:
  for every real `M` and every `N₀` there are `n ≥ N₀` and an integer
  pair `z=(U,V)` with `Uξ+V ≠ 0` in `ℚ_[2]` and
  `M ≤ v₂(Uξ+V) - log₂ h_n(z)`; this holds iff `ξ` is not the image of a
  rational number in `ℚ_[2]`.
* Formal tending H1 (positional): the infinite displayed word `w`, the
  remaining one-run depth `d_t` (the number of consecutive `1`s from
  position `t`), the score `3 d_t - 2t`, a pd time is a time whose score
  is at least every later score; tending H1 says that for every bound
  `D` all sufficiently late pd times have depth `> D`.
-/
import Mathlib

namespace Collatz.L3969

open Finset

/-- `r = 2/3`. -/
def r : ℚ := 2 / 3

/-- `q = 2^10/3^8`. -/
def q : ℚ := 2 ^ 10 / 3 ^ 8

/-- `z₀ = 2^38/3^27`. -/
def z₀ : ℚ := 2 ^ 38 / 3 ^ 27

/-- `z₁ = (32/27) z₀`. -/
def z₁ : ℚ := (32 / 27) * z₀

/-- `c₀ = -51/5`. -/
def c₀ : ℚ := -51 / 5

/-- `c₁ = (56/5)(32/27)^5`. -/
def c₁ : ℚ := (56 / 5) * (32 / 27) ^ 5

/-- `E_i = ∑_(0≤j≤i) ε_j`. -/
def E (ε : ℕ → ℕ) (i : ℕ) : ℕ := ∑ j ∈ range (i + 1), ε j

/-- `f_i = r^E_i q^binom(i,2) (c₀ z₀^i + c₁ z₁^i)`. -/
def f (ε : ℕ → ℕ) (i : ℕ) : ℚ :=
  r ^ E ε i * q ^ i.choose 2 * (c₀ * z₀ ^ i + c₁ * z₁ ^ i)

/-- The two-adic source `ξ = -(35 + 16 r^7 ∑_i f_i)/27`. -/
noncomputable def ξ (ε : ℕ → ℕ) : ℚ_[2] :=
  -(35 + 16 * (r : ℚ_[2]) ^ 7 * ∑' i, (f ε i : ℚ_[2])) / 27

/-- The block length `L`: `1` for `B ≤ 1`, `B` for `B ≥ 2`. -/
def L (B : ℕ) : ℕ := if B ≤ 1 then 1 else B

/-- `μ_i = ∑_(0≤h<L) f_(Li+h)`. -/
def μ (B : ℕ) (ε : ℕ → ℕ) (i : ℕ) : ℚ :=
  ∑ h ∈ range (L B), f ε (L B * i + h)

/-- `a_i = 5L²i² + 33Li + E_(Li)`. -/
def a (B : ℕ) (ε : ℕ → ℕ) (i : ℕ) : ℕ :=
  5 * L B ^ 2 * i ^ 2 + 33 * L B * i + E ε (L B * i)

/-- `H_n = 11 + (n+1) a_(k+1) - n a_k`, `k = 3n`. -/
def H (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) : ℕ :=
  11 + ((n + 1) * a B ε (3 * n + 1) - n * a B ε (3 * n))

/-- The `i`-th complete parity block `1^(7+5i+ε_i) 0 (11010)^(5+i)`. -/
def block (ε : ℕ → ℕ) (i : ℕ) : List Bool :=
  List.replicate (7 + 5 * i + ε i) true ++
    false :: (List.replicate (5 + i) [true, true, false, true, false]).flatten

/-- The concatenation of the first `N` blocks. -/
def wordPrefix (ε : ℕ → ℕ) (N : ℕ) : List Bool :=
  (List.range N).flatMap (block ε)

/-- The infinite displayed word `w_t`. -/
def word (ε : ℕ → ℕ) (t : ℕ) : Bool :=
  (wordPrefix ε (t + 1)).getD t false

/-- The complete prefix `1110` followed by the displayed word. -/
def fullWord (ε : ℕ → ℕ) (t : ℕ) : Bool :=
  ([true, true, true, false] ++ wordPrefix ε (t + 1)).getD t false

/-- The shortcut map on `ℚ_[2]`; odd means `‖x - 1‖ < 1`. -/
noncomputable def shortcut (x : ℚ_[2]) : ℚ_[2] :=
  open scoped Classical in
  if ‖x - 1‖ < 1 then (3 * x + 1) / 2 else x / 2

/-- The source property: the shortcut orbit of `ξ` is integral and has
parity word `1110` followed by the displayed blocks, and its fourth
iterate is `(27ξ+19)/16`. -/
def SourceOrbit (ε : ℕ → ℕ) : Prop :=
  (∀ t, ‖shortcut^[t] (ξ ε)‖ ≤ 1 ∧
    (fullWord ε t = true → ‖shortcut^[t] (ξ ε) - 1‖ < 1) ∧
    (fullWord ε t = false → ‖shortcut^[t] (ξ ε)‖ < 1)) ∧
  shortcut^[4] (ξ ε) = (27 * ξ ε + 19) / 16

/-- `head_j = ∑_(0≤l≤m-j) μ_l`, `m = 4n`. -/
def head (B : ℕ) (ε : ℕ → ℕ) (n j : ℕ) : ℚ :=
  ∑ l ∈ range (4 * n - j + 1), μ B ε l

/-- The second coordinate `35 + 16 r^7 head_j` of the image column `E_j`. -/
def colV (B : ℕ) (ε : ℕ → ℕ) (n j : ℕ) : ℚ :=
  35 + 16 * r ^ 7 * head B ε n j

/-- The weight `W_j = ‖E_j‖₁`. -/
def W (B : ℕ) (ε : ℕ → ℕ) (n j : ℕ) : ℚ :=
  |(27 : ℚ)| + |colV B ε n j|

/-- A vector `b` of the complete kernel: supported on columns `0..2n`,
killed by every contact row `1 ≤ i ≤ n`. -/
def IsKernel (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) (b : ℕ → ℚ) : Prop :=
  (∀ j, 2 * n < j → b j = 0) ∧
    ∀ i, 1 ≤ i → i ≤ n →
      ∑ j ∈ range (2 * n + 1), μ B ε (4 * n + i - j) * b j = 0

/-- A vector of the kernel section: supported on columns `n-1,...,2n`. -/
def IsSection (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) (b : ℕ → ℚ) : Prop :=
  IsKernel B ε n b ∧ ∀ j, j + 1 < n → b j = 0

/-- The original image `∑_j b_j E_j` of a coefficient vector. -/
def img (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) (b : ℕ → ℚ) : ℚ × ℚ :=
  (∑ j ∈ range (2 * n + 1), b j * 27,
    ∑ j ∈ range (2 * n + 1), b j * colV B ε n j)

/-- The price `∑_j W_j |b_j|`. -/
def price (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) (b : ℕ → ℚ) : ℚ :=
  ∑ j ∈ range (2 * n + 1), W B ε n j * |b j|

/-- `β = v⁻₂ / v⁻₁`. -/
def beta (v : ℚ × ℚ) : ℚ := v.2 / v.1

/-- `τ = det(v⁻, v⁰) / v⁻₁`. -/
def tau (vm v0 : ℚ × ℚ) : ℚ := (vm.1 * v0.2 - vm.2 * v0.1) / vm.1

/-- `T_N(k) = det(μ_(k+i-j))_(0≤i,j<N)`. -/
noncomputable def T (B : ℕ) (ε : ℕ → ℕ) (N k : ℕ) : ℚ :=
  Matrix.det (Matrix.of fun i j : Fin N => μ B ε (k + i - j))

/-- Every coordinate of a rational vector is `2`-integral. -/
def IntegralVec (b : ℕ → ℚ) : Prop := ∀ j, 0 ≤ padicValRat 2 (b j)

/-- The target `ℤ_(2)`-image `{(U,V) : U ξ + V ≡ 0 mod 2^H}`. -/
def valueSet (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) : Set (ℚ × ℚ) :=
  {z | 0 ≤ padicValRat 2 z.1 ∧ 0 ≤ padicValRat 2 z.2 ∧
    ‖(z.1 : ℚ_[2]) * ξ ε + (z.2 : ℚ_[2])‖ ≤ (2⁻¹ : ℝ) ^ H B ε n}

/-- The `ℤ_(2)`-image of the section. -/
def sectionImage (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) : Set (ℚ × ℚ) :=
  {z | ∃ b, IsSection B ε n b ∧ IntegralVec b ∧ img B ε n b = z}

/-- The `ℤ_(2)`-image of the complete kernel. -/
def kernelImage (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) : Set (ℚ × ℚ) :=
  {z | ∃ b, IsKernel B ε n b ∧ IntegralVec b ∧ img B ε n b = z}

/-- `b⁻, b⁰`: section vectors with free coordinates `(1,0)` and `(0,1)`
at columns `n-1, n`. -/
def IsBasis (B : ℕ) (ε : ℕ → ℕ) (n : ℕ) (bm b0 : ℕ → ℚ) : Prop :=
  IsSection B ε n bm ∧ IsSection B ε n b0 ∧
    bm (n - 1) = 1 ∧ bm n = 0 ∧ b0 (n - 1) = 0 ∧ b0 n = 1

/-- The depth: the number of consecutive `1`s of `w` starting at `t`. -/
noncomputable def depth (w : ℕ → Bool) (t : ℕ) : ℕ :=
  open scoped Classical in
  if h : ∃ d, w (t + d) = false then Nat.find h else 0

/-- The score `3 d_t - 2 t`. -/
noncomputable def score (w : ℕ → Bool) (t : ℕ) : ℤ :=
  3 * (depth w t : ℤ) - 2 * t

/-- A pd time: the score is at least every later score. -/
def IsPd (w : ℕ → Bool) (t : ℕ) : Prop :=
  ∀ s, t ≤ s → score w s ≤ score w t

/-- Positional tending H1: late pd times have arbitrarily large depth. -/
def TendingH1 (w : ℕ → Bool) : Prop :=
  ∀ D : ℕ, ∃ t₀, ∀ t, t₀ ≤ t → IsPd w t → D < depth w t

/-- The full claim. -/
def statement : Prop :=
  -- the pointwise parts, for every bound `B` and bounded defect sequence
  (∀ (B : ℕ) (ε : ℕ → ℕ), (∀ i, ε i ≤ B) →
    SourceOrbit ε ∧
    (∀ i, padicValRat 2 (μ B ε i) = (a B ε i : ℤ)) ∧
    (∀ N k, 1 ≤ N → N ≤ k + 1 →
      (1 / 40 : ℚ) ^ N * μ B ε k ^ N ≤ T B ε N k ∧ T B ε N k ≤ 3 ^ N * μ B ε k ^ N) ∧
    TendingH1 (word ε) ∧
    (∀ n, 2 ≤ n →
      (∃ bm b0, IsBasis B ε n bm b0) ∧
      (∀ z : ℚ × ℚ, ∃! b, IsSection B ε n b ∧ img B ε n b = z) ∧
      sectionImage B ε n = valueSet B ε n ∧
      kernelImage B ε n = valueSet B ε n ∧
      (∀ bm b0, IsBasis B ε n bm b0 →
        0 < beta (img B ε n bm) ∧
        tau (img B ε n bm) (img B ε n b0) ≠ 0 ∧
        (∀ (z : ℚ × ℚ) (b : ℕ → ℚ), IsSection B ε n b → img B ε n b = z →
          2 * (|z.1| + |z.2 - beta (img B ε n bm) * z.1| /
              |tau (img B ε n bm) (img B ε n b0)|) ≤ price B ε n b ∧
          price B ε n b ≤ 250 * (|z.1| + |z.2 - beta (img B ε n bm) * z.1| /
              |tau (img B ε n bm) (img B ε n b0)|)) ∧
        |(img B ε n bm).1 * (img B ε n b0).2 - (img B ε n bm).2 * (img B ε n b0).1| =
          432 * r ^ 7 * T B ε (n + 1) (3 * n + 1) / T B ε n (3 * n)) ∧
      (∀ (U V : ℤ) (b : ℕ → ℚ), (U, V) ≠ ((0 : ℤ), (0 : ℤ)) →
        IsSection B ε n b → img B ε n b = ((U : ℚ), (V : ℚ)) →
        ∀ Tc : ℕ, 0 < Tc → (∀ j, ∃ m : ℤ, (Tc : ℚ) * b j = m) →
          (∑ j ∈ range (2 * n + 1), W B ε n j * |(Tc : ℚ) * b j|) /
              (Int.gcd (Tc * U) (Tc * V) : ℚ) =
            price B ε n b / (Int.gcd U V : ℚ))) ∧
    ((∀ (M : ℝ) (N₀ : ℕ), ∃ n, N₀ ≤ n ∧ 2 ≤ n ∧ ∃ (U V : ℤ) (b : ℕ → ℚ),
        (U : ℚ_[2]) * ξ ε + (V : ℚ_[2]) ≠ 0 ∧
        IsSection B ε n b ∧ img B ε n b = ((U : ℚ), (V : ℚ)) ∧
        M ≤ (Padic.valuation ((U : ℚ_[2]) * ξ ε + (V : ℚ_[2])) : ℝ) -
          Real.logb 2 (price B ε n b : ℝ)) ↔
      ¬ ∃ x : ℚ, (x : ℚ_[2]) = ξ ε)) ∧
  -- the uniform asymptotics: one constant for all defect sequences
  (∀ B : ℕ, ∃ C : ℝ, ∀ ε : ℕ → ℕ, (∀ i, ε i ≤ B) → ∀ n, 2 ≤ n →
    |(H B ε n : ℝ) - 75 * (L B : ℝ) ^ 2 * (n : ℝ) ^ 2| ≤ C * n ∧
    ∀ bm b0, IsBasis B ε n bm b0 →
      |Real.logb 2 |(tau (img B ε n bm) (img B ε n b0) : ℝ)| -
        (75 - 60 * Real.logb 2 3) * (L B : ℝ) ^ 2 * (n : ℝ) ^ 2| ≤ C * n)

end Collatz.L3969
