import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.GeometryBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.TriangleExit
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.VerticalFirstPassageBasic
import Mathlib.Tactic

/-!
# L715 support: Renewal.PathGrowth

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/PathGrowth.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Renewal Path Growth Support

This module records deterministic renewal/source-hit path support for the
Proposition 7.8 Case 3 route.  It proves that finite Hold-increment paths grow
in the `l` coordinate, rewrites those paths as recursively described source-hit
paths, and packages the explicit finite suffix-length gate needed before the
source-hit path can be used in Case 3.

It is support-only.  It does not prove the actual source `(7.11)` bridge, does
not identify the abstract Case 3 `pointAt` function with an actual source path,
does not prove source-suffix coverage, q-room, later-black search, first
stopping/new-triangle compatibility, Lemma 7.9, Lemma 7.10, Tao's
many-whites inequality, `(7.41)`, Proposition 7.8, or Tao's theorem.
-/

namespace Collatz.L715
namespace Tao


theorem taoSection7RenewalPathPoint_l_sub_growth_ge_steps
    {p : TaoSection7RenewalPoint} {holds : List TaoSection7RenewalPoint}
    {n : ℕ}
    (hn : n ≤ holds.length)
    (hall : taoSection7AllHoldIncrementsLGeOne holds) :
    (n : ℤ) ≤
      (taoSection7RenewalPathPoint p holds n).l - p.l := by
  have hgrowth :
      p.l + (n : ℤ) ≤
        (taoSection7RenewalPathPoint p holds n).l :=
    taoSection7RenewalPathPoint_l_growth_ge_steps p holds n hn hall
  omega


/--
Generic scale-compatible vertical-growth bridge.  The Case 3 source-pivot
route can instantiate `bound/gapBound` with the printed base-4 pair or with a
base-repaired `Kcut` pair.
-/
theorem taoSection7Case3_sourceVerticalGrowth_of_scale_path
    {p : TaoSection7RenewalPoint} {holds : List TaoSection7RenewalPoint}
    {bound : ℕ → ℝ} {gapBound : ℕ → ℕ}
    {q candidate : ℕ}
    (hscale : TaoSection7Case3RecurrenceScale bound gapBound)
    (hcandidate :
      taoSection7Case3HeightExitBound gapBound q < candidate)
    (hlen : candidate - q ≤ holds.length)
    (hall : taoSection7AllHoldIncrementsLGeOne holds) :
    bound q ≤
      ((((taoSection7RenewalPathPoint p holds (candidate - q)).toPoint.l -
        p.toPoint.l : ℤ) : ℝ) * Real.log 2) := by
  have hlog2_nonneg : 0 ≤ Real.log 2 :=
    le_of_lt (Real.log_pos (by norm_num))
  have hgap_le_steps : gapBound q ≤ candidate - q := by
    dsimp [taoSection7Case3HeightExitBound] at hcandidate
    omega
  have hgrowth_int :
      ((candidate - q : ℕ) : ℤ) ≤
        (taoSection7RenewalPathPoint p holds (candidate - q)).l - p.l :=
    taoSection7RenewalPathPoint_l_sub_growth_ge_steps hlen hall
  have hgap_growth_int :
      ((gapBound q : ℕ) : ℤ) ≤
        (taoSection7RenewalPathPoint p holds (candidate - q)).l - p.l :=
    le_trans (by exact_mod_cast hgap_le_steps) hgrowth_int
  have hgap_growth_real :
      (gapBound q : ℝ) ≤
        (((taoSection7RenewalPathPoint p holds (candidate - q)).l -
          p.l : ℤ) : ℝ) := by
    exact_mod_cast hgap_growth_int
  exact (hscale.sufficient q).trans (by
    simpa [TaoSection7RenewalPoint.toPoint] using
      mul_le_mul_of_nonneg_right hgap_growth_real hlog2_nonneg)


end Tao
end Collatz.L715
