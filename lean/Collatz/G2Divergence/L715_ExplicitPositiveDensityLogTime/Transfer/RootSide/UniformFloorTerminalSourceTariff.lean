import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.RootSide.UniformFloorTerminalHighExitAggregation

/-!
# L715 support: Transfer.RootSide.UniformFloorTerminalSourceTariff

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricRootSideUniformFloorTerminalSourceTariff.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Whole-history source tariffs for prescribed-floor terminal exits

The exact physical shell localizes one prescribed-floor edge around the
scale `(4 / 3)^b` times its literal parent root.  Because the shift is the
common symmetric radius, that shift cancels on both sides and leaves the
division-free bounds

```text
4^b * parent <= 4 * 3^b * source,
3^b * source <= 2^(K+1) * 4^b * parent.
```

This file transports those inequalities through the complete labelled
unit-prefix plus killed terminal edge.  The resulting floor and overshoot
tariffs are kept explicit so that the public-count consumer can be tested at
its actual scale.  No source-history label, terminal predicate, Common-Z
weight, or denominator is changed.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-! ## The exact one-edge prescribed-floor shell -/

/-- Cancelling the common symmetric shift from the lower physical-shell
inequality leaves the exact central source scale. -/
theorem
    ndGeom2PredictableRootSideUniformFloorIncidence_fourPow_mul_root_le_four_mul_threePow_mul_source
    {Label : Type*} {root : Label → ℕ} {b K : ℕ}
    (hrootOdd : ∀ i, Odd (root i))
    (hb : 9 ≤ b)
    (hrootLower : ∀ i, 16 ^ b ≤ root i)
    (z : NDGeom2PredictableRootSideUniformFloorIncidence Label root b K) :
    4 ^ b *
          root (ndGeom2PredictableRootSideBoundedOvershootIncidenceLabel z) ≤
      4 * 3 ^ b *
        ndGeom2PredictableRootSideBoundedOvershootIncidenceSource z := by
  let r := ndGeom2ShiftedWideSymmetricShiftRadius b
  have hshell :=
    ndGeom2PredictableRootSideBoundedOvershootIncidenceSource_shell
      hrootOdd (fun _ => hb) hrootLower z
  have hscaled :
      2 ^ r *
            (4 ^ b *
              root
                (ndGeom2PredictableRootSideBoundedOvershootIncidenceLabel z)) ≤
        2 ^ r *
          (4 * 3 ^ b *
            ndGeom2PredictableRootSideBoundedOvershootIncidenceSource z) := by
    simpa only [r, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using
      hshell.1
  exact Nat.le_of_mul_le_mul_left hscaled (by positivity : 0 < 2 ^ r)

/-- Cancelling the same common shift from the upper physical-shell
inequality retains the literal overshoot cap and no further scale loss. -/
theorem
    ndGeom2PredictableRootSideUniformFloorIncidence_threePow_mul_source_le_twoPow_capSucc_mul_fourPow_mul_root
    {Label : Type*} {root : Label → ℕ} {b K : ℕ}
    (hrootOdd : ∀ i, Odd (root i))
    (hb : 9 ≤ b)
    (hrootLower : ∀ i, 16 ^ b ≤ root i)
    (z : NDGeom2PredictableRootSideUniformFloorIncidence Label root b K) :
    3 ^ b * ndGeom2PredictableRootSideBoundedOvershootIncidenceSource z ≤
      2 ^ (K + 1) * 4 ^ b *
        root (ndGeom2PredictableRootSideBoundedOvershootIncidenceLabel z) := by
  let r := ndGeom2ShiftedWideSymmetricShiftRadius b
  have hshell :=
    ndGeom2PredictableRootSideBoundedOvershootIncidenceSource_shell
      hrootOdd (fun _ => hb) hrootLower z
  have hscaled :
      2 ^ r *
          (3 ^ b *
            ndGeom2PredictableRootSideBoundedOvershootIncidenceSource z) ≤
        2 ^ r *
          (2 ^ (K + 1) * 4 ^ b *
            root
              (ndGeom2PredictableRootSideBoundedOvershootIncidenceLabel z)) := by
    simpa only [r, pow_add, pow_one, Nat.mul_assoc, Nat.mul_comm,
      Nat.mul_left_comm] using hshell.2
  exact Nat.le_of_mul_le_mul_left hscaled (by positivity : 0 < 2 ^ r)

/-! ## Literal unit and killed edges -/

theorem
    ndGeom2PredictableRootSideUnitChildIncidence_fourPow_mul_parent_le_four_mul_threePow_mul_source
    {Label : Type*} {Labels : Finset Label} {root : Label → ℕ}
    {b K : ℕ}
    (hrootOdd : ∀ i, Odd (root i))
    (hb : 9 ≤ b)
    (hrootLower : ∀ i, 16 ^ b ≤ root i)
    (z : NDGeom2PredictableRootSideUnitChildIncidence Labels root b
      (ndGeom2ShiftedWideSymmetricShiftRadius b) K) :
    4 ^ b * root (ndGeom2PredictableRootSideUnitChildIncidenceLabel z) ≤
      4 * 3 ^ b * ndGeom2PredictableRootSideUnitChildIncidenceSource z := by
  simpa only [ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_label,
    ndGeom2PredictableRootSideUnitChildIncidenceSource] using
      (ndGeom2PredictableRootSideUniformFloorIncidence_fourPow_mul_root_le_four_mul_threePow_mul_source
        hrootOdd hb hrootLower
        (ndGeom2PredictableRootSideUnitChildIncidence.toPhysical z))

theorem
    ndGeom2PredictableRootSideUnitChildIncidence_threePow_mul_source_le_twoPow_capSucc_mul_fourPow_mul_parent
    {Label : Type*} {Labels : Finset Label} {root : Label → ℕ}
    {b K : ℕ}
    (hrootOdd : ∀ i, Odd (root i))
    (hb : 9 ≤ b)
    (hrootLower : ∀ i, 16 ^ b ≤ root i)
    (z : NDGeom2PredictableRootSideUnitChildIncidence Labels root b
      (ndGeom2ShiftedWideSymmetricShiftRadius b) K) :
    3 ^ b * ndGeom2PredictableRootSideUnitChildIncidenceSource z ≤
      2 ^ (K + 1) * 4 ^ b *
        root (ndGeom2PredictableRootSideUnitChildIncidenceLabel z) := by
  simpa only [ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_label,
    ndGeom2PredictableRootSideUnitChildIncidenceSource] using
      (ndGeom2PredictableRootSideUniformFloorIncidence_threePow_mul_source_le_twoPow_capSucc_mul_fourPow_mul_root
        hrootOdd hb hrootLower
        (ndGeom2PredictableRootSideUnitChildIncidence.toPhysical z))


/-! ## State-level unit edges -/


/-! ## Recursive whole-history tariffs -/


/-! ## Whole-history source bands -/


end

end PositiveDensity
end ND
end Collatz.L715
