/-
Collatz/G1Tower/L769_SparseDyadicContactCount/Statement.lean -- the
statement of claim L769 (sparse dyadic contact count).

Wiki claim: wiki/theory/g1_tower/L769_sparse_dyadic_contact_count.
Statement field: Let M,L,s be integers with M>=1, 0<=L<M,
and 1<=s<=L+1. For each binary word
b_0,...,b_(M-2), put c_0=1,
c_i=2^(sum_(j<i)b_j) for 1<=i<M,
and H(z)=sum_(i=0)^(M-1)c_i z^i.
Let N(M,L,s) count those words for which there is a
nonzero real polynomial pair (P,Q) with
deg P,deg Q<=L, QH-P divisible by z^M,
and Q having at most s nonzero coefficients.
Then
N(M,L,s) <= 2^(L-1) sum_(j=1)^s 2^j binomial(L+1,j).

Consequently, if M tends to infinity,
L<=rho M for a fixed rho<1, and s=o(M), then
N(M,L,s)/2^(M-1) <= 2^(-(1-rho)M+o(M)).
In particular the sparse-denominator condition cannot
be supplied for every binary word at this degree scale,
even with unrestricted real coefficients and no height bound.

Rendering notes:

* `M`, `L`, `s` are natural numbers; the side conditions
  `M ≥ 1`, `L < M`, `1 ≤ s ≤ L + 1` are hypotheses of the count bound
  `countBound` (the lower bounds `0 ≤ L` and `M ≥ 1`, `s ≥ 1` make
  the integers natural).
* A binary word `b_0, …, b_(M-2)` is `b : Fin (M - 1) → Bool`, the
  letter `b_j` read as `0`/`1` through `Bool.toNat`; `M = 1` gives the
  single empty word. `c_i` is `cCoef b i`, the power of two whose
  exponent is the sum of the letters `b_j` with `j < i`; at `i = 0`
  the sum is empty, which is `c_0 = 1`.
* `H(z)` is `polyH b : ℝ[X]`. "Nonzero real polynomial pair" is
  `(P, Q) ≠ (0, 0)` with `P Q : ℝ[X]` (coefficients unrestricted
  reals, no height bound); `deg ≤ L` is `natDegree ≤ L` (which holds
  for the zero polynomial, as `deg 0 ≤ L` does); divisibility is
  `X ^ M ∣ Q * H - P` in `ℝ[X]`; "at most `s` nonzero coefficients"
  is `Q.support.card ≤ s`.
* `N(M,L,s)` is `countN M L s`, the cardinality of the set of words
  admitting such a pair (each word counted once).
* The bound is read in `ℝ`: `2^(L-1)` is the integer power
  `(2 : ℝ) ^ ((L : ℤ) - 1)` (so `L = 0` gives `1/2`), and
  `∑_(j=1)^s 2^j binomial(L+1,j)` is `supportSum L s`, a sum over
  `Finset.Icc 1 s`.
* The asymptotic consequence (`asymptoticBound`) is read along
  sequences `M k`, `L k`, `s k` (`k : ℕ`) with `M k → ∞`, a fixed real
  `rho < 1`, the side conditions and `L k ≤ rho * M k` holding
  eventually, and `s = o(M)` as `s =o[atTop] M` over `ℝ`. The
  conclusion `N/2^(M-1) <= 2^(-(1-rho)M+o(M))` is: there is a real
  sequence `e = o(M)` with `N(M k, L k, s k) / 2^(M k - 1) ≤
  2^(-(1-rho) M k + e k)` (real power) for all large `k`.
* "The sparse-denominator condition cannot be supplied for every
  binary word" is read as: for all large `k`,
  `N(M k, L k, s k) < 2^(M k - 1)`, the number of binary words, so
  some word admits no such pair.
-/
import Mathlib

namespace Collatz.L769

open Polynomial Filter Asymptotics

/-- `c_i = 2^(∑_(j<i) b_j)`; at `i = 0` the empty sum gives `c_0 = 1`. -/
noncomputable def cCoef {M : ℕ} (b : Fin (M - 1) → Bool) (i : ℕ) : ℝ :=
  2 ^ (∑ j ∈ Finset.univ.filter (fun j : Fin (M - 1) => (j : ℕ) < i), (b j).toNat)

/-- `H(z) = ∑_(i=0)^(M-1) c_i z^i`. -/
noncomputable def polyH {M : ℕ} (b : Fin (M - 1) → Bool) : ℝ[X] :=
  ∑ i ∈ Finset.range M, C (cCoef b i) * X ^ i

/-- The word admits a nonzero real pair `(P, Q)` with `deg P, deg Q ≤ L`,
`z^M ∣ QH - P`, and at most `s` nonzero coefficients in `Q`. -/
def HasRow (M L s : ℕ) (b : Fin (M - 1) → Bool) : Prop :=
  ∃ P Q : ℝ[X], (P, Q) ≠ (0, 0) ∧ P.natDegree ≤ L ∧ Q.natDegree ≤ L ∧
    X ^ M ∣ Q * polyH b - P ∧ Q.support.card ≤ s

/-- `N(M,L,s)`: the number of binary words admitting such a row. -/
noncomputable def countN (M L s : ℕ) : ℕ :=
  Nat.card {b : Fin (M - 1) → Bool // HasRow M L s b}

/-- `∑_(j=1)^s 2^j binomial(L+1,j)`. -/
noncomputable def supportSum (L s : ℕ) : ℝ :=
  ∑ j ∈ Finset.Icc 1 s, (2 : ℝ) ^ j * ((L + 1).choose j : ℝ)

/-- `N(M,L,s) <= 2^(L-1) ∑_(j=1)^s 2^j binomial(L+1,j)`. -/
def countBound : Prop :=
  ∀ M L s : ℕ, 1 ≤ M → L < M → 1 ≤ s → s ≤ L + 1 →
    (countN M L s : ℝ) ≤ (2 : ℝ) ^ ((L : ℤ) - 1) * supportSum L s

/-- The asymptotic consequence: along `M → ∞` with `L ≤ rho M`,
`rho < 1` and `s = o(M)`, `N/2^(M-1) <= 2^(-(1-rho)M+o(M))`, and some
binary word admits no such row. -/
def asymptoticBound : Prop :=
  ∀ ρ : ℝ, ρ < 1 → ∀ M L s : ℕ → ℕ,
    Tendsto (fun k => (M k : ℝ)) atTop atTop →
    (∀ᶠ k in atTop, 1 ≤ M k ∧ L k < M k ∧ 1 ≤ s k ∧ s k ≤ L k + 1) →
    (∀ᶠ k in atTop, (L k : ℝ) ≤ ρ * M k) →
    (fun k => (s k : ℝ)) =o[atTop] (fun k => (M k : ℝ)) →
    (∃ e : ℕ → ℝ, e =o[atTop] (fun k => (M k : ℝ)) ∧
      ∀ᶠ k in atTop, (countN (M k) (L k) (s k) : ℝ) / 2 ^ (M k - 1) ≤
        (2 : ℝ) ^ (-(1 - ρ) * M k + e k)) ∧
    ∀ᶠ k in atTop, countN (M k) (L k) (s k) < 2 ^ (M k - 1)

/-- The full claim: the count bound and its asymptotic consequence. -/
def statement : Prop :=
  countBound ∧ asymptoticBound

end Collatz.L769
