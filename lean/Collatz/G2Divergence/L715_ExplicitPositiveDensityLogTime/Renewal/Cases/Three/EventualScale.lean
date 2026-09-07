import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Boundary
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.FixedParameters
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.OutsideEprimeWidth

/-!
# L715 support: Renewal.Cases.Three.EventualScale

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Prop78Case3EventualScale.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Proposition 7.8 Case 3 Eventual Scale

This source-free leaf chooses one eventual boundary-scale threshold after the
fixed Case 3 parameters and the countable `EStar` depth cutoff `S0` are known.
It deliberately contains no ambient source sample, boundary point, triangle,
or probability estimate.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open TaoSection7Case3SourceStoppingRun.Lemma79TailExpectation

/-- The five scalar facts needed from a sufficiently large Case 3 boundary
scale. -/
structure TaoSection7Case3EventualScaleFacts
    {constants : TaoSection7Lemma710Constants}
    {A : ℕ} {epsilon : ℝ}
    (fixed : TaoSection7Case3FixedParameters constants A epsilon)
    (S0 m : ℕ) : Prop where
  two_le_m : 2 ≤ m
  P_le_m : fixed.P ≤ m
  Pmax_range :
    (fixed.Pmax : ℝ) ≤ Real.rpow (m : ℝ) ((1 : ℝ) / 10)
  bound_le_m_at_Pmax :
    taoSection7Case3LargeTriangleBoundWithBase
        (8 : ℝ) (4 * fixed.Aweight) fixed.Pmax ≤
      Real.rpow (m : ℝ) ((2 : ℝ) / 5)
  S0_le_boundaryThreshold :
    (S0 : ℝ) ≤ taoSection7Prop78BoundaryThreshold m

/-- The eventual scale facts directly supply the finite inclusive cap record
consumed by the countable canonical `EStar` estimate. -/
def TaoSection7Case3EventualScaleFacts.to_allowedCapAdmissibility
    {constants : TaoSection7Lemma710Constants}
    {A S0 m : ℕ} {epsilon : ℝ}
    {fixed : TaoSection7Case3FixedParameters constants A epsilon}
    (h : TaoSection7Case3EventualScaleFacts fixed S0 m) :
    TaoSection7Case3BaseKcutAllowedCapAdmissibility
      (Finset.range (fixed.Pmax + 1))
      8 m (4 * fixed.Aweight) fixed.Pmax where
  base_ge_four := by norm_num
  allowed_le_Pmax := by
    intro p hp
    have hp_lt : p < fixed.Pmax + 1 := Finset.mem_range.1 hp
    omega
  Pmax_range := h.Pmax_range
  bound_le_m_at_Pmax := h.bound_le_m_at_Pmax


end

end Tao
end Collatz.L715
