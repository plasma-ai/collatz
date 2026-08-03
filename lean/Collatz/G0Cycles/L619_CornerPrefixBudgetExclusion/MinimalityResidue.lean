/-
Row 461 clause (ii) for L619: the mod-4 minimality residue.

Filed sentence (`math/lemmas.md` row 461, read live): "(ii, minimality residue)
a nontrivial T-cycle minimum x > 1 is odd with x == 3 (mod 4): odd x == 1
(mod 4), x > 1 has T^2(x) = (3x+1)/4 < x; so the class enumeration over
x == 3 (mod 4) prefixes loses no corner-cell cycle minimum."

Stage 1's core deliberately left this clause unrendered.  It is proved here as
plain declarations: no `Collatz.L619` claim surface, no `Statement/Proof/
Fidelity`, no pin, no tier assertion.  Nothing here concerns another cell,
`k > 122`, or the sieve's word-descent branch.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.Constants
import Collatz.G0Cycles.L1_CycleBijection.Statement

namespace Collatz.CornerPrefixBudget

/-- One even shortcut step strictly descends. -/
theorem collatzT_lt_of_even {x : ℕ} (h : x % 2 = 0) (hx : 0 < x) :
    collatzT x < x := by
  rw [collatzT_of_even h]
  omega

/-- The filed two-step value at `x ≡ 1 (mod 4)`, stated division-free:
`4·T²(x) = 3x + 1`, i.e. the row's `T²(x) = (3x+1)/4`. -/
theorem four_mul_collatzT_two_of_one_mod_four {x : ℕ} (h : x % 4 = 1) :
    4 * collatzT (collatzT x) = 3 * x + 1 := by
  have hx : x % 2 = 1 := by omega
  have hstep : 2 * collatzT x = 3 * x + 1 := by
    rw [collatzT_of_odd hx]; omega
  have heven : collatzT x % 2 = 0 := by omega
  have hstep2 : 2 * collatzT (collatzT x) = collatzT x := by
    rw [collatzT_of_even heven]; omega
  omega

/-- Two shortcut steps strictly descend from an `x ≡ 1 (mod 4)`, `x > 1`. -/
theorem collatzT_two_lt_of_one_mod_four {x : ℕ} (h : x % 4 = 1) (hx : 1 < x) :
    collatzT (collatzT x) < x := by
  have := four_mul_collatzT_two_of_one_mod_four h
  omega

theorem collatzT_iterate_two (x : ℕ) :
    collatzT^[2] x = collatzT (collatzT x) := by
  simp [Function.iterate_succ_apply']

/-- **Row 461 clause (ii), primitive form.**  Any `x > 1` that is minimal along
its own shortcut orbit is odd and `≡ 3 (mod 4)`.  Only orbit minimality is
consumed: no closure hypothesis, no cell, no window. -/
theorem orbit_min_three_mod_four {x : ℕ} (hx : 1 < x)
    (hmin : ∀ i, x ≤ collatzT^[i] x) : x % 4 = 3 := by
  have hodd : x % 2 = 1 := by
    by_contra hcon
    have heven : x % 2 = 0 := by omega
    have hlt := collatzT_lt_of_even heven (by omega)
    have hge := hmin 1
    rw [Function.iterate_one] at hge
    omega
  have hnot_one : x % 4 ≠ 1 := by
    intro h1
    have hlt := collatzT_two_lt_of_one_mod_four h1 hx
    have hge := hmin 2
    rw [collatzT_iterate_two] at hge
    omega
  omega

/-- The shortcut orbit of a cycle element stays in the cycle. -/
theorem iterate_mem_of_isCycle {Γ : Finset ℕ} (hΓ : IsCycle collatzT Γ)
    {x : ℕ} (hxΓ : x ∈ Γ) : ∀ i, collatzT^[i] x ∈ Γ := by
  intro i
  induction i with
  | zero => simpa using hxΓ
  | succ i ih =>
      rw [Function.iterate_succ_apply']
      exact hΓ.2.2.1 _ ih

/-- **Row 461 clause (ii), in the resident `IsCycle` vocabulary.**  The least
element of a `collatzT`-cycle, when it exceeds `1`, is `≡ 3 (mod 4)`.  Hence
enumerating shared-prefix classes over `x ≡ 3 (mod 4)` loses no `T`-cycle
minimum -- at the corner cell or at any other. -/
theorem cycle_min_three_mod_four {Γ : Finset ℕ} (hΓ : IsCycle collatzT Γ)
    {x : ℕ} (hxΓ : x ∈ Γ) (hmin : ∀ y ∈ Γ, x ≤ y) (hx : 1 < x) :
    x % 4 = 3 :=
  orbit_min_three_mod_four hx
    fun i => hmin _ (iterate_mem_of_isCycle hΓ hxΓ i)

/-- Contrapositive packaging: an `x ≡ 1 (mod 4)` with `x > 1` is never the least
element of a `collatzT`-cycle.  This is the form the class enumeration consumes:
skipping the `x ≡ 1 (mod 4)` residue drops no cycle minimum. -/
theorem not_cycle_min_of_one_mod_four {Γ : Finset ℕ} (hΓ : IsCycle collatzT Γ)
    {x : ℕ} (hxΓ : x ∈ Γ) (hx : 1 < x) (h1 : x % 4 = 1) :
    ¬ (∀ y ∈ Γ, x ≤ y) := by
  intro hmin
  have := cycle_min_three_mod_four hΓ hxΓ hmin hx
  omega

end Collatz.CornerPrefixBudget
