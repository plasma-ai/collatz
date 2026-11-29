/-
Collatz/G0Cycles/L7897_EqualBudgetBlockGraph/Statement.lean -- the
statement of claim L7897 (equal-budget block graph).

Wiki claim: wiki/theory/g0_cycles/unit_support/L7897_equal_budget_block_graph.
Statement field: Let U be a nonempty finite family of positive exponent words with common
length L and sum E, for an odd multiplier m>=3 and odd offset q. Put
X=2^E, Y=m^L, D=X-Y, and let C_u be the affine numerator of u.
Suppose D is nonzero and q/D>0. Every boundary state of every positive
ordinary periodic concatenation in U lies in the interval I between
min_u(q C_u/D) and max_u(q C_u/D). For each u, its possible ordinary
inputs in I form the residue class (X-q C_u)Y^(-1) modulo 2X.
Adding x -> (Yx+q C_u)/X when this endpoint belongs to I gives a finite
graph whose cycles are exactly the ordinary periodic concatenations in U.
The graph has outdegree at most one. A primitive boundary cycle has at
most as many vertices as the graph. In the unit-3 case, if the common
budget is L=tk+B, E=tA+2B with t,B,k>=1 and 2^A>3^k, the length of I
is less than 2X. Hence each block supplies at most one candidate input,
and each primitive boundary cycle uses each block at most once.

Rendering notes:

* The data of the prose's first sentence and of "Suppose D is nonzero
  and q/D>0" is the structure `Family`: the multiplier `m` and offset
  `q` (integers, `m` odd and at least 3, `q` odd, of either sign), the
  finite family `U` of words (`List ℕ`, nonempty, every letter at least
  1, common length `L` and common letter sum `E`), and the two
  suppositions `D ≠ 0` and `0 < q / D` (in ℚ). `X`, `Y`, `D` are
  `Family.X`, `Family.Y`, `Family.D`; the statement quantifies over
  every `Family`.
* The affine numerator `C_u = SUM_{i<L} m^(L-1-i) 2^(E_i)`, `E_i` the
  prefix sum of the first `i` letters, is `numer m u`, written as the
  prose's display with `E_i = (u.take i).sum`.
* "Ordinary" is the exact odd dynamics `x -> (m x + q)/2^a` on odd
  integers: a step with exponent `a` demands odd source, odd target and
  `m x + q = 2^a z`, so `a` is the exact 2-adic valuation. `OrdChain`
  runs these steps along a word with no sign condition on the states;
  it is the notion in the residue-class clause (that clause is false
  with positivity built in, for `q < 0`; the card's proof asks for
  positive endpoints separately). "Positive ordinary" is `PosChain`:
  the same steps with every state, endpoints and intermediate points
  alike, a positive integer.
* A "periodic concatenation in U" is a nonempty list `bs` of blocks,
  each in `U`, with a starting state `x` such that the blocks, taken
  one after the other as positive ordinary words (`PosBlocks`), carry
  `x` back to `x` (`IsPeriodic`); this is the periodic orbit on the
  concatenated word, read block by block. Its boundary states
  (`IsBoundary`) are the states after the first `i` blocks, `i` below
  the number of blocks.
* The interval `I` is `[lo, hi]` with `lo = min_u q C_u/D` and
  `hi = max_u q C_u/D` (`Family.z` is `q C_u / D` in ℚ, `lo`, `hi` are
  `Finset.inf'`, `Finset.sup'`); an integer `x` is in `I` as `InI`.
  The length of `I` is `hi - lo`.
* "The residue class (X - q C_u) Y^(-1) modulo 2X" is `InRes`: `x` is
  congruent mod `2X` to `(X - q C_u) r` for some `r` with
  `Y r ≡ 1 (mod 2X)`; the clause states, for integers `x` in `I`, that
  `u` carries `x` to some endpoint under `OrdChain` exactly when `x` is
  in this class.
* The graph is given by its edges `Edge u x y`: `u ∈ U`, `x` an integer
  of `I` in the residue class of `u`, `X y = Y x + q C_u` (the endpoint
  `(Y x + q C_u)/X`, integral), and `y` in `I`. Its vertices are the
  integers that are the source or target of an edge (`vertices`).
  "Finite" is `(vertices F).Finite`. A cycle of the graph on the block
  list `bs` is a closed walk (`GraphWalk bs x x`) along edges labelled
  by the blocks in order; "cycles are exactly the ordinary periodic
  concatenations in U" is the equivalence of closed walks on a nonempty
  block list with `IsPeriodic`, for every block list and start.
* "Outdegree at most one": two edges from the same vertex agree in
  label and target. "Primitive boundary cycle" (`IsPrimitive`) is a
  periodic concatenation whose boundary states at the distinct block
  positions are pairwise distinct; its number of vertices is its
  number of blocks, bounded by `Set.ncard (vertices F)` (meaningful
  since the vertex set is stated finite).
* The unit-3 case is `m = 3`, `q = 1` (the card's seeded unit case; with
  `D > 0` forced there, `q/D > 0` makes the positive offset the unit
  one). The budget parameters `t B k A` are naturals with `L = t k + B`,
  `E = t A + 2 B`, `1 ≤ t, B, k` and `3^k < 2^A`. "Each block supplies
  at most one candidate input": any two integers of `I` in the residue
  class of the same block coincide. "Each primitive boundary cycle uses
  each block at most once": its block list has no repeated entry.
-/
import Mathlib

namespace Collatz.L7897

/-- The data of the card: odd multiplier `m ≥ 3`, odd offset `q`, a
nonempty finite family `U` of positive exponent words of common length
`L` and common sum `E`, with `D = 2^E - m^L` nonzero and `q/D > 0`. -/
structure Family where
  m : ℤ
  q : ℤ
  U : Finset (List ℕ)
  L : ℕ
  E : ℕ
  odd_m : Odd m
  three_le_m : 3 ≤ m
  odd_q : Odd q
  nonempty : U.Nonempty
  pos_letters : ∀ u ∈ U, ∀ a ∈ u, 1 ≤ a
  length_eq : ∀ u ∈ U, u.length = L
  sum_eq : ∀ u ∈ U, u.sum = E
  D_ne : (2 : ℤ) ^ E - m ^ L ≠ 0
  qD_pos : (0 : ℚ) < (q : ℚ) / (((2 : ℤ) ^ E - m ^ L : ℤ) : ℚ)

/-- `X = 2^E`. -/
def Family.X (F : Family) : ℤ := 2 ^ F.E

/-- `Y = m^L`. -/
def Family.Y (F : Family) : ℤ := F.m ^ F.L

/-- `D = X - Y`. -/
def Family.D (F : Family) : ℤ := F.X - F.Y

/-- The affine numerator `C_u = SUM_{i<L} m^(L-1-i) 2^(E_i)`, `E_i` the
prefix sum of the first `i` letters. -/
def numer (m : ℤ) (u : List ℕ) : ℤ :=
  ∑ i : Fin u.length, m ^ (u.length - 1 - (i : ℕ)) * 2 ^ (u.take (i : ℕ)).sum

/-- The fixed point `q C_u / D` of the block map of `u`. -/
def Family.z (F : Family) (u : List ℕ) : ℚ :=
  ((F.q * numer F.m u : ℤ) : ℚ) / (F.D : ℚ)

/-- The left end `min_u q C_u / D` of `I`. -/
def Family.lo (F : Family) : ℚ := F.U.inf' F.nonempty F.z

/-- The right end `max_u q C_u / D` of `I`. -/
def Family.hi (F : Family) : ℚ := F.U.sup' F.nonempty F.z

/-- An integer lies in the interval `I`. -/
def Family.InI (F : Family) (x : ℤ) : Prop :=
  F.lo ≤ (x : ℚ) ∧ (x : ℚ) ≤ F.hi

/-- Ordinary chain: exact steps `x -> z` with `m x + q = 2^a z`, odd
source and target, along the letters of a word. -/
def OrdChain (m q : ℤ) : List ℕ → ℤ → ℤ → Prop
  | [], x, y => y = x
  | a :: t, x, y => ∃ z : ℤ, Odd x ∧ Odd z ∧ m * x + q = 2 ^ a * z ∧ OrdChain m q t z y

/-- Positive ordinary chain: an ordinary chain all of whose states are
positive. -/
def PosChain (m q : ℤ) : List ℕ → ℤ → ℤ → Prop
  | [], x, y => y = x ∧ 0 < x
  | a :: t, x, y =>
    0 < x ∧ ∃ z : ℤ, Odd x ∧ Odd z ∧ m * x + q = 2 ^ a * z ∧ PosChain m q t z y

/-- Positive ordinary chain through a list of blocks, block by block. -/
def PosBlocks (m q : ℤ) : List (List ℕ) → ℤ → ℤ → Prop
  | [], x, y => y = x
  | u :: bs, x, y => ∃ z : ℤ, PosChain m q u x z ∧ PosBlocks m q bs z y

/-- A positive ordinary periodic concatenation in `U`: a nonempty list of
blocks of `U` carrying `x` back to `x`. -/
def IsPeriodic (F : Family) (bs : List (List ℕ)) (x : ℤ) : Prop :=
  bs ≠ [] ∧ (∀ u ∈ bs, u ∈ F.U) ∧ PosBlocks F.m F.q bs x x

/-- `y` is a boundary state of the periodic concatenation: the state
after the first `i` blocks, `i` below the number of blocks. -/
def IsBoundary (F : Family) (bs : List (List ℕ)) (x y : ℤ) : Prop :=
  ∃ i : ℕ, i < bs.length ∧ PosBlocks F.m F.q (bs.take i) x y

/-- A primitive boundary cycle: a periodic concatenation whose boundary
states at distinct block positions are distinct. -/
def IsPrimitive (F : Family) (bs : List (List ℕ)) (x : ℤ) : Prop :=
  IsPeriodic F bs x ∧
    ∀ i j : ℕ, ∀ y : ℤ, i < bs.length → j < bs.length →
      PosBlocks F.m F.q (bs.take i) x y → PosBlocks F.m F.q (bs.take j) x y → i = j

/-- `x` lies in the residue class `(X - q C_u) Y^(-1)` modulo `2 X`. -/
def InRes (F : Family) (u : List ℕ) (x : ℤ) : Prop :=
  ∃ r : ℤ, F.Y * r ≡ 1 [ZMOD 2 * F.X] ∧ x ≡ (F.X - F.q * numer F.m u) * r [ZMOD 2 * F.X]

/-- The edge `x -> (Y x + q C_u)/X` of the block graph, labelled by `u`:
`x` in `I` in the residue class of `u`, and the endpoint in `I`. -/
def Edge (F : Family) (u : List ℕ) (x y : ℤ) : Prop :=
  u ∈ F.U ∧ F.InI x ∧ InRes F u x ∧ F.X * y = F.Y * x + F.q * numer F.m u ∧ F.InI y

/-- Walk in the block graph along a list of block labels. -/
def GraphWalk (F : Family) : List (List ℕ) → ℤ → ℤ → Prop
  | [], x, y => y = x
  | u :: bs, x, y => ∃ z : ℤ, Edge F u x z ∧ GraphWalk F bs z y

/-- The vertices of the graph: the sources and targets of its edges. -/
def vertices (F : Family) : Set ℤ :=
  {x | ∃ (u : List ℕ) (y : ℤ), Edge F u x y ∨ Edge F u y x}

/-- The full claim, for every family. -/
def statement : Prop :=
  ∀ F : Family,
    -- boundary states lie in `I`
    (∀ (bs : List (List ℕ)) (x : ℤ), IsPeriodic F bs x →
      ∀ y : ℤ, IsBoundary F bs x y → F.InI y) ∧
    -- the ordinary inputs in `I` of each block form its residue class
    (∀ u ∈ F.U, ∀ x : ℤ, F.InI x →
      ((∃ y : ℤ, OrdChain F.m F.q u x y) ↔ InRes F u x)) ∧
    -- the graph is finite
    (vertices F).Finite ∧
    -- its cycles are exactly the ordinary periodic concatenations
    (∀ (bs : List (List ℕ)) (x : ℤ), bs ≠ [] → (GraphWalk F bs x x ↔ IsPeriodic F bs x)) ∧
    -- outdegree at most one
    (∀ (x : ℤ) (u u' : List ℕ) (y y' : ℤ),
      Edge F u x y → Edge F u' x y' → u = u' ∧ y = y') ∧
    -- a primitive boundary cycle has at most as many vertices as the graph
    (∀ (bs : List (List ℕ)) (x : ℤ), IsPrimitive F bs x → bs.length ≤ (vertices F).ncard) ∧
    -- the unit-3 case
    (∀ t B k A : ℕ, 1 ≤ t → 1 ≤ B → 1 ≤ k → F.m = 3 → F.q = 1 →
      F.L = t * k + B → F.E = t * A + 2 * B → 3 ^ k < 2 ^ A →
      F.hi - F.lo < ((2 * F.X : ℤ) : ℚ) ∧
      (∀ u ∈ F.U, ∀ x x' : ℤ, F.InI x → F.InI x' → InRes F u x → InRes F u x' → x = x') ∧
      (∀ (bs : List (List ℕ)) (x : ℤ), IsPrimitive F bs x → bs.Nodup))

end Collatz.L7897
