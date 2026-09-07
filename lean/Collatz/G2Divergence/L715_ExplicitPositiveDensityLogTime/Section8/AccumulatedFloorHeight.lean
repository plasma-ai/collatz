import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.FrozenCoreSeed
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Counting.ExplicitCutoffCount

/-!
# L715 support: Section8.AccumulatedFloorHeight

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitAccumulatedFloorHeight.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Accumulate the literal floor to bound ALL original generation intervals

Only the scalar upper height changes. No seed, core/GOOD mask, cap, waiting
generation, mixing debit or source charge is altered or dropped.
-/

namespace Collatz.L715.ND.PositiveDensity
open scoped BigOperators
noncomputable section


namespace NDGeom2ShiftedWideSymmetricRootSideUniformFloorState

theorem explicit_iterate_floor (U : NDGeom2ShiftedWideSymmetricRootSideUniformFloorState)
    (cap : ℕ → ℕ) (n : ℕ) : (U.iterate cap n).floor = explicitSeedFloor U.floor n := by
  rw [← U.forwardIterate_eq_iterate cap n, U.explicit_forward_floor]


/-- Supplied whole-generation height, same potential and original source clock. -/
theorem publicCount_ten46_from_potential_and_height
    (U : NDGeom2ShiftedWideSymmetricRootSideUniformFloorState) (hb : 512 ^ 5 ≤ U.floor)
    (hseed : ∀ i, Tao.syracuse (U.state.root i) = 1)
    (cap : ℕ → ℕ) {e L : ℕ} (he : U.rootSpan e)
    (hcap : ∀ n, cap n ≤ L * (n + 1))
    {Cclock eta Pbar : ℝ} (hCclock : 250 ≤ Cclock)
    (htarget : ∀ i, U.state.root i ∈ oddSyracuseLogTimeOneSet Cclock)
    (hP : 0 < U.parentSourcePotential) (heta : 0 ≤ eta)
    (hPbar : U.parentSourcePotential ≤ Pbar)
    (N H : ℕ) (hN : 1000000000 * (e + L + 3) ≤ N)
    (hH : ∀ i : (U.iterate cap N).state.Label,
      ndGeom2ShiftedWideSymmetricPhysicalIntervalMax (U.iterate cap N).floor
        ((U.iterate cap N).state.root i) ≤ H)
    (hmass : ∀ n, N ≤ n →
      let V := U.forwardIterate cap n;
      ∀ (X : ℝ) (hX : 0 < X)
        (hi : ∀ i : V.state.Label,
          ndGeom2ShiftedWideSymmetricPhysicalIntervalMin V.floor (V.state.root i) < X ∧
          X ≤ ndGeom2ShiftedWideSymmetricPhysicalIntervalMax V.floor (V.state.root i)),
        eta ≤ U.fullGoodCoreTerminalMass cap ndRootCoreWidth n (V.fullTerminalShift X hX hi) 1) :
    ∀ Y : ℕ, 32 * (H + 1) ≤ Y →
      eta / (32 * Pbar) * Y ≤
        (Terras.natCount (rawCollatzLogTimeOneSet (523 / 50 : ℝ)) Y : ℝ) := by
  intro Y hY
  have hcount := U.publicCount_from_explicit_start_and_clock hseed cap he hcap
    hCclock htarget hP (fun n shift z hc hg =>
      U.fullGoodCoreTerminal_source_mem_rawCollatzLogTimeOneSet_ten46 hb hseed cap n shift 1 z hc hg)
    N H hN hH hmass Y hY
  apply le_trans _ hcount
  apply mul_le_mul_of_nonneg_right _ (Nat.cast_nonneg Y)
  exact div_le_div_of_nonneg_left heta (by positivity : (0 : ℝ) < 32 * U.parentSourcePotential)
    (mul_le_mul_of_nonneg_left hPbar (by norm_num))

end NDGeom2ShiftedWideSymmetricRootSideUniformFloorState
end
end Collatz.L715.ND.PositiveDensity
