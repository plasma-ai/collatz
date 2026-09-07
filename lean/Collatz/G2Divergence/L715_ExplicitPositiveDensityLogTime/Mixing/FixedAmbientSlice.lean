import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.FixedSliceCollision
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HeadEntropyScalar
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HeadGateIndex

/-!
# L715 support: Mixing.FixedAmbientSlice

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/FixedAmbientSlice.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 6 Fixed-Ambient Slice

The fixed-slice Fourier theorem is parametrized by a tail length `T`, so its
ambient group is written `ZMod (3^(T+(k+1)))`.  Aggregation instead fixes one
ambient level `n` while `k` varies.  This leaf defines the direct length-`n`
source gate, identifies it with the checked head-tail slice, and transports
the polynomial estimate to a single function space `ZMod (3^n) → ℝ`.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Direct fixed-ambient source gate.  Exact source length is retained in the
predicate even though the iid list PMF supplies it on support. -/
noncomputable def taoSection6FixedAmbientGate
    (CA : ℝ) (n k l : ℕ) (full : List ℕ+) : Prop :=
  full.length = n ∧
    taoSection6HeadGate CA n k l (full.take (k + 1))

/-- Direct fixed-ambient Option law, with rejected source mass at `none`. -/
noncomputable def taoSection6FixedAmbientPMF
    (CA : ℝ) (n k l : ℕ) : PMF (Option (ZMod (3 ^ n))) :=
  taoGatedOptionPMF
    (geom2PNatListPMF n)
    (taoSection6FixedAmbientGate CA n k l)
    (taoSection7OffsetZMod n)

/-- Accepted fixed-ambient source mass at one residue. -/
noncomputable def taoSection6FixedAmbientSubmass
    (CA : ℝ) (n k l : ℕ) (x : ZMod (3 ^ n)) : ℝ :=
  (taoSection6FixedAmbientPMF CA n k l (some x)).toReal

/-- At an additive ambient level, the direct exact-length law is the existing
head-tail gated source law.  Unsupported source lengths contribute zero to
both maps. -/
theorem taoSection6FixedAmbientPMF_add_eq_gatedSourcePMF
    (CA : ℝ) (T k l : ℕ) :
    taoSection6FixedAmbientPMF CA (T + (k + 1)) k l =
      taoSection6GatedSourcePMF CA T k l := by
  apply PMF.ext
  intro y
  unfold taoSection6FixedAmbientPMF taoSection6GatedSourcePMF
  unfold taoGatedOptionPMF
  rw [PMF.map_apply, PMF.map_apply]
  apply tsum_congr
  intro full
  by_cases hlength : full.length = T + (k + 1)
  · by_cases hgate :
        taoSection6HeadGate CA (T + (k + 1)) k l
          (full.take (k + 1))
    · simp [taoSection6FixedAmbientGate, taoGatedOptionKey, hlength, hgate]
    · simp [taoSection6FixedAmbientGate, taoGatedOptionKey, hlength, hgate]
  · have hzero : geom2PNatListPMF (T + (k + 1)) full = 0 :=
      geom2PNatListPMF_apply_eq_zero_of_length_ne _ _ hlength
    simp [hzero]

/-- Pointwise fixed-ambient identification with the checked head-tail slice. -/
theorem taoSection6FixedAmbientSubmass_add_eq_gatedSourceSubmass
    (CA : ℝ) (T k l : ℕ) (x : ZMod (3 ^ (T + (k + 1)))) :
    taoSection6FixedAmbientSubmass CA (T + (k + 1)) k l x =
      taoSection6GatedSourceSubmass CA T k l x := by
  unfold taoSection6FixedAmbientSubmass taoSection6GatedSourceSubmass
  rw [taoSection6FixedAmbientPMF_add_eq_gatedSourcePMF]


end

end Tao
end Collatz.L715
