/-
The landed L393(a)+(b) fragment on the concrete family of actual positive
shortcut-`T` orbits.

Scratch candidate for iteration 70.5 (CONVERGE seat).  Plain `Collatz`
namespace, zero claim surface.  The L393 staging discloses two rendering
choices that live outside the kernel: (i) the fragment is stated over
ι-indexed coordinate packages, with "actual positive T-orbits instantiate
this" carried as prose; and (ii) `L393Divergent` is odd-point divergence,
identified with orbit divergence by the tier-1 L325(a) row, again as prose.
This module turns both into theorems: the concrete family is exhibited, and
the two divergence readings are proved equivalent.
-/
import Collatz.G2Divergence.OrbitDivergence
import Collatz.G2Divergence.L393_ExactFactorization.Factorization

namespace Collatz

/-! ## The two divergence readings agree -/

/-- Odd-point divergence pulls the whole orbit up with it: the odd points are
orbit values, so an unbounded odd-point sequence is an unbounded orbit, and
unbounded orbits diverge. -/
theorem TOrbitDiverges_of_oddPointValue_diverges {n : ℕ} (hn : 1 ≤ n)
    (h : L393Divergent (oddPointValue n)) :
    TOrbitDiverges n := by
  rw [TOrbitDiverges_iff_unbounded]
  intro B
  rw [L393Divergent, Filter.tendsto_atTop_atTop] at h
  obtain ⟨N, hN⟩ := h ((B : ℝ) + 1)
  refine ⟨oddPointTime n N, ?_⟩
  have hval := hN N le_rfl
  rw [oddPointTime_orbit hn N]
  have : ((B : ℝ) + 1) ≤ ((oddPointNat n N : ℕ) : ℝ) := hval
  exact_mod_cast lt_of_lt_of_le (by linarith : (B : ℝ) < (B : ℝ) + 1) this

/-- **The filed word and the fragment's hypothesis are the same condition.**
The L325(a) identification that the staging carries as prose, in the kernel:
an actual positive shortcut orbit diverges exactly when its odd points do. -/
theorem TOrbitDiverges_iff_oddPointValue_diverges {n : ℕ} (hn : 1 ≤ n) :
    TOrbitDiverges n ↔ L393Divergent (oddPointValue n) :=
  ⟨oddPointValue_diverges hn, TOrbitDiverges_of_oddPointValue_diverges hn⟩

/-! ## The concrete family -/

/-- The index type of the concrete family: every positive start. -/
def L393OrbitIndex : Type := {m : ℕ // 1 ≤ m}

/-- Odd-point coordinates of the actual orbit indexed by its start. -/
noncomputable def l393OrbitValue (o : L393OrbitIndex) : ℕ → ℝ :=
  oddPointValue o.1

/-- Syracuse valuations of the actual orbit indexed by its start. -/
def l393OrbitValuation (o : L393OrbitIndex) : ℕ → ℕ :=
  oddPointValuation o.1

theorem l393OrbitValue_pos (o : L393OrbitIndex) (j : ℕ) :
    0 < l393OrbitValue o j :=
  oddPointValue_pos o.2 j

theorem l393OrbitValue_step (o : L393OrbitIndex) (j : ℕ) :
    l393OrbitValue o (j + 1) =
      (3 * l393OrbitValue o j + 1) / (2 : ℝ) ^ l393OrbitValuation o j :=
  oddPointValue_step o.1 j

/-- **Clause (b)'s identification, on the concrete family.**  `kill(DIV)` for
actual positive shortcut orbits is exactly emptiness of the whole
cofinally-tame side — with no abstract coordinate package left: the family is
the set of actual positive starts, and its coordinates are the Syracuse odd
points of the actual orbit. -/
theorem l393_killDIV_iff_wholeTameSideEmpty_actualOrbits :
    L393KillDIV l393OrbitValue (fun o => l393Ratio (l393OrbitValuation o)) ↔
      L393WholeTameSideEmpty l393OrbitValue
        (fun o => l393Ratio (l393OrbitValuation o)) :=
  l393_killDIV_iff_wholeTameSideEmpty_syracuse l393OrbitValue
    l393OrbitValuation l393OrbitValue_pos l393OrbitValue_step

/-- The same statement read back in orbit language: `kill(DIV)` over actual
orbits says no divergent orbit is cofinally tame with divergent reciprocal
mass, and the identification says it is equivalent to no divergent orbit
being cofinally tame at all. -/
theorem l393_wholeTameSideEmpty_actualOrbits_iff :
    L393WholeTameSideEmpty l393OrbitValue
        (fun o => l393Ratio (l393OrbitValuation o)) ↔
      ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n →
        ¬ L393CofinallyTame (l393Ratio (oddPointValuation n)) := by
  constructor
  · intro h n hn hdiv
    exact h ⟨n, hn⟩ ((TOrbitDiverges_iff_oddPointValue_diverges hn).1 hdiv)
  · intro h o hdiv
    exact h o.1 o.2
      ((TOrbitDiverges_iff_oddPointValue_diverges o.2).2 hdiv)

end Collatz
