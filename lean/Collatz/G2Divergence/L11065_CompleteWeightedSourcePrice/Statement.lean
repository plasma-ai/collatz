/-
Collatz/G2Divergence/L11065_CompleteWeightedSourcePrice/Statement.lean -- the
statement of claim L11065 (complete weighted price for one ordinary source).

Wiki claim: wiki/theory/g2_divergence/L11065_complete_weighted_source_price.
Statement field: Let a>b=2^t, t>=1, with a,M positive odd integers, and let
b y_(n+1)=a y_n+M e_n be one infinite positive ordinary integer path,
e_n in {0,1}. Put x=b/a, r=a/b, c=M/(a-b), and
xi=y_0+(M/a)sum_(j>=0)e_j x^j. For B=sum_(i=0)^h beta_i X^i,
set E_k=sum_i beta_i e_(k-i), S_n=sum_i beta_i y_(n-i), and
Q=max(sum_(beta_i>0)beta_i,-sum_(beta_i<0)beta_i).
If E_k=0 for h<k<ell and K=ell-h-1>=0, then b^K divides S_(h+1) and
|S_(h+1)|<=xi r^(h+1)|B(x)|+c x^K Q.
For q=a^h B(x), the sufficient price for S_(h+1)=0 is
xi a |q|/b^ell+c Q/a^K<1. The centered price is
|xi a q/b^ell-c B(1)/(2a^K)|+c ||B||_1/(2a^K)<1.
The bare inequality xi a |q|/b^ell<1 is insufficient even at an
odd-prime-selected row of the actual complete-digit source y_0=1.

Rendering notes:

* `a`, `b`, `t`, `M` are naturals with `b = 2 ^ t`, `1 ≤ t`, `b < a`,
  `Odd a`, `0 < M`, `Odd M`. The path is `y : ℕ → ℤ`, `e : ℕ → ℕ` with
  `IsPath a b M y e n` for every `n` (digits at most 1 and the affine
  recurrence, from claim L4796's vocabulary, which also supplies `polyB`,
  `convE`, `stateS`, `xiReal` and `normOne`); "positive" is `0 < y n` for
  every `n`. `x`, `r`, `c` are the reals `b / a`, `a / b`, `M / (a - b)`.
* `B` is `polyB h β` with coefficients `β 0, ..., β h` (`β : ℕ → ℤ`, only
  `i ≤ h` read); `B(x)` and `B(1)` are `Polynomial.aeval` in ℝ, and
  `‖B‖₁ = normOne h β`. `E_k = convE h β e k`, `S_n = stateS h β y n`.
* `ℓ` is a natural with `h + 1 ≤ ℓ` (this is `K = ℓ - h - 1 ≥ 0`), and
  `K` is written `ℓ - h - 1`. The vanishing `E_k = 0` for `h < k < ℓ` is
  `convE h β e k = 0`.
* `Q` is `qMax h β`: the larger of `∑_(β_i>0) β_i` and `-∑_(β_i<0) β_i`
  over `i ≤ h`, as real numbers.
* `q = a^h B(x)` is `qVal a b h β`. The bound `|S_(h+1)| ≤ ...` compares
  the real cast of `S_(h+1)`; "`b^K` divides `S_(h+1)`" is divisibility in
  ℤ. The two prices are the real inequalities as written, each implying
  `S_(h+1) = 0`.
* The last sentence is an existence claim on the actual complete-digit
  source: the unique infinite integral path for `(a, b, M) = (3, 2, 1)` with
  `y_0 = 1` (every path of these parameters is determined by `y_0`, since
  `3 y_n + e_n` must be even), positive, together with `h = 5`, `ℓ = 11`
  and `B = -2 - X + X^2 + X^3 - X^4 + 3 X^5` (the card's row), whose
  contact conditions `E_k = 0` for `5 < k < 11` hold, the order-six
  principal Hankel determinant `det (e_(i+j))_(i,j<6)` of the digits and
  `E_5 = A_5` are not divisible by the odd prime 3 (the odd-prime
  selection; the card names "the principal order-six Hankel determinant"
  without defining it, read here as that of the digit sequence), the bare
  price `ξ a |q| / b^ℓ` is below one, and nevertheless `S_6 ≠ 0`.
-/
import Mathlib
import Collatz.G2Divergence.L4796_OriginalStatePairing.Statement

namespace Collatz.L11065

open Collatz.L4796

/-- `Q = max(∑_(β_i>0) β_i, -∑_(β_i<0) β_i)`, over `i ≤ h`. -/
noncomputable def qMax (h : ℕ) (β : ℕ → ℤ) : ℝ :=
  max (∑ i ∈ (Finset.range (h + 1)).filter (fun i => 0 < β i), (β i : ℝ))
    (-∑ i ∈ (Finset.range (h + 1)).filter (fun i => β i < 0), (β i : ℝ))

/-- `q = a^h B(x)` with `x = b/a`. -/
noncomputable def qVal (a b h : ℕ) (β : ℕ → ℤ) : ℝ :=
  (a : ℝ) ^ h * Polynomial.aeval ((b : ℝ) / a) (polyB h β)

/-- Claim L11065. -/
def statement : Prop :=
  (∀ a b t M : ℕ, b = 2 ^ t → 1 ≤ t → b < a → Odd a → 0 < M → Odd M →
    ∀ (y : ℕ → ℤ) (e : ℕ → ℕ), (∀ n, IsPath a b M y e n) → (∀ n, 0 < y n) →
    ∀ (h ℓ : ℕ) (β : ℕ → ℤ), h + 1 ≤ ℓ →
      (∀ k, h < k → k < ℓ → convE h β e k = 0) →
      ((b : ℤ) ^ (ℓ - h - 1) ∣ stateS h β y (h + 1) ∧
        |(stateS h β y (h + 1) : ℝ)|
          ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1)
                * |Polynomial.aeval ((b : ℝ) / a) (polyB h β)|
            + ((M : ℝ) / (a - b)) * ((b : ℝ) / a) ^ (ℓ - h - 1) * qMax h β) ∧
      (xiReal a b M y e * a * |qVal a b h β| / (b : ℝ) ^ ℓ
          + ((M : ℝ) / (a - b)) * qMax h β / (a : ℝ) ^ (ℓ - h - 1) < 1 →
        stateS h β y (h + 1) = 0) ∧
      (|xiReal a b M y e * a * qVal a b h β / (b : ℝ) ^ ℓ
            - ((M : ℝ) / (a - b)) * Polynomial.aeval (1 : ℝ) (polyB h β)
                / (2 * (a : ℝ) ^ (ℓ - h - 1))|
          + ((M : ℝ) / (a - b)) * normOne h β / (2 * (a : ℝ) ^ (ℓ - h - 1)) < 1 →
        stateS h β y (h + 1) = 0)) ∧
  (∃ (y : ℕ → ℤ) (e : ℕ → ℕ) (β : ℕ → ℤ),
    (∀ n, IsPath 3 2 1 y e n) ∧ (∀ n, 0 < y n) ∧ y 0 = 1 ∧
    β 0 = -2 ∧ β 1 = -1 ∧ β 2 = 1 ∧ β 3 = 1 ∧ β 4 = -1 ∧ β 5 = 3 ∧
    (∀ k, 5 < k → k < 11 → convE 5 β e k = 0) ∧
    ¬ (3 : ℤ) ∣ Matrix.det (Matrix.of fun i j : Fin 6 => (e (i + j) : ℤ)) ∧
    ¬ (3 : ℤ) ∣ convE 5 β e 5 ∧
    xiReal 3 2 1 y e * 3 * |qVal 3 2 5 β| / (2 : ℝ) ^ 11 < 1 ∧
    stateS 5 β y 6 ≠ 0)

end Collatz.L11065
