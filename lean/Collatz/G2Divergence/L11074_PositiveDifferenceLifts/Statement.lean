/-
Collatz/G2Divergence/L11074_PositiveDifferenceLifts/Statement.lean -- the
statement of claim L11074 (source-positive differences and a fully paid
integer lift).

Wiki claim: wiki/theory/g2_divergence/L11074_positive_difference_lifts.
Statement field: For one positive ordinary path of L11065, integers h>=1, K>=0,
1<=p<=h, and a nonzero polynomial C with nonnegative integer coefficients,
B=(1-X^p)C of degree at most h and K contacts has strictly positive
source pairing and full price at most
xi*(a/b)^(h+1)*(1-(b/a)^p)*H/b^K+c*H/a^K, where H=sum C.
For an integer 1<=d<=h and B=(1-X)^d C of degree at most h with K
contacts, the corresponding conclusion holds when C is supported
on positive actual backward d-th source differences; its tail term is
c*2^(d-1)*H/a^K. For a normalized strictly positive rational kernel
point v on any support and a complete integer kernel basis z_j there,
rounding its basis coordinates yields a positive integer C with mass
at most 1+(sum_j ||z_j||_1)*(1+1/min v)/2, before its complete content
division. For a fixed factor, fixed lambda>=0 and epsilon>0, a mass bound
log H <= K*(log b-lambda*log(a/b)-epsilon), h/K<=lambda, along
unbounded K would contradict the nonzero ordinary integer charge.

Rendering notes:

* "A positive ordinary path of L11065" is the hypotheses of claim L11065:
  `a b t M` naturals with `b = 2 ^ t`, `1 ≤ t`, `b < a`, `Odd a`, `0 < M`,
  `Odd M`, a path `y : ℕ → ℤ`, `e : ℕ → ℕ` with `IsPath a b M y e n` for
  every `n`, and `0 < y n` for every `n`. `xi`, `a/b`, `b/a`, `c = M/(a-b)`
  are the reals `xiReal a b M y e`, `(a : ℝ) / b`, `(b : ℝ) / a`,
  `(M : ℝ) / (a - b)`. "Source pairing" is `S_(h+1)(B) = stateS h B.coeff y
  (h + 1)`.
* `B` is the integer polynomial `pFactor p * C` or `dFactor d * C`
  (`1 - X^p`, `(1 - X)^d`), its coefficient function `B.coeff` standing for
  `β` in the L11065/L4796 vocabulary (`B` has `natDegree ≤ h`, so
  `polyB h B.coeff = B`). `C` is a `Polynomial ℤ` with `C ≠ 0` and
  `0 ≤ C.coeff j` for every `j`; `H = ∑ C` is `mass C`, the sum of its
  coefficients, read in ℝ.
* "`K` contacts" is `contacts e h K B`: `E_k = convE h B.coeff e k = 0` for
  `h < k < h + K + 1`, the window `h < k < ℓ` of L11065 with
  `ℓ = h + K + 1`.
* "Full price" is the sufficient price of L11065 at `ℓ = h + K + 1`,
  `price`: `xi a |q| / b^ℓ + c Q / a^K` with `q = qVal a b h B.coeff` and
  `Q = qMax h B.coeff`.
* For `B = (1-X)^d C`, "the corresponding conclusion" is the first case's
  conclusion with the factor `1-(b/a)^p` replaced by `(1-b/a)^d` and the tail
  term `c 2^(d-1) H / a^K` the card gives; the card does not write out the
  main term, and `(1-b/a)^d` is the one `_proof.md` derives.
* "`C` is supported on positive actual backward `d`-th source differences" is
  `∀ j, C.coeff j ≠ 0 → 0 < ∑_(k ≤ d) (-1)^k binom(d,k) y_(h+1-j-k)`, the
  backward difference of the actual path `y` at the index `h + 1 - j`.
* The rounding part is stated for an arbitrary integer contact matrix `Δ`
  (`Fin n` rows, `Fin m` columns, the chosen support), so "on any support"
  is the choice of its columns. `v` is a strictly positive rational point
  with `∑ v_i = 1` and `Δ v = 0`; `z : Fin d → Fin m → ℤ` is a complete
  integer kernel basis: its members are kernel vectors, `ℤ`-linearly
  independent, and span every integer kernel vector. The statement first
  asserts that `v = ∑ α_j z_j` has a rational solution `α`, then, for every
  such `α`: `δ = min v` is any rational with `δ ≤ v_i` for all `i` and
  `δ = v_i` for some `i`; `E_i = (∑_j |z_(j,i)|)/2`; `N = ⌊max_i E_i/v_i⌋ + 1`
  is the integer with `E_i/v_i < N` for all `i` and `N - 1 ≤ E_i/v_i` for
  some `i`; "rounding `N α_j`" is every choice of integers `k_j` with
  `|k_j - N α_j| ≤ 1/2`, and `C_i = ∑_j k_j z_(j,i)`. The conclusion is that
  `C` lies in the integer kernel, is entrywise positive, and has mass
  `∑ C_i ≤ 1 + (∑_j ‖z_j‖₁)(1 + 1/δ)/2`.
* The last sentence is: for a positive ordinary path, `lam ≥ 0` and
  `eps > 0`, and each fixed factor (`1 - X^p` with `1 ≤ p`, or `(1 - X)^d`
  with the positive-difference support and `1 ≤ d`), there is a bound `K0`
  such that no `K ≥ K0` carries data `h`, `C` as above with `h / K ≤ lam`
  and `log H ≤ K (log b - lam log (a/b) - eps)`; that is, such data cannot
  occur along unbounded `K`. The contradiction the card names (a positive
  integer multiple of `b^K` below `b^K`) is the proof; the statement says the
  data is impossible.
-/
import Mathlib
import Collatz.G2Divergence.L11065_CompleteWeightedSourcePrice.Statement

namespace Collatz.L11074

open Collatz.L4796 Collatz.L11065

/-- The factor `1 - X^p`. -/
noncomputable def pFactor (p : ℕ) : Polynomial ℤ := 1 - Polynomial.X ^ p

/-- The factor `(1 - X)^d`. -/
noncomputable def dFactor (d : ℕ) : Polynomial ℤ := (1 - Polynomial.X) ^ d

/-- `K` contacts of `B` against the digits `e`: `E_k = 0` for `h < k < h + K + 1`. -/
def contacts (e : ℕ → ℕ) (h K : ℕ) (B : Polynomial ℤ) : Prop :=
  ∀ k, h < k → k < h + K + 1 → convE h B.coeff e k = 0

/-- `H = ∑ C`, the sum of the coefficients of `C`. -/
def mass (C : Polynomial ℤ) : ℤ :=
  ∑ j ∈ Finset.range (C.natDegree + 1), C.coeff j

/-- The full price `xi a |q| / b^ℓ + c Q / a^K` of L11065 at `ℓ = h + K + 1`. -/
noncomputable def price (a b M : ℕ) (y : ℕ → ℤ) (e : ℕ → ℕ) (h K : ℕ)
    (B : Polynomial ℤ) : ℝ :=
  xiReal a b M y e * a * |qVal a b h B.coeff| / (b : ℝ) ^ (h + K + 1)
    + ((M : ℝ) / (a - b)) * qMax h B.coeff / (a : ℝ) ^ K

/-- The data of the first-difference factor `1 - X^p`: `C` nonzero with
nonnegative coefficients, `B = (1 - X^p) C` of degree at most `h` with `K`
contacts. -/
def PLift (e : ℕ → ℕ) (h K p : ℕ) (C : Polynomial ℤ) : Prop :=
  1 ≤ h ∧ 1 ≤ p ∧ p ≤ h ∧ C ≠ 0 ∧ (∀ j, 0 ≤ C.coeff j) ∧
    (pFactor p * C).natDegree ≤ h ∧ contacts e h K (pFactor p * C)

/-- The data of the factor `(1 - X)^d`: as `PLift`, with `C` supported on
positive backward `d`-th differences of the path `y`. -/
def DLift (y : ℕ → ℤ) (e : ℕ → ℕ) (h K d : ℕ) (C : Polynomial ℤ) : Prop :=
  1 ≤ d ∧ d ≤ h ∧ C ≠ 0 ∧ (∀ j, 0 ≤ C.coeff j) ∧
    (dFactor d * C).natDegree ≤ h ∧ contacts e h K (dFactor d * C) ∧
    (∀ j, C.coeff j ≠ 0 →
      0 < ∑ k ∈ Finset.range (d + 1), (-1) ^ k * (d.choose k : ℤ) * y (h + 1 - j - k))

/-- Claim L11074. -/
def statement : Prop :=
  (∀ a b t M : ℕ, b = 2 ^ t → 1 ≤ t → b < a → Odd a → 0 < M → Odd M →
    ∀ (y : ℕ → ℤ) (e : ℕ → ℕ), (∀ n, IsPath a b M y e n) → (∀ n, 0 < y n) →
    (∀ (h K p : ℕ) (C : Polynomial ℤ), PLift e h K p C →
      0 < stateS h (pFactor p * C).coeff y (h + 1) ∧
      price a b M y e h K (pFactor p * C)
        ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1) * (1 - ((b : ℝ) / a) ^ p)
              * (mass C : ℝ) / (b : ℝ) ^ K
          + ((M : ℝ) / (a - b)) * (mass C : ℝ) / (a : ℝ) ^ K) ∧
    (∀ (h K d : ℕ) (C : Polynomial ℤ), DLift y e h K d C →
      0 < stateS h (dFactor d * C).coeff y (h + 1) ∧
      price a b M y e h K (dFactor d * C)
        ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (h + 1) * (1 - (b : ℝ) / a) ^ d
              * (mass C : ℝ) / (b : ℝ) ^ K
          + ((M : ℝ) / (a - b)) * 2 ^ (d - 1) * (mass C : ℝ) / (a : ℝ) ^ K)) ∧
  (∀ (n m d : ℕ) (Δ : Matrix (Fin n) (Fin m) ℤ) (z : Fin d → Fin m → ℤ)
      (v : Fin m → ℚ),
    (∀ i, 0 < v i) → ∑ i, v i = 1 → (Δ.map (Int.cast : ℤ → ℚ)).mulVec v = 0 →
    (∀ j, Δ.mulVec (z j) = 0) → LinearIndependent ℤ z →
    (∀ w : Fin m → ℤ, Δ.mulVec w = 0 → w ∈ Submodule.span ℤ (Set.range z)) →
    (∃ α : Fin d → ℚ, ∀ i, v i = ∑ j, α j * z j i) ∧
    ∀ α : Fin d → ℚ, (∀ i, v i = ∑ j, α j * z j i) →
    ∀ (δ : ℚ) (N : ℤ), (∀ i, δ ≤ v i) → (∃ i, v i = δ) →
      (∀ i, (∑ j, |(z j i : ℚ)|) / 2 / v i < N) →
      (∃ i, (N : ℚ) - 1 ≤ (∑ j, |(z j i : ℚ)|) / 2 / v i) →
      ∀ k : Fin d → ℤ, (∀ j, |(k j : ℚ) - N * α j| ≤ 1 / 2) →
        Δ.mulVec (fun i => ∑ j, k j * z j i) = 0 ∧
        (∀ i, 0 < ∑ j, k j * z j i) ∧
        ((∑ i, ∑ j, k j * z j i : ℤ) : ℚ)
          ≤ 1 + ((∑ j, ∑ i, |z j i| : ℤ) : ℚ) * (1 + 1 / δ) / 2) ∧
  (∀ a b t M : ℕ, b = 2 ^ t → 1 ≤ t → b < a → Odd a → 0 < M → Odd M →
    ∀ (y : ℕ → ℤ) (e : ℕ → ℕ), (∀ n, IsPath a b M y e n) → (∀ n, 0 < y n) →
    ∀ lam eps : ℝ, 0 ≤ lam → 0 < eps →
    (∀ p : ℕ, 1 ≤ p → ∃ K0 : ℕ, ∀ K : ℕ, K0 ≤ K →
      ∀ (h : ℕ) (C : Polynomial ℤ), PLift e h K p C → (h : ℝ) / K ≤ lam →
        Real.log (mass C : ℝ)
            ≤ K * (Real.log b - lam * Real.log ((a : ℝ) / b) - eps) → False) ∧
    (∀ d : ℕ, 1 ≤ d → ∃ K0 : ℕ, ∀ K : ℕ, K0 ≤ K →
      ∀ (h : ℕ) (C : Polynomial ℤ), DLift y e h K d C → (h : ℝ) / K ≤ lam →
        Real.log (mass C : ℝ)
            ≤ K * (Real.log b - lam * Real.log ((a : ℝ) / b) - eps) → False))

end Collatz.L11074
