/-
Collatz/G1Tower/L3346_LinearComplexityJumpEscape/Statement.lean -- the
statement of claim L3346 (linear complexity jump escape).

Wiki claim: wiki/theory/g1_tower/L3346_linear_complexity_jump_escape.
Statement field: Let s_1,s_2,... be a sequence over a field F. Define L(T) as the least
l>=0 for which s_1,...,s_T satisfies a forward recurrence of length l,
with the recurrence imposed only at indices l+1,...,T. Let L(0)=0.
If L(t+1)>L(t) and n=L(t+1), then L(T)>T-n for n<=T<2n,
and det(s_(i+j+1))_(0<=i,j<n) is nonzero. Consequently, for every
n<N<=2n, the rows (s_k,...,s_(k-n+1)), n<=k<N, are independent.
In particular some Q in F[q], deg Q<n, satisfies [Q f]_k=0 for
n<k<N but [Q f]_n!=0, where f=sum_(k>=1)s_k q^k.
Over a finite field, a sequence that is not eventually periodic has
such orders n unbounded. This supplies finite-field rank and a
character, not an integer band lift or a coefficient-height bound.

Rendering notes:

* The sequence is `s : ℕ → F` read at the indices `k ≥ 1`; the value
  `s 0` is never used. The field `F` is quantified over `Type`.
* A forward recurrence of length `l` fitting `s_1, …, s_T` is
  `Recurrence s l T`: coefficients `c_0, …, c_(l-1)` with
  `s_k = ∑_{i<l} c_i s_(k-1-i)` for `l+1 ≤ k ≤ T`. The coefficients are
  arbitrary (a vanishing oldest coefficient is allowed); for `T ≤ l`
  the condition is empty, so `l = T` always fits and `L(T) ≤ T`.
* `L(T)` is `linComplexity s T`, the infimum of the lengths that fit
  (`sInf` on `ℕ`, nonempty by the previous remark); `L(0) = 0` is the
  case `T = 0` of the definition, not an extra hypothesis.
* "`L(t+1) > L(t)` and `n = L(t+1)`" is `L t < L (t + 1)` and
  `n = L (t + 1)`, for every `t`.
* `det(s_(i+j+1))` is the determinant of the `n × n` matrix
  `Matrix.of fun i j => s (i + j + 1)` over `Fin n`.
* The rows `(s_k, …, s_(k-n+1))` for `n ≤ k < N` are the family indexed
  by `k ∈ Set.Ico n N` of vectors `fun j : Fin n => s (k - j)`, and
  "independent" is `LinearIndependent F`.
* `f = ∑_{k≥1} s_k q^k` is the power series `seriesF s` with
  coefficient `s k` at `q ^ k` for `k ≥ 1` and `0` at `k = 0`; `Q` is a
  polynomial viewed as a power series, `deg Q < n` is
  `Q.degree < n`, and `[Q f]_k` is `PowerSeries.coeff k (Q * f)`.
  The existence of `Q` is asserted for each `N` with `n < N ≤ 2n`.
* "Over a finite field" is `[Finite F]`; "eventually periodic" is
  `∃ N p, 0 < p ∧ ∀ k ≥ N, s (k + p) = s k`; "such orders `n`
  unbounded" is `∀ B, ∃ t, L t < L (t + 1) ∧ B < L (t + 1)`.
* The closing sentence of the statement (no integer band lift or height
  bound) is a remark about scope and asserts nothing, so it has no
  rendering.
-/
import Mathlib

namespace Collatz.L3346

/-- `Recurrence s l T`: some forward recurrence of length `l` fits
`s_1, …, s_T`, imposed only at the indices `l + 1, …, T`. -/
def Recurrence {F : Type} [Field F] (s : ℕ → F) (l T : ℕ) : Prop :=
  ∃ c : ℕ → F, ∀ k, l + 1 ≤ k → k ≤ T →
    s k = ∑ i ∈ Finset.range l, c i * s (k - (i + 1))

/-- `L(T)`: the least length of a forward recurrence fitting
`s_1, …, s_T`. -/
noncomputable def linComplexity {F : Type} [Field F] (s : ℕ → F) (T : ℕ) : ℕ :=
  sInf {l | Recurrence s l T}

/-- `f = ∑_{k≥1} s_k q^k` as a formal power series. -/
noncomputable def seriesF {F : Type} [Field F] (s : ℕ → F) : PowerSeries F :=
  PowerSeries.mk fun k => if k = 0 then 0 else s k

/-- The `n × n` Hankel matrix `(s_(i+j+1))_(0≤i,j<n)`. -/
def hankel {F : Type} [Field F] (s : ℕ → F) (n : ℕ) : Matrix (Fin n) (Fin n) F :=
  Matrix.of fun i j => s (i + j + 1)

/-- `s_1, s_2, …` is eventually periodic. -/
def EventuallyPeriodic {F : Type} (s : ℕ → F) : Prop :=
  ∃ N p : ℕ, 0 < p ∧ ∀ k, N ≤ k → s (k + p) = s k

/-- The statement of L3346. -/
def statement : Prop :=
  (∀ (F : Type) [Field F] (s : ℕ → F) (t n : ℕ),
    linComplexity s t < linComplexity s (t + 1) → n = linComplexity s (t + 1) →
      (∀ T, n ≤ T → T < 2 * n → T - n < linComplexity s T) ∧
      (hankel s n).det ≠ 0 ∧
      (∀ N, n < N → N ≤ 2 * n →
        LinearIndependent F (fun k : Set.Ico n N => fun j : Fin n => s (k - j)) ∧
        ∃ Q : Polynomial F, Q.degree < n ∧
          (∀ k, n < k → k < N → PowerSeries.coeff k ((Q : PowerSeries F) * seriesF s) = 0) ∧
          PowerSeries.coeff n ((Q : PowerSeries F) * seriesF s) ≠ 0)) ∧
  (∀ (F : Type) [Field F] [Finite F] (s : ℕ → F), ¬ EventuallyPeriodic s →
    ∀ B, ∃ t, linComplexity s t < linComplexity s (t + 1) ∧ B < linComplexity s (t + 1))

end Collatz.L3346
