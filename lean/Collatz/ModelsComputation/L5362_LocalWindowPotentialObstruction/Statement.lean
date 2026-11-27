/-
Collatz/ModelsComputation/L5362_LocalWindowPotentialObstruction/Statement.lean -- the
statement of claim L5362 (local window potential obstruction).

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction.
Statement field: Fix k>=1 and real functions g on k-bit words and b_top,b_bottom on
(k-1)-bit words. For integers n with binary length L>=k, write
bin(n)=a_1...a_L, including the leading 1, and put
H(n)=sum_{i=1}^{L-k+1} g(a_i...a_{i+k-1})
+b_top(a_1...a_{k-1})+b_bottom(a_{L-k+2}...a_L).
Empty endpoint words are allowed when k=1. There is no N>=2^{k+1}
such that H(n)>=H(T(n)) for every n>=N and either H(n)>H(T(n))
for every even n>=N or H(n)>H(T(n)) for every odd n>=N,
where T(n)=n/2 for even n and (3n+1)/2 for odd n.
No sign condition or uniform strict margin is assumed.

Rendering notes:

* A `k`-bit word is a function `Fin k → Bool` (`true` is the digit 1),
  read left to right; a `(k-1)`-bit word is a `Fin (k - 1) → Bool`, so
  for `k = 1` the endpoint words are the unique empty word. `g`,
  `b_top` and `b_bottom` are arbitrary real functions on these words
  (`bTop`, `bBottom`); no sign condition and no margin is imposed.
* The integers `n` are natural numbers. The binary length `L` of `n`
  is `binLength n`, the length of Mathlib's base-2 digit list
  `Nat.digits 2 n`; the digit `a_i` (`1 ≤ i ≤ L`, counted from the
  leading 1) is `binDigit n i`, the bit of `n` at place value
  `2^(L-i)` (`Nat.testBit n (L - i)`).
* `H(n)` is `windowPotential k g bTop bBottom n`: the sum over
  `i = 1, ..., L-k+1` of `g` on the word `j ↦ a_(i+j)` (`j < k`), plus
  `b_top` on `j ↦ a_(1+j)` and `b_bottom` on `j ↦ a_(L-k+2+j)`
  (`j < k-1`). It is defined for every `n`; its values at `L < k` are
  never compared, since every compared `n` and `T(n)` has `L ≥ k`
  (`n ≥ N ≥ 2^(k+1)` forces `L(n) ≥ k+2` and `T(n) ≥ 2^k`).
* `T` is the shared Terras map `collatzT`.
* "There is no N >= 2^{k+1} such that ..." is the negation of the
  existence of a natural number `N` with `2^(k+1) ≤ N`, weak descent
  `H(T n) ≤ H(n)` for every `n ≥ N`, and strict descent on every even
  `n ≥ N` or on every odd `n ≥ N`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5362

/-- The binary length `L` of `n`: the number of base-2 digits of `n`. -/
def binLength (n : ℕ) : ℕ :=
  (Nat.digits 2 n).length

/-- The digit `a_i` (`1 ≤ i ≤ L`) of `bin(n) = a_1 ... a_L`, counted
from the leading 1: the bit of `n` at place value `2^(L-i)`. -/
def binDigit (n i : ℕ) : Bool :=
  n.testBit (binLength n - i)

/-- `H(n) = sum_{i=1}^{L-k+1} g(a_i...a_{i+k-1}) + b_top(a_1...a_{k-1})
+ b_bottom(a_{L-k+2}...a_L)`. -/
noncomputable def windowPotential (k : ℕ) (g : (Fin k → Bool) → ℝ)
    (bTop bBottom : (Fin (k - 1) → Bool) → ℝ) (n : ℕ) : ℝ :=
  (∑ i ∈ Finset.Icc 1 (binLength n - k + 1), g (fun j => binDigit n (i + j))) +
    bTop (fun j => binDigit n (1 + j)) +
    bBottom (fun j => binDigit n (binLength n - k + 2 + j))

/-- No threshold `N ≥ 2^(k+1)` makes `H` weakly decreasing along every
step `n → T(n)` with `n ≥ N` and strictly decreasing on every even, or
on every odd, `n ≥ N`. -/
def statement : Prop :=
  ∀ k : ℕ, 1 ≤ k → ∀ (g : (Fin k → Bool) → ℝ) (bTop bBottom : (Fin (k - 1) → Bool) → ℝ),
    ¬ ∃ N : ℕ, 2 ^ (k + 1) ≤ N ∧
      (∀ n : ℕ, N ≤ n →
        windowPotential k g bTop bBottom (collatzT n) ≤ windowPotential k g bTop bBottom n) ∧
      ((∀ n : ℕ, N ≤ n → Even n →
          windowPotential k g bTop bBottom (collatzT n) < windowPotential k g bTop bBottom n) ∨
        (∀ n : ℕ, N ≤ n → Odd n →
          windowPotential k g bTop bBottom (collatzT n) < windowPotential k g bTop bBottom n))

end Collatz.L5362
