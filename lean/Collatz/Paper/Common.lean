import Collatz.Core
import Mathlib

/-!
# Shared definitions for the main results

These declarations supply vocabulary only. The shortcut orbit, parity at time
`i` and odd count before time `n` are `collatzT^[i] x`, `parityVec x i` and
`oddSteps x n` from Core. Visits include time zero.
-/

namespace Collatz.Paper

open Filter Topology

/-- Base-two logarithm. -/
noncomputable def log2 (x : ℝ) : ℝ :=
  Real.logb 2 x

/-- The logarithmic contribution of a factor of three. -/
noncomputable def theta : ℝ :=
  log2 3

/-- Mean downward drift in the fair walk. -/
noncomputable def gamma : ℝ :=
  1 - theta / 2

/-- The multiplier of `√(v / γ)` in the landing time scale. -/
noncomputable def sigma : ℝ :=
  theta / (2 * gamma)

/-- The critical fraction of odd steps. -/
noncomputable def lam : ℝ :=
  Real.logb 3 2

/-- Binary entropy on the unit interval, with `0 log₂ 0 = 0`. -/
noncomputable def entropy (p : ℝ) : ℝ :=
  -p * log2 p - (1 - p) * log2 (1 - p)

/-- The entropy deficit at the critical fraction. -/
noncomputable def eta : ℝ :=
  1 - entropy lam

/-- A positive integer prime to three. -/
def U3 (y : ℕ) : Prop :=
  1 ≤ y ∧ ¬ 3 ∣ y

/-- A unit is an odd member of `U3`. -/
def IsUnit3 (y : ℕ) : Prop :=
  U3 y ∧ Odd y

/-- Positive starts whose shortcut orbit passes through `y`. -/
def P (y : ℕ) : Set ℕ :=
  {x | 1 ≤ x ∧ ∃ H : ℕ, collatzT^[H] x = y}

/-- The first arrival of `x` at `y` occurs at time `H`. -/
def FirstVisit (x y H : ℕ) : Prop :=
  1 ≤ x ∧ 1 ≤ y ∧ collatzT^[H] x = y ∧ ∀ i < H, collatzT^[i] x ≠ y

/-- A first visit satisfying the strict earlier bounds in B(3) and F(2). -/
def TiltedVisit (x y H : ℕ) : Prop :=
  FirstVisit x y H ∧ ∀ i < H,
    (collatzT^[i] x : ℝ) > (2 : ℝ) ^ (((H : ℝ) - i) / 16) * y

/-- Membership of a positive integer is unchanged by a shortcut step. -/
def Invariant (B : Set ℕ) : Prop :=
  0 ∉ B ∧ ∀ x : ℕ, 1 ≤ x → (x ∈ B ↔ collatzT x ∈ B)

/-- The positive integer starts through the real endpoint `X`. -/
noncomputable def starts (X : ℝ) : Finset ℕ :=
  Finset.Icc 1 ⌊X⌋₊

open scoped Classical in
/-- The number of elements of `S` satisfying `p`. -/
noncomputable def count (S : Finset ℕ) (p : ℕ → Prop) : ℕ :=
  (S.filter p).card

/-- Probability of `p` on a nonempty uniform sample space `S`. -/
noncomputable def prob (S : Finset ℕ) (p : ℕ → Prop) : ℝ :=
  (count S p : ℝ) / S.card

/-- Natural density along real endpoints, with denominator `X`. -/
def HasDensity (B : Set ℕ) (d : ℝ) : Prop :=
  Tendsto (fun X : ℝ => (count (starts X) (fun x => x ∈ B) : ℝ) / X) atTop (𝓝 d)

/-- A bounded mark with finitely many defects and the zero extension at 0.

For an integer argument `z`, the extension by zero is `f z.toNat`.
-/
def IsMark (f : ℕ → ℝ) : Prop :=
  f 0 = 0 ∧ (∃ C : ℝ, ∀ x : ℕ, |f x| ≤ C) ∧
    {x : ℕ | 1 ≤ x ∧ f (collatzT x) ≠ f x}.Finite

/-- Natural mean along real endpoints, with denominator `X`. -/
def HasMean (f : ℕ → ℝ) (d : ℝ) : Prop :=
  Tendsto (fun X : ℝ => (∑ x ∈ starts X, f x) / X) atTop (𝓝 d)

/-- A discrete law is represented by its masses at individual values. -/
abbrev Law (α : Type) := α → ℝ

/-- Nonnegative masses summing to one, even for an uncountable value type. -/
def IsLaw {α : Type} (μ : Law α) : Prop :=
  (∀ a : α, 0 ≤ μ a) ∧ HasSum μ 1

/-- The total mass of an event under a discrete law. -/
noncomputable def mass {α : Type} (μ : Law α) (S : Set α) : ℝ :=
  ∑' a : S, μ a

/-- The law under uniform sampling through `X` converges in total variation. -/
def HasLaw {α : Type} (f : ℕ → α) (μ : Law α) : Prop :=
  IsLaw μ ∧ ∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop, ∀ S : Set α,
    |prob (starts X) (fun x => f x ∈ S) - mass μ S| < ε

end Collatz.Paper
