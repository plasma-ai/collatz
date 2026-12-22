import Collatz.Paper.Common

/-!
# The backward tree at a fixed root

Theorem F and its rootwise growth corollary. This file defines propositions
only. It contains no formal proofs.
-/

namespace Collatz.Paper.Tree

open Filter Topology

/-- All positive starts at depth `H`. Each inverse step at most doubles the site. -/
def predecessors (y H : ℕ) : Finset ℕ :=
  (Finset.Icc 1 (2 ^ H * y)).filter fun x => collatzT^[H] x = y

/-- Earlier visits are allowed. The set is empty for counts outside `[0, H]`. -/
def withOddCount (y H : ℕ) (n : ℤ) : Finset ℕ :=
  (predecessors y H).filter fun x => (oddSteps x H : ℤ) = n

/-- The size of the first-arrival set at depth `H`. -/
noncomputable def firstCount (y H : ℕ) : ℕ :=
  count (predecessors y H) (fun x => FirstVisit x y H)

/-- The central window for the prescribed time and odd count. -/
def Central (A : ℝ) (H n : ℕ) : Prop :=
  |(H : ℝ) - 2 * n| ≤ A * Real.sqrt n

/-- The Gaussian factor multiplying the coefficient at the root. -/
noncomputable def localScale (H n : ℕ) : ℝ :=
  (2 : ℝ) ^ H / ((3 : ℝ) ^ n * Real.sqrt (Real.pi * n)) *
    Real.exp (-(((H : ℝ) - 2 * n) ^ 2) / (4 * (n : ℝ)))

/-- F(1). Each fixed root has one coefficient for every bounded central window.
The coefficients are unbounded over the roots prime to three. -/
def LocalLimit : Prop :=
  ∃ c : ℕ → ℝ,
    (∀ y : ℕ, U3 y → 0 < c y ∧
      ∀ A ε : ℝ, 0 < A → 0 < ε → ∀ᶠ n : ℕ in atTop,
        ∀ H : ℕ, Central A H n →
          |((withOddCount y H n).card : ℝ) / localScale H n - c y| ≤ ε) ∧
    ∀ M : ℝ, ∃ y : ℕ, U3 y ∧ M < c y

/-- F(2). The lower bound and threshold are uniform in the root. -/
def UniformFirstVisits : Prop :=
  ∀ A : ℝ, 0 < A → ∃ c : ℝ, 0 < c ∧
    ∀ᶠ n : ℕ in atTop, ∀ H : ℕ, Central A H n → ∀ y : ℕ, U3 y →
      c * (2 : ℝ) ^ H / ((3 : ℝ) ^ n * Real.sqrt n) ≤
        (count (withOddCount y H n) (fun x => TiltedVisit x y H) : ℝ)

/-- The entropy equation on the decreasing half of the entropy curve. -/
def IsEntropyRoot (p : ℝ) : Prop :=
  1 / 2 < p ∧ p < 1 ∧ entropy p = theta * p

/-- The cap on the prescribed single-time probabilities. -/
noncomputable def pStar : ℝ :=
  sSup {p : ℝ | IsEntropyRoot p}

/-- The cap is the unique root in the specified interval. -/
def EntropyRoot : Prop :=
  IsEntropyRoot pStar ∧ ∀ p : ℝ, IsEntropyRoot p → p = pStar

/-- The odd fraction lies in `K`, and the probabilities have the exact total `n`. -/
def IsProfile {H : ℕ} (K : Set ℝ) (cap : ℝ) (n : ℕ) (a : Fin H → ℝ) : Prop :=
  (n : ℝ) / H ∈ K ∧ (∀ i, a i ∈ Set.Icc 0 cap) ∧ (∑ i, a i) = n

/-- The predicted logarithm of the number of starts, in bits. -/
noncomputable def profileExponent {H : ℕ} (n : ℕ) (a : Fin H → ℝ) : ℝ :=
  (∑ i, entropy (a i)) - theta * n

/-- Uniform sampling on a nonempty subset of the prescribed predecessors.
The error bounds both the exceptional fraction and the error at each remaining time. -/
def TracksProfile {H : ℕ} (y n : ℕ) (a : Fin H → ℝ) (S : Finset ℕ) (δ : ℝ) : Prop :=
  S.Nonempty ∧ S ⊆ withOddCount y H n ∧
    ∃ D : Finset (Fin H), (D.card : ℝ) ≤ δ * H ∧
      ∀ i : Fin H, i ∉ D → |prob S (fun x => parityVec x i = 1) - a i| ≤ δ

/-- F(3). The selected starts are units and stay strictly above the target
before arrival. All three error bounds are uniform in the profile and target. -/
def ProfileConstruction : Prop :=
  ∀ K : Set ℝ, IsCompact K → K ⊆ Set.Ioo 0 pStar →
    ∀ ε : ℝ, 0 < ε → ∀ᶠ H : ℕ in atTop, ∀ n : ℕ, ∀ a : Fin H → ℝ,
      IsProfile K pStar n a → ∀ y : ℕ, IsUnit3 y → ∃ S : Finset ℕ,
        TracksProfile y n a S ε ∧
        (∀ x ∈ S, IsUnit3 x ∧ ∀ i < H, y < collatzT^[i] x) ∧
        |log2 S.card - profileExponent n a| ≤ ε * H

/-- F(3), converse. Single-time marginals suffice for arbitrary nonempty
subsets at all unit targets. The exceptional times may depend on the target. -/
def MarginalConverse : Prop :=
  ∀ K : Set ℝ, IsCompact K → K ⊆ Set.Ioo 0 pStar →
    ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
      ∀ᶠ H : ℕ in atTop, ∀ n : ℕ, ∀ a : Fin H → ℝ, IsProfile K pStar n a →
        ∀ X : ℕ → Finset ℕ, (∀ y : ℕ, IsUnit3 y → TracksProfile y n a (X y) δ) →
          ∃ y : ℕ, IsUnit3 y ∧ log2 (X y).card ≤ profileExponent n a + ε * H

/-- F(3), sharpness. Any larger cap admits profiles at arbitrarily large
depths that fail even the marginal requirement at some unit target. -/
def SharpCap : Prop :=
  ∀ q : ℝ, pStar < q → ∃ K : Set ℝ, IsCompact K ∧ K ⊆ Set.Ioo 0 pStar ∧
    ∃ δ : ℝ, 0 < δ ∧ ∃ᶠ H : ℕ in atTop,
      ∃ n : ℕ, ∃ a : Fin H → ℝ, IsProfile K (min q 1) n a ∧
        ∃ y : ℕ, IsUnit3 y ∧ ¬ ∃ S : Finset ℕ, TracksProfile y n a S δ

/-- F(3). Prescribed histories at the entropy cap. -/
def PrescribedHistories : Prop :=
  EntropyRoot ∧ ProfileConstruction ∧ MarginalConverse ∧ SharpCap

/-- Theorem F. -/
def BackwardTree : Prop :=
  LocalLimit ∧ UniformFirstVisits ∧ PrescribedHistories

/-- The uniform lower bound for first arrivals at every sufficiently large depth. -/
def FirstArrivalGrowth : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ H : ℕ in atTop, ∀ y : ℕ, U3 y →
    ((4 : ℝ) / 3) ^ ((1 - ε) * H) ≤ (firstCount y H : ℝ)

open scoped Classical in
/-- The mean of the full count over positive roots prime to three at fixed depth. -/
def MeanCount : Prop :=
  ∀ H : ℕ, Tendsto (fun Y : ℝ =>
    let roots := (starts Y).filter U3
    (∑ y ∈ roots, ((predecessors y H).card : ℝ)) / roots.card)
    atTop (𝓝 (3 / 2 * ((4 : ℝ) / 3) ^ H - 1 / 2))

/-- The minimum of a natural-valued count over positive roots prime to three. -/
noncomputable def minimumCount (f : ℕ → ℕ) : ℕ :=
  sInf {m : ℕ | ∃ y : ℕ, U3 y ∧ f y = m}

/-- Both the first-arrival minimum and the full minimum have growth rate `4/3`. -/
def MinimumRates : Prop :=
  Tendsto (fun H : ℕ => log2 (minimumCount (fun y => firstCount y H)) / H)
    atTop (𝓝 (log2 (4 / 3))) ∧
  Tendsto (fun H : ℕ => log2 (minimumCount (fun y => (predecessors y H).card)) / H)
    atTop (𝓝 (log2 (4 / 3)))

/-- Every positive multiple of three has exactly one predecessor at each depth. -/
def MultiplesOfThree : Prop :=
  ∀ y : ℕ, 1 ≤ y → 3 ∣ y → ∀ H : ℕ, (predecessors y H).card = 1

/-- Uniform upper bound on all predecessors at the same depth. -/
def FullCountGrowth : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ H : ℕ in atTop, ∀ y : ℕ, U3 y →
    ((predecessors y H).card : ℝ) ≤ ((4 : ℝ) / 3) ^ ((1 + ε) * H)

/-- Rootwise growth of the tree. -/
def RootwiseGrowth : Prop :=
  FirstArrivalGrowth ∧ FullCountGrowth ∧ MeanCount ∧ MinimumRates ∧ MultiplesOfThree

end Collatz.Paper.Tree
