/-
Collatz/G1Tower/L3480_NonlinearOrbitCertificate/Statement.lean -- the
statement of claim L3480 (nonlinear orbit-value certificates without
real convergence).

Wiki claim: wiki/theory/g1_tower/L3480_nonlinear_orbit_certificate.
Statement field: Let p >= 3 be odd, e in {-1,1}, and let a positive integer orbit
follow T(x)=(p*x+e)/2 on odd x and T(x)=x/2 on even x through its
odd step numbered M. Put N=(p-2)*x_0+e, E_n equal to the number of
even steps before odd step n, E_-1=0, c_n=2^E_n-2^E_(n-1),
f(q)=sum c_n*q^n, and W_n=2^E_n*((p-2)*x_(n+E_n)+e)/2.
For integers D>=1 and 0<=L<M, let A_1,...,A_D in Z[q], of degree
at most L, satisfy [sum A_k*f^k]_n=0 for L<n<=M, and let B be the
degree-L truncation. With a_k=p^L*A_k(2/p), b=p^L*B(2/p), the
integer C=sum a_k*(-e*N)^k-b equals -e*2^(L+1)*X_L, where
X=W*sum_(k=1)^D A_k*sum_(j=0)^(k-1) f^(k-1-j)*(-e*N)^j.
It is divisible by 2^(M+1+sigma_D(M-L)), where sigma_D(m) is the
minimum of E_n0+sum_(i=1)^(r-1)E_(ni-1) over 1<=r<=D and
nonnegative n_0+...+n_(r-1)=m. In particular sigma_D(m) >=
E_(ceil(m/D)-1). For e=1, A nonzero, and H=max H(A_k),
|C| < (2p/(p-2))*p^L*H*(N+f_(<=L)(2/p))^D. If the orbit values
before odd step L are pairwise distinct, this is at most the same
expression with N*(L+E_L+1) in place of N+f_(<=L)(2/p).
All coefficients and identities used here are truncated through M.

Rendering notes:

* The positive integer orbit is `orbit p e x₀ : ℕ → ℤ`, iterated by
  `orbitStep` (integer division, exact by the parity split) from
  `0 < x₀`; "through its odd step numbered M" is the prefix of this
  infinite orbit up to that step (odd steps recur forever, so every
  finite orbit prefix is of this form). `p : ℕ` is the odd multiplier
  and `e : ℤ` the sign.
* Odd steps are numbered from 0: `oddTime n` is the time of the `n`-th
  odd value (`Nat.nth`), `E n` counts the even values before it
  (`Nat.count`), and `Eprev n` is `E_(n-1)` with `E_(-1) = 0`. Thus
  `c n = 2^E_n - 2^E_(n-1)`, and `W n` is read with `x_(n+E_n)`, as in
  the statement.
* `f`, `W` and `X` are the truncated polynomials in `ℤ[X]` through
  coefficient `M` (`fpoly`, `wpoly`, `xPoly`); `A : ℕ → ℤ[X]` is read
  only at `k ∈ [1, D]`, with the degree and window hypotheses imposed
  there. `[·]_n` is `Polynomial.coeff`, and `B` is the degree-`L`
  truncation of `∑ A_k f^k` (`truncPoly`).
* `a_k = p^L A_k(2/p)` and `b = p^L B(2/p)` are evaluated in `ℚ`
  (`aCoeff`; `b` is written inline); "the integer `C`" is `∃ C : ℤ` equal to the
  rational expression `∑ a_k (-eN)^k - b`, and the equality with
  `-e 2^(L+1) X_L` and the divisibility are stated for that `C`.
* `sigma_D(m)` is `sigmaD`, the least value of `E_n0 + ∑_(i=1)^(r-1)
  E_(n_i-1)` over `1 ≤ r ≤ D` and `n : ℕ → ℕ` with `∑_(i<r) n_i = m`
  (`Nat.sInf` of a nonempty set); the "in particular" bound is stated
  for every `m`, with `ceil(m/D)` as `Nat.ceil`.
* `H(A_k)` is the largest absolute coefficient (`height`), `H` is the
  maximum over `k ∈ [1, D]`, "A nonzero" is that some `A_k ≠ 0`, and
  the size bounds are inequalities in `ℚ`. The last bound is stated as
  the comparison of the two expressions, under injectivity of the orbit
  on the times before odd step `L`, namely `t < L + E_L`.
-/
import Mathlib

namespace Collatz.L3480

open Polynomial

section Defs

variable (p : ℕ) (e x₀ : ℤ)

/-- The step `T(x) = (p x + e)/2` on odd `x` and `T(x) = x/2` on even `x`. -/
def orbitStep (x : ℤ) : ℤ :=
  if Even x then x / 2 else (p * x + e) / 2

/-- The orbit `x_0, x_1, ...` of `T` from `x₀`. -/
def orbit : ℕ → ℤ
  | 0 => x₀
  | t + 1 => orbitStep p e (orbit t)

/-- The time `t` of odd step number `n` (numbered from 0). -/
noncomputable def oddTime (n : ℕ) : ℕ :=
  Nat.nth (fun t => Odd (orbit p e x₀ t)) n

/-- `E_n`: the number of even steps before odd step `n`. -/
noncomputable def E (n : ℕ) : ℕ :=
  Nat.count (fun t => Even (orbit p e x₀ t)) (oddTime p e x₀ n)

/-- `E_(n-1)`, with `E_(-1) = 0`. -/
noncomputable def Eprev : ℕ → ℕ
  | 0 => 0
  | n + 1 => E p e x₀ n

/-- `c_n = 2^E_n - 2^E_(n-1)`. -/
noncomputable def cc (n : ℕ) : ℤ :=
  2 ^ E p e x₀ n - 2 ^ Eprev p e x₀ n

/-- `N = (p-2) x_0 + e`. -/
def nOrb : ℤ :=
  (p - 2) * x₀ + e

/-- `W_n = 2^E_n ((p-2) x_(n+E_n) + e)/2`. -/
noncomputable def WW (n : ℕ) : ℤ :=
  (2 ^ E p e x₀ n * ((p - 2) * orbit p e x₀ (n + E p e x₀ n) + e)) / 2

/-- `f = ∑_(n≤M) c_n q^n`. -/
noncomputable def fpoly (M : ℕ) : ℤ[X] :=
  ∑ n ∈ Finset.range (M + 1), C (cc p e x₀ n) * X ^ n

/-- `W = ∑_(n≤M) W_n q^n`. -/
noncomputable def wpoly (M : ℕ) : ℤ[X] :=
  ∑ n ∈ Finset.range (M + 1), C (WW p e x₀ n) * X ^ n

/-- `∑_(k=1)^D A_k f^k`. -/
noncomputable def pf (D M : ℕ) (A : ℕ → ℤ[X]) : ℤ[X] :=
  ∑ k ∈ Finset.Icc 1 D, A k * fpoly p e x₀ M ^ k

/-- `S = ∑_(k=1)^D A_k ∑_(j=0)^(k-1) f^(k-1-j) (-eN)^j`. -/
noncomputable def sPoly (D M : ℕ) (A : ℕ → ℤ[X]) : ℤ[X] :=
  ∑ k ∈ Finset.Icc 1 D, A k *
    ∑ j ∈ Finset.range k, fpoly p e x₀ M ^ (k - 1 - j) * C ((-e * nOrb p e x₀) ^ j)

/-- `X = W S`. -/
noncomputable def xPoly (D M : ℕ) (A : ℕ → ℤ[X]) : ℤ[X] :=
  wpoly p e x₀ M * sPoly p e x₀ D M A

end Defs

/-- The degree-`L` truncation of a polynomial. -/
noncomputable def truncPoly (L : ℕ) (P : ℤ[X]) : ℤ[X] :=
  ∑ n ∈ Finset.range (L + 1), C (P.coeff n) * X ^ n

/-- `a_k = p^L A_k(2/p)`, evaluated in `ℚ`. -/
noncomputable def aCoeff (p L : ℕ) (Q : ℤ[X]) : ℚ :=
  (p : ℚ) ^ L * (Q.map (Int.castRingHom ℚ)).eval (2 / (p : ℚ))

/-- The height `H(Q)`: the largest absolute value of a coefficient. -/
def height (Q : ℤ[X]) : ℕ :=
  Q.support.sup fun n => (Q.coeff n).natAbs

/-- `sigma_D(m)`: the minimum of `E_n0 + ∑_(i=1)^(r-1) E_(n_i - 1)` over
`1 ≤ r ≤ D` and nonnegative `n_0 + ... + n_(r-1) = m`. -/
noncomputable def sigmaD (p : ℕ) (e x₀ : ℤ) (D m : ℕ) : ℕ :=
  sInf {s : ℕ | ∃ r ∈ Finset.Icc 1 D, ∃ n : ℕ → ℕ,
    ∑ i ∈ Finset.range r, n i = m ∧
      s = E p e x₀ (n 0) + ∑ i ∈ Finset.Ico 1 r, Eprev p e x₀ (n i)}

/-- The full claim: the exact integer certificate, the divisibility by
`2^(M+1+sigma_D(M-L))`, the bound `sigma_D(m) >= E_(ceil(m/D)-1)`, and,
for `e = 1`, the two size bounds. -/
def statement : Prop :=
  ∀ (p : ℕ) (e x₀ : ℤ) (M D L : ℕ) (A : ℕ → ℤ[X]),
    3 ≤ p → Odd p → (e = 1 ∨ e = -1) → 0 < x₀ → 1 ≤ D → L < M →
    (∀ k ∈ Finset.Icc 1 D, (A k).natDegree ≤ L) →
    (∀ n, L < n → n ≤ M → (pf p e x₀ D M A).coeff n = 0) →
    (∃ C : ℤ,
      (C : ℚ) = ∑ k ∈ Finset.Icc 1 D, aCoeff p L (A k) * (-e * nOrb p e x₀) ^ k -
        (p : ℚ) ^ L *
          (((truncPoly L (pf p e x₀ D M A)).map (Int.castRingHom ℚ)).eval (2 / (p : ℚ))) ∧
      (C : ℚ) = -e * 2 ^ (L + 1) * ((xPoly p e x₀ D M A).coeff L : ℚ) ∧
      (2 : ℤ) ^ (M + 1 + sigmaD p e x₀ D (M - L)) ∣ C ∧
      (e = 1 → (∃ k ∈ Finset.Icc 1 D, A k ≠ 0) →
        |(C : ℚ)| < 2 * p / (p - 2) * (p : ℚ) ^ L *
            ((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) *
            (nOrb p e x₀ + ∑ n ∈ Finset.range (L + 1),
              (cc p e x₀ n : ℚ) * (2 / (p : ℚ)) ^ n) ^ D ∧
        (Set.InjOn (orbit p e x₀) (Set.Iio (L + E p e x₀ L)) →
          2 * p / (p - 2) * (p : ℚ) ^ L *
              ((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) *
              (nOrb p e x₀ + ∑ n ∈ Finset.range (L + 1),
                (cc p e x₀ n : ℚ) * (2 / (p : ℚ)) ^ n) ^ D ≤
            2 * p / (p - 2) * (p : ℚ) ^ L *
              ((Finset.Icc 1 D).sup fun k => height (A k) : ℕ) *
              (nOrb p e x₀ * (L + E p e x₀ L + 1)) ^ D))) ∧
    (∀ m : ℕ, Eprev p e x₀ ⌈(m : ℚ) / D⌉₊ ≤ sigmaD p e x₀ D m)

end Collatz.L3480
