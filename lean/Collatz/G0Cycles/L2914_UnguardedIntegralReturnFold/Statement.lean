/-
Collatz/G0Cycles/L2914_UnguardedIntegralReturnFold/Statement.lean -- the
statement of claim L2914 (unguarded integral return fold).

Wiki claim: wiki/theory/g0_cycles/L2914_unguarded_integral_return_fold.
Statement field: Put b=2^H and J_H={h in Z:b<=h<2b, h=3 mod4,3h+1>=4b}.
Consider a primitive positive ordinary 3x+1 odd cycle whose literal
first returns to J_H, with all states below 4b, have words
P=(1,2), R=(1,3,1), V=(1,3,1,1). Expand each V into
A(w)=(9w+5)/8 followed by B(w)=(9w-5)/8 in w=(h+5)/8.
Let z be the greatest expanded vertex, n=#P+#R+2#V, c=#R,
and f the number of expanded vertices w>(8z+5)/9. Replacing
precisely those vertices by 3(w+1)/4 gives n distinct positive
integers whose successor ranks rotate by c. Their exact rows
are P,A,B,R,D,E as stated in the proof, with D(w)=(27w+24)/32
and E(w)=(27w+9)/32. No order guard on the source is assumed.
With P(w)=9w/8 and R(w)=(27w+7)/32, the folded cyclic word is a
concatenation of the tiles P,R,AB,DB,AEB, exactly f of them DB
or AEB. Let K and F be the physical odd period and total exponent
of the cycle, m its least odd state, and Delta'=z'-a', where a'
and z' are the least and greatest of those n integers. Then
K=2n+c, F=3n+2c, gcd(n,c)=gcd(F,K)=1, 9/22<c/n<1/2, m>=47 and
Delta'<2m/27. These clauses are unconditional.
If f<=18000000, then, conditional on L328's qualified logarithm
inequality, n<2^34 and K<5*2^33.

Rendering notes:

* The cycle is a sequence `x : ℕ → ℕ` of odd states with
  `x (i+1) = syracuse (x i)` (the ordinary odd-to-odd 3x+1 step
  `(3x+1)/2^{v2(3x+1)}`), of period `K > 0`, and primitive: `x` is
  injective on one period, so `K` is its exact odd period
  (`OddCycle`). Its states are odd natural numbers, hence positive
  integers. The step exponent of state `i` is
  `expo x i = v2(3 x_i + 1)`.
* `J_H` is the set `J H` of integers. The literal first return from a
  state `x_i` in `J_H` is the least `j > 0` with `x_(i+j)` in `J_H`
  (`retTime`, an `sInf`), and its word is the list of the exponents
  of the states `x_i, ..., x_(i+j-1)` (`retWord`). "Whose literal
  first returns to J_H, with all states below 4b, have words P, R, V"
  is `ReturnWords`: the cycle meets `J_H` (otherwise it has no
  returns and no expanded vertices), every state is below `4b`, and
  every first return from a state of the cycle in `J_H` has word
  `P`, `R` or `V`.
* The expanded vertices are listed in time order over the period
  `0 <= t < K` (`expanded`): a source `h = x_t` in `J_H` contributes
  `w = (h+5)/8`, followed by `A(w)` when its return word is `V`. The
  list is read cyclically, its last vertex followed by its first. All
  vertices are rationals; their integrality after the fold is a
  conclusion. `#P`, `#R`, `#V` count the sources in one period by
  return word (`countWord`), `n = #P + #R + 2#V` (`numVertices`) and
  `c = #R`.
* `z` is the greatest element of the expanded list (`List.max?`, read
  through `getD 0`; the list is nonempty), `f` counts the list's
  entries `w > (8z+5)/9` (`numHigh`), and the folded list replaces
  exactly those entries by `3(w+1)/4` in place (`folded`). `a'` and
  `z'` are its least and greatest entries and `Delta' = z' - a'`
  (`width`).
* "n distinct positive integers whose successor ranks rotate by c"
  is: the folded list has length `n`, its entries are positive
  integers and pairwise distinct (`List.Nodup`), and, with the rank of
  a value its number of strictly smaller entries, the rank of the
  cyclic successor of entry `i` is `(rank of entry i + c) mod n`.
* "Their exact rows are P,A,B,R,D,E": there is a cyclic label list
  `L` of length `n` over the six rows (`Row`) such that each folded
  entry's cyclic successor is the image of the entry under its label's
  row, as an exact rational equation. The proof's input-residue column
  is implied, since the entries are integers. The tiling clause is
  stated for the same `L`: some rotation of `L` is the concatenation
  of a list of tiles (`Tile`), of which exactly `f` are `DB` or `AEB`.
  "No order guard on the source is assumed" describes the hypotheses:
  `statement` assumes no ordering of the source.
* `K` is the period, `F` is `totalExpo x K`, the sum of the step
  exponents over one period, and `m` is `minState x`, the least state.
  The slope bounds `9/22 < c/n < 1/2` and `Delta' < 2m/27` are read in
  ℚ.
* "Conditional on L328's qualified logarithm inequality" is the
  hypothesis `Collatz.L328.measure`, the effective irrationality
  measure `EIM(14.3, 360, 1)` of `log2(3)` stated by claim L328.
-/
import Mathlib
import Collatz.Core
import Collatz.G1Tower.L328_Rhin87EffectiveMeasure.Statement

namespace Collatz.L2914

/-- `J_H = {h ∈ ℤ : b ≤ h < 2b, h ≡ 3 mod 4, 3h + 1 ≥ 4b}` with
`b = 2^H`. -/
def J (H : ℕ) : Set ℤ :=
  {h | 2 ^ H ≤ h ∧ h < 2 * 2 ^ H ∧ h % 4 = 3 ∧ 4 * 2 ^ H ≤ 3 * h + 1}

/-- A primitive positive ordinary 3x+1 odd cycle of odd period `K`:
odd states, each the Syracuse image of the previous one, repeating
with period `K` and pairwise distinct within one period. -/
structure OddCycle (x : ℕ → ℕ) (K : ℕ) : Prop where
  period_pos : 0 < K
  odd : ∀ i, Odd (x i)
  step : ∀ i, x (i + 1) = syracuse (x i)
  periodic : ∀ i, x (i + K) = x i
  primitive : ∀ i j, i < K → j < K → x i = x j → i = j

/-- The step exponent `e_i = v2(3 x_i + 1)` of state `i`. -/
def expo (x : ℕ → ℕ) (i : ℕ) : ℕ :=
  padicValNat 2 (3 * x i + 1)

/-- The literal first return time from state `i` to `J_H`: the least
`j > 0` with `x_(i+j) ∈ J_H`. -/
noncomputable def retTime (H : ℕ) (x : ℕ → ℕ) (i : ℕ) : ℕ :=
  sInf {j : ℕ | 0 < j ∧ (x (i + j) : ℤ) ∈ J H}

/-- The word of the literal first return from state `i`: the exponents
of the states `x_i, ..., x_(i+j-1)`, `j` the return time. -/
noncomputable def retWord (H : ℕ) (x : ℕ → ℕ) (i : ℕ) : List ℕ :=
  (List.range (retTime H x i)).map fun k => expo x (i + k)

/-- The return word `P = (1,2)`. -/
def wordP : List ℕ := [1, 2]

/-- The return word `R = (1,3,1)`. -/
def wordR : List ℕ := [1, 3, 1]

/-- The return word `V = (1,3,1,1)`. -/
def wordV : List ℕ := [1, 3, 1, 1]

/-- The cycle meets `J_H`, all its states are below `4b`, and every
literal first return from a state in `J_H` has word `P`, `R` or `V`. -/
def ReturnWords (H : ℕ) (x : ℕ → ℕ) : Prop :=
  (∃ i, (x i : ℤ) ∈ J H) ∧ (∀ i, x i < 4 * 2 ^ H) ∧
    ∀ i, (x i : ℤ) ∈ J H →
      retWord H x i = wordP ∨ retWord H x i = wordR ∨ retWord H x i = wordV

/-- The six exact rows. -/
inductive Row
  | P
  | A
  | B
  | R
  | D
  | E
  deriving DecidableEq

/-- The rows `P(w) = 9w/8`, `A(w) = (9w+5)/8`, `B(w) = (9w-5)/8`,
`R(w) = (27w+7)/32`, `D(w) = (27w+24)/32`, `E(w) = (27w+9)/32`. -/
def Row.apply : Row → ℚ → ℚ
  | .P, w => 9 * w / 8
  | .A, w => (9 * w + 5) / 8
  | .B, w => (9 * w - 5) / 8
  | .R, w => (27 * w + 7) / 32
  | .D, w => (27 * w + 24) / 32
  | .E, w => (27 * w + 9) / 32

/-- The five tiles. -/
inductive Tile
  | P
  | R
  | AB
  | DB
  | AEB
  deriving DecidableEq

/-- The row word of a tile. -/
def Tile.word : Tile → List Row
  | .P => [.P]
  | .R => [.R]
  | .AB => [.A, .B]
  | .DB => [.D, .B]
  | .AEB => [.A, .E, .B]

/-- The tiles `DB` and `AEB`. -/
def Tile.isFold : Tile → Bool
  | .DB => true
  | .AEB => true
  | _ => false

/-- The coordinate `w = (h+5)/8` of a source `h`. -/
def coord (h : ℕ) : ℚ :=
  ((h : ℚ) + 5) / 8

open Classical in
/-- The expanded vertices contributed at time `t`: `w = (x_t+5)/8` for
a source `x_t ∈ J_H`, followed by `A(w)` when its return word is `V`;
none otherwise. -/
noncomputable def block (H : ℕ) (x : ℕ → ℕ) (t : ℕ) : List ℚ :=
  if (x t : ℤ) ∈ J H then
    (if retWord H x t = wordV then [coord (x t), Row.A.apply (coord (x t))]
    else [coord (x t)])
  else []

/-- The expanded vertices of one period, in time order (a cyclic
list). -/
noncomputable def expanded (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : List ℚ :=
  (List.range K).flatMap (block H x)

open Classical in
/-- The number of sources in one period whose return word is `v`. -/
noncomputable def countWord (H : ℕ) (x : ℕ → ℕ) (K : ℕ) (v : List ℕ) : ℕ :=
  ((Finset.range K).filter fun t => (x t : ℤ) ∈ J H ∧ retWord H x t = v).card

/-- `n = #P + #R + 2#V`. -/
noncomputable def numVertices (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : ℕ :=
  countWord H x K wordP + countWord H x K wordR + 2 * countWord H x K wordV

/-- `z`, the greatest expanded vertex. -/
noncomputable def zTop (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : ℚ :=
  (expanded H x K).max?.getD 0

/-- `(8z+5)/9`. -/
def threshold (z : ℚ) : ℚ :=
  (8 * z + 5) / 9

/-- `f`, the number of expanded vertices `w > (8z+5)/9`. -/
noncomputable def numHigh (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : ℕ :=
  ((expanded H x K).filter fun w => threshold (zTop H x K) < w).length

/-- The fold: `w ↦ 3(w+1)/4` above `(8z+5)/9`, unchanged otherwise. -/
def foldVertex (z w : ℚ) : ℚ :=
  if threshold z < w then 3 * (w + 1) / 4 else w

/-- The folded cyclic list. -/
noncomputable def folded (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : List ℚ :=
  (expanded H x K).map (foldVertex (zTop H x K))

/-- The rank of a value in a list: its number of strictly smaller
entries. -/
def rank (l : List ℚ) (v : ℚ) : ℕ :=
  (l.filter fun y => y < v).length

/-- `F`, the total exponent of one period. -/
def totalExpo (x : ℕ → ℕ) (K : ℕ) : ℕ :=
  ∑ i ∈ Finset.range K, expo x i

/-- `m`, the least state. -/
noncomputable def minState (x : ℕ → ℕ) : ℕ :=
  sInf (Set.range x)

/-- `Delta' = z' - a'`, greatest minus least entry. -/
noncomputable def width (l : List ℚ) : ℚ :=
  l.max?.getD 0 - l.min?.getD 0

/-- "Replacing precisely those vertices by 3(w+1)/4 gives n distinct
positive integers whose successor ranks rotate by c." -/
def foldRotation (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : Prop :=
  (folded H x K).length = numVertices H x K ∧
    (∀ v ∈ folded H x K, ∃ k : ℕ, 0 < k ∧ v = k) ∧ (folded H x K).Nodup ∧
    ∀ i < numVertices H x K,
      rank (folded H x K) ((folded H x K).getD ((i + 1) % numVertices H x K) 0) =
        (rank (folded H x K) ((folded H x K).getD i 0) + countWord H x K wordR) %
          numVertices H x K

/-- "Their exact rows are P,A,B,R,D,E", and the folded cyclic word is a
concatenation of the tiles `P, R, AB, DB, AEB`, exactly `f` of them
`DB` or `AEB`. -/
def rowsTiles (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : Prop :=
  ∃ L : List Row, L.length = numVertices H x K ∧
    (∀ i < numVertices H x K,
      (folded H x K).getD ((i + 1) % numVertices H x K) 0 =
        (L.getD i Row.P).apply ((folded H x K).getD i 0)) ∧
    ∃ j : ℕ, ∃ T : List Tile, L.rotate j = (T.map Tile.word).flatten ∧
      (T.filter Tile.isFold).length = numHigh H x K

/-- `K = 2n + c`, `F = 3n + 2c`, `gcd(n,c) = gcd(F,K) = 1`,
`9/22 < c/n < 1/2`, `m ≥ 47` and `Delta' < 2m/27`. -/
def totals (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : Prop :=
  K = 2 * numVertices H x K + countWord H x K wordR ∧
    totalExpo x K = 3 * numVertices H x K + 2 * countWord H x K wordR ∧
    Nat.gcd (numVertices H x K) (countWord H x K wordR) = 1 ∧
    Nat.gcd (totalExpo x K) K = 1 ∧
    (9 / 22 : ℚ) < (countWord H x K wordR : ℚ) / numVertices H x K ∧
    (countWord H x K wordR : ℚ) / numVertices H x K < 1 / 2 ∧
    47 ≤ minState x ∧
    width (folded H x K) < 2 * (minState x : ℚ) / 27

/-- If `f ≤ 18000000`, then, conditional on L328's logarithm
inequality, `n < 2^34` and `K < 5 * 2^33`. -/
def boundedFold (H : ℕ) (x : ℕ → ℕ) (K : ℕ) : Prop :=
  numHigh H x K ≤ 18000000 → Collatz.L328.measure →
    numVertices H x K < 2 ^ 34 ∧ K < 5 * 2 ^ 33

/-- The full claim: for every `H` and every primitive positive
ordinary odd cycle whose first returns to `J_H` have words `P, R, V`,
the fold, its rows and tiles, the totals, and the bounded-fold period
bound. -/
def statement : Prop :=
  ∀ (H : ℕ) (x : ℕ → ℕ) (K : ℕ), OddCycle x K → ReturnWords H x →
    foldRotation H x K ∧ rowsTiles H x K ∧ totals H x K ∧ boundedFold H x K

end Collatz.L2914
