/-
Collatz/G0Cycles/L2507_OppositeAnchorConsumer/Statement.lean -- the
statement of claim L2507 (opposite-anchor consumer).

Wiki claim: wiki/theory/g0_cycles/L2507_opposite_anchor_consumer.
Statement field: Let K>=2, E>=1, Q=2^E and D=Q-3^K>0. Put T_i=ceil(Ei/K),
epsilon_i=T_(i+1)-T_i, (Mx)_i=2^epsilon_i*x_(i+1)-3*x_i,
and P_a(X)=sum_i a_i*2^T_i*X^(K-1-i). For nonzero integral f>=0,
let g=gcd(D,P_f(3)), h_t=sigma(2^t*f), F_0=X^K-Q,
F_+=X^(K+1)-3Q and F_-=3X^(K-1)-Q. Let core remove factors
2 and 3 from the absolute resultant, with core(0)=0; write
B(a)=core Res(F_0,P_a), A_+(a)=core Res(F_+,P_a), A_-(a)=core Res(F_-,P_a).
Both A_+(a) and A_-(a) are positive for every nonzero integral a>=0.
For a=f or h_t, all three cores are divisible by g. Hence C_2,
C_pm and C_pm0 defined on the card are positive multiples of g.
If M^(-1)f is integral, any of these certificates is at least D.
(The card defines C_2=gcd(A_+(f),B(h_0),A_+(h_0),B(h_1),A_+(h_1)),
C_pm=gcd(A_+(f),A_-(f)), C_pm0=gcd(C_pm,B(h_0),A_+(h_0),A_-(h_0)).)

Rendering notes:

* The data `T`, `Mq` (the matrix `M` over ℚ, so `M^(-1)` is `(Mq K E)⁻¹`),
  `IsForcing` ("nonzero integral f >= 0": `f : Fin K → ℤ`, entrywise
  nonnegative, `f ≠ 0`) and `IsStabilization` are those of claim L2494.
  `sigma` is any `σ` with `IsStabilization K E σ`: the statement
  quantifies over all such `σ`, and its second conjunct says that one
  exists (one does, by the uniqueness part of L2494), so the quantifier
  is not vacuous. `h_t = σ(2^t f)` is `hh σ f t`, with `(2 ^ t) • f` the
  natural-number multiple of the vector.
* `P_a` is `polyP K E a`, a polynomial in `ℤ[X]` whose `i`-th summand
  uses `T_i` for `i : Fin K` (so the exponent `K - 1 - i` is a natural
  subtraction that never truncates); `P_a(3)` is its evaluation at 3.
  `F_0`, `F_+`, `F_-` are `polyF0`, `polyFp`, `polyFm` in `ℤ[X]` with
  `Q = 2 ^ E`.
* `Res` is Mathlib's `Polynomial.resultant` over ℤ with its default
  Sylvester sizes (the actual natural degrees of both polynomials), so
  `Res(F, 0) = 0` as for the usual resultant.
* `core n` is `|n|` divided by `2 ^ v₂ * 3 ^ v₃`, where `v₂`, `v₃` are
  the exponents of 2 and 3 in `|n|` (`Nat.factorization`); it is a
  natural number, and `core 0 = 0` because `Nat.factorization 0 = 0`
  and natural division of `0` gives `0`.
* `g = gcd(D, P_f(3))` is `gg K E f := Int.gcd D (P_f(3))`, a natural
  number; "divisible by g" and "multiple of g" are divisibility in ℕ.
  Each of the certificates is the nested natural `Nat.gcd` of the
  listed cores, `C_2` as `cert2`, `C_pm` as `certPm` and `C_pm0` as
  `certPm0`; the cores `A_±`, `B` are `Aplus`, `Aminus`, `Bcore`.
* "For a = f or h_t" is quantification over all `a` with `a = f` or
  `a = h_t` for some `t`. "Positive multiples of g" is each certificate
  positive and divisible by `g`. "At least D" compares the integer
  `D` with the certificate cast to ℤ, under the hypothesis that every
  entry of `M^(-1) f` is an integer.
-/
import Mathlib
import Collatz.G0Cycles.L2494_BalancedClosureStabilization.Statement

namespace Collatz.L2507

open Collatz.L2494

/-- `P_a(X) = sum_i a_i 2^(T_i) X^(K-1-i)`. -/
noncomputable def polyP (K E : ℕ) (a : Fin K → ℤ) : Polynomial ℤ :=
  ∑ i : Fin K, Polynomial.C (a i * 2 ^ T K E i) * Polynomial.X ^ (K - 1 - (i : ℕ))

/-- `F_0 = X^K - Q` with `Q = 2^E`. -/
noncomputable def polyF0 (K E : ℕ) : Polynomial ℤ :=
  Polynomial.X ^ K - Polynomial.C (2 ^ E)

/-- `F_+ = X^(K+1) - 3Q`. -/
noncomputable def polyFp (K E : ℕ) : Polynomial ℤ :=
  Polynomial.X ^ (K + 1) - Polynomial.C (3 * 2 ^ E)

/-- `F_- = 3X^(K-1) - Q`. -/
noncomputable def polyFm (K E : ℕ) : Polynomial ℤ :=
  Polynomial.C 3 * Polynomial.X ^ (K - 1) - Polynomial.C (2 ^ E)

/-- `core n`: the absolute value of `n` with all factors 2 and 3 removed;
`core 0 = 0`. -/
def core (n : ℤ) : ℕ :=
  n.natAbs / (2 ^ n.natAbs.factorization 2 * 3 ^ n.natAbs.factorization 3)

/-- `B(a) = core Res(F_0, P_a)`. -/
noncomputable def Bcore (K E : ℕ) (a : Fin K → ℤ) : ℕ :=
  core (Polynomial.resultant (polyF0 K E) (polyP K E a))

/-- `A_+(a) = core Res(F_+, P_a)`. -/
noncomputable def Aplus (K E : ℕ) (a : Fin K → ℤ) : ℕ :=
  core (Polynomial.resultant (polyFp K E) (polyP K E a))

/-- `A_-(a) = core Res(F_-, P_a)`. -/
noncomputable def Aminus (K E : ℕ) (a : Fin K → ℤ) : ℕ :=
  core (Polynomial.resultant (polyFm K E) (polyP K E a))

/-- `g = gcd(D, P_f(3))`. -/
noncomputable def gg (K E : ℕ) (f : Fin K → ℤ) : ℕ :=
  Int.gcd (2 ^ E - 3 ^ K) ((polyP K E f).eval 3)

/-- `h_t = sigma(2^t f)`. -/
def hh {K : ℕ} (σ : (Fin K → ℤ) → (Fin K → ℤ)) (f : Fin K → ℤ) (t : ℕ) : Fin K → ℤ :=
  σ ((2 ^ t) • f)

/-- `C_2 = gcd(A_+(f), B(h_0), A_+(h_0), B(h_1), A_+(h_1))`. -/
noncomputable def cert2 (K E : ℕ) (σ : (Fin K → ℤ) → (Fin K → ℤ)) (f : Fin K → ℤ) : ℕ :=
  Nat.gcd (Aplus K E f) (Nat.gcd (Bcore K E (hh σ f 0)) (Nat.gcd (Aplus K E (hh σ f 0))
    (Nat.gcd (Bcore K E (hh σ f 1)) (Aplus K E (hh σ f 1)))))

/-- `C_pm = gcd(A_+(f), A_-(f))`. -/
noncomputable def certPm (K E : ℕ) (f : Fin K → ℤ) : ℕ :=
  Nat.gcd (Aplus K E f) (Aminus K E f)

/-- `C_pm0 = gcd(C_pm, B(h_0), A_+(h_0), A_-(h_0))`. -/
noncomputable def certPm0 (K E : ℕ) (σ : (Fin K → ℤ) → (Fin K → ℤ)) (f : Fin K → ℤ) : ℕ :=
  Nat.gcd (certPm K E f) (Nat.gcd (Bcore K E (hh σ f 0))
    (Nat.gcd (Aplus K E (hh σ f 0)) (Aminus K E (hh σ f 0))))

/-- The full claim. -/
def statement : Prop :=
  ∀ K E : ℕ, 2 ≤ K → 1 ≤ E → (0 : ℤ) < 2 ^ E - 3 ^ K →
    (∀ a : Fin K → ℤ, (∀ i, 0 ≤ a i) → a ≠ 0 →
      0 < Aplus K E a ∧ 0 < Aminus K E a) ∧
    (∃ σ, IsStabilization K E σ) ∧
    ∀ σ, IsStabilization K E σ → ∀ f : Fin K → ℤ, IsForcing f →
      (∀ a : Fin K → ℤ, (a = f ∨ ∃ t : ℕ, a = hh σ f t) →
        gg K E f ∣ Bcore K E a ∧ gg K E f ∣ Aplus K E a ∧ gg K E f ∣ Aminus K E a) ∧
      (0 < cert2 K E σ f ∧ gg K E f ∣ cert2 K E σ f) ∧
      (0 < certPm K E f ∧ gg K E f ∣ certPm K E f) ∧
      (0 < certPm0 K E σ f ∧ gg K E f ∣ certPm0 K E σ f) ∧
      ((∀ i, ∃ k : ℤ, (Mq K E)⁻¹.mulVec (fun j => (f j : ℚ)) i = k) →
        (2 ^ E - 3 ^ K : ℤ) ≤ (cert2 K E σ f : ℤ) ∧
        (2 ^ E - 3 ^ K : ℤ) ≤ (certPm K E f : ℤ) ∧
        (2 ^ E - 3 ^ K : ℤ) ≤ (certPm0 K E σ f : ℤ))

end Collatz.L2507
