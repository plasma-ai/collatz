/-
Collatz/ModelsComputation/L5190_ShadowToClimbTransport/Statement.lean -- the
statement of claim L5190 (compatible transport from a shadow into a new climb).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport.
Statement field: For every p,q>=1 and K>=4, the r=2 branch of L5188 has positive
originals with boundary X=2^K v-1 and Y=2^(q+2)3^q u+1, where
u=(1+2^(K-2)v)/3^(2q) and v lies in the ternary class specified in the proof.
Both are positive odd 3-units. The next K literal source steps preserve pi(X)
and reach 3^K v-1 before its even tail is stripped. For the six parameter
triples in the proof, exact seed and slope inequalities certify no
original-rank descent on the entire original progression through the last odd
state of that climb. No payment after its variable even tail is asserted.

Rendering notes:

* The vocabulary of L5188 (`Params`, `IsExit`, `exitN`, `carryB`, `boundaryX`,
  `boundaryY`, `N0`) and of L5184 (`origin`, `companion`, `rank`) is imported
  unchanged; `T` is `collatzT`, `pi` is `burstAddr` of L5150. `a = 44 + 7 p` and
  `L = 67 + 11 p` appear as these numerals. The `r = 2` branch of L5188 is
  `IsExit p q 2 u n`, with `Params p q 2 u` (`u` positive odd).
* "The ternary class specified in the proof" is `inClass p q K v`: the
  congruence `v = [3^(2q)(5 2^L + B) - 2^(L+3q+2)] 2^(-(L+3q+K)) mod 3^(a+2q+1)`
  of the proof, written without the inverse and the subtraction as
  `v 2^(L+3q+K) + 2^(L+3q+2) = 3^(2q) (5 2^L + B) mod 3^(a+2q+1)` (`2` is a
  unit modulo a power of `3`, and the right side of the proof's bracket is
  positive). `B` is `carryB p`.
* `u = (1+2^(K-2) v)/3^(2q)` is `uOf q K v` (natural division, exact on the
  class: the integrality is the conjunct `3^(2q) ∣ 1 + 2^(K-2) v`).
* `climb` is the all-parameter constructor. "Positive originals ... where v
  lies in the class" is read as: for every `p, q >= 1`, `K >= 4` there is a
  bound `N` such that every odd `v >= N` in the class (and some such `v`
  exists) gives integral `u`, `u` positive odd and prime to `3`, `v` prime to
  `3` (the proof's "`u` is integral and in L5188's class ... `v` not 0 mod 3"),
  and a positive original `n` with the `r = 2` exit of `u`: `IsExit p q 2 u n`
  and `n = exitN p q 2 u = (2^L (2^(3q+2) u - 5) - B)/3^a` (the unchanged `n`).
  The lower bound `N` is the proof's "sufficiently large": it is exactly the
  condition `N0 <= n`.
* "Boundary `X`, `Y`" are the actual states `T^(L+3q) n` of the source and
  `T^(L-2+2q) m` of the companion `m = companion n` (the literal clocks of
  L5188); `X = 2^K v - 1`, `Y = 2^(q+2) 3^q u + 1`. "Positive odd 3-units"
  is `IsPosOdd3Unit`: positive, odd and not divisible by `3`.
* "The next `K` literal source steps preserve `pi(X)` and reach
  `3^K v - 1` before its even tail is stripped" is `climbSteps`: for
  `i <= K` the state at clock `L+3q+i` is `3^i 2^(K-i) v - 1`; for `i < K` it is
  odd and has `pi = burstAddr` equal to that of `X`; the state at clock
  `L+3q+K` is `3^K v - 1`, which is even (the tail that follows, whose length
  varies with `v`, is not constrained).
* "For the six parameter triples" is `sixTriples`
  `(p,q,K) = (1,1,4),(1,8,40),(1,40,80),(14,1,15),(14,20,40),(14,100,80)`. The
  proof's seed is the least positive odd `v` of the class (`leastV`); the
  "original progression" is the lifts `v + 2 * 3^(a+2q+1) k`, `k >= 0` of that
  `v` (the originals `n_k = n + 3 * 2^(L+3q+K+1) k`; each lift is stated to be an
  original, `IsExit`, with the `n` of `exitN`). "Exact seed and slope
  inequalities certify no original-rank descent ... through the last odd state
  of that climb" is the certified conclusion, for every lift `k` and every
  clock `t <= L+3q+K-1` (the last odd state of the climb is at clock
  `L+3q+K-1`): the canonical rank of the odd part of `T^t n_k` is not below the
  original rank `rank n_k` (`certified`). The rank of an even state is that of
  its odd part (`oddPart` of the corpus core), as in the proof's `d = v2(x)`.
  The seed and slope inequalities themselves are the method of the proof, not
  an assertion about the statement's objects, and the proof checks them.
* "No payment after its variable even tail is asserted" is a disclaimer: no
  clause concerns the states after clock `L+3q+K`; nothing is stated there.
-/
import Collatz.Core
import Mathlib
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Collatz.ModelsComputation.L5184_MixedTranslationReturns.Statement
import Collatz.ModelsComputation.L5188_InjectiveShadowBoundary.Statement

namespace Collatz.L5190

open Collatz Collatz.L5150
open Collatz.L5184 (origin companion rank)
open Collatz.L5188 (carryB Params IsExit exitN)

/-- The ternary class of `v`: `v 2^(L+3q+K) + 2^(L+3q+2) = 3^(2q) (5 2^L + B)`
modulo `3^(a+2q+1)`, with `L = 67 + 11 p`, `a = 44 + 7 p`, `B = carryB p`. -/
def inClass (p q K v : ℕ) : Prop :=
  Nat.ModEq (3 ^ (44 + 7 * p + 2 * q + 1))
    (v * 2 ^ (67 + 11 * p + 3 * q + K) + 2 ^ (67 + 11 * p + 3 * q + 2))
    (3 ^ (2 * q) * (5 * 2 ^ (67 + 11 * p) + carryB p))

/-- The cofactor `u = (1 + 2^(K-2) v) / 3^(2q)`. -/
def uOf (q K v : ℕ) : ℕ :=
  (1 + 2 ^ (K - 2) * v) / 3 ^ (2 * q)

/-- Positive, odd and not divisible by `3`. -/
def IsPosOdd3Unit (x : ℕ) : Prop :=
  0 < x ∧ x % 2 = 1 ∧ ¬ 3 ∣ x

/-- The next `K` literal source steps from the boundary `X = 2^K v - 1`, which sits at
clock `L + 3q`: the states are `3^i 2^(K-i) v - 1`, odd with the address `pi(X)` for
`i < K`, and `3^K v - 1` is even. -/
def climbSteps (p q K v n : ℕ) : Prop :=
  (∀ i : ℕ, i ≤ K →
    collatzT^[67 + 11 * p + 3 * q + i] n = 3 ^ i * 2 ^ (K - i) * v - 1) ∧
  (∀ i : ℕ, i < K →
    collatzT^[67 + 11 * p + 3 * q + i] n % 2 = 1 ∧
      burstAddr (collatzT^[67 + 11 * p + 3 * q + i] n) = burstAddr (2 ^ K * v - 1)) ∧
  collatzT^[67 + 11 * p + 3 * q + K] n % 2 = 0

/-- The all-parameter constructor. -/
def climb : Prop :=
  ∀ p q K : ℕ, 1 ≤ p → 1 ≤ q → 4 ≤ K →
    ∃ N : ℕ, (∃ v : ℕ, N ≤ v ∧ v % 2 = 1 ∧ inClass p q K v) ∧
      ∀ v : ℕ, N ≤ v → v % 2 = 1 → inClass p q K v →
        3 ^ (2 * q) ∣ 1 + 2 ^ (K - 2) * v ∧ ¬ 3 ∣ v ∧
        0 < uOf q K v ∧ uOf q K v % 2 = 1 ∧ ¬ 3 ∣ uOf q K v ∧
        ∃ n : ℕ, 0 < n ∧ IsExit p q 2 (uOf q K v) n ∧ n = exitN p q 2 (uOf q K v) ∧
          collatzT^[67 + 11 * p + 3 * q] n = 2 ^ K * v - 1 ∧
          collatzT^[67 + 11 * p - 2 + 2 * q] (companion n) =
            2 ^ (q + 2) * 3 ^ q * uOf q K v + 1 ∧
          IsPosOdd3Unit (2 ^ K * v - 1) ∧ IsPosOdd3Unit (2 ^ (q + 2) * 3 ^ q * uOf q K v + 1) ∧
          climbSteps p q K v n

/-- `v` is the least positive odd element of the class. -/
def leastV (p q K v : ℕ) : Prop :=
  IsLeast {w : ℕ | 0 < w ∧ w % 2 = 1 ∧ inClass p q K w} v

/-- The six parameter triples `(p, q, K)` of the proof. -/
def sixTriples : List (ℕ × ℕ × ℕ) :=
  [(1, 1, 4), (1, 8, 40), (1, 40, 80), (14, 1, 15), (14, 20, 40), (14, 100, 80)]

/-- No original-rank descent through the last odd state of the climb, on the whole
original progression of the least `v`: every lift is an original, and at every clock
`t <= L + 3q + K - 1` the rank of the odd part of the source state is at least the
original rank. -/
def certified : Prop :=
  ∀ p q K : ℕ, (p, q, K) ∈ sixTriples → ∀ v₀ : ℕ, leastV p q K v₀ →
    ∀ k : ℕ,
      IsExit p q 2 (uOf q K (v₀ + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k))
          (exitN p q 2 (uOf q K (v₀ + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k))) ∧
        ∀ t : ℕ, t ≤ 67 + 11 * p + 3 * q + K - 1 →
          rank (exitN p q 2 (uOf q K (v₀ + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k))) ≤
            rank (oddPart (collatzT^[t]
              (exitN p q 2 (uOf q K (v₀ + 2 * 3 ^ (44 + 7 * p + 2 * q + 1) * k)))))

/-- The full claim. -/
def statement : Prop :=
  climb ∧ certified

end Collatz.L5190
