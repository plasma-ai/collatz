/-
Collatz/G1Tower/L753_BinomialDivisorCoverage/Statement.lean -- the
statement of claim L753 (binomial divisor coverage).

Wiki claim: wiki/theory/g1_tower/L753_binomial_divisor_coverage.
Statement field: Let B_L be the rational polynomials B with B(0)=1 and
degree at most L that divide some finite product of factors
1-2^s z^p, where p>=1 and 0<=s<=p are integers. The
degree of that larger product is unrestricted. Put
J=ceil(L^(1/7)) and T=floor(L/(J+1)). For L>=1,
|B_L| <= (L+1)^(4J^6) (T+1)(4L^6)^T
=2^(O(L^(6/7) log(L+1))).
For M>L and c_0=1, c_(i+1)=2^(b_i)c_i with M-1
binary transitions, the number of words admitting a nonzero
contact pair P,Q of degrees at most L, with QH_M-P=0
mod z^M and Q a scalar times z^v times an element of B_L,
is at most (L+1)|B_L|2^L. Thus for L=floor(5M/8)
this class misses some words at every sufficiently large M,
even without any coefficient-height restriction. The disjoint
shifted logarithmic-depth windows admit one infinite choice
word missed at every sufficiently late window.

Rendering notes:

* `H_M` is the truncation `sum_{n<M} c_n z^n` of the coefficient
  sequence `c` of the word; a word `b : Fin (M - 1) -> Bool` carries
  `M - 1` binary transitions, and `IsCoeffs` is `c_0 = 1`,
  `c_(i+1) = 2^(b_i) c_i`. "Covered" (`Covered`) is the existence of
  such a `c` and a nonzero contact pair `P, Q` of degrees at most `L`
  with `z^M | Q H_M - P` and `Q = a z^v B` for a nonzero scalar `a`, a
  natural `v` and `B` in `B_L`.
* `B_L` is `BL L`: rational polynomials with `B(0) = 1` (`B.coeff 0 = 1`) of
  degree at most `L` dividing a finite product, over a list of exponent
  pairs `(p, s)` with `p >= 1` and `s <= p`, of the factors
  `1 - 2^s z^p` (repeated factors allowed, unrestricted product
  degree). `J` and `T` are `jParam` and `tParam`; the real power
  `L^(1/7)` is rendered with the ceiling `Nat.ceil`, and `T` by natural
  division.
* The card bound and its asymptotic form are separate conjuncts: the
  bound on `ncard (BL L)` is `cardBound L`, and
  `2^(O(L^(6/7) log(L+1)))` is the existence of a constant `C` with
  `cardBound L <= 2^(C L^(6/7) log(L+1))` for every `L >= 1`.
* The count of covered words is the `ncard` of the set of covered words
  at every `1 <= L < M`. "Misses some words at every sufficiently large
  `M`" is a threshold `M_0` and, for each `M >= M_0`, a word that is not
  covered at `L = 5 * M / 8` (natural division is the floor).
* The last sentence is stated for every placement `s` of the windows:
  window `n` consists of the `M_n - 1` transition indices
  `s_n, ..., s_n + M_n - 2`, with `M_n = windowLen n =
  ceil(16 * 2^n / (n + 6))`, and the windows with `n >= 11` pairwise
  disjoint. The statement carries the facts `M_n <= 2^n - 1` for
  `n >= 11` and `M_n -> infinity` beside it, and concludes one infinite
  choice word `beta` and an index `n_0` such that for every `n >= n_0`
  the window word `i |-> beta (s_n + i)` is not covered at
  `L = 5 * M_n / 8`.
-/
import Mathlib

namespace Collatz.L753

open Polynomial

/-- `B_L`: rational polynomials `B` with `B(0) = 1` and degree at most `L` that
divide a finite product of factors `1 - 2^s z^p`, `p >= 1`, `0 <= s <= p`. -/
def BL (L : ℕ) : Set ℚ[X] :=
  {B | B.coeff 0 = 1 ∧ B.natDegree ≤ L ∧
    ∃ l : List (ℕ × ℕ), (∀ ps ∈ l, 1 ≤ ps.1 ∧ ps.2 ≤ ps.1) ∧
      B ∣ (l.map fun ps => (1 : ℚ[X]) - C ((2 : ℚ) ^ ps.2) * X ^ ps.1).prod}

/-- `J = ceil(L^(1/7))`. -/
noncomputable def jParam (L : ℕ) : ℕ := ⌈(L : ℝ) ^ ((1 : ℝ) / 7)⌉₊

/-- `T = floor(L / (J + 1))`. -/
noncomputable def tParam (L : ℕ) : ℕ := L / (jParam L + 1)

/-- `(L+1)^(4 J^6) (T+1) (4 L^6)^T`. -/
noncomputable def cardBound (L : ℕ) : ℕ :=
  (L + 1) ^ (4 * jParam L ^ 6) * (tParam L + 1) * (4 * L ^ 6) ^ tParam L

/-- The word `b` (`M - 1` binary transitions) has coefficient sequence `c`:
`c_0 = 1`, `c_(i+1) = 2^(b_i) c_i`. -/
def IsCoeffs (M : ℕ) (b : Fin (M - 1) → Bool) (c : ℕ → ℚ) : Prop :=
  c 0 = 1 ∧ ∀ i : Fin (M - 1), c ((i : ℕ) + 1) = 2 ^ (if b i then 1 else 0) * c (i : ℕ)

/-- The word `b` admits a nonzero contact pair `P, Q` of degrees at most `L`,
`Q H_M - P = 0 mod z^M`, with `Q` a nonzero scalar times `z^v` times an element
of `B_L`. -/
def Covered (L M : ℕ) (b : Fin (M - 1) → Bool) : Prop :=
  ∃ c : ℕ → ℚ, IsCoeffs M b c ∧
    ∃ (P Q : ℚ[X]) (a : ℚ) (v : ℕ) (B : ℚ[X]),
      (P ≠ 0 ∨ Q ≠ 0) ∧ P.natDegree ≤ L ∧ Q.natDegree ≤ L ∧
      (X : ℚ[X]) ^ M ∣ Q * (∑ n ∈ Finset.range M, C (c n) * X ^ n) - P ∧
      a ≠ 0 ∧ B ∈ BL L ∧ Q = C a * X ^ v * B

/-- `M_n = ceil(16 k / d)` at `k = 2^n`, `d = n + 6`. -/
noncomputable def windowLen (n : ℕ) : ℕ := ⌈(16 * 2 ^ n : ℚ) / (n + 6)⌉₊

/-- The full claim: the finiteness and cardinality bound of `B_L`, its
subexponential size, the contact-word count, the missed words at
`L = floor(5M/8)`, the window-length facts, and the infinite choice word
missed at every sufficiently late window. -/
def statement : Prop :=
  (∀ L : ℕ, 1 ≤ L → (BL L).Finite ∧ (BL L).ncard ≤ cardBound L) ∧
  (∃ C : ℝ, ∀ L : ℕ, 1 ≤ L →
    (cardBound L : ℝ) ≤ (2 : ℝ) ^ (C * (L : ℝ) ^ ((6 : ℝ) / 7) * Real.log ((L : ℝ) + 1))) ∧
  (∀ L M : ℕ, 1 ≤ L → L < M →
    {b : Fin (M - 1) → Bool | Covered L M b}.ncard ≤ (L + 1) * (BL L).ncard * 2 ^ L) ∧
  (∃ M₀ : ℕ, ∀ M : ℕ, M₀ ≤ M → ∃ b : Fin (M - 1) → Bool, ¬ Covered (5 * M / 8) M b) ∧
  (∀ n : ℕ, 11 ≤ n → windowLen n ≤ 2 ^ n - 1) ∧
  Filter.Tendsto windowLen Filter.atTop Filter.atTop ∧
  (∀ s : ℕ → ℕ,
    (∀ n m : ℕ, 11 ≤ n → 11 ≤ m → n ≠ m →
      Disjoint (Set.Ico (s n) (s n + (windowLen n - 1)))
        (Set.Ico (s m) (s m + (windowLen m - 1)))) →
    ∃ (β : ℕ → Bool) (n₀ : ℕ), ∀ n : ℕ, n₀ ≤ n →
      ¬ Covered (5 * windowLen n / 8) (windowLen n)
        (fun i : Fin (windowLen n - 1) => β (s n + i)))

end Collatz.L753
