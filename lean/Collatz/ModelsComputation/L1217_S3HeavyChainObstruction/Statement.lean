/-
Collatz/ModelsComputation/L1217_S3HeavyChainObstruction/Statement.lean
-- the statement of claim L1217 (S3 heavy-chain obstruction).

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1217_s3_heavy_chain_obstruction.
Statement field: Consider layers a,h,b with phases {0,1,2}. Digit 0 acts by S=(01)
within every layer, with weight 2 in h and weight 1 in a,b. Digit 1
acts by R=(012) within a,b, and also has weight-1 edges a_q->h_q
and h_q->b_q; there is no internal h edge on 1. Start at a_0 and
accept a_0,b_1. Let Y be its natural value on canonical finite binary
numerals. For every H and every finite-range totally ordered U,
(U,Y) is not lexicographically weak on all shortcut T steps in
Omega_H={n>=H: 3 does not divide n and T^i(n) is not 7 modulo 8,
0<=i<=4}. [digits: most significant first]

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; `Omega_H` is `InOmega H`,
  read literally (`H ≤ n`, `¬ 3 ∣ n`, and `T^[i] n % 8 ≠ 7` for
  `i ≤ 4`).
* The nine states are pairs (layer, phase) in `Fin 3 × Fin 3`, layers
  `a = 0`, `h = 1`, `b = 2`, phases `0, 1, 2`. "Digit 0 acts by S=(01)"
  is read as the permutation `S = swap 0 1` of the phases (the phase 2
  is fixed): every state `(l, q)` has the digit-0 edge to `(l, S q)`,
  of weight 2 when `l = h` and weight 1 when `l = a, b`. "Digit 1 acts
  by R=(012) within a,b" is the edge `(l, q) -> (l, R q)` of weight 1
  for `l = a, b`, with `R = finRotate 3` the cycle `0 -> 1 -> 2 -> 0`;
  the extra digit-1 edges are `(a, q) -> (h, q)` and `(h, q) -> (b, q)`
  of weight 1 (the phase is unchanged), and `h` has no other digit-1
  edge. The digits that occur in a numeral are 0 and 1; any digit
  other than 0 is treated as 1.
* The natural value is the weighted-automaton value: reading the word
  most significant digit first, the weight vector over the nine states
  starts at the indicator of `(a, 0)` and each digit multiplies it by
  that digit's weighted edge relation (`stateVec`, a left fold); `Y` of
  a word is the sum of the final weights of the accepting states
  `(a, 0)` and `(b, 1)`. `value n` is `Y` of the canonical numeral
  `bin n`, the digits of `n` in base 2, most significant first, with no
  leading zeros (`bin 0 = []`; the argument is always positive in
  `Omega_H`, which excludes multiples of 3).
* A guarded step is a step `n -> T n` with both `n` and `T n` in
  `Omega_H`. A pair `(U, Y)` is lexicographically weak on it when
  `(U (T n), Y (T n)) ≤ (U n, Y n)` in the lexicographic order
  (`LexWeakOnGuardedSteps`), the upper coordinate `U` first. The upper
  coordinate takes values in an arbitrary linear order `α : Type` and
  has finite range; the claim is stated for every `H : ℕ`.
-/
import Collatz.Core
import Mathlib

namespace Collatz.L1217

open Equiv

/-- `Omega_H = {n >= H : 3 does not divide n and T^i(n) is not 7
modulo 8 for 0 <= i <= 4}`, with `T` the shortcut map. -/
def InOmega (H n : ℕ) : Prop :=
  H ≤ n ∧ ¬ 3 ∣ n ∧ ∀ i ≤ 4, collatzT^[i] n % 8 ≠ 7

/-- The canonical binary numeral of `n`, most significant digit first,
with no leading zeros (`bin 0 = []`). -/
def bin (n : ℕ) : List ℕ :=
  (Nat.digits 2 n).reverse

/-- The weight of the edge from the state `s = (layer, phase)` to
`s'` on the digit `d`: on digit 0 every state `(l, q)` goes to
`(l, (0 1) q)` with weight 2 in `h` (layer 1) and 1 in `a, b`; on
any other digit the layers `a, b` go to `(l, (0 1 2) q)` with weight
1, and there are the weight-1 edges `(a, q) -> (h, q)` and
`(h, q) -> (b, q)`. -/
def edgeWt (d : ℕ) (s s' : Fin 3 × Fin 3) : ℕ :=
  if d = 0 then
    (if s'.1 = s.1 ∧ s'.2 = swap 0 1 s.2 then (if s.1 = 1 then 2 else 1) else 0)
  else
    (if s.1 ≠ 1 ∧ s'.1 = s.1 ∧ s'.2 = finRotate 3 s.2 then 1 else 0)
      + (if s.1 = 0 ∧ s'.1 = 1 ∧ s'.2 = s.2 then 1 else 0)
      + (if s.1 = 1 ∧ s'.1 = 2 ∧ s'.2 = s.2 then 1 else 0)

/-- The weight vector over the nine states after reading a word,
most significant digit first, from the start state `(a, 0)`. -/
def stateVec (w : List ℕ) : Fin 3 × Fin 3 → ℕ :=
  w.foldl (fun v d s' => ∑ s, v s * edgeWt d s s') (fun s => if s = (0, 0) then 1 else 0)

/-- The natural value of a word: the final weight of the accepting
states `(a, 0)` and `(b, 1)`. -/
def wordValue (w : List ℕ) : ℕ :=
  stateVec w (0, 0) + stateVec w (2, 1)

/-- `Y`: the natural value on the canonical numeral of `n`. -/
def value (n : ℕ) : ℕ :=
  wordValue (bin n)

/-- `(U, Y)` is lexicographically weak on every guarded step of
`Omega_H`: whenever `n` and `T n` both lie in `Omega_H`,
`(U (T n), Y (T n)) ≤ (U n, Y n)` lexicographically. -/
def LexWeakOnGuardedSteps {α β : Type} [LinearOrder α] [LinearOrder β]
    (H : ℕ) (U : ℕ → α) (Y : ℕ → β) : Prop :=
  ∀ n, InOmega H n → InOmega H (collatzT n) →
    toLex (U (collatzT n), Y (collatzT n)) ≤ toLex (U n, Y n)

/-- For every `H` and every finite-range totally ordered `U`, `(U, Y)`
is not lexicographically weak on all guarded steps. -/
def statement : Prop :=
  ∀ H : ℕ, ∀ (α : Type) [LinearOrder α] (U : ℕ → α), (Set.range U).Finite →
    ¬ LexWeakOnGuardedSteps H U value

end Collatz.L1217
