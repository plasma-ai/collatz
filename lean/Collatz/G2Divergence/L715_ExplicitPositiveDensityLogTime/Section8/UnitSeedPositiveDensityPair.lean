import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.UnitSeedConductor

/-!
# L715 support: Section8.UnitSeedPositiveDensityPair

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitUnitSeedPositiveDensityPair.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-! At least DOUBLE the preceding density and no larger complete cutoff.
The NEW unit-supported seed keeps the old numerical envelope and all masks. -/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section

theorem explicit_count_ten46_from_onePeriod_full_unit_seed
    {b : ℕ} (hb : 2 ^ 80 ≤ b) (C : ℕ)
    (hmix : Tao.syracFineScaleMixingAt 6 (C : ℝ))
    {N : ℕ} (hN : explicitLogarithmicSeedGeneration b C ≤ N)
    {m : ℕ} (hm : 1 ≤ m)
    (hsixth : 88 * explicitOnePeriodSeedRootBound b N * C ≤ m ^ 6) :
    ∀ Y : ℕ,
      explicitTernaryPublicCutoff b (explicitOnePeriodSeedRootBound b N)
        (explicitMaximumPublicGeneration b C N m) ≤ Y →
      (3 / (256 * (explicitOnePeriodSeedRootBound b N : ℝ) * ((2 ^ m : ℕ) : ℝ))) * Y ≤
        (Terras.natCount (rawCollatzLogTimeOneSet (523 / 50 : ℝ)) Y : ℝ) := by
  have hscaled := explicitUnitSeedSixthBudget_scaled hm
    (show (88 : ℝ) * (explicitOnePeriodSeedRootBound b N : ℝ) * C ≤ (m : ℝ) ^ 6 by
      exact_mod_cast hsixth)
  unfold explicitTernaryPublicCutoff
  have hc := explicit_count_ten46_from_supplied_margin_and_reference_height hb
    (explicitOnePeriodSeedRootBound b N) (explicitLogarithmicGoodMarkedStart b C N)
    (2/3:ℝ) (by norm_num)
    (exists_bounded_logarithmic_uniform_twoThirds_seed_of_mark hb C hmix hN
      (explicitOnePeriodSeedRootBound b N) (exists_onePeriod_bounded_successful_full_core_mark hb N)) hm
    ((2/3:ℝ) * C / (m : ℝ) ^ 4) (by positivity)
    (explicitMixing_quadratic_normalized hmix hm) hscaled (2 ^ m) (by positivity)
    (unitReferenceDensity_binary_upper m)
    (explicitMaximumPublicGeneration b C N m)
    (by unfold explicitMaximumPublicGeneration; omega)
    (by unfold explicitMaximumPublicGeneration; omega)
    (by
      intro U hfloor n hn
      exact (U.explicitConductor_logarithmic_quarter_room_eighty
        (fun j => 16 + j / 100) m n (by rwa [hfloor]) (by
          unfold explicitMaximumPublicGeneration at hn; omega)).1)
    (explicitTernaryIntervalHeight b (explicitOnePeriodSeedRootBound b N)
      (explicitMaximumPublicGeneration b C N m))
    (by
      intro U hfloor hroot i
      simpa only [hfloor] using U.iterate_physicalIntervalMax_le_ternary
        (explicitOnePeriodSeedRootBound b N) hroot (explicitMaximumPublicGeneration b C N m) i)
  intro Y hY
  convert hc Y hY using 1 <;> ring

@[irreducible] def explicitUnitSeedDensityConstantAt (b C : ℕ) : ℚ :=
  let N := explicitLogarithmicSeedGeneration b C
  let M := explicitOnePeriodSeedRootBound b N
  let m := explicitUnitSeedConductorFor M C
  3 / (256 * (M : ℚ) * ((2 ^ m : ℕ) : ℚ))

@[irreducible] def explicitUnitSeedDensityCutoffAt (b C : ℕ) : ℕ :=
  let N := explicitLogarithmicSeedGeneration b C
  let M := explicitOnePeriodSeedRootBound b N
  let m := explicitUnitSeedConductorFor M C
  explicitTernaryPublicCutoff b M (explicitMaximumPublicGeneration b C N m)

@[irreducible] def explicitPositiveDensityUnitSeedConstant : ℚ :=
  explicitUnitSeedDensityConstantAt explicitDensityFloor explicitSyracuseMixingCoefficient

@[irreducible] def explicitPositiveDensityUnitSeedCutoff : ℕ :=
  explicitUnitSeedDensityCutoffAt explicitDensityFloor explicitSyracuseMixingCoefficient


end
end Collatz.L715.ND.PositiveDensity
