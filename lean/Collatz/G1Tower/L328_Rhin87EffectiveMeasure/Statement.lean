/-
Collatz/G1Tower/L328_Rhin87EffectiveMeasure/Statement.lean -- the statement
of claim L328 (the anchored depth law, EIM(14.3, 360, 1) for log2(3)).

Wiki claim: wiki/theory/g1_tower/L328_rhin87_effective_measure.
Statement field: The named effective irrationality measure for L3 = log2(3): for ALL
integers p and ALL integers q >= 1,
|log2(3) - p/q| > 1 / (360 * q^(143/10)),
i.e. EIM(mu, kappa, q0) = (14.3, 360, 1) -- TWO-SIDED, STRICT,
EFFECTIVE (every constant explicit), no exceptional q. Exactness
convention: 14.3 = 143/10, and x^(14.3) is the positive real t with
t^10 = x^143, so every verification comparison is a 10th-power
exact-rational comparison; no floats anywhere in the chain. Derived
from Rhin's 1987 Proposition (p. 160: for rational integers u0, u1,
u2 with H = max(|u1|, |u2|) >= 2,
|u0 + u1 ln 2 + u2 ln 3| >= H^(-13.3)) via the certified window
79/50 < log2(3) < 8/5 with strict 1/205 floors: Case A (outside the
window, including all p <= 0 and all q = 1) never uses Rhin and
closes by 1/205 > 1/(360 q^(14.3)); Case B (inside the window) has
H = p >= 2 with (u0, u1, u2) = (0, -p, q), and closes via the
certified kappa bracket (8/5)^133 * ln2_hi^10 < 360^10.
CF-denominator control form (equivalent consumption interface):
the continued-fraction denominators of log2(3) satisfy
q_(k+1) < 360 * q_k^(133/10) for all k >= 0 -- from the measure
against the Dirichlet bracket |log2(3) - p_k/q_k| < 1/(q_k q_(k+1)).
Consumption (the G1 u=1 lane / door G2'-Z): under the u=1
depth-reduction formula, kill at log2 X_f > (133/10) log2 O +
log2 360 + log2(N + 2) + 53/100; at N = O = 10^6 the right side is
certified to lie in (294.03, 294.05), so any X_f >= 2^295
comfortably kills. [map: none consumed -- pure diophantine
approximation; the consumption line is stated for the G1 u=1 lane,
whose own provenance rides with the reduction, not with this claim]

Rendering notes:

* `L3` is `Real.logb 2 3 = log 3 / log 2`. Integers `p`, `q` are `ℤ`;
  `p/q` is real division of the casts.
* `x^(14.3)` and `x^(133/10)` are `Real.rpow` with exponents
  `143/10` and `133/10`; for `x > 0` this is the positive real `t`
  with `t^10 = x^143` (resp. `x^133`) of the exactness convention.
* `EIM mu kappa q0` reads "for all integers p and all integers
  q >= q0, |L3 - p/q| > 1/(kappa * q^mu)"; the measure part is
  `EIM (143/10) 360 1`. Two-sidedness and strictness are the absolute
  value and the strict inequality; "effective" is the explicit
  constants.
* Rhin's Proposition is the card's route, not an asserted part: the
  statement asserts the measure it derives. The Lean proof does not
  assume the Proposition; it proves the measure from a Pade
  construction on [2,3] and [3,4] (Proof.lean). The named intermediate
  facts of the route are stated as parts: the certified window with
  its strict 1/205 floors (`window`); Case A, outside the open window
  (79/50, 8/5) (`caseA`), with its two inequalities and the
  inclusion of every `p <= 0` and every `q = 1` (`caseAScope`);
  Case B's height check, `H = max(|-p|, |q|) = p >= 2` inside the
  window (`caseB`); and the kappa bracket, read as the existence of
  a rational `ln2_hi > ln 2` with `(8/5)^133 * ln2_hi^10 < 360^10`
  (`kappaBracket`).
* The CF-denominator control is stated for the denominators
  `(GenContFract.of L3).dens k` of Mathlib's continued fraction of
  `L3`, for every `k : ℕ` (`k >= 0`). The Dirichlet bracket is the
  route of that part, not a separate part; "equivalent consumption
  interface" is read as the forward implication (the card's
  standing reads it so).
* Consumption: the u=1 depth-reduction formula is the G1 lane's,
  consumed as conditional arithmetic; the part states the certified
  arithmetic -- the right side `consumptionRHS N O` at
  `N = O = 10^6` lies in (294.03, 294.05) (decimals as the rationals
  29403/100 and 29405/100), and every real `X_f >= 2^295` satisfies
  `log2 X_f > consumptionRHS 10^6 10^6`.
-/
import Mathlib

namespace Collatz.L328

/-- `L3 = log2(3)`. -/
noncomputable def L3 : ℝ := Real.logb 2 3

/-- `EIM(mu, kappa, q0)`: for all integers `p` and all integers
`q >= q0`, `|L3 - p/q| > 1/(kappa * q^mu)`. -/
def EIM (μ κ : ℝ) (q0 : ℤ) : Prop :=
  ∀ p q : ℤ, q0 ≤ q → 1 / (κ * (q : ℝ) ^ μ) < |L3 - (p : ℝ) / q|

/-- The named effective irrationality measure `EIM(14.3, 360, 1)`. -/
def measure : Prop :=
  EIM (143 / 10) 360 1

/-- The certified window `79/50 < log2(3) < 8/5` with strict `1/205`
floors: `L3 - 79/50 > 1/205` and `8/5 - L3 > 1/205`. -/
def window : Prop :=
  1 / 205 < L3 - 79 / 50 ∧ 1 / 205 < 8 / 5 - L3

/-- Case A: for `p/q` outside the open window `(79/50, 8/5)`,
`|L3 - p/q| > 1/205 > 1/(360 q^(14.3))`. -/
def caseA : Prop :=
  ∀ p q : ℤ, 1 ≤ q → ¬ ((79 / 50 : ℝ) < (p : ℝ) / q ∧ (p : ℝ) / q < 8 / 5) →
    1 / 205 < |L3 - (p : ℝ) / q| ∧ 1 / (360 * (q : ℝ) ^ (143 / 10 : ℝ)) < 1 / 205

/-- Case A includes every `p <= 0` and every `q = 1`: such `p/q` lie
outside the open window. -/
def caseAScope : Prop :=
  ∀ p q : ℤ, 1 ≤ q → (p ≤ 0 ∨ q = 1) →
    ¬ ((79 / 50 : ℝ) < (p : ℝ) / q ∧ (p : ℝ) / q < 8 / 5)

/-- Case B's hypothesis check: inside the window, the triple
`(u0, u1, u2) = (0, -p, q)` has `H = max(|u1|, |u2|) = p >= 2`. -/
def caseB : Prop :=
  ∀ p q : ℤ, 1 ≤ q → (79 / 50 : ℝ) < (p : ℝ) / q → (p : ℝ) / q < 8 / 5 →
    max |(-p)| |q| = p ∧ 2 ≤ p

/-- The certified kappa bracket: a rational upper bracket `ln2_hi` of
`ln 2` with `(8/5)^133 * ln2_hi^10 < 360^10`. -/
def kappaBracket : Prop :=
  ∃ ln2_hi : ℚ, Real.log 2 < ln2_hi ∧ (8 / 5 : ℚ) ^ 133 * ln2_hi ^ 10 < 360 ^ 10

/-- The CF-denominator control form: the continued-fraction
denominators `q_k` of `L3` satisfy `q_(k+1) < 360 * q_k^(133/10)` for
all `k >= 0`. -/
def cfControl : Prop :=
  ∀ k : ℕ, (GenContFract.of L3).dens (k + 1) <
    360 * ((GenContFract.of L3).dens k) ^ (133 / 10 : ℝ)

/-- The right side of the u=1 kill line,
`(133/10) log2 O + log2 360 + log2(N + 2) + 53/100`. -/
noncomputable def consumptionRHS (N O : ℝ) : ℝ :=
  133 / 10 * Real.logb 2 O + Real.logb 2 360 + Real.logb 2 (N + 2) + 53 / 100

/-- The consumption arithmetic: at `N = O = 10^6` the right side lies
in `(294.03, 294.05)`, and every `X_f >= 2^295` clears it. -/
def consumption : Prop :=
  (29403 / 100 : ℝ) < consumptionRHS (10 ^ 6) (10 ^ 6) ∧
    consumptionRHS (10 ^ 6) (10 ^ 6) < 29405 / 100 ∧
    ∀ X : ℝ, 2 ^ 295 ≤ X → consumptionRHS (10 ^ 6) (10 ^ 6) < Real.logb 2 X

/-- The full claim: the measure `EIM(14.3, 360, 1)`, the certified
window and the two cases of its route, the kappa bracket, the
CF-denominator control form, and the consumption arithmetic. -/
def statement : Prop :=
  measure ∧ window ∧ caseA ∧ caseAScope ∧ caseB ∧ kappaBracket ∧ cfControl ∧
    consumption

end Collatz.L328
