/-
Collatz/SpinePotential/L684_TapeFormCycleShell/Statement.lean -- the
statement of claim L684 (the G0 cycle shell in tape coordinates).

Wiki claim: wiki/theory/spine_potential/L684_tape_form_cycle_shell.
Statement field: Map convention: `T(x) = (3x+1)/2` for odd `x` and
`T(x)=x/2` for even `x`, on `Z_{>=1}`; the parity word records parity
before each step. For a parity word `w : N -> {0,1}`, let
`ν(w) in Z_2` be L601's 2-adic seed, and call `w` periodic when there
is a `p >= 1` such that `w(k+p)=w(k)` for every `k`. Let
`L526TapeForm` be the statement that for every periodic `w` and every
natural number `n >= 1`, if `ν(w)=n`, then `n=1` or `n=2`. Then the
statement that every positive T-periodic point is 1 or 2 (L526) is
equivalent to `L526TapeForm`. An equivalence, never a reduction.
[map: T]

Rendering notes:

* `T` is the shared map `collatzT` on `ℕ`; the card's domain
  `Z_{>=1}` enters through the `1 ≤ n` binders, both in
  `Collatz.L526.statement` (reused verbatim as "the statement that
  every positive T-periodic point is 1 or 2 (L526)") and in
  `L526TapeForm`.
* A parity word `w : N -> {0,1}` is L601's `Word = ℕ → Bool`, with
  `true` the letter 1 (L601's `bit`). "Records parity before each
  step" is L601's realization convention: the word of `n` is `wordOf n`,
  whose letter `k` is the parity of `T^k(n)` (`Realizes`).
* `ν(w)` is L601's seed `Collatz.L601.nu w : ℤ_[2]`, the convergent
  series `Σ_k -ω_k 2^k 3^{-O_(k+1)}`; "`ν(w) = n`" is equality with
  the cast `(n : ℤ_[2])`.
* "Periodic" is `IsPeriodicWord`: some `p ≥ 1` with
  `w (k + p) = w k` for every `k`. No minimality of the period is
  imposed.
* "An equivalence, never a reduction" is the `↔` of `statement`; it
  carries no further mathematical content.
-/
import Collatz.SpinePotential.L526_NoNontrivialTCycles.Statement
import Collatz.G1Tower.L601_TapeInfinitudeForm.Statement

namespace Collatz.L684

/-- "Call `w` periodic when there is a `p >= 1` such that
`w(k+p)=w(k)` for every `k`". -/
def IsPeriodicWord (w : Collatz.L601.Word) : Prop :=
  ∃ p : ℕ, 1 ≤ p ∧ ∀ k : ℕ, w (k + p) = w k

/-- `L526TapeForm`: "for every periodic `w` and every natural number
`n >= 1`, if `ν(w)=n`, then `n=1` or `n=2`". -/
def L526TapeForm : Prop :=
  ∀ w : Collatz.L601.Word, IsPeriodicWord w → ∀ n : ℕ, 1 ≤ n →
    Collatz.L601.nu w = (n : ℤ_[2]) → n = 1 ∨ n = 2

/-- The full claim: L526 (every positive `T`-periodic point is 1 or 2)
is equivalent to `L526TapeForm`. -/
def statement : Prop :=
  Collatz.L526.statement ↔ L526TapeForm

end Collatz.L684
