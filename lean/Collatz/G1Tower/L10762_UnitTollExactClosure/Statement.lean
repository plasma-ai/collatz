/-
Collatz/G1Tower/L10762_UnitTollExactClosure/Statement.lean -- the
statement of claim L10762 (unit-toll exact closure).

Wiki claim: wiki/theory/g1_tower/L10762_unit_toll_exact_closure.
Statement field: For an odd integer Q>=3, a toll sigma in {-1,1}, and a
nonempty word K_0,...,K_(t-1) of t positive integers, define
a_i=sum_{j<i}K_j for 0<=i<t, N=sum_{i<t}K_i,
S=sum_{i<t}Q^(t-1-i)2^a_i and Delta=2^N-Q^t. There is a positive
integer cycle with this word, 2^K_i m_(i+1)=Q m_i+sigma for 0<=i<t with
m_t=m_0, if and only if sigma*Delta>0 and |Delta| divides S. Its banks
are uniquely determined, all coprime to 2Q, and every displayed K_i is
the exact 2-adic valuation. All rotations have the same gcd(S,Delta).
For concatenated blocks A,B, with S_W and Delta_W the values of S and
Delta for a word W, len(W) its number of letters and sum(W) the sum of
its letters, S_AB=Q^len(B) S_A+2^sum(A) S_B and
Delta_AB=2^sum(A) Delta_B+Q^len(B) Delta_A.

Rendering notes:

* `Q` and `σ` are integers; "odd integer Q>=3" is `Odd Q` and `3 ≤ Q`,
  "toll sigma in {-1,1}" is `σ = 1 ∨ σ = -1`. A word is a `List ℕ`;
  "nonempty word of positive integers" is `K ≠ []` and `∀ k ∈ K, 1 ≤ k`,
  and `t` is `K.length`.
* `S` is `wordS Q K`, the displayed sum read literally over
  `i < t` with `a_i = (K.take i).sum`; `N` is `K.sum` and `Δ` is
  `wordDelta Q K = 2 ^ K.sum - Q ^ K.length`.
* A cycle is `m : ℕ → ℤ` read on the indices `0 ≤ i ≤ t` (`IsCycle`):
  the banks `m_i` for `i < t` are positive, `2 ^ K_i * m_(i+1) =
  Q * m_i + σ` for `i < t` (`K_i` is `K[i]`), and `m_t = m_0`. "Positive
  integer cycle" is the positivity of `m_0, ..., m_(t-1)`.
* "There is a positive integer cycle ... if and only if" is the first
  conjunct, an iff between `∃ m, IsCycle Q σ K m` and
  `0 < σ * Δ ∧ |Δ| ∣ S` (`|Δ|` is `Int.natAbs Δ` cast to ℤ).
* "Its banks are uniquely determined, all coprime to 2Q, and every
  displayed K_i is the exact 2-adic valuation" is stated for every
  cycle `m`: two cycles agree on `0 ≤ i ≤ t`, `Int.gcd (m i) (2 * Q) = 1`
  for `i < t`, and `padicValInt 2 (Q * m i + σ) = K_i` for `i < t`.
* "All rotations have the same gcd(S,Delta)" is
  `Int.gcd (wordS Q (K.rotate j)) (wordDelta Q (K.rotate j))` equal to
  the same for `K`, for every `j : ℕ` (`j = 0` is the word itself, and
  `rotate` wraps modulo the length).
* The concatenation laws are stated for all words `A`, `B`, with no
  nonemptiness or positivity requirement on the blocks (a strengthening
  of "blocks"), with `len` as `List.length` and `sum` as `List.sum`; the
  odd-`Q≥3` hypothesis is inherited from the enclosing quantifiers.
-/
import Mathlib

namespace Collatz.L10762

/-- `S = ∑_{i<t} Q^(t-1-i) 2^(a_i)` of a word `K` of length `t`, with
`a_i = ∑_{j<i} K_j = (K.take i).sum`. -/
def wordS (Q : ℤ) (K : List ℕ) : ℤ :=
  ∑ i ∈ Finset.range K.length, Q ^ (K.length - 1 - i) * 2 ^ (K.take i).sum

/-- `Δ = 2^N - Q^t` with `N = K.sum` and `t = K.length`. -/
def wordDelta (Q : ℤ) (K : List ℕ) : ℤ :=
  2 ^ K.sum - Q ^ K.length

/-- A positive integer cycle with word `K`: banks `m_0, ..., m_(t-1)` that
are positive integers with `2^(K_i) m_(i+1) = Q m_i + σ` for `i < t` and
`m_t = m_0`. -/
def IsCycle (Q σ : ℤ) (K : List ℕ) (m : ℕ → ℤ) : Prop :=
  (∀ i < K.length, 0 < m i) ∧
  (∀ (i : ℕ) (h : i < K.length), 2 ^ K[i] * m (i + 1) = Q * m i + σ) ∧
  m K.length = m 0

/-- The full claim: the cycle criterion with its bank properties and the
rotation gcd, and the concatenation laws. -/
def statement : Prop :=
  ∀ Q : ℤ, Odd Q → 3 ≤ Q → ∀ σ : ℤ, (σ = 1 ∨ σ = -1) →
    (∀ K : List ℕ, K ≠ [] → (∀ k ∈ K, 1 ≤ k) →
      ((∃ m : ℕ → ℤ, IsCycle Q σ K m) ↔
        (0 < σ * wordDelta Q K ∧ ((wordDelta Q K).natAbs : ℤ) ∣ wordS Q K)) ∧
      (∀ m : ℕ → ℤ, IsCycle Q σ K m →
        (∀ m' : ℕ → ℤ, IsCycle Q σ K m' → ∀ i ≤ K.length, m i = m' i) ∧
        (∀ i < K.length, Int.gcd (m i) (2 * Q) = 1) ∧
        (∀ (i : ℕ) (h : i < K.length), padicValInt 2 (Q * m i + σ) = K[i])) ∧
      (∀ j : ℕ, Int.gcd (wordS Q (K.rotate j)) (wordDelta Q (K.rotate j)) =
        Int.gcd (wordS Q K) (wordDelta Q K))) ∧
    (∀ A B : List ℕ,
      wordS Q (A ++ B) = Q ^ B.length * wordS Q A + 2 ^ A.sum * wordS Q B ∧
      wordDelta Q (A ++ B) =
        2 ^ A.sum * wordDelta Q B + Q ^ B.length * wordDelta Q A)

end Collatz.L10762
