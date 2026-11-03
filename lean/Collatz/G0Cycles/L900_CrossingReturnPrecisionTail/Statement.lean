/-
Collatz/G0Cycles/L900_CrossingReturnPrecisionTail/Statement.lean -- the
statement of claim L900 (crossing return precision tail).

Wiki claim: wiki/theory/g0_cycles/L900_crossing_return_precision_tail.
Statement field: Let m>=3 and 2<=k<=m-1 be integers. Choose independently
and uniformly binary words u,v of lengths m-2,m and weights k-1,k, and put
w=0u1v, A=2m, K=2k, a=m-1, N=binom(m-2,k-1)binom(m,k).
Indices of w are cyclic modulo 2m. Put W_i=sum_{t=0}^{a-1}w_{i+t}.
Let r be the least positive i with W_i=k, w_i=1 and w_{i+a}=0,
and put h=sum_{t=0}^{r-1}w_t. Such an r exists and is less than 2m.
For 1<=r0<=m-2 and 0<=h0<=r0-1, the number of these words with
(r,h)=(r0,h0) is
[binom(r0-1,h0)^2-binom(r0-1,h0-1)binom(r0-1,h0+1)]
binom(m-2-r0,k-2-h0)binom(m-r0,k-h0), with invalid binomial
coefficients interpreted as zero. In particular,
Pr(r=m-2,h=k-2)=k(k-1)/(m(m-1)(m-2)).
For every n>=1, m=12n,k=7n gives A=24n,K=14n in the strip
4/7<K/A<log_3(2), with D=2^A-3^K>=2^(A-1), and
E[2^r]>=7*2^(A/2)/(48A). Thus for any fixed C>0,d>=0 and
eta<1/2, E[2^r]>C A^d 2^(eta A) for all sufficiently large n
in this family. All words, including repetitions, are counted.
This concerns the unconditioned crossing law, not its restriction
to an actual residue coincidence. [map: shortcut T application]

Rendering notes:

* Binary words are `List Bool` (`true` is the letter 1); the words of
  length `n` and weight `k` are `binWords n k`, the lists `List.ofFn f`
  of the functions `f : Fin n → Bool` with `k` letters `true`. The
  product space of pairs `(u, v)` is `crossSpace m k`; since the two
  words are chosen independently and uniformly, the law is the uniform
  law on this finite set, every pair counted once ("all words, including
  repetitions, are counted": no quotient by rotation or coincidence).
* `w = 0u1v` is `crossWord u v`, of length `2m`; its letter `w_i` at a
  cyclic index is `wBit m u v i`, read at `i % (2m)` as 0 or 1.
  `W_i` is `window m u v i`, with `a = m - 1`.
* `r` is `retR m k u v`, the infimum of the positive `i` with
  `IsReturn` (`W_i = k`, `w_i = 1`, `w_{i+a} = 0`); "such an r exists"
  is stated as `IsLeast` of that set at `retR`, together with
  `retR < 2m`. `h` is `retH m k u v`.
* `N = binom(m-2,k-1) binom(m,k)` is stated as the cardinality of
  `crossSpace m k`. "The number of these words with (r,h) = (r0,h0)"
  is `typeCount m k r0 h0`, the number of pairs `(u, v)` of the space
  of that type; the count identity is stated in `ℤ`, with every
  binomial `binomZ` taking integer arguments and returning zero off
  `0 ≤ j ≤ n` (the "invalid binomial coefficients interpreted as
  zero").
* `Pr(r = m-2, h = k-2)` is `typeCount m k (m-2) (k-2)` divided by the
  cardinality of the space, in `ℚ`; `E[2^r]` is `momentTwoPow m k`, the
  uniform average of `2^r` over the space, in `ℝ`.
* The family part keeps `A = 2m` and `K = 2k` for `m = 12n`, `k = 7n`
  and states `A = 24n`, `K = 14n`. The strip is read over `ℝ` with
  `log_3(2) = Real.logb 3 2`; `D = 2^A - 3^K ≥ 2^(A-1)` is read in `ℤ`;
  in `E[2^r] ≥ 7·2^(A/2)/(48A)` the power `2^(A/2)` is a real power.
* "For any fixed C > 0, d ≥ 0 and eta < 1/2, ... for all sufficiently
  large n in this family" is `∀ C d η : ℝ`, with those hypotheses,
  `∃ n₀, ∀ n ≥ n₀` (with `n ≥ 1`), with `A^d` and `2^(eta A)` real
  powers.
* The closing sentence on the unconditioned law and the map tag are
  scope remarks: the law above is the whole uniform product law, with
  no conditioning on residue coincidences.
-/
import Mathlib

namespace Collatz.L900

/-- The binary words of length `n` and weight `k`: lists of `n` letters
(`true` is the letter 1) with `k` letters `true`. -/
def binWords (n k : ℕ) : Finset (List Bool) :=
  ((Finset.univ : Finset (Fin n → Bool)).image List.ofFn).filter
    (fun l => l.count true = k)

/-- The crossing product space: pairs `(u, v)` of words of lengths
`m - 2`, `m` and weights `k - 1`, `k`. -/
def crossSpace (m k : ℕ) : Finset (List Bool × List Bool) :=
  binWords (m - 2) (k - 1) ×ˢ binWords m k

/-- The word `w = 0u1v`. -/
def crossWord (u v : List Bool) : List Bool :=
  false :: (u ++ true :: v)

/-- The letter `w_i` (as 0 or 1), the index read cyclically modulo
`2m`. -/
def wBit (m : ℕ) (u v : List Bool) (i : ℕ) : ℕ :=
  ((crossWord u v).getD (i % (2 * m)) false).toNat

/-- `W_i = ∑_{t=0}^{a-1} w_{i+t}` with `a = m - 1`. -/
def window (m : ℕ) (u v : List Bool) (i : ℕ) : ℕ :=
  ∑ t ∈ Finset.range (m - 1), wBit m u v (i + t)

/-- The return condition at `i`: `W_i = k`, `w_i = 1` and `w_{i+a} = 0`. -/
def IsReturn (m k : ℕ) (u v : List Bool) (i : ℕ) : Prop :=
  window m u v i = k ∧ wBit m u v i = 1 ∧ wBit m u v (i + (m - 1)) = 0

/-- `r`: the least positive `i` with the return condition. -/
noncomputable def retR (m k : ℕ) (u v : List Bool) : ℕ :=
  sInf {i | 0 < i ∧ IsReturn m k u v i}

/-- `h = ∑_{t=0}^{r-1} w_t`. -/
noncomputable def retH (m k : ℕ) (u v : List Bool) : ℕ :=
  ∑ t ∈ Finset.range (retR m k u v), wBit m u v t

/-- The binomial coefficient with integer arguments, zero off
`0 ≤ j ≤ n`. -/
def binomZ (n j : ℤ) : ℤ :=
  if 0 ≤ j ∧ j ≤ n then (n.toNat.choose j.toNat : ℤ) else 0

/-- The number of pairs `(u, v)` of the space with `(r, h) = (r0, h0)`. -/
noncomputable def typeCount (m k r0 h0 : ℕ) : ℕ :=
  ((crossSpace m k).filter
    (fun x => retR m k x.1 x.2 = r0 ∧ retH m k x.1 x.2 = h0)).card

/-- `E[2^r]` under the uniform product law. -/
noncomputable def momentTwoPow (m k : ℕ) : ℝ :=
  (∑ x ∈ crossSpace m k, (2 : ℝ) ^ retR m k x.1 x.2) / (crossSpace m k).card

/-- The general cell: `N`, the existence and range of the return, the
exact return-type counts and the long-return probability. -/
def generalCell : Prop :=
  ∀ m k : ℕ, 3 ≤ m → 2 ≤ k → k ≤ m - 1 →
    (crossSpace m k).card = (m - 2).choose (k - 1) * m.choose k ∧
    (∀ x ∈ crossSpace m k,
      IsLeast {i | 0 < i ∧ IsReturn m k x.1 x.2 i} (retR m k x.1 x.2) ∧
        retR m k x.1 x.2 < 2 * m) ∧
    (∀ r0 h0 : ℕ, 1 ≤ r0 → r0 ≤ m - 2 → h0 ≤ r0 - 1 →
      (typeCount m k r0 h0 : ℤ) =
        (binomZ ((r0 : ℤ) - 1) h0 ^ 2 -
            binomZ ((r0 : ℤ) - 1) ((h0 : ℤ) - 1) * binomZ ((r0 : ℤ) - 1) ((h0 : ℤ) + 1)) *
          binomZ ((m : ℤ) - 2 - r0) ((k : ℤ) - 2 - h0) *
          binomZ ((m : ℤ) - r0) ((k : ℤ) - h0)) ∧
    (typeCount m k (m - 2) (k - 2) : ℚ) / (crossSpace m k).card =
      ((k : ℚ) * ((k : ℚ) - 1)) / ((m : ℚ) * ((m : ℚ) - 1) * ((m : ℚ) - 2))

/-- The family `m = 12n`, `k = 7n`: `A = 24n`, `K = 14n`, the strip,
the deep conductor and the moment lower bound. -/
def deepFamily : Prop :=
  ∀ n m k : ℕ, 1 ≤ n → m = 12 * n → k = 7 * n →
    2 * m = 24 * n ∧ 2 * k = 14 * n ∧
    (4 / 7 : ℝ) < ((2 * k : ℕ) : ℝ) / ((2 * m : ℕ) : ℝ) ∧
    ((2 * k : ℕ) : ℝ) / ((2 * m : ℕ) : ℝ) < Real.logb 3 2 ∧
    (2 : ℤ) ^ (2 * m - 1) ≤ 2 ^ (2 * m) - 3 ^ (2 * k) ∧
    7 * (2 : ℝ) ^ (((2 * m : ℕ) : ℝ) / 2) / (48 * ((2 * m : ℕ) : ℝ)) ≤
      momentTwoPow m k

/-- The moment obstruction: `E[2^r] > C A^d 2^(eta A)` eventually in
the family, for fixed `C > 0`, `d ≥ 0`, `eta < 1/2`. -/
def momentTail : Prop :=
  ∀ C d η : ℝ, 0 < C → 0 ≤ d → η < 1 / 2 →
    ∃ n₀ : ℕ, ∀ n m k : ℕ, n₀ ≤ n → 1 ≤ n → m = 12 * n → k = 7 * n →
      C * ((2 * m : ℕ) : ℝ) ^ d * (2 : ℝ) ^ (η * ((2 * m : ℕ) : ℝ)) <
        momentTwoPow m k

/-- The full claim. -/
def statement : Prop :=
  generalCell ∧ deepFamily ∧ momentTail

end Collatz.L900
