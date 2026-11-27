/-
Collatz/G0Cycles/L869_FiniteRadixPathReduction/Statement.lean -- the
statement of claim L869 (finite radix path reduction).

Wiki claim: wiki/theory/g0_cycles/L869_finite_radix_path_reduction.
Statement field: Let W consist of nonempty finite words over {0,1,2},
written most significant digit first with no leading zero. For
w=d_(L-1)...d_0 put [w]=sum_(i=0)^(L-1) (d_i/2)(3/2)^i. Put an A edge
w -> w1, and an H edge w -> v whenever v is a word of length at most L
with [v]=[w]/2. Such v is unique when it exists, and H is computed
by the three-carry rule in the proof. If [w] is noninteger, put
s=-nu_2([w]) and R=L-s. Then R is a nonnegative integer, A leaves
R unchanged, and H lowers R by at least one. For every integer
M>=0, every path starting at such w with at most M consecutive
A edges has at most (M+1)R+M edges. Every infinite path with a
finite bound on consecutive A edges therefore consists entirely
of integer values and follows the actual shortcut Collatz map.
Every finite directed cycle in W has integer values and actual
shortcut parity; conversely the canonical rational-base words of
every positive shortcut Collatz cycle form such a directed cycle.

Rendering notes:

* Words are `List ℕ`, most significant digit first; `W` is `IsWord`
  (nonempty, every digit `< 3`, head digit nonzero). `[w]` is
  `wordVal`, the displayed sum with `d_i` the digit `i` places from the
  least significant end (`w.reverse.getD i 0`), read in ℚ.
* The A edge is `AEdge w (w ++ [1])` for `w` in `W`; the H edge
  `HEdge w v` asks `v` in `W`, `v.length ≤ w.length` and
  `[v] = [w]/2`. `Edge` is either kind; the two kinds never share an
  endpoint pair (the A target is one digit longer).
* "Such v is unique when it exists" is `hUnique`. "H is computed by the
  three-carry rule in the proof" is `hCarryRule`: the H targets of `w`
  are exactly the output of `halve`, which renders the proof's rule
  (3): starting with carry `0`, read the digits from the least
  significant end, emit `b ≡ 2a - c (mod 3)` with `0 ≤ b ≤ 2` and pass
  the carry `(2c + 2b - a)/3`; accept exactly when the final carry is
  `0`, then remove leading zeros. In `carryStep` the residue
  `2a - c mod 3` is written `(2a + 2c) % 3` (`2c ≡ -c`), and the
  numerator `2c + 2b - a` is a nonnegative multiple of three for every
  digit and carry in `{0,1,2}` (the proof's table), so ℕ arithmetic is
  exact there.
* "Noninteger" is `¬ IsIntVal`; `s = -ν₂([w])` is `sExp` with
  `padicValRat 2` the signed 2-adic valuation, and `R = L - s` is
  `rankR`, an integer by type. "A leaves R unchanged" and "H lowers R
  by at least one" are stated at noninteger `w` together with the fact
  that the target is again noninteger, so that its `R` is the defined
  quantity (`aKeepsRank`, `hLowersRank`).
* A path of `n` edges is `p : ℕ → List ℕ` with
  `Edge (p i) (p (i + 1))` for `i < n` (`IsPath`); "starting at such w"
  is `p 0 = w` with `w` in `W` and `[w]` noninteger. "At most M
  consecutive A edges" is `ClimbBounded`: every window of `M + 1`
  consecutive edges of the path contains an edge that is not an A edge.
  The bound `(M+1)R+M` is read in ℤ.
* An infinite path is `∀ i, Edge (p i) (p (i + 1))`, with "a finite bound
  on consecutive A edges" the existence of one `M` for which every
  window of `M + 1` consecutive edges contains a non-A edge. "Integer
  values and follows the actual shortcut Collatz map" is
  `ShortcutStep` at every edge: the source value is a natural number
  `m`, the target value is `collatzT m`, and the edge is an A edge
  exactly when `m` is odd (the actual parity).
* A finite directed cycle is a closed path: `0 < n`, `IsPath p n` and
  `p n = p 0`; the conclusion is `ShortcutStep` at each of its `n`
  edges, which covers every vertex.
* The canonical word of `n ≥ 0` is `rep n`, the proof's procedure
  `2n = 3q + d` (digit `d` appended at the least significant end, then
  `rep q`), with `rep 0` empty. A positive shortcut Collatz cycle is
  `x : ℕ → ℕ` with `0 < n`, `0 < x i` and `x (i + 1) = collatzT (x i)`
  for `i < n`, and `x n = x 0`. The conclusion records that each `rep (x i)`
  lies in `W` with value `x i`, and that `i ↦ rep (x i)` is a closed
  path of `n` edges.
-/
import Collatz.Core
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.List.GetD

namespace Collatz.L869

/-- `W`: nonempty finite words over {0,1,2}, most significant digit
first, with no leading zero. -/
def IsWord (w : List ℕ) : Prop :=
  w ≠ [] ∧ (∀ d ∈ w, d < 3) ∧ w.headI ≠ 0

/-- `[w] = ∑_{i<L} (d_i/2)(3/2)^i`, with `d_i` the digit `i` places
from the least significant end. -/
def wordVal (w : List ℕ) : ℚ :=
  ∑ i ∈ Finset.range w.length, ((w.reverse.getD i 0 : ℕ) : ℚ) / 2 * (3 / 2) ^ i

/-- The A edge `w -> w1`. -/
def AEdge (w v : List ℕ) : Prop :=
  IsWord w ∧ v = w ++ [1]

/-- The H edge `w -> v`: `v` is a word of length at most `L` with
`[v] = [w]/2`. -/
def HEdge (w v : List ℕ) : Prop :=
  IsWord w ∧ IsWord v ∧ v.length ≤ w.length ∧ wordVal v = wordVal w / 2

/-- An edge of the word graph: an A edge or an H edge. -/
def Edge (w v : List ℕ) : Prop :=
  AEdge w v ∨ HEdge w v

/-- One step of the three-carry rule (3): from carry `c` and input
digit `a`, the output digit `b ≡ 2a - c (mod 3)` in `{0,1,2}` and the
next carry `(2c + 2b - a)/3`. -/
def carryStep (c a : ℕ) : ℕ × ℕ :=
  ((2 * a + 2 * c) % 3, (2 * c + 2 * ((2 * a + 2 * c) % 3) - a) / 3)

/-- The carry run over digits listed least significant first: the
output digits (least significant first) and the terminal carry. -/
def halveRun : ℕ → List ℕ → List ℕ × ℕ
  | c, [] => ([], c)
  | c, a :: t =>
    ((carryStep c a).1 :: (halveRun (carryStep c a).2 t).1,
      (halveRun (carryStep c a).2 t).2)

/-- The partial halving rule: run the carries from the least
significant digit with carry `0`, accept exactly when the terminal
carry is `0`, and remove leading zeros from the output. -/
def halve (w : List ℕ) : Option (List ℕ) :=
  if (halveRun 0 w.reverse).2 = 0 then
    some (((halveRun 0 w.reverse).1.reverse).dropWhile (· == 0))
  else none

/-- `x` is an integer. -/
def IsIntVal (x : ℚ) : Prop :=
  ∃ z : ℤ, x = z

/-- `s = -ν₂([w])`. -/
def sExp (w : List ℕ) : ℤ :=
  -padicValRat 2 (wordVal w)

/-- `R = L - s`. -/
def rankR (w : List ℕ) : ℤ :=
  w.length - sExp w

/-- `p` traces a path of `n` edges `p 0 -> p 1 -> ... -> p n`. -/
def IsPath (p : ℕ → List ℕ) (n : ℕ) : Prop :=
  ∀ i < n, Edge (p i) (p (i + 1))

/-- The path `p` of `n` edges has at most `M` consecutive A edges:
every window of `M + 1` consecutive edges holds a non-A edge. -/
def ClimbBounded (M : ℕ) (p : ℕ → List ℕ) (n : ℕ) : Prop :=
  ∀ i, i + M + 1 ≤ n → ∃ j, i ≤ j ∧ j ≤ i + M ∧ ¬ AEdge (p j) (p (j + 1))

/-- The edge `w -> v` has integer values and follows the actual
shortcut map: `[w] = m`, `[v] = T(m)`, and the edge is an A edge
exactly when `m` is odd. -/
def ShortcutStep (w v : List ℕ) : Prop :=
  ∃ m : ℕ, wordVal w = m ∧ wordVal v = collatzT m ∧ (AEdge w v ↔ m % 2 = 1)

/-- The canonical word of `n`: write `2n = 3q + d`, record `d` as the
least significant digit and continue with `q`; `rep 0` is empty. -/
def rep (n : ℕ) : List ℕ :=
  if _h : n = 0 then [] else rep (2 * n / 3) ++ [2 * n % 3]
decreasing_by omega

/-- "Such v is unique when it exists". -/
def hUnique : Prop :=
  ∀ w v v' : List ℕ, HEdge w v → HEdge w v' → v = v'

/-- "H is computed by the three-carry rule in the proof". -/
def hCarryRule : Prop :=
  ∀ w : List ℕ, IsWord w → ∀ v : List ℕ, HEdge w v ↔ halve w = some v

/-- "If [w] is noninteger ... R is a nonnegative integer". -/
def rankNonneg : Prop :=
  ∀ w : List ℕ, IsWord w → ¬ IsIntVal (wordVal w) → 0 ≤ rankR w

/-- "A leaves R unchanged". -/
def aKeepsRank : Prop :=
  ∀ w : List ℕ, IsWord w → ¬ IsIntVal (wordVal w) →
    ¬ IsIntVal (wordVal (w ++ [1])) ∧ rankR (w ++ [1]) = rankR w

/-- "H lowers R by at least one". -/
def hLowersRank : Prop :=
  ∀ w v : List ℕ, HEdge w v → ¬ IsIntVal (wordVal w) →
    ¬ IsIntVal (wordVal v) ∧ rankR v ≤ rankR w - 1

/-- "For every integer M>=0, every path starting at such w with at most
M consecutive A edges has at most (M+1)R+M edges". -/
def fractionalPathBound : Prop :=
  ∀ M : ℕ, ∀ w : List ℕ, IsWord w → ¬ IsIntVal (wordVal w) →
    ∀ (p : ℕ → List ℕ) (n : ℕ), p 0 = w → IsPath p n → ClimbBounded M p n →
      (n : ℤ) ≤ (M + 1) * rankR w + M

/-- "Every infinite path with a finite bound on consecutive A edges
therefore consists entirely of integer values and follows the actual
shortcut Collatz map". -/
def infinitePathsInteger : Prop :=
  ∀ p : ℕ → List ℕ, (∀ i, Edge (p i) (p (i + 1))) →
    (∃ M : ℕ, ∀ i, ∃ j, i ≤ j ∧ j ≤ i + M ∧ ¬ AEdge (p j) (p (j + 1))) →
    ∀ i, ShortcutStep (p i) (p (i + 1))

/-- "Every finite directed cycle in W has integer values and actual
shortcut parity". -/
def cyclesInteger : Prop :=
  ∀ (p : ℕ → List ℕ) (n : ℕ), 0 < n → IsPath p n → p n = p 0 →
    ∀ i < n, ShortcutStep (p i) (p (i + 1))

/-- "Conversely the canonical rational-base words of every positive
shortcut Collatz cycle form such a directed cycle". -/
def cyclesRepresented : Prop :=
  ∀ (x : ℕ → ℕ) (n : ℕ), 0 < n →
    (∀ i < n, 0 < x i ∧ x (i + 1) = collatzT (x i)) → x n = x 0 →
    (∀ i ≤ n, IsWord (rep (x i)) ∧ wordVal (rep (x i)) = x i) ∧
      IsPath (fun i => rep (x i)) n ∧ rep (x n) = rep (x 0)

/-- The full claim: uniqueness and the carry rule for H edges, the
fractional rank and its edge behaviour, the fractional path bound, the
integer legality of bounded-climb infinite paths and of cycles, and the
representation of every positive shortcut cycle. -/
def statement : Prop :=
  hUnique ∧ hCarryRule ∧ rankNonneg ∧ aKeepsRank ∧ hLowersRank ∧
    fractionalPathBound ∧ infinitePathsInteger ∧ cyclesInteger ∧ cyclesRepresented

end Collatz.L869
