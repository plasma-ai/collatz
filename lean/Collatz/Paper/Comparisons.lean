import Collatz.Paper.Common

/-!
# Cycles and finite-state certificates

Statements of Theorems H and I, without formal proofs. The cycle words use
integer orbits. The comparison relations use positive natural numbers.
-/

namespace Collatz.Paper.Comparisons

open Filter

/-! ## Christoffel words and returns -/

/-- The shortcut map extended to all integers. -/
def shortcut (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- The shortcut map conjugated by negation. -/
def reflected (x : ℤ) : ℤ :=
  -shortcut (-x)

/-- The parity at time zero is the first letter. An odd site gives `true`. -/
def parityWord (S : ℤ → ℤ) (x : ℤ) (n : ℕ) : List Bool :=
  (List.range n).map fun i => decide (S^[i] x % 2 = 1)

/-- Return at the full word length, allowing a shorter least period. -/
def ReturnsWithRotation (S : ℤ → ℤ) (w : List Bool) : Prop :=
  ∃ x : ℤ, S^[w.length] x = x ∧ List.IsRotated w (parityWord S x w.length)

/-- The numerator, with the exponent of three counting strictly later ones. -/
def wordN (w : List Bool) : ℤ :=
  ∑ i ∈ Finset.range w.length,
    if w[i]? = some true then 2 ^ i * 3 ^ ((w.drop (i + 1)).count true) else 0

/-- The signed denominator before reduction. -/
def wordD (w : List Bool) : ℤ :=
  (2 : ℤ) ^ w.length - (3 : ℤ) ^ (w.count true)

/-- The positive denominator of the reduced fraction for a nonempty word. -/
def reducedDenom (w : List Bool) : ℕ :=
  (wordD w).natAbs / Int.gcd (wordN w) (wordD w)

/-- The lower word with length `l` and `k` ones, for `0 ≤ k ≤ l` and `1 ≤ l`. -/
def lowerWord (l k : ℕ) : List Bool :=
  (List.range l).map fun i => decide ((i + 1) * k / l - i * k / l = 1)

/-- The two endpoint slopes give the one-letter words. -/
def IsLower (w : List Bool) : Prop :=
  let l := w.length
  let k := w.count true
  1 ≤ l ∧ k ≤ l ∧ Nat.Coprime l k ∧ w = lowerWord l k

/-- Signed determinant of the two length and count vectors. -/
def slopeDet (a b : List Bool) : ℤ :=
  (a.length : ℤ) * b.count true - (a.count true : ℤ) * b.length

/-- Either order of two lower Christoffel words at neighbouring slopes. -/
def LowerNeighbours (a b : List Bool) : Prop :=
  IsLower a ∧ IsLower b ∧ (slopeDet a b).natAbs = 1

/-- Both blocks occur in the chosen decomposition of the entire word. -/
def Mixed (a b w : List Bool) : Prop :=
  ∃ blocks : List (List Bool), a ∈ blocks ∧ b ∈ blocks ∧
    (∀ u ∈ blocks, u = a ∨ u = b) ∧ w = blocks.flatten

/-- The reduced denominator bound and the two exclusions for a fixed pair. -/
def MixedProducts (a b : List Bool) : Prop :=
  ∀ w : List Bool, Mixed a b w →
    reducedDenom w * Int.gcd (wordN w) (wordD w) = (wordD w).natAbs ∧
    Nat.Coprime (reducedDenom w) 6 ∧
    max 5 ((wordD a).natAbs + (wordD b).natAbs + 1) ≤ reducedDenom w ∧
    ¬ ReturnsWithRotation shortcut w ∧ ¬ ReturnsWithRotation reflected w

/-- Theorem H. Only the whole product may be rotated. -/
def Cycles : Prop :=
  ∀ a b : List Bool, LowerNeighbours a b → 0 < wordD a * wordD b → MixedProducts a b

/-! ## Full form of Theorem H -/

/-- The determinant of the signed denominators and numerators. -/
def wordDet (a b : List Bool) : ℤ :=
  wordD a * wordN b - wordN a * wordD b

/-- Part (a). The determinant requires no sign condition. -/
def ChristoffelDeterminants : Prop :=
  ∀ a b : List Bool, LowerNeighbours a b →
    wordDet a b = wordN (a ++ b) - wordN (b ++ a) ∧
    (slopeDet a b = 1 → wordDet a b = (2 : ℤ) ^ (b.length - 1) * 3 ^ (a.count true)) ∧
    (slopeDet a b = -1 → wordDet a b = -((2 : ℤ) ^ (a.length - 1) * 3 ^ (b.count true)))

/-- Part (b) for the upper pair, obtained by reversing both blocks. -/
def UpperCycles : Prop :=
  ∀ a b : List Bool, LowerNeighbours a b → 0 < wordD a * wordD b →
    MixedProducts a.reverse b.reverse

/-- Attainment of the bound five for the lower pair `0, 01`. -/
def SharpDenominator : Prop :=
  reducedDenom [false, false, true] = 5

/-- The stronger bound when all copies of the first block precede the second. -/
def TwoRuns (a b : List Bool) : Prop :=
  ∀ m n : ℕ, 1 ≤ m → 1 ≤ n →
    3 ^ (n * b.count true) * (wordD a).natAbs + 2 ^ (m * a.length) * (wordD b).natAbs ≤
      reducedDenom ((List.replicate m a).flatten ++ (List.replicate n b).flatten)

/-- Part (c). The ordered quantifiers include both orders of the blocks. -/
def TwoRunBound : Prop :=
  ∀ a b : List Bool, LowerNeighbours a b → 0 < wordD a * wordD b →
    TwoRuns a b ∧ TwoRuns a.reverse b.reverse

/-- The full statement in the section on cycles. -/
def ChristoffelPairs : Prop :=
  ChristoffelDeterminants ∧ Cycles ∧ SharpDenominator ∧ UpperCycles ∧ TwoRunBound

/-! ## Comparisons on positive integers -/

/-- A comparison is extended by false on pairs involving zero. -/
abbrev Comparison := ℕ → ℕ → Prop

/-- A nonempty path whose departures are all above one. The endpoint may be one. -/
def HaltedPair (x y : ℕ) : Prop :=
  1 ≤ x ∧ 1 ≤ y ∧ ∃ m : ℕ, 1 ≤ m ∧ collatzT^[m] x = y ∧
    ∀ i < m, 1 < collatzT^[i] x

/-- The endpoint `v` is the first subsequent site of parity opposite to `u`. -/
def FirstParityChange (u v : ℕ) : Prop :=
  ∃ m : ℕ, 1 ≤ m ∧ collatzT^[m] u = v ∧ parityVec u m ≠ parityVec u 0 ∧
    ∀ i < m, parityVec u i = parityVec u 0

/-- Canonical low-first digits. For bases at least two every digit is retained. -/
def numeral (b x : ℕ) : List (Fin b) :=
  (Nat.digits b x).filterMap fun d => if h : d < b then some ⟨d, h⟩ else none

/-- Independent heads. Each letter of an accepted path consumes at most one
digit per tape, and the two projections must exhaust the canonical words. -/
def RationalIn (a b : ℕ) (R : Comparison) : Prop :=
  2 ≤ a ∧ 2 ≤ b ∧
    ∃ n : ℕ, ∃ M : NFA (Option (Fin a) × Option (Fin b)) (Fin n),
      ∀ x y : ℕ, R x y ↔ 1 ≤ x ∧ 1 ≤ y ∧ ∃ w ∈ M.accepts,
        w.filterMap Prod.fst = numeral a x ∧ w.filterMap Prod.snd = numeral b y

/-- Align equal powers of the base, stopping at the last digit of the longer word. -/
def zipPad {b : ℕ} (pad : Option (Fin b)) :
    List (Fin b) → List (Fin b) → List (Option (Fin b) × Option (Fin b))
  | [], v => v.map fun d => (pad, some d)
  | d :: u, [] => (some d, pad) :: zipPad pad u []
  | d :: u, e :: v => (some d, some e) :: zipPad pad u v

/-- Aligned digits in a common base with high zeros or a distinct end marker. -/
def SynchronousIn (b : ℕ) (R : Comparison) : Prop :=
  2 ≤ b ∧ ∃ pad : Option (Fin b), (pad = none ∨ pad.map Fin.val = some 0) ∧
    ∃ n : ℕ, ∃ M : NFA (Option (Fin b) × Option (Fin b)) (Fin n),
      ∀ x y : ℕ, R x y ↔ 1 ≤ x ∧ 1 ≤ y ∧
        zipPad pad (numeral b x) (numeral b y) ∈ M.accepts

/-! ## Transitive rational comparisons -/

/-- Transitivity and containment of every shortcut step from above one. -/
def TransitiveWithEdges (R : Comparison) : Prop :=
  (∀ x y z : ℕ, R x y → R y z → R x z) ∧ (∀ x : ℕ, 1 < x → R x (collatzT x))

/-- A single set of starts, each missing at least one positive target prime to three. -/
def exceptions (R : Comparison) : Set ℕ :=
  {x | 1 ≤ x ∧ ∃ y : ℕ, U3 y ∧ ¬ R x y}

/-- Canonical numerals of a positive set form a regular language. -/
def AutomaticIn (b : ℕ) (A : Set ℕ) : Prop :=
  2 ≤ b ∧ 0 ∉ A ∧ ∃ n : ℕ, ∃ M : NFA (Fin b) (Fin n),
    ∀ x : ℕ, 1 ≤ x → (x ∈ A ↔ numeral b x ∈ M.accepts)

/-- A power saving in the number of starts. -/
def Thin (A : Set ℕ) : Prop :=
  ∃ δ C : ℝ, 0 < δ ∧ 0 < C ∧ ∀ᶠ X : ℝ in atTop,
    (count (starts X) (fun x => x ∈ A) : ℝ) ≤ C * X ^ (1 - δ)

/-- The single column and the two exceptional sets in the proof of I(1). -/
def ExceptionalColumn : Prop :=
  ∀ (a b : ℕ) (R : Comparison), RationalIn a b R → TransitiveWithEdges R →
    let E := exceptions R
    let F : Set ℕ := {y | ∃ x ∈ E, R x y}
    (∃ z : ℕ, U3 z ∧ ∀ x : ℕ, 1 ≤ x → (R x z ↔ ∀ y : ℕ, U3 y → R x y)) ∧
    Thin E ∧ AutomaticIn a E ∧ Thin F ∧ AutomaticIn b F ∧
    (∀ x ∈ E, 1 < x → collatzT x ∈ F) ∧ F ⊆ E

/-- The possible bases when the exceptional set is infinite. -/
def PowerOfTwo (b : ℕ) : Prop :=
  ∃ k : ℕ, 1 ≤ k ∧ b = 2 ^ k

/-- The count with its leading coefficient and error at arbitrary real cutoffs. -/
def HasLogDegree (E : Set ℕ) (d : ℕ) : Prop :=
  1 ≤ d ∧ ∃ c C : ℝ, 0 < c ∧ 0 < C ∧ ∀ᶠ X : ℝ in atTop,
    |(count (starts X) (fun x => x ∈ E) : ℝ) - c * (Real.log X) ^ d| ≤
      C * (1 + Real.log X) ^ (d - 1)

/-- Theorem I(1). Outside the exceptional set every target in `U3` is
accepted. A reflexive point rules out a strict order. -/
def RationalComparisons : Prop :=
  ∀ (a b : ℕ) (R : Comparison), RationalIn a b R → TransitiveWithEdges R →
    let E := exceptions R
    (∀ x : ℕ, 1 ≤ x → x ∉ E → ∀ y : ℕ, U3 y → R x y) ∧
    ((¬ PowerOfTwo a ∨ ¬ PowerOfTwo b) → E.Finite) ∧
    (E.Infinite → ∃ d : ℕ, HasLogDegree E d) ∧
    ∃ x : ℕ, U3 x ∧ x ∉ E ∧ R x x

/-- Theorem I(1), sharpness. Every positive degree occurs in binary. -/
def EveryLogDegree : Prop :=
  ∀ d : ℕ, 1 ≤ d → ∃ R : Comparison,
    SynchronousIn 2 R ∧ RationalIn 2 2 R ∧ TransitiveWithEdges R ∧
    (exceptions R).Infinite ∧ HasLogDegree (exceptions R) d

/-! ## Synchronous comparisons containing the halted pairs -/

/-- Starts witnessing a two-cycle in the comparison relation above `y`. -/
def witnesses (R : Comparison) (y : ℕ) : Set ℕ :=
  {u | IsUnit3 u ∧ y < u ∧ HaltedPair u y ∧
    ∃ v : ℕ, FirstParityChange u v ∧ HaltedPair v y ∧ R u v ∧ R v u}

/-- A positive lower bound on the proportion through every large real cutoff. -/
def PositiveLowerDensity (A : Set ℕ) : Prop :=
  ∃ c : ℝ, 0 < c ∧ ∀ᶠ X : ℝ in atTop,
    c * X ≤ (count (starts X) (fun x => x ∈ A) : ℝ)

/-- An infinite chain in the direction of the comparisons. -/
def HasInfiniteChain (R : Comparison) : Prop :=
  ∃ x : ℕ → ℕ, ∀ i : ℕ, 1 ≤ x i ∧ R (x i) (x (i + 1))

/-- Theorem I(2). The density bound may depend on the target. -/
def SynchronousComparisons : Prop :=
  ∀ (b : ℕ) (R : Comparison), SynchronousIn b R →
    (∀ x y : ℕ, HaltedPair x y → R x y) →
    (∀ y : ℕ, U3 y → PositiveLowerDensity (witnesses R y)) ∧ HasInfiniteChain R

/-- Theorem I. Only the first clause and its sharpness use transitivity. -/
def FiniteStateCertificates : Prop :=
  RationalComparisons ∧ EveryLogDegree ∧ SynchronousComparisons

end Collatz.Paper.Comparisons
