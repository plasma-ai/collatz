/-
Collatz/G2Divergence/L9390_ExpandingPoleGrammar/Statement.lean -- the
statement of claim L9390 (expanding pole returns and a paid zero
extension).

Wiki claim: wiki/theory/g2_divergence/L9390_expanding_pole_grammar.
Statement field: For the positive shortcut Collatz map, put P_3(s)=(27s-1,7s-1).
The word pair U/V=0101101101100101111/0111110110111010100 is literal
exactly on s=384265 mod 2^19, with return
R_0(s)=(3^12 s+194439)/2^19. The pair 1U/1V is literal exactly on
s=605702 mod 2^20, with return R_1(s)=(3^13 s+388878)/2^20.
Every infinite literal concatenation realized by one positive integer s
has both orbits tending to infinity, all odd runs of length at most five,
and at most four remaining output odd steps at every insertion.
For W=1110010101000010010, let s_0 be its least nonnegative compatible
initial parameter, where code r denotes R_r. Then s_0 is positive of
bit length 349, and W's first 18 and 19 blocks have the same least
initial parameter s_0 at binary precisions 350 and 369. The fixed
pair n=8s_0-1, m=7s_0-1, compared as (T^(t+3)(n),T^t(m)),
reads all 19 blocks with source above n. The next two-branch guard
fails; both whole orbits converge. This asserts no infinite ordinary
realization.

Rendering notes:

* The map is `tz` on ℤ: `tz x = x / 2` for even `x` and `(3x+1)/2` for
  odd `x` (`T`); on positive integers it is the positive shortcut map
  (`collatzT`), and the integer extension only matters for the
  nonnegative parameter `s = 0`, whose pole is `(-1, -1)`. A parameter
  `s` is a plain integer; `P_3(s)` is the pair `(27 * s - 1, 7 * s - 1)`.
* Parity words are `List Bool` (`true` = odd, the letter 1), written by
  `ofBits` from the card's digit strings; `U`/`V` are `wordU`/`wordV`
  and the paired block `1^r U / 1^r V` for a code letter `r : Bool`
  (`true` = the code 1, a prepended common odd step) is
  `blockX r / blockY r`. A code word, such as `W`, is a `List Bool` of
  code letters, and `wordX cs / wordY cs` concatenate its blocks.
* "Literal on `s`" for a word pair `wx / wy` is `LitPair s wx wy`: the
  orbit of the source `27 s - 1` has parity word `wx` and the orbit of
  the output `7 s - 1` has parity word `wy`, clock by clock from clock
  0 (`Lit`). The residue/return part is stated for both letters at
  once: `modulus r`, `residue r` and `retNum r` are the card's
  `2^19, 384265, 3^12 s + 194439` for `r = false` and
  `2^20, 605702, 3^13 s + 388878` for `r = true`, and the return
  `R_r(s)` is `retNum r s / modulus r`. "With return `R_r(s)`" is read
  as: on a literal `s` the numerator is divisible by the modulus and,
  after the block length many steps, the two orbits stand at the pole
  `P_3(R_r(s))`. The part is stated for every integer `s`.
* "Every infinite literal concatenation realized by one positive
  integer `s`" is a code sequence `c : ℕ → Bool` with `InfLit c s`:
  for every block index `k`, the two orbits of the pole, entered at
  clock `startPos c k` (the sum of the earlier block lengths), have
  parity words equal to the block `blockX (c k) / blockY (c k)`. Since
  each block returns to a pole, this is the same as every block being
  literal at the returned parameter. "Both orbits" are the orbits of
  `27 s - 1` and `7 s - 1`; "tending to infinity" is `Tendsto` to
  `atTop`; "odd runs of length at most five" is that no six
  consecutive clocks are all odd, for either orbit.
* "At most four remaining output odd steps at every insertion": an
  insertion is a clock at which the source orbit is even and the output
  orbit is odd; the output odd run starting there (the insertion step
  included, so the reading is the strongest one) has length at most
  four: the five clocks starting at an insertion are never all odd.
* `W` is the code word `ofBits "1110010101000010010"`; the first `k`
  blocks are `W.take k`, and "compatible with `W.take k`" is
  `Compat (W.take k) s`, the parity literal of the concatenated
  blocks. The least nonnegative compatible initial parameter is the
  least element (`IsLeast`) of `{s | 0 ≤ s ∧ Compat _ s}`. "Positive of
  bit length 349" is `0 < s_0` and `Nat.size s_0.toNat = 349`; the
  binary precisions 350 and 369 are the total lengths of the 18-block
  and 19-block words.
* The comparison pair reads `T^(t+3)(n)` against the source word and
  `T^t(m)` against the output word at every comparison clock
  `t < 369`; "source above `n`" is `n < T^j(n)` for every original
  clock `1 ≤ j ≤ 372` (the three initial steps and comparison clocks 0
  through 369). "The next two-branch guard fails" is that neither
  extension `W ++ [r]` (`r = false`, `r = true`) is compatible with
  `s_0`; this is exactly the failure of both centered guards, which are
  the residue conditions for the next block. "Both whole orbits
  converge" is that the orbits of `n` and `m` reach 1 (then the cycle
  `1 → 2 → 1`). The closing sentence of the card is a non-assertion and
  adds no conjunct.
-/
import Mathlib

namespace Collatz.L9390

/-- The positive shortcut map `T`, extended to ℤ: `x / 2` for even `x`,
`(3x+1)/2` for odd `x`. -/
def tz (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- The parity of an integer: `true` is odd. -/
def par (x : ℤ) : Bool :=
  decide (x % 2 = 1)

/-- The parity word written by a digit string (`'1'` is odd). -/
def ofBits (s : String) : List Bool :=
  s.toList.map (fun ch => ch == '1')

/-- The source word `U`. -/
def wordU : List Bool :=
  ofBits "0101101101100101111"

/-- The output word `V`. -/
def wordV : List Bool :=
  ofBits "0111110110111010100"

/-- The code letter `r` as a common prefix: `true` prepends one common
odd step. -/
def common (r : Bool) : List Bool :=
  if r then [true] else []

/-- The source word `1^r U` of the paired block of code `r`. -/
def blockX (r : Bool) : List Bool :=
  common r ++ wordU

/-- The output word `1^r V` of the paired block of code `r`. -/
def blockY (r : Bool) : List Bool :=
  common r ++ wordV

/-- The source word of a code word: the concatenation of its blocks. -/
def wordX (cs : List Bool) : List Bool :=
  (cs.map blockX).flatten

/-- The output word of a code word: the concatenation of its blocks. -/
def wordY (cs : List Bool) : List Bool :=
  (cs.map blockY).flatten

/-- The orbit of `z` has parity word `w`, from clock 0. -/
def Lit (z : ℤ) (w : List Bool) : Prop :=
  ∀ i, i < w.length → par (tz^[i] z) = w.getD i false

/-- The word pair `wx / wy` is literal on the parameter `s`: the orbit of
the source `27 s - 1` reads `wx` and the orbit of the output `7 s - 1`
reads `wy`. -/
def LitPair (s : ℤ) (wx wy : List Bool) : Prop :=
  Lit (27 * s - 1) wx ∧ Lit (7 * s - 1) wy

/-- The code word `cs` is compatible with the initial parameter `s`. -/
def Compat (cs : List Bool) (s : ℤ) : Prop :=
  LitPair s (wordX cs) (wordY cs)

/-- The modulus of the cylinder of the block of code `r`. -/
def modulus (r : Bool) : ℤ :=
  if r then 2 ^ 20 else 2 ^ 19

/-- The residue of the cylinder of the block of code `r`. -/
def residue (r : Bool) : ℤ :=
  if r then 605702 else 384265

/-- The numerator of the return `R_r`. -/
def retNum (r : Bool) (s : ℤ) : ℤ :=
  if r then 3 ^ 13 * s + 388878 else 3 ^ 12 * s + 194439

/-- The return `R_r(s)`. -/
def ret (r : Bool) (s : ℤ) : ℤ :=
  retNum r s / modulus r

/-- The start clock of block `k` of the infinite code sequence `c`. -/
def startPos (c : ℕ → Bool) (k : ℕ) : ℕ :=
  ∑ j ∈ Finset.range k, (blockX (c j)).length

/-- The infinite code sequence `c` is literal, block by block, on the
parameter `s`. -/
def InfLit (c : ℕ → Bool) (s : ℤ) : Prop :=
  ∀ k, Lit (tz^[startPos c k] (27 * s - 1)) (blockX (c k)) ∧
    Lit (tz^[startPos c k] (7 * s - 1)) (blockY (c k))

/-- The code word `W` of the fixed positive payment. -/
def wordW : List Bool :=
  ofBits "1110010101000010010"

/-- Claim L9390: the two cylinders and returns, the infinite
concatenations, and the fixed positive nineteen-block payment. -/
def statement : Prop :=
  (∀ (r : Bool) (s : ℤ),
    (LitPair s (blockX r) (blockY r) ↔ s % modulus r = residue r) ∧
    (LitPair s (blockX r) (blockY r) →
      modulus r ∣ retNum r s ∧
      tz^[(blockX r).length] (27 * s - 1) = 27 * ret r s - 1 ∧
      tz^[(blockY r).length] (7 * s - 1) = 7 * ret r s - 1)) ∧
  (∀ (c : ℕ → Bool) (s : ℤ), 0 < s → InfLit c s →
    Filter.Tendsto (fun t => tz^[t] (27 * s - 1)) Filter.atTop Filter.atTop ∧
    Filter.Tendsto (fun t => tz^[t] (7 * s - 1)) Filter.atTop Filter.atTop ∧
    (∀ t, ¬ ∀ i, i < 6 → par (tz^[t + i] (27 * s - 1)) = true) ∧
    (∀ t, ¬ ∀ i, i < 6 → par (tz^[t + i] (7 * s - 1)) = true) ∧
    (∀ t, par (tz^[t] (27 * s - 1)) = false → par (tz^[t] (7 * s - 1)) = true →
      ¬ ∀ i, i < 5 → par (tz^[t + i] (7 * s - 1)) = true)) ∧
  ∃ s₀ : ℤ,
    IsLeast {s : ℤ | 0 ≤ s ∧ Compat (wordW.take 18) s} s₀ ∧
    IsLeast {s : ℤ | 0 ≤ s ∧ Compat wordW s} s₀ ∧
    (wordX (wordW.take 18)).length = 350 ∧
    (wordX wordW).length = 369 ∧
    0 < s₀ ∧ Nat.size s₀.toNat = 349 ∧
    (∀ t, t < 369 →
      par (tz^[t + 3] (8 * s₀ - 1)) = (wordX wordW).getD t false ∧
      par (tz^[t] (7 * s₀ - 1)) = (wordY wordW).getD t false) ∧
    (∀ j, 1 ≤ j → j ≤ 372 → 8 * s₀ - 1 < tz^[j] (8 * s₀ - 1)) ∧
    (∀ r : Bool, ¬ Compat (wordW ++ [r]) s₀) ∧
    (∃ t, tz^[t] (8 * s₀ - 1) = 1) ∧
    (∃ t, tz^[t] (7 * s₀ - 1) = 1)

end Collatz.L9390
