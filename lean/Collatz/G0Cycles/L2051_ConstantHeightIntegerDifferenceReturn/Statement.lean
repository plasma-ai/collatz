/-
Collatz/G0Cycles/L2051_ConstantHeightIntegerDifferenceReturn/Statement.lean
-- the statement of claim L2051 (constant-height integer-difference return).

Wiki claim: wiki/theory/g0_cycles/L2051_constant_height_integer_difference_return.
Statement field: For a positive-letter word w of length 2t and total 2a, with
D=2^a-3^t>0, put h_i=sum_(j<t)e_(i+j)-a with cyclic indices,
rho(v)=sum_(j<len(v))3^(len(v)-1-j)2^(sum_(l<j)v_l), and
x_i=rho(rot_i w)/(2^(2a)-3^(2t)). If |h_i|=H>=1, normalize its letters by
alpha_i=e_i+min(h_(i+1),0)-min(h_i,0). At its odd number k of
reversal blocks let lengths, totals and actual numerators be n_i,A_i,R_i.
Let B=2^H, M=2^a+3^t, g=gcd(D,B+1), p=gcd(M,B-1), G=gp,
L=(B^2-1)/G and T_i=2^(A_i-H). At block start j_i, label (X_i,Y_i)
as (x_(j_i),x_(j_i+t)) when h_(j_i)=H, and reverse the pair otherwise.
Then zeta_i=(X_i-Y_i)/(L T_i)>0 satisfies
2^(A_i+A_(i+1))zeta_(i+1)=3^(n_(i-1)+n_i)zeta_(i-1)+G R_i
and Y_i=(3^n_(i-1)zeta_(i-1)+T_i zeta_i)/G. Every source phase
and every zeta_i has the same reduced denominator. Thus one integral
zeta is equivalent to a full positive odd integer source; in that case
every zeta is a positive odd integer prime to 3. The denominator equality
persists after multiplication by any integer forcing.

Rendering notes:

* The word is `w : List ℕ` with `w.length = 2 * t`, `w.sum = 2 * a`,
  every letter `≥ 1` and `D > 0` read as `(3 : ℤ) ^ t < 2 ^ a`. The
  height `H` is a natural number with `1 ≤ H` and `|h_i| = H` for every
  index. `e_i` is `letter w i`, the letter at the cyclic index `i`
  (`i % w.length`), so every position `i : ℕ` is a phase and indices
  wrap around the word. `rho` is the card's prefix-sum display on a
  `List ℕ` (`v.getD l 0` is `v_l`), valued in `ℕ`; `x_i` is `source`,
  with `rot_i w = w.rotate i`, valued in `ℚ`.
* `alpha_i` is `normLetter` (an integer). A reversal is an index `i`
  with `h_i h_(i+1) < 0` (`IsReversal`, a sign change of the height);
  `k` is `numReversals`, the number of reversals among the indices
  `i < t`, and its oddness is the first conjunct of the conclusion.
* The reversal blocks are read off a reversal enumeration `r`: a
  strictly increasing `r : ℕ → ℕ` whose range is exactly the reversals
  `m ≥ r 0` (`IsReversalEnumeration`). The statement quantifies over
  every such `r`, so the blocks start at an arbitrary reversal. Block
  `i` consists of the letters at the positions `r i + 1, …, r (i+1)`:
  it starts immediately after the reversal `r i` and ends with the next
  reversal `r (i+1)`, and its start `j_i` is `r i + 1`. Its length `n_i`
  is `blockLen`, its normalized total `A_i` is `blockTotal` (an
  integer, the sum of `normLetter` over the block), and its actual
  numerator `R_i` is `blockNum`, the value of `rho` on the block's
  actual letters `e_(j_i), …, e_(j_i + n_i - 1)` (the letters of `w`,
  not the normalized ones). Block indices run over `ℕ`; the block
  sequence is periodic with period `k`, so the recurrence and the
  `Y_i` formula are stated for `i ≥ 1`, where `i - 1` is a block index,
  and cover every residue of `i` modulo `k`.
* `B = 2 ^ H`, `M = 2 ^ a + 3 ^ t`, `g = gcd(D, B + 1)`,
  `p = gcd(M, B - 1)`, `G = g p` is `convG` (a natural number, with
  `Int.gcd` over `ℤ`), `L = (B ^ 2 - 1) / G` is `convL` (a rational),
  and `T_i = 2 ^ (A_i - H)` is the integer power `2 ^ (blockTotal - H)`
  in `ℚ`. The labelled pair `(X_i, Y_i)` is `labelX`, `labelY` at the
  block start `j_i = r i + 1`, and `zeta_i` is `zeta`.
* "Every source phase and every zeta_i has the same reduced denominator"
  is `(source w t a i).den = (zeta r m).den` for every phase `i` and
  block index `m`. "One integral zeta is equivalent to a full positive
  odd integer source" is the biconditional between `∃ m, zeta r m ∈ ℤ`
  and "every `source w t a i` is a positive odd integer"; "every zeta is
  a positive odd integer prime to 3" is read for every block index.
  "Multiplication by any integer forcing" is multiplication of both the
  source phase and zeta by an arbitrary `d : ℤ` before taking the
  reduced denominator.
-/
import Mathlib

namespace Collatz.L2051

/-- `e_i`: the letter of `w` at the cyclic index `i`. -/
def letter (w : List ℕ) (i : ℕ) : ℕ := w.getD (i % w.length) 0

/-- `rho(v) = ∑_{j<len(v)} 3^(len(v)-1-j) 2^(∑_{l<j} v_l)`. -/
def rho (v : List ℕ) : ℕ :=
  ∑ j ∈ Finset.range v.length,
    3 ^ (v.length - 1 - j) * 2 ^ (∑ l ∈ Finset.range j, v.getD l 0)

/-- `x_i = rho(rot_i w) / (2^(2a) - 3^(2t))`. -/
def source (w : List ℕ) (t a i : ℕ) : ℚ :=
  (rho (w.rotate i) : ℚ) / ((2 : ℚ) ^ (2 * a) - 3 ^ (2 * t))

/-- `h_i = ∑_{j<t} e_(i+j) - a`. -/
def height (w : List ℕ) (t a i : ℕ) : ℤ :=
  (∑ l ∈ Finset.range t, (letter w (i + l) : ℤ)) - a

/-- The normalized letter `alpha_i = e_i + min(h_(i+1), 0) - min(h_i, 0)`. -/
def normLetter (w : List ℕ) (t a i : ℕ) : ℤ :=
  (letter w i : ℤ) + min (height w t a (i + 1)) 0 - min (height w t a i) 0

/-- A reversal: the height changes sign between `i` and `i + 1`. -/
abbrev IsReversal (w : List ℕ) (t a i : ℕ) : Prop :=
  height w t a i * height w t a (i + 1) < 0

/-- `k`: the number of reversals per half period. -/
def numReversals (w : List ℕ) (t a : ℕ) : ℕ :=
  ((Finset.range t).filter (fun i => IsReversal w t a i)).card

/-- `r` enumerates, strictly increasingly, exactly the reversals `m ≥ r 0`. -/
def IsReversalEnumeration (w : List ℕ) (t a : ℕ) (r : ℕ → ℕ) : Prop :=
  StrictMono r ∧ ∀ m, (∃ i, r i = m) ↔ (r 0 ≤ m ∧ IsReversal w t a m)

/-- `n_i`: the length of block `i`, which ends with the reversal `r (i+1)`. -/
def blockLen (r : ℕ → ℕ) (i : ℕ) : ℕ := r (i + 1) - r i

/-- `A_i`: the total of the normalized letters of block `i`, at the
positions `r i + 1, …, r (i+1)`. -/
def blockTotal (w : List ℕ) (t a : ℕ) (r : ℕ → ℕ) (i : ℕ) : ℤ :=
  ∑ m ∈ Finset.Ioc (r i) (r (i + 1)), normLetter w t a m

/-- `R_i`: `rho` of the actual letters of block `i`. -/
def blockNum (w : List ℕ) (r : ℕ → ℕ) (i : ℕ) : ℕ :=
  rho ((List.range (blockLen r i)).map fun l => letter w (r i + 1 + l))

/-- `X_i`: the first member of the labelled pair at the block start
`j_i = r i + 1`. -/
def labelX (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (i : ℕ) : ℚ :=
  if height w t a (r i + 1) = H then source w t a (r i + 1)
  else source w t a (r i + 1 + t)

/-- `Y_i`: the second member of the labelled pair. -/
def labelY (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (i : ℕ) : ℚ :=
  if height w t a (r i + 1) = H then source w t a (r i + 1 + t)
  else source w t a (r i + 1)

/-- `G = g p` with `g = gcd(D, B + 1)` and `p = gcd(M, B - 1)`. -/
def convG (t a H : ℕ) : ℕ :=
  Int.gcd ((2 : ℤ) ^ a - 3 ^ t) (2 ^ H + 1) * Int.gcd ((2 : ℤ) ^ a + 3 ^ t) (2 ^ H - 1)

/-- `L = (B^2 - 1) / G`. -/
def convL (t a H : ℕ) : ℚ := (((2 : ℚ) ^ H) ^ 2 - 1) / (convG t a H : ℚ)

/-- `zeta_i = (X_i - Y_i) / (L T_i)` with `T_i = 2^(A_i - H)`. -/
def zeta (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) (i : ℕ) : ℚ :=
  (labelX w t a H r i - labelY w t a H r i) /
    (convL t a H * (2 : ℚ) ^ (blockTotal w t a r i - (H : ℤ)))

/-- The conclusions on the block data of a reversal enumeration `r`. -/
def Returns (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) : Prop :=
  -- `zeta_i > 0`
  (∀ i, 0 < zeta w t a H r i) ∧
  -- `2^(A_i+A_(i+1)) zeta_(i+1) = 3^(n_(i-1)+n_i) zeta_(i-1) + G R_i`
  (∀ i, 1 ≤ i →
    (2 : ℚ) ^ (blockTotal w t a r i + blockTotal w t a r (i + 1)) * zeta w t a H r (i + 1) =
      (3 : ℚ) ^ (blockLen r (i - 1) + blockLen r i) * zeta w t a H r (i - 1) +
        (convG t a H : ℚ) * (blockNum w r i : ℚ)) ∧
  -- `Y_i = (3^n_(i-1) zeta_(i-1) + T_i zeta_i) / G`
  (∀ i, 1 ≤ i →
    labelY w t a H r i =
      ((3 : ℚ) ^ blockLen r (i - 1) * zeta w t a H r (i - 1) +
        (2 : ℚ) ^ (blockTotal w t a r i - (H : ℤ)) * zeta w t a H r i) / (convG t a H : ℚ)) ∧
  -- every source phase and every `zeta_i` has the same reduced denominator
  (∀ i m, (source w t a i).den = (zeta w t a H r m).den) ∧
  -- one integral `zeta` iff a full positive odd integer source
  ((∃ m, ∃ z : ℤ, zeta w t a H r m = z) ↔
    ∀ i, ∃ n : ℤ, 0 < n ∧ Odd n ∧ source w t a i = n) ∧
  -- in that case every `zeta` is a positive odd integer prime to 3
  ((∃ m, ∃ z : ℤ, zeta w t a H r m = z) →
    ∀ m, ∃ z : ℤ, zeta w t a H r m = z ∧ 0 < z ∧ Odd z ∧ ¬ (3 ∣ z)) ∧
  -- the denominator equality after multiplication by any integer forcing
  (∀ d : ℤ, ∀ i m, ((d : ℚ) * source w t a i).den = ((d : ℚ) * zeta w t a H r m).den)

/-- The full claim. -/
def statement : Prop :=
  ∀ (w : List ℕ) (t a H : ℕ), w.length = 2 * t → w.sum = 2 * a →
    (∀ e ∈ w, 1 ≤ e) → (3 : ℤ) ^ t < 2 ^ a → 1 ≤ H →
    (∀ i, |height w t a i| = H) →
    Odd (numReversals w t a) ∧
      ∀ r : ℕ → ℕ, IsReversalEnumeration w t a r → Returns w t a H r

end Collatz.L2051
