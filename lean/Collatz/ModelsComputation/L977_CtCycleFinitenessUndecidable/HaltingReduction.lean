import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Universal
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Machines

/-!
# Reductions from the halting problem

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. `not_decidableOn_of_reduction`: a primitive recursive
family of machines in a promise class whose property tracks whether
`Code.eval (ofNat Code n) 0` is defined makes the property undecidable on the
class (Mathlib's `ComputablePred.halting_problem`). `exists_halting_rm`: one
register machine `U` halts on input `n + 1` exactly when that evaluation is
defined, and never returns to its start state.
-/

namespace Collatz.CtCycleFiniteness

open Nat.Partrec (Code)

/-- A primitive recursive family of machines in a promise class whose
property tracks the halting problem makes the property undecidable on the
class. -/
theorem not_decidableOn_of_reduction {k : ℕ} {Q : Machine → Prop} {T : ℕ → Machine}
    (hT : Primrec T) (hP : ∀ n, Promise k (T n))
    (hiff : ∀ n, Q (T n) ↔ (Code.eval (Denumerable.ofNat Code n) 0).Dom) :
    ¬ DecidableOn (Promise k) Q := by
  rintro ⟨f, hf, hdec⟩
  apply ComputablePred.halting_problem 0
  refine ComputablePred.computable_iff.mpr
    ⟨fun c => f (T (Encodable.encode c)), hf.comp (hT.to_comp.comp Computable.encode), ?_⟩
  funext c
  rw [eq_iff_iff, hdec _ (hP _), hiff, Denumerable.ofNat_encode]

/-- One register machine halts on input `n + 1` exactly when
`Code.eval (ofNat Code n) 0` is defined. -/
theorem exists_halting_rm : ∃ U : RProg, (∀ ι ∈ U, ¬ ι.Into 0) ∧
    ∀ n, Stops U.step (0, input (n + 1)) ↔ (Code.eval (Denumerable.ofNat Code n) 0).Dom := by
  have hf : Partrec fun m : ℕ => Code.eval (Denumerable.ofNat Code (m - 1)) 0 :=
    Code.eval_part.comp ((Computable.ofNat Code).comp (Primrec.pred.to_comp))
      (Computable.const 0)
  obtain ⟨U, hU0, hU⟩ := exists_rm (Nat.Partrec'.part_iff₁.mpr hf)
  exact ⟨U, hU0, fun n => by simpa using hU (n + 1)⟩

end Collatz.CtCycleFiniteness
