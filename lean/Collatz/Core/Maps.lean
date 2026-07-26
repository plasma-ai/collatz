/-
Collatz/Core/Maps.lean -- the three maps and their per-parity value
lemmas.

Core is the corpus's shared vocabulary (see Collatz/Core.lean for the
freeze discipline). The map conventions are the campaign's binding
dictionary (`wiki/anatomy.md` names the areas; every claim statement
names its map):

* charter map  C(n) = n/2 for even n, 3n+1 for odd n      -- `collatzC`
* shortcut map T(n) = n/2 for even n, (3n+1)/2 for odd n  -- `collatzT`
* Syracuse map (odd-to-odd) Syr(n) = (3n+1)/2^{v2(3n+1)}  -- `syracuse`

The campaign's target theorem (the Collatz conjecture) quantifies over
the charter map: `Collatz.CollatzConjectureC` (Core/Orbits.lean).
-/
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz

/-! ## The three maps -/

/-- The **charter map** `C`: `C(n) = n/2` for even `n`, `3n+1` for odd
`n`. The campaign's target theorem (the Collatz conjecture,
`CollatzConjectureC`) quantifies over this map. Trivial positive cycle:
`1 → 4 → 2 → 1` (length 3). -/
def collatzC (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

/-- The **Terras shortcut map** `T`: `T(n) = n/2` for even `n`,
`(3n+1)/2` for odd `n` (for odd `n`, `3n+1` is even, so the division is
exact). Most stopping-time and cycle literature works with this map.
Trivial positive cycle: `1 → 2 → 1` (length 2). -/
def collatzT (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

/-- The **odd part** `odd(n) = n / 2^{v2(n)}` of a natural number:
`n` with all factors of 2 divided out (`padicValNat 2 n` is the 2-adic
valuation `v2(n)`). Used to state the Syracuse side of the reaching-1
equivalence (claim L25). Junk value: `oddPart 0 = 0`. -/
def oddPart (n : ℕ) : ℕ :=
  n / 2 ^ padicValNat 2 n

/-- The **Syracuse map** (odd-to-odd): for odd `n`,
`Syr(n) = (3n+1)/2^{v}` with `2^{v}` the exact power of 2 dividing
`3n+1` -- i.e. the odd part of `3n+1`. The intended domain is odd `n`;
the definition is total on ℕ and statements about it carry an `Odd n`
hypothesis (for even `n` the value `oddPart (3n+1)` is junk: `3n+1` is
already odd). -/
def syracuse (n : ℕ) : ℕ :=
  oddPart (3 * n + 1)

/-! Value lemmas -- the two branches of each map, by parity. -/

theorem collatzC_of_even {n : ℕ} (h : n % 2 = 0) : collatzC n = n / 2 := by
  simp [collatzC, h]

theorem collatzC_of_odd {n : ℕ} (h : n % 2 = 1) : collatzC n = 3 * n + 1 := by
  simp [collatzC, h]

theorem collatzT_of_even {n : ℕ} (h : n % 2 = 0) : collatzT n = n / 2 := by
  simp [collatzT, h]

theorem collatzT_of_odd {n : ℕ} (h : n % 2 = 1) : collatzT n = (3 * n + 1) / 2 := by
  simp [collatzT, h]

/-! `oddPart` facts -- the exact-division identity and the odd-part of a
shifted odd number. Shared vocabulary: consumed by claim statements and
proofs across areas (2-adic factorization of orbit values). -/

/-- `2^{v2(n)}·oddPart(n) = n` (`oddPart` is exact division). -/
theorem two_pow_padicValNat_mul_oddPart (n : ℕ) :
    2 ^ padicValNat 2 n * oddPart n = n := by
  rw [oddPart, Nat.mul_div_cancel' pow_padicValNat_dvd]

/-- The odd part of `2^k·w` for odd `w` is `w`. -/
theorem oddPart_two_pow_mul {k w : ℕ} (hw : Odd w) : oddPart (2 ^ k * w) = w := by
  have hw0 : w ≠ 0 := by rcases hw with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ w := by have := Nat.odd_iff.mp hw; omega
  have hval : padicValNat 2 (2 ^ k * w) = k := by
    rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hw0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd hnd, add_zero]
  rw [oddPart, hval, Nat.mul_div_cancel_left _ (pow_pos (by norm_num) k)]

end Collatz
