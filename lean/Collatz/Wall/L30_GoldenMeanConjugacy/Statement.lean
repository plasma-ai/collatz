/-
Collatz/Wall/L30_GoldenMeanConjugacy/Statement.lean -- the statement of
claim L30 (golden-mean conjugacy).

Wiki claim: wiki/theory/wall/foundations/L30_golden_mean_conjugacy.
Statement field: C is the charter map and T the shortcut map (both send
even n to n/2; C sends odd n to 3n + 1, T to (3n + 1)/2), extended to the
2-adic integers Z_2 by the same residue-branch formulas; both are
continuous. Sigma_GM := {s in {0,1}^N : no index k has
s_k = s_{k+1} = 1} is the golden-mean subshift, sigma the shift.
pi(x)_k := C^k(x) mod 2 is the C-parity itinerary and
Q(x)_i := T^i(x) mod 2 the T-parity itinerary. (i) BRANCH
STRUCTURE: C is continuous and surjective on Z_2; an even point y
has exactly two C-preimages, 2y and the odd point (y - 1)/3; an
odd point y has exactly one, 2y. (ii) FULL-SHIFT CONJUGACY
(classical; proved on-page): for every k the map
(residue mod 2^k) -> (first k T-parities) is a bijection onto
{0,1}^k, the first k T-parities of x depend only on x mod 2^k,
and consequently Q is a homeomorphism Z_2 -> {0,1}^N with
Q o T = sigma o Q, pushing Haar measure to the uniform
Bernoulli(1/2, 1/2) measure. (iii) GOLDEN-MEAN CONJUGACY: the
block substitution psi : {0,1}^N -> Sigma_GM sending the symbol 0
to the word 0 and the symbol 1 to the word 10 is a homeomorphism,
and pi = psi o Q; hence pi is a homeomorphism Z_2 -> Sigma_GM
with pi o C = sigma o pi. (iv) COUNT MATCH: under pi the
sigma-preimage counts on Sigma_GM (a sequence s has the two
preimages 0s and 1s in Sigma_GM when s_0 = 0, and only 0s when
s_0 = 1) match the branch counts of (i): two over evens, one over
odds. (v) QUARANTINED MEASURE BOOKKEEPING (shift-side only, never
pointwise): the stationary Markov measure mu_M on Sigma_GM with
stationary vector (2/3, 1/3) on symbols (0, 1) and transition
probabilities P(0->0) = P(0->1) = 1/2, P(1->0) = 1 is
sigma-invariant, so nu := (pi^{-1})_* mu_M is a C-invariant Borel
probability on Z_2 with nu(odds) = 1/3. nu is nonatomic and Z+ is
nu-null; Haar measure is T-invariant but NOT C-invariant (the
defect is 3/2 on even balls inside 2Z_2 and 1/2 on odd balls), so
nu is the natural C-reference measure and the natural odd-step
frequency for C is 1/3, not 1/2. No pointwise claim about
integers follows from (v), by design [map: C on Z_2; shortcut T
named in the conjugacy factorization]

Rendering notes:

* `Z_2` is `ℤ_[2]` with its norm topology; it carries the Borel
  σ-algebra (`instMeasurableSpaceZ2L30`, `instBorelSpaceZ2L30`). "Even"
  is `2 ∣ x` in `ℤ_[2]` and "odd" its negation; `x mod 2` is the Bool
  `par x` (`true` is the residue 1, i.e. `x` odd).
* `n/2` on an even point is `half y`, the `c` with `y = 2 * c` (unique:
  `ℤ_[2]` is a domain); its value `0` at odd `y` is junk and never read.
  `charterC` and `shortcutT` are the residue-branch formulas on `ℤ_[2]`;
  "extended ... by the same formulas" is pinned in `conventions` by
  their agreement with `Collatz.collatzC` and `Collatz.collatzT` on the
  naturals.
* `{0,1}^N` is `ℕ → Bool` (`true` is the symbol 1) with the product
  topology; `Sigma_GM` is `goldenMean` with the subspace topology, and
  `sigma` is `shift`. "Homeomorphism Z_2 -> Sigma_GM" is a homeomorphism
  `ℤ_[2] ≃ₜ goldenMean` whose underlying map is `itinC`, and likewise for
  `psi` and `itinT`.
* `psi` is the block concatenation `w(t_0) w(t_1) ...` with
  `w(0) = 0`, `w(1) = 10`: its symbol `n` is read off the concatenation
  of the first `n + 1` blocks (`psiWord`), which is at least `n + 1`
  symbols long.
* (ii): "residue mod 2^k" is `PadicInt.toZModPow k : ℤ_[2] → ZMod (2^k)`;
  "first k T-parities" is `fun i : Fin k => itinT x i`. The induced map
  is stated as a bijection `ZMod (2^k) → (Fin k → Bool)` through which
  the parities factor, and the dependence clause separately.
* Haar measure is the Haar probability `haarZ2 = addHaarMeasure ⊤`
  (normalised by total mass 1). The uniform Bernoulli(1/2, 1/2) measure
  is the product `Measure.infinitePi` of the fair coin `coinHalf`.
* (iv): "s has the two preimages 0s and 1s in Sigma_GM when s_0 = 0, and
  only 0s when s_0 = 1" is the set identity for
  `{u ∈ goldenMean | shift u = s}` with `scons b s` the sequence `bs`,
  plus its cardinality (`Set.ncard`) 2 or 1. "Under pi ... match the
  branch counts of (i)" is: `pi` carries the C-preimages of `x` onto the
  sigma-preimages of `pi x` in `Sigma_GM`, the two counts agree, the
  first symbol of `pi x` is 0 exactly when `x` is even, and the count is
  2 over evens and 1 over odds.
* (v): measures on `Sigma_GM` are measures on `ℕ → Bool` concentrated on
  `goldenMean`. "The stationary Markov measure mu_M" is `IsGMMarkov`:
  every prefix cylinder `cyl w` gets mass
  `stat(w_0) * P(w_0 -> w_1) * ... * P(w_{m-2} -> w_{m-1})`
  (`markovWeight`, with `P(1 -> 1) = 0`); the definite article is
  rendered as existence and uniqueness, and "on Sigma_GM" as
  `mu_M (goldenMeanᶜ) = 0`. The stationarity of `(2/3, 1/3)` and the
  stochasticity of `P` are stated as `markovData`.
* `nu := (pi^{-1})_* mu_M` is `mu_M.map (Function.invFun itinC)`
  (`pushNu`): on `Sigma_GM`, where `mu_M` lives, `invFun itinC` is the
  inverse of the bijection `pi` of (iii). "C-invariant Borel probability"
  is `IsProbabilityMeasure` plus `nu.map charterC = nu`; "nonatomic" is
  `nu {x} = 0` for every `x`; `Z+` is `posInts`, the images in `ℤ_[2]` of
  the positive naturals.
* A "ball" of `Z_2` is a metric ball `Metric.ball c r` or
  `Metric.closedBall c r` with `r > 0` (`IsBall`). "Even balls inside
  2Z_2" are balls `B ⊆ evens`, "odd balls" balls `B ⊆ odds`; "the defect
  is 3/2 (resp. 1/2)" is `Haar (C⁻¹ B) = 3/2 * Haar B` (resp. `1/2`).
  "Haar measure is T-invariant" is `haarZ2.map shortcutT = haarZ2`.
* "nu is the natural C-reference measure and the natural odd-step
  frequency for C is 1/3, not 1/2" is interpretive; its content is
  rendered as `nu odds = 1/3` beside `haarZ2 odds = 1/2`. The closing
  fence "No pointwise claim about integers follows from (v), by design"
  is a non-claim and is not rendered.
-/
import Collatz.Core
import Mathlib

namespace Collatz.L30

open MeasureTheory
open scoped ENNReal

/-- The Borel σ-algebra on `Z_2`. -/
noncomputable instance instMeasurableSpaceZ2L30 : MeasurableSpace ℤ_[2] := borel ℤ_[2]

instance instBorelSpaceZ2L30 : BorelSpace ℤ_[2] := ⟨rfl⟩

open scoped Classical in
/-- Exact halving `y/2` on even points: the `c` with `y = 2 * c` (junk `0`
at odd `y`). -/
noncomputable def half (y : ℤ_[2]) : ℤ_[2] :=
  if h : (2 : ℤ_[2]) ∣ y then Classical.choose h else 0

open scoped Classical in
/-- The charter map `C` on `Z_2`: `x/2` on evens, `3x + 1` on odds. -/
noncomputable def charterC (x : ℤ_[2]) : ℤ_[2] :=
  if (2 : ℤ_[2]) ∣ x then half x else 3 * x + 1

open scoped Classical in
/-- The shortcut map `T` on `Z_2`: `x/2` on evens, `(3x + 1)/2` on odds. -/
noncomputable def shortcutT (x : ℤ_[2]) : ℤ_[2] :=
  if (2 : ℤ_[2]) ∣ x then half x else half (3 * x + 1)

open scoped Classical in
/-- `x mod 2` as a symbol: `true` (the symbol 1) exactly on odd points. -/
noncomputable def par (x : ℤ_[2]) : Bool :=
  decide (¬ (2 : ℤ_[2]) ∣ x)

/-- The C-parity itinerary `pi(x)_k = C^k(x) mod 2`. -/
noncomputable def itinC (x : ℤ_[2]) : ℕ → Bool :=
  fun k => par (charterC^[k] x)

/-- The T-parity itinerary `Q(x)_i = T^i(x) mod 2`. -/
noncomputable def itinT (x : ℤ_[2]) : ℕ → Bool :=
  fun i => par (shortcutT^[i] x)

/-- The shift `sigma`. -/
def shift (s : ℕ → Bool) : ℕ → Bool :=
  fun k => s (k + 1)

/-- The golden-mean subshift: no index `k` has `s_k = s_{k+1} = 1`. -/
def goldenMean : Set (ℕ → Bool) :=
  {s | ∀ k, ¬ (s k = true ∧ s (k + 1) = true)}

/-- The blocks of the substitution: `0 -> 0`, `1 -> 10`. -/
def psiBlock : Bool → List Bool
  | false => [false]
  | true => [true, false]

/-- The concatenation of the blocks of a finite word. -/
def psiWord (l : List Bool) : List Bool :=
  l.flatMap psiBlock

/-- The block substitution `psi(t) = w(t_0) w(t_1) ...`: symbol `n` is read
off the first `n + 1` blocks. -/
def psi (t : ℕ → Bool) : ℕ → Bool :=
  fun n => (psiWord ((List.range (n + 1)).map t)).getD n false

/-- The sequence `bs`: the symbol `b` followed by `s`. -/
def scons (b : Bool) (s : ℕ → Bool) : ℕ → Bool
  | 0 => b
  | n + 1 => s n

/-- The prefix cylinder of a finite word: the sequences beginning with `w`. -/
def cyl (w : List Bool) : Set (ℕ → Bool) :=
  {s | ∀ i < w.length, s i = w.getD i false}

/-- Even points `2Z_2`. -/
def evens : Set ℤ_[2] :=
  {x | (2 : ℤ_[2]) ∣ x}

/-- Odd points `1 + 2Z_2`. -/
def odds : Set ℤ_[2] :=
  {x | ¬ (2 : ℤ_[2]) ∣ x}

/-- The positive integers `Z+` as points of `Z_2`. -/
def posInts : Set ℤ_[2] :=
  {x | ∃ n : ℕ, 0 < n ∧ x = (n : ℤ_[2])}

/-- A ball of `Z_2`: an open or closed metric ball of positive radius. -/
def IsBall (B : Set ℤ_[2]) : Prop :=
  ∃ c : ℤ_[2], ∃ r : ℝ, 0 < r ∧ (B = Metric.ball c r ∨ B = Metric.closedBall c r)

/-- Haar measure on `Z_2`, normalised to total mass 1. -/
noncomputable def haarZ2 : Measure ℤ_[2] :=
  Measure.addHaarMeasure ⊤

/-- The fair coin on `{0,1}`. -/
noncomputable def coinHalf : Measure Bool :=
  (1 / 2 : ℝ≥0∞) • (Measure.dirac false + Measure.dirac true)

/-- The uniform Bernoulli(1/2, 1/2) measure on `{0,1}^N`. -/
noncomputable def bernoulliHalf : Measure (ℕ → Bool) :=
  Measure.infinitePi fun _ : ℕ => coinHalf

/-- The stationary vector `(2/3, 1/3)` on the symbols `(0, 1)`. -/
noncomputable def gmStat : Bool → ℝ≥0∞
  | false => 2 / 3
  | true => 1 / 3

/-- The transition probabilities `P(0->0) = P(0->1) = 1/2`, `P(1->0) = 1`,
`P(1->1) = 0`. -/
noncomputable def gmTrans : Bool → Bool → ℝ≥0∞
  | false, _ => 1 / 2
  | true, false => 1
  | true, true => 0

/-- `P(a -> w_0) * P(w_0 -> w_1) * ...`: the transition weight of the word
`w` started in state `a`. -/
noncomputable def chainWeight : Bool → List Bool → ℝ≥0∞
  | _, [] => 1
  | a, b :: w => gmTrans a b * chainWeight b w

/-- The Markov cylinder weight `stat(w_0) * P(w_0 -> w_1) * ...` (the empty
word has weight 1). -/
noncomputable def markovWeight : List Bool → ℝ≥0∞
  | [] => 1
  | a :: w => gmStat a * chainWeight a w

/-- `mu` is the stationary golden-mean Markov measure: every prefix
cylinder has its Markov weight. -/
def IsGMMarkov (μ : Measure (ℕ → Bool)) : Prop :=
  ∀ w : List Bool, μ (cyl w) = markovWeight w

/-- `nu := (pi^{-1})_* mu`. -/
noncomputable def pushNu (μ : Measure (ℕ → Bool)) : Measure ℤ_[2] :=
  μ.map (Function.invFun itinC)

/-- Conventions: `C` and `T` extend the charter and shortcut maps of the
naturals, and both are continuous on `Z_2`. -/
def conventions : Prop :=
  (∀ n : ℕ, charterC (n : ℤ_[2]) = ((collatzC n : ℕ) : ℤ_[2])) ∧
  (∀ n : ℕ, shortcutT (n : ℤ_[2]) = ((collatzT n : ℕ) : ℤ_[2])) ∧
  Continuous charterC ∧ Continuous shortcutT

/-- (i) "C is continuous and surjective on Z_2; an even point y has exactly
two C-preimages, 2y and the odd point (y - 1)/3; an odd point y has
exactly one, 2y". -/
def branchStructure : Prop :=
  Continuous charterC ∧ Function.Surjective charterC ∧
  (∀ y : ℤ_[2], (2 : ℤ_[2]) ∣ y → ∃ z : ℤ_[2], 3 * z = y - 1 ∧ ¬ (2 : ℤ_[2]) ∣ z ∧
    2 * y ≠ z ∧ charterC ⁻¹' {y} = {2 * y, z}) ∧
  (∀ y : ℤ_[2], ¬ (2 : ℤ_[2]) ∣ y → charterC ⁻¹' {y} = {2 * y})

/-- (ii) "for every k the map (residue mod 2^k) -> (first k T-parities) is
a bijection onto {0,1}^k, the first k T-parities of x depend only on
x mod 2^k, and consequently Q is a homeomorphism Z_2 -> {0,1}^N with
Q o T = sigma o Q, pushing Haar measure to the uniform Bernoulli(1/2, 1/2)
measure". -/
def fullShiftConjugacy : Prop :=
  (∀ k : ℕ, ∃ f : ZMod (2 ^ k) → (Fin k → Bool), Function.Bijective f ∧
    ∀ x : ℤ_[2], f (PadicInt.toZModPow k x) = fun i : Fin k => itinT x i) ∧
  (∀ k : ℕ, ∀ x x' : ℤ_[2], PadicInt.toZModPow k x = PadicInt.toZModPow k x' →
    ∀ i < k, itinT x i = itinT x' i) ∧
  (∃ h : ℤ_[2] ≃ₜ (ℕ → Bool), ⇑h = itinT) ∧
  (∀ x : ℤ_[2], itinT (shortcutT x) = shift (itinT x)) ∧
  haarZ2.map itinT = bernoulliHalf

/-- (iii) "the block substitution psi : {0,1}^N -> Sigma_GM ... is a
homeomorphism, and pi = psi o Q; hence pi is a homeomorphism
Z_2 -> Sigma_GM with pi o C = sigma o pi". -/
def goldenMeanConjugacy : Prop :=
  (∀ t : ℕ → Bool, psi t ∈ goldenMean) ∧
  (∃ h : (ℕ → Bool) ≃ₜ goldenMean, ∀ t, (h t : ℕ → Bool) = psi t) ∧
  (∀ x : ℤ_[2], itinC x = psi (itinT x)) ∧
  (∃ h : ℤ_[2] ≃ₜ goldenMean, ∀ x, (h x : ℕ → Bool) = itinC x) ∧
  (∀ x : ℤ_[2], itinC (charterC x) = shift (itinC x))

open scoped Classical in
/-- (iv) "under pi the sigma-preimage counts on Sigma_GM (a sequence s has
the two preimages 0s and 1s in Sigma_GM when s_0 = 0, and only 0s when
s_0 = 1) match the branch counts of (i): two over evens, one over odds". -/
def countMatch : Prop :=
  (∀ s ∈ goldenMean, s 0 = false →
    {u | u ∈ goldenMean ∧ shift u = s} = {scons false s, scons true s} ∧
    {u | u ∈ goldenMean ∧ shift u = s}.ncard = 2) ∧
  (∀ s ∈ goldenMean, s 0 = true →
    {u | u ∈ goldenMean ∧ shift u = s} = {scons false s} ∧
    {u | u ∈ goldenMean ∧ shift u = s}.ncard = 1) ∧
  (∀ x : ℤ_[2], (itinC x 0 = false ↔ (2 : ℤ_[2]) ∣ x)) ∧
  (∀ x : ℤ_[2], itinC '' (charterC ⁻¹' {x}) = {u | u ∈ goldenMean ∧ shift u = itinC x}) ∧
  (∀ x : ℤ_[2], (charterC ⁻¹' {x}).ncard = {u | u ∈ goldenMean ∧ shift u = itinC x}.ncard ∧
    (charterC ⁻¹' {x}).ncard = if (2 : ℤ_[2]) ∣ x then 2 else 1)

/-- (v), the Markov data: `(2/3, 1/3)` is a probability vector stationary
for the stochastic matrix `P`. -/
def markovData : Prop :=
  gmStat false + gmStat true = 1 ∧
  (∀ a : Bool, gmTrans a false + gmTrans a true = 1) ∧
  (∀ b : Bool, gmStat false * gmTrans false b + gmStat true * gmTrans true b = gmStat b)

/-- (v) "the stationary Markov measure mu_M on Sigma_GM ... is
sigma-invariant, so nu := (pi^{-1})_* mu_M is a C-invariant Borel
probability on Z_2 with nu(odds) = 1/3. nu is nonatomic and Z+ is
nu-null". -/
def markovMeasure : Prop :=
  (∃ μ : Measure (ℕ → Bool), IsGMMarkov μ) ∧
  (∀ μ ν : Measure (ℕ → Bool), IsGMMarkov μ → IsGMMarkov ν → μ = ν) ∧
  ∀ μ : Measure (ℕ → Bool), IsGMMarkov μ →
    μ goldenMeanᶜ = 0 ∧ μ.map shift = μ ∧
    IsProbabilityMeasure (pushNu μ) ∧ (pushNu μ).map charterC = pushNu μ ∧
    pushNu μ odds = 1 / 3 ∧ (∀ x : ℤ_[2], pushNu μ {x} = 0) ∧ pushNu μ posInts = 0

/-- (v) "Haar measure is T-invariant but NOT C-invariant (the defect is 3/2
on even balls inside 2Z_2 and 1/2 on odd balls) ... the natural odd-step
frequency for C is 1/3, not 1/2". -/
def haarDefect : Prop :=
  haarZ2.map shortcutT = haarZ2 ∧ haarZ2.map charterC ≠ haarZ2 ∧
  (∀ B : Set ℤ_[2], IsBall B → B ⊆ evens → haarZ2 (charterC ⁻¹' B) = 3 / 2 * haarZ2 B) ∧
  (∀ B : Set ℤ_[2], IsBall B → B ⊆ odds → haarZ2 (charterC ⁻¹' B) = 1 / 2 * haarZ2 B) ∧
  haarZ2 odds = 1 / 2

/-- The full claim: the conventions, the branch structure, the full-shift
and golden-mean conjugacies, the count match, and the quarantined measure
bookkeeping. -/
def statement : Prop :=
  conventions ∧ branchStructure ∧ fullShiftConjugacy ∧ goldenMeanConjugacy ∧
    countMatch ∧ markovData ∧ markovMeasure ∧ haarDefect

end Collatz.L30
