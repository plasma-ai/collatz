/-
Collatz/ModelsComputation/L5984_LowBooleanRankCounterObstruction/Statement.lean
-- the statement of claim L5984 (low Boolean rank counter obstruction).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction.
Statement field: Let H_bi(x) be a min or max of a nonempty finite set of x_j+w_bij
with finite real weights, and G_bi=max(0,H_bi), for b=0,1.
Set p(1)>=0, p(2n+b)=G_b(p(n)), W(n)=floor(log_2 n)+p_0(n).
Discard coordinates outside the transitive dependency closure of readout 0.
For the restricted Boolean maps F_b, a max row tests intersection with
its support and a min row tests containment of its support. If some
product F_w has an image of cardinality at most three, including the
empty and full subsets, then the readout has a fixed finite-state
uniform fair-word rate and W fails weakness at an actual shortcut
3x+1 edge n>=3. This holds in every finite dimension and for all row
types, with no constant arguments except the outer zero floors.

Rendering notes:

* "Every finite dimension" is `d : ℕ` with `1 ≤ d` (the readout
  coordinate `0` must exist); vectors are `Fin d → ℝ`, the initial
  vector `p(1)` is `p1` with every coordinate `≥ 0`, and the finite real
  weights are `w : Fin 2 → Fin d → Fin d → ℝ`, `w b i j` being `w_bij`.
* A digit `b` is `Fin 2`. "All row types" is a free choice
  `op b i : RowOp` of min or max (`Collatz.L5347.RowOp`) for every row,
  and the nonempty finite set of arguments of row `(b,i)` is
  `{x_j + w_bij : j ∈ S b i}` with `S b i : Finset (Fin d)` nonempty;
  the weights `w b i j` with `j ∉ S b i` are never read. `rowValue`
  takes `⨅` or `⨆` over the support, the ordinary minimum or maximum
  of a finite nonempty family. "No constant arguments except the outer
  zero floors" is this format: `G_b(p)_i = max(0, H_bi(p))` (`stepG`)
  and nothing else.
* The counter `p(n)` is `counter`: `p1` at `n = 1`, and
  `G_(n mod 2)(p(n / 2))` at `n ≥ 2`, which is `p(2n+b) = G_b(p(n))`
  for `n ≥ 1` (the value at `n = 0` is never used). `floor(log_2 n)` is
  `Nat.log 2 n` and `p_0(n)` is coordinate `0` of `p(n)`; `W(n)` is
  `valueW`.
* The transitive dependency closure of readout `0` is `closure`: the
  coordinates `j` reached from `0` by a chain `i → k` with
  `k ∈ S b i` for some digit `b` (`Relation.ReflTransGen`), so `0` is
  in it. The restricted Boolean map `F_b` (`boolStep`) sends a subset
  `T` of the closure `R` to the rows `i ∈ R` whose test holds: a max
  row tests `S b i ∩ T ≠ ∅`, a min row tests `S b i ⊆ T` (`rowTest`).
  Every support of a row in `R` lies in `R`, so these tests read `T`
  only inside `R`.
* `F_w` for a word `w = b_1 … b_k` (`List (Fin 2)`) is `boolWord`, the
  composition in the counter's left-to-right input convention: `F_b_1`
  is applied first, as `p(n)` applies the digit after the leading `1`
  first. Its image is `(R.powerset).image (boolWord … w)`, a finite set
  of subsets of `R`; "an image of cardinality at most three, including
  the empty and full subsets" is `card ≤ 3` of this set, which always
  contains `∅` and `R`.
* "The readout has a fixed finite-state uniform fair-word rate"
  (`HasUniformRate`) is the rate property RSC of the corpus's
  rate-boundary page: there are a deterministic finite automaton `A`
  (`Collatz.L5348.DFA`, a finite state type `σ`) and real rates
  `ρ : σ → ℝ`, fixed first, such that for every `ε > 0` some finite
  block-fairness parameters `1 ≤ H`, `0 < δ`, `0 < η ≤ 1` and a length
  `N0` give `|p_0(n) - ρ(A(b(n))) |b(n)|| ≤ ε |b(n)|` for every `n`
  whose canonical binary tail `b(n)` (`Collatz.L5348.binTail`, the
  digits the counter reads, `|b(n)| = floor(log_2 n)`) has length at
  least `N0` and is fair in the sense of L5348 (`Collatz.L5348.IsFair`:
  every block of length `1 ≤ h ≤ H` has relative frequency error at
  most `δ` from `2^(-h)` on every interval of at least `η |b(n)|`
  letters). The automaton reads `b(n)` in the counter's order. The
  parameter bounds are those of L5348, which make fair tails exist.
* "W fails weakness at an actual shortcut 3x+1 edge n>=3" is
  `∃ n, 3 ≤ n ∧ W(n) < W(C(n))` with `C` the shortcut map `collatzT`
  (weakness is `W(n) ≥ W(C(n))` on every edge).
* "This holds in every finite dimension and for all row types" is the
  universal quantification over `d`, `p1`, `op`, `S` and `w`, and over
  the word `u` whose product has small image.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5347_CompleteFlooredCounterObstruction.Statement
import Collatz.ModelsComputation.L5348_ClosedEndpointSupport.Statement

namespace Collatz.L5984

open Collatz.L5347 (RowOp)

variable {d : ℕ}

/-- `op {v_j : j ∈ S}`: the minimum or the maximum of the entries of `v`
over the support `S`. -/
noncomputable def rowValue (o : RowOp) (S : Finset (Fin d)) (v : Fin d → ℝ) : ℝ :=
  match o with
  | .min => ⨅ j : S, v j
  | .max => ⨆ j : S, v j

/-- `G_b(p)_i = max(0, op_bi {p_j + w_bij : j ∈ S_bi})`. -/
noncomputable def stepG (op : Fin 2 → Fin d → RowOp) (S : Fin 2 → Fin d → Finset (Fin d))
    (w : Fin 2 → Fin d → Fin d → ℝ) (b : Fin 2) (x : Fin d → ℝ) : Fin d → ℝ :=
  fun i => max 0 (rowValue (op b i) (S b i) fun j => x j + w b i j)

/-- The counter `p(n)`: `p(1) = p1` and `p(2n+b) = G_b(p(n))` for
`n ≥ 1`, computed from `n ≥ 2` as `G_(n mod 2)(p(n / 2))`. -/
noncomputable def counter (op : Fin 2 → Fin d → RowOp) (S : Fin 2 → Fin d → Finset (Fin d))
    (w : Fin 2 → Fin d → Fin d → ℝ) (p1 : Fin d → ℝ) (n : ℕ) : Fin d → ℝ :=
  if h : n ≤ 1 then p1
  else stepG op S w ⟨n % 2, Nat.mod_lt n (by norm_num)⟩ (counter op S w p1 (n / 2))
termination_by n
decreasing_by exact Nat.div_lt_self (by omega) (by norm_num)

/-- `W(n) = floor(log_2 n) + p_0(n)`. -/
noncomputable def valueW (hd : 1 ≤ d) (op : Fin 2 → Fin d → RowOp)
    (S : Fin 2 → Fin d → Finset (Fin d)) (w : Fin 2 → Fin d → Fin d → ℝ) (p1 : Fin d → ℝ)
    (n : ℕ) : ℝ :=
  (Nat.log 2 n : ℝ) + counter op S w p1 n ⟨0, hd⟩

open Classical in
/-- The transitive dependency closure of readout `0`: the coordinates
reached from `0` through the supports of both digit maps. -/
noncomputable def closure (S : Fin 2 → Fin d → Finset (Fin d)) (hd : 1 ≤ d) : Finset (Fin d) :=
  Finset.univ.filter fun j => Relation.ReflTransGen (fun i k => ∃ b, k ∈ S b i) ⟨0, hd⟩ j

/-- The Boolean row test on a subset `T`: a max row tests intersection
with its support, a min row tests containment of its support. -/
def rowTest (o : RowOp) (Si T : Finset (Fin d)) : Prop :=
  match o with
  | .min => Si ⊆ T
  | .max => (Si ∩ T).Nonempty

open Classical in
/-- The restricted Boolean map `F_b` on subsets of the closure `R`. -/
noncomputable def boolStep (op : Fin 2 → Fin d → RowOp) (S : Fin 2 → Fin d → Finset (Fin d))
    (R : Finset (Fin d)) (b : Fin 2) (T : Finset (Fin d)) : Finset (Fin d) :=
  R.filter fun i => rowTest (op b i) (S b i) T

/-- The product `F_w`, applying the letters of `w` from left to right. -/
noncomputable def boolWord (op : Fin 2 → Fin d → RowOp) (S : Fin 2 → Fin d → Finset (Fin d))
    (R : Finset (Fin d)) (u : List (Fin 2)) (T : Finset (Fin d)) : Finset (Fin d) :=
  u.foldl (fun T b => boolStep op S R b T) T

/-- A fixed finite-state uniform fair-word rate of the readout: an
automaton and rates, fixed first, such that for every `ε > 0` some
fairness parameters give `|p_0(n) - ρ(A(b(n))) |b(n)|| ≤ ε |b(n)|` on
every long fair tail `b(n)`. -/
def HasUniformRate (hd : 1 ≤ d) (op : Fin 2 → Fin d → RowOp)
    (S : Fin 2 → Fin d → Finset (Fin d)) (w : Fin 2 → Fin d → Fin d → ℝ)
    (p1 : Fin d → ℝ) : Prop :=
  ∃ (σ : Type) (_ : Fintype σ) (A : Collatz.L5348.DFA σ) (ρ : σ → ℝ),
    ∀ ε : ℝ, 0 < ε → ∃ (H : ℕ) (δ η : ℝ), 1 ≤ H ∧ 0 < δ ∧ 0 < η ∧ η ≤ 1 ∧
      ∃ N0 : ℕ, ∀ n : ℕ, N0 ≤ Nat.log 2 n →
        Collatz.L5348.IsFair H δ η (Collatz.L5348.binTail n) →
          |counter op S w p1 n ⟨0, hd⟩ -
              ρ (A.run (Collatz.L5348.binTail n)) * (Nat.log 2 n : ℝ)| ≤
            ε * (Nat.log 2 n : ℝ)

/-- The full claim: for every dimension, nonnegative initial vector,
row types, nonempty supports and real weights, if some product `F_u` of
the restricted Boolean maps has an image of at most three subsets, then
the readout has a fixed finite-state uniform fair-word rate and some
`n ≥ 3` has `W(n) < W(C(n))`. -/
def statement : Prop :=
  ∀ (d : ℕ) (hd : 1 ≤ d) (p1 : Fin d → ℝ), (∀ i, 0 ≤ p1 i) →
    ∀ (op : Fin 2 → Fin d → RowOp) (S : Fin 2 → Fin d → Finset (Fin d)),
      (∀ b i, (S b i).Nonempty) →
      ∀ (w : Fin 2 → Fin d → Fin d → ℝ) (u : List (Fin 2)),
        ((closure S hd).powerset.image (boolWord op S (closure S hd) u)).card ≤ 3 →
          HasUniformRate hd op S w p1 ∧
            ∃ n : ℕ, 3 ≤ n ∧ valueW hd op S w p1 n < valueW hd op S w p1 (collatzT n)

end Collatz.L5984
