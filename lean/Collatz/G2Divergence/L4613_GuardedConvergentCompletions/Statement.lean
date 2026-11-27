/-
Collatz/G2Divergence/L4613_GuardedConvergentCompletions/Statement.lean -- the
statement of claim L4613 (finite convergent completions with an original
odd-prime guard).

Wiki claim: wiki/theory/g2_divergence/pole_excursions/L4613_guarded_convergent_completions.
Statement field: For every nonempty finite shortcut parity word W ending in one and every h modulo 103, there are arbitrarily large positive integers n congruent to h modulo 103 which realize W literally and then reach a*2^J, where 1<=a<=927 is prime to three, reaches one, and J>=14. The endpoint has full depth envelope zero. Consequently every preceding full envelope is exactly obtained by propagating the finite word backwards from terminal envelope zero. The construction varies n with W and supplies no infinite ordinary realization.

Rendering notes:

* The orbit of `n` is `collatzT^[t] n` of the corpus shortcut map from a
  positive natural start; "full depth envelope" is the L4506 vocabulary
  `envelope n t` (`D_n(t) = max_{u ≥ 0} (3 d(x_{t+u}) - 2u)` with
  `d = v2(x+1)`, read in ℤ), so "the endpoint has full depth envelope
  zero" is `envelope n W.length = 0`.
* A shortcut parity word is a `List Bool` (`true` = one = odd step,
  `false` = zero = even step); "nonempty ... ending in one" is
  `W.getLast? = some true` (which forces nonempty). "Realize W
  literally" is `Realizes W n`: the first `W.length` parity-vector
  entries `parityVec n i = T^i(n) mod 2` of `n` are the letters of `W`.
* "h modulo 103" is `h : ZMod 103` and "congruent to h modulo 103" is
  `(n : ZMod 103) = h`. "Arbitrarily large positive integers n" is, for
  every bound `M`, an `n` with `M ≤ n` and `0 < n`.
* "Then reach a*2^J" is `collatzT^[W.length] n = a * 2 ^ J`: the
  endpoint is the orbit point right after the word. "a reaches one" is
  `∃ k, collatzT^[k] a = 1`; "prime to three" is `¬ 3 ∣ a`.
* "Every preceding full envelope is exactly obtained by propagating the
  finite word backwards from terminal envelope zero" is the clause
  `envelope n t = envBack (W.drop t)` for every `t ≤ W.length`, where
  `envBack` is the finite backward propagation over the remaining
  suffix: `envBack [] = 0` (terminal envelope zero) and
  `envBack (b :: w) = max (3 depthBack (b :: w)) (envBack w - 2)`, with
  `depthBack` the depth read off the suffix and the terminal even
  endpoint (depth `0` at a zero letter or the empty suffix, one more
  than the rest at a one letter).
* The closing sentence (the construction varies `n` with `W` and
  supplies no infinite ordinary realization) records a scope limit, not
  a mathematical assertion, and is not part of `statement`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Statement

namespace Collatz.L4613

open Collatz.L4506

/-- The depth `v2(x+1)` of an orbit point read off the suffix `w` of the
word from that point on, with an even endpoint at the end: `0` for the
empty suffix or a zero letter, and one more than the depth of the rest
at a one letter. -/
def depthBack : List Bool → ℕ
  | [] => 0
  | false :: _ => 0
  | true :: w => depthBack w + 1

/-- The full depth envelope read off the suffix `w` by propagating
backwards from terminal envelope zero:
`envBack [] = 0`, `envBack (b :: w) = max (3 depthBack (b :: w))
(envBack w - 2)`. -/
def envBack : List Bool → ℤ
  | [] => 0
  | b :: w => max (3 * (depthBack (b :: w) : ℤ)) (envBack w - 2)

/-- The orbit of `n` realizes the parity word `W` literally: its first
`W.length` parity-vector entries are the letters of `W` (`true` for
one). -/
def Realizes (W : List Bool) (n : ℕ) : Prop :=
  ∀ (i : ℕ) (hi : i < W.length), parityVec n i = if W[i] then 1 else 0

/-- The full claim: for every word `W` ending in one, every residue `h`
modulo 103 and every bound `M`, some `n ≥ M`, positive and congruent to
`h`, realizes `W`, reaches `a 2^J` after the word with `a` in the
guarded bank and `J ≥ 14`, has terminal envelope zero, and has every
preceding envelope given by the backward propagation of the word. -/
def statement : Prop :=
  ∀ W : List Bool, W.getLast? = some true → ∀ h : ZMod 103, ∀ M : ℕ,
    ∃ n : ℕ, M ≤ n ∧ 0 < n ∧ (n : ZMod 103) = h ∧ Realizes W n ∧
      ∃ a J : ℕ, 1 ≤ a ∧ a ≤ 927 ∧ ¬ 3 ∣ a ∧ (∃ k : ℕ, collatzT^[k] a = 1) ∧
        14 ≤ J ∧ collatzT^[W.length] n = a * 2 ^ J ∧
        envelope n W.length = 0 ∧
        ∀ t : ℕ, t ≤ W.length → envelope n t = envBack (W.drop t)

end Collatz.L4613
