/-
Collatz/ModelsComputation/L7952_GuardedMechanicalBlocks/Statement.lean -- the
statement of claim L7952 (guarded mechanical blocks).

Wiki claim: wiki/theory/models_computation/L7952_guarded_mechanical_blocks.
Statement field: Fix an odd integer a>=3, c in {-1,1}, and L=log2(a). In inverse
order take two odd steps, then q blocks of lengths
e_i=floor(i*L)-floor((i-1)*L), each with exactly one odd step at
an arbitrary position. Every nonempty inverse prefix has pure
height K*L-s>0, and every height is less than 3*L-2. At a block
entrance z, the native block map is (2^e*z-c*d)/a with
d in D_e={1,2,...,2^(e-1)} (powers of two only). There is at most
one allowed d at each integer z. For c=1 this is floor(2^e*z/a)
with remainder in D_e; for c=-1 it is ceil(2^e*z/a) with negative
remainder in D_e. The product of the e_i position counts is
exactly the number of distinct positive endpoint classes modulo
a^(q+2), and every native positive realization for c=1 is a
literal sub-record path. For a=3 the number of classes is
2^(floor(q*L)-q), with density 2^(-q-{q*L})/9.

Rendering notes:

* `L` is `lg a = Real.logb 2 a`. `blockLen a i` is `e_i` (natural floors;
  the difference is nonnegative since `L > 1`), with `i` 1-indexed. A
  position word is `w : Fin q → ℕ` with `w k < e_(k+1)` (`IsPosWord`): the
  odd step of block `k+1` sits at position `w k` (0-indexed, in inverse
  order within the block).
* Bits are `List Bool` (`true` = odd step) in inverse order: `wordBits`
  is the two odd steps followed by the blocks (`blockBits e j`: `j`
  even steps, the odd step, then the remaining `e-1-j` even steps).
  "Every nonempty inverse prefix" is `take n` of `wordBits` for
  `1 ≤ n ≤ length`, over every position word; the pure height of a
  prefix is `K*L - s` (`height`: odd count times `L`, minus length).
* An inverse step on a rational `z` is `2z` for the even bit and
  `(2z - c)/a` for the odd bit (`invStep`); `applyInv` composes a bit
  list left to right. `blockMap a c e d z = (2^e z - c d)/a` is the
  native block map, `D e = {2^i : i < e}`. Part (block) records: the
  composition of the inverse steps of a block with the odd step at
  position `j` is the block map with `d = 2^(e-1-j)`, positions
  correspond bijectively to the elements of `D e`, an "allowed" `d` at
  an integer `z` is one for which the block map value is an integer,
  at most one `d` is allowed, and for `c = 1` (resp. `c = -1`) the
  value is the floor (resp. ceiling) of `2^e z / a` with
  `2^e z - a * value = d` (resp. `-d`), i.e. remainder (resp. negative
  remainder) `d ∈ D e`. These hold for the block lengths `e_i`,
  `1 ≤ i ≤ q`.
* A native positive realization of a bit list from the endpoint `x 0`
  is a sequence `x : ℕ → ℤ`, positive on `0 .. length`, whose
  successive terms are obtained by the inverse steps
  (`IsRealization`). The positive endpoint classes modulo `a^(q+2)` are
  the residues of `x 0` over all position words and all such
  realizations (`endpointClasses`); their number (`Set.ncard`) is
  claimed to be `∏ e_i`.
* "Literal sub-record path" is read as in L7950: a forward orbit
  segment of `T(x) = x/2` (even), `(a x + c)/2` (odd) through positive
  integers, `x_0, ..., x_m = y`, `y ≥ 2`, `x_i < y` for `i < m`
  (`IsSubRecordPath`); the realization read in the forward direction
  (reversed sequence, `m = length`) is claimed to be one.
* For `a = 3` both the count `2^(⌊qL⌋ - q)` (natural subtraction) and
  the density `count / 3^(q+2) = 2^(-q - {qL}) / 9` (real power, `{·}`
  is `Int.fract`) are stated, for either sign `c`.
-/
import Mathlib

namespace Collatz.L7952

/-- `L = log2 a`. -/
noncomputable def lg (a : ℕ) : ℝ := Real.logb 2 (a : ℝ)

/-- The block length `e_i = floor(i*L) - floor((i-1)*L)` (1-indexed). -/
noncomputable def blockLen (a i : ℕ) : ℕ :=
  ⌊(i : ℝ) * lg a⌋₊ - ⌊((i : ℝ) - 1) * lg a⌋₊

/-- The set `D_e = {1, 2, ..., 2^(e-1)}` of powers of two. -/
def D (e : ℕ) : Finset ℕ := (Finset.range e).image (fun i => 2 ^ i)

/-- The bits of a block of length `e` with the odd step at position `j`
(in inverse order). -/
def blockBits (e j : ℕ) : List Bool :=
  List.replicate j false ++ true :: List.replicate (e - 1 - j) false

/-- A position word: block `k + 1` has its odd step at position `w k`. -/
def IsPosWord (a q : ℕ) (w : Fin q → ℕ) : Prop :=
  ∀ k : Fin q, w k < blockLen a ((k : ℕ) + 1)

/-- The inverse-order bits: two odd steps, then the `q` blocks. -/
noncomputable def wordBits (a q : ℕ) (w : Fin q → ℕ) : List Bool :=
  [true, true] ++
    (List.ofFn fun k : Fin q => blockBits (blockLen a ((k : ℕ) + 1)) (w k)).flatten

/-- The pure height `K*L - s` of a bit list with `K` odd bits and length `s`. -/
noncomputable def height (a : ℕ) (bits : List Bool) : ℝ :=
  (bits.count true : ℝ) * lg a - (bits.length : ℝ)

/-- One inverse step: `z ↦ 2z` for an even bit, `z ↦ (2z - c)/a` for an odd bit. -/
def invStep (a : ℕ) (c : ℤ) (b : Bool) (z : ℚ) : ℚ :=
  if b then (2 * z - c) / a else 2 * z

/-- The composition of the inverse steps of a bit list, first bit first. -/
def applyInv (a : ℕ) (c : ℤ) (bits : List Bool) (z : ℚ) : ℚ :=
  bits.foldl (fun z b => invStep a c b z) z

/-- The native block map `(2^e z - c d)/a`. -/
def blockMap (a : ℕ) (c : ℤ) (e d : ℕ) (z : ℚ) : ℚ :=
  (2 ^ e * z - c * d) / a

/-- The block facts for a block of length `e`. -/
def BlockFacts (a : ℕ) (c : ℤ) (e : ℕ) : Prop :=
  (∀ j < e, 2 ^ (e - 1 - j) ∈ D e ∧
      ∀ z : ℚ, applyInv a c (blockBits e j) z = blockMap a c e (2 ^ (e - 1 - j)) z) ∧
  (∀ d ∈ D e, ∃! j : ℕ, j < e ∧ d = 2 ^ (e - 1 - j)) ∧
  (∀ z : ℤ, ∀ d ∈ D e, ∀ d' ∈ D e,
      (∃ n : ℤ, blockMap a c e d (z : ℚ) = n) →
      (∃ n : ℤ, blockMap a c e d' (z : ℚ) = n) → d = d') ∧
  (∀ z : ℤ, ∀ d ∈ D e, ∀ n : ℤ, blockMap a c e d (z : ℚ) = n →
      (c = 1 → n = ⌊((2 ^ e * z : ℤ) : ℚ) / a⌋ ∧ 2 ^ e * z - a * n = d) ∧
      (c = -1 → n = ⌈((2 ^ e * z : ℤ) : ℚ) / a⌉ ∧ 2 ^ e * z - a * n = -d))

/-- A native positive realization of a bit list: positive integers
`x 0, ..., x length` linked by the inverse steps. -/
def IsRealization (a : ℕ) (c : ℤ) (bits : List Bool) (x : ℕ → ℤ) : Prop :=
  (∀ k ≤ bits.length, 0 < x k) ∧
    ∀ k < bits.length, (x (k + 1) : ℚ) = invStep a c (bits.getD k false) (x k)

/-- The forward map `T`. -/
def fwd (a : ℕ) (c : ℤ) (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (a * x + c) / 2

/-- A literal sub-record path: a positive `T`-orbit segment
`x 0, ..., x m = y`, `y ≥ 2`, with `x i < y` for `i < m`. -/
def IsSubRecordPath (a : ℕ) (c : ℤ) (m : ℕ) (x : ℕ → ℤ) : Prop :=
  (∀ i ≤ m, 0 < x i) ∧ (∀ i < m, fwd a c (x i) = x (i + 1)) ∧
    2 ≤ x m ∧ ∀ i < m, x i < x m

/-- The positive endpoint classes modulo `a^(q+2)`. -/
def endpointClasses (a : ℕ) (c : ℤ) (q : ℕ) : Set (ZMod (a ^ (q + 2))) :=
  {r | ∃ w : Fin q → ℕ, IsPosWord a q w ∧ ∃ x : ℕ → ℤ,
    IsRealization a c (wordBits a q w) x ∧ ((x 0 : ℤ) : ZMod (a ^ (q + 2))) = r}

/-- The statement of claim L7952. -/
def statement : Prop :=
  ∀ (a : ℕ) (c : ℤ), Odd a → 3 ≤ a → (c = 1 ∨ c = -1) → ∀ q : ℕ,
    (∀ w : Fin q → ℕ, IsPosWord a q w → ∀ n : ℕ, 1 ≤ n → n ≤ (wordBits a q w).length →
        0 < height a ((wordBits a q w).take n) ∧
          height a ((wordBits a q w).take n) < 3 * lg a - 2) ∧
    (∀ i : ℕ, 1 ≤ i → i ≤ q → BlockFacts a c (blockLen a i)) ∧
    (endpointClasses a c q).ncard = ∏ k : Fin q, blockLen a ((k : ℕ) + 1) ∧
    (c = 1 → ∀ w : Fin q → ℕ, IsPosWord a q w → ∀ x : ℕ → ℤ,
        IsRealization a c (wordBits a q w) x →
          IsSubRecordPath a c (wordBits a q w).length
            (fun i => x ((wordBits a q w).length - i))) ∧
    (a = 3 → (endpointClasses a c q).ncard = 2 ^ (⌊(q : ℝ) * lg a⌋₊ - q) ∧
      ((endpointClasses a c q).ncard : ℝ) / (3 : ℝ) ^ (q + 2) =
        (2 : ℝ) ^ (-(q : ℝ) - Int.fract ((q : ℝ) * lg a)) / 9)

end Collatz.L7952
