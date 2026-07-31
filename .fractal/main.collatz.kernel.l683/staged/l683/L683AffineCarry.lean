/-
75.1 CONVERGE scratch — the O3.a affine/carry identity.

The custody-frozen audit opens its census proof with
`2^N T^N(n) = 3^q n + c`, `0 ≤ c ≤ 3^N - 2^N` (AUDIT.md:102-105), where `q` is
the number of odd steps in the first `N`. That identity is the foundation of
both O3.a (the parity-word/residue bijection) and O3.b (the drop split). This
file proves it over `Collatz.Core` + Mathlib, using Core's own `oddSteps`.

Plain `namespace Collatz`, scratch only, no claim surface.
-/
import Collatz.Core

namespace Collatz

/-- One shortcut step, cleared of natural division: even branch. -/
theorem two_mul_collatzT_of_even {x : ℕ} (h : x % 2 = 0) : 2 * collatzT x = x := by
  rw [collatzT_of_even h]; omega

/-- One shortcut step, cleared of natural division: odd branch. -/
theorem two_mul_collatzT_of_odd {x : ℕ} (h : x % 2 = 1) :
    2 * collatzT x = 3 * x + 1 := by
  rw [collatzT_of_odd h]; omega

theorem oddSteps_succ (n N : ℕ) :
    oddSteps n (N + 1) = oddSteps n N + parityVec n N := by
  simp [oddSteps, Finset.sum_range_succ]

/-- **The affine/carry identity.** After `N` shortcut steps from `n`,

`2^N · T^N(n) = 3^(oddSteps n N) · n + c`  with  `c + 2^N ≤ 3^N`,

i.e. `0 ≤ c ≤ 3^N − 2^N`. The carry `c` is produced by the induction and is
determined by the parity word alone (each odd step sends `c ↦ 3c + 2^i`, each
even step leaves it fixed) — which is the observation O3.a's residue-class
bijection runs on. -/
theorem two_pow_mul_iterate_eq (n N : ℕ) :
    ∃ c : ℕ, c + 2 ^ N ≤ 3 ^ N ∧
      2 ^ N * collatzT^[N] n = 3 ^ oddSteps n N * n + c := by
  induction N with
  | zero => exact ⟨0, by simp, by simp [oddSteps]⟩
  | succ N ih =>
      obtain ⟨c, hc, heq⟩ := ih
      have hstep : collatzT^[N + 1] n = collatzT (collatzT^[N] n) :=
        Function.iterate_succ_apply' collatzT N n
      have hpar : parityVec n N = collatzT^[N] n % 2 := rfl
      have h23 : (2:ℕ) ^ N ≤ 3 ^ N := Nat.pow_le_pow_left (by norm_num) N
      rcases Nat.mod_two_eq_zero_or_one (collatzT^[N] n) with he | ho
      · -- even step: the carry and the odd count are unchanged
        refine ⟨c, ?_, ?_⟩
        · have h2 : (2:ℕ) ^ (N + 1) = 2 * 2 ^ N := by ring
          have h3 : (3:ℕ) ^ (N + 1) = 3 * 3 ^ N := by ring
          omega
        · have hos : oddSteps n (N + 1) = oddSteps n N := by
            rw [oddSteps_succ, hpar, he]; omega
          rw [hstep, hos]
          have hx : 2 * collatzT (collatzT^[N] n) = collatzT^[N] n :=
            two_mul_collatzT_of_even he
          calc 2 ^ (N + 1) * collatzT (collatzT^[N] n)
              = 2 ^ N * (2 * collatzT (collatzT^[N] n)) := by ring
            _ = 2 ^ N * collatzT^[N] n := by rw [hx]
            _ = 3 ^ oddSteps n N * n + c := heq
      · -- odd step: the carry advances by `c ↦ 3c + 2^N`
        refine ⟨3 * c + 2 ^ N, ?_, ?_⟩
        · have h2 : (2:ℕ) ^ (N + 1) = 2 * 2 ^ N := by ring
          have h3 : (3:ℕ) ^ (N + 1) = 3 * 3 ^ N := by ring
          omega
        · have hos : oddSteps n (N + 1) = oddSteps n N + 1 := by
            rw [oddSteps_succ, hpar, ho]
          rw [hstep, hos]
          have hx : 2 * collatzT (collatzT^[N] n) = 3 * collatzT^[N] n + 1 :=
            two_mul_collatzT_of_odd ho
          calc 2 ^ (N + 1) * collatzT (collatzT^[N] n)
              = 2 ^ N * (2 * collatzT (collatzT^[N] n)) := by ring
            _ = 2 ^ N * (3 * collatzT^[N] n + 1) := by rw [hx]
            _ = 3 * (2 ^ N * collatzT^[N] n) + 2 ^ N := by ring
            _ = 3 * (3 ^ oddSteps n N * n + c) + 2 ^ N := by rw [heq]
            _ = 3 ^ (oddSteps n N + 1) * n + (3 * c + 2 ^ N) := by ring

/-- The audit's displayed bound, in subtraction form. -/
theorem carry_le (n N : ℕ) :
    ∃ c : ℕ, c ≤ 3 ^ N - 2 ^ N ∧
      2 ^ N * collatzT^[N] n = 3 ^ oddSteps n N * n + c := by
  obtain ⟨c, hc, heq⟩ := two_pow_mul_iterate_eq n N
  exact ⟨c, by omega, heq⟩

#print axioms two_pow_mul_iterate_eq

end Collatz
