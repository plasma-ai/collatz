/-
Collatz/G2Divergence/L169_IndexFixedRecordIdentity/Statement.lean -- the
statement of claim L169 (index-fixed record identity).

Wiki claim: wiki/theory/g2_divergence/div/L169_index_fixed_record_identity.
Statement field: Fix an odd prime p and a driver (q, d) with q = p and d in
{+1, -1} (drivers in scope: 3x+1 = (3, +1), 3n-1 = (3, -1),
5x+1 = (5, +1); in each case q n + d is even for odd n, so the
map is well defined). The odd-step map on odd positive integers
is n_{k+1} = (q n_k + d) / 2^{a_k} with letter
a_k = v_2(q n_k + d) >= 1 and prefix sums
A_k = a_0 + ... + a_{k-1} (A_0 = 0). The record at depth j >= 1
is R_{k,j} := (q n_k + d) mod p^j, an element of the accessible
coset {x mod p^j : x == d (mod p)} of size p^{j-1}; 2 is
invertible mod p^j and 2^{-1} denotes its inverse.
(a) INDEX-FIXED WINDOW IDENTITY: for every k >= j - 1,
R_{k,j} = d sum_{m=0}^{j-1} q^m 2^{-(A_k - A_{k-m})} (mod p^j).
Since A_k - A_{k-m} = a_{k-m} + ... + a_{k-1}, the right side
depends on exactly the window of the last j-1 letters BEFORE
index k, namely a_{k-j+1}, ..., a_{k-1} (the m = 0 term is the
constant d; the letter a_k itself does NOT enter).
(b) COCYCLE RECURSION (O(1) per step, valid for every k >= 0):
R_{k+1,j} = d + q 2^{-a_k} R_{k,j} (mod p^j).
(c) SEED WASHOUT: two solutions of the recursion with different
seeds differ at step k by q^k 2^{-A_k} (seed difference), and
q^k == 0 (mod p^j) for k >= j, so any seed agrees with the
orbit-true record from index j on; in particular records of
ABSTRACT letter words (no integers behind them) are well defined
by the recursion with seed R_0 = d, valid from index j.
[map: the odd-step map n -> (q n + d)/2^{v_2(q n + d)} on odd
positive integers, q = p an odd prime, d = +-1]

Rendering notes:

* The driver is `IsDriver p q d`: `p` a prime with `p ≠ 2`, `q = p`
  (kept as its own integer so the formulas read as the card's), and
  `d = 1 ∨ d = -1`. The three named drivers are instances; the claim is
  stated for every odd prime, as the field's "Fix an odd prime p" reads.
* The map, orbit, letters and prefix sums live on ℤ (the `d = -1`
  driver needs it): `oddStep q d n = (q n + d) / 2 ^ v_2(q n + d)` with
  `v_2` the integer 2-adic valuation `padicValInt 2`, `orbit q d n₀ k`
  is `n_k`, `letter q d n₀ k` is `a_k`, `prefixSum q d n₀ k` is `A_k`.
  The Core `syracuse` is the ℕ-valued `3x+1` map only, so it is not
  reused. Seeds are odd positive integers (`0 < n₀ ∧ Odd n₀`).
* The field's parenthetical well-definedness assertions (q n + d even
  for odd n; `a_k ≥ 1`; `n_{k+1}` an odd positive integer with
  `2 ^ a_k * n_{k+1} = q n_k + d` exactly) are the part
  `wellDefined`.
* "mod p^j" is read in `ZMod (p ^ j)`: the record `R_{k,j}` is the
  class `record p q d n₀ k j` of `q n_k + d`. The accessible coset is
  the set of classes whose least residue `x.val` is `≡ d (mod p)`, and
  "of size p^{j-1}" is its `Nat.card`. "2 is invertible mod p^j" is
  `2 * 2⁻¹ = 1` for ZMod's inverse `2⁻¹`; `2^{-e}` is `(2⁻¹) ^ e`.
  These setup assertions, with the record lying in the coset, are the
  part `recordSetup`; all depth-`j` parts carry `1 ≤ j`.
* (a) is `windowIdentity`: the identity itself (ℕ subtraction
  `A_k - A_{k-m}` is genuine, `m ≤ j - 1 ≤ k` and `A` is monotone), the
  displayed exponent identity `A_k - A_{k-m} = a_{k-m} + ... + a_{k-1}`
  (for every `m ≤ k`, as a sum over `Finset.Ico (k - m) k`), and the
  window dependence read as a function statement: two orbits of the same
  driver (or one orbit at two indices) whose letters agree on the
  windows `a_{k-i} = a'_{k'-i}` for `1 ≤ i ≤ j - 1` have equal depth-j
  records at `k, k' ≥ j - 1`. "Exactly" is read as "the right side is
  a function of that window and of nothing else" (a_k excluded); no
  claim that every window letter changes the value is made, and the
  identity itself shows the m = 0 term is the constant `d`.
* (b) is `cocycle`, for every `k`.
* (c) is `washout`. "Solutions of the recursion" are
  `recursionSol p j q d a S₀`, the sequence `S_0 = S₀`,
  `S_{k+1} = d + q 2^{-a_k} S_k` in `ZMod (p ^ j)` driven by a letter
  sequence `a : ℕ → ℕ` with `A_k = ∑_{i<k} a_i`. Its four conjuncts are
  the seed-difference identity, `q^k = 0` for `k ≥ j`, agreement of
  every seed with the orbit-true record from index `j` on (the recursion
  over the orbit's letters), and seed-independence from index `j` on for
  arbitrary abstract letter sequences (every seed agrees with the
  convention seed `d`). Abstract words are infinite sequences; a finite
  word of length `N` is any extension of it, since `S_k` for `k ≤ N`
  reads only `a_0, ..., a_{k-1}`. The abstract letters are not required
  to be `≥ 1` (a harmless widening: none of (c) uses it).
-/
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Int.GCD
import Mathlib.SetTheory.Cardinal.Finite

namespace Collatz.L169

/-- The driver hypotheses: `p` an odd prime, `q = p`, `d = ±1`. -/
def IsDriver (p : ℕ) (q d : ℤ) : Prop :=
  p.Prime ∧ p ≠ 2 ∧ q = p ∧ (d = 1 ∨ d = -1)

/-- The odd-step map `n ↦ (q n + d) / 2^{v_2(q n + d)}` of the driver
`(q, d)`, on ℤ. -/
def oddStep (q d n : ℤ) : ℤ :=
  (q * n + d) / 2 ^ padicValInt 2 (q * n + d)

/-- The orbit `n_k` of the seed `n₀` under the odd-step map. -/
def orbit (q d n₀ : ℤ) : ℕ → ℤ
  | 0 => n₀
  | k + 1 => oddStep q d (orbit q d n₀ k)

/-- The letter `a_k = v_2(q n_k + d)`. -/
def letter (q d n₀ : ℤ) (k : ℕ) : ℕ :=
  padicValInt 2 (q * orbit q d n₀ k + d)

/-- The prefix sum `A_k = a_0 + ... + a_{k-1}` (`A_0 = 0`). -/
def prefixSum (q d n₀ : ℤ) (k : ℕ) : ℕ :=
  ∑ i ∈ Finset.range k, letter q d n₀ i

/-- The record `R_{k,j} = (q n_k + d) mod p^j`, a class of `ZMod (p ^ j)`. -/
def record (p : ℕ) (q d n₀ : ℤ) (k j : ℕ) : ZMod (p ^ j) :=
  ((q * orbit q d n₀ k + d : ℤ) : ZMod (p ^ j))

/-- The accessible coset `{x mod p^j : x == d (mod p)}`. -/
def accessibleCoset (p j : ℕ) (d : ℤ) : Set (ZMod (p ^ j)) :=
  {x | ((x.val : ℕ) : ℤ) ≡ d [ZMOD p]}

/-- A solution of the recursion `S_{k+1} = d + q 2^{-a_k} S_k` over the
letter sequence `a`, from the seed `S₀`. -/
def recursionSol (p j : ℕ) (q d : ℤ) (a : ℕ → ℕ) (S₀ : ZMod (p ^ j)) :
    ℕ → ZMod (p ^ j)
  | 0 => S₀
  | k + 1 => (d : ZMod (p ^ j)) + (q : ZMod (p ^ j)) * (2⁻¹) ^ a k *
      recursionSol p j q d a S₀ k

/-- "in each case q n + d is even for odd n, so the map is well defined":
along the orbit of an odd positive seed every value is an odd positive
integer, every letter is `≥ 1`, and `2^{a_k} n_{k+1} = q n_k + d`. -/
def wellDefined : Prop :=
  ∀ p : ℕ, ∀ q d : ℤ, IsDriver p q d →
    (∀ n : ℤ, Odd n → Even (q * n + d)) ∧
    ∀ n₀ : ℤ, 0 < n₀ → Odd n₀ → ∀ k : ℕ,
      0 < orbit q d n₀ k ∧ Odd (orbit q d n₀ k) ∧ 1 ≤ letter q d n₀ k ∧
        2 ^ letter q d n₀ k * orbit q d n₀ (k + 1) = q * orbit q d n₀ k + d

/-- "an element of the accessible coset {x mod p^j : x == d (mod p)} of
size p^{j-1}; 2 is invertible mod p^j". -/
def recordSetup : Prop :=
  ∀ p : ℕ, ∀ q d : ℤ, IsDriver p q d → ∀ j : ℕ, 1 ≤ j →
    (2 : ZMod (p ^ j)) * 2⁻¹ = 1 ∧
    Nat.card (accessibleCoset p j d) = p ^ (j - 1) ∧
    ∀ n₀ : ℤ, 0 < n₀ → Odd n₀ → ∀ k : ℕ, record p q d n₀ k j ∈ accessibleCoset p j d

/-- (a) "for every k >= j - 1,
R_{k,j} = d sum_{m=0}^{j-1} q^m 2^{-(A_k - A_{k-m})} (mod p^j). Since
A_k - A_{k-m} = a_{k-m} + ... + a_{k-1}, the right side depends on exactly
the window of the last j-1 letters BEFORE index k". -/
def windowIdentity : Prop :=
  ∀ p : ℕ, ∀ q d : ℤ, IsDriver p q d →
    (∀ n₀ : ℤ, 0 < n₀ → Odd n₀ → ∀ j : ℕ, 1 ≤ j → ∀ k : ℕ, j - 1 ≤ k →
      record p q d n₀ k j =
        (d : ZMod (p ^ j)) * ∑ m ∈ Finset.range j,
          (q : ZMod (p ^ j)) ^ m * (2⁻¹) ^ (prefixSum q d n₀ k - prefixSum q d n₀ (k - m))) ∧
    (∀ n₀ : ℤ, ∀ k m : ℕ, m ≤ k →
      prefixSum q d n₀ k - prefixSum q d n₀ (k - m) =
        ∑ i ∈ Finset.Ico (k - m) k, letter q d n₀ i) ∧
    (∀ n₀ n₀' : ℤ, 0 < n₀ → Odd n₀ → 0 < n₀' → Odd n₀' →
      ∀ j : ℕ, 1 ≤ j → ∀ k k' : ℕ, j - 1 ≤ k → j - 1 ≤ k' →
      (∀ i : ℕ, 1 ≤ i → i ≤ j - 1 → letter q d n₀ (k - i) = letter q d n₀' (k' - i)) →
      record p q d n₀ k j = record p q d n₀' k' j)

/-- (b) "R_{k+1,j} = d + q 2^{-a_k} R_{k,j} (mod p^j)", for every `k`. -/
def cocycle : Prop :=
  ∀ p : ℕ, ∀ q d : ℤ, IsDriver p q d →
    ∀ n₀ : ℤ, 0 < n₀ → Odd n₀ → ∀ j : ℕ, 1 ≤ j → ∀ k : ℕ,
      record p q d n₀ (k + 1) j =
        (d : ZMod (p ^ j)) + (q : ZMod (p ^ j)) * (2⁻¹) ^ letter q d n₀ k *
          record p q d n₀ k j

/-- (c) "two solutions of the recursion with different seeds differ at
step k by q^k 2^{-A_k} (seed difference), and q^k == 0 (mod p^j) for
k >= j, so any seed agrees with the orbit-true record from index j on; in
particular records of ABSTRACT letter words (no integers behind them) are
well defined by the recursion with seed R_0 = d, valid from index j". -/
def washout : Prop :=
  ∀ p : ℕ, ∀ q d : ℤ, IsDriver p q d → ∀ j : ℕ, 1 ≤ j →
    (∀ (a : ℕ → ℕ) (S₀ S₀' : ZMod (p ^ j)) (k : ℕ),
      recursionSol p j q d a S₀ k - recursionSol p j q d a S₀' k =
        (q : ZMod (p ^ j)) ^ k * (2⁻¹) ^ (∑ i ∈ Finset.range k, a i) * (S₀ - S₀')) ∧
    (∀ k : ℕ, j ≤ k → (q : ZMod (p ^ j)) ^ k = 0) ∧
    (∀ n₀ : ℤ, 0 < n₀ → Odd n₀ → ∀ (S₀ : ZMod (p ^ j)) (k : ℕ), j ≤ k →
      recursionSol p j q d (letter q d n₀) S₀ k = record p q d n₀ k j) ∧
    (∀ (a : ℕ → ℕ) (S₀ : ZMod (p ^ j)) (k : ℕ), j ≤ k →
      recursionSol p j q d a S₀ k = recursionSol p j q d a (d : ZMod (p ^ j)) k)

/-- The full claim: the map's well-definedness, the record setup, the
index-fixed window identity (a), the cocycle recursion (b), and the seed
washout (c). -/
def statement : Prop :=
  wellDefined ∧ recordSetup ∧ windowIdentity ∧ cocycle ∧ washout

end Collatz.L169
