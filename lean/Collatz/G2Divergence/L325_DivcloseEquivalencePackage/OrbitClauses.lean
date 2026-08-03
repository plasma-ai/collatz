/-
The qualitative and mod-3 clauses of the filed L325 package.

The declarations are plain `Collatz` interface vocabulary, not a claim
surface.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.Coordinates
import Mathlib.Data.ZMod.Basic

namespace Collatz

/-! ## Clause (a): divergence and distinctness -/

/-- Eventual periodicity of the actual shortcut orbit, with a strictly
positive period exposed. -/
def divcloseTOrbitEventuallyPeriodic (n : ℕ) : Prop :=
  ∃ a p : ℕ, 1 ≤ p ∧
    ∀ k : ℕ, collatzT^[a + k + p] n = collatzT^[a + k] n

/-- For a positive shortcut orbit (indeed, for every natural start),
unboundedness is equivalent to convergence to infinity. -/
theorem divclose_unbounded_iff_tendsto (n : ℕ) (_hn : 1 ≤ n) :
    (∀ B : ℕ, ∃ k : ℕ, B < collatzT^[k] n) ↔ TOrbitDiverges n :=
  (TOrbitDiverges_iff_unbounded n).symm

/-- Failure of eventual periodicity forces all actual shortcut-orbit values
to be pairwise distinct. -/
theorem divclose_injective_of_not_eventually_periodic (n : ℕ) (_hn : 1 ≤ n)
    (haper : ¬ divcloseTOrbitEventuallyPeriodic n) :
    Function.Injective (fun k => collatzT^[k] n) := by
  intro i j hij
  by_contra hne
  rcases lt_or_gt_of_ne hne with hijlt | hjilt
  · apply haper
    refine ⟨i, j - i, by omega, ?_⟩
    intro k
    have hper := iterate_periodic_of_repeat collatzT n hijlt hij
      (show i ≤ i + k by omega)
    have hidx : i + k + (j - i) = (i + k) + (j - i) := by omega
    simpa [hidx] using hper
  · apply haper
    refine ⟨j, i - j, by omega, ?_⟩
    intro k
    have hper := iterate_periodic_of_repeat collatzT n hjilt hij.symm
      (show j ≤ j + k by omega)
    have hidx : j + k + (i - j) = (j + k) + (i - j) := by omega
    simpa [hidx] using hper

/-! ## Clause (b): the exact mod-3 law and its window consequences -/

/-- Exact post-jump residue law.  Casting the Syracuse recurrence to
`ZMod 3` leaves the affine sign-site `+1`; cancelling the nonzero power of
two gives `x_{j+1} = (-1)^{v_j}`. -/
theorem oddPoint_mod_three_exact (n j : ℕ) :
    ((oddPointNat n (j + 1) : ℕ) : ZMod 3) =
      (-1 : ZMod 3) ^ oddPointValuation n j := by
  have hcast :
      (2 : ZMod 3) ^ oddPointValuation n j *
          ((oddPointNat n (j + 1) : ℕ) : ZMod 3) = 1 := by
    have hraw := congrArg (fun z : ℕ => (z : ZMod 3))
      (oddPointNat_step_mul n j)
    push_cast at hraw
    have hthree : (3 : ZMod 3) = 0 := ZMod.natCast_self 3
    rw [hthree, zero_mul, zero_add] at hraw
    exact hraw
  apply (mul_left_cancel₀
    (pow_ne_zero _ (by decide : (2 : ZMod 3) ≠ 0)))
  calc
    (2 : ZMod 3) ^ oddPointValuation n j *
        ((oddPointNat n (j + 1) : ℕ) : ZMod 3) = 1 := hcast
    _ = ((2 : ZMod 3) * (-1 : ZMod 3)) ^ oddPointValuation n j := by
      have hbase : (2 : ZMod 3) * (-1 : ZMod 3) = 1 := by decide
      rw [hbase, one_pow]
    _ = (2 : ZMod 3) ^ oddPointValuation n j *
        (-1 : ZMod 3) ^ oddPointValuation n j := by
      rw [mul_pow]

/-- The filed indexing of the same congruence: for every `j ≥ 1`,
`x_j = (-1)^(v_{j-1})` modulo three. -/
theorem oddPoint_mod_three_exact_of_pos (n j : ℕ) (hj : 1 ≤ j) :
    ((oddPointNat n j : ℕ) : ZMod 3) =
      (-1 : ZMod 3) ^ oddPointValuation n (j - 1) := by
  obtain ⟨i, rfl⟩ : ∃ i : ℕ, j = i + 1 := ⟨j - 1, by omega⟩
  simpa using oddPoint_mod_three_exact n i

/-- No odd point after the initial one is divisible by three. -/
theorem oddPoint_succ_not_dvd_three (n j : ℕ) :
    ¬ 3 ∣ oddPointNat n (j + 1) := by
  intro hd
  have hleft : 3 ∣
      2 ^ oddPointValuation n j * oddPointNat n (j + 1) :=
    dvd_mul_of_dvd_right hd _
  rw [oddPointNat_step_mul] at hleft
  obtain ⟨q, hq⟩ := hleft
  omega

/-- Divisibility by three can occur only at the first extracted odd point. -/
theorem oddPoint_dvd_three_only_at_zero (n j : ℕ)
    (hd : 3 ∣ oddPointNat n j) : j = 0 := by
  cases j with
  | zero => rfl
  | succ j => exact (oddPoint_succ_not_dvd_three n j hd).elim

/-- Every positive-index interval is free of multiples of three. -/
theorem oddPoint_positive_window_not_dvd_three (n a b j : ℕ)
    (ha : 1 ≤ a) (hj : j ∈ Finset.Ico a b) :
    ¬ 3 ∣ oddPointNat n j := by
  intro hd
  have hj0 := oddPoint_dvd_three_only_at_zero n j hd
  have haj : a ≤ j := (Finset.mem_Ico.mp hj).1
  omega

end Collatz
