/-
Collatz/G0Cycles/L2976_ClosedProductDepthMassHeight/Statement.lean -- the
statement of claim L2976 (closed product and ordered depth mass height
bounds).

Wiki claim: wiki/theory/g0_cycles/L2976_closed_product_depth_mass_height.
Statement field: Let a positive closed shortcut source have odd
multiplier mu>=3, positive forcing c, A shortcut rows, K odd rows and
minimum m, with D=2^A-mu^K>0. Then m<c K 2^A/(mu D). For mu=3,c=1,
suppose gcd(A,K)=1 and the minimum-rooted odd prefix sums are
B_t=floor(At/K)-n_(At mod K), n_r>=0. Put M=sum_(r=0)^(K-1) 2^(-n_r).
Then 3^K M/(6D)<m<2^A M/(3D)<=K 2^A/(3D). If k_i counts odd rows before
shortcut phase i, x_i<(2^A/3^K)(3^k_i/2^i)(2^A M/(3D)). Literal clearing
(x,c)->(q x,q c) scales these bounds by q.

Rendering notes:

* A shortcut source (the card's conventions: one closed cyclic list of
  labels with rows T_0(x)=x/2 and T_1(x)=(mu*x+c)/2 and parity word
  b_i) is `IsClosedSource mu c A K x b`: positive real labels `x i`
  and a parity word `b i` (`true` = odd row T_1), both `A`-periodic
  and read on all of `ℕ`, with `x (i+1) = T_(b i) (x i)`, `0 < A`, and
  `K = oddCount b A` the number of odd rows among the `A` rows of a
  period. The multiplier `mu` is a natural number, odd and `≥ 3`, cast
  to ℝ; the forcing `c` is a positive real. The labels are real, so
  the claim covers the ordinary (integer) sources and more; the
  integrality of labels is never used.
* "Minimum m" is `IsMinimum x m`: `m` is a lower bound of all labels
  and is attained.
* `D = 2^A - mu^K` is `denom A K mu` (real); the card's premise
  `D > 0` is the hypothesis `0 < denom A K mu` of (1) and a conjunct
  of `IsDepthData`.
* The minimum-rooted odd prefix sums: the card's conventions give the
  odd-row exponents `e_t` (the number of rows from the `t`-th odd row
  up to the next odd row), with `B_t` the sum of the first `t`
  exponents, `B_0 = 0`, `B_K = A`; `B_t` is therefore the position of
  the `t`-th odd row (counted from 0) in the list that starts at the
  minimum. This is the clause `b (B t) = true ∧ oddCount b (B t) = t`
  for `t ≤ K`. "Minimum-rooted" (`x_0` is the minimum and a minimum
  odd label) is `x 0 = m ∧ b 0 = true` with `IsMinimum x m`.
* `B_t = floor(At/K) - n_(At mod K)` is stated over ℤ for `t ≤ K`,
  with ℕ division as the floor and `n : ℕ → ℤ`, `0 ≤ n r` for `r < K`.
  `M` is `massSum K n`, with `2^(-n_r)` an integer power in ℝ.
* `IsDepthData c ...` collects the hypotheses of the second sentence
  for the forcing `c` (the card's case is `c = 1`, `mu = 3`): the
  source, its minimum, `gcd(A,K) = 1`, `D > 0`, the minimum rooting,
  the odd prefix sums. `heightBounds` is the second and third sentence
  for a forcing `c`: the bounds `3^K M/(6D)<m<2^A M/(3D)<=K 2^A/(3D)`
  written with the forcing as a factor `c` (value `c = 1` is the card's
  display), and the phase bound for `i < A` (the shortcut phases of
  one period); `k_i` is `oddCount b i`.
* "Literal clearing (x,c)->(q x,q c) scales these bounds by q" is
  `clearingScales`, for every real `q > 0`: the cleared data
  `(q x, q c)` with minimum `q m` are again depth data (same `A`, `K`,
  `b`, `B`, `n`, hence the same `M` and `D`) satisfying the bounds with
  forcing `q c`, and every bound written with forcing `q` (the product
  bound, the three mass bounds, the phase bounds) equals `q` times the
  bound with forcing 1.
-/
import Mathlib

namespace Collatz.L2976

/-- The number of odd rows among the rows `0, ..., i-1` of the parity
word `b` (`true` is the odd row T_1). -/
def oddCount (b : ℕ → Bool) (i : ℕ) : ℕ :=
  ((Finset.range i).filter fun j => b j = true).card

/-- A positive closed shortcut source with multiplier `mu`, forcing
`c`, `A` rows and `K` odd rows: positive real labels `x` and the parity
word `b`, both of period `A`, with the actual rows `T_0(x) = x/2` and
`T_1(x) = (mu x + c)/2`. -/
def IsClosedSource (mu : ℕ) (c : ℝ) (A K : ℕ) (x : ℕ → ℝ) (b : ℕ → Bool) :
    Prop :=
  Odd mu ∧ 3 ≤ mu ∧ 0 < c ∧ 0 < A ∧ (∀ i, 0 < x i) ∧
    (∀ i, x (i + A) = x i) ∧ (∀ i, b (i + A) = b i) ∧ K = oddCount b A ∧
    ∀ i, x (i + 1) = if b i = true then ((mu : ℝ) * x i + c) / 2 else x i / 2

/-- `m` is the minimum of the labels. -/
def IsMinimum (x : ℕ → ℝ) (m : ℝ) : Prop :=
  (∀ i, m ≤ x i) ∧ ∃ i, x i = m

/-- `D = 2^A - mu^K`. -/
def denom (A K mu : ℕ) : ℝ :=
  (2 : ℝ) ^ A - (mu : ℝ) ^ K

/-- The product bound `H0 = c K 2^A / (mu D)`. -/
noncomputable def productBound (mu : ℕ) (c : ℝ) (A K : ℕ) : ℝ :=
  c * K * 2 ^ A / (mu * denom A K mu)

/-- The ordered depth mass `M = sum_(r < K) 2^(-n_r)`. -/
noncomputable def massSum (K : ℕ) (n : ℕ → ℤ) : ℝ :=
  ∑ r ∈ Finset.range K, (2 : ℝ) ^ (-n r)

/-- The hypotheses of the depth-mass sentence for forcing `c` and
`mu = 3`: a positive closed source with minimum `m`, `gcd(A,K) = 1`,
`D > 0`, minimum rooted, with odd prefix sums
`B_t = floor(A t / K) - n_(A t mod K)`, `n_r >= 0`. -/
def IsDepthData (c : ℝ) (A K : ℕ) (x : ℕ → ℝ) (b : ℕ → Bool) (m : ℝ)
    (B : ℕ → ℕ) (n : ℕ → ℤ) : Prop :=
  IsClosedSource 3 c A K x b ∧ IsMinimum x m ∧ Nat.gcd A K = 1 ∧
    0 < denom A K 3 ∧ x 0 = m ∧ b 0 = true ∧
    (∀ t, t ≤ K → b (B t) = true ∧ oddCount b (B t) = t) ∧
    (∀ t, t ≤ K → (B t : ℤ) = ((A * t / K : ℕ) : ℤ) - n (A * t % K)) ∧
    ∀ r, r < K → 0 ≤ n r

/-- The lower mass bound `c 3^K M / (6 D)`. -/
noncomputable def lowerBound (c : ℝ) (A K : ℕ) (M : ℝ) : ℝ :=
  c * 3 ^ K * M / (6 * denom A K 3)

/-- The upper mass bound `c 2^A M / (3 D)`. -/
noncomputable def upperBound (c : ℝ) (A K : ℕ) (M : ℝ) : ℝ :=
  c * 2 ^ A * M / (3 * denom A K 3)

/-- The coarse bound `c K 2^A / (3 D)`. -/
noncomputable def coarseBound (c : ℝ) (A K : ℕ) : ℝ :=
  c * K * 2 ^ A / (3 * denom A K 3)

/-- The phase bound `(2^A/3^K)(3^k_i/2^i)(2^A M/(3D))` with `k_i`
the number of odd rows before phase `i`. -/
noncomputable def phaseBound (c : ℝ) (A K : ℕ) (b : ℕ → Bool) (M : ℝ) (i : ℕ) : ℝ :=
  ((2 : ℝ) ^ A / 3 ^ K) * ((3 : ℝ) ^ oddCount b i / 2 ^ i) * upperBound c A K M

/-- The mass and phase bounds for forcing `c`:
`3^K M/(6D) < m < 2^A M/(3D) <= K 2^A/(3D)` and, for every shortcut
phase `i < A`, `x_i < (2^A/3^K)(3^k_i/2^i)(2^A M/(3D))`. -/
def heightBounds (c : ℝ) (A K : ℕ) (x : ℕ → ℝ) (b : ℕ → Bool) (m M : ℝ) :
    Prop :=
  lowerBound c A K M < m ∧ m < upperBound c A K M ∧
    upperBound c A K M ≤ coarseBound c A K ∧
    ∀ i, i < A → x i < phaseBound c A K b M i

/-- (1) For a positive closed shortcut source with odd multiplier
`mu >= 3`, positive forcing `c`, `A` rows, `K` odd rows and minimum
`m`, with `D > 0`: `m < c K 2^A / (mu D)`. -/
def productBoundClaim : Prop :=
  ∀ (mu : ℕ) (c : ℝ) (A K : ℕ) (x : ℕ → ℝ) (b : ℕ → Bool) (m : ℝ),
    IsClosedSource mu c A K x b → IsMinimum x m → 0 < denom A K mu →
      m < productBound mu c A K

/-- (2)-(3) For `mu = 3`, `c = 1`, `gcd(A,K) = 1`, minimum-rooted odd
prefix sums `B_t = floor(A t / K) - n_(A t mod K)` with `n_r >= 0` and
`M = sum_r 2^(-n_r)`: the mass bounds and the phase bound. -/
def depthMassClaim : Prop :=
  ∀ (A K : ℕ) (x : ℕ → ℝ) (b : ℕ → Bool) (m : ℝ) (B : ℕ → ℕ) (n : ℕ → ℤ),
    IsDepthData 1 A K x b m B n → heightBounds 1 A K x b m (massSum K n)

/-- (4) "Literal clearing `(x, c) -> (q x, q c)` scales these bounds by
`q`": for every `q > 0` the cleared data are depth data with minimum
`q m`, satisfy the product bound and the height bounds with forcing
`q c`, and each bound with forcing `q c` is `q` times the bound with
forcing `c`. -/
def clearingScales : Prop :=
  ∀ (A K : ℕ) (x : ℕ → ℝ) (b : ℕ → Bool) (m : ℝ) (B : ℕ → ℕ) (n : ℕ → ℤ),
    IsDepthData 1 A K x b m B n → ∀ q : ℝ, 0 < q →
      IsDepthData (q * 1) A K (fun i => q * x i) b (q * m) B n ∧
      q * m < productBound 3 (q * 1) A K ∧
      heightBounds (q * 1) A K (fun i => q * x i) b (q * m) (massSum K n) ∧
      productBound 3 (q * 1) A K = q * productBound 3 1 A K ∧
      lowerBound (q * 1) A K (massSum K n) = q * lowerBound 1 A K (massSum K n) ∧
      upperBound (q * 1) A K (massSum K n) = q * upperBound 1 A K (massSum K n) ∧
      coarseBound (q * 1) A K = q * coarseBound 1 A K ∧
      ∀ i, phaseBound (q * 1) A K b (massSum K n) i =
        q * phaseBound 1 A K b (massSum K n) i

/-- The full claim: the product bound, the mass and phase bounds, and
their scaling under literal clearing. -/
def statement : Prop :=
  productBoundClaim ∧ depthMassClaim ∧ clearingScales

end Collatz.L2976
