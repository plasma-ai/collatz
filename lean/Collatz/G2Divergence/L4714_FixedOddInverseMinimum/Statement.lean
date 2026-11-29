/-
Collatz/G2Divergence/L4714_FixedOddInverseMinimum/Statement.lean -- the
statement of claim L4714 (inverse predecessors of a two-block history
need additional odd steps to descend).

Wiki claim: wiki/theory/g2_divergence/L4714_fixed_odd_inverse_minimum.
Statement field: Let a positive integer n realize a nonempty finite shortcut 3x+1
word made of blocks 110 and 1110, with k odd steps and endpoint y.
Compress its reverse path into exponents (2,1,...,1), d entries per
reversed block of depth d in {2,3}. For every j<=k, any integral
alternate inverse path of j odd steps I_e(v)=(2^e*v-1)/3, e>=1,
has accumulated exponent at least the original j-step reverse path.
If its values are positive, its j-th value is at least the original
j-th value and hence at least n. At a complete reverse-block boundary,
equal exponent totals force the original predecessor value. In
particular every positive ancestor m<n of y under the shortcut map
must use more than k odd steps before reaching y.

Rendering notes:

* The word is given by its block depths `bs` (nonempty, each depth 2
  or 3): block `110` is depth 2 and `1110` depth 3, and the word is
  `wordOf bs` with `true` the odd step. "`n` realizes the word" is
  `Realizes`: the parities of `n` and of its first `|w| - 1` shortcut
  iterates (`collatzT`, the corpus shortcut map) spell the word. `k`
  is the number of odd letters and `y` is the shortcut iterate of `n`
  after `|w|` steps, both passed as quantified equalities.
* The reverse path is compressed to exponents `revExps bs`: the blocks
  taken in reverse order, each reversed block of depth `d` giving
  `2, 1, ..., 1` (`d` entries, `blockExps`); `revExp bs i` is the
  `i`-th exponent. The original reverse path is `origVal y a`, with
  `origVal y a (i+1) = (2^(a i) * origVal y a i - 1) / 3`; the
  statement asserts that this division is exact for `i < k` and that
  the path ends at `n` after `k` steps, so it is the reverse path.
* An integral alternate inverse path of `j` odd steps is a pair
  `b : ℕ → ℕ`, `z : ℕ → ℤ` with `z 0 = y` and, for `i < j`,
  `1 ≤ b i` and `3 * z (i+1) = 2^(b i) * z i - 1`, that is
  `z (i+1) = (2^(b i) * z i - 1) / 3` exactly. Its accumulated exponent
  is `expTotal b j`, the sum of the first `j` exponents; the original's
  is `expTotal (revExp bs) j`.
* "If its values are positive" is `0 < z i` for all `i ≤ j`; the
  conclusion is that the original `j`-th value is at most `z j`, that
  `n` is at most the original `j`-th value, and so at most `z j`.
* "A complete reverse-block boundary" is `j = ((bs.reverse).take r).sum`
  for some `r ≤ bs.length`: the sum of the depths of the first `r`
  reversed blocks, `j = 0` and `j = k` included. "Equal exponent
  totals force the original predecessor value" is `z j = origVal y a j`;
  no positivity of the values is assumed there.
* The shortcut map is `collatzT` on positive integers. "Ancestor `m` of
  `y`" is `collatzT^[t] m = y` for some `t`, and the number of odd steps
  it uses is `oddSteps m t`, the number of odd values among
  `m, T m, ..., T^(t-1) m`. The conclusion is `k < oddSteps m t` for
  every positive `m < n` and every such `t`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L4714

/-- The word of one block of depth `d`: `d` odd steps and then an even
step (`110` for `d = 2`, `1110` for `d = 3`); `true` is an odd step. -/
def blockWord (d : ℕ) : List Bool := List.replicate d true ++ [false]

/-- The word made of the blocks of depths `bs`, in order. -/
def wordOf (bs : List ℕ) : List Bool := bs.flatMap blockWord

/-- `Realizes w x`: the parities of `x` and its shortcut iterates spell
the word `w` (`true` for odd). -/
def Realizes : List Bool → ℕ → Prop
  | [], _ => True
  | c :: w, x => (x % 2 = 1 ↔ c = true) ∧ Realizes w (collatzT x)

/-- The compressed reverse path of one forward block of depth `d`:
exponents `(2, 1, ..., 1)` with `d` entries. -/
def blockExps (d : ℕ) : List ℕ := 2 :: List.replicate (d - 1) 1

/-- The compressed reverse path of the word of blocks `bs`: the blocks in
reverse order, each contributing its `blockExps`. -/
def revExps (bs : List ℕ) : List ℕ := bs.reverse.flatMap blockExps

/-- The `i`-th exponent of the compressed reverse path. -/
def revExp (bs : List ℕ) (i : ℕ) : ℕ := (revExps bs).getD i 0

/-- The value after `i` inverse steps from `y` with exponents `a`:
`origVal y a (i+1) = I_(a i) (origVal y a i)`, `I_e v = (2^e v - 1)/3`
(integer division; exactness is part of the statement). -/
def origVal (y : ℤ) (a : ℕ → ℕ) : ℕ → ℤ
  | 0 => y
  | i + 1 => (2 ^ a i * origVal y a i - 1) / 3

/-- The accumulated exponent of the first `j` steps. -/
def expTotal (a : ℕ → ℕ) (j : ℕ) : ℕ := ∑ i ∈ Finset.range j, a i

/-- The number of odd steps among the first `t` shortcut steps from `m`. -/
def oddSteps : ℕ → ℕ → ℕ
  | _, 0 => 0
  | m, t + 1 => (if m % 2 = 1 then 1 else 0) + oddSteps (collatzT m) t

/-- The full claim; see the rendering notes. -/
def statement : Prop :=
  ∀ bs : List ℕ, bs ≠ [] → (∀ d ∈ bs, d = 2 ∨ d = 3) →
  ∀ n : ℕ, 0 < n → Realizes (wordOf bs) n →
  ∀ k : ℕ, k = (wordOf bs).count true →
  ∀ y : ℕ, y = collatzT^[(wordOf bs).length] n →
    ((∀ i < k, 3 * origVal y (revExp bs) (i + 1) =
        2 ^ revExp bs i * origVal y (revExp bs) i - 1) ∧
      origVal y (revExp bs) k = n) ∧
    (∀ j ≤ k, ∀ (b : ℕ → ℕ) (z : ℕ → ℤ), z 0 = y →
      (∀ i < j, 1 ≤ b i ∧ 3 * z (i + 1) = 2 ^ b i * z i - 1) →
      expTotal (revExp bs) j ≤ expTotal b j ∧
      ((∀ i ≤ j, 0 < z i) →
        origVal y (revExp bs) j ≤ z j ∧ (n : ℤ) ≤ origVal y (revExp bs) j ∧ (n : ℤ) ≤ z j) ∧
      ((∃ r ≤ bs.length, j = ((bs.reverse).take r).sum) →
        expTotal b j = expTotal (revExp bs) j → z j = origVal y (revExp bs) j)) ∧
    (∀ m t : ℕ, 0 < m → m < n → collatzT^[t] m = y → k < oddSteps m t)

end Collatz.L4714
