/-
Collatz/ModelsComputation/L5170_FiniteOriginalReturnChains/Statement.lean
-- the statement of claim L5170 (finite return chains with unchanged
original records).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5170_finite_original_return_chains.
Statement field: For each nonempty finite sequence k1,...,km>=19 there
are arbitrarily large positive odd v with gcd(v,6)=1 such that
H=2^15*v-1 and p=2^14*v-1 have canonical ranks R=2^15*v and R/2. After
their initial O^15 and O^14 prefixes, they realize all the paired
closed words of L5169 in order. Write Y0=3^14*v-1 and
rho(n)=(u+1)*(2/3)^v3(u+1), where u=oddpart(n). For every H-side
literal time from 15 through 15+sum_i(ki+11), rho(T^t H)>R; before time
15 it equals R. The source v may depend on the entire finite sequence.
No infinite execution on one fixed positive integer, all-source merger
or exclusion of other clock offsets is asserted.

Rendering notes:

* "Canonical rank" of `n` is `rho n`, the card's own formula
  `(u+1) (2/3)^{v3(u+1)}` with `u = oddPart n` (Core) and `v3` the
  3-adic valuation `padicValNat 3`; it is a rational number. "H and p
  have canonical ranks R and R/2" is `rho H = R` and `rho p = R / 2`
  with `R = 2^15 v` (`rankR`), `H = 2^15 v - 1` (`Hof`), `p = 2^14 v - 1`
  (`pof`); the subtractions are exact since `v` is positive.
* "Arbitrarily large positive odd v with gcd(v,6)=1" is: for every
  bound `N` there is `v` with `N < v` (so `v` is positive), `Odd v` and
  `Nat.gcd v 6 = 1`. "A nonempty finite sequence k1,...,km >= 19" is a
  nonempty `ks : List ℕ` with every entry `≥ 19`; `v` may depend on
  `ks` and `N`, as the last sentence of the statement says.
* The L5169 words are those of `Collatz.L5169` (`wordX`, `wordY`, `run`
  with its letters `E`, `O`); `O^15`, `O^14` are `List.replicate`. The
  chain of L5169 outputs from `Y0 = 3^14 v - 1` is `Ychain`: the
  successive iterates of `Fk` along the sequence (`Ychain [] Y = Y`,
  `Ychain (k :: ks) Y = Ychain ks (Fk k Y)`).
* "They realize all the paired closed words of L5169 in order" is
  stated for every prefix of the sequence: for each `j ≤ m`, the word
  `O^15` followed by `wordX k1 ... wordX kj` is legal from `H` with
  output `3 Y_j + 2`, and `O^14` followed by `wordY k1 ... wordY kj` is
  legal from `p` with output `Y_j`, where `Y_j` is `Ychain` of the first
  `j` entries from `Y0`. This records the L5169 pair outputs
  (`X = 3 Y + 2`, `Y' = Fk Y`) at every return boundary, not only the
  legality.
* "H-side literal time t" is `t` applications of the shortcut map
  `collatzT` (Core) to `H`, `collatzT^[t] H`. The two rank clauses are
  `rho (collatzT^[t] H) = R` for `t < 15` and `R < rho (collatzT^[t] H)`
  for `15 ≤ t ≤ 15 + sum_i (k_i + 11)`.
* The remarks that no infinite execution, merger or exclusion of other
  clock offsets is asserted restrict the claim and add no clause;
  `Y0 = 3^14 v - 1` is shorthand that enters through `Ychain` and the
  words' start values.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5169_ClosedPairReturn.Statement

namespace Collatz.L5170

/-- The canonical rank `rho(n) = (u+1) (2/3)^{v3(u+1)}`, `u = oddpart(n)`. -/
noncomputable def rho (n : ℕ) : ℚ :=
  ((oddPart n + 1 : ℕ) : ℚ) * (2 / 3 : ℚ) ^ padicValNat 3 (oddPart n + 1)

/-- `H = 2^15 v - 1`. -/
def Hof (v : ℕ) : ℕ := 2 ^ 15 * v - 1

/-- `p = 2^14 v - 1`. -/
def pof (v : ℕ) : ℕ := 2 ^ 14 * v - 1

/-- `Y0 = 3^14 v - 1`. -/
def Yzero (v : ℕ) : ℕ := 3 ^ 14 * v - 1

/-- `R = 2^15 v`. -/
def rankR (v : ℕ) : ℚ := 2 ^ 15 * (v : ℚ)

/-- The chain of L5169 outputs `Y_j`: iterate `Fk` along the sequence. -/
def Ychain : List ℕ → ℕ → ℕ
  | [], Y => Y
  | k :: ks, Y => Ychain ks (L5169.Fk k Y)

/-- The full claim. -/
def statement : Prop :=
  ∀ ks : List ℕ, ks ≠ [] → (∀ k ∈ ks, 19 ≤ k) → ∀ N : ℕ, ∃ v : ℕ,
    N < v ∧ Odd v ∧ Nat.gcd v 6 = 1 ∧
    rho (Hof v) = rankR v ∧ rho (pof v) = rankR v / 2 ∧
    (∀ j : ℕ, j ≤ ks.length →
      L5169.run (List.replicate 15 L5169.Letter.O ++ (ks.take j).flatMap L5169.wordX) (Hof v) =
          some (3 * Ychain (ks.take j) (Yzero v) + 2) ∧
        L5169.run (List.replicate 14 L5169.Letter.O ++ (ks.take j).flatMap L5169.wordY) (pof v) =
          some (Ychain (ks.take j) (Yzero v))) ∧
    (∀ t : ℕ, t < 15 → rho (collatzT^[t] (Hof v)) = rankR v) ∧
    (∀ t : ℕ, 15 ≤ t → t ≤ 15 + (ks.map (· + 11)).sum →
      rankR v < rho (collatzT^[t] (Hof v)))

end Collatz.L5170
