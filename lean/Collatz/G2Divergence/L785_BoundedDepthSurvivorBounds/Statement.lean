/-
Collatz/G2Divergence/L785_BoundedDepthSurvivorBounds/Statement.lean -- the
statement of claim L785 (bounded-depth survivor bounds).

Wiki claim: wiki/theory/g2_divergence/L785_bounded_depth_survivor_bounds.
Statement field: Let T(x)=(3x+1)/2 for odd positive integers x and T(x)=x/2 for
even positive integers x. Fix an integer B>=1. Let S_B be the set
of odd positive integers m for which every odd point on the forward
T-orbit of m has t(x)=v_2(x+1)<=B. Let F_B(j) count binary words
of length j containing no run of B+1 ones, with F_B(0)=1.
(a) For every integer j>=0,
|S_B intersect [2^j,2^(j+1))|<=F_B(j). Consequently
sum_(m in S_B) 1/m <= sum_(j>=0) F_B(j)/2^j = 2^(B+2)-2.
(b) If x_0,x_1,... are successive odd points of any positive
T-orbit and t_i=v_2(x_i+1)<=B for all i, and c_i counts the
binary carries by column in 2x_i+(x_i+1), then
limsup_(n->infinity) n^(-1) sum_(i<n)(s_2(x_i)-c_i)
<= B-log_2(4/3) < B-83/200.
(c) If in addition the T-orbit diverges to infinity, then for
every tail base r>=0 and every real W, only finitely many N>=1
satisfy 3^(O_r(N))<=2^(N+W), where O_r(N) counts odd steps in
the length-N T-prefix starting at T^r(x_0).
No recurrence of positional saturation, SAT/DRS alternative or
exclusion of a divergent orbit is asserted. [map: shortcut T]

Rendering notes:

* `T` is the corpus shortcut map `collatzT` on ℕ; its value at 0 is
  junk, and every orbit below starts at an odd natural number, so it
  stays positive. The forward orbit of `m` is `collatzT^[n] m`,
  `n ≥ 0`, so the starting point counts as a point of its own orbit.
* `t(x) = v_2(x+1)` is `depth x = padicValNat 2 (x + 1)`. `S_B` is
  `survivorSet B`; oddness on ℕ forces positivity.
* A binary word of length `j` is `w : Fin j → Bool` (`true` is the
  letter 1). "Contains a run of B+1 ones" is `HasRun B j w`: some
  `B + 1` consecutive positions all carry `true`. `F_B(j)` is
  `avoidCount B j`, the `Nat.card` of the avoiding words; the
  convention `F_B(0) = 1` is stated as the conjunct `avoidCount B 0 = 1`
  of part (a).
* `|S_B ∩ [2^j, 2^(j+1))|` is the `Set.ncard` of that intersection
  (a subset of a finite interval).
* The reciprocal mass is read in ℝ over the subtype `survivorSet B`;
  "sum ≤ sum = 2^(B+2)-2" is stated as summability of the reciprocals,
  the `tsum` comparison, and `HasSum` of `F_B(j)/2^j` with value
  `2^(B+2) - 2`, so the series is asserted to converge.
* "Successive odd points of a positive T-orbit" is
  `IsSuccessiveOddPoints x`: `x 0` is odd, and for every `i` the point
  `x (i+1)` is the first odd point of the `T`-orbit of `x i` after
  time 0 (reached at some time `k ≥ 1`, all intermediate points
  even). Any odd point of any positive orbit may serve as `x 0`.
* "Binary carries by column in a + b" is `carryCount a b`: `carryIn a
  b k` is the carry entering column `k` of the schoolbook binary
  addition (`carryIn a b 0 = 0`, and the carry out of column `k` is
  the floor of half of the column total), and `carryCount` counts the
  columns `k ≤ a + b` whose outgoing carry is 1 (no column past
  `a + b` carries). `c_i` is `carryCount (2 * x i) (x i + 1)`;
  `s_2` is `digitSum`, the binary digit sum.
* The limsup is taken in `EReal` (a complete lattice, so it exists
  for every real sequence) of the real Cesaro means
  `cesaroMean x n = n⁻¹ * ∑_{i<n} (s_2(x_i) - c_i)`; `log_2` is
  `Real.logb 2`. The strict comparison with `B - 83/200` is a
  separate conjunct of part (b).
* In (c), "the T-orbit diverges to infinity" is
  `Tendsto (fun n => collatzT^[n] (x 0)) atTop atTop` (the orbit
  through the given odd points, read from `x_0`). `O_r(N)` is
  `oddSteps (collatzT^[r] (x 0)) N`, the number of `t < N` with
  `collatzT^[t] (collatzT^[r] (x 0))` odd; `2^(N+W)` is the real
  power `(2:ℝ) ^ ((N:ℝ) + W)`. "Only finitely many N ≥ 1" is
  `Set.Finite` of the set of such `N`.
* The closing disclaimer asserts nothing and is not rendered.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L785

open Filter

/-- The trailing-one depth `t(x) = v_2(x+1)`. -/
def depth (x : ℕ) : ℕ :=
  padicValNat 2 (x + 1)

/-- `S_B`: the odd positive integers `m` every odd point of whose
forward `T`-orbit has depth at most `B`. -/
def survivorSet (B : ℕ) : Set ℕ :=
  {m | Odd m ∧ ∀ n : ℕ, Odd (collatzT^[n] m) → depth (collatzT^[n] m) ≤ B}

/-- The binary word `w` of length `j` contains a run of `B + 1` ones:
the `B + 1` consecutive positions starting at some `i` all carry
`true`. -/
def HasRun (B j : ℕ) (w : Fin j → Bool) : Prop :=
  ∃ i : ℕ, i + (B + 1) ≤ j ∧
    ∀ k : Fin j, i ≤ k.val → k.val < i + (B + 1) → w k = true

/-- `F_B(j)`: the number of binary words of length `j` containing no
run of `B + 1` ones. -/
noncomputable def avoidCount (B j : ℕ) : ℕ :=
  Nat.card {w : Fin j → Bool // ¬ HasRun B j w}

/-- The binary digit sum `s_2(n)`. -/
def digitSum (n : ℕ) : ℕ :=
  (Nat.digits 2 n).sum

/-- The carry entering column `k` of the binary column addition
`a + b`: no carry enters column 0, and the carry out of column `k` is
the floor of half the column total (two digits and the incoming
carry). -/
def carryIn (a b : ℕ) : ℕ → ℕ
  | 0 => 0
  | k + 1 => (a / 2 ^ k % 2 + b / 2 ^ k % 2 + carryIn a b k) / 2

/-- The number of binary carries by column in `a + b`: the columns
`k ≤ a + b` whose outgoing carry is 1. -/
def carryCount (a b : ℕ) : ℕ :=
  ((Finset.range (a + b + 1)).filter (fun k => carryIn a b (k + 1) = 1)).card

/-- `x 0, x 1, …` are successive odd points of a positive `T`-orbit:
`x 0` is odd and each `x (i+1)` is the first odd point of the orbit
of `x i` after time 0. -/
def IsSuccessiveOddPoints (x : ℕ → ℕ) : Prop :=
  Odd (x 0) ∧
    ∀ i : ℕ, ∃ k : ℕ, 1 ≤ k ∧ Odd (collatzT^[k] (x i)) ∧
      (∀ j : ℕ, 1 ≤ j → j < k → Even (collatzT^[j] (x i))) ∧
      collatzT^[k] (x i) = x (i + 1)

/-- The Cesaro mean `n⁻¹ ∑_{i<n} (s_2(x_i) - c_i)`, with `c_i` the
number of carries in `2 x_i + (x_i + 1)`. -/
noncomputable def cesaroMean (x : ℕ → ℕ) (n : ℕ) : ℝ :=
  (n : ℝ)⁻¹ * ∑ i ∈ Finset.range n,
    ((digitSum (x i) : ℝ) - (carryCount (2 * x i) (x i + 1) : ℝ))

/-- `O(N)` for the prefix starting at `y`: the number of odd steps
among `y, T y, …, T^(N-1) y`. -/
def oddSteps (y N : ℕ) : ℕ :=
  ((Finset.range N).filter (fun t => Odd (collatzT^[t] y))).card

/-- (a) "For every integer j>=0, |S_B intersect [2^j,2^(j+1))|<=F_B(j)",
with the convention `F_B(0) = 1`. -/
def occupancy : Prop :=
  ∀ B : ℕ, 1 ≤ B →
    avoidCount B 0 = 1 ∧
    ∀ j : ℕ, (survivorSet B ∩ Set.Ico (2 ^ j) (2 ^ (j + 1))).ncard ≤ avoidCount B j

/-- (a) "Consequently sum_(m in S_B) 1/m <= sum_(j>=0) F_B(j)/2^j
= 2^(B+2)-2". -/
def reciprocalMass : Prop :=
  ∀ B : ℕ, 1 ≤ B →
    Summable (fun m : survivorSet B => (1 : ℝ) / ((m : ℕ) : ℝ)) ∧
    ∑' m : survivorSet B, (1 : ℝ) / ((m : ℕ) : ℝ) ≤
      ∑' j : ℕ, (avoidCount B j : ℝ) / 2 ^ j ∧
    HasSum (fun j : ℕ => (avoidCount B j : ℝ) / 2 ^ j) (2 ^ (B + 2) - 2)

/-- (b) "limsup_(n->infinity) n^(-1) sum_(i<n)(s_2(x_i)-c_i)
<= B-log_2(4/3) < B-83/200" along successive odd points of depth at
most `B`. -/
def cesaroBound : Prop :=
  ∀ B : ℕ, 1 ≤ B → ∀ x : ℕ → ℕ, IsSuccessiveOddPoints x → (∀ i, depth (x i) ≤ B) →
    limsup (fun n => (cesaroMean x n : EReal)) atTop ≤
      (((B : ℝ) - Real.logb 2 (4 / 3) : ℝ) : EReal) ∧
    (B : ℝ) - Real.logb 2 (4 / 3) < (B : ℝ) - 83 / 200

/-- (c) "If in addition the T-orbit diverges to infinity, then for
every tail base r>=0 and every real W, only finitely many N>=1 satisfy
3^(O_r(N))<=2^(N+W)". -/
def divergentTail : Prop :=
  ∀ B : ℕ, 1 ≤ B → ∀ x : ℕ → ℕ, IsSuccessiveOddPoints x → (∀ i, depth (x i) ≤ B) →
    Tendsto (fun n => collatzT^[n] (x 0)) atTop atTop →
    ∀ r : ℕ, ∀ W : ℝ,
      {N : ℕ | 1 ≤ N ∧
        (3 : ℝ) ^ oddSteps (collatzT^[r] (x 0)) N ≤ (2 : ℝ) ^ ((N : ℝ) + W)}.Finite

/-- The full claim: the occupancy and reciprocal-mass bounds for the
bounded-depth survivor set, the Cesaro carry bound, and eventual
supercriticality of every divergent bounded-depth tail. -/
def statement : Prop :=
  occupancy ∧ reciprocalMass ∧ cesaroBound ∧ divergentTail

end Collatz.L785
