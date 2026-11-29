/-
Collatz/ModelsComputation/L12433_ExitCoalescencePayer/Statement.lean -- the
statement of claim L12433 (exit-coalescence payer).

Wiki claim: wiki/theory/models_computation/source_elimination/L12433_exit_coalescence_payer.
Statement field: Let T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. For an integer
j>=0 put N=181549864782+188286357654*j, A=2N/3+2,
R=(2^(N+36)-452462283127)/3^23+1 and Q=2^(A+63), and let
j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855.
If j=j* modulo 2^1161, then R and Q are canonical ranks (positive, even,
not divisible by 3), Q<R, and
T^(N+1201)(R-1)=T^(A+1228)(Q-1)=T^1165(3^A-10)=T^1165(3^(A+63)-1).

Rendering notes:

* `T` is `collatzT` from `Collatz.Core`; `T^k` is `collatzT^[k]`. All
  quantities live in `ℕ`: `j : ℕ` is the integer `j >= 0`, and the
  differences `2^(N+36) - C0`, `Q - 1`, `R - 1`, `3^A - 10` and
  `3^(A+63) - 1` are positive, so natural subtraction is exact.
* `A = 2N/3+2` and `R = (2^(N+36)-C0)/3^23+1` are integers in the
  prose; the divisions are natural-number division, and the conclusion
  asserts the exactness (`3 ∣ N`, `3^23 ∣ 2^(N+36)-C0`) as its first
  two conjuncts, so the quotients are the true integers.
* "`j = j*` modulo `2^1161`" is `j ≡ jStar [MOD 2^1161]`.
* A canonical rank is `CanonicalRank x`: positive, even, not divisible
  by 3.
* The statement is the conjunction, for every such `j`, of the two
  exactness facts, the canonicity of `R` and of `Q`, `Q < R`, and the
  three equalities of the displayed chain (each link its own conjunct).
-/
import Mathlib
import Collatz.Core

namespace Collatz.L12433

/-- The exponent `N = 181549864782 + 188286357654 j`. -/
def N (j : ℕ) : ℕ := 181549864782 + 188286357654 * j

/-- The donor exponent `A = 2N/3 + 2`. -/
def A (j : ℕ) : ℕ := 2 * N j / 3 + 2

/-- The source rank `R = (2^(N+36) - 452462283127)/3^23 + 1`. -/
def R (j : ℕ) : ℕ := (2 ^ (N j + 36) - 452462283127) / 3 ^ 23 + 1

/-- The donor rank `Q = 2^(A+63)`. -/
def Q (j : ℕ) : ℕ := 2 ^ (A j + 63)

/-- The guard residue `j*`. -/
def jStar : ℕ :=
  1459496671757834122103436258709470307111638647474261862182822545006511862668855

/-- A canonical rank: positive, even, not divisible by 3. -/
def CanonicalRank (x : ℕ) : Prop := 0 < x ∧ 2 ∣ x ∧ ¬ 3 ∣ x

/-- The claim: on the guard class `j ≡ j*` modulo `2^1161`, `N` and the
numerator of `R` are divisible as the prose divisions require, `R` and
`Q` are canonical ranks with `Q < R`, and the four iterates agree. -/
def statement : Prop :=
  ∀ j : ℕ, j ≡ jStar [MOD 2 ^ 1161] →
    3 ∣ N j ∧ 3 ^ 23 ∣ 2 ^ (N j + 36) - 452462283127 ∧
    CanonicalRank (R j) ∧ CanonicalRank (Q j) ∧ Q j < R j ∧
    collatzT^[N j + 1201] (R j - 1) = collatzT^[A j + 1228] (Q j - 1) ∧
    collatzT^[A j + 1228] (Q j - 1) = collatzT^[1165] (3 ^ A j - 10) ∧
    collatzT^[1165] (3 ^ A j - 10) = collatzT^[1165] (3 ^ (A j + 63) - 1)

end Collatz.L12433
