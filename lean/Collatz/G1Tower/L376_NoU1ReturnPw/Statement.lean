/-
Collatz/G1Tower/L376_NoU1ReturnPw/Statement.lean -- the statement of claim L376
(THEOREM NO-U1-RETURN-PW, the u = 1 gate leg).

Wiki claim: wiki/theory/g1_tower/L376_no_u1_return_pw.
Statement field: Anchor convention on the shortcut map T (T(x) = (3x+1)/2 for odd
x, x/2 for even): an anchor is an odd point x with depth
d = v_2(x+1) and mantissa m = (x+1)/2^d (odd); a u = 1
(mantissa-return) anchor pair A -> B is a segment
x_0 -> ... -> x_N with N >= 1, both ends anchors and m_B = m_A,
O odd steps, E = N - O even steps, every segment value
>= X_f >= 1. Let
L3 = log2(3) with continued-fraction convergents p_k/q_k, and let
Q_57 = q_217 - 1 (107 digits, > 10^100). THEOREM NO-U1-RETURN-PW:
E >= 1 always, and (a) [fenced clause — elementary, no
transcendence input] if O <= Q_57 then log2 X_f < log2 O +
log2 57 + log2 E + 53/100 <= log2 O + log2 57 + log2(N+2) +
53/100; (b) [far clause, all O, consuming the L328 depth law
eim(14.3, 360, 1)] log2 X_f < (133/10) log2 O + log2 360 +
log2(N+2) + 53/100. kappa = 57 is integer-optimal below the
fence: 56 fails at q_13 = 190537. Coverage (contrapositive of
(a)): on any orbit whose values all exceed 2^F, every u = 1
return with O <= Q_57 and O(N+2) < 2^{F-53/100}/57 (E-form:
O E < 2^F ln2/57, strictly wider) is impossible. Benchmark
N = O = 10^6: threshold in (46.2259, 46.2261) — kill at
X_f >= 2^47, against 2^295 under clause (b) alone. [map: T]

Rendering notes:

* `T` is the corpus shortcut map `collatzT`. A segment is `x : ℕ → ℕ` read
  on `0, ..., N` with `x (i+1) = T (x i)` for `i < N`; values past `N` are
  ignored. The depth is `padicValNat 2 (x+1)` and the mantissa
  `(x+1) / 2^depth` (ℕ division, exact); oddness of the mantissa is a fact
  of the convention, not a hypothesis. Both ends are anchors: `x 0` and
  `x N` odd.
* `O` (`oddSteps`) counts the `i < N` with `x i` odd -- the step out of
  `x i` is then the odd branch -- and `E = N - O` (`evenSteps`).
* `X_f` is a real number (an integer floor is a special case), with
  `1 ≤ X_f` and `X_f ≤ x i` for every `i ≤ N` (`IsU1Return`).
* `log2` is `Real.logb 2`; `L3` is `Real.logb 2 3`. The convergent
  denominators `q_k` are Mathlib's `(GenContFract.of L3).dens k` (so
  `q_0 = 1`, `q_1 = a_1`), as in L328; `Q_57 = q_217 - 1` is a real
  number. "107 digits, > 10^100" is `10^106 ≤ Q_57 < 10^107` and
  `10^100 < Q_57`.
* (a) is the chain of both displayed inequalities under `O ≤ Q_57`;
  (b) is stated for every return with no fence hypothesis. The
  bracketed provenance tags are the route, not parts.
* "kappa = 57 is integer-optimal below the fence" is the fenced measure
  `|L3 - p/q| > 1/(kappa q^2)` for all integers `p` and `1 ≤ q ≤ Q_57`
  (`fencedMeasure`): it holds at `kappa = 57` and fails at every positive
  integer `kappa ≤ 56`. "56 fails at q_13 = 190537" is `q_13 = 190537`
  together with an integer `p` with `|L3 - p/q_13| < 1/(56 q_13^2)`.
* Coverage: "an orbit whose values all exceed 2^F" is read on the
  segment, `2^F < x i` for every `i ≤ N` (a weaker hypothesis than the
  whole orbit), `F` real. Both the charter form `O(N+2) < 2^(F-53/100)/57`
  and the E-form `O E < 2^F ln 2/57` are refuted under `O ≤ Q_57`.
  "Strictly wider" is read on the pairs `(O, N)` with `E = N - O`: the
  charter-form set is contained in the E-form set for every `F`, and for
  every `F` whose E-form set is nonempty (`57 < 2^F ln 2`, the condition
  for `O = E = 1`) some pair `1 ≤ O < N` lies in the E-form set and not in
  the charter-form set.
* Benchmark: the clause-(a) threshold `log2 O + log2 57 + log2(N+2) +
  53/100` at `N = O = 10^6` lies in `(462259/10000, 462261/10000)` and
  every real `X ≥ 2^47` has `log2 X` above it ("kill at X_f >= 2^47").
  "Against 2^295 under clause (b) alone" is the clause-(b) threshold at
  the same point: it lies in `(29403/100, 29405/100)` (the bracket the
  proof page certifies, so `2^294` is not killed by (b)), and every real
  `X ≥ 2^295` has `log2 X` above it.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L376

/-- The depth `d = v_2(x+1)` of a point. -/
def depth (x : ℕ) : ℕ := padicValNat 2 (x + 1)

/-- The mantissa `m = (x+1)/2^d`. -/
def mantissa (x : ℕ) : ℕ := (x + 1) / 2 ^ depth x

/-- A u = 1 (mantissa-return) anchor pair `A -> B`: a `T`-segment
`x_0 -> ... -> x_N` with `N ≥ 1`, both ends anchors (odd) and
`m_B = m_A`. -/
def IsU1Segment (x : ℕ → ℕ) (N : ℕ) : Prop :=
  1 ≤ N ∧ (∀ i < N, x (i + 1) = collatzT (x i)) ∧ x 0 % 2 = 1 ∧ x N % 2 = 1 ∧
    mantissa (x N) = mantissa (x 0)

/-- A u = 1 anchor pair whose segment values are all `≥ X_f ≥ 1`. -/
def IsU1Return (x : ℕ → ℕ) (N : ℕ) (Xf : ℝ) : Prop :=
  IsU1Segment x N ∧ 1 ≤ Xf ∧ ∀ i ≤ N, Xf ≤ (x i : ℝ)

/-- `O`: the number of odd steps of the segment. -/
def oddSteps (x : ℕ → ℕ) (N : ℕ) : ℕ :=
  ((Finset.range N).filter (fun i => x i % 2 = 1)).card

/-- `E = N - O`: the number of even steps of the segment. -/
def evenSteps (x : ℕ → ℕ) (N : ℕ) : ℕ :=
  N - oddSteps x N

/-- `L3 = log2(3)`. -/
noncomputable def L3 : ℝ := Real.logb 2 3

/-- The continued-fraction convergent denominator `q_k` of `L3`. -/
noncomputable def cfDen (k : ℕ) : ℝ := (GenContFract.of L3).dens k

/-- The fence `Q_57 = q_217 - 1`. -/
noncomputable def Q57 : ℝ := cfDen 217 - 1

/-- The fence facts: `Q_57` has 107 digits and exceeds `10^100`. -/
def fence : Prop :=
  (10 : ℝ) ^ 106 ≤ Q57 ∧ Q57 < 10 ^ 107 ∧ (10 : ℝ) ^ 100 < Q57

/-- `E ≥ 1` on every u = 1 return. -/
def evenPositive : Prop :=
  ∀ (x : ℕ → ℕ) (N : ℕ) (Xf : ℝ), IsU1Return x N Xf → 1 ≤ evenSteps x N

/-- (a) The fenced clause: if `O ≤ Q_57` then
`log2 X_f < log2 O + log2 57 + log2 E + 53/100
  ≤ log2 O + log2 57 + log2(N+2) + 53/100`. -/
def clauseA : Prop :=
  ∀ (x : ℕ → ℕ) (N : ℕ) (Xf : ℝ), IsU1Return x N Xf → (oddSteps x N : ℝ) ≤ Q57 →
    Real.logb 2 Xf < Real.logb 2 (oddSteps x N) + Real.logb 2 57 +
        Real.logb 2 (evenSteps x N) + 53 / 100 ∧
      Real.logb 2 (oddSteps x N) + Real.logb 2 57 + Real.logb 2 (evenSteps x N) + 53 / 100 ≤
        Real.logb 2 (oddSteps x N) + Real.logb 2 57 + Real.logb 2 ((N : ℝ) + 2) + 53 / 100

/-- (b) The far clause, all `O`:
`log2 X_f < (133/10) log2 O + log2 360 + log2(N+2) + 53/100`. -/
def clauseB : Prop :=
  ∀ (x : ℕ → ℕ) (N : ℕ) (Xf : ℝ), IsU1Return x N Xf →
    Real.logb 2 Xf < 133 / 10 * Real.logb 2 (oddSteps x N) + Real.logb 2 360 +
      Real.logb 2 ((N : ℝ) + 2) + 53 / 100

/-- The fenced measure with constant `kappa`: `|L3 - p/q| > 1/(kappa q^2)`
for all integers `p` and `1 ≤ q ≤ Q_57`. -/
def fencedMeasure (κ : ℝ) : Prop :=
  ∀ p q : ℤ, 1 ≤ q → (q : ℝ) ≤ Q57 → 1 / (κ * (q : ℝ) ^ 2) < |L3 - (p : ℝ) / q|

/-- `kappa = 57` is integer-optimal below the fence: the fenced measure
holds at 57 and fails at every positive integer `kappa ≤ 56`; 56 fails at
`q_13 = 190537`. -/
def kappaOptimal : Prop :=
  fencedMeasure 57 ∧ (∀ κ : ℕ, 1 ≤ κ → κ ≤ 56 → ¬ fencedMeasure κ) ∧
    cfDen 13 = 190537 ∧ ∃ p : ℤ, |L3 - (p : ℝ) / 190537| < 1 / (56 * (190537 : ℝ) ^ 2)

/-- Coverage (contrapositive of (a)): a u = 1 return whose values all
exceed `2^F`, with `O ≤ Q_57`, has neither `O(N+2) < 2^(F-53/100)/57` nor
`O E < 2^F ln2/57`. -/
def coverage : Prop :=
  ∀ (F : ℝ) (x : ℕ → ℕ) (N : ℕ), IsU1Segment x N → (∀ i ≤ N, (2 : ℝ) ^ F < x i) →
    (oddSteps x N : ℝ) ≤ Q57 →
      ¬ ((oddSteps x N : ℝ) * ((N : ℝ) + 2) < (2 : ℝ) ^ (F - 53 / 100) / 57) ∧
        ¬ ((oddSteps x N : ℝ) * (evenSteps x N : ℝ) < (2 : ℝ) ^ F * Real.log 2 / 57)

/-- The E-form is strictly wider than the charter form, on pairs `(O, N)`
with `E = N - O`. -/
def eFormWider : Prop :=
  (∀ (F : ℝ) (O N : ℕ), (O : ℝ) * ((N : ℝ) + 2) < (2 : ℝ) ^ (F - 53 / 100) / 57 →
      (O : ℝ) * ((N - O : ℕ) : ℝ) < (2 : ℝ) ^ F * Real.log 2 / 57) ∧
    ∀ F : ℝ, 57 < (2 : ℝ) ^ F * Real.log 2 → ∃ O N : ℕ, 1 ≤ O ∧ O < N ∧
      (O : ℝ) * ((N - O : ℕ) : ℝ) < (2 : ℝ) ^ F * Real.log 2 / 57 ∧
      ¬ ((O : ℝ) * ((N : ℝ) + 2) < (2 : ℝ) ^ (F - 53 / 100) / 57)

/-- The clause-(a) threshold `log2 O + log2 57 + log2(N+2) + 53/100`. -/
noncomputable def thresholdA (N O : ℝ) : ℝ :=
  Real.logb 2 O + Real.logb 2 57 + Real.logb 2 (N + 2) + 53 / 100

/-- The clause-(b) threshold `(133/10) log2 O + log2 360 + log2(N+2) + 53/100`. -/
noncomputable def thresholdB (N O : ℝ) : ℝ :=
  133 / 10 * Real.logb 2 O + Real.logb 2 360 + Real.logb 2 (N + 2) + 53 / 100

/-- The benchmark `N = O = 10^6`: the clause-(a) threshold lies in
`(46.2259, 46.2261)` and every `X ≥ 2^47` clears it; the clause-(b)
threshold lies in `(294.03, 294.05)` and every `X ≥ 2^295` clears it. -/
def benchmark : Prop :=
  ((462259 / 10000 : ℝ) < thresholdA (10 ^ 6) (10 ^ 6) ∧
      thresholdA (10 ^ 6) (10 ^ 6) < 462261 / 10000 ∧
      ∀ X : ℝ, 2 ^ 47 ≤ X → thresholdA (10 ^ 6) (10 ^ 6) < Real.logb 2 X) ∧
    ((29403 / 100 : ℝ) < thresholdB (10 ^ 6) (10 ^ 6) ∧
      thresholdB (10 ^ 6) (10 ^ 6) < 29405 / 100 ∧
      ∀ X : ℝ, 2 ^ 295 ≤ X → thresholdB (10 ^ 6) (10 ^ 6) < Real.logb 2 X)

/-- The full claim: the fence facts, `E ≥ 1`, clauses (a) and (b), the
integer-optimality of `kappa = 57`, the coverage law with its E-form, and
the benchmark. -/
def statement : Prop :=
  fence ∧ evenPositive ∧ clauseA ∧ clauseB ∧ kappaOptimal ∧ coverage ∧ eFormWider ∧
    benchmark

end Collatz.L376
