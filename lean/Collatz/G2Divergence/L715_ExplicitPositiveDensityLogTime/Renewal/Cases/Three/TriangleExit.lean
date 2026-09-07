import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.Event

/-!
# L715 support: Renewal.Cases.Three.TriangleExit

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Prop78Case3TriangleExit.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Proposition 7.8 Case 3 Triangle Exit Support

This module records support-only triangle-geometry consequences used by the
future Proposition 7.8 Case 3 one-step source exit.  It isolates the algebra
around Tao's triangle membership inequality: a point in a small triangle and a
large enough later vertical increment force the later point above the old
triangle's top edge, hence outside that old triangle.

It does not prove the source vertical-growth lower bound, the source-calibrated
finite exit budget, first-stopping/new-triangle compatibility, Lemma 7.9,
Lemma 7.10, the Case 3 many-whites estimate, any Proposition 7.8 case,
boundary estimate `(7.41)`, Proposition 7.8, or Tao's theorem.
-/

namespace Collatz.L715
namespace Tao

open scoped BigOperators

theorem taoSection7Case3_verticalDepth_log2_le_size_of_mem
    {Δ : TaoSection7Triangle} {p : TaoSection7Point}
    (hmem : Δ.Mem p) :
    ((Δ.verticalDepth p : ℤ) : ℝ) * Real.log 2 ≤ Δ.size := by
  have hlog9_nonneg : 0 ≤ Real.log 9 :=
    le_of_lt (Real.log_pos (by norm_num))
  have hhorizontal_nonneg :
      0 ≤ ((Δ.horizontalDepth p : ℕ) : ℝ) * Real.log 9 :=
    mul_nonneg (by positivity) hlog9_nonneg
  have hweight_le := TaoSection7Triangle.mem_weight_le_size hmem
  linarith

/--
Height-exit form of the triangle membership inequality.  The later source
growth hypothesis is explicit; the source path proof will supply it later.
-/
theorem taoSection7Case3_cornerL_lt_of_mem_and_vertical_growth_log2_gt_size
    {pointAt : ℕ → TaoSection7Point}
    {Δ : TaoSection7Triangle} {p p' : ℕ}
    (hmem : Δ.Mem (pointAt p))
    (hsize_growth :
      Δ.size <
        (((pointAt p').l - (pointAt p).l : ℤ) : ℝ) * Real.log 2) :
    Δ.cornerL < (pointAt p').l := by
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hvertical_le_size :
      ((Δ.verticalDepth (pointAt p) : ℤ) : ℝ) * Real.log 2 ≤ Δ.size :=
    taoSection7Case3_verticalDepth_log2_le_size_of_mem hmem
  have hmul_lt :
      ((Δ.verticalDepth (pointAt p) : ℤ) : ℝ) * Real.log 2 <
        (((pointAt p').l - (pointAt p).l : ℤ) : ℝ) * Real.log 2 :=
    lt_of_le_of_lt hvertical_le_size hsize_growth
  have hdepth_lt_growth_real :
      ((Δ.verticalDepth (pointAt p) : ℤ) : ℝ) <
        (((pointAt p').l - (pointAt p).l : ℤ) : ℝ) :=
    lt_of_mul_lt_mul_right hmul_lt (le_of_lt hlog2_pos)
  have hdepth_lt_growth :
      Δ.verticalDepth (pointAt p) < (pointAt p').l - (pointAt p).l := by
    exact_mod_cast hdepth_lt_growth_real
  unfold TaoSection7Triangle.verticalDepth at hdepth_lt_growth
  omega


theorem taoSection7Case3_not_mem_of_cornerL_lt
    {Δ : TaoSection7Triangle} {p : TaoSection7Point}
    (hexit_height : Δ.cornerL < p.l) :
    ¬ Δ.Mem p := by
  intro hmem
  exact not_le_of_gt hexit_height hmem.2.1


end Tao
end Collatz.L715
