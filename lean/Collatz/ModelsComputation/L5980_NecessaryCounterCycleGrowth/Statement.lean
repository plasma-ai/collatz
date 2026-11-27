/-
Collatz/ModelsComputation/L5980_NecessaryCounterCycleGrowth/Statement.lean
-- the statement of claim L5980 (necessary counter cycle growth).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth.
Statement field: Let p(1)>=0 be a finite vector, p(2n+b)=G_b(p(n)), where each
coordinate G_bi is max(0,op{p_j+w_bij:j in S_bi}) with finite real
weights, nonempty supports, and op either min or max. If
W(n)=floor(log_2 n)+p_0(n) is weak under every shortcut 3x+1 edge
above 1, then lim_N (G_1^N(p(1)))_0/N exists and is at least
log_2(3)-1. There are a set S containing coordinate 0 and potentials
v_i such that every enabled edge from a min row in S stays in S
and obeys w_1ij+v_j>=v_i+1/2, while each max row in S has at least
one such edge. Also G_0(p(1)) fails to dominate p(1)
coordinatewise, so the all-zero initial vector is impossible.

Rendering notes:

* "A finite vector" is a vector of any finite dimension `d : ℕ` with
  `1 ≤ d` (the readout coordinate `0` must exist); vectors are
  `Fin d → ℝ`, the initial vector `p(1)` is `p1` with every coordinate
  `≥ 0`, and the finite real weights are `w : Fin 2 → Fin d → Fin d → ℝ`,
  `w b i j` being `w_bij` (only its entries with `j ∈ S_bi` are read).
* A binary digit `b` is `Fin 2`. The supports are
  `S : Fin 2 → Fin d → Finset (Fin d)` with every `S b i` nonempty (a
  hypothesis of the statement), and the choice of min or max for row
  `(b,i)` is `op b i : RowOp`. `rowValue` takes the minimum (`⨅`) or the
  maximum (`⨆`) over the subtype of `S_bi`; over a finite nonempty index
  type these are the ordinary minimum and maximum.
* `G_b` is `stepG op S w b`. The counter `p(n)` is `counter op S w p1 n`:
  `p1` at `n = 1`, and `G_(n mod 2)(p(n / 2))` at `n ≥ 2`, which is
  `p(2n+b) = G_b(p(n))` for `n ≥ 1` (the value at `n = 0` is never
  used).
* `floor(log_2 n)` is `Nat.log 2 n`, the floor of the base-2 logarithm
  for `n ≥ 1`, and `p_0(n)` is coordinate `0` of `p(n)`; `W(n)` is
  `valueW`.
* The shortcut 3x+1 map is `collatzT` (`n/2` for even `n`, `(3n+1)/2`
  for odd `n`). "Weak" on the edge `n -> C(n)` is `W(C(n)) ≤ W(n)`. An
  edge "above 1" is read as one whose two ends are both above 1:
  `1 < n` and `1 < C(n)`, which excludes the edges `1 -> 2` and `2 -> 1`
  of the trivial tail. This is the weakest of the readings (it assumes
  weakness on the fewest edges), so the statement implies the reading
  `1 < n` alone.
* `G_1^N(p(1))` is the `N`-fold iterate `(stepG op S w 1)^[N] p1`. "The
  limit exists and is at least log_2(3)-1" is: some real `L` is the limit
  of `(G_1^N(p(1)))_0 / N` as `N → ∞` (the value at `N = 0` does not
  affect the limit) and `Real.logb 2 3 - 1 ≤ L`.
* The card's region "S" is the set `A : Set (Fin d)` (the letter `S`
  names the supports here), and the potentials are `v : Fin d → ℝ`. An
  enabled edge from row `i` is a `j ∈ S_1i`; rows are those of the digit
  `1` map. "Every enabled edge from a min row in S stays in S and obeys
  w_1ij+v_j>=v_i+1/2" is: for `i ∈ A` with `op 1 i = min`, every
  `j ∈ S_1i` has `j ∈ A` and `v_i + 1/2 ≤ w_1ij + v_j`. "Each max row in
  S has at least one such edge" is: for `i ∈ A` with `op 1 i = max`, some
  `j ∈ S_1i` has `j ∈ A` and `v_i + 1/2 ≤ w_1ij + v_j`.
* "G_0(p(1)) fails to dominate p(1) coordinatewise" is
  `¬ ∀ i, p1 i ≤ G_0(p1) i`, and "the all-zero initial vector is
  impossible" is `p1 ≠ 0`; both are stated as conclusions.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5980

/-- The choice of row operation for one coordinate and digit: the
minimum or the maximum of the row's arguments. -/
inductive RowOp
  | min
  | max

/-- `op {v_j : j ∈ s}`: the minimum or the maximum of the entries of `v`
over the support `s`. -/
noncomputable def rowValue {d : ℕ} (o : RowOp) (s : Finset (Fin d)) (v : Fin d → ℝ) : ℝ :=
  match o with
  | .min => ⨅ j : s, v j
  | .max => ⨆ j : s, v j

/-- `G_b(p)_i = max(0, op_bi {p_j + w_bij : j ∈ S_bi})`. -/
noncomputable def stepG {d : ℕ} (op : Fin 2 → Fin d → RowOp)
    (S : Fin 2 → Fin d → Finset (Fin d)) (w : Fin 2 → Fin d → Fin d → ℝ) (b : Fin 2)
    (x : Fin d → ℝ) : Fin d → ℝ :=
  fun i => max 0 (rowValue (op b i) (S b i) fun j => x j + w b i j)

/-- The counter `p(n)`: `p(1) = p1` and `p(2n+b) = G_b(p(n))` for
`n ≥ 1`, computed from `n ≥ 2` as `G_(n mod 2)(p(n / 2))`. -/
noncomputable def counter {d : ℕ} (op : Fin 2 → Fin d → RowOp)
    (S : Fin 2 → Fin d → Finset (Fin d)) (w : Fin 2 → Fin d → Fin d → ℝ)
    (p1 : Fin d → ℝ) (n : ℕ) : Fin d → ℝ :=
  if h : n ≤ 1 then p1
  else stepG op S w ⟨n % 2, Nat.mod_lt n (by norm_num)⟩ (counter op S w p1 (n / 2))
termination_by n
decreasing_by exact Nat.div_lt_self (by omega) (by norm_num)

/-- `W(n) = floor(log_2 n) + p_0(n)`. -/
noncomputable def valueW {d : ℕ} (hd : 1 ≤ d) (op : Fin 2 → Fin d → RowOp)
    (S : Fin 2 → Fin d → Finset (Fin d)) (w : Fin 2 → Fin d → Fin d → ℝ)
    (p1 : Fin d → ℝ) (n : ℕ) : ℝ :=
  (Nat.log 2 n : ℝ) + counter op S w p1 n ⟨0, hd⟩

/-- The full claim: for every dimension `d ≥ 1`, nonnegative initial
vector, row pattern, nonempty supports and real weights, if `W` is weak
on every shortcut edge `n -> C(n)` with both ends above 1, then the
one-digit readout rate exists and is at least `log_2 3 - 1`, the digit-1
rows carry a positive cycle region with potentials, `G_0(p(1))` does not
dominate `p(1)`, and `p(1) ≠ 0`. -/
def statement : Prop :=
  ∀ (d : ℕ) (hd : 1 ≤ d) (p1 : Fin d → ℝ), (∀ i, 0 ≤ p1 i) →
    ∀ (op : Fin 2 → Fin d → RowOp) (S : Fin 2 → Fin d → Finset (Fin d))
      (w : Fin 2 → Fin d → Fin d → ℝ), (∀ b i, (S b i).Nonempty) →
      (∀ n : ℕ, 1 < n → 1 < collatzT n →
        valueW hd op S w p1 (collatzT n) ≤ valueW hd op S w p1 n) →
      (∃ L : ℝ,
          Filter.Tendsto (fun N : ℕ => (stepG op S w 1)^[N] p1 ⟨0, hd⟩ / N)
            Filter.atTop (nhds L) ∧
          Real.logb 2 3 - 1 ≤ L) ∧
      (∃ (A : Set (Fin d)) (v : Fin d → ℝ), ⟨0, hd⟩ ∈ A ∧
          (∀ i ∈ A, op 1 i = .min →
            ∀ j ∈ S 1 i, j ∈ A ∧ v i + 1 / 2 ≤ w 1 i j + v j) ∧
          (∀ i ∈ A, op 1 i = .max →
            ∃ j ∈ S 1 i, j ∈ A ∧ v i + 1 / 2 ≤ w 1 i j + v j)) ∧
      ¬ (∀ i, p1 i ≤ stepG op S w 0 p1 i) ∧
      p1 ≠ 0

end Collatz.L5980
