/-
Collatz/ModelsComputation/L5987_MonomialAuxiliaryCounterObstruction/Statement.lean
-- the statement of claim L5987 (monomial auxiliary counter obstruction).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction.
Statement field: Let p(1) be a finite nonnegative vector with coordinates (a,b,c).
For each digit use constant-free floored additive min/max maps with finite
real weights and nonempty supports. The zero readout has only a as an
argument. The one readout is a minimum over at least two of a,b,c.
Each auxiliary row is a maximum over exactly one auxiliary argument and
optionally a, and the two auxiliary arguments form a permutation of b,c
for each digit. Then W(n)=floor(log_2 n)+a(n), with the actual leading
binary digit omitted from the subsequent updates, increases on some
shortcut Collatz edge n>=2. No magnitude or sign bound on the weights,
and no zero-self guard, is assumed.

Rendering notes:

* Vectors are `Fin 3 → ℝ` with coordinate `0` the readout `a`, `1` the
  auxiliary `b` and `2` the auxiliary `c`; the initial vector `p(1)` is
  `p1` with every coordinate `≥ 0`.
* A binary digit is `Fin 2`. "Constant-free floored additive min/max
  maps" are read as in L5347, with sparse supports: row `i` of digit `b`
  has a choice `op b i` of min or max (`Collatz.L5347.RowOp`), a support
  `S b i : Finset (Fin 3)` and finite real weights `w b i j`, and
  `G_b(p)_i = max(0, op_bi {p_j + w_bij : j ∈ S_bi})` (`stepG`). The
  weights `w b i j` with `j ∉ S b i` are never read. "Nonempty supports"
  is `(S b i).Nonempty` for every digit and row.
* "The zero readout has only a as an argument" is `S 0 0 = {0}`; its
  min/max choice is free (over one argument they agree). "The one
  readout is a minimum over at least two of a,b,c" is `op 1 0 = min` and
  `2 ≤ (S 1 0).card`.
* "Each auxiliary row is a maximum over exactly one auxiliary argument
  and optionally a" is `AuxRow`: `op b i = max` and `S b i = {k}` or
  `S b i = {0, k}` with `k` the row's auxiliary argument. "The two
  auxiliary arguments form a permutation of b,c for each digit" is
  `AuxPerm`: for each digit, the arguments `k₁` of row `b` and `k₂` of
  row `c` are `(1, 2)` (identity) or `(2, 1)` (transposition), chosen
  independently per digit.
* The counter `p(n)` is `counter`: `p1` at `n = 1`, and
  `G_(n mod 2)(p(n / 2))` at `n ≥ 2`, so `p(2n+b) = G_b(p(n))` for
  `n ≥ 1` and the actual leading binary digit of `n` is never applied
  (the value at `n = 0` is never used).
* `floor(log_2 n)` is `Nat.log 2 n` and `a(n)` is coordinate `0` of
  `p(n)`; `W(n)` is `valueW`. "Increases on some shortcut Collatz edge
  n>=2" is `∃ n ≥ 2, W(n) < W(C(n))` with `C` the shortcut map
  `collatzT`.
* "No magnitude or sign bound on the weights, and no zero-self guard, is
  assumed" adds no hypothesis: the weights range over all of `ℝ`.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5347_CompleteFlooredCounterObstruction.Statement

namespace Collatz.L5987

open Collatz.L5347 (RowOp)

/-- `op {v_j : j ∈ S}`: the minimum or the maximum of the entries of `v`
over the support `S`. -/
noncomputable def rowValue (o : RowOp) (S : Finset (Fin 3)) (v : Fin 3 → ℝ) : ℝ :=
  match o with
  | .min => ⨅ j : S, v j
  | .max => ⨆ j : S, v j

/-- `G_b(p)_i = max(0, op_bi {p_j + w_bij : j ∈ S_bi})`. -/
noncomputable def stepG (op : Fin 2 → Fin 3 → RowOp) (S : Fin 2 → Fin 3 → Finset (Fin 3))
    (w : Fin 2 → Fin 3 → Fin 3 → ℝ) (b : Fin 2) (x : Fin 3 → ℝ) : Fin 3 → ℝ :=
  fun i => max 0 (rowValue (op b i) (S b i) fun j => x j + w b i j)

/-- The counter `p(n)`: `p(1) = p1` and `p(2n+b) = G_b(p(n))` for
`n ≥ 1`, computed from `n ≥ 2` as `G_(n mod 2)(p(n / 2))`. -/
noncomputable def counter (op : Fin 2 → Fin 3 → RowOp) (S : Fin 2 → Fin 3 → Finset (Fin 3))
    (w : Fin 2 → Fin 3 → Fin 3 → ℝ) (p1 : Fin 3 → ℝ) (n : ℕ) : Fin 3 → ℝ :=
  if h : n ≤ 1 then p1
  else stepG op S w ⟨n % 2, Nat.mod_lt n (by norm_num)⟩ (counter op S w p1 (n / 2))
termination_by n
decreasing_by exact Nat.div_lt_self (by omega) (by norm_num)

/-- `W(n) = floor(log_2 n) + a(n)`. -/
noncomputable def valueW (op : Fin 2 → Fin 3 → RowOp) (S : Fin 2 → Fin 3 → Finset (Fin 3))
    (w : Fin 2 → Fin 3 → Fin 3 → ℝ) (p1 : Fin 3 → ℝ) (n : ℕ) : ℝ :=
  (Nat.log 2 n : ℝ) + counter op S w p1 n 0

/-- An auxiliary row: a maximum over exactly one auxiliary argument `k`
and optionally the readout `a`. -/
def AuxRow (o : RowOp) (S : Finset (Fin 3)) (k : Fin 3) : Prop :=
  o = .max ∧ (S = {k} ∨ S = {0, k})

/-- The auxiliary arguments `k₁` (of row `b`) and `k₂` (of row `c`) form
a permutation of `b, c`: the identity or the transposition. -/
def AuxPerm (k₁ k₂ : Fin 3) : Prop :=
  (k₁ = 1 ∧ k₂ = 2) ∨ (k₁ = 2 ∧ k₂ = 1)

/-- The support pattern of the claim: nonempty supports, the zero
readout over `a` alone, the one readout a minimum over at least two of
`a, b, c`, and for each digit monomial auxiliary rows whose auxiliary
arguments form a permutation of `b, c`. -/
def Admissible (op : Fin 2 → Fin 3 → RowOp) (S : Fin 2 → Fin 3 → Finset (Fin 3)) : Prop :=
  (∀ b i, (S b i).Nonempty) ∧
    S 0 0 = {0} ∧
    (op 1 0 = .min ∧ 2 ≤ (S 1 0).card) ∧
    ∀ b, ∃ k₁ k₂ : Fin 3,
      AuxPerm k₁ k₂ ∧ AuxRow (op b 1) (S b 1) k₁ ∧ AuxRow (op b 2) (S b 2) k₂

/-- The full claim: for every nonnegative initial vector, admissible
support pattern and real weights, some `n ≥ 2` has `W(n) < W(C(n))`. -/
def statement : Prop :=
  ∀ (p1 : Fin 3 → ℝ), (∀ i, 0 ≤ p1 i) →
    ∀ (op : Fin 2 → Fin 3 → RowOp) (S : Fin 2 → Fin 3 → Finset (Fin 3)),
      Admissible op S →
      ∀ (w : Fin 2 → Fin 3 → Fin 3 → ℝ),
        ∃ n : ℕ, 2 ≤ n ∧ valueW op S w p1 n < valueW op S w p1 (collatzT n)

end Collatz.L5987
