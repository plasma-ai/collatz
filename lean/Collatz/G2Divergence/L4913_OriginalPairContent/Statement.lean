/-
Collatz/G2Divergence/L4913_OriginalPairContent/Statement.lean -- the
statement of claim L4913 (exact content of a pair of original orbit
rows).

Wiki claim: wiki/theory/g2_divergence/L4913_original_pair_content.
Statement field: Let T(x)=x/2 for even x and (3x+1)/2 for odd x. Fix an odd
positive integer n, and integers 1<=N_i<N_j. Write
2^N_l*T^N_l(n)=3^s_l*n+C_l, where s_l counts the odd steps
before N_l. Suppose O=s_j-s_i>0, and let C be the deposit of
the actual intervening word, so C_j=3^O*C_i+2^N_i*C.
For any integer d let d_+=max(d,0), d_-=max(-d,0),
Delta=2^d_+-2^d_-*3^O, A=3^s_i*Delta,
B=Delta*C_i-2^(N_i+d_-)*C, and E=A*n+B.
Then Delta is nonzero and coprime to 3. With v3(0)=infinity,
rho=min(s_i,v3(B))=min(s_i,v3(E)),
gcd(A,B)=3^rho*gcd(Delta,2^(N_i+d_-)*C).
If E is nonzero, the primitive row (A/g,B/g), g=gcd(A,B),
has quality 2^v2(E/g)/((abs(A)+abs(B))/g)
=2^v2(E)*3^rho*oddpart(gcd(Delta,C))/(abs(A)+abs(B)).
If the orbit of n diverges, E is nonzero for every such pair
and every d. Here oddpart is the positive odd part.

Rendering notes:

* `T` is `collatzT` on ℕ and `n` is a natural number with `Odd n` (odd
  and positive); orbit values `T^N(n)` are cast to ℤ where the
  deposits live. `N_i`, `N_j` are naturals with `1 ≤ N_i < N_j`.
* `s_l` is `oddCount n N_l`, the number of `k < N_l` with `T^k(n)` odd;
  `C_l` is `deposit n N_l`, the integer defined by the displayed
  equation `2^N T^N(n) = 3^s n + C_l`. The hypothesis `O > 0` is
  `oddCount n N_i < oddCount n N_j`, and `O` is the natural-number
  difference `oddCount n N_j - oddCount n N_i`.
* `C` is `midDeposit n N_i N_j`: the deposit `windowDeposit x L` of
  the actual `L = N_j - N_i` steps from `x = T^(N_i)(n)`, built by the
  affine composition of the steps `2 T(y) = 3 y + 1` (odd `y`) and
  `2 T(y) = y` (even `y`), so that `2^k T^k(x) = 3^(odd steps) x +
  windowDeposit x k`. The card's "so `C_j = 3^O C_i + 2^N_i C`" is
  the first conjunct of the conclusion.
* `d` ranges over ℤ; `d_+` and `d_-` are `d.toNat` and `(-d).toNat`.
  `Delta`, `A`, `B`, `E` are `coefDelta`, `coefA`, `coefB`, `coefE`
  (integers).
* "Coprime to 3" is `Int.gcd Delta 3 = 1`. `v3` is `ℕ∞`-valued with
  `v3 0 = ⊤` and `padicValInt 3` otherwise; the statement asserts
  `min (s_i) (v3 B) = min (s_i) (v3 E)` in `ℕ∞`, and `rho` is the
  natural number `toNat` of that (finite) minimum, asserted equal to
  it as well. `gcd` of integers is `Int.gcd` (a natural number).
* The quality is read in ℚ: the left side is
  `2^v2(E/g) / ((|A|+|B|)/g)` with `g = Int.gcd A B`, `E/g` the exact
  integer quotient and `v2 = padicValInt 2`; the right side uses
  Core's `oddPart` of the natural number `Int.gcd Delta C`.
* "The orbit of `n` diverges" is `Tendsto (fun k => T^k(n)) atTop
  atTop`; the nonvanishing of `E` is asserted for every `d` and every
  pair `N_i < N_j` with `O > 0` under this hypothesis.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L4913

/-- `s`: the number of odd steps among the first `N` steps of the
`T`-orbit of `n`, i.e. the `k < N` with `T^k(n)` odd. -/
def oddCount (n N : ℕ) : ℕ :=
  ((Finset.range N).filter (fun k => collatzT^[k] n % 2 = 1)).card

/-- `C_N`, defined by `2^N T^N(n) = 3^s n + C_N`. -/
def deposit (n N : ℕ) : ℤ :=
  2 ^ N * (collatzT^[N] n : ℤ) - 3 ^ oddCount n N * n

/-- The deposit of the first `k` actual steps of the `T`-orbit of `x`:
each odd step `2 T(y) = 3 y + 1` multiplies the deposit so far by 3 and
adds `2^j`, each even step `2 T(y) = y` leaves it. -/
def windowDeposit (x : ℕ) : ℕ → ℤ
  | 0 => 0
  | k + 1 =>
    if collatzT^[k] x % 2 = 1 then 3 * windowDeposit x k + 2 ^ k else windowDeposit x k

/-- `C`: the deposit of the actual word of steps `N_i, ..., N_j - 1` of
the orbit of `n`. -/
def midDeposit (n Ni Nj : ℕ) : ℤ :=
  windowDeposit (collatzT^[Ni] n) (Nj - Ni)

/-- `Delta = 2^d_+ - 2^d_- 3^O` with `O = s_j - s_i`. -/
def coefDelta (n Ni Nj : ℕ) (d : ℤ) : ℤ :=
  2 ^ d.toNat - 2 ^ (-d).toNat * 3 ^ (oddCount n Nj - oddCount n Ni)

/-- `A = 3^s_i Delta`. -/
def coefA (n Ni Nj : ℕ) (d : ℤ) : ℤ :=
  3 ^ oddCount n Ni * coefDelta n Ni Nj d

/-- `B = Delta C_i - 2^(N_i + d_-) C`. -/
def coefB (n Ni Nj : ℕ) (d : ℤ) : ℤ :=
  coefDelta n Ni Nj d * deposit n Ni - 2 ^ (Ni + (-d).toNat) * midDeposit n Ni Nj

/-- `E = A n + B`. -/
def coefE (n Ni Nj : ℕ) (d : ℤ) : ℤ :=
  coefA n Ni Nj d * n + coefB n Ni Nj d

/-- The 3-adic valuation, with `v3 0 = ∞`. -/
noncomputable def v3 (x : ℤ) : ℕ∞ :=
  if x = 0 then ⊤ else (padicValInt 3 x : ℕ∞)

/-- `rho = min (s_i, v3 B)`, a natural number. -/
noncomputable def rho (n Ni Nj : ℕ) (d : ℤ) : ℕ :=
  (min (oddCount n Ni : ℕ∞) (v3 (coefB n Ni Nj d))).toNat

/-- Claim L4913. -/
def statement : Prop :=
  ∀ n : ℕ, Odd n → ∀ Ni Nj : ℕ, 1 ≤ Ni → Ni < Nj →
    oddCount n Ni < oddCount n Nj →
    ∀ d : ℤ,
      deposit n Nj
          = 3 ^ (oddCount n Nj - oddCount n Ni) * deposit n Ni
            + 2 ^ Ni * midDeposit n Ni Nj ∧
      coefDelta n Ni Nj d ≠ 0 ∧
      Int.gcd (coefDelta n Ni Nj d) 3 = 1 ∧
      min (oddCount n Ni : ℕ∞) (v3 (coefB n Ni Nj d))
          = min (oddCount n Ni : ℕ∞) (v3 (coefE n Ni Nj d)) ∧
      (rho n Ni Nj d : ℕ∞) = min (oddCount n Ni : ℕ∞) (v3 (coefB n Ni Nj d)) ∧
      Int.gcd (coefA n Ni Nj d) (coefB n Ni Nj d)
          = 3 ^ rho n Ni Nj d
            * Int.gcd (coefDelta n Ni Nj d)
                (2 ^ (Ni + (-d).toNat) * midDeposit n Ni Nj) ∧
      (coefE n Ni Nj d ≠ 0 →
        (2 : ℚ) ^ padicValInt 2 (coefE n Ni Nj d / (Int.gcd (coefA n Ni Nj d) (coefB n Ni Nj d) : ℤ))
            / (((|coefA n Ni Nj d| + |coefB n Ni Nj d| : ℤ) : ℚ)
                / (Int.gcd (coefA n Ni Nj d) (coefB n Ni Nj d) : ℚ))
          = (2 : ℚ) ^ padicValInt 2 (coefE n Ni Nj d) * 3 ^ rho n Ni Nj d
              * oddPart (Int.gcd (coefDelta n Ni Nj d) (midDeposit n Ni Nj))
            / ((|coefA n Ni Nj d| + |coefB n Ni Nj d| : ℤ) : ℚ)) ∧
      (Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop →
        coefE n Ni Nj d ≠ 0)

end Collatz.L4913
