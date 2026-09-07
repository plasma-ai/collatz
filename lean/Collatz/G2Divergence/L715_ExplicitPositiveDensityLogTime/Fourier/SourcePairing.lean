import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.Character

/-!
# L715 support: Fourier.SourcePairing

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Fourier/Section7SourcePairing.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Source Pairing

This leaf records the deterministic pairing of an exact Geom(2) valuation
list into the adjacent sums used by Tao's Pascal/Hold reduction.  An odd final
valuation is retained separately rather than discarded.
-/

namespace Collatz.L715
namespace Tao


/-- The unconditioned source Pascal law, defined as the sum of two independent
positive Geom(2) variables. -/
noncomputable def taoSection7PascalSourcePMF : PMF ℕ :=
  geom2PNat.bind fun a =>
    geom2PNat.map fun b => (a : ℕ) + (b : ℕ)

/-- Exact-length iid lists from the unconditioned source Pascal law. -/
noncomputable def taoSection7PascalSourceListPMF : ℕ → PMF (List ℕ)
  | 0 => PMF.pure []
  | m + 1 => taoSection7PascalSourcePMF.bind fun b =>
      (taoSection7PascalSourceListPMF m).map fun bs => b :: bs

theorem taoSection7PascalSourceListPMF_succ_apply_cons
    (m b : ℕ) (bs : List ℕ) :
    taoSection7PascalSourceListPMF (m + 1) (b :: bs) =
      taoSection7PascalSourcePMF b *
        taoSection7PascalSourceListPMF m bs := by
  classical
  rw [taoSection7PascalSourceListPMF, PMF.bind_apply]
  have hmap : ∀ b' : ℕ,
      ((taoSection7PascalSourceListPMF m).map fun cs => b' :: cs)
          (b :: bs) =
        if b = b' then taoSection7PascalSourceListPMF m bs else 0 := by
    intro b'
    rw [PMF.map_apply]
    by_cases h : b = b'
    · subst b'
      rw [tsum_eq_single bs]
      · simp
      · intro cs hcs
        have hc : ¬ b :: bs = b :: cs := by
          intro hcons
          exact hcs (List.cons.inj hcons).2.symm
        simp [hc]
    · have hnone : ∀ cs : List ℕ, ¬ b :: bs = b' :: cs := by
        intro cs hcons
        exact h (List.cons.inj hcons).1
      simp [h, hnone]
  calc
    (∑' b' : ℕ,
        taoSection7PascalSourcePMF b' *
          ((taoSection7PascalSourceListPMF m).map fun cs => b' :: cs)
            (b :: bs)) =
        ∑' b' : ℕ,
          taoSection7PascalSourcePMF b' *
            (if b = b' then taoSection7PascalSourceListPMF m bs else 0) := by
      apply tsum_congr
      intro b'
      rw [hmap b']
    _ = taoSection7PascalSourcePMF b *
          taoSection7PascalSourceListPMF m bs := by
      rw [tsum_eq_single b]
      · simp
      · intro b' hb'
        simp [hb'.symm]

theorem taoSection7PascalSourceListPMF_succ_apply_nil (m : ℕ) :
    taoSection7PascalSourceListPMF (m + 1) [] = 0 := by
  rw [taoSection7PascalSourceListPMF, PMF.bind_apply]
  rw [ENNReal.tsum_eq_zero]
  intro b
  have hmap :
      ((taoSection7PascalSourceListPMF m).map fun bs => b :: bs) [] = 0 := by
    rw [PMF.map_apply, ENNReal.tsum_eq_zero]
    intro bs
    simp
  rw [hmap, mul_zero]


end Tao
end Collatz.L715
