# Adaptations of the retained Mazur support

The 383 support modules listed in [source-map.json](source-map.json) retain
3,165 authored source declarations, including 227 private declarations. The
exact selected names are in
[retained-declarations.json](retained-declarations.json). Selection omits
unneeded declarations and anonymous examples; imports bypass omitted
intermediate modules. The mathematical namespace roots are relocated as listed
in the source map. Private compiler names are regenerated.

Retained declaration statement text is preserved under that relocation.
Original selected declaration spans were checked against the upstream source,
and declaration headers were compared through the recorded adaptations. These
are source-text checks; they do not replace an independent whole-statement
fidelity audit. The new native public interfaces, constants and correspondence
proofs are outside this retained-support rule; see [README.md](README.md).

The exact before/after text of every proof-script adjustment and retained-source
comment edit below is in [adaptations.json](adaptations.json). Its source paths
refer to the pinned release identified in the [source map](source-map.json);
native paths identify files relative to the claim directory. The records
contain no dependency on a private checkout or a previous run.

## Proof-script adjustments

Proof scripts in 85 selected source files were adjusted from the upstream Lean
4.30.0-rc2 environment to this repository's pinned toolchain. The 140 changed
text groups mostly replace proof normalization (`simpa`, `convert`, `ext`, or
`dsimp`) with existing proof terms, explicit definition/projection rewrites, or
congruence; others use Mathlib's renamed lemmas or pass explicit arguments to
`rw` and `simp`. The groups count contiguous textual changes, not mathematical
results. Declaration headers are unchanged. Exact source-form text is recorded
in `toolchain_proof_adjustments` in the JSON record.

| Native support file | Changed text groups |
| --- | ---: |
| [Basic/Probability/CountableMarkov.lean](../Basic/Probability/CountableMarkov.lean) | 1 |
| [Basic/Probability/Geom.lean](../Basic/Probability/Geom.lean) | 5 |
| [Basic/Probability/Geom2CenteredMoment.lean](../Basic/Probability/Geom2CenteredMoment.lean) | 1 |
| [Basic/Probability/Geom2ListProjectivity.lean](../Basic/Probability/Geom2ListProjectivity.lean) | 2 |
| [Basic/Probability/PascalPrime.lean](../Basic/Probability/PascalPrime.lean) | 1 |
| [Counting/RootSideGeometricFullTerminalCount.lean](../Counting/RootSideGeometricFullTerminalCount.lean) | 1 |
| [Counting/RootSideGeometricHistogramCapacity.lean](../Counting/RootSideGeometricHistogramCapacity.lean) | 2 |
| [Counting/RootUniformCoreCapacity.lean](../Counting/RootUniformCoreCapacity.lean) | 1 |
| [Counting/RootUniformGroupedCapacity.lean](../Counting/RootUniformGroupedCapacity.lean) | 4 |
| [Fourier/Character.lean](../Fourier/Character.lean) | 1 |
| [Fourier/Lemma74/CanonicalClaimStar.lean](../Fourier/Lemma74/CanonicalClaimStar.lean) | 7 |
| [Fourier/Lemma74/CanonicalCoherence.lean](../Fourier/Lemma74/CanonicalCoherence.lean) | 3 |
| [Fourier/Lemma74/ClaimStarMetric.lean](../Fourier/Lemma74/ClaimStarMetric.lean) | 2 |
| [Fourier/Lemma74/ClaimStarPropagation.lean](../Fourier/Lemma74/ClaimStarPropagation.lean) | 1 |
| [Fourier/PairExpansion.lean](../Fourier/PairExpansion.lean) | 2 |
| [Fourier/PairExpectation.lean](../Fourier/PairExpectation.lean) | 1 |
| [Fourier/PairFiber.lean](../Fourier/PairFiber.lean) | 1 |
| [Fourier/SChiActualQ.lean](../Fourier/SChiActualQ.lean) | 1 |
| [Fourier/SourceFThreeQFinite.lean](../Fourier/SourceFThreeQFinite.lean) | 1 |
| [Mixing/AmbientTailDFT.lean](../Mixing/AmbientTailDFT.lean) | 1 |
| [Mixing/ConductorDFT.lean](../Mixing/ConductorDFT.lean) | 1 |
| [Mixing/ConductorProjectivity.lean](../Mixing/ConductorProjectivity.lean) | 1 |
| [Mixing/FiberAverageDFT.lean](../Mixing/FiberAverageDFT.lean) | 3 |
| [Mixing/FixedSliceCollision.lean](../Mixing/FixedSliceCollision.lean) | 1 |
| [Mixing/ModulusProjection.lean](../Mixing/ModulusProjection.lean) | 2 |
| [Renewal/Cases/One/Scalar.lean](../Renewal/Cases/One/Scalar.lean) | 2 |
| [Renewal/Endpoint/LocalLimit.lean](../Renewal/Endpoint/LocalLimit.lean) | 1 |
| [Renewal/Endpoint/PascalComposition.lean](../Renewal/Endpoint/PascalComposition.lean) | 1 |
| [Renewal/Endpoint/PascalPotential.lean](../Renewal/Endpoint/PascalPotential.lean) | 1 |
| [Renewal/FirstPassage/Horizontal.lean](../Renewal/FirstPassage/Horizontal.lean) | 1 |
| [Renewal/FirstPassage/SigmaCenters.lean](../Renewal/FirstPassage/SigmaCenters.lean) | 1 |
| [Renewal/FirstPassage/SignedCenterSum.lean](../Renewal/FirstPassage/SignedCenterSum.lean) | 1 |
| [Renewal/FirstPassage/SignedTotal.lean](../Renewal/FirstPassage/SignedTotal.lean) | 2 |
| [Renewal/FirstPassage/Tails.lean](../Renewal/FirstPassage/Tails.lean) | 3 |
| [Renewal/FirstPassage/Terminal.lean](../Renewal/FirstPassage/Terminal.lean) | 1 |
| [Renewal/FreshEndpoint/Closeout.lean](../Renewal/FreshEndpoint/Closeout.lean) | 1 |
| [Renewal/FreshEndpoint/Count.lean](../Renewal/FreshEndpoint/Count.lean) | 1 |
| [Renewal/FreshEndpoint/EStarFiber.lean](../Renewal/FreshEndpoint/EStarFiber.lean) | 1 |
| [Renewal/FreshEndpoint/MiddleMass.lean](../Renewal/FreshEndpoint/MiddleMass.lean) | 1 |
| [Renewal/FreshEndpoint/OutsideEprimeWindow.lean](../Renewal/FreshEndpoint/OutsideEprimeWindow.lean) | 3 |
| [Renewal/FreshEndpoint/Survival.lean](../Renewal/FreshEndpoint/Survival.lean) | 1 |
| [Renewal/FreshEndpoint/Tower.lean](../Renewal/FreshEndpoint/Tower.lean) | 1 |
| [Renewal/GeometryBridge.lean](../Renewal/GeometryBridge.lean) | 2 |
| [Renewal/Holds/IID.lean](../Renewal/Holds/IID.lean) | 1 |
| [Renewal/Holds/ListHorizontalTail.lean](../Renewal/Holds/ListHorizontalTail.lean) | 1 |
| [Renewal/Holds/ListVerticalTail.lean](../Renewal/Holds/ListVerticalTail.lean) | 1 |
| [Renewal/Holds/PMF.lean](../Renewal/Holds/PMF.lean) | 1 |
| [Renewal/Outer/Outer736HoldExpectation.lean](../Renewal/Outer/Outer736HoldExpectation.lean) | 1 |
| [Renewal/Recursion/QmHorizontalNormalization.lean](../Renewal/Recursion/QmHorizontalNormalization.lean) | 1 |
| [Renewal/Recursion/StoppedApprox.lean](../Renewal/Recursion/StoppedApprox.lean) | 2 |
| [Renewal/Restart/AllRBound.lean](../Renewal/Restart/AllRBound.lean) | 1 |
| [Renewal/Restart/FirstEntryCount.lean](../Renewal/Restart/FirstEntryCount.lean) | 2 |
| [Renewal/Restart/InclusiveTrace.lean](../Renewal/Restart/InclusiveTrace.lean) | 1 |
| [Renewal/Restart/NativeMarkov.lean](../Renewal/Restart/NativeMarkov.lean) | 2 |
| [Renewal/Restart/OneStepBound.lean](../Renewal/Restart/OneStepBound.lean) | 5 |
| [Renewal/Restart/PostExitFreshTail.lean](../Renewal/Restart/PostExitFreshTail.lean) | 1 |
| [Renewal/Restart/R2MasterAtom.lean](../Renewal/Restart/R2MasterAtom.lean) | 1 |
| [Renewal/Restart/Recurrence.lean](../Renewal/Restart/Recurrence.lean) | 1 |
| [Renewal/SeparatedWindow/Flattening.lean](../Renewal/SeparatedWindow/Flattening.lean) | 1 |
| [Renewal/SourceListBridge.lean](../Renewal/SourceListBridge.lean) | 6 |
| [Renewal/SourceRegeneration.lean](../Renewal/SourceRegeneration.lean) | 1 |
| [Section8/Canonical/Case1Threshold.lean](../Section8/Canonical/Case1Threshold.lean) | 1 |
| [Section8/Canonical/Case2Threshold.lean](../Section8/Canonical/Case2Threshold.lean) | 1 |
| [Section8/Canonical/Case3Parameters.lean](../Section8/Canonical/Case3Parameters.lean) | 1 |
| [Section8/Canonical/Geom4Moment.lean](../Section8/Canonical/Geom4Moment.lean) | 1 |
| [Section8/Canonical/OutsideEprime.lean](../Section8/Canonical/OutsideEprime.lean) | 1 |
| [Section8/CoreVariation.lean](../Section8/CoreVariation.lean) | 2 |
| [Section8/ReferenceHeightCensus.lean](../Section8/ReferenceHeightCensus.lean) | 1 |
| [Section8/RetainedGeometricTail.lean](../Section8/RetainedGeometricTail.lean) | 1 |
| [Selection/Crossing/CoreStripRate.lean](../Selection/Crossing/CoreStripRate.lean) | 1 |
| [Selection/Crossing/FirstCrossingOvershootRate.lean](../Selection/Crossing/FirstCrossingOvershootRate.lean) | 2 |
| [Selection/Crossing/FirstCrossingPhysicalShell.lean](../Selection/Crossing/FirstCrossingPhysicalShell.lean) | 2 |
| [Syracuse/TruncatedValuationPacking.lean](../Syracuse/TruncatedValuationPacking.lean) | 1 |
| [Time/WholeHistoryOrdinaryClock.lean](../Time/WholeHistoryOrdinaryClock.lean) | 3 |
| [Transfer/BinaryAtomHeight.lean](../Transfer/BinaryAtomHeight.lean) | 1 |
| [Transfer/CommonZ/KCapLongTailFiberCentering.lean](../Transfer/CommonZ/KCapLongTailFiberCentering.lean) | 1 |
| [Transfer/CoreBackwardMean.lean](../Transfer/CoreBackwardMean.lean) | 3 |
| [Transfer/CoreSummedVariation.lean](../Transfer/CoreSummedVariation.lean) | 3 |
| [Transfer/CoreVariation.lean](../Transfer/CoreVariation.lean) | 1 |
| [Transfer/ExplicitCoreProduct.lean](../Transfer/ExplicitCoreProduct.lean) | 1 |
| [Transfer/ReferenceDensityTransport.lean](../Transfer/ReferenceDensityTransport.lean) | 2 |
| [Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean](../Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean) | 2 |
| [Transfer/RootSide/GeometricSynchronizedIntervals.lean](../Transfer/RootSide/GeometricSynchronizedIntervals.lean) | 1 |
| [Transfer/RootSide/ReversedPrefixSibling.lean](../Transfer/RootSide/ReversedPrefixSibling.lean) | 1 |
| [Transfer/RootSide/UniformFloorUnitChildState.lean](../Transfer/RootSide/UniformFloorUnitChildState.lean) | 4 |

Five further proof-expression replacements in four of those files avoid
requesting unused equation lemmas for imported `Nat.succPNat` and `Fin.cast`
definitions. They use an existing proof directly or construct the same finite
index explicitly. No audit exception or policy change is involved. Exact
expressions are recorded in `native_proof_expression_adjustments`.

| Native support file | Replacements | Adjustment |
| --- | ---: | --- |
| [Renewal/Cases/One/Scalar.lean](../Renewal/Cases/One/Scalar.lean) | 2 | Use the existing real-valued mass proof with `exact`. |
| [Renewal/Outer/Outer736HoldExpectation.lean](../Renewal/Outer/Outer736HoldExpectation.lean) | 1 | Use the existing real-valued mass proof with `exact`. |
| [Section8/Canonical/Geom4Moment.lean](../Section8/Canonical/Geom4Moment.lean) | 1 | Use the existing real-valued mass proof with `exact`. |
| [Renewal/Endpoint/PascalComposition.lean](../Renewal/Endpoint/PascalComposition.lean) | 1 | Direct `Fin` constructor in the proof. |

## Retained source comments

Eighteen source comment blocks in eleven files were rewritten or removed to
describe what the selected excerpt actually retains: ten module overviews,
three declaration docstrings and one section heading were rewritten; four
orphan comment blocks or headings were removed. A further 49 comment blocks
in 33 files were changed only to replace the British spellings `labelled`,
`colour`, `cancelling`, `cancelled`, `fibre`, `favourable` and `analogue`
with their American spellings; their text is otherwise unchanged. Other
comments in the selected source excerpt remain unchanged. Original copyright
and license notices remain verbatim. The file-specific adaptation headers are
newly authored metadata, separate from these source edits.

| Native support file | Source-comment adjustment |
| --- | --- |
| [Transfer/RootSide/CapSchedule.lean](../Transfer/RootSide/CapSchedule.lean) | The selected module retains only the schedule-tail definition and simp equation, not the advertised history parser. |
| [Transfer/RootSide/CapSchedule.lean](../Transfer/RootSide/CapSchedule.lean) | Replace the heading for an omitted iterate with the retained helper. |
| [Transfer/RootSide/CapSchedule.lean](../Transfer/RootSide/CapSchedule.lean) | Remove an empty section left by declaration selection. |
| [Transfer/RootSide/CapSchedule.lean](../Transfer/RootSide/CapSchedule.lean) | Remove an empty section left by declaration selection. |
| [Transfer/RootSide/CapSchedule.lean](../Transfer/RootSide/CapSchedule.lean) | Remove an empty section left by declaration selection. |
| [Basic/Ordinary/MapAlias.lean](../Basic/Ordinary/MapAlias.lean) | The retained file contains one map abbreviation, not proposition-level conjecture interfaces. |
| [Transfer/RootSide/UniformFloorUnitChildState.lean](../Transfer/RootSide/UniformFloorUnitChildState.lean) | Describe retained constructions and hypotheses without referencing an omitted mass declaration or declaring terminal covariance globally open. |
| [Renewal/Window/PostStoppedKernel.lean](../Renewal/Window/PostStoppedKernel.lean) | The retained module has path identities and event definitions; the original kernel-input and random-ledger interfaces are absent. |
| [Renewal/Window/PostStoppedKernel.lean](../Renewal/Window/PostStoppedKernel.lean) | State the retained parameter convention without assigning future source-fidelity work. |
| [Renewal/Window/PostStoppedKernel.lean](../Renewal/Window/PostStoppedKernel.lean) | Preserve the absolute-coordinate requirement while removing a future-work instruction. |
| [Renewal/Endpoint/LocalLimit.lean](../Renewal/Endpoint/LocalLimit.lean) | Describe retained estimates and input structures without referring to the omitted exactKernelTailSummand interface. |
| [Renewal/Recursion/QmStatement.lean](../Renewal/Recursion/QmStatement.lean) | Remove an orphan comment whose neutral Of aliases were not retained. |
| [Renewal/Endpoint/FirstPassageEndpoint.lean](../Renewal/Endpoint/FirstPassageEndpoint.lean) | The retained file has two definitions; remove the historical future-proof claim and unrelated excluded proof-stage inventory. |
| [Renewal/Cases/Three/EStarSupportProducer.lean](../Renewal/Cases/Three/EStarSupportProducer.lean) | The selected module retains constants and admissibility packages, not the omitted support consumer, probability estimates, or finite-sum budgets. |
| [Mixing/Corollary63.lean](../Mixing/Corollary63.lean) | The module already contains many conditional smallness estimates; replace the historical global remain-open statement with its retained scope. |
| [Mixing/Corollary63.lean](../Mixing/Corollary63.lean) | Describe the theorem inputs without presenting them as uncompleted project work. |
| [Section8/PublicSourceInterface.lean](../Section8/PublicSourceInterface.lean) | Fix the missing space in the public mathematical overview. |
| [Mixing/Prop114Assembly.lean](../Mixing/Prop114Assembly.lean) | The selected module retains one scale-extension theorem, not the advertised Proposition 1.17 implication or the two-premise bridge. |
| [Counting/RootDyadicCensus.lean](../Counting/RootDyadicCensus.lean) | Normalize `two-colour` to the American spelling `two-color`; no other change. |
| [Counting/RootUniformCoreCapacity.lean](../Counting/RootUniformCoreCapacity.lean) | Normalize `fibres` to the American spelling `fibers`; no other change. |
| [Counting/RootUniformGroupedCapacity.lean](../Counting/RootUniformGroupedCapacity.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Counting/Terminal/CapOneCompression.lean](../Counting/Terminal/CapOneCompression.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Counting/Terminal/CapOneCompression.lean](../Counting/Terminal/CapOneCompression.lean) | Normalize `LABELLED` to the American spelling `LABELED`; no other change. |
| [Fourier/DecayStatement.lean](../Fourier/DecayStatement.lean) | Normalize `analogue` to the American spelling `analog`; no other change. |
| [Mixing/Cor63HeadPrefix.lean](../Mixing/Cor63HeadPrefix.lean) | Normalize `cancelled` to the American spelling `canceled`; no other change. |
| [Renewal/FreshEndpoint/Closeout.lean](../Renewal/FreshEndpoint/Closeout.lean) | Normalize `cancelling` to the American spelling `canceling`; no other change. |
| [Renewal/PMFExpectationThreeRegion.lean](../Renewal/PMFExpectationThreeRegion.lean) | Normalize `cancelled` to the American spelling `canceled`; no other change. |
| [Renewal/Restart/NativeMarkov.lean](../Renewal/Restart/NativeMarkov.lean) | Normalize `cancelled` to the American spelling `canceled`; no other change. |
| [Section8/Canonical/OutsideEprime.lean](../Section8/Canonical/OutsideEprime.lean) | Normalize `fresh-fibre` to the American spelling `fresh-fiber`; no other change. |
| [Section8/PolynomialGeometricTail.lean](../Section8/PolynomialGeometricTail.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Section8/SeedToCount.lean](../Section8/SeedToCount.lean) | Normalize `favourable` to the American spelling `favorable`; no other change. |
| [Section8/SeedToCount.lean](../Section8/SeedToCount.lean) | Normalize `favourable` to the American spelling `favorable`; no other change. |
| [Section8/TernaryDivisorHeight.lean](../Section8/TernaryDivisorHeight.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Section8/UnitSupportedCoreSeed.lean](../Section8/UnitSupportedCoreSeed.lean) | Normalize `favourable` to the American spelling `favorable`; no other change. |
| [Selection/Crossing/FirstCrossingOvershootRate.lean](../Selection/Crossing/FirstCrossingOvershootRate.lean) | Normalize `fibres` to the American spelling `fibers`; no other change. |
| [Selection/FirstHit/AlignedRenewalReturnRate.lean](../Selection/FirstHit/AlignedRenewalReturnRate.lean) | Normalize `fibrewise` to the American spelling `fiberwise`; no other change. |
| [Selection/UnitSupport/CoarseResidues.lean](../Selection/UnitSupport/CoarseResidues.lean) | Normalize `fibre` to the American spelling `fiber`; no other change. |
| [Time/WholeHistoryOrdinaryClock.lean](../Time/WholeHistoryOrdinaryClock.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Time/WholeHistoryOrdinaryClock.lean](../Time/WholeHistoryOrdinaryClock.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/BoundedOvershootPhysicalIncidence.lean](../Transfer/BoundedOvershootPhysicalIncidence.lean) | Normalize `Source-fibre` to the American spelling `Source-fiber`; no other change. |
| [Transfer/BoundedOvershootPhysicalIncidence.lean](../Transfer/BoundedOvershootPhysicalIncidence.lean) | Normalize `Labelled` to the American spelling `Labeled`; no other change. |
| [Transfer/CommonZ/BalancedChainFirstEntryEnergyNoRate.lean](../Transfer/CommonZ/BalancedChainFirstEntryEnergyNoRate.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/CommonZ/ReverseGenerator.lean](../Transfer/CommonZ/ReverseGenerator.lean) | Normalize `labelled` and `Labelled` to the American spellings `labeled` and `Labeled`; no other change. |
| [Transfer/CommonZ/ReverseGenerator.lean](../Transfer/CommonZ/ReverseGenerator.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/CommonZ/ReverseGenerator.lean](../Transfer/CommonZ/ReverseGenerator.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/PhysicalScaleIntervalOverlap.lean](../Transfer/PhysicalScaleIntervalOverlap.lean) | Normalize `source-fibre` to the American spelling `source-fiber`; no other change. |
| [Transfer/ReferenceDensityTransport.lean](../Transfer/ReferenceDensityTransport.lean) | Normalize `fibre` to the American spelling `fiber`; no other change. |
| [Transfer/ReferenceMarkedPhysicalIncidence.lean](../Transfer/ReferenceMarkedPhysicalIncidence.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/ReferenceMarkedPhysicalIncidence.lean](../Transfer/ReferenceMarkedPhysicalIncidence.lean) | Normalize `fibre` to the American spelling `fiber`; no other change. |
| [Transfer/RegenerativeState.lean](../Transfer/RegenerativeState.lean) | Normalize `labelled` and `source-fibre` to the American spellings `labeled` and `source-fiber`; no other change. |
| [Transfer/RegenerativeState.lean](../Transfer/RegenerativeState.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean](../Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean](../Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean) | Normalize `fibre` to the American spelling `fiber`; no other change. |
| [Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean](../Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean) | Normalize `Labelled` to the American spelling `Labeled`; no other change. |
| [Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean](../Transfer/RootSide/BoundedOvershootPhysicalIncidence.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/RootSide/CommonFloorFullTerminalPhysical.lean](../Transfer/RootSide/CommonFloorFullTerminalPhysical.lean) | Normalize `source-fibre` to the American spelling `source-fiber`; no other change. |
| [Transfer/RootSide/CommonFloorFullTerminalPhysical.lean](../Transfer/RootSide/CommonFloorFullTerminalPhysical.lean) | Normalize `source-fibre` to the American spelling `source-fiber`; no other change. |
| [Transfer/RootSide/GeometricSynchronizedIntervals.lean](../Transfer/RootSide/GeometricSynchronizedIntervals.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/RootSide/KilledLiftHighExitPhysical.lean](../Transfer/RootSide/KilledLiftHighExitPhysical.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/RootSide/UniformFloorIntervalStoppedFlux.lean](../Transfer/RootSide/UniformFloorIntervalStoppedFlux.lean) | Normalize `source-fibre` to the American spelling `source-fiber`; no other change. |
| [Transfer/RootSide/UniformFloorPhysical.lean](../Transfer/RootSide/UniformFloorPhysical.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/RootSide/UniformFloorPhysical.lean](../Transfer/RootSide/UniformFloorPhysical.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/RootSide/UniformFloorTerminalSourceTariff.lean](../Transfer/RootSide/UniformFloorTerminalSourceTariff.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |
| [Transfer/RootSide/UniformFloorTerminalSourceTariff.lean](../Transfer/RootSide/UniformFloorTerminalSourceTariff.lean) | Normalize `Cancelling` to the American spelling `Canceling`; no other change. |
| [Transfer/RootSide/UniformFloorTerminalSourceTariff.lean](../Transfer/RootSide/UniformFloorTerminalSourceTariff.lean) | Normalize `Cancelling` to the American spelling `Canceling`; no other change. |
| [Transfer/RootSide/UniformFloorUnitChildState.lean](../Transfer/RootSide/UniformFloorUnitChildState.lean) | Normalize `fibre` to the American spelling `fiber`; no other change. |
| [Transfer/RootSide/UniformFloorUnitChildState.lean](../Transfer/RootSide/UniformFloorUnitChildState.lean) | Normalize `labelled` to the American spelling `labeled`; no other change. |

The original rights records are listed under
`retained_original_rights_records` in the JSON record. [RIGHTS.md](RIGHTS.md),
[license.json](license.json), [LICENSE](LICENSE), [NOTICE](NOTICE), and
[UPSTREAM_LICENSES/Apache-2.0.txt](UPSTREAM_LICENSES/Apache-2.0.txt) are retained
verbatim; their scope is explained in [README.md](README.md).
