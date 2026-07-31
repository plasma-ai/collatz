/-
The landed L581-PI core, instantiated on actual positive shortcut-`T` orbits.

Scratch candidate for iteration 70.5 (CONVERGE seat).  Plain `Collatz`
namespace, zero claim surface.  The filed L581 row's setting is a "positive
shortcut orbit T(x) = (3x+1)/2 (x odd), x/2 (x even)"; the landed PI core
consumes an abstract integer sequence with `hpos : ∀ n, 1 ≤ x n` and
`hT : ∀ n, x (n+1) = TInt 3 1 (x n)`, plus non-eventual-periodicity.  This
module discharges those three premises from an actual divergent positive
orbit of `collatzT`, leaving only the cell-local cofinal-tameness input.
-/
import Collatz.G2Divergence.OrbitDivergence
import Collatz.G2Divergence.L581_SupercriticalCountEscape.GlobalCapDischarge

namespace Collatz

/-! ## Positivity of the actual orbit -/

/-- The shortcut map keeps a positive value positive. -/
theorem collatzT_pos_plain {m : ℕ} (hm : 1 ≤ m) : 1 ≤ collatzT m := by
  rcases Nat.even_or_odd m with he | ho
  · have h2 : m % 2 = 0 := Nat.even_iff.mp he
    rw [collatzT_of_even h2]
    omega
  · have h2 : m % 2 = 1 := Nat.odd_iff.mp ho
    rw [collatzT_of_odd h2]
    omega

/-- Every iterate of a positive start is positive. -/
theorem collatzT_iterate_pos_plain {m : ℕ} (hm : 1 ≤ m) (k : ℕ) :
    1 ≤ collatzT^[k] m := by
  induction k with
  | zero => simpa using hm
  | succ k ih =>
      rw [Function.iterate_succ_apply']
      exact collatzT_pos_plain ih

/-! ## The integer shortcut map on cast natural values -/

/-- `TInt 3 1` agrees with `collatzT` on the image of `ℕ`: the integer
recurrence the L581 core consumes is the actual shortcut map. -/
theorem TInt_natCast_collatzT (y : ℕ) :
    TInt 3 1 ((y : ℕ) : ℤ) = ((collatzT y : ℕ) : ℤ) := by
  rcases Nat.even_or_odd y with he | ho
  · have h2 : y % 2 = 0 := Nat.even_iff.mp he
    have hnodd : ¬ Odd ((y : ℕ) : ℤ) := by
      rw [Int.odd_coe_nat]
      exact Nat.not_odd_iff_even.mpr he
    rw [TInt, if_neg hnodd, collatzT_of_even h2, Int.natCast_div]
    norm_num
  · have h2 : y % 2 = 1 := Nat.odd_iff.mp ho
    have hodd : Odd ((y : ℕ) : ℤ) := by
      rw [Int.odd_coe_nat]
      exact ho
    rw [TInt, if_pos hodd, collatzT_of_odd h2, Int.natCast_div]
    push_cast
    ring_nf

/-! ## The actual orbit as an L581 coordinate sequence -/

/-- The actual shortcut orbit of `m`, in the integer coordinates the L581
core is stated in. -/
def tOrbitInt (m n : ℕ) : ℤ := ((collatzT^[n] m : ℕ) : ℤ)

theorem tOrbitInt_pos {m : ℕ} (hm : 1 ≤ m) (n : ℕ) : 1 ≤ tOrbitInt m n := by
  have h := collatzT_iterate_pos_plain hm n
  rw [tOrbitInt]
  exact_mod_cast h

theorem tOrbitInt_step (m n : ℕ) :
    tOrbitInt m (n + 1) = TInt 3 1 (tOrbitInt m n) := by
  rw [tOrbitInt, tOrbitInt, TInt_natCast_collatzT,
    Function.iterate_succ_apply']

/-- A divergent orbit is not eventually periodic: a period would repeat a
value, and a repeat bounds the whole orbit. -/
theorem not_l581EventuallyPeriodic_of_diverges {m : ℕ}
    (hdiv : TOrbitDiverges m) :
    ¬ L581EventuallyPeriodic (tOrbitInt m) := by
  rintro ⟨a, p, hp, hper⟩
  have hrep : collatzT^[a] m = collatzT^[a + p] m := by
    have := hper 0
    simp only [tOrbitInt, Nat.add_zero] at this
    exact_mod_cast this.symm
  obtain ⟨B, hB⟩ :=
    orbit_bddAbove_of_repeat collatzT m (by omega : a < a + p) hrep
  obtain ⟨k, hk⟩ := (TOrbitDiverges_iff_unbounded m).1 hdiv B
  exact absurd (hB k) (by omega)

/-! ## The concrete face -/

/-- **The landed L581-PI core on an actual divergent positive shortcut
orbit.**  Three of the core's four premises — positivity, the integer
shortcut recurrence, and non-eventual-periodicity — are discharged from the
orbit itself; only the cell-local cofinal-tameness input remains. -/
theorem l581_pi_supercritical_count_escape_actualOrbit
    (m : ℕ) (hm : 1 ≤ m) (hdiv : TOrbitDiverges m) {r W : ℕ}
    (htame : L581TameCofinal (tOrbitInt m) r W) :
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame (tOrbitInt m) r (W + 1) N ∧
          B ≤ l581Nu (tOrbitInt m) r N) ∧
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame (tOrbitInt m) r (W + 1) N ∧
          (B : ℚ) ≤ l581S (tOrbitInt m) r N) ∧
    (∀ B : ℕ, ∃ M₀ : ℕ, ∀ M ≥ M₀,
        (B : ℚ) ≤ l581Psi (tOrbitInt m) r (W + 1) M) :=
  l581_pi_supercritical_count_escape_of_orbit
    (tOrbitInt_pos hm) (tOrbitInt_step m)
    (not_l581EventuallyPeriodic_of_diverges hdiv) htame

end Collatz
