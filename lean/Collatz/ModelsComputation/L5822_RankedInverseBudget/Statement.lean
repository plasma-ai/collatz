/-
Collatz/ModelsComputation/L5822_RankedInverseBudget/Statement.lean -- the
statement of claim L5822 (ranked inverse-budget query).

Wiki claim: wiki/theory/models_computation/L5822_ranked_inverse_budget.
Statement field: Fix n>0, y>=0, and K>=0. For the literal S inverse
branches P(y)=4y+2, U(y)=4y/3 when 3|y, and
V(y)=(2y-1)/3 when y=2 mod 3, existence of a word
with at most K letters from {U,V} ending at 0<=m<n
is decided by this finite recursion: accept y<n;
reject when (y+1)*2^K>n*3^K; otherwise recurse on
P with the same K and on each legal U or V with K-1.
On unaccepted, unpruned states the lexicographic
natural rank (K,n*3^K-(y+1)*2^K) strictly decreases.
If every m<n has a certified orbit to 0 and K_n is
the largest number of o/u letters on those orbits
before first zero, then this query at (n,y,K_n)
accepts exactly the complete union of the orbits
of 0,...,n-1. No universal claim that an arbitrary
original's forward orbit meets an accepting query
is made.

Rendering notes:

* The literal section map `S` is `(3n+1)/2` on odd `n` (letter o),
  `3n/4` on `n = 0 mod 4` (letter u) and `(n-2)/4` on `n = 2 mod 4`
  (letter p); the branches `P`, `U`, `V` are exactly its inverse
  branches (`S (4y+2) = y`, `S (4y/3) = y` for `3 | y`,
  `S ((2y-1)/3) = y` for `y = 2 mod 3`), which is why the card's
  formulas are taken verbatim as the branch definitions. The
  budget letters o/u are the forward letters whose inverses are `V`
  and `U`; `isOU` is the predicate "odd or `0 mod 4`".
* A word is a `List Letter` over `P, U, V`, applied to `y` from the
  left, each letter's guard checked at the current value (`run`
  returns `none` on a failed guard); the word has "at most `K`
  letters from `{U,V}`" when `divisions w ≤ K`, and ends at an
  `m < n` (`m ≥ 0` is automatic in ℕ). `HasWord n y K` is that
  existence.
* The recursion is `query`, a Boolean function by well-founded
  recursion on the lexicographic rank `(K, n*3^K-(y+1)*2^K)`. A `P`
  child that is already pruned is rejected at once without a call,
  which has the same value as calling it and is what makes the
  natural-number subtraction an honest rank at every call. `U` and
  `V` are explored only when `K > 0`, with `K - 1`.
* "Strictly decreases" is stated for the integer-valued rank
  `rankOf n y K : ℕ × ℤ` under the lexicographic order, for the state
  and for each legal child (the rank is a natural pair whenever the
  state is not pruned, which part `0 ≤ D` records; a pruned child has a
  negative second component, still strictly below).
* Orbits are `S^[j] m`; "certified orbit to 0" is `∃ j, S^[j] m = 0`
  (0 is fixed by `S`). The number of o/u letters on the orbit of `m`
  before its first zero is `ouCount m`: the cardinality of the set of
  `j` such that `S^[i] m ≠ 0` for all `i ≤ j` and `S^[j] m` is
  o or u. `K_n` is the largest of these counts over `m < n`
  (`IsGreatest`). The complete union of the orbits of `0, ..., n-1`
  is `{y | ∃ m < n, ∃ j, S^[j] m = y}`.
* The closing sentence of the statement field is a non-claim and
  has no formal counterpart.
-/
import Mathlib.Data.Set.Card

namespace Collatz.L5822

/-- The literal section map: `(3n+1)/2` on odd `n`, `3n/4` on `n = 0`
mod 4, `(n-2)/4` on `n = 2` mod 4. -/
def S (n : ℕ) : ℕ :=
  if n % 2 = 1 then (3 * n + 1) / 2 else if n % 4 = 0 then 3 * n / 4 else (n - 2) / 4

/-- The forward letters o (odd) and u (`0 mod 4`), whose inverses are
the budget letters `V` and `U`. -/
def isOU (n : ℕ) : Prop :=
  n % 2 = 1 ∨ n % 4 = 0

/-- The inverse branches of `S`. -/
inductive Letter
  | P
  | U
  | V
  deriving DecidableEq

/-- A guarded inverse branch: `P(y) = 4y+2`, `U(y) = 4y/3` when
`3 | y`, `V(y) = (2y-1)/3` when `y = 2 mod 3`. -/
def inv : Letter → ℕ → Option ℕ
  | Letter.P, y => some (4 * y + 2)
  | Letter.U, y => if y % 3 = 0 then some (4 * y / 3) else none
  | Letter.V, y => if y % 3 = 2 then some ((2 * y - 1) / 3) else none

/-- Apply a word from the left, checking every guard. -/
def run : List Letter → ℕ → Option ℕ
  | [], y => some y
  | l :: w, y => (inv l y).bind (run w)

/-- The number of letters from `{U, V}`. -/
def divisions (w : List Letter) : ℕ :=
  w.countP fun l => decide (l ≠ Letter.P)

/-- Existence of a guarded word from `y` with at most `K` letters from
`{U, V}` ending at some `m < n`. -/
def HasWord (n y K : ℕ) : Prop :=
  ∃ w : List Letter, divisions w ≤ K ∧ ∃ m, run w y = some m ∧ m < n

/-- A single natural-number measure for the recursion: the clock `K`
weighted above the gap `n 3^K - (y+1) 2^K`. -/
def qmeas (n y K : ℕ) : ℕ :=
  K * (n * 3 ^ K + 1) + (n * 3 ^ K - (y + 1) * 2 ^ K)

/-- A `U` or `V` step lowers the clock, so it lowers the measure. -/
theorem qmeas_lt_pred (n y y' K : ℕ) (hK : 0 < K) : qmeas n y' (K - 1) < qmeas n y K := by
  obtain ⟨k, rfl⟩ : ∃ k, K = k + 1 := ⟨K - 1, by omega⟩
  unfold qmeas
  rw [Nat.add_sub_cancel, pow_succ, ← Nat.mul_assoc]
  generalize n * 3 ^ k = A
  have e1 : k * (A + 1) = k * A + k := by rw [Nat.mul_add, Nat.mul_one]
  have e2 : (k + 1) * (A * 3 + 1) = k * A * 3 + k + (A * 3 + 1) := by
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
  rw [e1, e2]
  omega

/-- A `P` step keeps the clock and shrinks the gap. -/
theorem qmeas_lt_P (n y K : ℕ) (hP : (4 * y + 3) * 2 ^ K ≤ n * 3 ^ K) :
    qmeas n (4 * y + 2) K < qmeas n y K := by
  unfold qmeas
  have h1 : 0 < 2 ^ K := Nat.two_pow_pos K
  have h2 : (4 * y + 2 + 1) * 2 ^ K = (y + 1) * 2 ^ K + (3 * y + 2) * 2 ^ K := by
    rw [← Nat.add_mul]
    congr 1
    omega
  have h3 : 0 < (3 * y + 2) * 2 ^ K := Nat.mul_pos (by omega) h1
  have hP' : (4 * y + 2 + 1) * 2 ^ K ≤ n * 3 ^ K := hP
  omega

/-- The finite recursion: accept `y < n`; reject when
`(y+1) 2^K > n 3^K`; otherwise recurse on `P` with the same `K` and on
each legal `U` or `V` with `K - 1`. -/
def query (n y K : ℕ) : Bool :=
  if y < n then true
  else if n * 3 ^ K < (y + 1) * 2 ^ K then false
  else
    (if hP : (4 * y + 3) * 2 ^ K ≤ n * 3 ^ K then query n (4 * y + 2) K else false) ||
    (if hU : 0 < K ∧ y % 3 = 0 then query n (4 * y / 3) (K - 1) else false) ||
    (if hV : 0 < K ∧ y % 3 = 2 then query n ((2 * y - 1) / 3) (K - 1) else false)
termination_by qmeas n y K
decreasing_by
  all_goals first
    | exact qmeas_lt_P n y K hP
    | exact qmeas_lt_pred n y _ K (by omega)

/-- The lexicographic natural rank `(K, n 3^K - (y+1) 2^K)`, with the
second component an integer. -/
def rankOf (n y K : ℕ) : ℕ × ℤ :=
  (K, (n : ℤ) * 3 ^ K - (y + 1) * 2 ^ K)

/-- The number of o/u letters on the orbit of `m` before its first zero. -/
noncomputable def ouCount (m : ℕ) : ℕ :=
  {j : ℕ | (∀ i ≤ j, S^[i] m ≠ 0) ∧ isOU (S^[j] m)}.ncard

/-- The full claim: the recursion decides word existence, the rank
decreases on unaccepted unpruned states, and at `K_n` the query accepts
exactly the union of the orbits of `0, ..., n-1`. -/
def statement : Prop :=
  (∀ n y K : ℕ, 0 < n → (query n y K = true ↔ HasWord n y K)) ∧
  (∀ n y K : ℕ, 0 < n → ¬ y < n → ¬ n * 3 ^ K < (y + 1) * 2 ^ K →
    0 ≤ (rankOf n y K).2 ∧
    Prod.Lex (· < ·) (· < ·) (rankOf n (4 * y + 2) K) (rankOf n y K) ∧
    (0 < K → y % 3 = 0 →
      Prod.Lex (· < ·) (· < ·) (rankOf n (4 * y / 3) (K - 1)) (rankOf n y K)) ∧
    (0 < K → y % 3 = 2 →
      Prod.Lex (· < ·) (· < ·) (rankOf n ((2 * y - 1) / 3) (K - 1)) (rankOf n y K))) ∧
  (∀ n K : ℕ, 0 < n → (∀ m < n, ∃ j, S^[j] m = 0) →
    IsGreatest {a | ∃ m < n, a = ouCount m} K →
    ∀ y : ℕ, query n y K = true ↔ ∃ m < n, ∃ j, S^[j] m = y)

end Collatz.L5822
