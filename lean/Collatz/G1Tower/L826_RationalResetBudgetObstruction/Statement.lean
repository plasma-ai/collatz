/-
Collatz/G1Tower/L826_RationalResetBudgetObstruction/Statement.lean -- the
statement of claim L826 (a rational reset-budget obstruction).

Wiki claim: wiki/theory/g1_tower/L826_rational_reset_budget_obstruction.
Statement field: There exist integers d_i>=2 and g_i>=1 and positive dyadic
rationals m_i>=1, i>=0, with d_i tending to infinity, such that
2^(d_(i+1)+g_i)m_(i+1)=3^d_i m_i+2^g_i-1 for every i.
Set x_i=2^d_i m_i-1. Between these block endpoints apply
x -> (3x+1)/2 for d_i steps and x -> x/2 for g_i steps, according
to the prescribed word w=1^d_0 0^g_0 1^d_1 0^g_1 ... .
Write z_k for the resulting state at individual time k.
Let runDepth(w,k) be the number of consecutive ones starting at k,
and let the future score from k at distance j be
3 runDepth(w,k+j)-2j, for k,j in N.
All these rational states are positive and satisfy
z_k+1>=2^runDepth(w,k). The word satisfies positional H1:
for every V in N there is K in N such that every k>=K with
3 runDepth(w,k+j)<=3 runDepth(w,k)+2j for all j>=0 has
runDepth(w,k)>V. Put e_i=v_3(m_i), a_i=d_i+e_i and
b_i=v_3(2^g_i-1). All e_i are nonnegative;
e_(i+1)=min(a_i,b_i) when a_i!=b_i and e_(i+1)>=a_i when
a_i=b_i. Infinitely many indices satisfy
e_i=0, g_i=2*3^(d_i-1), and e_(i+1)>=d_i.
At each such index the first following run start is the unique
maximum of the future score measured from the first zero of this
block, and 3d_(i+1)>2g_i. Thus even these exact recurrence, size,
ternary-valuation and H1 conditions do not imply finitely many
such resets or finite total gap cost. The construction has
m_0=1,d_0=2 and m_1=5/4,d_1=2; it does not satisfy the requirement
that every m_i be an odd integer, and is not a natural Collatz orbit.
[map: prescribed shortcut branches on positive rationals]

Rendering notes:

* The data are `d g : ℕ → ℕ` and `m : ℕ → ℚ`; "positive dyadic rational
  m_i >= 1" is `1 ≤ m i` with `IsDyadic (m i)` (an integer over a power
  of two), and "d_i tending to infinity" is `Tendsto d atTop atTop`.
* The prescribed word is `word d g`, a `Bool` stream (`true` for 1):
  position `k` is `true` exactly when `k` lies in the run
  `[blockStart d g i, blockStart d g i + d i)` of some block, where
  `blockStart d g i` is the sum of the first `i` block lengths
  `d j + g j`. The state `state d g m` starts at `z_0 = x_0 =
  2^d_0 m_0 - 1` and steps by `(3x+1)/2` on a `true` and `x/2` on a
  `false`; the block endpoints `x_i` are then forced by the
  recurrence, not imposed separately, so they are not named in the
  statement.
* `runDepth w k` is the number of consecutive `true`s of `w` from `k`
  (`Nat.find` of the first `false`, with value 0 if there is none),
  and `score w k j` is `3 runDepth(w,k+j) - 2 j` in ℤ. Positional H1
  is `PositionalH1`, with the inequality `3 runDepth(w,k+j) <=
  3 runDepth(w,k) + 2 j` cleared of the denominator.
* `valE`, `valA`, `valB` are `e_i`, `a_i`, `b_i` as `padicValRat 3`,
  valued in ℤ; the nonnegativity, `min` and `>=` conditions are the
  corresponding conjuncts of `statement`. `IsReset` collects the
  three conditions `e_i = 0`, `g_i = 2 * 3^(d_i - 1)`,
  `e_(i+1) >= d_i`, and "infinitely many indices" is
  `{i | IsReset d g m i}.Infinite`.
* "The first following run start" after the reset block `i` is time
  `blockStart d g (i + 1)`, at distance `g i` from the first zero
  `blockStart d g i + d i` of the block. "Unique maximum of the future
  score measured from the first zero" is the strict inequality of
  `score` at every other distance `j ≠ g i` against `score` at `g i`.
* The closing remarks ("does not satisfy the requirement that every
  m_i be an odd integer", "not a natural Collatz orbit") are rendered
  by the last conjunct only: `¬ ∀ i, ∃ n : ℤ, Odd n ∧ m i = n`. The
  construction values `m 0 = 1`, `d 0 = 2`, `m 1 = 5 / 4`, `d 1 = 2`
  are conjuncts of `statement`.
-/
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Nat.Find
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Order.Filter.AtTopBot.Basic

namespace Collatz.L826

open Filter

/-- A dyadic rational: an integer divided by a power of two. -/
def IsDyadic (q : ℚ) : Prop := ∃ (n : ℤ) (k : ℕ), q = n / 2 ^ k

/-- The time `t_i` at which block `i` (the run `1^(d i)` followed by the gap `0^(g i)`)
starts. -/
def blockStart (d g : ℕ → ℕ) (i : ℕ) : ℕ := ∑ j ∈ Finset.range i, (d j + g j)

open Classical in
/-- The prescribed word `w = 1^d_0 0^g_0 1^d_1 0^g_1 ...`, with `true` for `1`. -/
noncomputable def word (d g : ℕ → ℕ) (k : ℕ) : Bool :=
  decide (∃ i, blockStart d g i ≤ k ∧ k < blockStart d g i + d i)

/-- The state `z_k` at individual time `k`: `z_0 = x_0 = 2^d_0 m_0 - 1`, then
`x -> (3x+1)/2` on a `1` of the word and `x -> x/2` on a `0`. -/
noncomputable def state (d g : ℕ → ℕ) (m : ℕ → ℚ) : ℕ → ℚ
  | 0 => 2 ^ d 0 * m 0 - 1
  | k + 1 => if word d g k = true then (3 * state d g m k + 1) / 2 else state d g m k / 2

open Classical in
/-- `runDepth w k`: the number of consecutive ones of `w` starting at `k`. -/
noncomputable def runDepth (w : ℕ → Bool) (k : ℕ) : ℕ :=
  if h : ∃ r, w (k + r) = false then Nat.find h else 0

/-- The future score from `k` at distance `j`: `3 runDepth(w,k+j) - 2j`. -/
noncomputable def score (w : ℕ → Bool) (k j : ℕ) : ℤ := 3 * (runDepth w (k + j) : ℤ) - 2 * j

/-- Positional H1. -/
def PositionalH1 (w : ℕ → Bool) : Prop :=
  ∀ V : ℕ, ∃ K : ℕ, ∀ k ≥ K,
    (∀ j : ℕ, 3 * (runDepth w (k + j) : ℤ) ≤ 3 * (runDepth w k : ℤ) + 2 * j) →
      V < runDepth w k

/-- `e_i = v_3(m_i)`. -/
noncomputable def valE (m : ℕ → ℚ) (i : ℕ) : ℤ := padicValRat 3 (m i)

/-- `a_i = d_i + e_i`. -/
noncomputable def valA (d : ℕ → ℕ) (m : ℕ → ℚ) (i : ℕ) : ℤ := (d i : ℤ) + valE m i

/-- `b_i = v_3(2^g_i - 1)`. -/
noncomputable def valB (g : ℕ → ℕ) (i : ℕ) : ℤ := padicValRat 3 ((2 : ℚ) ^ g i - 1)

/-- The index `i` is an expensive reset: `e_i = 0`, `g_i = 2 * 3^(d_i - 1)`, `e_(i+1) >= d_i`. -/
def IsReset (d g : ℕ → ℕ) (m : ℕ → ℚ) (i : ℕ) : Prop :=
  valE m i = 0 ∧ g i = 2 * 3 ^ (d i - 1) ∧ (d i : ℤ) ≤ valE m (i + 1)

/-- The claim L826. -/
def statement : Prop :=
  ∃ (d g : ℕ → ℕ) (m : ℕ → ℚ),
    (∀ i, 2 ≤ d i) ∧ (∀ i, 1 ≤ g i) ∧ (∀ i, 1 ≤ m i ∧ IsDyadic (m i)) ∧
    Tendsto d atTop atTop ∧
    (∀ i, (2 : ℚ) ^ (d (i + 1) + g i) * m (i + 1) = 3 ^ d i * m i + 2 ^ g i - 1) ∧
    (∀ k, 0 < state d g m k ∧ (2 : ℚ) ^ runDepth (word d g) k ≤ state d g m k + 1) ∧
    PositionalH1 (word d g) ∧
    (∀ i, 0 ≤ valE m i) ∧
    (∀ i, valA d m i ≠ valB g i → valE m (i + 1) = min (valA d m i) (valB g i)) ∧
    (∀ i, valA d m i = valB g i → valA d m i ≤ valE m (i + 1)) ∧
    {i | IsReset d g m i}.Infinite ∧
    (∀ i, IsReset d g m i →
      (∀ j, j ≠ g i →
        score (word d g) (blockStart d g i + d i) j <
          score (word d g) (blockStart d g i + d i) (g i)) ∧
      2 * g i < 3 * d (i + 1)) ∧
    m 0 = 1 ∧ d 0 = 2 ∧ m 1 = 5 / 4 ∧ d 1 = 2 ∧
    ¬ ∀ i, ∃ n : ℤ, Odd n ∧ m i = n

end Collatz.L826
