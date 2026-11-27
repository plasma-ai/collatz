/-
Collatz/ModelsComputation/L5982_ConstantRowCounterObstruction/Statement.lean
-- the statement of claim L5982 (constant row counter obstruction).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction.
Statement field: Let p(1)>=0 and p(2n+b)=G_b(p(n)) in any finite dimension.
Each coordinate G_bi is the outer maximum of zero with a min
or max of all shifted counter coordinates, with finite real
weights. Include a finite constant argument in every row except
the readout row (b,i)=(1,0). Require the zero readout row to be
max and the one readout row to be min. Then
W(n)=floor(log_2 n)+p_0(n) fails W(n)>=W(C(n)) at some
ordinary integer n>=2. Missing arguments and omitted constants
in auxiliary min rows are outside this statement.

Rendering notes:

* "Any finite dimension" is `d : ℕ` with `1 ≤ d` (the readout
  coordinate `0` must exist); vectors are `Fin d → ℝ`, the initial
  vector `p(1)` is `p1` with every coordinate `≥ 0`, and the finite real
  weights are `w : Fin 2 → Fin d → Fin d → ℝ`, `w b i j` being the
  weight of `p_j` in row `(b,i)`.
* A binary digit `b` is `Fin 2`. The choice of min or max for row
  `(b,i)` is `op b i : RowOp`. "All shifted counter coordinates" is the
  full family `p_j + w_bij` over `0 ≤ j < d`; over the finite nonempty
  index type `Fin d`, `⨅` and `⨆` are the ordinary minimum and maximum.
* The finite constant arguments are `c : Fin 2 → Fin d → ℝ`. A row with
  a constant takes the min or max of `c_bi` together with all `d`
  shifted coordinates (`rowValueConst`, i.e. `min c_bi (⨅ j, …)` or
  `max c_bi (⨆ j, …)`); the readout row `(b,i) = (1,0)` has no constant
  argument (`rowValue`), so the entry `c 1 0` is never read.
* "The zero readout row to be max and the one readout row to be min" is
  the pair of hypotheses `op 0 0 = max` and `op 1 0 = min`. The
  auxiliary rows `i ≥ 1` on either digit keep an arbitrary min or max.
* `G_b` is `stepG op w c b`. The counter `p(n)` is
  `counter op w c p1 n`: `p1` at `n = 1`, and `G_(n mod 2)(p(n / 2))` at
  `n ≥ 2`, which is `p(2n+b) = G_b(p(n))` for `n ≥ 1` (the value at
  `n = 0` is never used).
* `floor(log_2 n)` is `Nat.log 2 n`, the floor of the base-2 logarithm
  for `n ≥ 1`, and `p_0(n)` is coordinate `0` of `p(n)`; `W(n)` is
  `valueW`.
* `C` is the shortcut map `collatzT` (`n/2` for even `n`, `(3n+1)/2` for
  odd `n`). "Fails W(n)>=W(C(n)) at some ordinary integer n>=2" is
  `∃ n, 2 ≤ n ∧ W(n) < W(C(n))`.
* "Missing arguments and omitted constants in auxiliary min rows are
  outside this statement" disclaims a wider scope and adds no condition:
  every row here has all `d` coordinate arguments, and every row other
  than `(1,0)` has its constant.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5982

/-- The choice of row operation for one coordinate and digit: the
minimum or the maximum of the row's arguments. -/
inductive RowOp
  | min
  | max

/-- `op {v_j : 0 ≤ j < d}`: the minimum or the maximum of all `d`
entries of `v`, for the readout row `(1,0)`, which has no constant. -/
noncomputable def rowValue {d : ℕ} (o : RowOp) (v : Fin d → ℝ) : ℝ :=
  match o with
  | .min => ⨅ j, v j
  | .max => ⨆ j, v j

/-- `op {k, v_j : 0 ≤ j < d}`: the minimum or the maximum of the
constant argument `k` together with all `d` entries of `v`. -/
noncomputable def rowValueConst {d : ℕ} (o : RowOp) (k : ℝ) (v : Fin d → ℝ) : ℝ :=
  match o with
  | .min => min k (⨅ j, v j)
  | .max => max k (⨆ j, v j)

/-- `G_b(p)_i = max(0, op_bi {c_bi, p_j + w_bij : 0 ≤ j < d})`, without
the constant `c_bi` in the readout row `(b,i) = (1,0)`. -/
noncomputable def stepG {d : ℕ} (op : Fin 2 → Fin d → RowOp)
    (w : Fin 2 → Fin d → Fin d → ℝ) (c : Fin 2 → Fin d → ℝ) (b : Fin 2)
    (x : Fin d → ℝ) : Fin d → ℝ :=
  fun i =>
    if b = 1 ∧ i.val = 0 then max 0 (rowValue (op b i) fun j => x j + w b i j)
    else max 0 (rowValueConst (op b i) (c b i) fun j => x j + w b i j)

/-- The counter `p(n)`: `p(1) = p1` and `p(2n+b) = G_b(p(n))` for
`n ≥ 1`, computed from `n ≥ 2` as `G_(n mod 2)(p(n / 2))`. -/
noncomputable def counter {d : ℕ} (op : Fin 2 → Fin d → RowOp)
    (w : Fin 2 → Fin d → Fin d → ℝ) (c : Fin 2 → Fin d → ℝ) (p1 : Fin d → ℝ)
    (n : ℕ) : Fin d → ℝ :=
  if h : n ≤ 1 then p1
  else stepG op w c ⟨n % 2, Nat.mod_lt n (by norm_num)⟩ (counter op w c p1 (n / 2))
termination_by n
decreasing_by exact Nat.div_lt_self (by omega) (by norm_num)

/-- `W(n) = floor(log_2 n) + p_0(n)`. -/
noncomputable def valueW {d : ℕ} (hd : 1 ≤ d) (op : Fin 2 → Fin d → RowOp)
    (w : Fin 2 → Fin d → Fin d → ℝ) (c : Fin 2 → Fin d → ℝ) (p1 : Fin d → ℝ)
    (n : ℕ) : ℝ :=
  (Nat.log 2 n : ℝ) + counter op w c p1 n ⟨0, hd⟩

/-- The full claim: for every dimension `d ≥ 1`, nonnegative initial
vector, row pattern with a max zero readout row and a min one readout
row, real weights and real constants (in every row but `(1,0)`), some
`n ≥ 2` has `W(n) < W(C(n))`. -/
def statement : Prop :=
  ∀ (d : ℕ) (hd : 1 ≤ d) (p1 : Fin d → ℝ), (∀ i, 0 ≤ p1 i) →
    ∀ (op : Fin 2 → Fin d → RowOp) (w : Fin 2 → Fin d → Fin d → ℝ)
      (c : Fin 2 → Fin d → ℝ),
      op 0 ⟨0, hd⟩ = .max → op 1 ⟨0, hd⟩ = .min →
      ∃ n : ℕ, 2 ≤ n ∧ valueW hd op w c p1 n < valueW hd op w c p1 (collatzT n)

end Collatz.L5982
