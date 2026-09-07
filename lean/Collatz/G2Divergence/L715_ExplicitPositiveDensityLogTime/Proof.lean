/-
Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Proof.lean
-- the proof of claim L715, following the wiki proof page
(collatz/theory/g2_divergence/L715_explicit_positive_density_log_time/_proof.md).

The adapted unit-seed theorem supplies the sharp 523/50 clock bound. Exact
constant, map and count correspondences transfer it to the corpus statement;
clock monotonicity gives the 262/25 consequence with the same c and X0.
-/
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Correspondence
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.ConstantsBridge

/-!
# Native assembly of Mazur's positive-density theorem

The substantive proof is adapted from Lech Mazur's corrected version-2 release;
see `Attribution/README.md` and the source map. This endpoint assembles the
unit-seed positivity and sharp count directly, without the upstream comparisons
to earlier coefficient/cutoff recipes. The correspondence layer then transfers
the exact constants and ordinary-map count to the native statement.
-/

namespace Collatz.L715

noncomputable section

namespace SourceAssembly

open Collatz.L715.ND.PositiveDensity

private theorem unit_seed_pair_recipe (b C : ℕ) (hb : 2 ^ 80 ≤ b)
    (hmix : Tao.syracFineScaleMixingAt 6 (C : ℝ)) :
    0 < explicitUnitSeedDensityConstantAt b C ∧
      0 < explicitUnitSeedDensityCutoffAt b C ∧
      ∀ X : ℕ, explicitUnitSeedDensityCutoffAt b C ≤ X →
        (explicitUnitSeedDensityConstantAt b C : ℝ) * X ≤
          (Terras.natCount (rawCollatzLogTimeOneSet (523 / 50 : ℝ)) X : ℝ) := by
  unfold explicitUnitSeedDensityConstantAt explicitUnitSeedDensityCutoffAt
  let N := explicitLogarithmicSeedGeneration b C
  let M := explicitOnePeriodSeedRootBound b N
  let m := explicitUnitSeedConductorFor M C
  have hM : 0 < M := explicitOnePeriodSeedRootBound_pos b N
  have hm := explicitUnitSeedConductorFor_budget M C
  refine ⟨by positivity, ?_, ?_⟩
  · unfold explicitTernaryPublicCutoff
    positivity
  · have h := explicit_count_ten46_from_onePeriod_full_unit_seed hb C hmix
      (N := N) le_rfl hm.1 hm.2
    intro X hX
    push_cast
    simpa only [Nat.cast_pow, Nat.cast_ofNat] using h X hX

theorem result :
    0 < SourcePublic.densityConstant ∧
      0 < SourcePublic.cutoff ∧
      ∀ X : ℕ, SourcePublic.cutoff ≤ X →
        (SourcePublic.densityConstant : ℝ) * X ≤
          (SourcePublic.countBelow (523 / 50) X : ℝ) := by
  have hb : 2 ^ 80 ≤ explicitDensityFloor := by
    unfold explicitDensityFloor
    rfl
  have h := unit_seed_pair_recipe explicitDensityFloor explicitSyracuseMixingCoefficient hb
    explicitSyracuseMixing_six
  unfold SourcePublic.densityConstant SourcePublic.cutoff
    explicitPositiveDensityUnitSeedConstant explicitPositiveDensityUnitSeedCutoff
  exact h

theorem sourceStep_eq_collatzC : SourcePublic.step = collatzC := by
  funext n
  simp only [SourcePublic.step, collatzC, Nat.even_iff]

theorem sourceFastConvergent_eq (C : ℝ) :
    SourcePublic.fastConvergent C = fastConvergent C := by
  funext n
  simp only [SourcePublic.fastConvergent, fastConvergent, sourceStep_eq_collatzC]

theorem sourceCountBelow_eq (C : ℝ) (X : ℕ) :
    SourcePublic.countBelow C X = countBelow C X := by
  unfold SourcePublic.countBelow countBelow
  rw [sourceFastConvergent_eq]

end SourceAssembly

theorem claim : statement := by
  have h := SourceAssembly.result
  rw [ConstantsBridge.publicDensityConstant_eq, ConstantsBridge.publicCutoff_eq] at h
  refine ⟨h.1, h.2.1, ?_⟩
  intro X hX
  have hcount := h.2.2 X hX
  rw [SourceAssembly.sourceCountBelow_eq] at hcount
  exact hcount

theorem densityConstant_pos : 0 < densityConstant := claim.1

theorem cutoff_pos : 0 < cutoff := claim.2.1

theorem positive_density (X : ℕ) (hX : cutoff ≤ X) :
    (densityConstant : ℝ) * (X : ℝ) ≤ (countBelow (523 / 50) X : ℝ) :=
  claim.2.2 X hX

/-- Corollary 1.2 uses the same fixed coefficient and cutoff with clock 10.48. -/
theorem positive_density_ten48 (X : ℕ) (hX : cutoff ≤ X) :
    (densityConstant : ℝ) * (X : ℝ) ≤ (countBelow (262 / 25) X : ℝ) := by
  apply (positive_density X hX).trans
  exact_mod_cast countBelow_mono_clock (by norm_num : (523 / 50 : ℝ) ≤ 262 / 25) X

end
end Collatz.L715
