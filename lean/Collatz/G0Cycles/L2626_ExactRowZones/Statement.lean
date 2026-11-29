/-
Collatz/G0Cycles/L2626_ExactRowZones/Statement.lean -- the statement of
claim L2626 (exact row zones).

Wiki claim: wiki/theory/g0_cycles/L2626_exact_row_zones.
Statement field: In the setting of L2623, put H=K/[3(1-rho)], B=ceil(log2 H)+2,
t=B-1, and M_i=2^(F_i+1)*3^t, where F_i sums the next t exponents.
Call a nonclosing row size-forced when 3*u_i*(H-1)<=M_i
and call the closing row size-forced. Every size-forced row is literal
in every ordered assignment at depths (t,t). This includes every
nonclosing row with u_i<=4*H^(log2 3). If all rows are size-forced,
feasibility is equivalent to integrality of the rational cycle,
and the only feasible assignment is that cycle. Otherwise, at the
first unforced row a, every feasible assignment supplies an ordinary
positive odd start p_0<H whose literal trajectory follows the word
through a+t rows and has u_a>4*H^(log2 3)>4*p_0^(log2 3).
The maximal forced closing suffix similarly extends by t prescribed
literal inverse rows.

Rendering notes:

* "The setting of L2623" is the hypotheses of the second conjunct of
  the L2623 statement: a word `e` with period `K` (`IsWord`),
  `Primitive`, a literal `UnitCycle` `y` with `K` distinct values
  `y_i > 1`, and the record phase `RecordPhase e K 0`. The rendering
  imports L2623's definitions (`u`, `H`, `modulus`, `Admissible`,
  `rowDefect`, `InClass`, ...) and its reading of them.
* `B = ceil(log2 H) + 2` is `depthB`: `⌈Real.logb 2 H⌉` converted by
  `Int.toNat` (the ceiling is positive since `H > 1`, so this is the
  ceiling itself), plus two. `t = B - 1` is `depthT`.
  `M_i = 2^(F_i + 1) 3^t` with `F_i` the sum of the next `t` exponents is
  `modulus e t t i` of L2623 (`outSum e i t` is `F_i`).
* A row `i < K` is size-forced (`SizeForced`) when it is the closing row
  `i + 1 = K` (always forced), or nonclosing and
  `3 u_i (H - 1) ≤ M_i`.
* An "ordered assignment at depths (t,t)" (`Feasible`) is an L2623
  `Admissible` assignment with common depths `f = h = t`. A row `i` is
  "literal" in `q` when its row defect `2^{e_i} q_{i+1} - 3 q_i - 1`
  (`rowDefect`, with `q_K = q_0`) is zero.
* The real power `H^(log2 3)` is `(H : ℝ) ^ Real.logb 2 3`.
* "Feasibility is equivalent to integrality of the rational cycle" is
  the equivalence between the existence of a feasible `q` and the
  statement that every value `y_i`, `i < K`, is an integer;
  "the only feasible assignment is that cycle" is that every feasible `q`
  has `q_i = y_i` for `i < K`.
* The first unforced row is `a` with `a + 1 < K` (the closing row is
  always forced), `a` unforced and every `i < a` forced. "Ordinary
  positive odd start `p_0`" is `q 0` (phase 0, the transported start
  `u_0 = 1`, `beta_0 = 0`): positive, odd and below `H`. "Literal
  trajectory follows the word through `a + t` rows" is `FwdTraj`: an
  integer sequence `x` from `x_0 = q_0` with every term odd (so each
  step has exactly the prescribed exponent) and
  `2^{e_j} x_{j+1} = 3 x_j + 1` for `j < a + t`, with the word read
  cyclically (`e` has period `K`, so the window may wrap).
* The forced closing suffix is a phase `c < K` with every row in
  `[c, K)` forced; the maximality of the suffix is not imposed (the claim
  holds for every forced closing suffix, in particular the maximal one).
  "`t` prescribed literal inverse rows" beyond the `K - c` literal
  inverse rows is `BwdTraj` of length `K - c + t`: an integer sequence
  `b` from `b_0 = q_0` with every term odd and positive and
  `3 b_{m+1} + 1 = 2^{e_{K-1-m}} b_m`, i.e. the inverse rows
  `b_{m+1} = (2^{e_{K-1-m}} b_m - 1) / 3`, read cyclically.
-/
import Collatz.G0Cycles.L2623_OrderedTransportCapacity.Statement
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Base

namespace Collatz.L2626

open Collatz.L2623

/-- `B = ceil(log2 H) + 2`. -/
noncomputable def depthB (e : ℤ → ℕ) (K : ℕ) : ℕ :=
  (⌈Real.logb 2 (H e K : ℝ)⌉).toNat + 2

/-- `t = B - 1`. -/
noncomputable def depthT (e : ℤ → ℕ) (K : ℕ) : ℕ :=
  depthB e K - 1

/-- Row `i` is size-forced: the closing row, or `3 u_i (H - 1) ≤ M_i`. -/
def SizeForced (e : ℤ → ℕ) (K : ℕ) (i : ℕ) : Prop :=
  i + 1 < K →
    3 * u e i * (H e K - 1) ≤ (modulus e (depthT e K) (depthT e K) i : ℚ)

/-- An ordered assignment at depths `(t, t)`. -/
def Feasible (K : ℕ) (e : ℤ → ℕ) (y : ℤ → ℚ) (q : ℕ → ℤ) : Prop :=
  Admissible K e y (fun _ => depthT e K) (fun _ => depthT e K) q

/-- The first `n` rows of the word, read cyclically, are literal steps of
the integer `x 0`, all values odd. -/
def FwdTraj (e : ℤ → ℕ) (n : ℕ) (x : ℕ → ℤ) : Prop :=
  (∀ j ≤ n, Odd (x j)) ∧ ∀ j < n, 2 ^ e (j : ℤ) * x (j + 1) = 3 * x j + 1

/-- `n` inverse rows `b_{m+1} = (2^{e_{K-1-m}} b_m - 1) / 3`, all values odd
and positive. -/
def BwdTraj (e : ℤ → ℕ) (K n : ℕ) (b : ℕ → ℤ) : Prop :=
  (∀ m ≤ n, Odd (b m) ∧ 0 < b m) ∧
    ∀ m < n, 3 * b (m + 1) + 1 = 2 ^ e ((K : ℤ) - 1 - m) * b m

/-- The consequences of the statement for a word, unit cycle and record
phase 0. -/
def consequences (K : ℕ) (e : ℤ → ℕ) (y : ℤ → ℚ) : Prop :=
  -- every size-forced row is literal in every ordered assignment
  (∀ q : ℕ → ℤ, Feasible K e y q → ∀ i < K, SizeForced e K i →
    rowDefect e K q i = 0) ∧
  -- every nonclosing row with `u_i ≤ 4 H^(log2 3)` is size-forced
  (∀ i < K, (u e i : ℝ) ≤ 4 * (H e K : ℝ) ^ Real.logb 2 3 → SizeForced e K i) ∧
  -- all rows size-forced: feasibility is integrality and the cycle is the
  -- only feasible assignment
  ((∀ i < K, SizeForced e K i) →
    ((∃ q : ℕ → ℤ, Feasible K e y q) ↔ ∀ i < K, ∃ n : ℤ, y i = n) ∧
      ∀ q : ℕ → ℤ, Feasible K e y q → ∀ i < K, (q i : ℚ) = y i) ∧
  -- the first unforced row `a`
  (∀ a : ℕ, a + 1 < K → ¬ SizeForced e K a → (∀ i < a, SizeForced e K i) →
    ∀ q : ℕ → ℤ, Feasible K e y q →
      (0 < q 0 ∧ Odd (q 0) ∧ (q 0 : ℚ) < H e K) ∧
      (∃ x : ℕ → ℤ, x 0 = q 0 ∧ FwdTraj e (a + depthT e K) x) ∧
      (4 * (H e K : ℝ) ^ Real.logb 2 3 < (u e a : ℝ) ∧
        4 * ((q 0 : ℤ) : ℝ) ^ Real.logb 2 3 < 4 * (H e K : ℝ) ^ Real.logb 2 3)) ∧
  -- a forced closing suffix extends by `t` literal inverse rows
  (∀ c : ℕ, c < K → (∀ i, c ≤ i → i < K → SizeForced e K i) →
    ∀ q : ℕ → ℤ, Feasible K e y q →
      ∃ b : ℕ → ℤ, b 0 = q 0 ∧ BwdTraj e K (K - c + depthT e K) b)

/-- The full claim: in the setting of L2623, the consequences hold. -/
def statement : Prop :=
  ∀ (K : ℕ) (e : ℤ → ℕ) (y : ℤ → ℚ), IsWord e K → Primitive e K →
    UnitCycle e K y → (∀ i < K, 1 < y i) →
    (∀ i < K, ∀ j < K, y i = y j → i = j) → RecordPhase e K 0 →
    consequences K e y

end Collatz.L2626
