/-
Collatz/ModelsComputation/L4470_UniformRectangularCertificate/Statement.lean -- the
statement of claim L4470 (uniform rectangular certificates with nonzero evaluation).

Wiki claim: wiki/theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate.
Statement field: For every infinite binary sequence epsilon, put C_j=sum_{i<j} epsilon_i,
q=8/9, z=128/243 and F(X)=sum_{j>=0} q^(j*(j-1)/2+C_j)*X^j.
For n>=1 put M=8n, d=2n, E=68n^2+46n, V=120n^2+75n+7,
S_n=(7n^3+3n^2+2n)/6, and B_n=((2n+1)^n*3^(2S_n))^(1/(n+1)).
For every integral r=(r_0,...,r_d) with Q(X)=sum r_k*q^(kM)*X^k,
P=[QF]_(degree<=M), and ord_0(QF-P)>=M+n+1, the numbers
A=3^E*P(z), B=3^E*Q(z) are integers, max(abs(A),abs(B))<=5*||r||_infinity*3^E,
and v2(B*F(z)-A)>=V at the two-adic place, allowing infinite valuation.
There exists such an r with 0<||r||_infinity<=B_n and Q(z) nonzero.
Moreover V-log2(5*B_n*3^E)>8n^2+2n. Dividing the full evaluated gcd of a nonzero pair
cannot decrease this precision-minus-log-height saving.

Rendering notes:

* The binary sequence is `ε : ℕ → Bool` (`true` is the bit 1), and
  `C_j = prefixCount ε j` sums `(ε i).toNat` over `i < j`. The exponent
  `j*(j-1)/2` is ℕ division, exact since `j*(j-1)` is even.
* `F` is the formal power series `seriesF ε` over ℚ with coefficients
  `coeffA ε j = q^(j*(j-1)/2+C_j)`; `QF` is a product of formal power
  series, with the polynomial coerced.
* `M = 8n`, `d = 2n`, `E = expE n`, `V = precV n` are written out; the
  integral vector is `r : Fin (2n+1) → ℤ` with `r_k = r k`, `Q = polyQ n r`
  and `P = polyP ε n r`. `[QF]_(degree<=M)` is `PowerSeries.trunc (M+1)`;
  `ord_0` is `PowerSeries.order` (valued in `ℕ∞`, with `ord_0 0 = ⊤`), and
  the hypothesis on `r` is `IsCertificate ε n r`.
* `||r||_infinity` is `supNorm r`, the largest `|r_k|` (a natural number).
* `S_n` is the real number `(7n^3+3n^2+2n)/6`, and `B_n = heightB n` is the
  real power `(...)^(1/(n+1))` (`Real.rpow`), with `3^(2S_n)` a real power.
* "are integers" is: there are integers `A`, `B` whose rational casts are
  `3^E*P(z)` and `3^E*Q(z)`; the height bound is stated for these.
* `F(z)` "at the two-adic place" is the sum in `ℚ_[2]` of the rational terms
  `q^(j*(j-1)/2+C_j) z^j` (`valueF2 ε`, a `tsum`); the part `summableF2`
  states that this series is summable in `ℚ_[2]`, so `valueF2 ε` is its
  genuine sum. "v2(x) >= V, allowing infinite valuation" is
  `‖x‖ ≤ 2^(-V)` for the 2-adic norm, which holds at `x = 0` and is
  equivalent to `v2(x) ≥ V` otherwise.
* "There exists such an r" is: an `r` satisfying `IsCertificate`, with
  `0 < supNorm r`, `supNorm r ≤ B_n` in ℝ, and `Q(z) ≠ 0`.
* `log2` is `Real.logb 2`, and the saving inequality is stated in ℝ for
  every `n ≥ 1`.
* "Dividing the full evaluated gcd of a nonzero pair cannot decrease this
  precision-minus-log-height saving" is read for the certificates of the
  existence part: for every `r` satisfying `IsCertificate` with
  `supNorm r ≤ B_n` and its pair `(A, B) ≠ (0, 0)`, with `g = gcd(A, B)`,
  `g` is positive and divides both, the divided pair has height at most
  `5 B_n 3^E / g`, the divided error `(B/g) F(z) - A/g` has 2-adic
  valuation at least `V - v2(g)`, and this new precision minus `log2` of
  the new height bound is at least `V - log2(5 B_n 3^E)`.
-/
import Mathlib

namespace Collatz.L4470

open Polynomial

/-- `q = 8/9`. -/
def qBase : ℚ := 8 / 9

/-- `z = 128/243`. -/
def zPoint : ℚ := 128 / 243

/-- `C_j = ∑_{i<j} ε_i`. -/
def prefixCount (ε : ℕ → Bool) (j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range j, (ε i).toNat

/-- The coefficient `q^(j*(j-1)/2 + C_j)` of `X^j` in `F`. -/
def coeffA (ε : ℕ → Bool) (j : ℕ) : ℚ :=
  qBase ^ (j * (j - 1) / 2 + prefixCount ε j)

/-- `F(X) = ∑_{j≥0} q^(j*(j-1)/2 + C_j) X^j`, a formal power series over ℚ. -/
noncomputable def seriesF (ε : ℕ → Bool) : PowerSeries ℚ :=
  PowerSeries.mk (coeffA ε)

/-- `Q = ∑_{k=0}^{d} r_k q^(kM) X^k` with `M = 8n` and `d = 2n`, for an
integral vector `r`. -/
noncomputable def polyQ (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℚ[X] :=
  ∑ k : Fin (2 * n + 1), C ((r k : ℚ) * qBase ^ ((k : ℕ) * (8 * n))) * X ^ (k : ℕ)

/-- `P = [QF]_(degree ≤ M)`, the truncation keeping degrees `≤ M = 8n`. -/
noncomputable def polyP (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : ℚ[X] :=
  PowerSeries.trunc (8 * n + 1) ((polyQ n r : PowerSeries ℚ) * seriesF ε)

/-- The hypothesis on `r`: `ord_0(QF - P) ≥ M + n + 1`. -/
def IsCertificate (ε : ℕ → Bool) (n : ℕ) (r : Fin (2 * n + 1) → ℤ) : Prop :=
  ((8 * n + n + 1 : ℕ) : ℕ∞) ≤
    ((polyQ n r : PowerSeries ℚ) * seriesF ε - (polyP ε n r : PowerSeries ℚ)).order

/-- `||r||_∞`, the largest absolute value of a coordinate. -/
def supNorm {m : ℕ} (r : Fin m → ℤ) : ℕ :=
  Finset.univ.sup fun k => (r k).natAbs

/-- `E = 68n^2 + 46n`. -/
def expE (n : ℕ) : ℕ := 68 * n ^ 2 + 46 * n

/-- `V = 120n^2 + 75n + 7`. -/
def precV (n : ℕ) : ℕ := 120 * n ^ 2 + 75 * n + 7

/-- `S_n = (7n^3 + 3n^2 + 2n)/6`, a real number. -/
noncomputable def sumS (n : ℕ) : ℝ := (7 * (n : ℝ) ^ 3 + 3 * (n : ℝ) ^ 2 + 2 * n) / 6

/-- `B_n = ((2n+1)^n * 3^(2 S_n))^(1/(n+1))`, real powers. -/
noncomputable def heightB (n : ℕ) : ℝ :=
  ((2 * (n : ℝ) + 1) ^ n * (3 : ℝ) ^ (2 * sumS n)) ^ ((1 : ℝ) / ((n : ℝ) + 1))

/-- The terms `q^(j*(j-1)/2 + C_j) z^j` of `F(z)`, in `ℚ_[2]`. -/
noncomputable def termF2 (ε : ℕ → Bool) (j : ℕ) : ℚ_[2] :=
  ((coeffA ε j * zPoint ^ j : ℚ) : ℚ_[2])

/-- `F(z)` at the two-adic place: the sum of its terms in `ℚ_[2]`. -/
noncomputable def valueF2 (ε : ℕ → Bool) : ℚ_[2] :=
  ∑' j, termF2 ε j

/-- `F(z)` converges at the two-adic place. -/
def summableF2 (ε : ℕ → Bool) : Prop :=
  Summable (termF2 ε)

/-- "For every integral r ... with ord_0(QF-P) >= M+n+1, the numbers
A = 3^E P(z), B = 3^E Q(z) are integers, max(|A|,|B|) <= 5 ||r|| 3^E, and
v2(B F(z) - A) >= V, allowing infinite valuation". -/
def certifiedPair (ε : ℕ → Bool) : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ r : Fin (2 * n + 1) → ℤ, IsCertificate ε n r →
    ∃ A B : ℤ, (A : ℚ) = 3 ^ expE n * (polyP ε n r).eval zPoint ∧
      (B : ℚ) = 3 ^ expE n * (polyQ n r).eval zPoint ∧
      max |A| |B| ≤ 5 * (supNorm r : ℤ) * 3 ^ expE n ∧
      ‖(B : ℚ_[2]) * valueF2 ε - (A : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-(precV n : ℤ))

/-- "There exists such an r with 0 < ||r||_∞ <= B_n and Q(z) nonzero". -/
def shortNonzero (ε : ℕ → Bool) : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∃ r : Fin (2 * n + 1) → ℤ, IsCertificate ε n r ∧
    0 < supNorm r ∧ (supNorm r : ℝ) ≤ heightB n ∧ (polyQ n r).eval zPoint ≠ 0

/-- "V - log2(5 B_n 3^E) > 8n^2 + 2n". -/
def savingBound : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    (precV n : ℝ) - Real.logb 2 (5 * heightB n * 3 ^ expE n) > 8 * (n : ℝ) ^ 2 + 2 * n

/-- "Dividing the full evaluated gcd of a nonzero pair cannot decrease this
precision-minus-log-height saving". -/
def gcdSaving (ε : ℕ → Bool) : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ r : Fin (2 * n + 1) → ℤ, IsCertificate ε n r →
    (supNorm r : ℝ) ≤ heightB n →
    ∀ A B : ℤ, (A : ℚ) = 3 ^ expE n * (polyP ε n r).eval zPoint →
      (B : ℚ) = 3 ^ expE n * (polyQ n r).eval zPoint → (A ≠ 0 ∨ B ≠ 0) →
      ∀ g : ℕ, g = Int.gcd A B →
        0 < g ∧ (g : ℤ) ∣ A ∧ (g : ℤ) ∣ B ∧
        ((max |A / g| |B / g| : ℤ) : ℝ) ≤ 5 * heightB n * 3 ^ expE n / g ∧
        ‖((B / g : ℤ) : ℚ_[2]) * valueF2 ε - ((A / g : ℤ) : ℚ_[2])‖ ≤
          (2 : ℝ) ^ (-((precV n : ℤ) - padicValNat 2 g)) ∧
        (precV n : ℝ) - Real.logb 2 (5 * heightB n * 3 ^ expE n) ≤
          ((precV n : ℝ) - padicValNat 2 g) - Real.logb 2 (5 * heightB n * 3 ^ expE n / g)

/-- The full claim: for every binary sequence, two-adic convergence of
`F(z)`, the certified pair bounds, a short certificate with `Q(z) ≠ 0`, the
saving inequality, and its preservation under gcd division. -/
def statement : Prop :=
  ∀ ε : ℕ → Bool, summableF2 ε ∧ certifiedPair ε ∧ shortNonzero ε ∧ savingBound ∧
    gcdSaving ε

end Collatz.L4470
