import Collatz.Paper.Marks
import Collatz.Paper.Orbit
import Collatz.Paper.Starts

/-!
# Three prescribed translates

These definitions state Theorem M without proofs. Each draw from the
natural law gives the whole vector of marks or one completed label.
-/

namespace Collatz.Paper.Translates

open Filter Topology

/-- The vertex indexed by a subset of the signed increments. -/
def vertex {s : ℕ} (c : ℤ × (Fin s → ℤ)) (A : Finset (Fin s)) : ℤ :=
  c.1 + ∑ j ∈ A, c.2 j

open scoped Classical in
/-- The base and each singleton vertex lie in the interval, so each
increment is a difference of two integers in that interval. -/
noncomputable def cubes (s : ℕ) (N : ℝ) : Finset (ℤ × (Fin s → ℤ)) :=
  let I := Finset.Icc 1 ⌊N⌋
  let H : Finset (Fin s → ℤ) := Fintype.piFinset fun _ => Finset.Icc (1 - ⌊N⌋) (⌊N⌋ - 1)
  (I.product H).filter fun c => ∀ A : Finset (Fin s), vertex c A ∈ I

/-- Average over tuples, counting one factor per subset even when vertices coincide. -/
noncomputable def cubeMean (f : ℕ → ℝ) (s : ℕ) (N : ℝ) : ℝ :=
  let C := cubes s N
  (∑ c ∈ C, ∏ A : Finset (Fin s), f (vertex c A).toNat) / C.card

/-- M(1). The product average vanishes at every fixed order at least two. -/
def CubeAverages : Prop :=
  ∀ f : ℕ → ℝ, IsMark f → HasMean f 0 → ∀ s : ℕ, 2 ≤ s →
    (∀ᶠ N : ℝ in atTop, (cubes s N).Nonempty) ∧
      Tendsto (cubeMean f s) atTop (𝓝 0)

/-- The first site in the defect set, or the component if the orbit avoids it. -/
noncomputable def completedLabel (F : Finset ℕ) (x : ℕ) : ℕ ⊕ Set ℕ :=
  match Orbit.firstSite F x with
  | some z => Sum.inl z
  | none => Sum.inr (Starts.component x)

/-- Three independent draws from the same discrete law. -/
noncomputable def triple {α : Type} (μ : Law α) : Law (α × α × α) :=
  fun z => μ z.1 * μ z.2.1 * μ z.2.2

/-- Uniform total variation convergence over both shifts on each fixed
interval `[u, v]` dilated by the real scale `X`. -/
def TripleLaw {α : Type} (f : ℕ → α) : Prop :=
  ∃ μ : Law α, HasLaw f μ ∧ IsLaw (triple μ) ∧
    ∀ u v a B : ℝ, 0 < u → u < v → 0 < a → a < B →
    ∀ ε : ℝ, 0 < ε → ∀ᶠ X : ℝ in atTop,
      let I := Finset.Icc ⌈X * u⌉₊ ⌊X * v⌋₊
      I.Nonempty ∧ ∀ h k : ℤ, a * X ≤ (h : ℝ) → a * X ≤ (k : ℝ) - h → (k : ℝ) ≤ B * X →
        ∀ S : Set (α × α × α),
          |prob I (fun x => (f x, f ((x : ℤ) + h).toNat, f ((x : ℤ) + k).toNat) ∈ S) -
            mass (triple μ) S| < ε

/-- M(2). Three translates of a mark vector or of a completed label. -/
def ThreeTranslates : Prop :=
  (∀ (m : ℕ) (f : ℕ → Fin m → ℝ), 1 ≤ m → Marks.IsMarkVector f → TripleLaw f) ∧
  ∀ F : Finset ℕ, 0 ∉ F → TripleLaw (completedLabel F)

end Collatz.Paper.Translates
