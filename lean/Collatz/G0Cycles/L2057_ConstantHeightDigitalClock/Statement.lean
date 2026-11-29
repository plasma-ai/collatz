/-
Collatz/G0Cycles/L2057_ConstantHeightDigitalClock/Statement.lean
-- the statement of claim L2057 (constant-height digital clock).

Wiki claim: wiki/theory/g0_cycles/L2057_constant_height_digital_clock.
Statement field: Use L2051's source of a positive word of length 2t and total 2a,
with constant nonzero half-discrepancy magnitude H>=1 and odd reversal count k.
Write B=2^H, c=B-1, U=X-BY, S=X+BY, W=c-U; X,Y are its oriented
antipodal ordinary values. A block consists of n-1 positive normal letters
and one reversal rho>=H+1; put A=sum letters and R=rho(word), with rho
the affine word numerator. Then U_next=(cR-3^n U)/2^A and
S_next=(3^n S+(B+1)R)/2^A, with 0<R<2^(A-H-n)3^n.
If m normal ones precede the next normal letter >=2 or reversal, v2(W)=m+1.
An integral ordinary source therefore has |W|>=2^(m+1) and t+kH<=a<2t.
For one anchor per block, W_next=mu+lambda W with lambda<0;
an odd cyclic list of nonzero anchor values has an equal-sign edge,
whose endpoint has the sign of mu and magnitude less than |mu|.
If every mu>0, such an edge is positive to positive.

Rendering notes:

* The setting is L2051's: `w : List ℕ` with `w.length = 2 * t`,
  `w.sum = 2 * a`, every letter `≥ 1`, `D > 0` read as
  `(3 : ℤ) ^ t < 2 ^ a`, `1 ≤ H` and `|h_i| = H` for every phase `i`,
  with the L2051 definitions `source`, `height`, `normLetter`,
  `IsReversal`, `numReversals`, `IsReversalEnumeration` and the block
  data `blockLen` (`n`), `blockTotal` (`A`, the sum of the normalized
  letters of the block) and `blockNum` (`R`, `rho` of the actual
  letters). The odd reversal count `k = numReversals w t a` is the
  first conjunct of the conclusion, as in L2051.
* The oriented antipodal pair at phase `j` is `(oriX j, oriY j)`:
  `X` is the member of `{x_j, x_(j+t)}` of height `H`, so that
  `labelX r i = oriX (r i + 1)` and `labelY r i = oriY (r i + 1)` are
  L2051's labelled pair at the start of block `i`. `B = 2 ^ H`,
  `c = B - 1`, and `bigU`, `bigS`, `bigW` are `U = X - B Y`,
  `S = X + B Y`, `W = c - U` at a phase, valued in `ℚ`.
* The block part quantifies over every reversal enumeration `r` and
  every block `i` (so over every block start, `X, Y` being the pair at
  `r i + 1` and the "next" ones the pair at `r (i + 1) + 1`). "A block
  consists of n-1 positive normal letters and one reversal rho >= H+1"
  is: the positions `r i + 1, …, r (i+1) - 1` are not reversals and
  have normalized letter `≥ 1`, and the last position `r (i+1)` is a
  reversal with normalized letter `≥ H + 1`. `A` is `blockTotal` and
  the exponent `2 ^ A` is the integer power in `ℚ`; `n` is `blockLen`;
  `R` is `blockNum`. The bound `0 < R < 2^(A-H-n) 3^n` is stated with
  the integer power `2 ^ (A - H - n)`.
* The valuation part is stated at every phase `i`: "`m` normal ones
  precede the next normal letter `≥ 2` or reversal" is that the
  positions `i, …, i + m - 1` are not reversals with normalized letter
  `1`, and the position `i + m` is a reversal or has normalized letter
  `≥ 2`. `v2(W) = m + 1` is `padicValRat 2 W = m + 1` together with
  `W ≠ 0` (so that the valuation is not the junk value of `0`).
  "An integral ordinary source" is `∀ j, ∃ z : ℤ, source w t a j = z`;
  under it `|W| ≥ 2 ^ (m + 1)` and `t + k H ≤ a < 2 t` (with `k` as
  above) are stated.
* The anchor part quantifies over every reversal enumeration `r` and
  every choice of one anchor `p i` per block, the block `i` being the
  positions `r i + 1, …, r (i+1)` (`r i < p i ≤ r (i+1)`), chosen
  cyclically, i.e. the anchor list is `k`-periodic in the sense that
  `p (i + k) = p i + t` (the block structure and the oriented pair are
  `t`-periodic, so the anchor values `W (p i)` are `k`-periodic: this
  is the odd cyclic list). The affine coefficients `mu`, `lambda` of
  the segment from the anchor `p i` to the next one are `segMu`,
  `segLam`: the composites over the letters `p i, …, p (i+1) - 1` of
  the one-letter maps `W ↦ c (2^α - 2) / 2^α + (3 / 2^α) W` (normal
  letter) and `W ↦ c (2^α + 2) / 2^α - (3 / 2^α) W` (reversal), with
  `α` the normalized letter (`stepMu`, `stepLam`). The statement is
  that `lambda < 0` and `W_next = mu + lambda W`; that the cyclic list
  has an equal-sign edge `i < k` (`0 < W_i W_(i+1)`; the anchor values
  are automatically nonzero by the valuation part, so no hypothesis is
  needed); that at every equal-sign edge the endpoint has the sign of
  `mu` (`0 < W_(i+1) mu`) and `|W_(i+1)| < |mu|`; and that if every
  `mu_i > 0` then every equal-sign edge is positive to positive.
-/
import Collatz.G0Cycles.L2051_ConstantHeightIntegerDifferenceReturn.Statement

namespace Collatz.L2057

open Collatz.L2051

/-- `X`: the member of the antipodal pair `x_j, x_(j+t)` of height `H`. -/
def oriX (w : List ℕ) (t a H j : ℕ) : ℚ :=
  if height w t a j = H then source w t a j else source w t a (j + t)

/-- `Y`: the other member of the antipodal pair. -/
def oriY (w : List ℕ) (t a H j : ℕ) : ℚ :=
  if height w t a j = H then source w t a (j + t) else source w t a j

/-- `U = X - B Y` with `B = 2^H`. -/
def bigU (w : List ℕ) (t a H j : ℕ) : ℚ :=
  oriX w t a H j - (2 : ℚ) ^ H * oriY w t a H j

/-- `S = X + B Y`. -/
def bigS (w : List ℕ) (t a H j : ℕ) : ℚ :=
  oriX w t a H j + (2 : ℚ) ^ H * oriY w t a H j

/-- `W = c - U` with `c = B - 1`. -/
def bigW (w : List ℕ) (t a H j : ℕ) : ℚ :=
  ((2 : ℚ) ^ H - 1) - bigU w t a H j

/-- The constant of the one-letter affine map of `W` at the phase `j`. -/
def stepMu (w : List ℕ) (t a H j : ℕ) : ℚ :=
  if IsReversal w t a j
  then ((2 : ℚ) ^ H - 1) * ((2 : ℚ) ^ normLetter w t a j + 2) / (2 : ℚ) ^ normLetter w t a j
  else ((2 : ℚ) ^ H - 1) * ((2 : ℚ) ^ normLetter w t a j - 2) / (2 : ℚ) ^ normLetter w t a j

/-- The slope of the one-letter affine map of `W` at the phase `j`. -/
def stepLam (w : List ℕ) (t a j : ℕ) : ℚ :=
  if IsReversal w t a j then -3 / (2 : ℚ) ^ normLetter w t a j
  else 3 / (2 : ℚ) ^ normLetter w t a j

/-- `mu` of the composite of the `n` letter maps starting at the phase `p`. -/
def segMu (w : List ℕ) (t a H p : ℕ) : ℕ → ℚ
  | 0 => 0
  | n + 1 => stepMu w t a H (p + n) + stepLam w t a (p + n) * segMu w t a H p n

/-- `lambda` of the composite of the `n` letter maps starting at the phase `p`. -/
def segLam (w : List ℕ) (t a p : ℕ) : ℕ → ℚ
  | 0 => 1
  | n + 1 => stepLam w t a (p + n) * segLam w t a p n

/-- The conclusions on the block data of a reversal enumeration `r`. -/
def Blocks (w : List ℕ) (t a H : ℕ) (r : ℕ → ℕ) : Prop :=
  ∀ i,
    -- the block: `n - 1` positive normal letters and one reversal `≥ H + 1`
    (∀ l, r i < l → l < r (i + 1) → ¬ IsReversal w t a l ∧ 1 ≤ normLetter w t a l) ∧
    IsReversal w t a (r (i + 1)) ∧ (H : ℤ) + 1 ≤ normLetter w t a (r (i + 1)) ∧
    -- `U_next = (c R - 3^n U) / 2^A`
    bigU w t a H (r (i + 1) + 1) =
      (((2 : ℚ) ^ H - 1) * (blockNum w r i : ℚ) -
        (3 : ℚ) ^ blockLen r i * bigU w t a H (r i + 1)) / (2 : ℚ) ^ blockTotal w t a r i ∧
    -- `S_next = (3^n S + (B + 1) R) / 2^A`
    bigS w t a H (r (i + 1) + 1) =
      ((3 : ℚ) ^ blockLen r i * bigS w t a H (r i + 1) +
        ((2 : ℚ) ^ H + 1) * (blockNum w r i : ℚ)) / (2 : ℚ) ^ blockTotal w t a r i ∧
    -- `0 < R < 2^(A-H-n) 3^n`
    0 < (blockNum w r i : ℚ) ∧
    (blockNum w r i : ℚ) <
      (2 : ℚ) ^ (blockTotal w t a r i - (H : ℤ) - (blockLen r i : ℤ)) * (3 : ℚ) ^ blockLen r i

/-- The conclusions on the anchors `p`. -/
def Anchors (w : List ℕ) (t a H : ℕ) (p : ℕ → ℕ) : Prop :=
  -- `W_next = mu + lambda W` with `lambda < 0`
  (∀ i, segLam w t a (p i) (p (i + 1) - p i) < 0 ∧
    bigW w t a H (p (i + 1)) =
      segMu w t a H (p i) (p (i + 1) - p i) +
        segLam w t a (p i) (p (i + 1) - p i) * bigW w t a H (p i)) ∧
  -- the odd cyclic list has an equal-sign edge
  (∃ i, i < numReversals w t a ∧ 0 < bigW w t a H (p i) * bigW w t a H (p (i + 1))) ∧
  -- its endpoint has the sign of `mu` and magnitude less than `|mu|`
  (∀ i, 0 < bigW w t a H (p i) * bigW w t a H (p (i + 1)) →
    0 < bigW w t a H (p (i + 1)) * segMu w t a H (p i) (p (i + 1) - p i) ∧
    |bigW w t a H (p (i + 1))| < |segMu w t a H (p i) (p (i + 1) - p i)|) ∧
  -- if every `mu > 0`, an equal-sign edge is positive to positive
  ((∀ i, 0 < segMu w t a H (p i) (p (i + 1) - p i)) →
    ∀ i, 0 < bigW w t a H (p i) * bigW w t a H (p (i + 1)) →
      0 < bigW w t a H (p i) ∧ 0 < bigW w t a H (p (i + 1)))

/-- The full claim. -/
def statement : Prop :=
  ∀ (w : List ℕ) (t a H : ℕ), w.length = 2 * t → w.sum = 2 * a →
    (∀ e ∈ w, 1 ≤ e) → (3 : ℤ) ^ t < 2 ^ a → 1 ≤ H →
    (∀ i, |height w t a i| = H) →
    -- the odd reversal count `k`
    Odd (numReversals w t a) ∧
    -- the exact block equations
    (∀ r : ℕ → ℕ, IsReversalEnumeration w t a r → Blocks w t a H r) ∧
    -- the digital clock: `v2(W) = m + 1`, and `|W| ≥ 2^(m+1)` for an integral source
    (∀ i m : ℕ,
      (∀ l, l < m → ¬ IsReversal w t a (i + l) ∧ normLetter w t a (i + l) = 1) →
      (IsReversal w t a (i + m) ∨ 2 ≤ normLetter w t a (i + m)) →
      bigW w t a H i ≠ 0 ∧ padicValRat 2 (bigW w t a H i) = (m : ℤ) + 1 ∧
        ((∀ j, ∃ z : ℤ, source w t a j = z) → (2 : ℚ) ^ (m + 1) ≤ |bigW w t a H i|)) ∧
    -- `t + k H ≤ a < 2 t` for an integral source
    ((∀ j, ∃ z : ℤ, source w t a j = z) →
      t + numReversals w t a * H ≤ a ∧ a < 2 * t) ∧
    -- one anchor per block
    (∀ r p : ℕ → ℕ, IsReversalEnumeration w t a r →
      (∀ i, r i < p i ∧ p i ≤ r (i + 1)) → (∀ i, p (i + numReversals w t a) = p i + t) →
      Anchors w t a H p)

end Collatz.L2057
