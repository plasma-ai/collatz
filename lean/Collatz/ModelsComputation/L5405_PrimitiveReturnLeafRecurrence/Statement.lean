/-
Collatz/ModelsComputation/L5405_PrimitiveReturnLeafRecurrence/Statement.lean
-- the statement of claim L5405 (odd cohorts have an exact
selected-leaf source).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence.
Statement field: For the shortcut 3x+1 map and dyadic A>=4, let R_A(b)
count odd starts below A first exiting at b, and K_A transport old exit
labels to their first exit at 2A, discarding labels trapped below 2A.
New odd starts in [A,2A) give xi_A, so R_(2A)=K_A R_A+xi_A. Put
Z_A={integer m: (3A+1)/4<=m<A, m=1 mod 3}, and eta_A(b)=#{m in Z_A:first
exit from A is b}. There is a direct source d_A with 0<=d_A(a)<=2 such
that xi_A=d_A+K_A eta_A. Each old component with R_A(b)>1 has 2
eta_A(b)+1<=R_A(b); singleton components have eta_A(b)<=1. The bound
eta_A<=R_A/3 is false.

Rendering notes:

* The shortcut map is the corpus `collatzT`; its `k`-th iterate is
  `collatzT^[k]`. "Dyadic A>=4" is `IsDyadic A`: `A = 2 ^ k` with
  `2 <= k`. Starts and labels are natural numbers, "odd" is
  `n % 2 = 1`, and "starts below A" are the positive integers `n < A`
  (`Finset.Ico 1 A`).
* "`n` first exits `A` at `b`" is `FirstExit A n b`: some iterate
  `collatzT^[k] n` equals `b`, `b >= A`, and all earlier iterates
  (`j < k`) are `< A`. A start that never reaches `[A, infinity)` has no
  label: it is trapped, and is counted by no `b`. The label of a start
  below `A` is unique (`FirstExit` is functional).
* `R_A(b)` is `oddCount A b`, the number of odd `n` in `[1, A)` with
  `FirstExit A n b`. `xi_A(b)` is `newSource A b`, the number of odd `n`
  in `[A, 2A)` with `FirstExit (2 * A) n b`. `eta_A(b)` is `selected A b`,
  the number of `m` in `Z_A` (`selectedSet A`) with `FirstExit A m b`;
  `(3A+1)/4 <= m` is `3 * A + 1 <= 4 * m`, and "integer m ... m < A" is
  `m < A` over `ℕ` (so `m >= 0`, and `m = 1 mod 3` forces `m >= 1`).
* `K_A` is `transport A`, acting on a count function `v : ℕ → ℕ`:
  `(K_A v)(b')` sums `v b` over the old labels `b in [A, 2A)` whose
  first exit at `2A` is `b'` (`FirstExit (2 * A) b b'`); an old label with
  no first exit at `2A` is trapped and contributes to no `b'`. Every exit
  label of a start below `A` lies in `[A, 3A/2)`, so the sum over
  `[A, 2A)` loses no old label. Quantities are functions `ℕ → ℕ`
  compared pointwise; `R_(2A)` is `oddCount (2 * A)`.
* "There is a direct source `d_A` with `0 <= d_A(a) <= 2` such that
  `xi_A = d_A + K_A eta_A`" is the existence of `d : ℕ → ℕ` with
  `d a <= 2` for all `a` and `newSource A b = d b + transport A
  (selected A) b` for all `b`.
* "Each old component with `R_A(b) > 1`" is `1 < oddCount A b`, and
  "singleton components" are `oddCount A b = 1`; both are quantified
  over all `b`.
* "The bound `eta_A <= R_A/3` is false" is the negation of the
  universal bound over all dyadic `A >= 4` and all `b`, rendered as
  `3 * selected A b <= oddCount A b` (no division).
-/
import Collatz.Core

namespace Collatz.L5405

open Collatz

/-- `A` is a power of two `2 ^ k` with `k >= 2`, i.e. dyadic `A >= 4`. -/
def IsDyadic (A : ℕ) : Prop :=
  ∃ k : ℕ, 2 ≤ k ∧ A = 2 ^ k

/-- `FirstExit A n b`: the shortcut orbit of `n` first reaches
`[A, infinity)` at the value `b`. -/
def FirstExit (A n b : ℕ) : Prop :=
  ∃ k : ℕ, collatzT^[k] n = b ∧ A ≤ b ∧ ∀ j < k, collatzT^[j] n < A

open Classical in
/-- `R_A(b)`: the number of odd starts below `A` first exiting at `b`. -/
noncomputable def oddCount (A b : ℕ) : ℕ :=
  ((Finset.Ico 1 A).filter (fun n => n % 2 = 1 ∧ FirstExit A n b)).card

open Classical in
/-- `xi_A(b)`: the number of new odd starts in `[A, 2A)` whose first
exit from `2A` is `b`. -/
noncomputable def newSource (A b : ℕ) : ℕ :=
  ((Finset.Ico A (2 * A)).filter (fun n => n % 2 = 1 ∧ FirstExit (2 * A) n b)).card

open Classical in
/-- `K_A v`: the old exit labels `b in [A, 2A)` carry their counts
`v b` to their first exit `b'` at `2A`; labels with no first exit at
`2A` are discarded. -/
noncomputable def transport (A : ℕ) (v : ℕ → ℕ) (b' : ℕ) : ℕ :=
  ∑ b ∈ Finset.Ico A (2 * A), if FirstExit (2 * A) b b' then v b else 0

/-- `Z_A`: the integers `m` with `(3A+1)/4 <= m < A` and `m = 1 mod 3`. -/
def selectedSet (A : ℕ) : Finset ℕ :=
  (Finset.range A).filter (fun m => 3 * A + 1 ≤ 4 * m ∧ m % 3 = 1)

open Classical in
/-- `eta_A(b)`: the number of `m in Z_A` whose first exit from `A` is `b`. -/
noncomputable def selected (A b : ℕ) : ℕ :=
  ((selectedSet A).filter (fun m => FirstExit A m b)).card

/-- The statement of claim L5405. -/
def statement : Prop :=
  (∀ A : ℕ, IsDyadic A →
    (∀ b, oddCount (2 * A) b = transport A (oddCount A) b + newSource A b) ∧
    (∃ d : ℕ → ℕ, (∀ a, d a ≤ 2) ∧
      ∀ b, newSource A b = d b + transport A (selected A) b) ∧
    (∀ b, 1 < oddCount A b → 2 * selected A b + 1 ≤ oddCount A b) ∧
    (∀ b, oddCount A b = 1 → selected A b ≤ 1)) ∧
  ¬ (∀ A : ℕ, IsDyadic A → ∀ b, 3 * selected A b ≤ oddCount A b)

end Collatz.L5405
