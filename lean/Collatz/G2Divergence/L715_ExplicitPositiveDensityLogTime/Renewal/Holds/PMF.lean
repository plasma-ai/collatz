import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.PascalPrimeList
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Holds.Point

/-!
# L715 support: Renewal.Holds.PMF

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/HoldPMF.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Hold PMF

This module defines the stochastic `Hold` law from Tao Section 7.3 as a
Geom(4) first-hit index together with an iid Pascal-prime source prefix.  It is
kept free of Fourier, Q-finite, and source-list bridge imports.
-/

namespace Collatz.L715
namespace Tao

/-- Prefix sum together with the terminal Pascal-prime value `3`. -/
def taoSection7HoldTerminalSum (pre : List ℕ) : ℕ :=
  pre.sum + 3

/-- Renewal point produced by a no-three Pascal-prime prefix before the terminal `3`. -/
def taoSection7HoldPointOfPrefix (m : ℕ) (pre : List ℕ) :
    TaoSection7RenewalPoint :=
  { j := ⟨m + 1, Nat.succ_pos m⟩
    l := Int.ofNat (taoSection7HoldTerminalSum pre) }

@[simp] theorem taoSection7HoldPointOfPrefix_j (m : ℕ) (pre : List ℕ) :
    (taoSection7HoldPointOfPrefix m pre).j =
      ⟨m + 1, Nat.succ_pos m⟩ :=
  rfl

@[simp] theorem taoSection7HoldPointOfPrefix_l (m : ℕ) (pre : List ℕ) :
    (taoSection7HoldPointOfPrefix m pre).l =
      Int.ofNat (taoSection7HoldTerminalSum pre) :=
  rfl


/-- The Section 7 `Hold` PMF: miss count from `Geom(4)` and source prefix of that length. -/
noncomputable def taoSection7HoldPMF : PMF TaoSection7RenewalPoint :=
  geom4Nat.bind fun m =>
    (taoSection7PascalPrimeSourceListPMF m).map
      fun pre => taoSection7HoldPointOfPrefix m pre

/--
Source-prefix law before pushing forward to renewal points.  Keeping the miss
count `m` and prefix `pre` together avoids any injectivity assumption about
`taoSection7HoldPointOfPrefix`.
-/
noncomputable def taoSection7HoldSourcePrefixPMF : PMF (ℕ × List ℕ) :=
  geom4Nat.bind fun m =>
    (taoSection7PascalPrimeSourceListPMF m).map fun pre => (m, pre)

theorem taoSection7HoldPMF_eq_sourcePrefixPMF_map :
    taoSection7HoldPMF =
      taoSection7HoldSourcePrefixPMF.map
        (fun x => taoSection7HoldPointOfPrefix x.1 x.2) := by
  unfold taoSection7HoldPMF taoSection7HoldSourcePrefixPMF
  rw [PMF.map_bind]
  congr
  funext m
  rw [PMF.map_comp]
  rfl

theorem taoSection7HoldSourcePrefixPMF_apply
    (m : ℕ) (pre : List ℕ) :
    taoSection7HoldSourcePrefixPMF (m, pre) =
      geom4Nat m * taoSection7PascalPrimeSourceListPMF m pre := by
  rw [taoSection7HoldSourcePrefixPMF, PMF.bind_apply]
  rw [tsum_eq_single m]
  · congr 1
    rw [PMF.map_apply]
    rw [tsum_eq_single pre]
    · simp
    · intro pre' hpre'
      have hpair : ¬ (m, pre) = (m, pre') := by
        intro h
        exact hpre' (Prod.ext_iff.mp h).2.symm
      simp [hpair]
  · intro m' hm'
    have hmap_zero :
        ((taoSection7PascalPrimeSourceListPMF m').map fun pre' => (m', pre'))
          (m, pre) = 0 := by
      rw [PMF.map_apply, ENNReal.tsum_eq_zero]
      intro pre'
      have hpair : ¬ (m, pre) = (m', pre') := by
        intro h
        exact hm' (Prod.ext_iff.mp h).1.symm
      simp [hpair]
    rw [hmap_zero, mul_zero]

theorem taoSection7HoldSourcePrefixPMF_apply_toReal
    (m : ℕ) (pre : List ℕ) :
    (taoSection7HoldSourcePrefixPMF (m, pre)).toReal =
      taoSection7Geom4MissMass m *
        (taoSection7PascalPrimeSourceListPMF m pre).toReal := by
  rw [taoSection7HoldSourcePrefixPMF_apply]
  rw [ENNReal.toReal_mul]
  rw [geom4Nat_apply_toReal]
  rfl

/-- The `Hold` law gives zero mass to negative vertical increments. -/
theorem taoSection7HoldPMF_apply_eq_zero_of_l_neg
    {h : TaoSection7RenewalPoint} (hl : h.l < 0) :
    taoSection7HoldPMF h = 0 := by
  rw [taoSection7HoldPMF, PMF.bind_apply, ENNReal.tsum_eq_zero]
  intro m
  have hmap_zero :
      ((taoSection7PascalPrimeSourceListPMF m).map
        fun pre => taoSection7HoldPointOfPrefix m pre) h = 0 := by
    rw [PMF.map_apply, ENNReal.tsum_eq_zero]
    intro pre
    have hnot : h ≠ taoSection7HoldPointOfPrefix m pre := by
      intro heq
      have hnonneg : (0 : ℤ) ≤ (taoSection7HoldPointOfPrefix m pre).l := by
        rw [taoSection7HoldPointOfPrefix_l]
        exact Int.natCast_nonneg _
      rw [← heq] at hnonneg
      exact (not_lt_of_ge hnonneg) hl
    simp [hnot]
  simp [hmap_zero]


/-- Statement surface for the first-coordinate law of `Hold`. -/
def taoSection7HoldPMF_map_j_eq_geom4PNat : Prop :=
  taoSection7HoldPMF.map (fun p => p.j) = geom4PNat

/-- Checked first-coordinate law of the Section 7 `Hold` PMF. -/
theorem taoSection7HoldPMF_map_j_eq_geom4PNat_checked :
    taoSection7HoldPMF_map_j_eq_geom4PNat := by
  unfold taoSection7HoldPMF_map_j_eq_geom4PNat taoSection7HoldPMF geom4PNat
  rw [PMF.map_bind]
  congr
  funext m
  rw [PMF.map_comp]
  change PMF.map (fun _ : List ℕ => (⟨m + 1, Nat.succ_pos m⟩ : ℕ+))
    (taoSection7PascalPrimeSourceListPMF m) = PMF.pure _
  exact PMF.map_const (taoSection7PascalPrimeSourceListPMF m)
    (⟨m + 1, Nat.succ_pos m⟩ : ℕ+)


end Tao
end Collatz.L715
