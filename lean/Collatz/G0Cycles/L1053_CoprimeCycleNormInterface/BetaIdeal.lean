/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/BetaIdeal.lean -- helper module of the
proof of claim L1053: the ideal (beta) of R.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.DeltaFacts

open Polynomial

namespace Collatz.L1053

/-- `beta = alpha^A - 3` as an element of `R`. -/
def betaR (α : ℝ) (A : ℕ) : ringR α :=
  ⟨α ^ A - 3, Subring.sub_mem _ (Subring.pow_mem _ (alpha_mem_ringR α) A)
    (by have := natCast_mem (ringR α) 3; simpa using this)⟩

theorem betaIdeal_eq (α : ℝ) (A : ℕ) : betaIdeal α A = Ideal.span {betaR α A} := by
  unfold betaIdeal
  congr 1
  ext b
  simp [betaR, Subtype.ext_iff]

theorem mem_betaIdeal_iff (α : ℝ) (A : ℕ) (x : ringR α) :
    x ∈ betaIdeal α A ↔ ∃ r : ringR α, (x : ℝ) = (α ^ A - 3) * r := by
  rw [betaIdeal_eq, Ideal.mem_span_singleton']
  constructor
  · rintro ⟨r, rfl⟩
    exact ⟨r, by simp [betaR, mul_comm]⟩
  · rintro ⟨r, hr⟩
    exact ⟨r, Subtype.ext (by simp [betaR, hr, mul_comm])⟩

end Collatz.L1053
