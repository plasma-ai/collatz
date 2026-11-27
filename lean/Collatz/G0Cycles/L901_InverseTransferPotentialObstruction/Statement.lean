/-
Collatz/G0Cycles/L901_InverseTransferPotentialObstruction/Statement.lean --
the statement of claim L901 (inverse-transfer potential obstruction).

Wiki claim: wiki/theory/g0_cycles/L901_inverse_transfer_potential_obstruction.
Statement field: For 0<p<1 let b=1-p, sigma=-log_2(b), and define on positive
odd integers (P_p V)(n)=sum_{a>=1, 3 divides 2^a n-1}
3p b^(a-1) V((2^a n-1)/3). Let M>=1 be an integer,
c_0,...,c_(M-1)>0, s real, and let a finite list of distinct
rational numbers rho_j with denominator prime to 3 contain no
positive odd integer. For d_j,tau_j>0 put
V(n)=(n+1)^s c_(n mod M)(1+sum_j d_j 3^(tau_j v_3(n-rho_j))),
allowing the list to be empty. If a finite lambda>0 satisfies
P_p V(n)<=lambda V(n) for every positive odd n, then the list
does not contain -1, s<sigma, and
lambda>3p(2/3)^sigma=3^beta(p), where
beta(p)=1+log_3(p)+(log_2(3)-1)log_3(1-p).
For p=1/(log_2(3)+1/(600000 ln(2))) and
alpha=1-h_2(p)/(p log_2(3)), one has
beta(p)-alpha=-ln(1-p)/(600000 ln(2) ln(3))>0.

Rendering notes:

* "Positive odd" is `Odd` on ℕ, which forces positivity. The operator
  `transfer p V n` is `(P_p V)(n)`: a sum of nonnegative terms read as
  a `tsum` in `[0, ∞]`, over the `a ≥ 1` with `3 ∣ 2^a n - 1`, with the
  exact quotient `(2^a n - 1) / 3` as child, so an infinite sum is `⊤`
  and the hypothesized bound `transfer p V n ≤ ENNReal.ofReal (λ V(n))`
  then fails, as the card's scope paragraph states. `b^(a-1)` is a
  natural power of `1 - p`.
* `V` is `potential M c s ρ d τ : ℕ → ℝ`; it is only ever evaluated at
  positive odd integers (the inputs `n` and their children). The
  coefficients `c_0, ..., c_(M-1)` are `c : ℕ → ℝ` read at `n % M`,
  with `0 < c r` for every `r < M`; values of `c` at `r ≥ M` never
  enter `V`.
* The finite list of distinct poles is `ρ : Fin J → ℚ` with
  `Function.Injective ρ`; `J = 0` is the empty list. "Denominator prime
  to 3" is `Nat.Coprime (ρ j).den 3`; "contains no positive odd integer"
  is `ρ j ≠ m` for every odd `m : ℕ`; "the list does not contain -1"
  is `ρ j ≠ -1` for every `j`. The weights are `d τ : Fin J → ℝ`, all
  positive.
* `v_3` is `padicValRat 3`, the exponent of three in a nonzero rational;
  every `n - ρ_j` it is applied to is nonzero because no pole is a
  positive odd integer. `3^(tau_j v_3(...))` and `(n+1)^s` are
  `Real.rpow`.
* `log_2` and `log_3` are `Real.logb 2` and `Real.logb 3`, `ln` is
  `Real.log`; `h_2` is the binary entropy in bits,
  `h_2(p) = -p log_2 p - (1-p) log_2 (1-p)`.
* The identity `3p(2/3)^sigma = 3^beta(p)` is stated as its own part
  for every `0 < p < 1` (`thresholdIdentity`), so the conclusion of the
  obstruction is `3 * p * (2/3)^sigma < λ`. "Finite lambda" is a real
  `λ`.
-/
import Mathlib

namespace Collatz.L901

open scoped ENNReal

/-- `sigma = -log_2(b)` with `b = 1 - p`. -/
noncomputable def sigma (p : ℝ) : ℝ :=
  -Real.logb 2 (1 - p)

/-- `beta(p) = 1 + log_3(p) + (log_2(3) - 1) log_3(1 - p)`. -/
noncomputable def beta (p : ℝ) : ℝ :=
  1 + Real.logb 3 p + (Real.logb 2 3 - 1) * Real.logb 3 (1 - p)

/-- `(P_p V)(n) = sum_{a>=1, 3 | 2^a n - 1} 3p b^(a-1) V((2^a n - 1)/3)`,
a sum of nonnegative terms in `[0, ∞]`. -/
noncomputable def transfer (p : ℝ) (V : ℕ → ℝ) (n : ℕ) : ℝ≥0∞ :=
  ∑' a : ℕ, if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then
    ENNReal.ofReal (3 * p * (1 - p) ^ (a - 1) * V ((2 ^ a * n - 1) / 3)) else 0

/-- `V(n) = (n+1)^s c_(n mod M) (1 + sum_j d_j 3^(tau_j v_3(n - rho_j)))`. -/
noncomputable def potential (M : ℕ) (c : ℕ → ℝ) (s : ℝ) {J : ℕ} (ρ : Fin J → ℚ)
    (d τ : Fin J → ℝ) (n : ℕ) : ℝ :=
  ((n : ℝ) + 1) ^ s * c (n % M) *
    (1 + ∑ j, d j * (3 : ℝ) ^ (τ j * (padicValRat 3 ((n : ℚ) - ρ j) : ℝ)))

/-- "If a finite lambda>0 satisfies P_p V(n)<=lambda V(n) for every
positive odd n, then the list does not contain -1, s<sigma, and
lambda>3p(2/3)^sigma", for every certificate of the stated class. -/
def obstruction : Prop :=
  ∀ p : ℝ, 0 < p → p < 1 →
    ∀ M : ℕ, 1 ≤ M → ∀ c : ℕ → ℝ, (∀ r < M, 0 < c r) →
    ∀ s : ℝ, ∀ J : ℕ, ∀ ρ : Fin J → ℚ, Function.Injective ρ →
      (∀ j, Nat.Coprime (ρ j).den 3) → (∀ j, ∀ m : ℕ, Odd m → ρ j ≠ m) →
    ∀ d τ : Fin J → ℝ, (∀ j, 0 < d j) → (∀ j, 0 < τ j) →
    ∀ lam : ℝ, 0 < lam →
      (∀ n : ℕ, Odd n →
        transfer p (potential M c s ρ d τ) n ≤
          ENNReal.ofReal (lam * potential M c s ρ d τ n)) →
      (∀ j, ρ j ≠ -1) ∧ s < sigma p ∧ 3 * p * (2 / 3 : ℝ) ^ sigma p < lam

/-- "3p(2/3)^sigma=3^beta(p)" for every `0 < p < 1`. -/
def thresholdIdentity : Prop :=
  ∀ p : ℝ, 0 < p → p < 1 → 3 * p * (2 / 3 : ℝ) ^ sigma p = (3 : ℝ) ^ beta p

/-- The binary entropy in bits, `h_2(p) = -p log_2 p - (1-p) log_2 (1-p)`. -/
noncomputable def h2 (p : ℝ) : ℝ :=
  -p * Real.logb 2 p - (1 - p) * Real.logb 2 (1 - p)

/-- `p = 1/(log_2(3) + 1/(600000 ln(2)))`. -/
noncomputable def pStar : ℝ :=
  1 / (Real.logb 2 3 + 1 / (600000 * Real.log 2))

/-- `alpha = 1 - h_2(p)/(p log_2(3))`. -/
noncomputable def alpha (p : ℝ) : ℝ :=
  1 - h2 p / (p * Real.logb 2 3)

/-- "For p=1/(log_2(3)+1/(600000 ln(2))) and alpha=1-h_2(p)/(p log_2(3)),
one has beta(p)-alpha=-ln(1-p)/(600000 ln(2) ln(3))>0". -/
def exponentGap : Prop :=
  beta pStar - alpha pStar =
      -Real.log (1 - pStar) / (600000 * Real.log 2 * Real.log 3) ∧
    0 < -Real.log (1 - pStar) / (600000 * Real.log 2 * Real.log 3)

/-- The full claim: the obstruction for the residue/pole certificate
class, the threshold identity, and the exponent gap at the stated `p`. -/
def statement : Prop :=
  obstruction ∧ thresholdIdentity ∧ exponentGap

end Collatz.L901
