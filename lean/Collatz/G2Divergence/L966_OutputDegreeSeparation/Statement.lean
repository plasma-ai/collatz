/-
Collatz/G2Divergence/L966_OutputDegreeSeparation/Statement.lean -- the
statement of claim L966 (finite separation between minimum-degree and
larger integral outputs).

Wiki claim: wiki/theory/g2_divergence/L966_output_degree_separation.
Statement field: Use the two literal binary prefixes in the simultaneous-output
evidence assets lower_degree_prefix.json and degree_freedom_prefix.json,
respectively with (r,s,N)=(129,194,388) and (171,257,514).
Put d=2r, n=d+1, S_j=sum_{i<j}eta_i, b_j=(2/3)^{S_j},
F=sum b_j X^j mod X^N, a=d+ceil(r/2),
m=min_{0<=k<=d}(S_{a-k}-S_{d-k}),
L_k=2^{S_a-S_{a-k}}3^{S_{a-k}-m}, x=512/729, C=729X-512.
Let Lambda_D consist of pairs (Q,P) of degree at most D with
QF-P=0 mod X^N and all [X^k]Q/L_k integral, zero-padded
in the original degree-d lift. Norm means max_k|[X^k]Q/L_k|.
Both s are normal. For r=129 the minimum nonzero norm in
Lambda_s lies strictly between 2^1463 and 2^1466, and two
independent outputs of norms below 2^1466 have independent
evaluations at x. Their K=1,c=0 actual-degree allowance
n^16 3^{4r}729^{d-s} lies in [2^1554,2^1555).
For r=171 every nonzero member of Lambda_s has norm greater
than 2^2183; two independent members have norms below 2^2187.
Its same allowance lies in [2^2027,2^2028), so no nonzero
output in this entire minimum-degree plane fits that allowance.
On the first prefix, 66 retained members of Lambda_226 of norms
below 2^41 span its full rational slice; on the second prefix,
84 retained members of Lambda_298 of norms below 2^50 span its
full rational slice. Each family has evaluated rank two, and every
member fits its own actual-degree allowance. For both prefixes the
span of the entire degree-D0 Hmid short family is the full slice,
where D0=s+floor((d-s)/2) and Hmid=n^7 3^{ceil(7r/4)}.
In particular its determinant multiplicity at C is zero. Each
prefix has a positive literal 222/322 cylinder with actual
individual depths and one even shortcut after each depth.

Rendering notes:

* The two literal prefixes are the `eta` strings of the two assets,
  transcribed verbatim as `lowerDegreeEta` (387 symbols) and
  `degreeFreedomEta` (513 symbols); `eta w i` is symbol `i` of `w`
  (character `'1'` is 1, `'0'` is 0). Each source carries its fixed
  `(r, s, N)`, and `N = 3r + 1 = 2s` uses exactly the symbols
  `eta_0, ..., eta_(N-2)` through `S_0, ..., S_(N-1)`.
* `S w j = sum_(i<j) eta_i`, `bcoef w j = (2/3)^(S_j)`, and
  `F w N = sum_(j<N) b_j X^j` is the series truncated mod `X^N`, in
  `ℚ[X]`. `a r = 2r + (r+1)/2` (`ceil(r/2) = (r+1)/2`), `mExp` is the
  minimum over `0 <= k <= d` (all its terms are natural numbers, since
  `a >= d`), and `L w r k` is the natural number `L_k`; both of its
  exponents are nonnegative, so the truncated subtraction is exact.
* `InLambda w r N D V` is membership of the pair `V = (Q, P)` of
  rational polynomials in `Lambda_D`: both degrees at most `D`,
  `X^N ∣ Q F - P`, and `[X^k]Q / L_k` an integer for every
  `0 <= k <= d`, the zero-padded degree-`d` lift (every `D` used is at
  most `d`). `norm` is `max_(0<=k<=d) |[X^k]Q / L_k|`. `InSlice` is the
  rational slice: the same pairs without the integrality condition.
* "s is normal" is `IsNormal w s`: the `s × s` Hankel matrix
  `(b_(i+j+1))_(i,j<s)` is nonsingular, so that no nonzero pair of
  degree below `s` meets the order `N = 2s` (`_proof.md`, "The whole
  degree-s plane").
* "The minimum nonzero norm lies strictly between `2^1463` and
  `2^1466`" is: every nonzero member has norm above `2^1463`, and some
  nonzero member has norm below `2^1466` (norms of members are natural
  numbers, so the minimum exists). "Two independent outputs" are two
  members, linearly independent over `ℚ`; "independent evaluations at
  `x`" is `EvalIndep`: `Q_1(x)P_2(x) - P_1(x)Q_2(x) ≠ 0`. "Their
  allowance `n^16 3^(4r) 729^(d-s)`" also records that both outputs have
  actual degree `s` (`actualDeg`, the larger component degree).
* The `K=1, c=0` actual-degree allowance of a pair of actual degree `e`
  is `allowance r e = n^16 3^(4r) 729^(d-e)`; a pair fits it when its
  norm is at most that number.
* "No nonzero output in this entire minimum-degree plane fits that
  allowance" is: no nonzero member of `Lambda_s` has norm at most
  `allowance 171 257`.
* "`K` retained members of `Lambda_D` of norms below `2^B` span its full
  rational slice" (`ShortSpan`) is an indexed family `Fin K → pairs` in
  `Lambda_D`, of norms below `2^B`, each fitting its own actual-degree
  allowance, whose rational span is exactly the set of pairs in the
  rational degree-`D` slice; "evaluated rank two" is that two members
  have independent evaluations at `x`. The retained rows of the assets
  are the witnesses in the proof; the statement asserts their existence.
* The "degree-`D0` `Hmid` short family" is the set of all members of
  `Lambda_(D0)` of norm at most `Hmid = n^7 3^(ceil(7r/4))`
  (`ceil(7r/4) = (7r+3)/4`), `D0 = s + floor((d-s)/2)`; its rational
  span is the whole rational `D0` slice. "Its determinant multiplicity
  at `C` is zero": the determinant of the polynomial module the family
  generates is the gcd of the 2x2 minors `Q_1 P_2 - P_1 Q_2` of its
  members, so its multiplicity at `C = 729X - 512` is zero exactly when
  some minor of two members is not divisible by `C`; that is the
  rendered form.
* The "positive literal 222/322 cylinder" of a prefix: each symbol
  `eta` gives the individual depths `(2 + eta, 2, 2)`, and a depth `k`
  is `k` odd shortcuts followed by one even shortcut
  (`cylinderParity`). The cylinder is a positive integer `y` whose
  Terras shortcut orbit (`collatzT`) has exactly this parity sequence
  for its first `length` steps.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L966

open Polynomial

/-- The literal binary prefix `eta` of the evidence asset
`lower_degree_prefix.json` (387 symbols; `r = 129`, `s = 194`, `N = 388`). -/
def lowerDegreeEta : String :=
  "0111110111000100111001010100110100110101010111000000111000110111\
    1111001110111011110010111101001010100011110001001111011101010000\
    0110110101010011111110000001110111010111110011111100011100111101\
    0101111101001000011101010010011110110001110101100000011000110101\
    1001010000110000011100000101100101110111101100000111001001011000\
    1010100010011110100110000011011010100010010110111101100101010111\
    101"

/-- The literal binary prefix `eta` of the evidence asset
`degree_freedom_prefix.json` (513 symbols; `r = 171`, `s = 257`, `N = 514`). -/
def degreeFreedomEta : String :=
  "0111110111000100111001010100110100110101010111000000111000110111\
    1111001110111011110010111101001010100011110001001111011101010000\
    0110110101010011111110000001110111010111110011111100011100111101\
    0101111101001000011101010010011110110001110101100000011000110101\
    1001010000110000011100000101100101110111101100000111001001011000\
    1010100010011110100110000011011010100010010110111101100101010111\
    1011000101110001000111011110000110001110101101011111111100010010\
    0111101010011100111001100101111110001011000100000110101000000100\
    0"

/-- The symbols of a literal binary prefix as natural numbers:
character `'1'` is 1, any other character is 0. -/
def etaList (w : String) : List ℕ :=
  w.toList.map fun c => if c = '1' then 1 else 0

/-- `eta_i`, symbol `i` of the prefix `w` (zero past its end). -/
def eta (w : String) (i : ℕ) : ℕ :=
  (etaList w).getD i 0

/-- `S_j = sum_(i<j) eta_i`. -/
def S (w : String) (j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range j, eta w i

/-- `b_j = (2/3)^(S_j)`. -/
def bcoef (w : String) (j : ℕ) : ℚ :=
  (2 / 3 : ℚ) ^ S w j

/-- `F = sum b_j X^j mod X^N`. -/
noncomputable def F (w : String) (N : ℕ) : ℚ[X] :=
  ∑ j ∈ Finset.range N, Polynomial.C (bcoef w j) * X ^ j

/-- `a = d + ceil(r/2)` with `d = 2r`. -/
def a (r : ℕ) : ℕ :=
  2 * r + (r + 1) / 2

/-- `m = min_(0<=k<=d) (S_(a-k) - S_(d-k))`. -/
def mExp (w : String) (r : ℕ) : ℕ :=
  (Finset.range (2 * r + 1)).inf' Finset.nonempty_range_add_one
    fun k => S w (a r - k) - S w (2 * r - k)

/-- `L_k = 2^(S_a - S_(a-k)) 3^(S_(a-k) - m)`. -/
def L (w : String) (r k : ℕ) : ℕ :=
  2 ^ (S w (a r) - S w (a r - k)) * 3 ^ (S w (a r - k) - mExp w r)

/-- The evaluation point `x = 512/729`. -/
def x : ℚ :=
  512 / 729

/-- `C = 729X - 512`. -/
noncomputable def cPoly : ℚ[X] :=
  729 * X - 512

/-- Membership of the pair `V = (Q, P)` in `Lambda_D`: degrees at most
`D`, `QF - P = 0 mod X^N`, and every `[X^k]Q / L_k` with `k <= d`
integral. -/
def InLambda (w : String) (r N D : ℕ) (V : ℚ[X] × ℚ[X]) : Prop :=
  V.1.natDegree ≤ D ∧ V.2.natDegree ≤ D ∧ X ^ N ∣ V.1 * F w N - V.2 ∧
    ∀ k ≤ 2 * r, ∃ z : ℤ, V.1.coeff k / (L w r k : ℚ) = z

/-- The norm `max_(0<=k<=d) |[X^k]Q / L_k|`. -/
def norm (w : String) (r : ℕ) (V : ℚ[X] × ℚ[X]) : ℚ :=
  (Finset.range (2 * r + 1)).sup' Finset.nonempty_range_add_one
    fun k => |V.1.coeff k / (L w r k : ℚ)|

/-- The rational degree-`D` slice: pairs of degree at most `D` with
`QF - P = 0 mod X^N`. -/
def InSlice (w : String) (N D : ℕ) (V : ℚ[X] × ℚ[X]) : Prop :=
  V.1.natDegree ≤ D ∧ V.2.natDegree ≤ D ∧ X ^ N ∣ V.1 * F w N - V.2

/-- `s` is normal: the Hankel matrix `(b_(i+j+1))_(i,j<s)` is
nonsingular. -/
def IsNormal (w : String) (s : ℕ) : Prop :=
  (Matrix.of fun i j : Fin s => bcoef w ((i : ℕ) + (j : ℕ) + 1)).det ≠ 0

/-- The actual degree of a pair: the larger component degree. -/
def actualDeg (V : ℚ[X] × ℚ[X]) : ℕ :=
  max V.1.natDegree V.2.natDegree

/-- The `K=1, c=0` actual-degree allowance `n^16 3^(4r) 729^(d-e)` of a
pair of actual degree `e`. -/
def allowance (r e : ℕ) : ℕ :=
  (2 * r + 1) ^ 16 * 3 ^ (4 * r) * 729 ^ (2 * r - e)

/-- `Hmid = n^7 3^(ceil(7r/4))`. -/
def hMid (r : ℕ) : ℕ :=
  (2 * r + 1) ^ 7 * 3 ^ ((7 * r + 3) / 4)

/-- `D0 = s + floor((d-s)/2)`. -/
def dZero (r s : ℕ) : ℕ :=
  s + (2 * r - s) / 2

/-- Independent evaluations at `x`: `Q_1(x)P_2(x) - P_1(x)Q_2(x) ≠ 0`. -/
def EvalIndep (V W : ℚ[X] × ℚ[X]) : Prop :=
  V.1.eval x * W.2.eval x - V.2.eval x * W.1.eval x ≠ 0

/-- The 2x2 minor `Q_1 P_2 - P_1 Q_2` of two pairs. -/
noncomputable def pairDet (V W : ℚ[X] × ℚ[X]) : ℚ[X] :=
  V.1 * W.2 - V.2 * W.1

/-- `K` members of `Lambda_D` of norms below `2^B`, each within its own
actual-degree allowance, spanning the full rational degree-`D` slice,
with evaluated rank two. -/
def ShortSpan (w : String) (r N D K B : ℕ) : Prop :=
  ∃ f : Fin K → ℚ[X] × ℚ[X],
    (∀ i, InLambda w r N D (f i) ∧ norm w r (f i) < 2 ^ B ∧
      norm w r (f i) ≤ allowance r (actualDeg (f i))) ∧
    (Submodule.span ℚ (Set.range f) : Set (ℚ[X] × ℚ[X])) = {V | InSlice w N D V} ∧
    ∃ i j, EvalIndep (f i) (f j)

/-- The degree-`D0` `Hmid` short family: every member of `Lambda_(D0)`
of norm at most `Hmid`. -/
def hMidFamily (w : String) (r s N : ℕ) : Set (ℚ[X] × ℚ[X]) :=
  {V | InLambda w r N (dZero r s) V ∧ norm w r V ≤ hMid r}

/-- The span of the entire `Hmid` short family is the full rational
`D0` slice, and its determinant multiplicity at `C` is zero. -/
def HMidSpan (w : String) (r s N : ℕ) : Prop :=
  (Submodule.span ℚ (hMidFamily w r s N) : Set (ℚ[X] × ℚ[X])) =
      {V | InSlice w N (dZero r s) V} ∧
    ∃ V ∈ hMidFamily w r s N, ∃ W ∈ hMidFamily w r s N, ¬ cPoly ∣ pairDet V W

/-- The literal 222/322 parity word: each symbol `eta` gives the depths
`(2 + eta, 2, 2)`, and a depth `k` is `k` odd shortcuts then one even
shortcut. -/
def cylinderParity (w : String) : List ℕ :=
  (etaList w).flatMap fun e => [2 + e, 2, 2].flatMap fun k => List.replicate k 1 ++ [0]

/-- A positive integer whose shortcut orbit follows the literal
cylinder parity word. -/
def PositiveCylinder (w : String) : Prop :=
  ∃ y : ℕ, 0 < y ∧ ∀ j < (cylinderParity w).length,
    collatzT^[j] y % 2 = (cylinderParity w).getD j 0

/-- "Both s are normal." -/
def bothNormal : Prop :=
  IsNormal lowerDegreeEta 194 ∧ IsNormal degreeFreedomEta 257

/-- The whole degree-194 plane of the first prefix (`r = 129`). -/
def firstPlane : Prop :=
  (∀ V, InLambda lowerDegreeEta 129 388 194 V → V ≠ 0 →
      (2 : ℚ) ^ 1463 < norm lowerDegreeEta 129 V) ∧
    (∃ V, InLambda lowerDegreeEta 129 388 194 V ∧ V ≠ 0 ∧
      norm lowerDegreeEta 129 V < 2 ^ 1466) ∧
    (∃ V W, InLambda lowerDegreeEta 129 388 194 V ∧ InLambda lowerDegreeEta 129 388 194 W ∧
      norm lowerDegreeEta 129 V < 2 ^ 1466 ∧ norm lowerDegreeEta 129 W < 2 ^ 1466 ∧
      LinearIndependent ℚ ![V, W] ∧ EvalIndep V W ∧ actualDeg V = 194 ∧ actualDeg W = 194) ∧
    2 ^ 1554 ≤ allowance 129 194 ∧ allowance 129 194 < 2 ^ 1555

/-- The whole degree-257 plane of the second prefix (`r = 171`). -/
def secondPlane : Prop :=
  (∀ V, InLambda degreeFreedomEta 171 514 257 V → V ≠ 0 →
      (2 : ℚ) ^ 2183 < norm degreeFreedomEta 171 V) ∧
    (∃ V W, InLambda degreeFreedomEta 171 514 257 V ∧ InLambda degreeFreedomEta 171 514 257 W ∧
      norm degreeFreedomEta 171 V < 2 ^ 2187 ∧ norm degreeFreedomEta 171 W < 2 ^ 2187 ∧
      LinearIndependent ℚ ![V, W]) ∧
    2 ^ 2027 ≤ allowance 171 257 ∧ allowance 171 257 < 2 ^ 2028 ∧
    ∀ V, InLambda degreeFreedomEta 171 514 257 V → V ≠ 0 →
      ¬ norm degreeFreedomEta 171 V ≤ allowance 171 257

/-- The larger slices: 66 members of `Lambda_226` below `2^41` and 84
members of `Lambda_298` below `2^50`. -/
def largerSlices : Prop :=
  ShortSpan lowerDegreeEta 129 388 226 66 41 ∧ ShortSpan degreeFreedomEta 171 514 298 84 50

/-- The entire `Hmid` short families of both prefixes. -/
def hMidSpans : Prop :=
  HMidSpan lowerDegreeEta 129 194 388 ∧ HMidSpan degreeFreedomEta 171 257 514

/-- The positive literal cylinders of both prefixes. -/
def cylinders : Prop :=
  PositiveCylinder lowerDegreeEta ∧ PositiveCylinder degreeFreedomEta

/-- The full claim. -/
def statement : Prop :=
  bothNormal ∧ firstPlane ∧ secondPlane ∧ largerSlices ∧ hMidSpans ∧ cylinders

end Collatz.L966
