/-
Collatz/G2Divergence/L4512_NegativePoleStripTransport/Statement.lean --
the statement of claim L4512 (negative pole strips transfer divergence and H2).

Wiki claim: wiki/theory/g2_divergence/L4512_negative_pole_strip_transport.
Statement field: Let x_t and y_s be literal positive integer shortcut 3x+1 orbits,
with x_t divergent. Let increasing cofinal anchor times t_j,s_j
satisfy 1<=s_(j+1)-s_j<=L, and let
y_(s_j)=a_j*x_(t_j)+b_j, a_j>0. Put delta_j=b_j+1-a_j,
and suppose -M<=delta_j<=-epsilon<0 for fixed M>=epsilon>0.
Write P_x(t),P_y(s) for cumulative branch multipliers from time zero
and C_j=a_j*P_x(t_j)/P_y(s_j). Assume log^+(C_j)=o(s_j).
For each edge, propagate its affine rule by the exact input and output
branch compositions, before a possible one-point terminal reset, and
let delta*_(j+1) be that forced rule's pole gap. Put
g_j=delta_(j+1)-delta*_(j+1). Suppose the sum of max(g_j,0) over
every consecutive block of complete edges lying in one output odd
run is at most G, for a fixed finite G>=0. If sup_t x_t/P_x(t)<infinity,
then y_s is divergent and eventually has odd runs of length at most
2L+ceil((log(M/epsilon)+G/epsilon)/log(3/2)), hence is H2.
The finite-completion hypothesis follows for ordinary divergent
inputs from L683. Without that premise it can instead be replaced by
log(t_j+1)=o(s_j). In particular, an exactly transported rule without
resets has C_j constant and g_j=0, so the negative strip and bounded
output edge lengths suffice under L683, with no comparison of clocks
and no sign restriction on b_j.

Rendering notes:

* The orbits are `x_t = collatzT^[t] x0` and `y_s = collatzT^[s] y0`
  for naturals `x0, y0 ≥ 1` (the shortcut map of `Collatz.Core`).
  "Divergent" is `TOrbitDiverges` (tends to infinity), the notion of
  claim L683. The anchors `t, s : ℕ → ℕ` are strictly increasing
  (hence cofinal); the edge condition `1 ≤ s_(j+1) - s_j ≤ L` is the
  upper bound `s (j+1) - s j ≤ L` with `L : ℕ`, the lower bound
  being strict monotonicity. The slopes `a_j` and offsets `b_j` are
  real (`a_j > 0`, `y_(s_j) = a_j x_(t_j) + b_j` in ℝ), `M, ε` are
  real with `0 < ε ≤ M`, and `δ_j = b_j + 1 - a_j` is bounded as
  `-M ≤ δ_j ≤ -ε` for every `j`.
* `A_x(t)` counts the odd steps before time `t` (`oddCount`), and
  the cumulative branch multiplier is `P_x(t) = 3^A_x(t) / 2^t`
  (`cumMult x0 t`, `cumMult y0 s`). `C_j = a_j P_x(t_j) / P_y(s_j)`.
  `log^+ (C_j) = o(s_j)` is `max (log C_j) 0 = o(s_j)` as `j → ∞`
  (`ClockDrift`).
* An edge `j` is the pair of anchor intervals `[t_j, t_(j+1))` and
  `[s_j, s_(j+1))`. The exact branch composition of the steps of an
  orbit from time `k` for `n` steps is the affine map `v ↦ m v + e`
  recorded as the pair `(m, e)` by `branchAff` (each step `v ↦ v/2`
  or `v ↦ (3v+1)/2` composed on the left, by the actual parity of
  the orbit point). With `(p, e)` the input composition over
  `[t_j, t_(j+1))` and `(q, f)` the output composition over
  `[s_j, s_(j+1))`, the forced rule is `y_(s_(j+1)) = q (a_j x_(t_j)
  + b_j) + f` with `x_(t_j) = (x_(t_(j+1)) - e) / p`, i.e. slope
  `forcedA = q a_j / p` and offset `forcedB = q b_j + f - q a_j e / p`;
  its pole gap is `delta*_(j+1) = forcedB + 1 - forcedA`
  (`forcedGap`). The actual rule at `j+1` may differ from the forced
  one only by a reset, which the statement leaves arbitrary subject
  to `y_(s_(j+1)) = a_(j+1) x_(t_(j+1)) + b_(j+1)`;
  `resetGap` is `g_j = delta_(j+1) - delta*_(j+1)`.
* "Complete edges lying in one output odd run" are the consecutive
  edges `j, …, k` with every output value `y_i`, `s_j ≤ i < s_(k+1)`,
  odd; the budget `ResetBudget` bounds `∑_(i=j..k) max(g_i, 0) ≤ G`
  for every such block (all `j ≤ k`), with `G : ℝ`, `0 ≤ G`.
* "Eventually has odd runs of length at most B" (`OddRunsBounded`) is:
  some `S` such that every window `y_r, …, y_(r+m-1)`, `r ≥ S`, of
  consecutive odd values has `m ≤ B`, with `B = 2L +
  ⌈(log(M/ε) + G/ε) / log(3/2)⌉₊`.
* "H2" (`H2`) is the notion of the G2 research pages: divergence
  together with a cofinal set of pd times of bounded depth, in the
  pd/depth vocabulary of claim L1012 (`IsPd`, `depthSeq`).
* "Finite completion" (`Completion`) is `sup_t x_t / P_x(t) < ∞`,
  `BddAbove` of the range. "log(t_j+1) = o(s_j)" is `LogClock`.
* The statement is the conjunction of its four assertions: the
  transport theorem under finite completion; the same under the
  logarithmic clock in place of finite completion; that finite
  completion holds for every divergent positive orbit (the L683
  consequence); and the no-reset special case, where "exactly
  transported rule without resets" is `NoReset` (`a_(j+1)` and
  `b_(j+1)` equal the forced slope and offset for every `j`), under
  which `C_j` constant and `g_j = 0` yield the conclusion with budget
  `G = 0`, with neither `ClockDrift`, `ResetBudget` nor `Completion`
  assumed.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.OddPointExtraction
import Collatz.G2Divergence.L1012_ShallowPdGapDepthEquivalence.Statement

namespace Collatz.L4512

/-- `A_x(t)`: the number of odd steps of the orbit of `n` before time `t`. -/
def oddCount (n t : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] n % 2 = 1).card

/-- The cumulative branch multiplier `P(t) = 3^A(t) / 2^t` of the orbit of `n`. -/
noncomputable def cumMult (n t : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount n t / 2 ^ t

/-- One branch step composed on the left of the affine map `(m, e)`:
`v ↦ v/2` at an even point `u`, `v ↦ (3v+1)/2` at an odd one. -/
noncomputable def stepAff (u : ℕ) (p : ℝ × ℝ) : ℝ × ℝ :=
  if u % 2 = 0 then (p.1 / 2, p.2 / 2) else (3 * p.1 / 2, (3 * p.2 + 1) / 2)

/-- The exact branch composition, as an affine map `(m, e)`, of the `n`
steps of the orbit of `n0` from time `k`. -/
noncomputable def branchAff (n0 k : ℕ) : ℕ → ℝ × ℝ
  | 0 => (1, 0)
  | m + 1 => stepAff (collatzT^[k + m] n0) (branchAff n0 k m)

/-- The forced slope of edge `j`: `q a_j / p`. -/
noncomputable def forcedA (x0 y0 : ℕ) (t s : ℕ → ℕ) (a : ℕ → ℝ) (j : ℕ) : ℝ :=
  (branchAff y0 (s j) (s (j + 1) - s j)).1 * a j /
    (branchAff x0 (t j) (t (j + 1) - t j)).1

/-- The forced offset of edge `j`: `q b_j + f - q a_j e / p`. -/
noncomputable def forcedB (x0 y0 : ℕ) (t s : ℕ → ℕ) (a b : ℕ → ℝ) (j : ℕ) : ℝ :=
  (branchAff y0 (s j) (s (j + 1) - s j)).1 * b j +
    (branchAff y0 (s j) (s (j + 1) - s j)).2 -
    (branchAff y0 (s j) (s (j + 1) - s j)).1 * a j *
      (branchAff x0 (t j) (t (j + 1) - t j)).2 /
      (branchAff x0 (t j) (t (j + 1) - t j)).1

/-- The pole gap `delta*_(j+1)` of the forced rule of edge `j`. -/
noncomputable def forcedGap (x0 y0 : ℕ) (t s : ℕ → ℕ) (a b : ℕ → ℝ) (j : ℕ) : ℝ :=
  forcedB x0 y0 t s a b j + 1 - forcedA x0 y0 t s a j

/-- `g_j = delta_(j+1) - delta*_(j+1)`. -/
noncomputable def resetGap (x0 y0 : ℕ) (t s : ℕ → ℕ) (a b : ℕ → ℝ) (j : ℕ) : ℝ :=
  (b (j + 1) + 1 - a (j + 1)) - forcedGap x0 y0 t s a b j

/-- The common setup: two positive shortcut orbits with `x` divergent,
strictly increasing anchors with output gaps at most `L`, positive
slopes with `y_(s_j) = a_j x_(t_j) + b_j`, and the pole gaps
`delta_j = b_j + 1 - a_j` in `[-M, -ε]` with `0 < ε ≤ M`. -/
def Setup (x0 y0 : ℕ) (t s : ℕ → ℕ) (a b : ℕ → ℝ) (L : ℕ) (M ε : ℝ) : Prop :=
  1 ≤ x0 ∧ 1 ≤ y0 ∧ TOrbitDiverges x0 ∧ StrictMono t ∧ StrictMono s ∧
    (∀ j, s (j + 1) - s j ≤ L) ∧
    (∀ j, 0 < a j ∧
      ((collatzT^[s j] y0 : ℕ) : ℝ) = a j * ((collatzT^[t j] x0 : ℕ) : ℝ) + b j) ∧
    0 < ε ∧ ε ≤ M ∧ ∀ j, -M ≤ b j + 1 - a j ∧ b j + 1 - a j ≤ -ε

/-- `log^+ (C_j) = o(s_j)` for `C_j = a_j P_x(t_j) / P_y(s_j)`. -/
def ClockDrift (x0 y0 : ℕ) (t s : ℕ → ℕ) (a : ℕ → ℝ) : Prop :=
  (fun j => max (Real.log (a j * cumMult x0 (t j) / cumMult y0 (s j))) 0)
    =o[Filter.atTop] fun j => (s j : ℝ)

/-- Finite completion: `sup_t x_t / P_x(t) < ∞`. -/
def Completion (x0 : ℕ) : Prop :=
  BddAbove (Set.range fun t => ((collatzT^[t] x0 : ℕ) : ℝ) / cumMult x0 t)

/-- The logarithmic clock `log(t_j + 1) = o(s_j)`. -/
def LogClock (t s : ℕ → ℕ) : Prop :=
  (fun j => Real.log ((t j : ℝ) + 1)) =o[Filter.atTop] fun j => (s j : ℝ)

/-- The reset budget: over every block of consecutive complete edges
`j, …, k` lying in one output odd run (all `y_i`, `s_j ≤ i < s_(k+1)`,
odd), `∑ max(g_i, 0) ≤ G`. -/
def ResetBudget (x0 y0 : ℕ) (t s : ℕ → ℕ) (a b : ℕ → ℝ) (G : ℝ) : Prop :=
  ∀ j k, j ≤ k →
    (∀ i, s j ≤ i → i < s (k + 1) → collatzT^[i] y0 % 2 = 1) →
      ∑ i ∈ Finset.Icc j k, max (resetGap x0 y0 t s a b i) 0 ≤ G

/-- Exact transport without resets: the actual rule at `j + 1` is the
forced rule of edge `j`. -/
def NoReset (x0 y0 : ℕ) (t s : ℕ → ℕ) (a b : ℕ → ℝ) : Prop :=
  ∀ j, a (j + 1) = forcedA x0 y0 t s a j ∧ b (j + 1) = forcedB x0 y0 t s a b j

/-- Eventually every window of consecutive odd values of the orbit of
`y0` has length at most `B`. -/
def OddRunsBounded (y0 B : ℕ) : Prop :=
  ∃ S : ℕ, ∀ r m : ℕ, S ≤ r → (∀ i, i < m → collatzT^[r + i] y0 % 2 = 1) → m ≤ B

/-- H2: divergence together with cofinally many pd times of bounded depth. -/
def H2 (n : ℕ) : Prop :=
  TOrbitDiverges n ∧
    ∃ V : ℕ, ∀ N : ℕ, ∃ u : ℕ, N ≤ u ∧ L1012.IsPd (L1012.depthSeq n) u ∧
      L1012.depthSeq n u ≤ V

/-- The conclusion: `y` is divergent, eventually has odd runs of length at
most `2L + ⌈(log(M/ε) + G/ε)/log(3/2)⌉`, and is H2. -/
def Transfers (y0 L : ℕ) (M ε G : ℝ) : Prop :=
  TOrbitDiverges y0 ∧
    OddRunsBounded y0 (2 * L + ⌈(Real.log (M / ε) + G / ε) / Real.log (3 / 2)⌉₊) ∧
    H2 y0

/-- **L4512.** The transport theorem under finite completion, its
logarithmic-clock variant, the L683 consequence (finite completion for
divergent inputs), and the no-reset special case. -/
def statement : Prop :=
  (∀ (x0 y0 : ℕ) (t s : ℕ → ℕ) (a b : ℕ → ℝ) (L : ℕ) (M ε G : ℝ),
    Setup x0 y0 t s a b L M ε → 0 ≤ G → ClockDrift x0 y0 t s a →
      ResetBudget x0 y0 t s a b G → Completion x0 → Transfers y0 L M ε G) ∧
  (∀ (x0 y0 : ℕ) (t s : ℕ → ℕ) (a b : ℕ → ℝ) (L : ℕ) (M ε G : ℝ),
    Setup x0 y0 t s a b L M ε → 0 ≤ G → ClockDrift x0 y0 t s a →
      ResetBudget x0 y0 t s a b G → LogClock t s → Transfers y0 L M ε G) ∧
  (∀ x0 : ℕ, 1 ≤ x0 → TOrbitDiverges x0 → Completion x0) ∧
  (∀ (x0 y0 : ℕ) (t s : ℕ → ℕ) (a b : ℕ → ℝ) (L : ℕ) (M ε : ℝ),
    Setup x0 y0 t s a b L M ε → NoReset x0 y0 t s a b → Transfers y0 L M ε 0)

end Collatz.L4512
