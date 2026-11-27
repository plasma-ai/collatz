/-
Collatz/G0Cycles/L120_AchievableSetParametrization/Statement.lean -- the
statement of claim L120 (achievable-set parametrization).

Wiki claim: wiki/theory/g0_cycles/L120_achievable_set_parametrization.
Statement field: Fix a rung (n, k) with D := 2^n - 3^k > 0. Words are cyclic parity
vectors s in {0,1}^n of shape (n, k) (k ones), normalized to
s[0] = 1; rho(s) is the affine constant of the shortcut map T over
s (T^n(x) = (3^k x + rho)/2^n for any x carrying s; fixed point
x_0 = rho/D). The BASE word is the mechanical (Sturmian) rung word
with 1-positions p_0 = 0 < p_1 < ... < p_{k-1}, p_t = floor(tn/k),
and MASSES M_t := 3^{k-1-t} 2^{p_t}. A displacement is an integer
vector u = (u_0, ..., u_{k-1}) with u_0 = 0; it is VALID iff the
shifted positions p_t + u_t are strictly increasing and lie in
[0, n-1]. Then: (1) BIJECTION -- the shape-(n, k) words with
s[0] = 1 are exactly the valid displacements of the base word;
(2) EVALUATION -- rho(s(u)) = sum_t M_t 2^{u_t}, an integer, with
every term integral (p_t + u_t >= 0); (3) REACHABILITY -- write a
word's BLOCK COMPOSITION as the vector of cyclic gaps
c = (c_0, ..., c_{k-1}) from each 1-position to the next (c_t >= 1,
sum_t c_t = n); a single BLOCK-MOVE transfers one even step from a
donor block with entry >= 2 to another block. Every valid
displacement is reached from the base word by a finite sequence of
single block-moves all of whose intermediate words are valid
shape-(n, k) words, the donor's entry holding >= 2 at each
step; hence the many-move achievable rho-set at the rung IS
{ sum_t M_t 2^{u_t} : u valid }; (4) SINGLE-MOVE MATCH -- moving
one even step from a later block to an earlier one shifts the
intermediate 1-positions up by 1 and rho by +S; the reverse move
shifts them down and rho by -S/2; S = the sum of M_t 2^{u_t} over
the shifted positions -- the prefix-sum shift algebra, of which
one-interval rotation shifts are the special case. [map: T
(cycle-equation side)]

Rendering notes:

* A rung is a pair `n k : ℕ` with `1 ≤ k` and `0 < (2:ℤ)^n - 3^k`;
  `D` is that integer. `1 ≤ k` is the statement's presupposition: the
  base word has a first 1-position `p_0 = 0`, the displacement an entry
  `u_0`, the words a letter 1 at `s[0]` (with `k = 0` the base word
  would be the all-zero word, not a normalized word, and the achievable
  set `{rho(0^n)} = {0}` would differ from the empty set of valid
  displacements). Words are `s : Fin n → Bool` (`true` is the letter 1);
  "shape (n, k), normalized to s[0] = 1" is `IsShapeWord`: exactly `k`
  indices carry `true`, and index 0 exists and carries `true`.
* `rho` is defined as the affine constant of the composite of the
  shortcut map's two branches over `s` (`stepT`, `wordMap`):
  `rho s = 2^n * wordMap s n 0`. The parenthetical of the statement is
  stated as part `rhoAffine`: the composite is `x ↦ (3^k x + rho)/2^n`
  on ℚ; every natural `x` carrying `s` (its `collatzT` parity vector,
  Core's `parityVec`, over the first `n` steps is `s`) has
  `T^n(x) = (3^k x + rho)/2^n`; and the composite's unique fixed point
  is `x_0 = rho/D`. `rho` is valued in ℚ, so "an integer" in (2) is a
  genuine assertion.
* The base word has 1-positions `basePos n k t = t * n / k` (ℕ
  division is the floor), masses `mass n k t = 3^(k-1-t) * 2^(p_t)`.
  A displacement is `u : Fin k → ℤ`; `pos u t = p_t + u_t`. "u_0 = 0"
  is `∃ h : 0 < k, u ⟨0, h⟩ = 0`: the entry `u_0` exists and vanishes.
  "[0, n-1]" is the integer interval `0 ≤ pos u t ≤ n - 1`.
* `s(u)` is `dispWord u`, the word whose `true` indices are the
  shifted positions. (1) is `Set.BijOn dispWord` from the valid
  displacements onto the normalized shape-(n, k) words.
* (2): `2^{u_t}` is the integer power `zpow` in ℚ; "every term
  integral (p_t + u_t >= 0)" is `0 ≤ pos u t` together with each
  `M_t 2^{u_t}` equal to an integer.
* (3): the block composition is `blocks u`, with the gap after the
  last 1-position closing the cycle at `n`; its parenthetical
  "(c_t >= 1, sum_t c_t = n)" is stated for every valid displacement.
  A single block-move is
  `IsBlockMove c c'`: blocks `i ≠ j`, donor entry `2 ≤ c i`, and
  `c' = blockMove c i j` (entry `i` lowered by 1, entry `j` raised by
  1). "Reached from the base word by a finite sequence of single
  block-moves" is a path `w 0 = 0` (the zero displacement is the base
  word), `w m = u`, consecutive block compositions related by a single
  block-move (the donor's `≥ 2` is checked at each step); "all of
  whose intermediate words are valid shape-(n, k) words" is concluded
  for every `w l`, `l ≤ m`, not assumed. The many-move achievable
  rho-set `achievable n k` is the set of `rho` of the words whose
  displacements are reached from the zero displacement by finitely
  many single block-moves (`Relation.ReflTransGen`, no validity
  premise on the moves), and the claim is its equality with
  `{ sum_t M_t 2^{u_t} : u valid }`.
* (4): the donor `i` and recipient `j` are block indices; "from a
  later block to an earlier one" is `j < i`, "the reverse move" is
  `i < j`. The post-move displacement is any `u'` whose block
  composition is the moved one; "the intermediate 1-positions" are the
  indices `t` with `min(i, j) < t ≤ max(i, j)` (the card's proof), and
  `S` is `shiftSum u a b`, the sum of `M_t 2^{u_t}` over
  `a < t ≤ b` at the current displacement `u`. The closing remark on
  one-interval rotation shifts is a commentary with no separate
  content.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L120

/-- One branch of the shortcut map `T` on ℚ: the odd branch
`x ↦ (3x + 1)/2` for the letter 1 (`true`), the even branch `x ↦ x/2`
for the letter 0. -/
def stepT (b : Bool) (x : ℚ) : ℚ :=
  if b then (3 * x + 1) / 2 else x / 2

/-- `wordMap s m`: the composite of the branches of `T` over the first
`m` letters `s 0, s 1, …` of the word `s` (letters past the end of the
word are not applied). -/
def wordMap {n : ℕ} (s : Fin n → Bool) : ℕ → ℚ → ℚ
  | 0, x => x
  | m + 1, x => if h : m < n then stepT (s ⟨m, h⟩) (wordMap s m x) else wordMap s m x

/-- `rho(s)`: the affine constant of `T` over the whole word,
`wordMap s n x = (3^k x + rho s)/2^n`, read off at `x = 0`. -/
def rho {n : ℕ} (s : Fin n → Bool) : ℚ :=
  2 ^ n * wordMap s n 0

/-- A word of shape `(n, k)` normalized to `s[0] = 1`: exactly `k`
ones, and the letter at index 0 is 1. -/
def IsShapeWord (n k : ℕ) (s : Fin n → Bool) : Prop :=
  (Finset.univ.filter fun i => s i = true).card = k ∧ ∃ h : 0 < n, s ⟨0, h⟩ = true

/-- The 1-positions `p_t = floor(t n / k)` of the mechanical (Sturmian)
base word. -/
def basePos (n k : ℕ) (t : Fin k) : ℕ :=
  t.val * n / k

/-- The masses `M_t = 3^(k-1-t) 2^(p_t)` of the base word. -/
def mass (n k : ℕ) (t : Fin k) : ℕ :=
  3 ^ (k - 1 - t.val) * 2 ^ basePos n k t

/-- The shifted positions `p_t + u_t` of a displacement `u`. -/
def pos (n k : ℕ) (u : Fin k → ℤ) (t : Fin k) : ℤ :=
  (basePos n k t : ℤ) + u t

/-- A VALID displacement: `u_0 = 0`, and the shifted positions are
strictly increasing and lie in `[0, n-1]`. -/
def IsValid (n k : ℕ) (u : Fin k → ℤ) : Prop :=
  (∃ h : 0 < k, u ⟨0, h⟩ = 0) ∧ StrictMono (pos n k u) ∧
    ∀ t, 0 ≤ pos n k u t ∧ pos n k u t ≤ (n : ℤ) - 1

/-- `s(u)`: the word of length `n` whose 1-positions are the shifted
positions `p_t + u_t`. -/
def dispWord (n k : ℕ) (u : Fin k → ℤ) : Fin n → Bool :=
  fun i => decide (∃ t : Fin k, pos n k u t = (i.val : ℤ))

/-- The block composition of `s(u)`: the cyclic gap from each
1-position to the next, the gap after the last one closing the cycle
at `n` (the next 1-position is `0 + n`). -/
def blocks (n k : ℕ) (u : Fin k → ℤ) (t : Fin k) : ℤ :=
  (if h : t.val + 1 < k then pos n k u ⟨t.val + 1, h⟩ else (n : ℤ)) - pos n k u t

/-- Transfer one even step from block `i` to block `j`: entry `i`
lowered by 1, entry `j` raised by 1. -/
def blockMove {k : ℕ} (c : Fin k → ℤ) (i j : Fin k) : Fin k → ℤ :=
  fun t => if t = i then c t - 1 else if t = j then c t + 1 else c t

/-- A single BLOCK-MOVE from composition `c` to `c'`: a donor block
`i` with entry `≥ 2` gives one even step to another block `j`. -/
def IsBlockMove {k : ℕ} (c c' : Fin k → ℤ) : Prop :=
  ∃ i j : Fin k, i ≠ j ∧ 2 ≤ c i ∧ c' = blockMove c i j

/-- The many-move achievable rho-set at the rung: `rho` of every word
whose displacement is reached from the base word (the zero
displacement) by finitely many single block-moves. -/
def achievable (n k : ℕ) : Set ℚ :=
  {r | ∃ u : Fin k → ℤ,
    Relation.ReflTransGen (fun a b => IsBlockMove (blocks n k a) (blocks n k b)) 0 u ∧
      r = rho (dispWord n k u)}

/-- `S`: the sum of `M_t 2^(u_t)` over the shifted positions
`a < t ≤ b`, at the displacement `u`. -/
def shiftSum (n k : ℕ) (u : Fin k → ℤ) (a b : Fin k) : ℚ :=
  ∑ t ∈ Finset.univ.filter (fun t => a < t ∧ t ≤ b), (mass n k t : ℚ) * 2 ^ u t

/-- The parenthetical of the statement: on every normalized
shape-(n, k) word the composite of `T` is `x ↦ (3^k x + rho)/2^n`;
`T^n(x) = (3^k x + rho)/2^n` for every natural `x` carrying the word;
the fixed point of the composite is `x_0 = rho/D`. -/
def rhoAffine (n k : ℕ) : Prop :=
  ∀ s : Fin n → Bool, IsShapeWord n k s →
    (∀ x : ℚ, wordMap s n x = (3 ^ k * x + rho s) / 2 ^ n) ∧
    (∀ x : ℕ, (∀ i : Fin n, parityVec x i.val = (s i).toNat) →
      ((collatzT^[n] x : ℕ) : ℚ) = (3 ^ k * (x : ℚ) + rho s) / 2 ^ n) ∧
    (∀ x : ℚ, wordMap s n x = x ↔ x = rho s / ((2 : ℚ) ^ n - 3 ^ k))

/-- (1) BIJECTION: `u ↦ s(u)` maps the valid displacements bijectively
onto the shape-(n, k) words with `s[0] = 1`. -/
def bijection (n k : ℕ) : Prop :=
  Set.BijOn (dispWord n k) {u | IsValid n k u} {s | IsShapeWord n k s}

/-- (2) EVALUATION: `rho(s(u)) = sum_t M_t 2^(u_t)`, an integer, every
term integral with `p_t + u_t ≥ 0`. -/
def evaluation (n k : ℕ) : Prop :=
  ∀ u : Fin k → ℤ, IsValid n k u →
    rho (dispWord n k u) = ∑ t, (mass n k t : ℚ) * 2 ^ u t ∧
    (∃ m : ℤ, rho (dispWord n k u) = m) ∧
    ∀ t, 0 ≤ pos n k u t ∧ ∃ m : ℤ, (mass n k t : ℚ) * 2 ^ u t = m

/-- (3) REACHABILITY: the block composition of a valid displacement
has entries `≥ 1` summing to `n`; every valid displacement is reached
from the base word by finitely many single block-moves through valid
shape-(n, k) words; and the many-move achievable rho-set is
`{ sum_t M_t 2^(u_t) : u valid }`. -/
def reachability (n k : ℕ) : Prop :=
  (∀ u : Fin k → ℤ, IsValid n k u →
    (∀ t, 1 ≤ blocks n k u t) ∧ ∑ t, blocks n k u t = n) ∧
  (∀ u : Fin k → ℤ, IsValid n k u →
    ∃ (m : ℕ) (w : ℕ → Fin k → ℤ), w 0 = 0 ∧ w m = u ∧
      (∀ l ≤ m, IsValid n k (w l) ∧ IsShapeWord n k (dispWord n k (w l))) ∧
      ∀ l < m, IsBlockMove (blocks n k (w l)) (blocks n k (w (l + 1)))) ∧
  achievable n k =
    {r | ∃ u : Fin k → ℤ, IsValid n k u ∧ r = ∑ t, (mass n k t : ℚ) * 2 ^ u t}

/-- (4) SINGLE-MOVE MATCH: a move from a later donor block `i` to an
earlier block `j` shifts the positions `j < t ≤ i` up by 1 and `rho` by
`+S`; a move from an earlier donor `i` to a later block `j` shifts the
positions `i < t ≤ j` down by 1 and `rho` by `-S/2`. -/
def singleMove (n k : ℕ) : Prop :=
  ∀ u : Fin k → ℤ, IsValid n k u → ∀ i j : Fin k, i ≠ j → 2 ≤ blocks n k u i →
    ∀ u' : Fin k → ℤ, blocks n k u' = blockMove (blocks n k u) i j →
      (j < i →
        (∀ t, u' t = if j < t ∧ t ≤ i then u t + 1 else u t) ∧
        rho (dispWord n k u') = rho (dispWord n k u) + shiftSum n k u j i) ∧
      (i < j →
        (∀ t, u' t = if i < t ∧ t ≤ j then u t - 1 else u t) ∧
        rho (dispWord n k u') = rho (dispWord n k u) - shiftSum n k u i j / 2)

/-- The full claim: at every rung with `k ≥ 1` and `D = 2^n - 3^k > 0`,
the affine reading of `rho`, the bijection, the mass evaluator,
block-move reachability with the achievable-set identity, and the
single-move shift algebra. -/
def statement : Prop :=
  ∀ n k : ℕ, 1 ≤ k → 0 < (2 : ℤ) ^ n - 3 ^ k →
    rhoAffine n k ∧ bijection n k ∧ evaluation n k ∧ reachability n k ∧ singleMove n k

end Collatz.L120
