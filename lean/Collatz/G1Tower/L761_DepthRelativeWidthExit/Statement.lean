/-
Collatz/G1Tower/L761_DepthRelativeWidthExit/Statement.lean -- the
statement of claim L761 (depth-relative width exit).

Wiki claim: wiki/theory/g1_tower/L761_depth_relative_width_exit.
Statement field: Let a>d>=1 and M>=1 be integers, D=3^d, x=2^a,
0<q=x/D<1/4, and u=2^d/D. Let c_0=1 and
c_(i+1)/c_i in {1,2}, and put H_M=sum_(i<M)c_i z^i.
Suppose P,Q are integer polynomials of degrees at most ell<M,
QH_M-P is divisible by z^M, and Q(q) is nonzero. Set
N(Q)=sum_j |Q_j|2^(-j), E=N(Q)(2q)^M/(1-2q),
eta=|Q(q)|/E, xi=-(1-u)P(q)/Q(q), and
V=(2q-u)/(1-2q)+(1-u)/eta. If y=A/B is reduced with
B>0 odd and v_2(y+1)=d, then xi=y implies
B>=2^d/V>2^d eta/(1+eta).
In particular BV<2^d implies the nonvanishing of
I=B(D-2^d)P^h+A DQ^h, with homogenization to degree ell.
Along a sequence with d tending to infinity, bounded B and
2^d eta/(1+eta) tending to infinity, I is eventually nonzero.
No sign condition on y or xi is required. Moreover, if C bounds
the coefficient height of Q and
C D^ell/(1-q)<2^(aM-d), then xi itself has exact depth
v_2(xi+1)=d, has odd reduced denominator, and that denominator
is at least 2^d/V.

Rendering notes:

* One row datum `(a, d, M, ell, c, P, Q)` is a `RowData`; its
  hypotheses `d ≥ 1`, `d < a`, `M ≥ 1`, `q < 1/4`, `c_0 = 1`, the
  ratio condition, the degree bounds, `ell < M`, the contact
  `z^M ∣ Q H_M - P` and `Q(q) ≠ 0` are `RowData.Admissible`. The
  condition `0 < q` holds for every datum (`q = 2^a / 3^d`), so it is
  not a hypothesis.
* All the real quantities `q, u, N(Q), E, eta, xi, V` are rational
  numbers, so they are rendered exactly in `ℚ`; `Q(q)` and `P(q)` are
  `Polynomial.aeval` at the rational `q`.
* The coefficients `c_i` are `c : ℕ → ℤ` (`c_0 = 1` and the ratios force
  every `c_i` with `i < M` to be a power of two). The ratio condition
  `c_(i+1)/c_i ∈ {1,2}` is imposed, as a ratio in `ℚ`, only for
  `i + 1 < M`, the indices that `H_M` uses; this is the weakest reading.
  `H_M` is `RowData.H` in `ℤ[z]`, and divisibility by `z^M` is taken in
  `ℤ[z]` (for the monic `z^M` this is the same as in `ℚ[z]`).
* "Degrees at most ell" is `natDegree ≤ ell` (the zero polynomial
  included). `N(Q)` sums `|Q_j| / 2^j` over `j ≤ natDegree Q`, which is
  every nonzero term.
* `y = A/B` is given by integers `A, B` with `0 < B`, `B` odd and
  `gcd(A, B) = 1`, and `v_2(y+1) = d` is `padicValRat 2 (A/B + 1) = d`
  (`SeedAdmissible`). The chain `B ≥ 2^d/V > 2^d eta/(1+eta)` is
  asserted as both inequalities under the hypothesis `xi = y`.
* `P^h, Q^h` are the homogenizations to degree `ell` evaluated at
  `(x, D)`: `F^h = ∑_{j ≤ ell} F_j x^j D^(ell-j)` (`RowData.homog`), so
  `I` (`RowData.I`) is an integer. "BV < 2^d implies the nonvanishing of
  I" is stated for every seed `y = A/B` satisfying the hypotheses of the
  previous sentence.
* A sequence is `R : ℕ → RowData` with seeds `A, B : ℕ → ℤ`, every term
  admissible; "d tending to infinity" and "2^d eta/(1+eta) tending to
  infinity" are `Tendsto … atTop atTop`, "bounded B" is a uniform upper
  bound (each `B > 0`), and "eventually nonzero" is `∃ K, ∀ k ≥ K`.
* No sign condition is placed on `y` or `xi`.
* "C bounds the coefficient height of Q" is `|Q_j| ≤ C` for every `j`,
  with `C` real, and the height condition is stated in `ℝ`; the
  exponent `aM - d` is a natural number (`aM ≥ a > d`, no truncation).
  "Odd reduced denominator" and "that denominator" are `xi.den`.
-/
import Mathlib

namespace Collatz.L761

open Polynomial

/-- One row datum of the claim: the exponents `a, d`, the contact order
`M`, the degree bound `ell`, the coefficient prefix `c` and the integer
polynomials `P, Q`. -/
structure RowData where
  a : ℕ
  d : ℕ
  M : ℕ
  ell : ℕ
  c : ℕ → ℤ
  P : ℤ[X]
  Q : ℤ[X]

namespace RowData

variable (R : RowData)

/-- `D = 3^d`. -/
def D : ℕ := 3 ^ R.d

/-- `x = 2^a`. -/
def x : ℕ := 2 ^ R.a

/-- `q = x/D`. -/
def q : ℚ := (R.x : ℚ) / R.D

/-- `u = 2^d/D`. -/
def u : ℚ := (2 : ℚ) ^ R.d / R.D

/-- `H_M = ∑_{i<M} c_i z^i`. -/
noncomputable def H : ℤ[X] :=
  ∑ i ∈ Finset.range R.M, C (R.c i) * X ^ i

/-- `N(Q) = ∑_j |Q_j| 2^(-j)`. -/
noncomputable def normN : ℚ :=
  ∑ j ∈ Finset.range (R.Q.natDegree + 1), |(R.Q.coeff j : ℚ)| / 2 ^ j

/-- `E = N(Q) (2q)^M / (1-2q)`. -/
noncomputable def E : ℚ :=
  R.normN * (2 * R.q) ^ R.M / (1 - 2 * R.q)

/-- `eta = |Q(q)| / E`. -/
noncomputable def eta : ℚ :=
  |aeval R.q R.Q| / R.E

/-- `xi = -(1-u) P(q) / Q(q)`. -/
noncomputable def xi : ℚ :=
  -(1 - R.u) * aeval R.q R.P / aeval R.q R.Q

/-- `V = (2q-u)/(1-2q) + (1-u)/eta`. -/
noncomputable def V : ℚ :=
  (2 * R.q - R.u) / (1 - 2 * R.q) + (1 - R.u) / R.eta

/-- The homogenization of `F` to degree `ell`, evaluated at `(x, D)`:
`F^h = ∑_{j ≤ ell} F_j x^j D^(ell-j)`. -/
noncomputable def homog (F : ℤ[X]) : ℤ :=
  ∑ j ∈ Finset.range (R.ell + 1), F.coeff j * (R.x : ℤ) ^ j * (R.D : ℤ) ^ (R.ell - j)

/-- `I = B (D - 2^d) P^h + A D Q^h`. -/
noncomputable def I (A B : ℤ) : ℤ :=
  B * ((R.D : ℤ) - 2 ^ R.d) * R.homog R.P + A * R.D * R.homog R.Q

/-- The hypotheses on one row datum: `a > d ≥ 1`, `M ≥ 1`, `q < 1/4`,
`c_0 = 1` with `c_(i+1)/c_i ∈ {1,2}`, `deg P, deg Q ≤ ell < M`, the
contact `z^M ∣ Q H_M - P`, and `Q(q) ≠ 0`. -/
def Admissible : Prop :=
  1 ≤ R.d ∧ R.d < R.a ∧ 1 ≤ R.M ∧ R.q < 1 / 4 ∧ R.c 0 = 1 ∧
    (∀ i, i + 1 < R.M → ((R.c (i + 1) : ℚ) / R.c i) ∈ ({1, 2} : Set ℚ)) ∧
    R.P.natDegree ≤ R.ell ∧ R.Q.natDegree ≤ R.ell ∧ R.ell < R.M ∧
    X ^ R.M ∣ R.Q * R.H - R.P ∧ aeval R.q R.Q ≠ 0

end RowData

/-- The seed hypotheses: `y = A/B` is reduced with `B > 0` odd, and
`v_2(y+1) = d`. -/
def SeedAdmissible (d : ℕ) (A B : ℤ) : Prop :=
  0 < B ∧ Odd B ∧ Int.gcd A B = 1 ∧ padicValRat 2 ((A : ℚ) / B + 1) = d

/-- "If y=A/B is reduced with B>0 odd and v_2(y+1)=d, then xi=y implies
B>=2^d/V>2^d eta/(1+eta)." -/
def denominatorBound : Prop :=
  ∀ R : RowData, R.Admissible → ∀ A B : ℤ, SeedAdmissible R.d A B →
    R.xi = (A : ℚ) / B →
      (2 : ℚ) ^ R.d / R.V ≤ B ∧ (2 : ℚ) ^ R.d * R.eta / (1 + R.eta) < (2 : ℚ) ^ R.d / R.V

/-- "In particular BV<2^d implies the nonvanishing of
I=B(D-2^d)P^h+A DQ^h, with homogenization to degree ell." -/
def literalTest : Prop :=
  ∀ R : RowData, R.Admissible → ∀ A B : ℤ, SeedAdmissible R.d A B →
    (B : ℚ) * R.V < 2 ^ R.d → R.I A B ≠ 0

/-- "Along a sequence with d tending to infinity, bounded B and
2^d eta/(1+eta) tending to infinity, I is eventually nonzero." -/
def eventualNonvanishing : Prop :=
  ∀ (R : ℕ → RowData) (A B : ℕ → ℤ),
    (∀ k, (R k).Admissible ∧ SeedAdmissible (R k).d (A k) (B k)) →
    Filter.Tendsto (fun k => (R k).d) Filter.atTop Filter.atTop →
    (∃ Bmax : ℤ, ∀ k, B k ≤ Bmax) →
    Filter.Tendsto (fun k => (2 : ℚ) ^ (R k).d * (R k).eta / (1 + (R k).eta))
      Filter.atTop Filter.atTop →
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k → (R k).I (A k) (B k) ≠ 0

/-- "Moreover, if C bounds the coefficient height of Q and
C D^ell/(1-q)<2^(aM-d), then xi itself has exact depth v_2(xi+1)=d, has
odd reduced denominator, and that denominator is at least 2^d/V." -/
def rowDepth : Prop :=
  ∀ R : RowData, R.Admissible → ∀ C : ℝ, (∀ j, |(R.Q.coeff j : ℝ)| ≤ C) →
    C * (R.D : ℝ) ^ R.ell / (1 - (R.q : ℝ)) < (2 : ℝ) ^ (R.a * R.M - R.d) →
      padicValRat 2 (R.xi + 1) = R.d ∧ Odd R.xi.den ∧ (2 : ℚ) ^ R.d / R.V ≤ R.xi.den

/-- The full claim: the denominator lower bound at an exact-depth seed,
the literal nonvanishing test, its sequential consequence, and the exact
depth and denominator bound of the row value itself under the height
condition. -/
def statement : Prop :=
  denominatorBound ∧ literalTest ∧ eventualNonvanishing ∧ rowDepth

end Collatz.L761
