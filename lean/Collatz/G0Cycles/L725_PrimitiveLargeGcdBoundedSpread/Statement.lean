/-
Collatz/G0Cycles/L725_PrimitiveLargeGcdBoundedSpread/Statement.lean -- the
statement of claim L725 (primitive large-gcd words of bounded spread).

Wiki claim: wiki/theory/g0_cycles/L725_primitive_large_gcd_bounded_spread.
Statement field: For each integer n >= 8, put p=n, q=n+1, d=2pq, K=3d, A=5d.
For 0 <= j < d let b_j=1 if either j is even and p divides j/2,
or j is odd and q divides (j-1)/2; otherwise let b_j=0. Set b_d=b_0.
Concatenate the d blocks (2,1,2+b_{j+1}-b_j) to form w=(e_i)_{i<K}.
Put E_i=sum_{j<i} e_j, rho=sum_{i<K} 2^{E_i}3^{K-1-i},
Delta=2^A-3^K, g=gcd(Delta,rho), and q_w=Delta/g.
This word is primitive, all its letters are positive, K<A<2K,
Delta>0, and 29/10<rho/Delta<3. In particular q_w>1.
For c_i=E_i+floor(A(K-1-i)/K)-min_{j<K}
(E_j+floor(A(K-1-j)/K)), one has {c_i:i<K}={0,1}.
Also 2^A/Delta<2,
log2(g)>A-10(2n+1)-1, and
log2(q_w)<10(2n+1)-log2(295).
For every u,v in Z and sigma in {1,-1}, if
2^u 3^v = sigma modulo this original g and tau=|Av+Ku|>0,
then tau>(A-10(2n+1)-1)^2/18.
Negative powers are interpreted in the unit group modulo g.

Rendering notes:

* `n : ℕ` with `8 ≤ n`; `p = n` and `q = n + 1` are written inline.
  `d`, `K`, `A` are `blocks n = 2 * n * (n + 1)`, `lenK n = 3 * d` and
  `sumA n = 5 * d`.
* "j is even" / "j is odd" are `j % 2 = 0` / `j % 2 = 1`; `j/2` and
  `(j-1)/2` are ℕ division (exact on the respective parity class).
  `decoBase n j` is `b_j` for `0 ≤ j < d`, and `deco n j` is `b_j` for
  `0 ≤ j ≤ d`, returning `b_0` at `j = d` ("Set b_d=b_0"). The word
  only reads `deco n j` and `deco n (j + 1)` for `j < d`.
* The letter `2 + b_{j+1} - b_j` uses ℕ subtraction, which is exact here
  since `b_j ≤ 1`. The word `w` is `word n : List ℕ`, the `List.flatMap`
  of the `d` blocks in order of `j`; `e_i` is its `i`-th letter.
* `E_i` is `prefixE n i`, the sum of the first `i` letters
  (`(word n).take i`). `rho` and `Delta` are integers; `g` is
  `Int.gcd Delta rho : ℕ` and `q_w` is the integer quotient
  `Delta / g` (exact, since `g ∣ Delta`).
* "primitive" is `IsPrimitive`: the word is not a proper power, i.e.
  `(List.replicate m v).flatten = w` forces `m = 1`.
* The ratio inequalities `29/10 < rho/Delta < 3` and `2^A/Delta < 2`
  are stated in ℚ; `log2` is `Real.logb 2` on the real casts of `g`
  and `q_w`, and the final bound is a real inequality.
* `floor(A(K-1-i)/K)` is ℕ division of `A * (K - 1 - i)` by `K`
  (`K - 1 - i` is exact for `i < K`). The minimum over `j < K` is
  `coeffMin n = ⨅ j : Fin K, coeffExp n j` in ℕ, and `c_i` is the
  integer difference `coeffNorm n i`; `{c_i : i < K} = {0,1}` is the
  equality of the image of `Finset.range K` with `{0, 1}` in `Finset ℤ`.
* "Negative powers are interpreted in the unit group modulo g": the
  claim asserts that `2` and `3` are units of `ZMod g` and quantifies
  over the units `t₂`, `t₃` of `ZMod g` whose values are `2` and `3`;
  `2^u 3^v = sigma modulo g` is `t₂ ^ u * t₃ ^ v = sigma` read in
  `ZMod g`, with `u v : ℤ` (zpow) and `sigma : ℤ` with
  `sigma = 1 ∨ sigma = -1`. `tau = |A v + K u|` is an integer.
-/
import Mathlib

namespace Collatz.L725

/-- `d = 2pq` with `p = n`, `q = n + 1`. -/
def blocks (n : ℕ) : ℕ := 2 * n * (n + 1)

/-- `K = 3d`. -/
def lenK (n : ℕ) : ℕ := 3 * blocks n

/-- `A = 5d`. -/
def sumA (n : ℕ) : ℕ := 5 * blocks n

/-- `b_j` for `0 ≤ j < d`: `1` if `j` is even and `p ∣ j/2`, or `j` is odd
and `q ∣ (j-1)/2`; otherwise `0`. -/
def decoBase (n j : ℕ) : ℕ :=
  if (j % 2 = 0 ∧ n ∣ j / 2) ∨ (j % 2 = 1 ∧ (n + 1) ∣ (j - 1) / 2) then 1 else 0

/-- `b_j` for `0 ≤ j ≤ d`, with `b_d = b_0`. -/
def deco (n j : ℕ) : ℕ :=
  if j = blocks n then decoBase n 0 else decoBase n j

/-- The word `w`: the concatenation of the `d` blocks
`(2, 1, 2 + b_{j+1} - b_j)`, `j = 0, …, d - 1`. -/
def word (n : ℕ) : List ℕ :=
  (List.range (blocks n)).flatMap fun j => [2, 1, 2 + deco n (j + 1) - deco n j]

/-- `E_i = ∑_{j<i} e_j`. -/
def prefixE (n i : ℕ) : ℕ :=
  ((word n).take i).sum

/-- `rho = ∑_{i<K} 2^{E_i} 3^{K-1-i}`. -/
def rho (n : ℕ) : ℤ :=
  ∑ i ∈ Finset.range (lenK n), (2 : ℤ) ^ prefixE n i * 3 ^ (lenK n - 1 - i)

/-- `Delta = 2^A - 3^K`. -/
def delta (n : ℕ) : ℤ :=
  2 ^ sumA n - 3 ^ lenK n

/-- `g = gcd(Delta, rho)`. -/
def gw (n : ℕ) : ℕ :=
  Int.gcd (delta n) (rho n)

/-- `q_w = Delta / g`. -/
def qw (n : ℕ) : ℤ :=
  delta n / gw n

/-- A word is primitive when it is not a proper power. -/
def IsPrimitive (w : List ℕ) : Prop :=
  ∀ (v : List ℕ) (m : ℕ), (List.replicate m v).flatten = w → m = 1

/-- `E_i + floor(A(K-1-i)/K)`. -/
def coeffExp (n i : ℕ) : ℕ :=
  prefixE n i + sumA n * (lenK n - 1 - i) / lenK n

/-- `min_{j<K} (E_j + floor(A(K-1-j)/K))`. -/
noncomputable def coeffMin (n : ℕ) : ℕ :=
  ⨅ j : Fin (lenK n), coeffExp n j

/-- The normalized coefficient exponent `c_i`. -/
noncomputable def coeffNorm (n i : ℕ) : ℤ :=
  (coeffExp n i : ℤ) - coeffMin n

/-- "This word is primitive, all its letters are positive, K<A<2K,
Delta>0, and 29/10<rho/Delta<3. In particular q_w>1." -/
def wordPart (n : ℕ) : Prop :=
  IsPrimitive (word n) ∧ (∀ e ∈ word n, 0 < e) ∧
    lenK n < sumA n ∧ sumA n < 2 * lenK n ∧ 0 < delta n ∧
    (29 / 10 : ℚ) < (rho n : ℚ) / (delta n : ℚ) ∧ (rho n : ℚ) / (delta n : ℚ) < 3 ∧
    1 < qw n

/-- "{c_i : i < K} = {0,1}". -/
def spreadPart (n : ℕ) : Prop :=
  (Finset.range (lenK n)).image (coeffNorm n) = {0, 1}

/-- "Also 2^A/Delta<2, log2(g)>A-10(2n+1)-1, and
log2(q_w)<10(2n+1)-log2(295)." -/
def sizePart (n : ℕ) : Prop :=
  (2 : ℚ) ^ sumA n / (delta n : ℚ) < 2 ∧
    (sumA n : ℝ) - 10 * (2 * n + 1) - 1 < Real.logb 2 (gw n) ∧
    Real.logb 2 (qw n : ℝ) < 10 * (2 * n + 1) - Real.logb 2 295

/-- "For every u,v in Z and sigma in {1,-1}, if 2^u 3^v = sigma modulo
this original g and tau=|Av+Ku|>0, then tau>(A-10(2n+1)-1)^2/18",
the powers read in the unit group modulo `g`. -/
def relationPart (n : ℕ) : Prop :=
  IsUnit (2 : ZMod (gw n)) ∧ IsUnit (3 : ZMod (gw n)) ∧
    ∀ t₂ t₃ : (ZMod (gw n))ˣ, (t₂ : ZMod (gw n)) = 2 → (t₃ : ZMod (gw n)) = 3 →
      ∀ u v σ : ℤ, (σ = 1 ∨ σ = -1) →
        ((t₂ ^ u * t₃ ^ v : (ZMod (gw n))ˣ) : ZMod (gw n)) = (σ : ZMod (gw n)) →
        0 < |(sumA n : ℤ) * v + (lenK n : ℤ) * u| →
        ((sumA n : ℝ) - 10 * (2 * n + 1) - 1) ^ 2 / 18 <
          ((|(sumA n : ℤ) * v + (lenK n : ℤ) * u| : ℤ) : ℝ)

/-- The full claim, for every `n ≥ 8`. -/
def statement : Prop :=
  ∀ n : ℕ, 8 ≤ n → wordPart n ∧ spreadPart n ∧ sizePart n ∧ relationPart n

end Collatz.L725
