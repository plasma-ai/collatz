/-
Collatz/G0Cycles/L375_C1Kernel/Statement.lean -- the statement of
claim L375 (C1 necklace coprimality and the loophole cells).

Wiki claim: collatz/theory/g0_cycles/L375_c1_kernel.
Statement field: Words are finite sequences of positive integers, the
2-adic step exponents of the exact dynamics x -> (3x+1)/2^e on
nonzero integers; E(w) is the letter sum, |w| the length,
rho(w) = SUM_{i<|w|} 3^{|w|-1-i} 2^{E_i} (E_i the letter prefix sums)
the Bohm-Sontacchi numerator, and D(w) = 2^{E(w)} - 3^{|w|}.
(i) For every reduced slope p/q in [1,2] (0 < q <= p <= 2q,
gcd(p,q) = 1), the lower Christoffel word mech(p,q) -- letters
floor((i+1)p/q) - floor(ip/q) -- satisfies
gcd(rho(mech(p,q)), 2^p - 3^q) = 1, and so does every rotation of it.
(ii) For p, q >= 1, |2^p - 3^q| = 1 iff (p,q) in
{(1,1), (2,1), (3,2)}. (iii) Hence if any rotation of any
concatenation power w^d of a Christoffel word w carries an integer
cycle of the exact dynamics (either sign of x), then w is [1], [2],
or [1,2] -- the hosts of the three classical cycles, all attained.
[map: exact (3x+1)/2^e steps, letters = 2-adic exponents]

Rendering notes (the fidelity file pins these):

* Words are `List ℕ`; the prose's "positive integers" letter
  constraint is not imposed by the raw type -- it enters through
  `IsChristoffel` (whose words are nonempty with letters ≥ 1, the
  fidelity file pins `IsChristoffel.isStepWord`), and parts (i)-(iii)
  only quantify over such words.
* `rho` is rendered by the front recursion `wordRho`; the card's
  prefix-sum display form is pinned as the general identity
  `wordRho_display` in Fidelity.lean. `E(w)` is `w.sum`, `|w|` is
  `w.length`, `D` is `wordDenom`.
* `mech p q` uses ℕ division, which is the prose's floor. Part (i)
  states the gcd over `(mech p q).rotate j` for all `j : ℕ`: `j = 0`
  is `mech p q` itself and `rotate` wraps modulo the length, so this
  is exactly "mech(p,q) ... and so does every rotation of it". The
  `2 ^ p - 3 ^ q` argument is `wordDenom (mech p q)`
  (`wordDenom_mech`).
* "Christoffel word" is `IsChristoffel`: the base letters [1], [2]
  and the concatenations of Stern-Brocot mediant pairs. That these
  are exactly the `mech p q` of reduced slopes in [1,2] -- the form
  (i) introduces -- is the bridge `isChristoffel_iff_exists_mech`
  (Proof.lean), restated in Fidelity.lean.
* `w^d` is `(List.replicate d w).flatten` with `1 ≤ d`; "carries an
  integer cycle of the exact dynamics (either sign of x)" is
  `ExactChain v x x` with `x ≠ 0` -- `ExactChain v x y` chains exact
  steps `x_i -> (3 x_i + 1) / 2 ^ e_i` (division exact by
  construction) through the letters of `v` from `x` to `y`.
* `|2^p - 3^q| = 1` in (ii) is `Int.natAbs` on ℤ; "all attained" is
  `hostsAttained`, the three classical cycle witnesses at x = 1, -1,
  -5.
-/
import Collatz.Core
import Mathlib.Data.List.Rotate

namespace Collatz

/-- The Bohm-Sontacchi numerator `rho` of a word of 2-adic step
exponents, by the front recursion
`rho(e :: t) = 3 ^ |t| + 2 ^ e * rho(t)`. The wiki statement's
prefix-sum display `rho(w) = SUM_{i<|w|} 3^{|w|-1-i} 2^{E_i}` is the
fidelity identity `wordRho_display`. -/
def wordRho : List ℕ → ℤ
  | [] => 0
  | e :: t => 3 ^ t.length + 2 ^ e * wordRho t

/-- `D(w) = 2^{E(w)} - 3^{|w|}` of the wiki statement: the
Bohm-Sontacchi denominator, with `E(w) = w.sum` the letter sum. -/
def wordDenom (w : List ℕ) : ℤ :=
  2 ^ w.sum - 3 ^ w.length

/-- The Stern-Brocot tree of word pairs: the root pair ([1], [2]) and
mediant descent -- each pair may replace its right member by the
mediant concatenation `u ++ v` (left step) or its left member by it
(right step). -/
inductive IsSternBrocotPair : List ℕ → List ℕ → Prop
  | root : IsSternBrocotPair [1] [2]
  | left {u v : List ℕ} : IsSternBrocotPair u v → IsSternBrocotPair u (u ++ v)
  | right {u v : List ℕ} : IsSternBrocotPair u v → IsSternBrocotPair (u ++ v) v

/-- A (lower) Christoffel word: one of the base letters [1], [2], or
the mediant concatenation of a Stern-Brocot pair. The bridge
`isChristoffel_iff_exists_mech` identifies these with the floor words
`mech p q` of reduced slopes in [1,2]. -/
def IsChristoffel (w : List ℕ) : Prop :=
  w = [1] ∨ w = [2] ∨ ∃ u v : List ℕ, IsSternBrocotPair u v ∧ w = u ++ v

/-- The mechanical (floor) word of the slope p/q: letters
`floor((i+1)p/q) - floor(ip/q)` for `i < q` (ℕ division is the
floor). -/
def mech (p q : ℕ) : List ℕ :=
  (List.range q).map fun i => (i + 1) * p / q - i * p / q

/-- `ExactChain w x y`: the exact dynamics `x -> (3x+1)/2^e` steps
through the letters of `w` from `x` to `y` -- each step demands the
division be exact (`2 ^ e * x₁ = 3 * x + 1`). A cycle on `w` carried
by `x` is `ExactChain w x x`. -/
def ExactChain : List ℕ → ℤ → ℤ → Prop
  | [], x, y => y = x
  | e :: t, x, y => ∃ x₁ : ℤ, 2 ^ e * x₁ = 3 * x + 1 ∧ ExactChain t x₁ y

end Collatz

namespace Collatz.L375

/-- (i) "For every reduced slope p/q in [1,2] (0 < q <= p <= 2q,
gcd(p,q) = 1), the lower Christoffel word mech(p,q) satisfies
gcd(rho(mech(p,q)), 2^p - 3^q) = 1, and so does every rotation of
it" -- `j = 0` is the word itself. -/
def necklaceCoprime : Prop :=
  ∀ p q : ℕ, 0 < q → q ≤ p → p ≤ 2 * q → Nat.gcd p q = 1 →
    ∀ j : ℕ, Int.gcd (wordRho ((mech p q).rotate j)) (2 ^ p - 3 ^ q) = 1

/-- (ii) "For p, q >= 1, |2^p - 3^q| = 1 iff (p,q) in
{(1,1), (2,1), (3,2)}". -/
def unitCells : Prop :=
  ∀ p q : ℕ, 1 ≤ p → 1 ≤ q →
    (((2:ℤ) ^ p - 3 ^ q).natAbs = 1 ↔
      (p = 1 ∧ q = 1) ∨ (p = 2 ∧ q = 1) ∨ (p = 3 ∧ q = 2))

/-- (iii) "Hence if any rotation of any concatenation power w^d of a
Christoffel word w carries an integer cycle of the exact dynamics
(either sign of x), then w is [1], [2], or [1,2]". -/
def cycleHosts : Prop :=
  ∀ w : List ℕ, IsChristoffel w → ∀ d : ℕ, 1 ≤ d → ∀ j : ℕ, ∀ x : ℤ, x ≠ 0 →
    ExactChain (((List.replicate d w).flatten).rotate j) x x →
    w = [1] ∨ w = [2] ∨ w = [1, 2]

/-- "-- the hosts of the three classical cycles, all attained": the
positive trivial cycle at x = 1 on [2], and the negative cycles at
x = -1 on [1] and x = -5 on [1, 2]. -/
def hostsAttained : Prop :=
  ExactChain [2] 1 1 ∧ ExactChain [1] (-1) (-1) ∧ ExactChain [1, 2] (-5) (-5)

/-- The full claim: necklace coprimality at every reduced slope and
rotation, the loophole-cell classification, the Christoffel-power
cycle-host consequence, and the attainment of the three hosts. -/
def statement : Prop :=
  necklaceCoprime ∧ unitCells ∧ cycleHosts ∧ hostsAttained

end Collatz.L375
