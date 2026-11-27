/-
Collatz/G1Tower/L3435_BorderedBitBankPairs/Statement.lean -- the
statement of claim L3435 (bordered bit-bank pairs).

Wiki claim: wiki/theory/g1_tower/L3435_bordered_bit_bank_pairs.
Statement field: Let b_0=0, b_j in {0,1}, B_j=sum_(i=1..j)b_i,
T_j=2j^2+8j+B_j, U_j=2j^2+7j+B_j and c_j=2^T_j/3^U_j.
Put f_b=sum_(j>=0)c_j in Q_2 and sigma_j=sum_(k<j)c_k.
For s>=1,n>=1,m=s+n, let H_(s,n)=det(c_(s+i+j))_(i,j<n),
a_(s,n)=nT_(s+n-1), e_(s,n)=sum_(i<n)U_(s+2i), and
D_(s,n)=3^e_(s,n) H_(s,n)/2^a_(s,n).
Form the two (n+1)-square borders with first n rows c_(s+i+j),
j=0,...,n, and last row respectively sigma_(s+j) or 1; call
their determinants A and B. Then
(I_A,I_B)=3^(e_(s+1,n)+U_(s-1))(A,B)/2^a_(s,n)
consists of odd integers, with I_A prime to 3. If
C=gcd(I_A,I_B) and (a,b)=(I_A/C,I_B/C), then
C divides gcd(D_(s,n),D_(s+1,n))^2,
v3(b)=U_(s-1), and v2(b f_b-a)=(n+1)T_m-nT_(m-1).
In particular b f_b-a is nonzero. For m>=9n+5 its margin
v2(b f_b-a)-log_2(max(|a|,|b|)) is strictly negative.
For m>=10n+5 that margin is less than -(198n^2+129n)/12.

Rendering notes:

* The bit sequence is `b : ℕ → ℕ` with `b 0 = 0` and every
  `b j = 0 ∨ b j = 1`; `B_j` is `bitSum b j` (a sum over `Icc 1 j`, so
  `b_0` does not enter), `T_j`, `U_j` are `expT b j`, `expU b j`, and
  `c_j` is the rational `coef b j`.
* `f_b` is `bank b`, the `tsum` of the casts of `c_j` into `ℚ_[2]`;
  `sigma_j` is `partialSum b j`.
* `H_(s,n)`, `a_(s,n)`, `e_(s,n)`, `D_(s,n)` are `hankel`, `aExp`,
  `eExp`, `normHankel` (rationals and naturals; `H_(s,0) = 1` as the
  empty determinant). The two borders are `border b s n v` with last
  row `v j` for `j = 0, ..., n`: `borderA` (`v j = sigma_(s+j)`) and
  `borderB` (`v j = 1`). `normA`, `normB` are `(I_A, I_B)` as
  rationals; `m` is written `s + n` throughout, and `U_(s-1)`,
  `T_(m-1)` use ℕ subtraction (`s ≥ 1`, `m ≥ 2`).
* "consists of odd integers, with I_A prime to 3" is the existence of
  integers `IA`, `IB` equal to `normA`, `normB` with `Odd IA`,
  `Odd IB`, `¬ 3 ∣ IA`. Since the casts determine `IA`, `IB`, the
  remaining clauses hold for these integers.
* "If C = gcd(I_A,I_B) and (a,b) = (I_A/C,I_B/C)" is the universally
  quantified `C a b'` with `C = Int.gcd IA IB` and the integer
  quotients `a = IA / C`, `b' = IB / C` (exact, `C` dividing both);
  the primitive denominator is named `b'` to keep `b` for the bits.
* "C divides gcd(D_(s,n),D_(s+1,n))^2" presupposes that `D_(s,n)` and
  `D_(s+1,n)` are integers: it is rendered as the existence of
  integers `d₁ = D_(s,n)`, `d₂ = D_(s+1,n)` with
  `C ∣ (Int.gcd d₁ d₂)^2`.
* `v3(b) = U_(s-1)` is `padicValInt 3 b' = U_(s-1)`.
  `v2(b f_b - a)` is `Padic.valuation` of `b' * f_b - a` in `ℚ_[2]`,
  equated over ℤ with `(n+1) T_m - n T_(m-1)`; nonvanishing is
  stated separately.
* The margin is the real number
  `v2(b' f_b - a) - Real.logb 2 (max |a| |b'|)`; "for m >= 9n+5" and
  "for m >= 10n+5" are the hypotheses `9n+5 ≤ s+n`, `10n+5 ≤ s+n`, and
  the second bound is the real number `-(198n^2+129n)/12`.
-/
import Mathlib

namespace Collatz.L3435

/-- `B_j = ∑_(i=1..j) b_i`. -/
def bitSum (b : ℕ → ℕ) (j : ℕ) : ℕ :=
  ∑ i ∈ Finset.Icc 1 j, b i

/-- `T_j = 2j^2 + 8j + B_j`. -/
def expT (b : ℕ → ℕ) (j : ℕ) : ℕ :=
  2 * j ^ 2 + 8 * j + bitSum b j

/-- `U_j = 2j^2 + 7j + B_j`. -/
def expU (b : ℕ → ℕ) (j : ℕ) : ℕ :=
  2 * j ^ 2 + 7 * j + bitSum b j

/-- `c_j = 2^(T_j) / 3^(U_j)`. -/
def coef (b : ℕ → ℕ) (j : ℕ) : ℚ :=
  2 ^ expT b j / 3 ^ expU b j

/-- `f_b = ∑_(j≥0) c_j` in `ℚ_2`. -/
noncomputable def bank (b : ℕ → ℕ) : ℚ_[2] :=
  ∑' j, (coef b j : ℚ_[2])

/-- `sigma_j = ∑_(k<j) c_k`. -/
def partialSum (b : ℕ → ℕ) (j : ℕ) : ℚ :=
  ∑ k ∈ Finset.range j, coef b k

/-- `H_(s,n) = det(c_(s+i+j))_(i,j<n)`. -/
def hankel (b : ℕ → ℕ) (s n : ℕ) : ℚ :=
  (Matrix.of fun i j : Fin n => coef b (s + i + j)).det

/-- `a_(s,n) = n T_(s+n-1)`. -/
def aExp (b : ℕ → ℕ) (s n : ℕ) : ℕ :=
  n * expT b (s + n - 1)

/-- `e_(s,n) = ∑_(i<n) U_(s+2i)`. -/
def eExp (b : ℕ → ℕ) (s n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range n, expU b (s + 2 * i)

/-- `D_(s,n) = 3^(e_(s,n)) H_(s,n) / 2^(a_(s,n))`. -/
def normHankel (b : ℕ → ℕ) (s n : ℕ) : ℚ :=
  3 ^ eExp b s n * hankel b s n / 2 ^ aExp b s n

/-- The `(n+1)`-square border: first `n` rows `c_(s+i+j)`,
`j = 0, ..., n`, and last row `v j`. -/
def border (b : ℕ → ℕ) (s n : ℕ) (v : ℕ → ℚ) : ℚ :=
  (Matrix.of fun i j : Fin (n + 1) =>
    if (i : ℕ) < n then coef b (s + i + j) else v j).det

/-- `A`: the border with last row `sigma_(s+j)`. -/
def borderA (b : ℕ → ℕ) (s n : ℕ) : ℚ :=
  border b s n fun j => partialSum b (s + j)

/-- `B`: the border with last row `1`. -/
def borderB (b : ℕ → ℕ) (s n : ℕ) : ℚ :=
  border b s n fun _ => 1

/-- `I_A = 3^(e_(s+1,n) + U_(s-1)) A / 2^(a_(s,n))`. -/
def normA (b : ℕ → ℕ) (s n : ℕ) : ℚ :=
  3 ^ (eExp b (s + 1) n + expU b (s - 1)) * borderA b s n / 2 ^ aExp b s n

/-- `I_B = 3^(e_(s+1,n) + U_(s-1)) B / 2^(a_(s,n))`. -/
def normB (b : ℕ → ℕ) (s n : ℕ) : ℚ :=
  3 ^ (eExp b (s + 1) n + expU b (s - 1)) * borderB b s n / 2 ^ aExp b s n

/-- The margin `v2(b' f_b - a) - log_2(max(|a|, |b'|))`. -/
noncomputable def margin (b : ℕ → ℕ) (a b' : ℤ) : ℝ :=
  (Padic.valuation ((b' : ℚ_[2]) * bank b - (a : ℚ_[2])) : ℝ) -
    Real.logb 2 (max |(a : ℝ)| |(b' : ℝ)|)

/-- "C divides gcd(D_(s,n),D_(s+1,n))^2", the normalized Hankel
determinants being integers. -/
def pairContent (b : ℕ → ℕ) (s n : ℕ) (C : ℤ) : Prop :=
  ∃ d₁ d₂ : ℤ, normHankel b s n = d₁ ∧ normHankel b (s + 1) n = d₂ ∧
    C ∣ (Int.gcd d₁ d₂ : ℤ) ^ 2

/-- "v3(b) = U_(s-1), and v2(b f_b - a) = (n+1)T_m - nT_(m-1). In
particular b f_b - a is nonzero." -/
def pairValuations (b : ℕ → ℕ) (s n : ℕ) (a b' : ℤ) : Prop :=
  padicValInt 3 b' = expU b (s - 1) ∧
    Padic.valuation ((b' : ℚ_[2]) * bank b - (a : ℚ_[2])) =
      (n + 1 : ℤ) * expT b (s + n) - n * expT b (s + n - 1) ∧
    (b' : ℚ_[2]) * bank b - (a : ℚ_[2]) ≠ 0

/-- "For m >= 9n+5 its margin is strictly negative. For m >= 10n+5
that margin is less than -(198n^2+129n)/12." -/
def windowCutoff (b : ℕ → ℕ) (s n : ℕ) (a b' : ℤ) : Prop :=
  (9 * n + 5 ≤ s + n → margin b a b' < 0) ∧
    (10 * n + 5 ≤ s + n →
      margin b a b' < -((198 * (n : ℝ) ^ 2 + 129 * n) / 12))

/-- The full claim: for every binary depth sequence and all
`s, n ≥ 1`, the normalized border evaluations are odd integers with
`I_A` prime to 3, and their primitive pair satisfies the content
bound, the exact valuations, nonvanishing, and the window cutoff. -/
def statement : Prop :=
  ∀ b : ℕ → ℕ, b 0 = 0 → (∀ j, b j = 0 ∨ b j = 1) →
    ∀ s n : ℕ, 1 ≤ s → 1 ≤ n →
      ∃ IA IB : ℤ, normA b s n = IA ∧ normB b s n = IB ∧
        Odd IA ∧ Odd IB ∧ ¬ (3 : ℤ) ∣ IA ∧
        ∀ C a b' : ℤ, C = Int.gcd IA IB → a = IA / C → b' = IB / C →
          pairContent b s n C ∧ pairValuations b s n a b' ∧
            windowCutoff b s n a b'

end Collatz.L3435
