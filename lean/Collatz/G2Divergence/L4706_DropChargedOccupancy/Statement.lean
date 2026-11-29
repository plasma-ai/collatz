/-
Collatz/G2Divergence/L4706_DropChargedOccupancy/Statement.lean -- the
statement of claim L4706 (drop-charged occupancy of a distinct ternary
orbit).

Wiki claim: wiki/theory/g2_divergence/L4706_drop_charged_occupancy.
Statement field: Let x_t, t>=0, be a pairwise distinct positive integer
orbit of the shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x. For
every integer m>=98, the number N_m of its visits to [2^m,2^(m+1))
satisfies N_m<=(m+3)*2^(49*m/50). Consequently there is an absolute
constant C such that #{t:x_t<Y}<=C*Y^(49/50)*(1+log Y) for Y>=2, and
sum_t 1/x_t is finite. If P_L=3^(o_L)/2^L and x_L=P_L*(n+S_L), then S_L
has a finite limit and P_L tends to infinity.

Rendering notes:

* The orbit is a function `x : ℕ → ℕ` with `x t > 0`, `x (t+1) =
  collatzT (x t)` (the shortcut map of Core, the card's `T`) and `x`
  injective ("pairwise distinct"); this is `IsOrbit`.
* `N_m` is the `ncard` of the visit-time set `{t | 2^m ≤ x t < 2^(m+1)}`;
  since `ncard` of an infinite set is `0`, the finiteness of that set is
  stated alongside the bound. The bound `(m+3) * 2^(49*m/50)` is a real
  inequality with the real power `2^(49 m / 50)`.
* "An absolute constant `C`" is read as `∃ C, ∀ orbit`: `C` does not
  depend on the orbit. `Y ≥ 2` ranges over reals; `log` is the natural
  logarithm, `Y^(49/50)` the real power, and the finiteness of the set
  `{t | x t < Y}` is stated alongside the bound.
* "`sum_t 1/x_t` is finite" is `Summable` of the positive terms
  `1/x_t` over `t : ℕ`.
* `o_L` is `oddCount x L`, the number of odd values among `x_0, …,
  x_{L-1}`; `P_L` is `P x L = 3^(o_L)/2^L`. The card's `n` is the
  starting value `x_0` (the orbit's first state), and `S_L` is the
  quantity defined by `x_L = P_L * (n + S_L)`, namely
  `S x L = x_L / P_L - x_0`. "Has a finite limit" is convergence to a
  real number; "tends to infinity" is `Tendsto … atTop atTop`.
-/
import Collatz.Core
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Real

namespace Collatz.L4706

/-- A pairwise distinct positive integer orbit of the shortcut map `T`
(`collatzT`). -/
def IsOrbit (x : ℕ → ℕ) : Prop :=
  (∀ t, 0 < x t) ∧ (∀ t, x (t + 1) = collatzT (x t)) ∧ Function.Injective x

/-- The visit times of the dyadic shell `[2^m, 2^(m+1))`, counted by
`N_m`. -/
def shellVisits (x : ℕ → ℕ) (m : ℕ) : Set ℕ :=
  {t | 2 ^ m ≤ x t ∧ x t < 2 ^ (m + 1)}

/-- The times `t` with `x_t < Y`. -/
def belowVisits (x : ℕ → ℕ) (Y : ℝ) : Set ℕ :=
  {t | (x t : ℝ) < Y}

/-- `o_L`: the number of odd values among `x_0, …, x_{L-1}`. -/
def oddCount (x : ℕ → ℕ) (L : ℕ) : ℕ :=
  ((Finset.range L).filter fun i => Odd (x i)).card

/-- `P_L = 3^(o_L) / 2^L`. -/
noncomputable def P (x : ℕ → ℕ) (L : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount x L / 2 ^ L

/-- `S_L`, defined by `x_L = P_L * (n + S_L)` with `n = x_0`. -/
noncomputable def S (x : ℕ → ℕ) (L : ℕ) : ℝ :=
  (x L : ℝ) / P x L - x 0

/-- The occupancy bound: for every `m ≥ 98` the shell `[2^m, 2^(m+1))` has
finitely many visits and `N_m ≤ (m+3) * 2^(49 m/50)`. -/
def occupancy (x : ℕ → ℕ) : Prop :=
  ∀ m : ℕ, 98 ≤ m → (shellVisits x m).Finite ∧
    ((shellVisits x m).ncard : ℝ) ≤ (m + 3) * (2 : ℝ) ^ ((49 * (m : ℝ)) / 50)

/-- The counting bound with constant `C`:
`#{t : x_t < Y} ≤ C * Y^(49/50) * (1 + log Y)` for every real `Y ≥ 2`. -/
def countingBound (C : ℝ) (x : ℕ → ℕ) : Prop :=
  ∀ Y : ℝ, 2 ≤ Y → (belowVisits x Y).Finite ∧
    ((belowVisits x Y).ncard : ℝ) ≤ C * Y ^ ((49 : ℝ) / 50) * (1 + Real.log Y)

/-- `sum_t 1/x_t` is finite. -/
def reciprocalSummable (x : ℕ → ℕ) : Prop :=
  Summable fun t : ℕ => 1 / (x t : ℝ)

/-- `S_L` has a finite limit and `P_L` tends to infinity. -/
def forcingConvergence (x : ℕ → ℕ) : Prop :=
  (∃ s : ℝ, Filter.Tendsto (S x) Filter.atTop (nhds s)) ∧
    Filter.Tendsto (P x) Filter.atTop Filter.atTop

/-- The full claim: the occupancy bound for every distinct positive
orbit, an absolute counting constant `C` for all of them, the finiteness
of `sum_t 1/x_t`, and the convergence of `S_L` with `P_L → ∞`. -/
def statement : Prop :=
  (∀ x : ℕ → ℕ, IsOrbit x → occupancy x) ∧
    (∃ C : ℝ, ∀ x : ℕ → ℕ, IsOrbit x → countingBound C x) ∧
    (∀ x : ℕ → ℕ, IsOrbit x → reciprocalSummable x ∧ forcingConvergence x)

end Collatz.L4706
