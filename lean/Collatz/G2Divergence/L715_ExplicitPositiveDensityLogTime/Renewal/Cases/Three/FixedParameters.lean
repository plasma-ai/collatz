import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.BaseKcutFiniteSum
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.Survival
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

/-!
# L715 support: Renewal.Cases.Three.FixedParameters

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Prop78Case3FixedParameters.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Proposition 7.8 Case 3 Fixed Parameters

This leaf chooses the Case 3 recurrence and scalar parameters that must
precede the eventual source scale: `Aweight`, the exact factorized scalar
schedule, `T`, `Amarkov`, `R`, the survival cap, and the strict prefix horizon.
The earlier absolute geometry packet still owns `L`, localized mass, and the
collar condition that determines the admissible `epsilon`.  This packet
deliberately contains no ambient `m`, Fourier sample, boundary point, or
triangle.  Its ceiling selectors prove the exact inequalities consumed below;
they do not preserve Tao's particular floor formulas as data.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open TaoSection7Case3SourceStoppingRun.Lemma79TailExpectation

/-- Source-independent Case 3 parameters selected before the eventual
boundary scale. -/
structure TaoSection7Case3FixedParameters
    (constants : TaoSection7Lemma710Constants)
    (A : ℕ) (epsilon : ℝ) where
  scalar : TaoSection7ClaimStarScalarPacket epsilon
  A_pos : 1 ≤ A
  Aweight : ℕ
  A_le_Aweight : A ≤ Aweight
  Aweight_ge_eight : 8 ≤ Aweight
  factorizedSlack :
    TaoSection7Case3BaseKcutFactorizedSlackSchedule
      Aweight 8 (4 * Aweight) constants
  T : ℕ
  priority_threshold :
    (10 : ℝ) * (A : ℝ) ≤ epsilon ^ 3 * ((T + 1 : ℕ) : ℝ)
  Amarkov : ℕ
  Amarkov_eq : Amarkov = Aweight + 1
  R : ℕ
  R_pos : 0 < R
  white_room :
    (T : ℝ) + ((Amarkov + 2 : ℕ) : ℝ) * Real.log 10 + epsilon <
      epsilon * (R : ℝ)
  Pmax : ℕ
  Pmax_eq :
    Pmax = lemma79CanonicalSurvivalMaxTime 8 (4 * Aweight) T R
  P : ℕ
  P_eq : P = Pmax + 1
  iterate_room :
    taoSection7Case3BaseKcutNextBoundIterateRoom
      8 (4 * Aweight) T (R - 1) T P

theorem TaoSection7Case3FixedParameters.Pmax_lt_P
    {constants : TaoSection7Lemma710Constants}
    {A : ℕ} {epsilon : ℝ}
    (h : TaoSection7Case3FixedParameters constants A epsilon) :
    h.Pmax < h.P := by
  rw [h.P_eq]
  omega

/-- The fixed factorized schedule supplies the scalar absorption record on
the exact inclusive survival range. -/
def TaoSection7Case3FixedParameters.to_absorptionInputs
    {constants : TaoSection7Lemma710Constants}
    {A : ℕ} {epsilon : ℝ}
    (h : TaoSection7Case3FixedParameters constants A epsilon) :
    TaoSection7Case3BaseKcutFiniteSumAbsorptionInputs
      (Finset.range (h.Pmax + 1))
      h.Aweight 8 (4 * h.Aweight) constants :=
  TaoSection7Case3BaseKcutFiniteSumAbsorptionInputs.of_scalarRows
    (TaoSection7Case3BaseKcutScalarRowInputs.of_factorizedSlackSchedule
      (allowed := Finset.range (h.Pmax + 1))
      (Aweight := h.Aweight) (base := 8)
      (Kcut := 4 * h.Aweight) (m := h.Pmax + 1)
      (constants := constants) h.factorizedSlack
      (lt_of_lt_of_le (by norm_num : 0 < 8) h.Aweight_ge_eight)
      (by
        intro p hp
        exact Finset.mem_range.1 hp))


end

end Tao
end Collatz.L715
