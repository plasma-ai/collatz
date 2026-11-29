/-
Collatz/ModelsComputation/L11184_PositiveIntegerProfileControl/Statement.lean
-- the statement of claim L11184 (a positive-integer source with the
quadratic valuation profile).

Wiki claim: wiki/theory/models_computation/L11184_positive_integer_profile_control.
Statement field: For every binary tape epsilon, put E_k=sum_(i=0..k)epsilon_i,
a_k=10binom(k,2)+38k+E_k and b_k=8binom(k,2)+30k+E_k+15.
There are positive integers N_k, prime to 6, with
N_k<2^(10k+42), such that f_k*=2^a_k*N_k/3^b_k has 2-adic
sum S*=-(27M*+35)/(2^11/3^7), where M*=1895 if epsilon_0=0
and M*=8039 otherwise. For every k, the tail starting at k
has valuation a_k. The real series of these same positive
rational deposits converges. The sequence h_k*=f_k*/q^binom(k,2),
q=2^10/3^8, has exactly v2(h_k*)=38k+E_k and
v3(h_k*)=-30k-E_k-15 and grows at most exponentially in real
absolute value. Thus those valuation, denominator and growth
conditions do not exclude a positive ordinary integer original.

Rendering notes:

* A binary tape is `ε : ℕ → Bool` with `Bool.toNat` (so `ε 0 = 0` is
  `ε 0 = false`); `E_k` is `tapeSum`, `a_k`, `b_k` are `expo2`, `expo3`
  (natural numbers), `M*` is `Mstar` and `S*` is `Sstar` in ℚ.
* The deposit `f_k*` is `deposit ε k (N k)` in ℚ; the rational `h_k*` is
  `profile ε k (N k)` with `q = 2^10/3^8` (`qRatio`).
* "Positive integers `N_k`, prime to 6, `N_k < 2^(10k+42)`" is
  `0 < N k ∧ Nat.Coprime (N k) 6 ∧ N k < 2 ^ (10 * k + 42)` for all `k`.
* "f_k* has 2-adic sum S*" is convergence of the partial sums in
  `ℚ_[2]` to the image of `Sstar ε`.
* "The tail starting at k has valuation a_k" is: the tail series
  `∑_(j ≥ k) f_j*` converges in `ℚ_[2]` (partial sums over `Ico k n`) to
  a nonzero `t` with `Padic.valuation t = a_k`.
* "The real series converges" is `Summable` of the deposits cast to ℝ.
* `v2`, `v3` of `h_k*` are `padicValRat 2`, `padicValRat 3` (values in ℤ).
* "Grows at most exponentially in real absolute value" is the existence
  of real `C > 0`, `ρ > 0` with `|h_k*| ≤ C ρ^k` for all `k`.
* The closing sentence ("Thus ... do not exclude a positive ordinary
  integer original") is the conclusion that the fixed original `M*` is a
  positive integer (`0 < Mstar ε`), the original whose 2-adic image
  `S*` is the sum.
-/
import Mathlib.NumberTheory.Padics.PadicNumbers
import Mathlib.Analysis.SpecificLimits.Normed

namespace Collatz.L11184

/-- The prefix sum `E_k = ∑_{i=0..k} ε_i` of a binary tape. -/
def tapeSum (ε : ℕ → Bool) (k : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (k + 1), (ε i).toNat

/-- The 2-exponent `a_k = 10 binom(k,2) + 38 k + E_k`. -/
def expo2 (ε : ℕ → Bool) (k : ℕ) : ℕ :=
  10 * k.choose 2 + 38 * k + tapeSum ε k

/-- The 3-exponent `b_k = 8 binom(k,2) + 30 k + E_k + 15`. -/
def expo3 (ε : ℕ → Bool) (k : ℕ) : ℕ :=
  8 * k.choose 2 + 30 * k + tapeSum ε k + 15

/-- The original `M*`: `1895` if `ε_0 = 0` and `8039` otherwise. -/
def Mstar (ε : ℕ → Bool) : ℕ :=
  if ε 0 = false then 1895 else 8039

/-- The sum `S* = -(27 M* + 35) / (2^11 / 3^7)`. -/
def Sstar (ε : ℕ → Bool) : ℚ :=
  -((27 * (Mstar ε : ℚ) + 35) / (2 ^ 11 / 3 ^ 7))

/-- The deposit `2^a_k * n / 3^b_k` with numerator `n`. -/
def deposit (ε : ℕ → Bool) (k n : ℕ) : ℚ :=
  2 ^ expo2 ε k * n / 3 ^ expo3 ε k

/-- The ratio `q = 2^10 / 3^8`. -/
def qRatio : ℚ :=
  2 ^ 10 / 3 ^ 8

/-- The normalized deposit `h_k = f_k / q^binom(k,2)`. -/
def profile (ε : ℕ → Bool) (k n : ℕ) : ℚ :=
  deposit ε k n / qRatio ^ k.choose 2

/-- The full claim. -/
def statement : Prop :=
  ∀ ε : ℕ → Bool, ∃ N : ℕ → ℕ,
    (∀ k, 0 < N k ∧ Nat.Coprime (N k) 6 ∧ N k < 2 ^ (10 * k + 42)) ∧
    Filter.Tendsto
      (fun n => ∑ j ∈ Finset.range n, ((deposit ε j (N j) : ℚ) : ℚ_[2]))
      Filter.atTop (nhds ((Sstar ε : ℚ) : ℚ_[2])) ∧
    (∀ k, ∃ t : ℚ_[2],
      Filter.Tendsto
        (fun n => ∑ j ∈ Finset.Ico k n, ((deposit ε j (N j) : ℚ) : ℚ_[2]))
        Filter.atTop (nhds t) ∧
      t ≠ 0 ∧ Padic.valuation t = (expo2 ε k : ℤ)) ∧
    Summable (fun k => ((deposit ε k (N k) : ℚ) : ℝ)) ∧
    (∀ k, padicValRat 2 (profile ε k (N k)) = ((38 * k + tapeSum ε k : ℕ) : ℤ) ∧
      padicValRat 3 (profile ε k (N k)) = -((30 * k + tapeSum ε k + 15 : ℕ) : ℤ)) ∧
    (∃ C ρ : ℝ, 0 < C ∧ 0 < ρ ∧
      ∀ k, |((profile ε k (N k) : ℚ) : ℝ)| ≤ C * ρ ^ k) ∧
    0 < Mstar ε

end Collatz.L11184
