/-
Collatz/G0Cycles/L2916_FullFoldLanguageConsumer/Statement.lean -- the
statement of claim L2916 (full fold language consumer).

Wiki claim: wiki/theory/g0_cycles/L2916_full_fold_language_consumer.
Statement field: For a primitive positive ordinary P/R/V source as in L2914, let n
be its expanded period, c its down count, m its physical minimum,
Delta' its folded width, and p(l) its complete six-row context count.
For every integer l>=1, p(l)<26(l+7)25000^(l/22). Put
Q_t=26(22t+7)25000^t and N0=25000^50. For integer t>=1,
n>Q_t implies Delta'>=3^(53t) and m>(27/2)3^(53t).
In particular n>=N0 implies m>n^(11/2). No such source has
36000000<n<=N0. These conclusions use only the elementary
structural part of L2914. If, additionally, for all positive
integers A,K with A>=H0 one has
abs(A log(2)-K log(3))>=A^(-17/4), then every such source
satisfies n<max(N0,H0/3).

Rendering notes:

* "A primitive positive ordinary P/R/V source as in L2914" is L2914's
  hypotheses: an odd cycle `x` of period `K` (`Collatz.L2914.OddCycle`)
  whose literal first returns to `J_H` have words `P, R, V`
  (`Collatz.L2914.ReturnWords`). Its expanded period `n` is
  `numVertices H x K`, its down count `c` is `countWord H x K wordR`
  (it enters no conclusion), its physical minimum `m` is
  `minState x`, and its folded width `Delta'` is
  `width (folded H x K)`, all as in L2914's statement.
* "Its complete six-row cyclic word" is a row list `L` of length `n`
  whose rows carry every folded entry to its cyclic successor
  (`IsRowWord`, the row clause of L2914's `rowsTiles`). L2914 proves
  that such a list exists; since the folded entries are integers, the
  row of each entry is determined by the entry and its successor, so
  the list is unique, and the statement quantifies over every such
  list. The complete length-`l` context at position `i` is the list
  of the `l` rows read cyclically from `i` (`context`); `p(l)` counts
  the distinct contexts over the `n` positions (`contextCount`). A
  context is a list over all six rows, so it retains every signed
  carry (`D` and `E` are not merged with `R`).
* `25000^(l/22)`, `n^(11/2)` and `A^(-17/4)` are real powers
  (`Real.rpow`); the integers `l`, `t`, `A`, `K` are natural numbers,
  `l >= 1`, `t >= 1`, `A, K > 0`. The bounds on `Delta'` and `m` in the
  `Q_t` clause are read in ℚ, the others in ℝ. `H0` is any real
  number.
* "No such source has 36000000<n<=N0" is the negation of
  `36000000 < n ∧ n ≤ N0`.
* "These conclusions use only the elementary structural part of
  L2914" describes the proof: the statement takes no hypothesis
  beyond the source (in particular not L328's measure), except the
  displayed logarithm premise of the final clause.
-/
import Mathlib
import Collatz.G0Cycles.L2914_UnguardedIntegralReturnFold.Statement

namespace Collatz.L2916

open Collatz.L2914

/-- "Its complete six-row cyclic word": a row list of length `n` whose
rows carry each folded entry to its cyclic successor. -/
def IsRowWord (H : ℕ) (x : ℕ → ℕ) (K : ℕ) (L : List Row) : Prop :=
  L.length = numVertices H x K ∧
    ∀ i < numVertices H x K,
      (folded H x K).getD ((i + 1) % numVertices H x K) 0 =
        (L.getD i Row.P).apply ((folded H x K).getD i 0)

/-- The complete length-`l` context at position `i`: the rows at
positions `i, ..., i + l - 1`, read cyclically. -/
def context (L : List Row) (i l : ℕ) : List Row :=
  (List.range l).map fun k => L.getD ((i + k) % L.length) Row.P

/-- `p(l)`, the number of distinct complete length-`l` contexts. -/
def contextCount (L : List Row) (l : ℕ) : ℕ :=
  ((Finset.range L.length).image fun i => context L i l).card

/-- `Q_t = 26 (22t + 7) 25000^t`. -/
def Q (t : ℕ) : ℕ :=
  26 * (22 * t + 7) * 25000 ^ t

/-- `N0 = 25000^50`. -/
def N0 : ℕ :=
  25000 ^ 50

/-- `p(l) < 26 (l + 7) 25000^(l/22)` for every `l ≥ 1`. -/
def contextBound (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : Prop :=
  ∀ L : List Row, IsRowWord H x K L → ∀ l : ℕ, 1 ≤ l →
    (contextCount L l : ℝ) < 26 * ((l : ℝ) + 7) * (25000 : ℝ) ^ ((l : ℝ) / 22)

/-- For `t ≥ 1`, `n > Q_t` implies `Delta' ≥ 3^(53t)` and
`m > (27/2) 3^(53t)`. -/
def spacingBound (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : Prop :=
  ∀ t : ℕ, 1 ≤ t → Q t < numVertices H x K →
    (3 : ℚ) ^ (53 * t) ≤ width (folded H x K) ∧
      (27 / 2 : ℚ) * 3 ^ (53 * t) < minState x

/-- `n ≥ N0` implies `m > n^(11/2)`. -/
def largeBound (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : Prop :=
  N0 ≤ numVertices H x K →
    (numVertices H x K : ℝ) ^ ((11 : ℝ) / 2) < minState x

/-- No source has `36000000 < n ≤ N0`. -/
def bandExclusion (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : Prop :=
  ¬ (36000000 < numVertices H x K ∧ numVertices H x K ≤ N0)

/-- If `|A log 2 - K log 3| ≥ A^(-17/4)` for all positive integers
`A, K` with `A ≥ H0`, then `n < max(N0, H0/3)`. -/
def conditionalBound (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : Prop :=
  ∀ H0 : ℝ,
    (∀ A K' : ℕ, 0 < A → 0 < K' → H0 ≤ (A : ℝ) →
      (A : ℝ) ^ (-(17 / 4 : ℝ)) ≤ |(A : ℝ) * Real.log 2 - (K' : ℝ) * Real.log 3|) →
    (numVertices H x K : ℝ) < max (N0 : ℝ) (H0 / 3)

/-- The full claim: for every primitive positive ordinary P/R/V source
as in L2914, the context bound, the spacing bound, the large-period
minimum bound, the band exclusion and the conditional period bound. -/
def statement : Prop :=
  ∀ (H : ℕ) (x : ℕ → ℕ) (K : ℕ), OddCycle x K → ReturnWords H x →
    contextBound H x K ∧ spacingBound H x K ∧ largeBound H x K ∧
      bandExclusion H x K ∧ conditionalBound H x K

end Collatz.L2916
