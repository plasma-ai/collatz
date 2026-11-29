/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/RootUnits.lean -- helper module of the
proof of claim L1053: roots of 2 and 3 in a ring with 2^A = 3^K.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.Evaluation

open Polynomial

namespace Collatz.L1053

/-- In a commutative ring with `2^A = 3^K` and `A, K` coprime, `2` and `3` units: there is a unit
`G = 2^u 3^v` with `G^K = 2` and `G^A = 3`. -/
theorem exists_root_units {R : Type*} [CommRing R] {A K : ℕ} (hcop : Nat.Coprime A K)
    (U2 U3 : Rˣ) (h : U2 ^ A = U3 ^ K) :
    ∃ u v : ℤ, u * (K : ℤ) + v * (A : ℤ) = 1 ∧ (U2 ^ u * U3 ^ v) ^ K = U2 ∧
      (U2 ^ u * U3 ^ v) ^ A = U3 := by
  obtain ⟨u, v, huv⟩ : IsCoprime (K : ℤ) (A : ℤ) := by
    rw [Nat.isCoprime_iff_coprime]; exact hcop.symm
  have h' : U2 ^ (A : ℤ) = U3 ^ (K : ℤ) := by rw [zpow_natCast, zpow_natCast]; exact h
  have p1 : ∀ (x : Rˣ) (m : ℤ) (k : ℕ), (x ^ m) ^ k = x ^ (m * (k : ℤ)) := by
    intro x m k; rw [← zpow_natCast, ← zpow_mul]
  refine ⟨u, v, huv, ?_, ?_⟩
  · have e1 : U3 ^ (v * (K : ℤ)) = U2 ^ ((A : ℤ) * v) := by
      rw [mul_comm v, zpow_mul, ← h', ← zpow_mul]
    rw [mul_pow, p1, p1, e1, ← zpow_add]
    have : u * (K : ℤ) + (A : ℤ) * v = 1 := by linarith
    rw [this, zpow_one]
  · have e1 : U2 ^ (u * (A : ℤ)) = U3 ^ ((K : ℤ) * u) := by
      rw [mul_comm u, zpow_mul, h', ← zpow_mul]
    rw [mul_pow, p1, p1, e1, ← zpow_add]
    have : (K : ℤ) * u + v * (A : ℤ) = 1 := by linarith
    rw [this, zpow_one]

end Collatz.L1053

namespace Collatz.L1053

theorem eq_zpow_mul_zpow {R : Type*} [CommGroup R] {A K : ℕ} (X Y Z : R) (u v : ℤ)
    (huv : u * (K : ℤ) + v * (A : ℤ) = 1) (h1 : X ^ K = Y) (h2 : X ^ A = Z) :
    X = Y ^ u * Z ^ v := by
  rw [← h1, ← h2, ← zpow_natCast, ← zpow_natCast, ← zpow_mul, ← zpow_mul, ← zpow_add, mul_comm (K : ℤ) u, mul_comm (A : ℤ) v, huv, zpow_one]

end Collatz.L1053
