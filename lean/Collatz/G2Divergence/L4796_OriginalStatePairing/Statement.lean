/-
Collatz/G2Divergence/L4796_OriginalStatePairing/Statement.lean -- the
statement of claim L4796 (original-state pairing and guarded nonzero
certificates).

Wiki claim: wiki/theory/g2_divergence/L4796_original_state_pairing.
Statement field: Let a>b=2^t with a odd and t>=1, and M a positive odd integer.
Let y_0,...,y_m be ordinary integers with b y_(n+1)=a y_n+M e_n,
e_n in {0,1}, and let 0<=d<m. For B=sum_(i=0)^d beta_i X^i in Z[X],
put F=sum_(n=0)^(m-1) e_n X^n, A=(BF)_(<=d),
E_n=sum_i beta_i e_(n-i), and S_n=sum_i beta_i y_(n-i).
Then J=a^d(M A(b/a)+a y_0 B(b/a))=b^(d+1)S_(d+1).
If E_n=0 for d<n<m, then b^(m-d-1) divides S_(d+1).
If the same path is integral through m+q, define
D_q=sum_(j=0)^(q-1) a^(q-1-j)b^j E_(m+j). Then
b^q S_(m+q)=a^q S_m+M D_q; D_q not congruent to 0 modulo b^q
implies J!=0. On an infinite integral extension these tests eventually
certify every nonzero S_m.
On an infinite positive path put x=b/a, r=a/b, c=M/(a-b),
xi=y_0+(M/a)sum_(n>=0)e_n x^n. Then
|S_(d+1)| <= |xi r^(d+1)B(x)-(c/2)B(1)|+(c/2)||B||_1
<= xi r^(d+1)|B(x)|+c||B||_1.

Rendering notes:

* `a`, `b`, `t`, `M` are naturals with `b = 2 ^ t`, `1 ≤ t`, `b < a`,
  `Odd a`, `0 < M`, `Odd M`. The states `y` and digits `e` are total
  sequences `ℕ → ℤ` and `ℕ → ℕ`; the finite path `y_0, ..., y_m` is
  `IsPath a b M y e m` (digits at most 1 and the affine recurrence for
  every `n < m`), and "integral through `m + q`" is `IsPath ... (m + q)`.
  Values of `y` and `e` beyond what the path constrains are not used by
  any clause.
* `B` is the polynomial `polyB d β` of degree at most `d` with
  coefficients `β 0, ..., β d` (`β : ℕ → ℤ`, only `i ≤ d` read);
  `F = polyF m e`; `A = (B F)_(≤ d)` is `truncLE d` of the
  product (the coefficients of `X^0, ..., X^d`); `A(b/a)` and `B(b/a)` are evaluated in `ℚ`.
* `E_n = convE`, `S_n = stateS` read `e_(n-i)`, `y_(n-i)` only where
  `n - i ≥ 0` (`convE` skips `i > n`; `stateS` is only used at `n ≥ d`).
  `D_q = defectD`.
* "`D_q` not congruent to 0 modulo `b^q`" is `¬ (b : ℤ) ^ q ∣ D_q`. The
  sentence "D_q not congruent to 0 implies J != 0" is read on the path
  of the preceding sentences, that is, with the standing hypothesis
  `E_n = 0` for `d < n < m` (the proof's reduction from `J = 0` to
  `S_m = 0` uses it).
* "On an infinite integral extension these tests eventually certify
  every nonzero `S_m`" is: on a path with `IsPath ... n` for every `n`,
  for every `d ≤ m` and `β`, `S_m ≠ 0` gives a threshold `q0` such that
  `¬ b^q ∣ D_q` for all `q ≥ q0`.
* "Positive path" is `0 < y n` for every `n`, the path being infinite
  (`IsPath ... n` for every `n`). `ξ`, `x = b/a`, `r = a/b`,
  `c = M/(a-b)` are real; `ξ` uses the `tsum` of the (summable)
  series; `B(x)`, `B(1)` are `Polynomial.aeval` of `polyB d β` in `ℝ`;
  `‖B‖₁ = ∑_(i ≤ d) |β i|`. The bound `|S_(d+1)| ≤ ...` compares the
  real cast of `S_(d+1)`.
-/
import Mathlib

namespace Collatz.L4796

/-- The finite path conditions: digits `e k ∈ {0,1}` and the affine
recurrence `b y_(k+1) = a y_k + M e_k` for every `k < n`. -/
def IsPath (a b M : ℕ) (y : ℕ → ℤ) (e : ℕ → ℕ) (n : ℕ) : Prop :=
  ∀ k, k < n → e k ≤ 1 ∧ (b : ℤ) * y (k + 1) = a * y k + M * e k

/-- The polynomial `B = ∑_(i=0)^d β_i X^i`. -/
noncomputable def polyB (d : ℕ) (β : ℕ → ℤ) : Polynomial ℤ :=
  ∑ i ∈ Finset.range (d + 1), Polynomial.C (β i) * Polynomial.X ^ i

/-- The digit polynomial `F = ∑_(n=0)^(m-1) e_n X^n`. -/
noncomputable def polyF (m : ℕ) (e : ℕ → ℕ) : Polynomial ℤ :=
  ∑ n ∈ Finset.range m, Polynomial.C (e n : ℤ) * Polynomial.X ^ n

/-- The truncation `P_(≤ d)` keeping the coefficients of `X^0, ..., X^d`. -/
noncomputable def truncLE (d : ℕ) (P : Polynomial ℤ) : Polynomial ℤ :=
  ∑ k ∈ Finset.range (d + 1), Polynomial.monomial k (P.coeff k)

/-- The truncated product `A = (B F)_(≤ d)`. -/
noncomputable def polyA (d : ℕ) (β : ℕ → ℤ) (m : ℕ) (e : ℕ → ℕ) : Polynomial ℤ :=
  truncLE d (polyB d β * polyF m e)

/-- `E_n = ∑_i β_i e_(n-i)`, with terms `i > n` absent. -/
def convE (d : ℕ) (β : ℕ → ℤ) (e : ℕ → ℕ) (n : ℕ) : ℤ :=
  ∑ i ∈ Finset.range (d + 1), if i ≤ n then β i * (e (n - i) : ℤ) else 0

/-- `S_n = ∑_i β_i y_(n-i)`. -/
def stateS (d : ℕ) (β : ℕ → ℤ) (y : ℕ → ℤ) (n : ℕ) : ℤ :=
  ∑ i ∈ Finset.range (d + 1), β i * y (n - i)

/-- `D_q = ∑_(j=0)^(q-1) a^(q-1-j) b^j E_(m+j)`. -/
def defectD (a b : ℕ) (d : ℕ) (β : ℕ → ℤ) (e : ℕ → ℕ) (m q : ℕ) : ℤ :=
  ∑ j ∈ Finset.range q, (a : ℤ) ^ (q - 1 - j) * (b : ℤ) ^ j * convE d β e (m + j)

/-- `J = a^d (M A(b/a) + a y_0 B(b/a))`, evaluated in `ℚ`. -/
noncomputable def bigJ (a b M : ℕ) (y : ℕ → ℤ) (e : ℕ → ℕ) (m d : ℕ)
    (β : ℕ → ℤ) : ℚ :=
  (a : ℚ) ^ d * ((M : ℚ) * Polynomial.aeval ((b : ℚ) / a) (polyA d β m e)
    + a * y 0 * Polynomial.aeval ((b : ℚ) / a) (polyB d β))

/-- `ξ = y_0 + (M/a) ∑_(n≥0) e_n x^n` with `x = b/a`, in `ℝ`. -/
noncomputable def xiReal (a b M : ℕ) (y : ℕ → ℤ) (e : ℕ → ℕ) : ℝ :=
  y 0 + ((M : ℝ) / a) * ∑' n, (e n : ℝ) * ((b : ℝ) / a) ^ n

/-- `‖B‖₁ = ∑_(i ≤ d) |β_i|`. -/
def normOne (d : ℕ) (β : ℕ → ℤ) : ℝ :=
  ∑ i ∈ Finset.range (d + 1), |(β i : ℝ)|

/-- Claim L4796. -/
def statement : Prop :=
  ∀ a b t M : ℕ, b = 2 ^ t → 1 ≤ t → b < a → Odd a → 0 < M → Odd M →
    (∀ (m d : ℕ) (y : ℕ → ℤ) (e : ℕ → ℕ) (β : ℕ → ℤ),
        IsPath a b M y e m → d < m →
        bigJ a b M y e m d β = (b : ℚ) ^ (d + 1) * (stateS d β y (d + 1) : ℚ) ∧
        ((∀ n, d < n → n < m → convE d β e n = 0) →
          (b : ℤ) ^ (m - d - 1) ∣ stateS d β y (d + 1)) ∧
        ∀ q, IsPath a b M y e (m + q) →
          (b : ℤ) ^ q * stateS d β y (m + q)
              = (a : ℤ) ^ q * stateS d β y m + M * defectD a b d β e m q ∧
          ((∀ n, d < n → n < m → convE d β e n = 0) →
            ¬ (b : ℤ) ^ q ∣ defectD a b d β e m q →
            bigJ a b M y e m d β ≠ 0)) ∧
    (∀ (m d : ℕ) (y : ℕ → ℤ) (e : ℕ → ℕ) (β : ℕ → ℤ),
        (∀ n, IsPath a b M y e n) → d ≤ m → stateS d β y m ≠ 0 →
        ∃ q0 : ℕ, ∀ q, q0 ≤ q → ¬ (b : ℤ) ^ q ∣ defectD a b d β e m q) ∧
    (∀ (d : ℕ) (y : ℕ → ℤ) (e : ℕ → ℕ) (β : ℕ → ℤ),
        (∀ n, IsPath a b M y e n) → (∀ n, 0 < y n) →
        |(stateS d β y (d + 1) : ℝ)|
            ≤ |xiReal a b M y e * ((a : ℝ) / b) ^ (d + 1)
                  * Polynomial.aeval ((b : ℝ) / a) (polyB d β)
                - ((M : ℝ) / (a - b)) / 2 * Polynomial.aeval (1 : ℝ) (polyB d β)|
              + ((M : ℝ) / (a - b)) / 2 * normOne d β ∧
        |xiReal a b M y e * ((a : ℝ) / b) ^ (d + 1)
                  * Polynomial.aeval ((b : ℝ) / a) (polyB d β)
                - ((M : ℝ) / (a - b)) / 2 * Polynomial.aeval (1 : ℝ) (polyB d β)|
              + ((M : ℝ) / (a - b)) / 2 * normOne d β
            ≤ xiReal a b M y e * ((a : ℝ) / b) ^ (d + 1)
                  * |Polynomial.aeval ((b : ℝ) / a) (polyB d β)|
              + ((M : ℝ) / (a - b)) * normOne d β)

end Collatz.L4796
