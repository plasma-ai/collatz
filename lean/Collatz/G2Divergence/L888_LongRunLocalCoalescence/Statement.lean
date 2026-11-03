/-
Collatz/G2Divergence/L888_LongRunLocalCoalescence/Statement.lean -- the
statement of claim L888 (long-run local coalescence).

Wiki claim: wiki/theory/g2_divergence/L888_long_run_local_coalescence.
Statement field: For an integer e>=1 put N_e=(2e+2)(2^(e+1)-1). Let d>=N_e be
an integer and u a positive odd integer. Set n=2^d*u-1 and suppose
that its actual
shortcut parity prefix of length d+e is 1^d 0^e. Then the set of
positive integers m<=n with T^(d+e)(m)=T^(d+e)(n) is exactly {n},
together with n-1 when e>=2, and (n-2)/3 when e>=2 and 3 divides u.
The smaller alternatives have respective actual words
0 1^(d-1)01 0^(e-2) and 1^d01 0^(e-2), of weights d and d+1.
No equal-odd-count restriction is imposed on m. [map: T]

Rendering notes:

* `T` is the shortcut map `collatzT`; `T^(d+e)` is `collatzT^[d + e]`.
* The actual word of `m` of length `t` is `word m t`, the list of its
  first `t` parities `parityVec m i`; its weight is `oddSteps m t`. A
  word `1^a 0^b` is `List.replicate a 1 ++ List.replicate b 0`.
* `N_e` is `N e`, with ℕ subtraction harmless since `2^(e+1) ≥ 1`.
* "Integer `e >= 1`" and "integer `d >= N_e`" are natural numbers
  with `1 ≤ e` and `N e ≤ d`; `u` is a natural number with `Odd u`,
  and `n` is bound by the hypothesis `n = 2 ^ d * u - 1` (ℕ
  subtraction, harmless since `2 ^ d * u ≥ 1`).
* The set of positive integers `m ≤ n` with the same image is the
  `Set ℕ` `{m | 1 ≤ m ∧ m ≤ n ∧ collatzT^[d + e] m = collatzT^[d + e] n}`.
  The conditional members are rendered as `{m | 2 ≤ e ∧ m = n - 1}`
  and `{m | 2 ≤ e ∧ 3 ∣ u ∧ m = (n - 2) / 3}`, empty when the
  condition fails; `(n - 2) / 3` is ℕ division, exact when `3 ∣ u`.
* The words and weights of the two smaller alternatives are the second
  and third conjuncts, each under its own condition (`2 ≤ e`, and
  `2 ≤ e` with `3 ∣ u`); the exponent `d - 1` and `e - 2` are ℕ
  subtractions, harmless under `1 ≤ d` and `2 ≤ e`. The weights are
  `oddSteps (n - 1) (d + e) = d` and
  `oddSteps ((n - 2) / 3) (d + e) = d + 1`.
* "No equal-odd-count restriction is imposed on `m`" is the absence of
  any condition on `oddSteps m (d + e)` in the set description.
-/
import Collatz.Core

namespace Collatz.L888

/-- The threshold `N_e = (2e+2)(2^(e+1)-1)`. -/
def N (e : ℕ) : ℕ := (2 * e + 2) * (2 ^ (e + 1) - 1)

/-- The actual parity word of length `t` of `m` under the shortcut map. -/
def word (m t : ℕ) : List ℕ := (List.range t).map (parityVec m)

/-- The full claim: the same-horizon smaller predecessors of `n` are
exactly `n`, `n - 1` when `2 ≤ e`, and `(n - 2) / 3` when `2 ≤ e` and
`3 ∣ u`, with the stated actual words and weights. -/
def statement : Prop :=
  ∀ e d u : ℕ, 1 ≤ e → N e ≤ d → Odd u →
    ∀ n : ℕ, n = 2 ^ d * u - 1 →
      word n (d + e) = List.replicate d 1 ++ List.replicate e 0 →
        {m : ℕ | 1 ≤ m ∧ m ≤ n ∧ collatzT^[d + e] m = collatzT^[d + e] n} =
          {n} ∪ {m | 2 ≤ e ∧ m = n - 1} ∪ {m | 2 ≤ e ∧ 3 ∣ u ∧ m = (n - 2) / 3} ∧
        (2 ≤ e →
          word (n - 1) (d + e) =
              [0] ++ List.replicate (d - 1) 1 ++ [0, 1] ++ List.replicate (e - 2) 0 ∧
            oddSteps (n - 1) (d + e) = d) ∧
        (2 ≤ e → 3 ∣ u →
          word ((n - 2) / 3) (d + e) =
              List.replicate d 1 ++ [0, 1] ++ List.replicate (e - 2) 0 ∧
            oddSteps ((n - 2) / 3) (d + e) = d + 1)

end Collatz.L888
