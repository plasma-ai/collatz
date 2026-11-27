/-
Collatz/ModelsComputation/L9981_CoefficientProfileConditionalPrice/Statement.lean
-- the statement of claim L9981 (a literal coefficient-profile body has a paid
conditional price).

Wiki claim: wiki/theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price.
Statement field: For n>=2, M=8n, d=2n and integer Delta>=0, restrict each
integral polynomial coordinate R_k to exponents ceil(n^2-k^2/4) through
floor(n^2+nk-3k^2/4)+Delta, retaining every equation TR=0. If a nonzero actual
row has degree D and largest coordinate coefficient-l1 norm H, its original
pair at exponent E-2D+2Delta is integral, has height at most 5H
3^(E+2Delta)(8/9)^(n^2), and error valuation at least V+3n(n-1)/2. The surplus
computed using this positive height upper bound is at least
(118.5-66log2(3))n^2+(73.5-46log2(3))n+7-log2(5)-2Delta log2(3)-log2(H). Thus
Delta<=delta n^2 and log H=o(n^2) are paid if
delta<(118.5-66log2(3))/(2log2(3)). Existence of such rows with full point span
or two independent original pairs is not asserted.

Rendering notes:

* The word is any `ε : ℕ → Bool` (the card's body "applies to every binary
  word"), and `C_j`, `q`, `z`, `F_2(z)` are those of claims L4471, L9978 and
  L9979 (`prefixCount`, `qBase`, `zPoint`, `twoAdicF`); `M = 8n`, `d = 2n`,
  `E = M^2+d^2+6M-d` is `exponentE (8 * n) (2 * n)` and `V` is
  `precisionV n (8 * n)`, both from the statement module of L9978. `n >= 2`
  and `Delta : ℕ`.
* "The equations TR=0" are read as in the card's conventions: `T_{i,k} =
  Y^Φ(i-k)` for `1 <= i <= n`, `0 <= k <= d`, with `Φ(h) = binom(h,2) + C_(M+h)
  - C_M` (`phiExp`, the exponent as an integer computed with exact integer
  division `h(h-1)/2` and taken in ℕ by `Int.toNat`; the card states that all
  exponents are nonnegative, so no value is clipped), and `TR = 0` is the
  polynomial identity `∑_k Y^Φ(i-k) R_k = 0` in `ℤ[Y]` for every `1 <= i <= n`:
  every zero-one coefficient equation is retained, with no boundary projection,
  rational lift or selected-module equation added or dropped. The variable `Y`
  is `X` of `ℤ[X]`.
* The coordinate restriction is that every coefficient of `R_k` of an exponent
  outside `ceil(n^2-k^2/4) <= i <= floor(n^2+nk-3k^2/4)+Delta` is zero
  (`lowerExp`, `upperExp`: `Int.ceil` and `Int.floor` of the rational
  expressions, an integer bound against the natural exponent `i`). A row of the
  body is `R : Fin (2 * n + 1) → ℤ[X]` with `inBody ε n Delta R`; "nonzero" is
  `R ≠ 0`.
* The actual row `D` is `rowDeg R` (the largest coordinate `natDegree`) and `H`
  is `maxL1 R`, both from the statement module of L9979. "Actual row" `r =
  9^D R(8/9) ∈ ℤ^(d+1)` is read as: there is an integral `r` with `(r k : ℚ) =
  9^D * (R k)(8/9)` for every `k` (the integrality of `r` is part of what is
  asserted), and the original pair is that of `r` in the sense of claim L9978.
* The "original pair at exponent `E-2D+2Delta`" is the pair `(A, B) =
  (3^e P_r(z), 3^e Q_r(z))` with `e = E - 2D + 2Delta` an integer exponent,
  `P_r(z) = (polyP ε M d (intRow r)).eval zPoint` and `Q_r(z) = (polyQ M d
  (intRow r)).eval zPoint`. "Is integral" is `∃ a b : ℤ`, `(a : ℚ) = A` and
  `(b : ℚ) = B`. "Height" is `max(|a|, |b|)` and the bound `5H
  3^(E+2Delta)(8/9)^(n^2)` is in ℚ. "Error valuation at least `V +
  3n(n-1)/2`" is read as in L9978: `‖b F_2(z) - a‖ <= 2^(-(V + 3n(n-1)/2))` for
  the 2-adic norm (admitting the value 0), `3 * (n * (n - 1)) / 2` being an
  exact natural division.
* "The surplus computed using this positive height upper bound" is the
  precision minus the base-2 logarithm of that bound,
  `(V + 3n(n-1)/2) - log2(5 H 3^(E+2Delta)(8/9)^(n^2))`, a real number (the
  bound is positive because `H >= 1` for a nonzero row), and the claim is that
  it is at least `surplusBound n Delta H`, the displayed expression with
  `log2 = Real.logb 2`.
* "Paid" is read as in claim L9978 ("actual integer-pair surplus tending to
  infinity"): for every real `δ` below `(118.5-66log2(3))/(2log2(3))`, every
  `Delta_n : ℕ → ℕ` with `Delta_n <= δ n^2` for all large `n` and every
  `H_n : ℕ → ℝ` with `log H_n = o(n^2)` (little-o at `atTop`, `Real.log`; no
  positivity of `H_n` is assumed), the bound `surplusBound n Delta_n H_n` tends
  to `+∞`. This implies it is eventually positive.
* The last sentence ("not asserted") is a non-claim and has no content to
  state; the statement asserts no existence of rows and nothing about their span
  or independent pairs.
-/
import Collatz.ModelsComputation.L9979_NativeContentOriginalPairPrice.Statement

namespace Collatz.L9981

open Polynomial Filter Asymptotics
open Collatz.L4471 (qBase zPoint prefixCount)
open Collatz.L9978 (polyQ polyP exponentE precisionV twoAdicF intRow)
open Collatz.L9979 (rowDeg maxL1)

/-- `Φ(h) = binom(h,2) + C_(M+h) - C_M` as a natural exponent, for an integer `h`
with `M + h ≥ 0`. -/
def phiExp (ε : ℕ → Bool) (M : ℕ) (h : ℤ) : ℕ :=
  (h * (h - 1) / 2 + (prefixCount ε (M + h).toNat : ℤ) - (prefixCount ε M : ℤ)).toNat

/-- `ceil(n^2 - k^2/4)`. -/
noncomputable def lowerExp (n k : ℕ) : ℤ := ⌈(n : ℚ) ^ 2 - (k : ℚ) ^ 2 / 4⌉

/-- `floor(n^2 + nk - 3k^2/4) + Delta`. -/
noncomputable def upperExp (n k Δ : ℕ) : ℤ :=
  ⌊(n : ℚ) ^ 2 + n * k - 3 * (k : ℚ) ^ 2 / 4⌋ + Δ

/-- The body: rows `R` of `ℤ[Y]^(2n+1)` with each coordinate `R_k` supported on
the exponents `ceil(n^2-k^2/4) ≤ i ≤ floor(n^2+nk-3k^2/4)+Delta` and with every
equation `TR = 0`, `T_(i,k) = Y^Φ(i-k)`, `1 ≤ i ≤ n`, retained. -/
def inBody (ε : ℕ → Bool) (n Δ : ℕ) (R : Fin (2 * n + 1) → ℤ[X]) : Prop :=
  (∀ k : Fin (2 * n + 1), ∀ i : ℕ, (R k).coeff i ≠ 0 →
    lowerExp n k ≤ i ∧ (i : ℤ) ≤ upperExp n k Δ) ∧
  ∀ i : ℕ, 1 ≤ i → i ≤ n →
    ∑ k : Fin (2 * n + 1), X ^ phiExp ε (8 * n) ((i : ℤ) - k) * R k = 0

/-- `A = 3^e P_r(z)`, the original pair at the integer exponent `e`. -/
noncomputable def pairAtA (ε : ℕ → Bool) (M d : ℕ) (e : ℤ) (r : Fin (d + 1) → ℤ) : ℚ :=
  (3 : ℚ) ^ e * (polyP ε M d (intRow r)).eval zPoint

/-- `B = 3^e Q_r(z)`, the original pair at the integer exponent `e`. -/
noncomputable def pairAtB (M d : ℕ) (e : ℤ) (r : Fin (d + 1) → ℤ) : ℚ :=
  (3 : ℚ) ^ e * (polyQ M d (intRow r)).eval zPoint

/-- `(118.5-66log2 3)n^2+(73.5-46log2 3)n+7-log2 5-2Delta log2 3-log2 H`. -/
noncomputable def surplusBound (n Δ : ℕ) (H : ℝ) : ℝ :=
  (118.5 - 66 * Real.logb 2 3) * (n : ℝ) ^ 2 + (73.5 - 46 * Real.logb 2 3) * n + 7 -
    Real.logb 2 5 - 2 * Δ * Real.logb 2 3 - Real.logb 2 H

/-- The price of a row of the body: integrality, height, precision and surplus of
its original pair at exponent `E - 2D + 2Delta`. -/
def rowPrice : Prop :=
  ∀ (ε : ℕ → Bool) (n Δ : ℕ), 2 ≤ n → ∀ R : Fin (2 * n + 1) → ℤ[X],
    inBody ε n Δ R → R ≠ 0 →
      ∃ r : Fin (2 * n + 1) → ℤ,
        (∀ k, (r k : ℚ) = 9 ^ rowDeg R * (R k).eval₂ (Int.castRingHom ℚ) qBase) ∧
        ∃ a b : ℤ,
          (a : ℚ) = pairAtA ε (8 * n) (2 * n)
            ((exponentE (8 * n) (2 * n) : ℤ) - 2 * (rowDeg R : ℤ) + 2 * (Δ : ℤ)) r ∧
          (b : ℚ) = pairAtB (8 * n) (2 * n)
            ((exponentE (8 * n) (2 * n) : ℤ) - 2 * (rowDeg R : ℤ) + 2 * (Δ : ℤ)) r ∧
          max |(a : ℚ)| |(b : ℚ)| ≤
            5 * (maxL1 R : ℚ) * (3 : ℚ) ^ (exponentE (8 * n) (2 * n) + 2 * Δ) *
              qBase ^ (n ^ 2) ∧
          ‖((b : ℚ) : ℚ_[2]) * twoAdicF ε - ((a : ℚ) : ℚ_[2])‖ ≤
            ((2 : ℝ) ^ (precisionV n (8 * n) + 3 * (n * (n - 1)) / 2))⁻¹ ∧
          surplusBound n Δ (maxL1 R : ℝ) ≤
            ((precisionV n (8 * n) + 3 * (n * (n - 1)) / 2 : ℕ) : ℝ) -
              Real.logb 2 ((5 * (maxL1 R : ℚ) * (3 : ℚ) ^ (exponentE (8 * n) (2 * n) + 2 * Δ) *
                qBase ^ (n ^ 2) : ℚ) : ℝ)

/-- The cofinal payment: `Delta ≤ δ n^2` and `log H = o(n^2)` with
`δ < (118.5-66log2 3)/(2log2 3)` make the surplus bound tend to infinity. -/
def paid : Prop :=
  ∀ δ : ℝ, δ < (118.5 - 66 * Real.logb 2 3) / (2 * Real.logb 2 3) →
    ∀ (Δ : ℕ → ℕ) (H : ℕ → ℝ),
      (∀ᶠ n : ℕ in atTop, (Δ n : ℝ) ≤ δ * (n : ℝ) ^ 2) →
      (fun n : ℕ => Real.log (H n)) =o[atTop] (fun n : ℕ => (n : ℝ) ^ 2) →
      Tendsto (fun n : ℕ => surplusBound n (Δ n) (H n)) atTop atTop

/-- The full claim: the conditional price of every row of the body, and the
cofinal payment of the surplus bound. -/
def statement : Prop :=
  rowPrice ∧ paid

end Collatz.L9981
