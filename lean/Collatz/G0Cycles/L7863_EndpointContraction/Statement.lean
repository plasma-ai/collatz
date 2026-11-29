/-
Collatz/G0Cycles/L7863_EndpointContraction/Statement.lean -- the
statement of claim L7863 (endpoint gcd contraction).

Wiki claim: wiki/theory/g0_cycles/unit_support/L7863_endpoint_contraction.
Statement field: Fix odd m>=3 and c in {-1,1}. For positive odd states n,t of one
integer orbit segment or cycle of x->oddpart(m*x+c), let g=gcd(n,t).
If 2^e*t-m*n=c*g with e>=1,
then x=n/g,y=t/g form a literal positive odd unit row
m*x+c=2^e*y using only the original prime support.
On a primitive unit cycle n_i and a permutation sigma, accepted
quotient rows with g_i=gcd(n_i,n_sigma(i)) join in the natural
sigma order exactly when g_i=g_sigma(i). If sigma is transitive,
all g_i=1 and sigma is the original successor permutation.

Rendering notes:

* `oddpart a` is `a / 2 ^ v2(a)` on ℤ (`padicValInt`); the map is
  `step m c x = oddpart (m * x + c)` with `m : ℕ`, `c : ℤ`. The side
  conditions are `Odd m`, `3 ≤ m` and `c = -1 ∨ c = 1`.
* "n, t states of one orbit segment or cycle" is `∃ k, step^[k] n = t`
  or `∃ k, step^[k] t = n` (n before t, or t before n), with n, t read
  as integers.
* "literal positive odd unit row m x + c = 2^e y" is `0 < x`, `Odd x`,
  `0 < y`, `Odd y` and `m * x + c = 2 ^ e * y` in ℤ. "Using only the
  original prime support" is: every prime dividing `x` or `y` divides
  `n` or `t`.
* A primitive unit cycle is `k ≥ 1` positive odd states `n : Fin k → ℕ`,
  pairwise distinct (`Injective n`), with `step (n i) = n (i + 1)`
  cyclically (`finRotate k` is the successor `i ↦ i + 1 mod k`); `g i` is
  `Nat.gcd (n i) (n (σ i))`.
* "Accepted quotient row" at `i` is `2^e * n(σ i) - m * n i = c * g i`
  for some `e ≥ 1`. The row from `n i` is `x_i = n i / g i`,
  `y_i = n (σ i) / g i` and "joins in the natural σ order at `i`" is
  `y_i = x_{σ i}`, i.e. `n (σ i) / g i = n (σ i) / g (σ i)`. The
  equivalence with `g i = g (σ i)` is stated for each `i`, under the
  acceptance of all rows.
* The transitive assertion is read under the standing hypothesis that
  the rows join, `g i = g (σ i)` for every `i` (the proof needs one common
  divisor); "σ transitive" is `∀ i j, ∃ r, (σ ^ r) i = j`, and "the original
  successor permutation" is `σ = finRotate k`.
-/
import Mathlib

namespace Collatz.L7863

/-- The odd part `a / 2^{v2(a)}` of an integer (junk value `0` at `0`). -/
def oddpart (a : ℤ) : ℤ :=
  a / 2 ^ padicValInt 2 a

/-- The map `x ↦ oddpart (m * x + c)`. -/
def step (m : ℕ) (c : ℤ) (x : ℤ) : ℤ :=
  oddpart (m * x + c)

/-- `x, y` form a literal positive odd unit row `m x + c = 2^e y`. -/
def IsUnitRow (m : ℕ) (c : ℤ) (e : ℕ) (x y : ℕ) : Prop :=
  0 < x ∧ Odd x ∧ 0 < y ∧ Odd y ∧ (m : ℤ) * x + c = 2 ^ e * y

/-- The primes of `x`, `y` are among the primes of `n`, `t`. -/
def PrimeSupported (x y n t : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → (p ∣ x ∨ p ∣ y) → (p ∣ n ∨ p ∣ t)

/-- `n i` is a primitive unit cycle of the map: positive odd, pairwise
distinct states, each followed by the next cyclically. -/
def IsPrimitiveCycle (m : ℕ) (c : ℤ) (k : ℕ) (n : Fin k → ℕ) : Prop :=
  (∀ i, 0 < n i ∧ Odd (n i)) ∧ Function.Injective n ∧
    ∀ i, step m c (n i) = n (finRotate k i)

/-- The statement of claim L7863. -/
def statement : Prop :=
  ∀ (m : ℕ) (c : ℤ), Odd m → 3 ≤ m → (c = -1 ∨ c = 1) →
    (∀ n t : ℕ, 0 < n → Odd n → 0 < t → Odd t →
      ((∃ k : ℕ, (step m c)^[k] (n : ℤ) = t) ∨ (∃ k : ℕ, (step m c)^[k] (t : ℤ) = n)) →
      ∀ e : ℕ, 1 ≤ e → (2 : ℤ) ^ e * t - m * n = c * (Nat.gcd n t : ℤ) →
        IsUnitRow m c e (n / Nat.gcd n t) (t / Nat.gcd n t) ∧
          PrimeSupported (n / Nat.gcd n t) (t / Nat.gcd n t) n t) ∧
    (∀ (k : ℕ) (n : Fin k → ℕ), 0 < k → IsPrimitiveCycle m c k n →
      ∀ σ : Equiv.Perm (Fin k),
        (∀ i, ∃ e : ℕ, 1 ≤ e ∧
          (2 : ℤ) ^ e * n (σ i) - m * n i = c * (Nat.gcd (n i) (n (σ i)) : ℤ)) →
        (∀ i, (n (σ i) / Nat.gcd (n i) (n (σ i)) =
            n (σ i) / Nat.gcd (n (σ i)) (n (σ (σ i)))) ↔
          Nat.gcd (n i) (n (σ i)) = Nat.gcd (n (σ i)) (n (σ (σ i)))) ∧
        ((∀ i, Nat.gcd (n i) (n (σ i)) = Nat.gcd (n (σ i)) (n (σ (σ i)))) →
          (∀ i j, ∃ r : ℕ, (σ ^ r) i = j) →
          (∀ i, Nat.gcd (n i) (n (σ i)) = 1) ∧ σ = finRotate k))

end Collatz.L7863
