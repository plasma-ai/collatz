/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/RingPart.lean -- helper module of the
proof of claim L1053: the quotient and divisibility part.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.BetaIdeal

open Polynomial

namespace Collatz.L1053

section RingPart

variable {K : ℕ} (e : ℕ → ℕ) (hK : 0 < K) (he : ∀ i < K, 1 ≤ e i) {α : ℝ} (hα0 : 0 < α)
  (hαK : α ^ K = 2) (hcop : Nat.Coprime (prefixSum e K) K)
include hK he hα0 hαK hcop

theorem natAbs_delta_coprime :
    Nat.Coprime 2 (delta K e).natAbs ∧ Nat.Coprime 3 (delta K e).natAbs := by
  obtain ⟨hodd, h3⟩ := delta_facts e hK he
  constructor
  · rw [Nat.coprime_two_left]
    exact Int.natAbs_odd.mpr hodd
  · rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    intro h
    exact h3 (by exact_mod_cast (Int.natCast_dvd.mpr h))

theorem ring_part_data :
    ∃ (E : ringR α →+* ZMod (delta K e).natAbs) (G : (ZMod (delta K e).natAbs)ˣ),
      (G : ZMod (delta K e).natAbs) ^ K = 2 ∧ (G : ZMod (delta K e).natAbs) ^ prefixSum e K = 3 ∧
      (∀ c : ℤ, ∃ x : ringR α, (x : ℝ) = α ^ c ∧ E x = ((G ^ c : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs)) ∧
      (∀ x : ringR α, x ∈ betaIdeal α (prefixSum e K) ↔ E x = 0) ∧
      Nonempty ((ringR α ⧸ betaIdeal α (prefixSum e K)) ≃+* ZMod (delta K e).natAbs) := by
  obtain ⟨h2, h3⟩ := natAbs_delta_coprime e hK he hα0 hαK hcop
  obtain ⟨E, G, hG1, hG2, hz, -, hker, hiso⟩ :=
    exists_ev_data hK hα0 hαK hcop (n := (delta K e).natAbs) rfl h2 h3
  exact ⟨E, G, hG1, hG2, hz, hker, hiso⟩

theorem divisibility_part :
    bigF K e α ∈ ringR α ∧
      (delta K e ∣ rho K e ↔
        ∃ r ∈ ringR α, bigF K e α = (α ^ prefixSum e K - 3) * r) := by
  obtain ⟨E, G, hG1, hG2, hz, hker, -⟩ := ring_part_data e hK he hα0 hαK hcop
  choose x hx1 hx2 using fun i : ℕ => hz ((K : ℤ) * prefixSum e i - prefixSum e K * i)
  set FR : ringR α := ∑ i ∈ Finset.range K, x i with hFR
  have hFRc : (FR : ℝ) = bigF K e α := by
    simp [hFR, bigF, hx1]
  have hEF : (3 : ZMod (delta K e).natAbs) ^ (K - 1) * E FR = ((rho K e : ℤ) : ZMod (delta K e).natAbs) := by
    rw [hFR, map_sum, Finset.mul_sum]
    simp only [rho, Int.cast_sum, Int.cast_mul, Int.cast_pow, Int.cast_ofNat]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hi' : i < K := Finset.mem_range.mp hi
    have h1 : ((G ^ ((K : ℤ) * prefixSum e i - prefixSum e K * i) : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs) * 3 ^ i =
        2 ^ prefixSum e i := by
      calc ((G ^ ((K : ℤ) * prefixSum e i - prefixSum e K * i) : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs) * 3 ^ i
          = ((G ^ ((K : ℤ) * prefixSum e i - prefixSum e K * i) : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs) *
              (((G : ZMod (delta K e).natAbs)) ^ prefixSum e K) ^ i := by rw [hG2]
        _ = ((G ^ ((K : ℤ) * prefixSum e i - prefixSum e K * i) : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs) *
              ((G ^ (((prefixSum e K * i : ℕ)) : ℤ) : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs) := by
              rw [← pow_mul, zpow_natCast, Units.val_pow_eq_pow_val]
        _ = ((G ^ (((K : ℤ) * prefixSum e i - prefixSum e K * i) +
              (((prefixSum e K * i : ℕ)) : ℤ)) : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs) := by
              rw [← Units.val_mul, ← zpow_add]
        _ = ((G ^ (((K * prefixSum e i : ℕ)) : ℤ) : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs) := by
              congr 2; push_cast; ring
        _ = 2 ^ prefixSum e i := by
              rw [zpow_natCast, Units.val_pow_eq_pow_val, pow_mul, hG1]
    have h2 : (3 : ZMod (delta K e).natAbs) ^ (K - 1) = 3 ^ (K - 1 - i) * 3 ^ i := by
      rw [← pow_add]; congr 1; omega
    rw [hx2 i, h2]
    calc (3 : ZMod (delta K e).natAbs) ^ (K - 1 - i) * 3 ^ i * ((G ^ ((K : ℤ) * prefixSum e i - prefixSum e K * i) : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs)
        = 3 ^ (K - 1 - i) * (((G ^ ((K : ℤ) * prefixSum e i - prefixSum e K * i) : (ZMod (delta K e).natAbs)ˣ) : ZMod (delta K e).natAbs) * 3 ^ i) := by ring
      _ = 3 ^ (K - 1 - i) * 2 ^ prefixSum e i := by rw [h1]
  have hunit : IsUnit ((3 : ZMod (delta K e).natAbs) ^ (K - 1)) := by
    have : IsUnit ((G : ZMod (delta K e).natAbs) ^ prefixSum e K) := (G.isUnit).pow _
    rw [hG2] at this
    exact this.pow _
  refine ⟨hFRc ▸ FR.2, ?_⟩
  have hkey : delta K e ∣ rho K e ↔ E FR = 0 := by
    rw [← Int.natAbs_dvd (a := delta K e), ← CharP.intCast_eq_zero_iff (ZMod (delta K e).natAbs)
      (delta K e).natAbs, ← hEF]
    exact hunit.mul_right_eq_zero
  rw [hkey, ← hker, mem_betaIdeal_iff]
  constructor
  · rintro ⟨r, hr⟩
    exact ⟨r, r.2, by rw [← hFRc, hr]⟩
  · rintro ⟨r, hr, h⟩
    exact ⟨⟨r, hr⟩, by rw [hFRc, h]⟩

end RingPart

end Collatz.L1053
