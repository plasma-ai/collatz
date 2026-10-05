/-
ReviewProbe706.lean -- the author's review-step statement-drift audit.

The transcription below was written at the author's review step from the
live ledger row (`math/lemmas.md`, the L683 row: "Map convention
T(x) = (3x+1)/2 for odd x, x/2 for even x, on Z_{>=1}. Every divergent
positive T-orbit has convergent reciprocal sum over its odd points:
sum_p 1/x_p < infinity -- and in fact the full actual-orbit reciprocal sum
converges.") with every piece of connector vocabulary unfolded to primitives
(`Collatz.collatzT`, iterate, `Filter.Tendsto .. atTop atTop`, the odd-time
subtype, real inverses of the casts) -- never copied from candidate module
text.
-/
import Collatz.SpinePotential.L683_GarciaTalFloor.Proof

open Filter

-- Face 1: the whole filed sentence, fully unfolded, inhabited by the claim.
example :
    ∀ n : ℕ, 1 ≤ n →
      Filter.Tendsto (fun k : ℕ => Collatz.collatzT^[k] n)
        Filter.atTop Filter.atTop →
      Summable (fun k : {k : ℕ // Odd (Collatz.collatzT^[k] n)} =>
        ((Collatz.collatzT^[k.1] n : ℕ) : ℝ)⁻¹) ∧
      Summable (fun k : ℕ => ((Collatz.collatzT^[k] n : ℕ) : ℝ)⁻¹) :=
  Collatz.L683.claim

-- Face 2: the packaged statement IS the transcription, definitionally
-- (kernel-decided equality of the two Prop terms).
example : Collatz.L683.statement =
    (∀ n : ℕ, 1 ≤ n →
      Filter.Tendsto (fun k : ℕ => Collatz.collatzT^[k] n)
        Filter.atTop Filter.atTop →
      Summable (fun k : {k : ℕ // Odd (Collatz.collatzT^[k] n)} =>
        ((Collatz.collatzT^[k.1] n : ℕ) : ℝ)⁻¹) ∧
      Summable (fun k : ℕ => ((Collatz.collatzT^[k] n : ℕ) : ℝ)⁻¹)) := rfl

-- Face 3: the map convention checked by fresh evaluation against the row's
-- T: expected [0, 2, 1, 5, 2, 8, 3, 11, 4, 14] (odd x -> (3x+1)/2,
-- even x -> x/2), computed at the author's review step before reading the
-- output.
#eval (List.range 10).map Collatz.collatzT

-- Face 4: axiom closure of the claim, printed.
#print axioms Collatz.L683.claim
