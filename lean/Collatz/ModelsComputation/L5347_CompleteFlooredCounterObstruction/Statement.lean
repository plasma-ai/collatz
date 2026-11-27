/-
Collatz/ModelsComputation/L5347_CompleteFlooredCounterObstruction/Statement.lean
-- the statement of claim L5347 (complete floored counter obstruction).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction.
Statement field: Fix a finite dimension d>=1, a nonnegative initial vector p(1),
and, for each binary digit b and coordinate i, a choice of min or max
over all d arguments p_j+w_bij with finite real weights. Put
G_b(p)_i=max(0,op_bi{p_j+w_bij:0<=j<d}),
p(2n+b)=G_b(p(n)), and W(n)=floor(log_2 n)+p_0(n).
Then some ordinary integer n>=2 satisfies W(n)<W(C(n)), where
C is the shortcut 3x+1 map. This excludes every dimension and row
pattern of this complete constant-free format, not sparse formats.

Rendering notes:

* The dimension is `d : ℕ` with `1 ≤ d`; vectors are `Fin d → ℝ`, the
  initial vector `p(1)` is `p1` with every coordinate `≥ 0`, and the
  finite real weights are `w : Fin 2 → Fin d → Fin d → ℝ`, `w b i j`
  being `w_bij`.
* A binary digit `b` is `Fin 2`. The choice of min or max is
  `op : Fin 2 → Fin d → RowOp`; `rowValue` takes the minimum (`⨅`) or
  maximum (`⨆`) over all `d` arguments `p_j + w_bij`. Over the finite
  nonempty index type `Fin d` these are the ordinary minimum and maximum.
* `G_b` is `stepG op w b`. The counter `p(n)` is `counter op w p1 n`:
  `p1` at `n = 1`, and `G_(n mod 2)(p(n / 2))` at `n ≥ 2`, which is
  `p(2n+b) = G_b(p(n))` for `n ≥ 1` (the value at `n = 0` is never used).
* `floor(log_2 n)` is `Nat.log 2 n`, the floor of the base-2 logarithm
  for `n ≥ 1`, and `p_0(n)` is coordinate `0` of `p(n)`; `W(n)` is
  `valueW`.
* `C` is the shortcut map `collatzT` (`n/2` for even `n`, `(3n+1)/2` for
  odd `n`).
* "This excludes every dimension and row pattern of this complete
  constant-free format" is the universal quantification over `d`, `p1`,
  `op` and `w`; "not sparse formats" disclaims a wider scope and adds no
  condition.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5347

/-- The choice of row operation for one coordinate and digit: the
minimum or the maximum over all `d` arguments. -/
inductive RowOp
  | min
  | max

/-- `op {v_j : 0 ≤ j < d}`: the minimum or the maximum of all `d`
entries of `v`. -/
noncomputable def rowValue {d : ℕ} (o : RowOp) (v : Fin d → ℝ) : ℝ :=
  match o with
  | .min => ⨅ j, v j
  | .max => ⨆ j, v j

/-- `G_b(p)_i = max(0, op_bi {p_j + w_bij : 0 ≤ j < d})`. -/
noncomputable def stepG {d : ℕ} (op : Fin 2 → Fin d → RowOp)
    (w : Fin 2 → Fin d → Fin d → ℝ) (b : Fin 2) (x : Fin d → ℝ) : Fin d → ℝ :=
  fun i => max 0 (rowValue (op b i) fun j => x j + w b i j)

/-- The counter `p(n)`: `p(1) = p1` and `p(2n+b) = G_b(p(n))` for
`n ≥ 1`, computed from `n ≥ 2` as `G_(n mod 2)(p(n / 2))`. -/
noncomputable def counter {d : ℕ} (op : Fin 2 → Fin d → RowOp)
    (w : Fin 2 → Fin d → Fin d → ℝ) (p1 : Fin d → ℝ) (n : ℕ) : Fin d → ℝ :=
  if h : n ≤ 1 then p1
  else stepG op w ⟨n % 2, Nat.mod_lt n (by norm_num)⟩ (counter op w p1 (n / 2))
termination_by n
decreasing_by exact Nat.div_lt_self (by omega) (by norm_num)

/-- `W(n) = floor(log_2 n) + p_0(n)`. -/
noncomputable def valueW {d : ℕ} (hd : 1 ≤ d) (op : Fin 2 → Fin d → RowOp)
    (w : Fin 2 → Fin d → Fin d → ℝ) (p1 : Fin d → ℝ) (n : ℕ) : ℝ :=
  (Nat.log 2 n : ℝ) + counter op w p1 n ⟨0, hd⟩

/-- The full claim: for every dimension `d ≥ 1`, nonnegative initial
vector, row pattern and real weights, some `n ≥ 2` has
`W(n) < W(C(n))`. -/
def statement : Prop :=
  ∀ (d : ℕ) (hd : 1 ≤ d) (p1 : Fin d → ℝ), (∀ i, 0 ≤ p1 i) →
    ∀ (op : Fin 2 → Fin d → RowOp) (w : Fin 2 → Fin d → Fin d → ℝ),
      ∃ n : ℕ, 2 ≤ n ∧ valueW hd op w p1 n < valueW hd op w p1 (collatzT n)

end Collatz.L5347
