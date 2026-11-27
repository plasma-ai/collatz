/-
Collatz/ModelsComputation/L1209_BoundedAutomaticZeroRunObstruction/Statement.lean -- the
statement of claim L1209 (bounded automatic zero-run obstruction).

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction.
Statement field: Write Z(w) for the sum of 2^r over the zero runs of a finite binary
word w, including empty runs between consecutive ones and at both ends.
Let U be any finite-valued nonnegative integer function of positive
integers computed by a deterministic finite automaton with output
reading the standard binary expansion most significant digit first.
For every H>=1, there exists n with both n and Tn in
Omega_H={x>=H: 3 does not divide x and x does not hit 7 modulo 8 at
times 0 through 4}, such that
(U(n),Z(bin(n))) <_lex (U(Tn),Z(bin(Tn))).
[map: shortcut T; order: upper value U first; bin includes leading 1]

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; `Omega_H` is `InOmega H`,
  read literally: `H ≤ x`, `¬ 3 ∣ x`, and `T^[i] x % 8 ≠ 7` for
  `0 ≤ i ≤ 4` ("does not hit 7 modulo 8 at times 0 through 4").
* `bin n` is the standard binary numeral, most significant digit
  first, leading 1 included: `(Nat.bits n).reverse` (`true` is the
  digit 1; no leading zeros).
* `Z(w)` is `zeroRunWeight w`, the card's own three-state scan read
  left to right: the state `(s, r)` holds the sum `s` of `2^r'` over
  the zero runs already closed and the length `r` of the current zero
  run; a `0` lengthens the current run, a `1` closes it (an empty run
  when two ones are adjacent or at the start), and the end of the word
  closes the last run, so the value is `s + 2^r`. This is the sum of
  `2^r` over all zero runs, the empty runs between consecutive ones
  and at both ends included.
* The deterministic finite automaton with output is `DFAO N`: a state
  space `Fin N` (any finite state set, up to renaming), a total
  transition function on binary digits, a start state and a natural
  output per state. Its value on `n` is the output at the end of the
  run on `bin n` from the start state (`DFAO.eval`); such a value is
  automatically finite-valued and nonnegative. The automaton is total
  on all words; only its values on positive integers enter.
* `<_lex` is the strict lexicographic order on `ℕ ×ₗ ℕ` with the upper
  value first: `toLex (U n, Z (bin n)) < toLex (U (T n), Z (bin (T n)))`.
-/
import Collatz.Core
import Mathlib.Data.Nat.Bits
import Mathlib.Data.Prod.Lex

namespace Collatz.L1209

/-- `Omega_H = {x >= H : 3 does not divide x and x does not hit 7
modulo 8 at times 0 through 4}`, with `T` the shortcut map. -/
def InOmega (H x : ℕ) : Prop :=
  H ≤ x ∧ ¬ 3 ∣ x ∧ ∀ i ≤ 4, collatzT^[i] x % 8 ≠ 7

/-- The standard binary numeral of `n`, most significant digit first,
leading 1 included (`true` is the digit 1); `bin 0 = []`. -/
def bin (n : ℕ) : List Bool :=
  (Nat.bits n).reverse

/-- One letter of the zero-run scan: the state `(s, r)` is the sum `s`
of `2^r'` over the closed zero runs and the current run length `r`;
a `0` lengthens the run and a `1` closes it. -/
def zStep : ℕ × ℕ → Bool → ℕ × ℕ
  | (s, r), false => (s, r + 1)
  | (s, r), true => (s + 2 ^ r, 0)

/-- `Z(w)`: the sum of `2^r` over the zero runs of `w`, empty runs
between consecutive ones and at both ends included -- the scan from
`(0, 0)`, with the last run closed at the end of the word. -/
def zeroRunWeight (w : List Bool) : ℕ :=
  (w.foldl zStep (0, 0)).1 + 2 ^ (w.foldl zStep (0, 0)).2

/-- A deterministic finite automaton with output over binary digits:
states `Fin N`, a total transition function, a start state and a
natural output per state. -/
structure DFAO (N : ℕ) where
  step : Fin N → Bool → Fin N
  start : Fin N
  out : Fin N → ℕ

/-- The automaton's value on a word: the output at the end of the run
from the start state. -/
def DFAO.eval {N : ℕ} (M : DFAO N) (w : List Bool) : ℕ :=
  M.out (w.foldl M.step M.start)

/-- The full claim: for every automatic upper value `U n = M.eval (bin n)`
and every `H ≥ 1`, some step `n -> T n` with both endpoints in
`Omega_H` strictly increases `(U, Z ∘ bin)` lexicographically. -/
def statement : Prop :=
  ∀ (N : ℕ) (M : DFAO N) (H : ℕ), 1 ≤ H →
    ∃ n : ℕ, InOmega H n ∧ InOmega H (collatzT n) ∧
      toLex (M.eval (bin n), zeroRunWeight (bin n)) <
        toLex (M.eval (bin (collatzT n)), zeroRunWeight (bin (collatzT n)))

end Collatz.L1209
