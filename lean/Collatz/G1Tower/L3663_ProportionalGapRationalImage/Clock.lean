/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Clock.lean -- the clock
identity `proj(theta_0(k)) = 2^(R_k + k) / a^(S_(k+1) - 10)` comparing the
power-basis projection of the Theta coefficients with the clocks of L3650.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Tail

namespace Collatz.L3663

open Polynomial Collatz.L3650

/-- the `t`-exponent `26 T0(k) + 295 k = 13k² + 282k` of `θ_0(k)` -/
def nk (k : ℕ) : ℕ := 26 * T0 k + 295 * k

/-- `v₂` correction of the projection weight -/
def wl (r : ℕ) : ℕ := if r = 0 ∨ r = 3 then 0 else 1

theorem T0_add_ten (k : ℕ) : T0 (k + 10) = T0 k + 10 * k + 45 := by
  have h1 := two_T0_int (k + 10)
  have h2 := two_T0_int k
  have : (T0 (k + 10) : ℤ) = T0 k + 10 * k + 45 := by push_cast at h1 h2; nlinarith
  exact_mod_cast this

theorem nk_add_ten (k : ℕ) : nk (k + 10) = nk k + 260 * k + 4120 := by
  unfold nk; rw [T0_add_ten]; ring

theorem clockS_two (i : ℕ) : 2 * clockS i = i * (i + 19) := by
  unfold clockS
  obtain ⟨r, hr⟩ := Nat.even_mul_succ_self i
  have e : i * (i + 19) = i * (i + 1) + 18 * i := by ring
  omega

theorem clockR_add_ten (k : ℕ) : clockR (k + 10) + (k + 10) = clockR k + k + 13 * k + 206 := by
  have h1 := clockS_two (k + 10)
  have h2 := clockS_two k
  have hS : clockS (k + 10) = clockS k + 10 * k + 145 := by nlinarith
  unfold clockR
  rw [hS, clockG_add_ten]
  omega

theorem clock_E (k : ℕ) :
    (nk k % 20 = 0 ∨ nk k % 20 = 3 ∨ nk k % 20 = 8 ∨ nk k % 20 = 11 ∨ nk k % 20 = 15 ∨
      nk k % 20 = 16) ∧ nk k / 20 + wl (nk k % 20) = clockR k + k := by
  obtain ⟨q, r, hr, rfl⟩ : ∃ q r, r < 10 ∧ k = r + 10 * q :=
    ⟨k / 10, k % 10, by omega, by omega⟩
  induction q with
  | zero =>
    interval_cases r <;>
      simp [nk, T0, clockR, clockS, clockG, Finset.sum_range_succ, gStep_eq, wl]
  | succ q ih =>
    have e : r + 10 * (q + 1) = (r + 10 * q) + 10 := by ring
    rw [e, nk_add_ten]
    have h2 := clockR_add_ten (r + 10 * q)
    obtain ⟨h3, h4⟩ := ih
    refine ⟨by omega, ?_⟩
    have : (nk (r + 10 * q) + 260 * (r + 10 * q) + 4120) % 20 = nk (r + 10 * q) % 20 := by omega
    rw [this]
    omega


theorem projWeight_eq {r : ℕ} (hr : r = 0 ∨ r = 3 ∨ r = 8 ∨ r = 11 ∨ r = 15 ∨ r = 16) :
    projWeight r = (2 : ℚ) ^ (wl r) := by
  rcases hr with rfl | rfl | rfl | rfl | rfl | rfl <;> simp [projWeight, wl]

theorem proj_theta0 (a k : ℕ) :
    proj (thetaCoeff a 0 k) =
      (2 : ℚ) ^ (clockR k + k) * (((a : ℚ) ^ (T0 k + 11 * k))⁻¹) := by
  rw [thetaCoeff_zero', proj_mono]
  obtain ⟨hr, hE⟩ := clock_E k
  have e1 : ((26 * T0 k + 295 * k : ℕ) : ℤ) = (nk k : ℤ) := rfl
  rw [e1]
  have e2 : (((nk k : ℕ) : ℤ) % 20).toNat = nk k % 20 := by omega
  have e3 : ((nk k : ℕ) : ℤ) / 20 = ((nk k / 20 : ℕ) : ℤ) := by omega
  rw [e2, e3, zpow_natCast, projWeight_eq hr, ← hE, pow_add]
  ring

end Collatz.L3663
