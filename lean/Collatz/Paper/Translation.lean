import Collatz.Paper.Arrival
import Collatz.Paper.Segments

/-!
# Translating the first-visit profiles

These definitions state the translation theorem without proof. The profiles
retain their visitor densities. All spans use finite real linear combinations.
-/

namespace Collatz.Paper.Translation

open MeasureTheory

/-- The profile indices include even sites prime to three. -/
abbrev Site := {y : ℕ // U3 y}

/-- Translation by `k` shortcut steps gives `shift k f z = f (z + k)`. -/
noncomputable def shift (k : ℕ) : (ℝ → ℝ) →ₗ[ℝ] (ℝ → ℝ) :=
  LinearMap.funLeft ℝ ℝ (fun z : ℝ => z + k)

/-- The finite expansions of the translates at one, starting at time zero.
Linear independence makes each expansion unique. -/
def TreeExpansion (G : Site → ℝ → ℝ) : Prop :=
  ∃ (one : Site) (S : ℕ → Finset Site), one.val = 1 ∧
    (∀ k : ℕ, (∀ u : Site, u ∈ S k ↔ FirstVisit u.val 1 k) ∧
      shift k (G one) = ∑ u ∈ S k, G u) ∧
    (CollatzConjectureT ↔ ∀ u : Site, ∃ k : ℕ, u ∈ S k)

/-- A site on a positive shortcut cycle other than `1, 2`. -/
def OnExtraCycle (y : ℕ) : Prop :=
  2 < y ∧ y ∈ Function.periodicPts collatzT

/-- The length test for every positive shift and the basis of the quotient
at the fourth shift, indexed by individual sites on extra cycles. -/
def CycleCriterion (G : Site → ℝ → ℝ) : Prop :=
  let V := Submodule.span ℝ (Set.range G)
  let extra := {y : Site | OnExtraCycle y.val}
  let images (y : extra) := V.mkQ (shift 4 (G y.val))
  (∀ k : ℕ, 1 ≤ k → (V.map (shift k) ≤ V ↔
    ∀ y : ℕ, OnExtraCycle y → Function.minimalPeriod collatzT y ≤ k)) ∧
  LinearIndependent ℝ images ∧
  Submodule.span ℝ (Set.range images) = (V ⊔ V.map (shift 4)).map V.mkQ ∧
  ∀ y : Site, y ∉ extra → shift 4 (G y) ∈ V

/-- For each shift the coefficients are those of the unshifted family.
The function in the intersection may depend on the shift. -/
def EscapeCriterion (G : Site → ℝ → ℝ) : Prop :=
  let V := Submodule.span ℝ (Set.range G)
  ∀ u : Site, Segments.Escaping u.val ↔ ∀ k : ℕ,
    ∃ c : Site →₀ ℝ, c u ≠ 0 ∧ Finsupp.linearCombination ℝ G c ∈ V ⊓ V.map (shift k)

/-- Linear independence and the three translation criteria for the shortcut
profiles on the common phase scale. -/
def ProfileShifts : Prop :=
  ∃ μ : Site → Measure ℝ,
    (∀ y : Site, Arrival.CorrectionLaw y.val (μ y) ∧
      0 < (μ y).real Set.univ ∧ HasDensity (P y.val) ((μ y).real Set.univ) ∧
      ∀ z : ℝ, Integrable (Arrival.profileWeight theta z) (μ y)) ∧
    let G (y : Site) (z : ℝ) : ℝ :=
      (μ y).real Set.univ * Arrival.profile (μ y) theta (z + log2 y.val)
    LinearIndependent ℝ G ∧ TreeExpansion G ∧ CycleCriterion G ∧ EscapeCriterion G

end Collatz.Paper.Translation
