import Collatz.SpinePotential.L683_GarciaTalFloor.Fidelity

open Filter

namespace Collatz.L683FidelityAudit

-- The map branches and the constants 3, 1, and 2 are definitionally exact.
example (n : ℕ) :
    collatzT n = if n % 2 = 0 then n / 2 else (3 * n + 1) / 2 := rfl

example : collatzT 1 = 2 ∧ collatzT 2 = 1 ∧ collatzT 3 = 5 ∧ collatzT 4 = 2 := by
  decide

-- "Divergent" is the actual shortcut clock tending to infinity.
example (n : ℕ) :
    TOrbitDiverges n ↔
      Tendsto (fun k => collatzT^[k] n) atTop atTop := Iff.rfl

-- Independent primitive transcription of every positive mathematical atom.
example :
    L683.statement ↔
      ∀ n : ℕ, 1 ≤ n →
        Tendsto (fun k => collatzT^[k] n) atTop atTop →
          Summable
              (fun k : {i : ℕ // Odd (collatzT^[i] n)} =>
                (((collatzT^[k.1] n : ℕ) : ℝ))⁻¹) ∧
            Summable (fun k : ℕ => (((collatzT^[k] n : ℕ) : ℝ))⁻¹) :=
  Iff.rfl

-- The odd-time domain is not empty; in fact the imported equivalence is a
-- bijection from all naturals, so an empty/finite subtype cannot trivialize it.
example (n : ℕ) (hn : 1 ≤ n) : Nonempty (OddTOrbitTime n) :=
  ⟨oddPointTimeEquiv n hn 0⟩

example (n : ℕ) (hn : 1 ≤ n) :
    Function.Bijective (fun j : ℕ => oddPointTimeEquiv n hn j) :=
  (oddPointTimeEquiv n hn).bijective

-- Positivity prevents the real inverse-at-zero convention from producing a
-- zero reciprocal on the quantified domain.
example {n k : ℕ} (hn : 1 ≤ n) : 0 < tOrbitReciprocal n k := by
  unfold tOrbitReciprocal
  apply inv_pos.mpr
  exact_mod_cast (collatzT_iterate_pos (n := n) (k := k) hn)

-- Global logical vacuity if no divergent orbit exists is exactly the disclosed
-- conditional shape of the ledger row, not a definitional collapse.
example
    (hnone : ∀ n : ℕ, 1 ≤ n → ¬ TOrbitDiverges n) :
    L683.statement := by
  intro n hn hdiv
  exact (hnone n hn hdiv).elim

-- atTop/Tendsto itself is nontrivial and has ordinary witnesses.
example : Tendsto (fun k : ℕ => k) atTop atTop := tendsto_id

#eval [collatzT 0, collatzT 1, collatzT 2, collatzT 3, collatzT 4]
#check Collatz.L683.statement
#check Collatz.L683.claim_from_census
#check Collatz.L683.claim_from_dyadic
#check Collatz.L683.claim
#print axioms Collatz.L683.statement_iff_garciaTalFloor
#print axioms Collatz.L683.claim_from_census
#print axioms Collatz.L683.claim_from_dyadic
#print axioms Collatz.L683.claim

end Collatz.L683FidelityAudit
