/-
Collatz/G1Tower/L754_BinaryFeedbackRelativeRows/Statement.lean -- the
statement of claim L754 (binary feedback relative rows).

Wiki claim: wiki/theory/g1_tower/L754_binary_feedback_relative_rows.
Statement field: For an integer M>=288 put L=floor(5M/8), h=ceil((M+1)/6)
and p_max=floor((M-L-2h-3)/2). Choose 1<=p<=p_max and
any B(t)=sum_(j=0)^p e_j t^j with e_j in {0,1}, e_0=e_p=1.
Put S={h} union {2h+j:e_j=1}, and let the M-1 transition
bits be b_(2n)=1_(n+1 in S), b_(2n+1)=1-1_(n+1 in S).
Set c_0=1, c_(i+1)=2^(b_i)c_i and H_M=sum_(i<M)c_i z^i.
With t=2z^2 define Q=(1-t)(1-t^h B(t)) and
P=(1+z)(1-t^h B(t))+z t^(h-1)(1-t).
These are coprime integer polynomials, P(0)=Q(0)=1,
deg P=2(h+p)+1, deg Q=2(h+p+1)<=L, their joint
coefficient height is 2^(h+p+1), and QH_M-P=0 mod z^M.
If j_0 is the least positive index with e_(j_0)=1, the
rational series P/Q has binary successive ratios through
K=6h+2j_0-1 coefficients and first forbidden ratio 3.
For every 0<q<=1/4 one has N(Q)<2, Q(q)>=55/64>3/4 and
|Q(q)|>N(Q)(2q)^M/(1-2q). Also
sum_(j>=1)|Q_j|7^(-j)<Q(0).
Every order-M contact pair of degrees at most L with nonzero
denominator represents P/Q. After any common-factor cancellation,
its denominator still has a positive root which is not a root of
any 1-2^s z^r with integers r>=1 and 0<=s<=r. Consequently
no such denominator is a nonzero scalar times a monomial times
a rational divisor of any finite product of those binomials.

Rendering notes:

* `L` is `degBound M = 5 * M / 8` (ℕ division is the floor), `h` is
  `blockLen M = (M + 1 + 5) / 6`, the ceiling of `(M+1)/6`, and `p_max`
  is `pMax M = (M - L - 2h - 3) / 2`; for `M ≥ 288` the ℕ subtraction
  `M - L - 2h - 3` is at least 7, so it is not truncated.
* The digits `e_j ∈ {0,1}` are `e : ℕ → Bool` (`true` is the digit 1);
  only `e 0, …, e p` enter any definition (`B`, `S`, and through them
  `P`, `Q`, `H_M`), so the values of `e` beyond `p` are irrelevant.
  `e_0 = e_p = 1` is `e 0 = true` and `e p = true`.
* `S` is `setS h p e = {h} ∪ {2h + j : j ≤ p, e_j = 1}`; `1_(m ∈ S)` is
  `indS`; the bits are `bit`, read at every index (only `b_0, …, b_(M-2)`
  enter `H_M`); `coefSeq` is `c_0 = 1`, `c_(i+1) = 2^(b_i) c_i`, and
  `hPoly` is `H_M = ∑_{i<M} c_i z^i`.
* `t = 2z^2` is the polynomial `tz = 2 * X^2` in `z`; `B(t)` is `bAt`, the
  literal sum `∑_{j ≤ p} e_j t^j` at `t = 2z^2`; `Q`, `P` are `qPoly`,
  `pPoly` over ℤ, so they are integer polynomials by construction.
  "Coprime" is coprimality in `ℚ[X]` together with joint content one: a
  common integer divisor of all coefficients of `P` and `Q` is a unit.
  `P(0) = Q(0) = 1` is about the constant coefficients. "deg" is
  `natDegree`. "Joint coefficient height is `2^(h+p+1)`" is: every
  coefficient of `P` and of `Q` has absolute value at most `2^(h+p+1)`,
  and some coefficient of `P` or of `Q` attains it.
  `QH_M - P = 0 mod z^M` is `z^M ∣ Q * H_M - P` in `ℤ[X]`.
* The coefficients of the rational series `P/Q` are those of the power
  series `P * Q⁻¹` over ℚ (`taylorCoeff`; `Q(0) = 1`). `j_0` is any `j_0`
  with `0 < j_0`, `e_(j_0) = 1` and `e_j = 0` for `0 < j < j_0` (it exists,
  `j_0 ≤ p`, since `e_p = 1`). "Binary successive ratios through `K`
  coefficients" is: for each `n` with `n + 1 < K`, `a_(n+1) / a_n ∈ {1, 2}`
  (a ℚ quotient, so `a_n ≠ 0` is forced); "first forbidden ratio 3" is
  `a_K / a_(K-1) = 3`.
* `N(V) = ∑_j |V_j| 2^(-j)` is `normN` on real polynomials, and `Q(q)` is
  the real evaluation of `Q` (`realPoly`). The `q`-uniform clause states
  `N(Q) < 2`, `Q(q) ≥ 55/64`, `Q(q) > 3/4` and the strict escape bound for
  every real `q` with `0 < q ≤ 1/4`. `∑_(j≥1) |Q_j| 7^(-j) < Q(0)` is
  `tailMass7`.
* Competing pairs `(C, E)` have real coefficients (the integer case is
  included), `natDegree C, natDegree E ≤ L`, `E ≠ 0`, and order-`M` contact
  `z^M ∣ E * H_M - C`. "Represents `P/Q`" is the cross relation
  `C Q = E P`, stated together with the factored form `C = J P`,
  `E = J Q` for a polynomial `J`. "After any common-factor cancellation"
  is every factorization `C = G C'`, `E = G E'` (`G = 1` is the pair
  itself); the positive root is a real `ρ > 0` with `E'(ρ) = 0` and
  `1 - 2^s ρ^r ≠ 0` for all naturals `r ≥ 1`, `s ≤ r`.
* "A nonzero scalar times a monomial times a rational divisor of a finite
  product of those binomials" is `IsBinomialDivisor`: `c z^k D` with
  `c ≠ 0` real and `D ∈ ℚ[X]` dividing in `ℚ[X]` a finite product (a list,
  with repetition) of factors `1 - 2^s z^r`, `r ≥ 1`, `s ≤ r`.
-/
import Mathlib

namespace Collatz.L754

open Polynomial

/-- `L = ⌊5M/8⌋`. -/
def degBound (M : ℕ) : ℕ := 5 * M / 8

/-- `h = ⌈(M+1)/6⌉`. -/
def blockLen (M : ℕ) : ℕ := (M + 1 + 5) / 6

/-- `p_max = ⌊(M-L-2h-3)/2⌋`. -/
def pMax (M : ℕ) : ℕ := (M - degBound M - 2 * blockLen M - 3) / 2

/-- `S = {h} ∪ {2h + j : e_j = 1}`, with `j` ranging over `0, …, p`. -/
def setS (h p : ℕ) (e : ℕ → Bool) : Set ℕ :=
  {h} ∪ {m | ∃ j, j ≤ p ∧ e j = true ∧ m = 2 * h + j}

open Classical in
/-- `1_(m ∈ S)`. -/
noncomputable def indS (h p : ℕ) (e : ℕ → Bool) (m : ℕ) : ℕ :=
  if m ∈ setS h p e then 1 else 0

/-- The transition bits `b_(2n) = 1_(n+1 ∈ S)`, `b_(2n+1) = 1 - 1_(n+1 ∈ S)`. -/
noncomputable def bit (h p : ℕ) (e : ℕ → Bool) (i : ℕ) : ℕ :=
  if i % 2 = 0 then indS h p e (i / 2 + 1) else 1 - indS h p e (i / 2 + 1)

/-- `c_0 = 1`, `c_(i+1) = 2^(b_i) c_i`. -/
noncomputable def coefSeq (h p : ℕ) (e : ℕ → Bool) : ℕ → ℤ
  | 0 => 1
  | i + 1 => 2 ^ bit h p e i * coefSeq h p e i

/-- `H_M = ∑_{i<M} c_i z^i`. -/
noncomputable def hPoly (M h p : ℕ) (e : ℕ → Bool) : ℤ[X] :=
  ∑ i ∈ Finset.range M, C (coefSeq h p e i) * X ^ i

/-- `t = 2z^2`. -/
noncomputable def tz : ℤ[X] := 2 * X ^ 2

/-- `B(t) = ∑_{j=0}^p e_j t^j` at `t = 2z^2`. -/
noncomputable def bAt (p : ℕ) (e : ℕ → Bool) : ℤ[X] :=
  ∑ j ∈ Finset.range (p + 1), if e j then tz ^ j else 0

/-- `Q = (1-t)(1-t^h B(t))`. -/
noncomputable def qPoly (h p : ℕ) (e : ℕ → Bool) : ℤ[X] :=
  (1 - tz) * (1 - tz ^ h * bAt p e)

/-- `P = (1+z)(1-t^h B(t)) + z t^(h-1)(1-t)`. -/
noncomputable def pPoly (h p : ℕ) (e : ℕ → Bool) : ℤ[X] :=
  (1 + X) * (1 - tz ^ h * bAt p e) + X * tz ^ (h - 1) * (1 - tz)

/-- An integral polynomial viewed over ℝ. -/
noncomputable def realPoly (p : ℤ[X]) : ℝ[X] := p.map (Int.castRingHom ℝ)

/-- An integral polynomial viewed over ℚ. -/
noncomputable def ratPoly (p : ℤ[X]) : ℚ[X] := p.map (Int.castRingHom ℚ)

/-- `N(V) = ∑_j |V_j| 2^(-j)`. -/
noncomputable def normN (V : ℝ[X]) : ℝ :=
  ∑ j ∈ Finset.range (V.natDegree + 1), |V.coeff j| / 2 ^ j

/-- `∑_{j≥1} |V_j| 7^(-j)`. -/
noncomputable def tailMass7 (V : ℝ[X]) : ℝ :=
  ∑ j ∈ Finset.Icc 1 V.natDegree, |V.coeff j| / 7 ^ j

/-- The `n`-th coefficient of the rational series `P/Q`. -/
noncomputable def taylorCoeff (P Q : ℤ[X]) (n : ℕ) : ℚ :=
  PowerSeries.coeff n ((ratPoly P : PowerSeries ℚ) * ((ratPoly Q : PowerSeries ℚ))⁻¹)

/-- Contact of order `M` of the pair `(C, E)` with `H`: `z^M ∣ E * H - C`. -/
def Contact (M : ℕ) (H : ℤ[X]) (C E : ℝ[X]) : Prop :=
  X ^ M ∣ E * realPoly H - C

/-- `V` is a nonzero scalar times a monomial times a rational divisor of a
finite product of factors `1 - 2^s z^r` with `r ≥ 1` and `0 ≤ s ≤ r`. -/
def IsBinomialDivisor (V : ℝ[X]) : Prop :=
  ∃ (c : ℝ) (k : ℕ) (D : ℚ[X]) (fs : List (ℕ × ℕ)), c ≠ 0 ∧
    (∀ f ∈ fs, 1 ≤ f.1 ∧ f.2 ≤ f.1) ∧
    D ∣ (fs.map fun f => (1 - 2 ^ f.2 * X ^ f.1 : ℚ[X])).prod ∧
    V = Polynomial.C c * X ^ k * D.map (algebraMap ℚ ℝ)

/-- The full claim: for every `M ≥ 288`, every `1 ≤ p ≤ p_max` and every
binary feedback block `e` with `e_0 = e_p = 1`, the row `(P, Q)` has the
stated primitivity, degrees, height, contact, Taylor-ratio profile and
relative estimates, and every competing contact pair represents `P/Q`
with a surviving positive non-binomial pole, so no denominator is a
binomial divisor. -/
def statement : Prop :=
  ∀ M : ℕ, 288 ≤ M → ∀ p : ℕ, 1 ≤ p → p ≤ pMax M →
  ∀ e : ℕ → Bool, e 0 = true → e p = true →
    IsCoprime (ratPoly (pPoly (blockLen M) p e)) (ratPoly (qPoly (blockLen M) p e)) ∧
    (∀ d : ℤ, (∀ k, d ∣ (pPoly (blockLen M) p e).coeff k) →
      (∀ k, d ∣ (qPoly (blockLen M) p e).coeff k) → IsUnit d) ∧
    (pPoly (blockLen M) p e).coeff 0 = 1 ∧ (qPoly (blockLen M) p e).coeff 0 = 1 ∧
    (pPoly (blockLen M) p e).natDegree = 2 * (blockLen M + p) + 1 ∧
    (qPoly (blockLen M) p e).natDegree = 2 * (blockLen M + p + 1) ∧
    2 * (blockLen M + p + 1) ≤ degBound M ∧
    (∀ k, |(pPoly (blockLen M) p e).coeff k| ≤ 2 ^ (blockLen M + p + 1) ∧
      |(qPoly (blockLen M) p e).coeff k| ≤ 2 ^ (blockLen M + p + 1)) ∧
    (∃ k, |(pPoly (blockLen M) p e).coeff k| = 2 ^ (blockLen M + p + 1) ∨
      |(qPoly (blockLen M) p e).coeff k| = 2 ^ (blockLen M + p + 1)) ∧
    X ^ M ∣ qPoly (blockLen M) p e * hPoly M (blockLen M) p e - pPoly (blockLen M) p e ∧
    (∀ j₀ : ℕ, 0 < j₀ → e j₀ = true → (∀ j, 0 < j → j < j₀ → e j = false) →
      (∀ n, n + 1 < 6 * blockLen M + 2 * j₀ - 1 →
        taylorCoeff (pPoly (blockLen M) p e) (qPoly (blockLen M) p e) (n + 1) /
            taylorCoeff (pPoly (blockLen M) p e) (qPoly (blockLen M) p e) n = 1 ∨
          taylorCoeff (pPoly (blockLen M) p e) (qPoly (blockLen M) p e) (n + 1) /
            taylorCoeff (pPoly (blockLen M) p e) (qPoly (blockLen M) p e) n = 2) ∧
      taylorCoeff (pPoly (blockLen M) p e) (qPoly (blockLen M) p e)
          (6 * blockLen M + 2 * j₀ - 1) /
        taylorCoeff (pPoly (blockLen M) p e) (qPoly (blockLen M) p e)
          (6 * blockLen M + 2 * j₀ - 1 - 1) = 3) ∧
    (∀ q : ℝ, 0 < q → q ≤ 1 / 4 →
      normN (realPoly (qPoly (blockLen M) p e)) < 2 ∧
      55 / 64 ≤ (realPoly (qPoly (blockLen M) p e)).eval q ∧
      3 / 4 < (realPoly (qPoly (blockLen M) p e)).eval q ∧
      normN (realPoly (qPoly (blockLen M) p e)) * (2 * q) ^ M / (1 - 2 * q) <
        |(realPoly (qPoly (blockLen M) p e)).eval q|) ∧
    tailMass7 (realPoly (qPoly (blockLen M) p e)) <
      (realPoly (qPoly (blockLen M) p e)).coeff 0 ∧
    ∀ C E : ℝ[X], C.natDegree ≤ degBound M → E.natDegree ≤ degBound M → E ≠ 0 →
      Contact M (hPoly M (blockLen M) p e) C E →
      C * realPoly (qPoly (blockLen M) p e) = E * realPoly (pPoly (blockLen M) p e) ∧
      (∃ J : ℝ[X], C = J * realPoly (pPoly (blockLen M) p e) ∧
        E = J * realPoly (qPoly (blockLen M) p e)) ∧
      ∀ G C' E' : ℝ[X], C = G * C' → E = G * E' →
        (∃ ρ : ℝ, 0 < ρ ∧ E'.eval ρ = 0 ∧
          ∀ r s : ℕ, 1 ≤ r → s ≤ r → 1 - 2 ^ s * ρ ^ r ≠ 0) ∧
        ¬ IsBinomialDivisor E'

end Collatz.L754
