/-
Collatz/ModelsComputation/L5251_TernaryPowerIncomingBarriers/Statement.lean
-- the statement of claim L5251 (ternary power incoming barriers).

Wiki claim: wiki/theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers.
Statement field: For every odd integer d>=1, pi(3^d) has no direct Q
predecessor p with rho(p)<3^d+1, for any incoming valuation. For every
integer d>=1, any positive integer m<3^d whose shortcut trajectory
reaches (3^(d+1)+1)/2 uses more than d+1 odd steps, with no bound on its
total clock. Here pi, Q and rho are the positive burst-fiber quotient
and canonical rank defined in the proof.

Rendering notes:

* The proof's definitions are transcribed: for a positive odd `n`,
  write `n+1 = 2^k 3^s v` with `gcd(v,6)=1`; `burstPi n = (k+s, v)`,
  with `k = padicValNat 2 (n+1)`, `s = padicValNat 3 (n+1)` and `v` the
  exact quotient. `burstPi` is total on ℕ; the statement only applies
  it to odd positive arguments (`3^d` and `oddPart` of a positive
  number).
* `X` is `InX`: pairs `(j,v)` of naturals with `j ≥ 1`, `v ≥ 1`,
  `gcd(v,6)=1`, and `(j,v) ≠ o = (1,1)`. `Q(j,v)` is `burstQ`,
  `pi(oddpart(3^j v - 1))` with `oddPart` from `Collatz.Core` (natural
  subtraction is exact since `3^j v ≥ 3`). `rho(j,v) = 2^j v` is
  `burstRho`.
* "Direct Q predecessor p of x = pi(3^d)" is `p` with `InX p` and
  `burstQ p = burstPi (3^d)`; "for any incoming valuation" is the
  universal quantifier over all such `p`, whatever its `j`. The bound
  `rho(p) < 3^d+1` is `burstRho p < 3^d + 1`, and "has no such
  predecessor" is its negation under the quantifier.
* The shortcut map is `collatzT` and the trajectory of `m` after `t`
  steps is `collatzT^[t] m`. "Uses q odd steps" is `oddSteps m t`, the
  number of `i < t` with `collatzT^[i] m` odd, i.e. the odd letters
  among the first `t` letters. "Reaches `(3^(d+1)+1)/2`" is the
  quantification over every clock `t` with `collatzT^[t] m` equal to
  it, and "no bound on its total clock" is that `t` is arbitrary. The
  target `(3^(d+1)+1)/2` is an exact natural division (`3^(d+1)` is
  odd).
-/
import Collatz.Core
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.Finset.Card

namespace Collatz.L5251

/-- The burst-fiber quotient `pi(n) = (k+s, v)` for `n+1 = 2^k 3^s v`
with `gcd(v,6)=1`: the exponent sum of 2 and 3 in `n+1`, and the
cofactor. -/
def burstPi (n : ℕ) : ℕ × ℕ :=
  (padicValNat 2 (n + 1) + padicValNat 3 (n + 1),
    (n + 1) / (2 ^ padicValNat 2 (n + 1) * 3 ^ padicValNat 3 (n + 1)))

/-- The index set `X`: `(j,v)` with `j,v ≥ 1`, `gcd(v,6) = 1`, other
than `o = (1,1)`. -/
def InX (p : ℕ × ℕ) : Prop :=
  1 ≤ p.1 ∧ 1 ≤ p.2 ∧ Nat.Coprime p.2 6 ∧ p ≠ (1, 1)

/-- The quotient `Q(j,v) = pi(oddpart(3^j v - 1))`. -/
def burstQ (p : ℕ × ℕ) : ℕ × ℕ :=
  burstPi (oddPart (3 ^ p.1 * p.2 - 1))

/-- The canonical rank `rho(j,v) = 2^j v`. -/
def burstRho (p : ℕ × ℕ) : ℕ :=
  2 ^ p.1 * p.2

/-- The number of odd steps among the first `t` steps of the shortcut
trajectory of `m`. -/
def oddSteps (m t : ℕ) : ℕ :=
  ((Finset.range t).filter (fun i => collatzT^[i] m % 2 = 1)).card

/-- Claim L5251. -/
def statement : Prop :=
  (∀ d : ℕ, Odd d → ∀ p : ℕ × ℕ, InX p → burstQ p = burstPi (3 ^ d) →
      ¬ burstRho p < 3 ^ d + 1) ∧
  (∀ d : ℕ, 1 ≤ d → ∀ m : ℕ, 0 < m → m < 3 ^ d → ∀ t : ℕ,
      collatzT^[t] m = (3 ^ (d + 1) + 1) / 2 → d + 1 < oddSteps m t)

end Collatz.L5251
