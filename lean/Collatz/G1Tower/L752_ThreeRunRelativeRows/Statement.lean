/-
Collatz/G1Tower/L752_ThreeRunRelativeRows/Statement.lean -- the statement
of claim L752 (three-run relative rows).

Wiki claim: wiki/theory/g1_tower/L752_three_run_relative_rows.
Statement field: For every integer M>=64 put L=floor(5M/8) and
h=ceil((M-1)/3). Let the M-1 transition bits be
0^h 1^h 0^(M-1-2h), and define c_0=1,
c_(i+1)=2^(b_i)c_i, H_M=sum_(i<M)c_i z^i.
Set G=1+2^h z^h,
P=(1-2z)G+z^(h+1), Q=(1-z)(1-2z)G.
This is a coprime integral pair of degrees h+1,h+2<=L,
height at most 3*2^h and contact at least M.
It has N(Q)=6 and Q(q)>=3/8 for every 0<q<=1/4,
so |Q(q)|>N(Q)(2q)^M/(1-2q) throughout that interval.
The Taylor coefficients of P/Q have binary ratios through
K=3h+1 coefficients and first forbidden ratio 1+2^h.
For any other nonzero denominator V in an order-M contact
pair U,V of degrees at most L, put v=ord_0 V and
V_0=V/z^v. Then N(V_0)>=4|V_0(0)|. In particular
sum_(j>=1)|(V_0)_j|2^(-j)<=|V_0(0)| is impossible.
The same conclusion holds after any further common-factor
cancellation. No such denominator V is a nonzero scalar
times a monomial times a product of factors
1-2^s z^p with p>=1 and 0<=s<=p.

Rendering notes:

* `L` is `degBound M = 5 * M / 8` (ℕ division is the floor) and
  `h` is `runLen M = (M - 1 + 2) / 3`, the ceiling of `(M-1)/3`
  (valid since `M ≥ 64`, so `M - 1` is not truncated).
* The transition bits are the literal list `word M = 0^h ++ 1^h ++
  0^(M-1-2h)`; `coefSeq` is the recursion `c_0 = 1`,
  `c_(i+1) = 2^(b_i) c_i` read along the list (`List.getD`, whose
  default is never reached below index `M - 1`), and `hPoly M` is
  `H_M = ∑_{i<M} c_i z^i`.
* `G`, `P`, `Q` (`gPoly`, `pPoly`, `qPoly`) are polynomials over ℤ, so
  the pair is integral by construction; "coprime" is coprimality in
  `ℚ[X]` (no common factor of positive degree; the constant
  coefficients are 1, so there is no joint integer content).
  "Degrees `h+1`, `h+2 ≤ L`" is `natDegree P = h+1`, `natDegree Q = h+2`
  and `h+2 ≤ L`. "Height at most `3 * 2^h`" bounds every coefficient
  of `P` and of `Q` in absolute value. "Contact at least `M`" is
  `z^M ∣ Q * H_M - P` in `ℤ[X]`, the orientation `V * H_M - U` used for
  every contact pair `(U, V)`.
* `N(V) = ∑_j |V_j| 2^(-j)` is `normN` on real polynomials,
  `Q(q)` is the real evaluation of `Q` (the cast `realPoly`), and
  the strict inequality is stated for every real `q` with
  `0 < q ≤ 1/4`.
* The Taylor coefficients of `P/Q` are the coefficients of the power
  series `P * Q⁻¹` over ℚ (`Q(0) = 1`, so the inverse exists).
  "Binary ratios through `K = 3h+1` coefficients" is: for each index
  `n` with `n + 1 < K`, the coefficient `a_n` is nonzero and
  `a_(n+1) / a_n ∈ {1, 2}`, i.e. the coefficients `a_0, …, a_(K-1)`
  have ratios in `{1, 2}`; "first forbidden ratio `1 + 2^h`" is
  `a_K / a_(K-1) = 1 + 2^h` (which is neither 1 nor 2).
* The competing pairs `(U, V)` are real polynomials (the integer case
  is included), with `natDegree U, natDegree V ≤ L`, `V ≠ 0`, and
  contact of order `M` (`z^M ∣ V * H_M - U`). "Any other denominator"
  is read as every such pair; the row `(P, Q)` itself is among them.
  `v = ord_0 V` is `natTrailingDegree V` and `V_0 = V / z^v` is
  `lowFactor V = V /ₘ X^v`.
* `ConstantDominanceFails V` bundles `N(V_0) ≥ 4|V_0(0)|` with the
  impossibility of `∑_{j≥1} |(V_0)_j| 2^(-j) ≤ |V_0(0)|`
  (`tailMass`). "After any further common-factor cancellation" is
  the same conclusion for every factorization `U = A U'`, `V = A V'`
  of the pair; `A = 1` recovers the pair itself.
* The binomial-product class is `IsBinomialProduct`: a nonzero real
  scalar times `z^m` times a finite product (list, with repetition)
  of factors `1 - 2^s z^p` with `1 ≤ p` and `s ≤ p` (`s` a natural
  number, i.e. `0 ≤ s`).
-/
import Mathlib

namespace Collatz.L752

open Polynomial

/-- `L = ⌊5M/8⌋`. -/
def degBound (M : ℕ) : ℕ := 5 * M / 8

/-- `h = ⌈(M-1)/3⌉`. -/
def runLen (M : ℕ) : ℕ := (M - 1 + 2) / 3

/-- The transition bits `0^h 1^h 0^(M-1-2h)`. -/
def word (M : ℕ) : List ℕ :=
  List.replicate (runLen M) 0 ++ List.replicate (runLen M) 1 ++
    List.replicate (M - 1 - 2 * runLen M) 0

/-- `c_0 = 1`, `c_(i+1) = 2^(b_i) c_i` along the bit list `b`. -/
def coefSeq (b : List ℕ) : ℕ → ℕ
  | 0 => 1
  | i + 1 => 2 ^ b.getD i 0 * coefSeq b i

/-- `H_M = ∑_{i<M} c_i z^i`. -/
noncomputable def hPoly (M : ℕ) : ℤ[X] :=
  ∑ i ∈ Finset.range M, C (coefSeq (word M) i : ℤ) * X ^ i

/-- `G = 1 + 2^h z^h`. -/
noncomputable def gPoly (M : ℕ) : ℤ[X] := 1 + 2 ^ runLen M * X ^ runLen M

/-- `P = (1-2z)G + z^(h+1)`. -/
noncomputable def pPoly (M : ℕ) : ℤ[X] := (1 - 2 * X) * gPoly M + X ^ (runLen M + 1)

/-- `Q = (1-z)(1-2z)G`. -/
noncomputable def qPoly (M : ℕ) : ℤ[X] := (1 - X) * (1 - 2 * X) * gPoly M

/-- An integral polynomial viewed over ℝ. -/
noncomputable def realPoly (p : ℤ[X]) : ℝ[X] := p.map (Int.castRingHom ℝ)

/-- An integral polynomial viewed over ℚ. -/
noncomputable def ratPoly (p : ℤ[X]) : ℚ[X] := p.map (Int.castRingHom ℚ)

/-- `N(V) = ∑_j |V_j| 2^(-j)`. -/
noncomputable def normN (V : ℝ[X]) : ℝ :=
  ∑ j ∈ Finset.range (V.natDegree + 1), |V.coeff j| / 2 ^ j

/-- `∑_{j≥1} |V_j| 2^(-j)`. -/
noncomputable def tailMass (V : ℝ[X]) : ℝ :=
  ∑ j ∈ Finset.Icc 1 V.natDegree, |V.coeff j| / 2 ^ j

/-- `V_0 = V / z^v` with `v = ord_0 V`. -/
noncomputable def lowFactor (V : ℝ[X]) : ℝ[X] := V /ₘ X ^ V.natTrailingDegree

/-- Contact of order `M` of the pair `(U, V)` with `H_M`:
`z^M` divides `V * H_M - U`. -/
def Contact (M : ℕ) (U V : ℝ[X]) : Prop :=
  X ^ M ∣ V * realPoly (hPoly M) - U

/-- The `n`-th Taylor coefficient of `P/Q`. -/
noncomputable def taylorCoeff (M n : ℕ) : ℚ :=
  PowerSeries.coeff n
    ((ratPoly (pPoly M) : PowerSeries ℚ) * ((ratPoly (qPoly M) : PowerSeries ℚ))⁻¹)

/-- Constant dominance at radius `1/2` fails for `V`: `N(V_0) ≥ 4|V_0(0)|`,
and `∑_{j≥1} |(V_0)_j| 2^(-j) ≤ |V_0(0)|` is impossible. -/
noncomputable def ConstantDominanceFails (V : ℝ[X]) : Prop :=
  4 * |(lowFactor V).coeff 0| ≤ normN (lowFactor V) ∧
    ¬ tailMass (lowFactor V) ≤ |(lowFactor V).coeff 0|

/-- `V` is a nonzero scalar times a monomial times a product of factors
`1 - 2^s z^p` with `p ≥ 1` and `0 ≤ s ≤ p`. -/
def IsBinomialProduct (V : ℝ[X]) : Prop :=
  ∃ (c : ℝ) (m : ℕ) (fs : List (ℕ × ℕ)), c ≠ 0 ∧
    (∀ f ∈ fs, 1 ≤ f.2 ∧ f.1 ≤ f.2) ∧
    V = C c * X ^ m * (fs.map fun f => (1 - 2 ^ f.1 * X ^ f.2 : ℝ[X])).prod

/-- The full claim: for every `M ≥ 64` the displayed row `(P, Q)` has
the stated primitivity, degrees, height, contact, relative margin and
Taylor-ratio profile, and every competing contact row fails constant
dominance and is no binomial product. -/
def statement : Prop :=
  ∀ M : ℕ, 64 ≤ M →
    IsCoprime (ratPoly (pPoly M)) (ratPoly (qPoly M)) ∧
    (pPoly M).natDegree = runLen M + 1 ∧
    (qPoly M).natDegree = runLen M + 2 ∧
    runLen M + 2 ≤ degBound M ∧
    (∀ k, |(pPoly M).coeff k| ≤ 3 * 2 ^ runLen M ∧
      |(qPoly M).coeff k| ≤ 3 * 2 ^ runLen M) ∧
    X ^ M ∣ qPoly M * hPoly M - pPoly M ∧
    normN (realPoly (qPoly M)) = 6 ∧
    (∀ q : ℝ, 0 < q → q ≤ 1 / 4 →
      3 / 8 ≤ (realPoly (qPoly M)).eval q ∧
      normN (realPoly (qPoly M)) * (2 * q) ^ M / (1 - 2 * q) <
        |(realPoly (qPoly M)).eval q|) ∧
    (∀ n, n + 1 < 3 * runLen M + 1 →
      taylorCoeff M n ≠ 0 ∧
      (taylorCoeff M (n + 1) / taylorCoeff M n = 1 ∨
        taylorCoeff M (n + 1) / taylorCoeff M n = 2)) ∧
    taylorCoeff M (3 * runLen M + 1) / taylorCoeff M (3 * runLen M) =
      1 + 2 ^ runLen M ∧
    ∀ U V : ℝ[X], U.natDegree ≤ degBound M → V.natDegree ≤ degBound M →
      V ≠ 0 → Contact M U V →
      ConstantDominanceFails V ∧
      (∀ A U' V' : ℝ[X], U = A * U' → V = A * V' → ConstantDominanceFails V') ∧
      ¬ IsBinomialProduct V

end Collatz.L752
