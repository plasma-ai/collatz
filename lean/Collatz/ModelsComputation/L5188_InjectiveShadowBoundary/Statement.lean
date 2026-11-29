/-
Collatz/ModelsComputation/L5188_InjectiveShadowBoundary/Statement.lean -- the
statement of claim L5188 (injective transport through a negative-five shadow).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5188_injective_shadow_boundary.
Statement field: In the L5184 original family, take a DP^p exit z=2^(3q+r)u-5 with
p,q>=1, r in {1,2,3} and u positive odd. Writing the full source word as
(3^a n+B)/2^L, a=44+7p and L=67+11p, the original condition is exactly
u=(B+5*2^L)2^(-(L+3q+r)) modulo 3^(a+1), together with n=(2^L z-B)/3^a>=N0.
After q source OOE blocks and companion OE blocks, the boundary is
X=2^r3^(2q)u-5, Y=2^(q+r)3^q u+1 at literal clocks L+3q,L-2+2q and Q clocks
19+2p+q,13+2p+q. The map n to pi(X) is injective. Every finite q occurs; the
two post-exit Q windows have no common state and the source window stays above
its original rank.

Rendering notes:

* The L5184 vocabulary (`origin`, `companion`, `occurs`, `Rule`, `srcWord`,
  `parityWord`, `qClock`, `rank`) is imported unchanged; `T` is `collatzT`,
  `pi` is `burstAddr` and `Q` is `burstSucc` of L5150, `N0` is
  `origin 0 = 2098057969659`.
* "A DP^p exit z = 2^(3q+r) u - 5 of an original `n`" is `IsExit p q r u n`:
  `n = origin l` for some `l`, the code `D P^p` occurs at `l`
  (`occurs l (D :: P^p)`: both the source and the companion word are followed,
  with the prescribed companion `m = companion n`), and the source endpoint is
  `T^L n = z` with `L = 67 + 11 p`. That the next rule does not apply at `z`
  (`z = -5 mod 16`) is not part of `IsExit`. The parameters are the data
  `Params p q r u`: `p, q >= 1`, `r in {1,2,3}`, `u` positive odd; `z` is
  `exitZ q r u` (natural subtraction, harmless as `2^(3q+r) u >= 16`).
* The full source word is the literal first 53 letters from `N0`
  (`prefixWord`) followed by the source words of `D P^p` (`sourceWord p`).
  "Writing it as `(3^a n + B)/2^L`" uses the carry `B` specified by the word
  recursion of the proof: start `a = B = 0`; at an odd letter in position `t`
  (0-based) replace `(a, B)` by `(a + 1, 3 B + 2^t)`, at an even letter leave
  it. `wordCarry` runs it on the triple `(a, B, t)` by `List.foldl`; `carryB p`
  is the `B` of `sourceWord p`. The part `wordShape` states `L = 67 + 11 p` and
  `a = 44 + 7 p`, and `wordFormula` the displayed endpoint formula
  `2^L T^L n = 3^a n + B` for every `n` following the word.
* "The original condition is exactly ..." is `originalCondition`: for the
  `n` of the statement, `exitN = (2^L z - B)/3^a`, the `n` of any exit
  with these parameters is `exitN` (the parameters determine the original),
  and `IsExit p q r u exitN` holds iff the congruence and `N0 <= exitN`
  hold. `u = (B + 5 * 2^L) 2^(-(L + 3 q + r)) mod 3^(a+1)` is stated as
  the equivalent congruence `u 2^(L + 3 q + r) = B + 5 * 2^L mod 3^(a+1)`
  (`2` is a unit modulo `3^(a+1)`), and `n >= N0` as `N0 <= exitN`.
* The boundary part `boundary` holds for every original with an exit:
  the quotient clocks at the exit are `19 + 2p` and `13 + 2p`; the source
  word from `z` is `(OOE)^q` and the companion word from the companion
  endpoint (clock `L - 2`) is `(OE)^q` (`O` is `true`); the actual states at the
  literal clocks `L + 3 q` and `L - 2 + 2 q` are `X`, `Y`
  (`boundaryX`, `boundaryY`) and the `Q` clocks there are `19 + 2p + q`
  and `13 + 2p + q`.
* "The map `n -> pi(X)` is injective" is `injectiveShadow`, on the whole
  family: any two originals `n, n'` with exits (for possibly different
  `p, q, r, u`) and the same `pi(X) = burstAddr X` coincide.
* "Every finite `q` occurs" is `realization`: for every `p, q >= 1`,
  `r in {1,2,3}` and every bound `N` some positive odd `u >= N` is the
  parameter of an exit of an original (so every `p, q, r` has positive
  realizations, arbitrarily large `u`).
* "The two post-exit `Q` windows" are the `Q`-orbit states of the original and
  of its companion over the clocks `19 + 2p, ..., 19 + 2p + q` and
  `13 + 2p, ..., 13 + 2p + q`, the clocks from the exit to the boundary, taken
  from `burstAddr n` and `burstAddr (companion n)` (`burstSucc^[c]`).
  `noCommonState` says no source state equals a companion state (also at
  unequal clocks); `sourceAboveRank` says every source state has rank
  `stateRank = 2^j v` (the record of L5167 at `(j, v)`) above the
  original rank `rank n`.
-/
import Collatz.Core
import Mathlib
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Collatz.ModelsComputation.L5184_MixedTranslationReturns.Statement

namespace Collatz.L5188

open Collatz Collatz.L5150
open Collatz.L5184 (origin companion occurs Rule srcWord parityWord qClock rank)

/-- The base `N0 = 2098057969659` of the L5184 progression. -/
def N0 : ℕ :=
  2098057969659

/-- The literal first 53 letters from `N0`. -/
def prefixWord : List Bool :=
  parityWord N0 53

/-- The full source word of the prefix and `D P^p` (`true` is `O`). -/
def sourceWord (p : ℕ) : List Bool :=
  prefixWord ++ srcWord (Rule.D :: List.replicate p Rule.P)

/-- One letter of the word recursion on the triple `(a, B, t)`: at an odd letter
in position `t`, `(a, B)` becomes `(a + 1, 3 B + 2^t)`; at an even letter it is
unchanged. -/
def carryStep (s : ℕ × ℕ × ℕ) (b : Bool) : ℕ × ℕ × ℕ :=
  if b then (s.1 + 1, 3 * s.2.1 + 2 ^ s.2.2, s.2.2 + 1) else (s.1, s.2.1, s.2.2 + 1)

/-- The word recursion run on a word from `a = B = 0` at position `0`. -/
def wordCarry (w : List Bool) : ℕ × ℕ × ℕ :=
  w.foldl carryStep (0, 0, 0)

/-- The carry `B` of the full source word `sourceWord p`. -/
def carryB (p : ℕ) : ℕ :=
  (wordCarry (sourceWord p)).2.1

/-- The exit `z = 2^(3q+r) u - 5`. -/
def exitZ (q r u : ℕ) : ℕ :=
  2 ^ (3 * q + r) * u - 5

/-- The source boundary `X = 2^r 3^(2q) u - 5`. -/
def boundaryX (q r u : ℕ) : ℕ :=
  2 ^ r * 3 ^ (2 * q) * u - 5

/-- The companion boundary `Y = 2^(q+r) 3^q u + 1`. -/
def boundaryY (q r u : ℕ) : ℕ :=
  2 ^ (q + r) * 3 ^ q * u + 1

/-- The parameters: `p, q >= 1`, `r in {1,2,3}`, `u` positive odd. -/
def Params (p q r u : ℕ) : Prop :=
  1 ≤ p ∧ 1 ≤ q ∧ (r = 1 ∨ r = 2 ∨ r = 3) ∧ 0 < u ∧ u % 2 = 1

/-- `n` is an original of the L5184 family with the `D P^p` exit `z = 2^(3q+r) u - 5`:
`D P^p` occurs at its index and the source endpoint after `L = 67 + 11 p` letters is `z`. -/
def IsExit (p q r u n : ℕ) : Prop :=
  ∃ l : ℕ, n = origin l ∧ occurs l (Rule.D :: List.replicate p Rule.P) ∧
    collatzT^[67 + 11 * p] n = exitZ q r u

/-- The original `n = (2^L z - B)/3^a` of the exit. -/
def exitN (p q r u : ℕ) : ℕ :=
  (2 ^ (67 + 11 * p) * exitZ q r u - carryB p) / 3 ^ (44 + 7 * p)

/-- The rank of a state `(j, v)`: the record `2^j v`. -/
def stateRank (s : ℕ × ℕ) : ℕ :=
  2 ^ s.1 * s.2

/-- The full source word has length `L = 67 + 11 p` and `a = 44 + 7 p` odd letters. -/
def wordShape : Prop :=
  ∀ p : ℕ, (sourceWord p).length = 67 + 11 * p ∧ (wordCarry (sourceWord p)).1 = 44 + 7 * p

/-- The displayed endpoint formula `2^L T^L n = 3^a n + B`. -/
def wordFormula : Prop :=
  ∀ p n : ℕ, parityWord n (67 + 11 * p) = sourceWord p →
    2 ^ (67 + 11 * p) * collatzT^[67 + 11 * p] n = 3 ^ (44 + 7 * p) * n + carryB p

/-- The original condition: the exit determines the original `exitN`, and it is an
exit exactly under the ternary congruence and `n >= N0`. -/
def originalCondition : Prop :=
  ∀ p q r u : ℕ, Params p q r u →
    (∀ n : ℕ, IsExit p q r u n → n = exitN p q r u) ∧
    (IsExit p q r u (exitN p q r u) ↔
      (Nat.ModEq (3 ^ (44 + 7 * p + 1)) (u * 2 ^ (67 + 11 * p + 3 * q + r))
          (carryB p + 5 * 2 ^ (67 + 11 * p)) ∧
        N0 ≤ exitN p q r u))

/-- The boundary after `q` source `OOE` blocks and companion `OE` blocks. -/
def boundary : Prop :=
  ∀ p q r u n : ℕ, Params p q r u → IsExit p q r u n →
    qClock n (67 + 11 * p) = 19 + 2 * p ∧
    qClock (companion n) (67 + 11 * p - 2) = 13 + 2 * p ∧
    parityWord (collatzT^[67 + 11 * p] n) (3 * q) =
      (List.replicate q [true, true, false]).flatten ∧
    parityWord (collatzT^[67 + 11 * p - 2] (companion n)) (2 * q) =
      (List.replicate q [true, false]).flatten ∧
    collatzT^[67 + 11 * p + 3 * q] n = boundaryX q r u ∧
    collatzT^[67 + 11 * p - 2 + 2 * q] (companion n) = boundaryY q r u ∧
    qClock n (67 + 11 * p + 3 * q) = 19 + 2 * p + q ∧
    qClock (companion n) (67 + 11 * p - 2 + 2 * q) = 13 + 2 * p + q

/-- The map `n -> pi(X)` is injective on the family of originals with exits. -/
def injectiveShadow : Prop :=
  ∀ p q r u n p' q' r' u' n' : ℕ, Params p q r u → IsExit p q r u n →
    Params p' q' r' u' → IsExit p' q' r' u' n' →
    burstAddr (boundaryX q r u) = burstAddr (boundaryX q' r' u') → n = n'

/-- Every `p, q >= 1`, `r in {1,2,3}` has realizations with arbitrarily large `u`. -/
def realization : Prop :=
  ∀ p q r N : ℕ, 1 ≤ p → 1 ≤ q → (r = 1 ∨ r = 2 ∨ r = 3) →
    ∃ u n : ℕ, N ≤ u ∧ Params p q r u ∧ IsExit p q r u n

/-- The post-exit `Q` windows of the original and its companion have no common state. -/
def noCommonState : Prop :=
  ∀ p q r u n : ℕ, Params p q r u → IsExit p q r u n →
    ∀ c c' : ℕ, 19 + 2 * p ≤ c → c ≤ 19 + 2 * p + q → 13 + 2 * p ≤ c' →
      c' ≤ 13 + 2 * p + q →
      burstSucc^[c] (burstAddr n) ≠ burstSucc^[c'] (burstAddr (companion n))

/-- The source window stays above the original rank. -/
def sourceAboveRank : Prop :=
  ∀ p q r u n : ℕ, Params p q r u → IsExit p q r u n →
    ∀ c : ℕ, 19 + 2 * p ≤ c → c ≤ 19 + 2 * p + q →
      rank n < stateRank (burstSucc^[c] (burstAddr n))

/-- The full claim. -/
def statement : Prop :=
  wordShape ∧ wordFormula ∧ originalCondition ∧ boundary ∧ injectiveShadow ∧ realization ∧
    noCommonState ∧ sourceAboveRank

end Collatz.L5188
