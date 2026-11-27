/-
Collatz/G1Tower/L759_DenominatorExitCertificate/Statement.lean -- the
statement of claim L759 (denominator exit certificate).

Wiki claim: wiki/theory/g1_tower/L759_denominator_exit_certificate.
Statement field: For a nonzero integer n, let n_[6] be the positive part of |n|
left after removing all factors 2 and 3. Let d>=1, a>=1,
D=3^d, x=2^a, q=x/D, and N=D-2^d.
Let P,Q in Z[z], Q(q)!=0, and h=deg Q.
Suppose U,V in Z[z], s>=0 and m!=0 satisfy
UP+VQ=m z^s. Put J=D^h Q(q), a nonzero integer,
and xi=-(N/D)P(q)/Q(q).
The part of the reduced denominator of xi coprime to 6 is
at least J_[6]/(m_[6] gcd(J_[6],N)), and therefore
at least J_[6]/(m_[6] N).
Consequently, along any sequence of such data for which this
lower bound tends to infinity, xi eventually differs from
every assigned rational number y whose reduced denominator
divides one fixed integer b. There is no sign restriction on y.

Rendering notes:

* `n_[6]` is `part6 n`, the iterated `ordCompl` (`k / p ^ v_p(k)`) of
  `|n|` at `p = 2` and then `p = 3`; it is defined for every integer
  (`part6 0 = 0`) and used only at nonzero integers.
* One datum `(d, a, P, Q, U, V, s, m)` is a `CertData`; its hypotheses
  `d ≥ 1`, `a ≥ 1`, `Q(q) ≠ 0`, `m ≠ 0` and `UP + VQ = m z^s` in `ℤ[z]`
  are `CertData.Admissible`. `s ≥ 0` is `s : ℕ`. Evaluation at the
  rational `q = 2^a / 3^d` is `Polynomial.aeval`.
* `N = D - 2^d` is the natural number `3^d - 2^d` (no truncation, since
  `2^d ≤ 3^d`); `gcd(J_[6], N)` is `Nat.gcd`.
* `h = deg Q` is `Q.natDegree` (`Q ≠ 0` since `Q(q) ≠ 0`). "Put
  J = D^h Q(q), a nonzero integer" renders `J` as the integer
  `∑_{i ≤ h} Q_i x^i D^(h-i)` together with the asserted clauses
  `(J : ℚ) = D^h Q(q)` and `J ≠ 0`.
* "The part of the reduced denominator of xi coprime to 6" is
  `part6 xi.den`, with `xi.den` the reduced denominator of the rational
  `xi`. Both lower bounds are rational numbers, compared in `ℚ`.
* "This lower bound" in the consequence is the first bound
  `J_[6]/(m_[6] gcd(J_[6],N))` (`CertData.bound`): its divergence is
  implied by that of the weaker `J_[6]/(m_[6] N)`, so this is the
  stronger reading. A sequence of data is `E : ℕ → CertData` with every
  term admissible, and "tends to infinity" is `Tendsto … atTop atTop`.
* "Eventually differs from every assigned rational number y whose reduced
  denominator divides one fixed integer b" is uniform in `y`: for each
  fixed nonzero integer `b` there is `K` with `xi_k ≠ y` for all `k ≥ K`
  and all `y : ℚ` with `y.den ∣ b`; this covers any assignment `k ↦ y_k`.
  The integer `b` is nonzero, since every denominator divides `0`. No
  sign condition is placed on `y`.
-/
import Mathlib

namespace Collatz.L759

open Polynomial

/-- `n_[6]`: the positive part of `|n|` left after removing all factors 2
and 3, i.e. `ordCompl[3] (ordCompl[2] |n|)`, where
`ordCompl[p] k = k / p ^ (k.factorization p)`. -/
def part6 (n : ℤ) : ℕ :=
  ordCompl[3] (ordCompl[2] n.natAbs)

/-- One datum of the claim: the exponents `d, a`, the integer polynomials
`P, Q, U, V`, the monomial exponent `s` and the constant `m`. -/
structure CertData where
  d : ℕ
  a : ℕ
  P : ℤ[X]
  Q : ℤ[X]
  U : ℤ[X]
  V : ℤ[X]
  s : ℕ
  m : ℤ

namespace CertData

variable (E : CertData)

/-- `D = 3^d`. -/
def D : ℕ := 3 ^ E.d

/-- `x = 2^a`. -/
def x : ℕ := 2 ^ E.a

/-- `q = x/D`. -/
def q : ℚ := (E.x : ℚ) / E.D

/-- `N = D - 2^d`. -/
def N : ℕ := E.D - 2 ^ E.d

/-- `h = deg Q`. -/
noncomputable def h : ℕ := E.Q.natDegree

/-- `J = D^h Q(q)` as the integer `∑_{i ≤ h} Q_i x^i D^(h-i)`. -/
noncomputable def J : ℤ :=
  ∑ i ∈ Finset.range (E.h + 1), E.Q.coeff i * (E.x : ℤ) ^ i * (E.D : ℤ) ^ (E.h - i)

/-- `xi = -(N/D) P(q)/Q(q)`. -/
noncomputable def xi : ℚ :=
  -((E.N : ℚ) / E.D) * (aeval E.q E.P / aeval E.q E.Q)

/-- The hypotheses on one datum: `d ≥ 1`, `a ≥ 1`, `Q(q) ≠ 0`, `m ≠ 0`,
and the monomial Bezout certificate `UP + VQ = m z^s` in `ℤ[z]`. -/
def Admissible : Prop :=
  1 ≤ E.d ∧ 1 ≤ E.a ∧ aeval E.q E.Q ≠ 0 ∧ E.m ≠ 0 ∧
    E.U * E.P + E.V * E.Q = C E.m * X ^ E.s

/-- The lower bound `J_[6]/(m_[6] gcd(J_[6],N))`. -/
noncomputable def bound : ℚ :=
  (part6 E.J : ℚ) / ((part6 E.m : ℚ) * (Nat.gcd (part6 E.J) E.N : ℚ))

/-- The weaker lower bound `J_[6]/(m_[6] N)`. -/
noncomputable def weakBound : ℚ :=
  (part6 E.J : ℚ) / ((part6 E.m : ℚ) * (E.N : ℚ))

end CertData

/-- "Put J = D^h Q(q), a nonzero integer ... The part of the reduced
denominator of xi coprime to 6 is at least J_[6]/(m_[6] gcd(J_[6],N)),
and therefore at least J_[6]/(m_[6] N)." -/
def denominatorBound : Prop :=
  ∀ E : CertData, E.Admissible →
    (E.J : ℚ) = (E.D : ℚ) ^ E.h * aeval E.q E.Q ∧ E.J ≠ 0 ∧
      E.bound ≤ (part6 E.xi.den : ℚ) ∧ E.weakBound ≤ (part6 E.xi.den : ℚ)

/-- "Along any sequence of such data for which this lower bound tends to
infinity, xi eventually differs from every assigned rational number y whose
reduced denominator divides one fixed integer b. There is no sign
restriction on y." -/
def eventualExit : Prop :=
  ∀ E : ℕ → CertData, (∀ k, (E k).Admissible) →
    Filter.Tendsto (fun k => (E k).bound) Filter.atTop Filter.atTop →
    ∀ b : ℤ, b ≠ 0 → ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ∀ y : ℚ, (y.den : ℤ) ∣ b → (E k).xi ≠ y

/-- The full claim: the denominator lower bounds for every admissible
datum, and the eventual exit from every rational of bounded denominator
along any sequence of data whose bound diverges. -/
def statement : Prop :=
  denominatorBound ∧ eventualExit

end Collatz.L759
