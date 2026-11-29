/-
Collatz/ModelsComputation/L6008_InverseClockCalculus/Statement.lean -- the
statement of claim L6008 (the inverse clock calculus).

Wiki claim: wiki/theory/models_computation/pair_trace/L6008_inverse_clock_calculus.
Statement field: For the shortcut positive 3x+1 map, let kappa(x) be the
supremum of 3^P/2^M over all positive integer sources y with T^M(y)=x and P odd
inputs, including the empty word. For every x>=1 this supremum is
attained and 1<=kappa(x)<=x. It satisfies
kappa(x)=max(1,kappa(2x)/2,(3/2)kappa((2x-1)/3)), where the last
term is included only for x=2 modulo 3. Every prefix of a word
attaining kappa(x) has homogeneous multiplier at least one.
On an actual orbit x_s with multiplier A_s, put beta_s=kappa(3x_s+1)/
(3A_s) at odd x_s, beta_s=3kappa((x_s-1)/3)/A_s at x_s=4 modulo 6,
and beta_s=0 otherwise. Then kappa(x_(s+1))/A_(s+1) is exactly
max(kappa(x_s)/A_s,1/A_(s+1),beta_s).

Rendering notes:

* The shortcut map is `collatzT`; sources are positive naturals `y` and
  `M` ranges over all of ℕ. A "word" from `y` of length `M` is the
  parity word of `y, T y, ..., T^(M-1) y`; it is determined by the pair
  `(y, M)`, so words are rendered as such pairs, and the empty word is
  `M = 0`.
* `oddCount y M` is `P`, the number of odd inputs among the first `M`
  orbit values, and `clock y M = 3^P / 2^M` is the clock (homogeneous
  multiplier) of the word, a real number. The multiplier of the prefix
  of length `k` is `clock y k`, so "every prefix has homogeneous
  multiplier at least one" is `1 ≤ clock y k` for all `k ≤ M`.
* `kappa x` is `sSup` in ℝ of the set of clocks of words from positive
  sources ending at `x`. "Attained" is the existence of a word `(y, M)`
  whose clock equals `kappa x`; "a word attaining kappa(x)" is a pair
  `(y, M)` with `T^[M] y = x` and `clock y M = kappa x`.
* In the recurrence the integer `(2x-1)/3` is ℕ division, and the third
  term is `0` unless `x % 3 = 2` (a zero term cannot change the maximum,
  since the maximum already contains `1`), which is the prose's
  "included only for x = 2 modulo 3".
* The orbit is `x_s = T^[s] n` for every positive `n`, with
  `A_s = 3^(O_s) / 2^s` where `O_s = oddCount n s` counts the odd inputs
  before time `s`. The case split for `beta_s` is the prose's: odd
  `x_s`, then `x_s ≡ 4 (mod 6)`, then zero; the integer `(x_s-1)/3` is ℕ
  division, exact in its case.
-/
import Collatz.Core
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Algebra.Order.Archimedean.Real.Basic

namespace Collatz.L6008

/-- The number `P` of odd inputs among the first `M` orbit values
`y, T y, ..., T^(M-1) y` of the shortcut map. -/
def oddCount (y M : ℕ) : ℕ :=
  ∑ i ∈ Finset.range M, (collatzT^[i] y) % 2

/-- The clock `3^P / 2^M` (homogeneous multiplier) of the length-`M`
parity word from `y`. -/
noncomputable def clock (y M : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount y M / 2 ^ M

/-- `kappa x`: the supremum of the clocks of the words from positive
integer sources that end at `x`. -/
noncomputable def kappa (x : ℕ) : ℝ :=
  sSup {c : ℝ | ∃ y M : ℕ, 0 < y ∧ collatzT^[M] y = x ∧ clock y M = c}

/-- The claim: attainment with `1 ≤ kappa x ≤ x`, the branching
recurrence, maximizing prefixes, and the orbit recurrence of the
normalized inverse clock. -/
def statement : Prop :=
  (∀ x : ℕ, 1 ≤ x →
    (∃ y M : ℕ, 0 < y ∧ collatzT^[M] y = x ∧ clock y M = kappa x) ∧
    1 ≤ kappa x ∧ kappa x ≤ x ∧
    kappa x = max (max 1 (kappa (2 * x) / 2))
      (if x % 3 = 2 then 3 / 2 * kappa ((2 * x - 1) / 3) else 0) ∧
    ∀ y M : ℕ, 0 < y → collatzT^[M] y = x → clock y M = kappa x →
      ∀ k ≤ M, 1 ≤ clock y k) ∧
  ∀ n : ℕ, 0 < n → ∀ s : ℕ,
    kappa (collatzT^[s + 1] n) / ((3 : ℝ) ^ oddCount n (s + 1) / 2 ^ (s + 1)) =
      max (max (kappa (collatzT^[s] n) / ((3 : ℝ) ^ oddCount n s / 2 ^ s))
          (1 / ((3 : ℝ) ^ oddCount n (s + 1) / 2 ^ (s + 1))))
        (if collatzT^[s] n % 2 = 1 then
            kappa (3 * collatzT^[s] n + 1) / (3 * ((3 : ℝ) ^ oddCount n s / 2 ^ s))
          else if collatzT^[s] n % 6 = 4 then
            3 * kappa ((collatzT^[s] n - 1) / 3) / ((3 : ℝ) ^ oddCount n s / 2 ^ s)
          else 0)

end Collatz.L6008
