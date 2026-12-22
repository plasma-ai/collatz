import Collatz.Paper.Arrival
import Collatz.Paper.Segments
import Collatz.Paper.Starts

/-!
# Inverse duration and the first-visit law

These definitions state Theorem N without proofs. The clock and multiplier
apply to all odd starts. The optimization uses unit sources and permits
repeated visits. The support endpoint uses the first visit.
-/

namespace Collatz.Paper.Duration

open Filter MeasureTheory Topology

/-- Shortcut time `H_n(x)` for the first `n` odd returns. -/
def clock (x n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range n, padicValNat 2 (3 * syracuse^[i] x + 1)

/-- The product `Q_n(x)` over odd departures before the endpoint. -/
noncomputable def multiplier (x n : ℕ) : ℝ :=
  ∏ i ∈ Finset.range n, (1 + 1 / (3 * (syracuse^[i] x : ℝ)))

/-- Unit sources reaching `y` after exactly `n` odd returns. -/
def unitSources (y n : ℕ) : Set ℕ :=
  {x | IsUnit3 x ∧ syracuse^[n] x = y}

/-- The source `x` attains the greatest multiplier at this target and depth. -/
def Maximizes (x y n : ℕ) : Prop :=
  x ∈ unitSources y n ∧ ∀ z ∈ unitSources y n, multiplier z n ≤ multiplier x n

/-- Equality in the duration bound at a maximizing source. -/
def Tight (y n : ℕ) : Prop :=
  ∃ x : ℕ, Maximizes x y n ∧ 2 * clock x n = 5 * n + 12

/-- The congruence at depth `8 + 2k`, with a signed right side. -/
def EqualityClass (y k : ℕ) : Prop :=
  Int.ModEq (3 ^ (2 * k + 9))
    (2 ^ (5 * k + 3) * (736 * (y : ℤ) - 67)) (-13 * 3 ^ (2 * k + 3))

/-- N(1). The unique optimum, the sharp bound and all equality cases. -/
def InverseDuration : Prop :=
  (∀ y n : ℕ, IsUnit3 y →
    (∃! x : ℕ, Maximizes x y n) ∧
    (∀ x : ℕ, Maximizes x y n → 2 * clock x n ≤ 5 * n + 12) ∧
    (Tight y n ↔ ∃ k : ℕ, n = 8 + 2 * k ∧ EqualityClass y k)) ∧
  (∀ k : ℕ, ∃! r : ℕ, U3 r ∧ r < 3 ^ (2 * k + 9) ∧
    ∀ y : ℕ, IsUnit3 y → (Tight y (8 + 2 * k) ↔ Nat.ModEq (3 ^ (2 * k + 9)) y r)) ∧
  (∀ y : ℕ, IsUnit3 y → (Tight y 8 ↔ Nat.ModEq (3 ^ 9) y 1969)) ∧
  ∀ y n m : ℕ, IsUnit3 y → Tight y n → Tight y m → n = m

/-- The positive reciprocal `a_n(y)` of the attained maximum. -/
def ReciprocalOptima (a : ℕ → ℕ → ℝ) : Prop :=
  ∀ y n : ℕ, IsUnit3 y → 0 < a y n ∧
    ∃ x : ℕ, Maximizes x y n ∧ a y n = (multiplier x n)⁻¹

/-- Each escaping component occurs once, regardless of the starting point. -/
def escapingComponents : Set (Set ℕ) :=
  Starts.component '' {x : ℕ | Segments.Escaping x}

/-- The infimum `b_C` is taken after the limit at each unit in the component. -/
def EscapeEndpoints (b : Set ℕ → ℝ) : Prop :=
  ∀ C ∈ escapingComponents,
    let U := {x : ℕ | x ∈ C ∧ IsUnit3 x}
    U.Nonempty ∧ 0 < b C ∧ ∃ D : ℕ → ℝ,
      (∀ x ∈ U, Tendsto (fun n : ℕ => (multiplier x n)⁻¹) atTop (𝓝 (D x))) ∧
      IsGLB (D '' U) (b C)

/-- One representative per cyclic component, the least site on its shortcut cycle. -/
def cycleMinima : Set ℕ :=
  {x | 1 ≤ x ∧ x ∈ Function.periodicPts collatzT ∧ ∀ i : ℕ, x ≤ collatzT^[i] x}

/-- The limit at a fixed target uses the least point of the first-visit support
off cycles and zero on cycles. -/
def FixedLimits (a : ℕ → ℕ → ℝ) (m : ℕ → ℝ) : Prop :=
  ∀ y : ℕ, IsUnit3 y →
    (∃ μ : Measure ℝ, Arrival.CorrectionLaw y μ ∧ IsLeast μ.support (m y)) ∧
    0 < m y ∧ StrictAnti (a y) ∧
    (y ∉ Function.periodicPts collatzT → Tendsto (a y) atTop (𝓝 (m y))) ∧
    (y ∈ Function.periodicPts collatzT → Tendsto (a y) atTop (𝓝 0))

/-- Take the two extrema over all unit targets above one before the depth limit. -/
def ExtremeRatios (a : ℕ → ℕ → ℝ) (m : ℕ → ℝ) (b : Set ℕ → ℝ) : Prop :=
  let gains := insert (1 : ℝ) ((fun C : Set ℕ => (b C)⁻¹) '' escapingComponents)
  let anotherCycle := ∃ x ∈ cycleMinima, x ≠ 1
  ∃ (G : ℝ) (high low : ℕ → ℝ), IsLUB gains G ∧
    (∀ n : ℕ,
      let values := (fun y : ℕ => a y n / m y) '' {y : ℕ | IsUnit3 y ∧ 1 < y}
      values.Nonempty ∧ IsLUB values (high n) ∧ IsGLB values (low n)) ∧
    Tendsto high atTop (𝓝 G) ∧
    (anotherCycle → Tendsto low atTop (𝓝 0)) ∧
    (¬ anotherCycle → Tendsto low atTop (𝓝 1))

/-- N(2). Strict decrease, fixed-target limits and both limits of extreme ratios. -/
def EndpointLimits : Prop :=
  ∃ (a : ℕ → ℕ → ℝ) (m : ℕ → ℝ) (b : Set ℕ → ℝ),
    ReciprocalOptima a ∧ EscapeEndpoints b ∧ FixedLimits a m ∧ ExtremeRatios a m b

open scoped Classical in
/-- The finite list `V_{n+1}` for the comparison of depths `n` and `n + 1`. -/
noncomputable def targets (n : ℕ) : Finset ℕ :=
  (Finset.Ico 1 (6 * 3 ^ (n + 1))).filter IsUnit3

/-- The adjacent ratio `r_n(y)`. -/
noncomputable def ratio (a : ℕ → ℕ → ℝ) (n y : ℕ) : ℝ :=
  a y n / a y (n + 1)

/-- Count shortcut steps and odd departures in one least period. -/
noncomputable def cycleFactor (x : ℕ) : ℝ :=
  let ℓ := Function.minimalPeriod collatzT x
  (2 : ℝ) ^ ℓ / (3 : ℝ) ^ oddSteps x ℓ

/-- The finite product includes one. Both component products have finite real limits. -/
def ProductLimit (a : ℕ → ℕ → ℝ) (b : Set ℕ → ℝ) : Prop :=
  let P (n : ℕ) : ℝ := ∏ y ∈ targets n, ratio a n y
  (∀ n : ℕ, ratio a n 1 = 4 / 3) ∧ cycleFactor 1 = 4 / 3 ∧
  (∀ x ∈ cycleMinima, 1 < cycleFactor x) ∧
  (∃ c e : ℝ, HasProd (fun x : cycleMinima => cycleFactor x.val) c ∧
    HasProd (fun C : escapingComponents => (b C.val)⁻¹) e ∧
    Tendsto P atTop (𝓝 (c * e))) ∧
  (CollatzConjectureT ↔ Tendsto P atTop (𝓝 (4 / 3)))

/-- Both maxima exclude one. In the constant case the same rational works
at every sufficiently large depth. -/
def AdjacentMaxima (a : ℕ → ℕ → ℝ) : Prop :=
  ∃ W : ℕ → ℝ,
    (∀ n : ℕ,
      IsGreatest (ratio a n '' {y : ℕ | y ∈ targets n ∧ 1 < y}) (W n) ∧
      IsGreatest (ratio a n '' {y : ℕ | IsUnit3 y ∧ 1 < y}) (W n)) ∧
    Antitone W ∧
    (CollatzConjectureT ↔ Tendsto W atTop (𝓝 1)) ∧
    (¬ CollatzConjectureT ↔ ∃ q : ℚ, 1 < q ∧ ∀ᶠ n : ℕ in atTop, W n = (q : ℝ)) ∧
    (CollatzConjectureT ↔ {n : ℕ | W (n + 1) < W n}.Infinite)

/-- N(3). Bounds on escaping components, the product formula and maximum criteria. -/
def ComponentProduct : Prop :=
  ∃ (a : ℕ → ℕ → ℝ) (b : Set ℕ → ℝ),
    ReciprocalOptima a ∧ EscapeEndpoints b ∧ (∀ C ∈ escapingComponents, b C < 1) ∧
    ProductLimit a b ∧ AdjacentMaxima a

end Collatz.Paper.Duration
