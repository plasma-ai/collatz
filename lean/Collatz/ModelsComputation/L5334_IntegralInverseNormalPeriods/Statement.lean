/-
Collatz/ModelsComputation/L5334_IntegralInverseNormalPeriods/Statement.lean -- the
statement of claim L5334 (integral inverse normal periods).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods.
Statement field: For fixed binary words p,v,s with l=|v|>0, write
n_k=value(1pv^ks)=A*2^(lk)+B. On any infinite set of indices with 3 not
dividing n_k, each fixed depth t admits a fixed j and an infinite subset
such that x_k=2^t(2^j*n_k+1)/3^t-1 is a positive unit for all
sufficiently large k and makes t odd shortcut steps followed by j even
steps to n_k. For sufficiently large t, b(x_k) has bounded beginning and
ending pieces around the periodic binary expansion of 2^(t+j)*A/3^t. The
stationary period measures tend to fair Bernoulli as t tends to infinity,
uniformly in the unit numerator; the bounds on the end pieces may depend
on t.

Rendering notes:

* Binary words are `List Bool`, most significant digit first, `true`
  the digit 1; `value` is `wordValue`, and `n_k = value(1 p v^k s)` is
  `numeratorWord p v s k`, with `v^k` the `k`-fold concatenation.
  `l = |v|` is `v.length`, and `l > 0` is the hypothesis
  `0 < v.length`.
* "Write n_k = A*2^(lk)+B" introduces the rationals `A`, `B`: the
  statement quantifies over every pair `A B : ℚ` with
  `n_k = A * 2^(l k) + B` for all `k`. Since `l > 0` such a pair
  exists and is unique, so this is the card's `A` and `B`.
* The indices are `k : ℕ`; "any infinite set of indices with 3 not
  dividing n_k" is any `E : Set ℕ` with `E.Infinite` and `¬ 3 ∣ n_k`
  for `k ∈ E`. The depth `t` ranges over all of ℕ; the choices "a
  fixed j and an infinite subset" are the functions `j t` and `E' t`
  (`E' t ⊆ E`, infinite).
* `x_k` is the rational `inverseSource t j n_k`; "is a positive unit"
  is a natural number `x` equal to it with `0 < x` and `¬ 3 ∣ x` (a
  3-adic unit, as the card's conventions read it). The shortcut map
  `C` is the corpus's `collatzT`; "t odd shortcut steps followed by j
  even steps to n_k" is: the first `t` iterates are odd, the next `j`
  are even, and the `(t+j)`-th iterate is `n_k`. "For all
  sufficiently large k" is `∃ K, ∀ k ∈ E' t, K ≤ k → …`.
* `b(n)` is `binTail n` (the binary word with the leading 1 removed).
  The binary expansion of a rational `q` is read through the floor:
  its `m`-th digit after the point is the parity of `⌊q 2^m⌋`
  (`fracDigit`). With `q.den = 2^e Q`, `Q` odd (`Q = oddPart q.den`),
  the expansion is periodic from digit `e + 1` on; `periodDigit q i`
  is digit `e + 1 + i`, the periodic binary expansion of `q`.
* "b(x_k) has bounded beginning and ending pieces around the periodic
  binary expansion of 2^(t+j)*A/3^t" (`BoundedPieces`): a bound `L`
  (depending on `t`, per the last clause) such that for all
  sufficiently large `k ∈ E' t` the word `b(x_k)` is `P ++ M ++ S`
  with `|P|, |S| ≤ L` and `M` a segment
  `periodDigit C_t s₀, …, periodDigit C_t (s₀ + m - 1)` of the
  periodic expansion of `C_t = leadCoeff A t (j t)`. "For sufficiently
  large t" is `∃ t₀, ∀ t ≥ t₀`.
* The stationary period measure of `q` (`periodMeasure q`) is the
  uniform average of the point masses at the shifts
  `n ↦ periodDigit q (i + n)`, `i < h`, on `ℕ → Bool`, where
  `h = periodLength q` is the order of 2 modulo `Q`, the period of the
  expansion. The fair Bernoulli measure is the infinite product
  `fairBernoulli` of the fair coin `fairCoin` on `Bool`.
* "Tend to fair Bernoulli as t tends to infinity" is weak convergence:
  integrals of every bounded continuous real function converge. The
  periodic expansion of `C_t` is that of `N / Q_t` for a numerator
  `N` coprime to `Q_t = oddPart C_t.den`; "uniformly in the unit
  numerator" quantifies over every rational `q` with
  `oddPart q.den = Q_t` (every unit numerator, any power of 2 in the
  denominator) after `t₀` is fixed (`NormalPeriods`). Since the weak
  topology's basic neighbourhoods are finite intersections of such
  integral conditions, this is uniform convergence in the weak
  topology; `q = C_t` itself is included.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5334

open MeasureTheory

/-- `value(w)`: the natural number whose most-significant-first binary
word is `w` (`true` is the digit 1). -/
def wordValue (w : List Bool) : ℕ :=
  w.foldl (fun acc d => 2 * acc + d.toNat) 0

/-- `n_k = value(1 p v^k s)`, with `v^k` the `k`-fold concatenation of
`v`. -/
def numeratorWord (p v s : List Bool) (k : ℕ) : ℕ :=
  wordValue (true :: (p ++ (List.replicate k v).flatten ++ s))

/-- `b(n)`: the most-significant-first binary word of `n` with its
leading 1 removed. -/
def binTail (n : ℕ) : List Bool :=
  (Nat.bits n).reverse.tail

/-- `x_k = 2^t (2^j n_k + 1) / 3^t - 1`, as a rational number. -/
def inverseSource (t j n : ℕ) : ℚ :=
  2 ^ t * (2 ^ j * n + 1) / 3 ^ t - 1

/-- The leading coefficient `C_t = 2^(t+j) A / 3^t`. -/
def leadCoeff (A : ℚ) (t j : ℕ) : ℚ :=
  2 ^ (t + j) * A / 3 ^ t

/-- The `m`-th binary digit after the point of `q`: the parity of
`⌊q 2^m⌋`. -/
def fracDigit (q : ℚ) (m : ℕ) : Bool :=
  decide (⌊q * 2 ^ m⌋ % 2 = 1)

/-- The periodic binary expansion of `q`: with `q.den = 2^e Q`, `Q`
odd, digit `e + 1 + i` after the point. -/
def periodDigit (q : ℚ) (i : ℕ) : Bool :=
  fracDigit q (padicValNat 2 q.den + 1 + i)

/-- The period of the expansion: the order of 2 modulo the odd part
`Q` of the denominator. -/
noncomputable def periodLength (q : ℚ) : ℕ :=
  orderOf (2 : ZMod (oddPart q.den))

/-- The stationary period measure of `q`: the uniform average of the
point masses at the shifts of the periodic expansion over one
period. -/
noncomputable def periodMeasure (q : ℚ) : Measure (ℕ → Bool) :=
  ((periodLength q : ENNReal)⁻¹) •
    ∑ i ∈ Finset.range (periodLength q), Measure.dirac (fun n => periodDigit q (i + n))

/-- The fair coin on `Bool`. -/
noncomputable def fairCoin : Measure Bool :=
  (2⁻¹ : ENNReal) • (Measure.dirac true + Measure.dirac false)

/-- The fair Bernoulli measure on `ℕ → Bool`: the infinite product of
fair coins. -/
noncomputable def fairBernoulli : Measure (ℕ → Bool) :=
  Measure.infinitePi (fun _ : ℕ => fairCoin)

/-- "x_k = 2^t(2^j n_k + 1)/3^t - 1 is a positive unit for all
sufficiently large k (in the infinite subset `E'` of `E`) and makes t
odd shortcut steps followed by j even steps to n_k". -/
def InverseSegments (p v s : List Bool) (E : Set ℕ) (t j : ℕ) (E' : Set ℕ) : Prop :=
  E' ⊆ E ∧ E'.Infinite ∧ ∃ K : ℕ, ∀ k ∈ E', K ≤ k →
    ∃ x : ℕ, (x : ℚ) = inverseSource t j (numeratorWord p v s k) ∧ 0 < x ∧ ¬ 3 ∣ x ∧
      (∀ i < t, Odd (collatzT^[i] x)) ∧ (∀ i < j, Even (collatzT^[t + i] x)) ∧
      collatzT^[t + j] x = numeratorWord p v s k

/-- "b(x_k) has bounded beginning and ending pieces around the periodic
binary expansion of 2^(t+j)*A/3^t", the bound `L` depending on `t`. -/
def BoundedPieces (p v s : List Bool) (A : ℚ) (t j : ℕ) (E' : Set ℕ) : Prop :=
  ∃ L K : ℕ, ∀ k ∈ E', K ≤ k →
    ∀ x : ℕ, (x : ℚ) = inverseSource t j (numeratorWord p v s k) →
      ∃ (P S : List Bool) (s₀ m : ℕ), P.length ≤ L ∧ S.length ≤ L ∧
        binTail x = P ++ (List.range m).map (fun i => periodDigit (leadCoeff A t j) (s₀ + i)) ++ S

/-- "The stationary period measures tend to fair Bernoulli as t tends to
infinity, uniformly in the unit numerator": weak convergence, uniform
over every rational with the same odd denominator part as `C_t`. -/
def NormalPeriods (A : ℚ) (j : ℕ → ℕ) : Prop :=
  ∀ f : BoundedContinuousFunction (ℕ → Bool) ℝ, ∀ ε : ℝ, 0 < ε →
    ∃ t₀ : ℕ, ∀ t, t₀ ≤ t → ∀ q : ℚ, oddPart q.den = oddPart (leadCoeff A t (j t)).den →
      |∫ ω, f ω ∂(periodMeasure q) - ∫ ω, f ω ∂fairBernoulli| < ε

/-- The full claim: integral inverse segments at every depth, bounded
end pieces around the periodic expansion of `C_t` for large depth, and
the uniform convergence of the period measures to fair Bernoulli. -/
def statement : Prop :=
  ∀ p v s : List Bool, 0 < v.length →
    ∀ A B : ℚ, (∀ k : ℕ, (numeratorWord p v s k : ℚ) = A * 2 ^ (v.length * k) + B) →
      ∀ E : Set ℕ, E.Infinite → (∀ k ∈ E, ¬ 3 ∣ numeratorWord p v s k) →
        ∃ (j : ℕ → ℕ) (E' : ℕ → Set ℕ),
          (∀ t, InverseSegments p v s E t (j t) (E' t)) ∧
          (∃ t₀ : ℕ, ∀ t, t₀ ≤ t → BoundedPieces p v s A t (j t) (E' t)) ∧
          NormalPeriods A j

end Collatz.L5334
