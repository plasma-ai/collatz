/-
Collatz/G1Tower/L3903_WordConditionedConductorMeasure/Statement.lean -- the
statement of claim L3903 (word-conditioned conductor measure).

Wiki claim: wiki/theory/g1_tower/L3903_word_conditioned_conductor_measure.
Statement field: For shortcut T in Y=x+1 coordinates write
F_w(Y)=(3^s Y+C_w)/2^t for a chronological parity word w. An inverse word v
of length L and S odd letters has endpoint guard B_v=C_v*2^(-L)+3^S Z_3.
Normalized Haar measure on the original endpoint ball B_w gives mass zero
to an incompatible B_v, and mass 3^(-max(S-s,0)) to a compatible one.
For c>=1 the unconditional Haar measure of endpoints admitting some
inverse prefix with 3^S/2^L>=c is at most c^(-2); after conditioning on
B_w the resulting upper bound is only min(1,3^s*c^(-2)). There is no
uniform conditional decay in the original clock A_w=3^s/2^t:
for every D>=3, all positive realizers n of w=1^D00 admit the
smaller source u=(n-1)/2 through v=1^(D-1)01, of relative slope 1/2,
with conditional guard mass one although A_w tends to infinity.

Rendering notes:

* A word is a `List Bool` in chronological order (`true` is the odd
  letter 1); `s = oddCount w`, `t = w.length`. `C_w` is `wordC w`, the
  card's recursion run left to right: start at zero, an odd letter
  multiplies by three, an even letter at position `j` (from 0) adds
  `2 ^ j`. `F_w` is the displayed formula `Fmap w`, over `ℚ`.
* The "inverse word" `v` is a chronological word read backwards: the
  guard `B_v = C_v 2^(-L) + 3^S Z_3` is the subset `endpointGuard v` of
  `ℤ_[3]`, written literally inside `ℚ_[3]` (`y = C_v * (2^L)⁻¹ + 3^S z`
  with `z ∈ ℤ_[3]`). An "inverse prefix" is a word `v` itself, so the
  endpoints admitting some inverse prefix with `3^S/2^L ≥ c` form
  `admitSet c`, the union of `B_v` over all words `v` with
  `c ≤ 3^S/2^L` (`aClock v`).
* "Normalized Haar measure" is a measure `μ` on `ℤ_[3]` that is an
  additive Haar measure with `μ univ = 1`, for every Borel structure on
  `ℤ_[3]`. Normalized Haar measure on `B_w` is the conditioning
  `condMass μ w A = μ (A ∩ B_w) / μ B_w`.
* "Incompatible" is `B_v ∩ B_w = ∅`, "compatible" is the intersection
  nonempty; the mass `3^(-max(S-s,0))` is `(3 ^ (S - s))⁻¹` with
  truncated natural subtraction.
* Real bounds are read in `ℝ≥0∞` through `ENNReal.ofReal`; `c` is real.
* `min(1, 3^s*c^(-2))` bounds the conditioning of the event
  `admitSet c`, for every `w`.
* A "positive realizer" `n` of `w` is a positive integer `x = n` whose
  first `|w|` shortcut steps have parities `w` (`parityWord`, with `T`
  the Core map `collatzT`; letter `1` is an odd `x`, equivalently an even
  `Y = x + 1`). `w = 1^D00` is `wordD D` and `v = 1^(D-1)01` is `invD D`.
* The smaller source `u = (n-1)/2` is admitted through `v` when
  `1 ≤ u`, `u < n`, the first `|v|` shortcut steps from `u` have parities
  `v`, and `F_v(u+1) = F_w(n+1)`, the same endpoint in `Y = x + 1`
  coordinates. "Relative slope 1/2" is the ratio of the inverse slopes
  `(2^L/3^S) / (2^t/3^s) = 1/2`. "Conditional guard mass one" is
  `condMass μ w (endpointGuard v) = 1` for every normalized Haar `μ`.
* "A_w tends to infinity" is `Tendsto (fun D => aClock (wordD D)) atTop
  atTop`, with `A_w = 3^s/2^t` (`aClock`).
-/
import Mathlib
import Collatz.Core

namespace Collatz.L3903

open MeasureTheory Set Filter
open scoped ENNReal

/-- The odd-letter count `s` (or `S`) of a word. -/
def oddCount (w : List Bool) : ℕ :=
  w.count true

/-- `C_w`: start at zero; an odd letter multiplies by three, an even
letter at position `j` adds `2 ^ j`. -/
def wordC (w : List Bool) : ℕ :=
  (w.foldl (fun (p : ℕ × ℕ) a => if a then (3 * p.1, p.2 + 1) else (p.1 + 2 ^ p.2, p.2 + 1))
    (0, 0)).1

/-- `F_w(Y) = (3^s Y + C_w) / 2^t` in `Y = x + 1` coordinates. -/
def Fmap (w : List Bool) (Y : ℚ) : ℚ :=
  (3 ^ oddCount w * Y + wordC w) / 2 ^ w.length

/-- The original clock `A_w = 3^s / 2^t`. -/
noncomputable def aClock (w : List Bool) : ℝ :=
  3 ^ oddCount w / 2 ^ w.length

/-- The endpoint guard `B_w = C_w * 2^(-t) + 3^s Z_3` inside `Z_3`. -/
def endpointGuard (w : List Bool) : Set ℤ_[3] :=
  {y | ∃ z : ℤ_[3],
    (y : ℚ_[3]) = (wordC w : ℚ_[3]) * ((2 : ℚ_[3]) ^ w.length)⁻¹ + 3 ^ oddCount w * (z : ℚ_[3])}

/-- The endpoints admitting some inverse prefix `v` with `3^S/2^L ≥ c`. -/
def admitSet (c : ℝ) : Set ℤ_[3] :=
  ⋃ (v : List Bool) (_ : c ≤ aClock v), endpointGuard v

/-- Normalized Haar measure on `Z_3`. -/
def NormalizedHaar {_ : MeasurableSpace ℤ_[3]} (μ : Measure ℤ_[3]) : Prop :=
  μ.IsAddHaarMeasure ∧ μ univ = 1

/-- Haar measure of `A` conditioned on the ball `B_w`. -/
noncomputable def condMass {_ : MeasurableSpace ℤ_[3]} (μ : Measure ℤ_[3]) (w : List Bool)
    (A : Set ℤ_[3]) : ℝ≥0∞ :=
  μ (A ∩ endpointGuard w) / μ (endpointGuard w)

/-- The parities of the first `k` shortcut steps from `x`, chronologically. -/
def parityWord (k x : ℕ) : List Bool :=
  (List.range k).map fun i => decide (collatzT^[i] x % 2 = 1)

/-- The word `1^D 0 0`. -/
def wordD (D : ℕ) : List Bool :=
  List.replicate D true ++ [false, false]

/-- The word `1^(D-1) 0 1`. -/
def invD (D : ℕ) : List Bool :=
  List.replicate (D - 1) true ++ [false, true]

/-- The statement of L3903. -/
def statement : Prop :=
  (∀ [MeasurableSpace ℤ_[3]] [BorelSpace ℤ_[3]] (μ : Measure ℤ_[3]), NormalizedHaar μ →
    (∀ w v : List Bool,
      (endpointGuard v ∩ endpointGuard w = ∅ → condMass μ w (endpointGuard v) = 0) ∧
      ((endpointGuard v ∩ endpointGuard w).Nonempty →
        condMass μ w (endpointGuard v) = ((3 : ℝ≥0∞) ^ (oddCount v - oddCount w))⁻¹)) ∧
    (∀ c : ℝ, 1 ≤ c →
      μ (admitSet c) ≤ ENNReal.ofReal ((c ^ 2)⁻¹) ∧
      ∀ w : List Bool,
        condMass μ w (admitSet c) ≤ ENNReal.ofReal (min 1 (3 ^ oddCount w * (c ^ 2)⁻¹)))) ∧
  (∀ D : ℕ, 3 ≤ D → ∀ n : ℕ, 0 < n → parityWord (D + 2) n = wordD D →
    1 ≤ (n - 1) / 2 ∧ (n - 1) / 2 < n ∧
    parityWord (invD D).length ((n - 1) / 2) = invD D ∧
    Fmap (invD D) (((n - 1) / 2 : ℕ) + 1) = Fmap (wordD D) (n + 1) ∧
    ((2 : ℚ) ^ (invD D).length / 3 ^ oddCount (invD D)) /
      ((2 : ℚ) ^ (wordD D).length / 3 ^ oddCount (wordD D)) = 1 / 2 ∧
    ∀ [MeasurableSpace ℤ_[3]] [BorelSpace ℤ_[3]] (μ : Measure ℤ_[3]), NormalizedHaar μ →
      condMass μ (wordD D) (endpointGuard (invD D)) = 1) ∧
  Tendsto (fun D : ℕ => aClock (wordD D)) atTop atTop

end Collatz.L3903
