/-
Collatz/ModelsComputation/L11295_PaidWindowContacts/Statement.lean -- the
statement of claim L11295 (window contacts with full original-source
prices).

Wiki claim: wiki/theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts.
Statement field: Let p>q>=2 be coprime integers with q a power of two,
c=p-q, and q*y_(j+1)=p*y_j+c*e_j on one positive integer path with
binary e_j. For a rational row lambda supported in 0,...,R, R>=1, put
Phi=sum lambda_r*y_r and suppose sum lambda_r*e_(r+i)=0 for 0<=i<k.
With A=sum lambda_r X^(R-r), P=(AE)_{<R}, beta=q/p, one has AE-P=0 mod
X^(R+k), deg A<=R, deg P<=R-1, and
q^R*Phi=p^R*A(beta)*y0+c*p^(R-1)*P(beta). For
B=p^R*y0*H_beta(A)+c*p^(R-1)*H_beta(P) and W=sum |lambda_r|*y_r,
B<=q^R*W<=(1+1/y0)*B. Integral lambda gives q^k dividing Phi. At an
integer chart y0=(aN+b)/h with N,h>0 the full original form is
(a*alpha,b*alpha+h*eta), so the comparison remains valid after
multiplication by h, coefficient clearing and division by its entire
nonzero affine gcd. Balanced degree-d contact at shift s corresponds to
windows s+1,...,s+d+1 of length d-1 and has the analogous factor
1+1/y_s.

Rendering notes:

* The path is a finite prefix `y e : ℕ → ℤ`: `IsPath p q n y e` asks
  `y_j > 0` for `j ≤ n`, `e_j ∈ {0,1}` and the recurrence
  `q y_(j+1) = p y_j + (p-q) e_j` for `j < n`. The card's proof states
  that only the prefix through endpoint `R+k` is needed (`n = R+k`; for
  the balanced part `n = s+2d`); a prefix hypothesis is weaker than an
  infinite path, so the statement covers the infinite path. Accordingly
  `E` is the prefix polynomial `bitPoly (R+k) e`; `AE - P` modulo
  `X^(R+k)` does not see the later digits.
* `p q : ℕ` with `2 ≤ q < p`, `Nat.Coprime p q` and `q = 2^m`;
  `c = p - q` is read in ℚ or ℤ as a cast difference.
* A rational row supported in `0..R` is `lam : ℕ → ℚ` read only on
  `range (R+1)` (all sums run over `range (R+1)`). `Phi` is `stateSum`,
  `W` is `wSum`, `A` is `rowPoly`, `P = (AE)_{<R}` is `contactP`
  (`lowTrunc R`, the sum of the terms of degree `< R`), and
  `H_beta(F) = sum |F_i| beta^i` is `hNorm`, a sum over the support.
  `deg A <= R` and `deg P <= R-1` are `natDegree` bounds (the zero
  polynomial satisfies them).
* `alpha = p^R A(beta)` is `alphaOf`, `eta = c p^(R-1) P(beta)` is
  `etaOf`, and `B` is `priceB`.
* "Integral lambda" is: every `lam r`, `r ≤ R`, is an integer; "q^k
  divides Phi" is `∃ m : ℤ, Phi = q^k m`.
* The integer chart is `a b : ℤ`, `N h : ℕ` positive with
  `h * y_0 = a*N + b`. The "full original form" is the pair
  `(a*alpha, b*alpha + h*eta)`; the claim records that it satisfies
  `a_o N + b_o = h q^R Phi`. "Coefficient clearing" is a positive
  integer `D` with `D*lam` integral (the row `D*lam` again satisfies
  the zero relations); then its original pair is an integer pair
  `(a', b')` with `a' N + b' = h q^R Phi(D*lam)`, and, when its affine
  gcd `g = gcd(a', b')` is nonzero, the pair divides exactly by `g` into
  a primitive pair and the cost comparison for the cleared row holds
  after division by `g` (`Normalizes`; the costs are `priceB` and
  `q^R * wSum` of the row `D*lam`). The row `D = 1` is the integral
  case.
* Balanced degree-`d` contact at shift `s` is read with `1 ≤ d` (windows
  of length `d-1`): `A, P : ℚ[X]` with `deg A, deg P <= d` and
  `A E_s - P = 0 mod X^(2d)`, `E_s = sum_(j<2d) e_(s+j) X^j`. The row is
  `lambda_(s+d+1-i) = A_i` for `i ≤ d`, so `Phi` is `balPhi`
  (`sum_i A_i y_(s+d+1-i)`) and `W` is `balW`. The assertions: the `d-1`
  window relations `sum_i A_i e_(s+d+1-i+t) = 0`, `t < d-1`; `P` is the
  low truncation `lowTrunc (d+1) (A E_s)`; `alpha y_s + eta =
  q^(d+1) Phi` with `alpha = p^(d+1) A(beta)`, `eta = c p^d P(beta)`
  (`alphaOf p q (d+1)`, `etaOf p q (d+1)`);
  `B_s <= q^(d+1) W <= (1+1/y_s) B_s` with `B_s =
  p^d [p y_s H_beta(A) + c H_beta(P)]` (`priceB p q (d+1) y_s`); the
  whole original pair `a_o = a p^s alpha`, `b_o = alpha (p^s b + h C_s)
  + eta h q^s`, `C_s = q^s y_s - p^s y_0`, with `a_o N + b_o = h
  q^(s+d+1) Phi`, and the same clearing and gcd normalization for the
  rows `D*A`, `D*P`. The required endpoint `s+2d` is the path bound.
* "Corresponds to windows" is the equivalence `balancedCorrespondence`:
  for `deg A <= d` an admissible `P` exists iff the `d-1` window
  relations hold.
-/
import Mathlib

namespace Collatz.L11295

open Polynomial

/-- A positive binary path through endpoint `n`: `y_j > 0` for
`j ≤ n`, `e_j ∈ {0,1}` and `q y_(j+1) = p y_j + (p-q) e_j` for `j < n`. -/
def IsPath (p q n : ℕ) (y e : ℕ → ℤ) : Prop :=
  (∀ j ≤ n, 0 < y j) ∧ (∀ j < n, e j = 0 ∨ e j = 1) ∧
    ∀ j < n, (q : ℤ) * y (j + 1) = p * y j + ((p : ℤ) - q) * e j

/-- `A = ∑_{r ≤ R} λ_r X^(R-r)`. -/
noncomputable def rowPoly (R : ℕ) (lam : ℕ → ℚ) : ℚ[X] :=
  ∑ r ∈ Finset.range (R + 1), C (lam r) * X ^ (R - r)

/-- The prefix polynomial `E = ∑_{j<n} e_j X^j`. -/
noncomputable def bitPoly (n : ℕ) (e : ℕ → ℤ) : ℚ[X] :=
  ∑ j ∈ Finset.range n, C ((e j : ℤ) : ℚ) * X ^ j

/-- The low truncation `F_{<R}`: the terms of degree `< R`. -/
noncomputable def lowTrunc (R : ℕ) (F : ℚ[X]) : ℚ[X] :=
  ∑ i ∈ Finset.range R, C (F.coeff i) * X ^ i

/-- `P = (AE)_{<R}`. -/
noncomputable def contactP (R k : ℕ) (e : ℕ → ℤ) (lam : ℕ → ℚ) : ℚ[X] :=
  lowTrunc R (rowPoly R lam * bitPoly (R + k) e)

/-- `H_β(F) = ∑ |F_i| β^i`. -/
noncomputable def hNorm (β : ℚ) (F : ℚ[X]) : ℚ :=
  ∑ i ∈ F.support, |F.coeff i| * β ^ i

/-- `Φ = ∑_{r ≤ R} λ_r y_r`. -/
def stateSum (R : ℕ) (y : ℕ → ℤ) (lam : ℕ → ℚ) : ℚ :=
  ∑ r ∈ Finset.range (R + 1), lam r * (y r : ℚ)

/-- `W = ∑_{r ≤ R} |λ_r| y_r`. -/
def wSum (R : ℕ) (y : ℕ → ℤ) (lam : ℕ → ℚ) : ℚ :=
  ∑ r ∈ Finset.range (R + 1), |lam r| * (y r : ℚ)

/-- `α = p^R A(β)`, `β = q/p`. -/
noncomputable def alphaOf (p q R : ℕ) (A : ℚ[X]) : ℚ :=
  (p : ℚ) ^ R * A.eval ((q : ℚ) / p)

/-- `η = c p^(R-1) P(β)`, `c = p - q`. -/
noncomputable def etaOf (p q R : ℕ) (P : ℚ[X]) : ℚ :=
  ((p : ℚ) - q) * (p : ℚ) ^ (R - 1) * P.eval ((q : ℚ) / p)

/-- `B = p^R y0 H_β(A) + c p^(R-1) H_β(P)`. -/
noncomputable def priceB (p q R : ℕ) (y0 : ℚ) (A P : ℚ[X]) : ℚ :=
  (p : ℚ) ^ R * y0 * hNorm ((q : ℚ) / p) A +
    ((p : ℚ) - q) * (p : ℚ) ^ (R - 1) * hNorm ((q : ℚ) / p) P

/-- Division of an integer pair by its (nonzero) affine gcd `g`: a
primitive integer pair, and the cost comparison `Bc ≤ Wc ≤ f Bc` after
division by `g`. -/
def Normalizes (a' b' : ℤ) (Bc Wc f : ℚ) : Prop :=
  Int.gcd a' b' ≠ 0 →
    ∃ a'' b'' : ℤ, a' = (Int.gcd a' b' : ℤ) * a'' ∧ b' = (Int.gcd a' b' : ℤ) * b'' ∧
      Int.gcd a'' b'' = 1 ∧
      Bc / (Int.gcd a' b' : ℚ) ≤ Wc / (Int.gcd a' b' : ℚ) ∧
      Wc / (Int.gcd a' b' : ℚ) ≤ f * (Bc / (Int.gcd a' b' : ℚ))

/-- The balanced `Φ = ∑_{i ≤ d} A_i y_(s+d+1-i)` (row
`λ_(s+d+1-i) = A_i`). -/
def balPhi (s d : ℕ) (y : ℕ → ℤ) (A : ℚ[X]) : ℚ :=
  ∑ i ∈ Finset.range (d + 1), A.coeff i * (y (s + d + 1 - i) : ℚ)

/-- The balanced `W = ∑_{i ≤ d} |A_i| y_(s+d+1-i)`. -/
def balW (s d : ℕ) (y : ℕ → ℤ) (A : ℚ[X]) : ℚ :=
  ∑ i ∈ Finset.range (d + 1), |A.coeff i| * (y (s + d + 1 - i) : ℚ)

/-- The first coordinate `a_o = a p^s α` of the balanced original pair. -/
noncomputable def balPairA (p q s d : ℕ) (a : ℤ) (A : ℚ[X]) : ℚ :=
  a * (p : ℚ) ^ s * alphaOf p q (d + 1) A

/-- The second coordinate `b_o = α (p^s b + h C_s) + η h q^s`, with
`C_s = q^s y_s - p^s y_0`. -/
noncomputable def balPairB (p q s d : ℕ) (b : ℤ) (h : ℕ) (y : ℕ → ℤ) (A P : ℚ[X]) : ℚ :=
  alphaOf p q (d + 1) A *
      ((p : ℚ) ^ s * b + h * ((q : ℚ) ^ s * y s - (p : ℚ) ^ s * y 0)) +
    etaOf p q (d + 1) P * h * (q : ℚ) ^ s

/-- The `R`, `k` window part: the contact, degree bounds, endpoint
identity, norm comparison, `q^k ∣ Φ` for integral rows, and the integer
chart with coefficient clearing and gcd normalization. -/
def windowContact : Prop :=
  ∀ p q : ℕ, 2 ≤ q → q < p → Nat.Coprime p q → (∃ m : ℕ, q = 2 ^ m) →
  ∀ R k : ℕ, 1 ≤ R → ∀ y e : ℕ → ℤ, IsPath p q (R + k) y e →
  ∀ lam : ℕ → ℚ,
    (∀ i < k, ∑ r ∈ Finset.range (R + 1), lam r * (e (r + i) : ℚ) = 0) →
      X ^ (R + k) ∣ rowPoly R lam * bitPoly (R + k) e - contactP R k e lam ∧
      (rowPoly R lam).natDegree ≤ R ∧ (contactP R k e lam).natDegree ≤ R - 1 ∧
      (q : ℚ) ^ R * stateSum R y lam =
        alphaOf p q R (rowPoly R lam) * y 0 + etaOf p q R (contactP R k e lam) ∧
      priceB p q R (y 0) (rowPoly R lam) (contactP R k e lam) ≤
        (q : ℚ) ^ R * wSum R y lam ∧
      (q : ℚ) ^ R * wSum R y lam ≤
        (1 + 1 / (y 0 : ℚ)) * priceB p q R (y 0) (rowPoly R lam) (contactP R k e lam) ∧
      ((∀ r ≤ R, ∃ m : ℤ, lam r = m) → ∃ m : ℤ, stateSum R y lam = (q : ℚ) ^ k * m) ∧
      ∀ (a b : ℤ) (N h : ℕ), 0 < N → 0 < h → (h : ℚ) * y 0 = a * N + b →
        (a * alphaOf p q R (rowPoly R lam)) * N +
            (b * alphaOf p q R (rowPoly R lam) +
              h * etaOf p q R (contactP R k e lam)) =
          h * (q : ℚ) ^ R * stateSum R y lam ∧
        ∀ D : ℕ, 0 < D → (∀ r ≤ R, ∃ m : ℤ, (D : ℚ) * lam r = m) →
          ∃ a' b' : ℤ,
            (a' : ℚ) = a * alphaOf p q R (rowPoly R (fun r => D * lam r)) ∧
            (b' : ℚ) = b * alphaOf p q R (rowPoly R (fun r => D * lam r)) +
              h * etaOf p q R (contactP R k e (fun r => D * lam r)) ∧
            (a' : ℚ) * N + b' = h * (q : ℚ) ^ R * stateSum R y (fun r => D * lam r) ∧
            Normalizes a' b'
              (priceB p q R (y 0) (rowPoly R (fun r => D * lam r))
                (contactP R k e (fun r => D * lam r)))
              ((q : ℚ) ^ R * wSum R y (fun r => D * lam r)) (1 + 1 / (y 0 : ℚ))

/-- The balanced degree-`d` contact at shift `s`. -/
def balancedContact : Prop :=
  ∀ p q : ℕ, 2 ≤ q → q < p → Nat.Coprime p q → (∃ m : ℕ, q = 2 ^ m) →
  ∀ s d : ℕ, 1 ≤ d → ∀ y e : ℕ → ℤ, IsPath p q (s + 2 * d) y e →
  ∀ A P : ℚ[X], A.natDegree ≤ d → P.natDegree ≤ d →
    X ^ (2 * d) ∣ A * bitPoly (2 * d) (fun j => e (s + j)) - P →
      (∀ t < d - 1, ∑ i ∈ Finset.range (d + 1),
          A.coeff i * (e (s + d + 1 - i + t) : ℚ) = 0) ∧
      P = lowTrunc (d + 1) (A * bitPoly (2 * d) (fun j => e (s + j))) ∧
      alphaOf p q (d + 1) A * y s + etaOf p q (d + 1) P =
        (q : ℚ) ^ (d + 1) * balPhi s d y A ∧
      priceB p q (d + 1) (y s) A P ≤ (q : ℚ) ^ (d + 1) * balW s d y A ∧
      (q : ℚ) ^ (d + 1) * balW s d y A ≤
        (1 + 1 / (y s : ℚ)) * priceB p q (d + 1) (y s) A P ∧
      ∀ (a b : ℤ) (N h : ℕ), 0 < N → 0 < h → (h : ℚ) * y 0 = a * N + b →
        balPairA p q s d a A * N + balPairB p q s d b h y A P =
          h * (q : ℚ) ^ (s + d + 1) * balPhi s d y A ∧
        ∀ D : ℕ, 0 < D → (∀ i ≤ d, ∃ m : ℤ, (D : ℚ) * A.coeff i = m) →
          ∃ a' b' : ℤ,
            (a' : ℚ) = balPairA p q s d a (C (D : ℚ) * A) ∧
            (b' : ℚ) = balPairB p q s d b h y (C (D : ℚ) * A) (C (D : ℚ) * P) ∧
            (a' : ℚ) * N + b' =
              h * (q : ℚ) ^ (s + d + 1) * balPhi s d y (C (D : ℚ) * A) ∧
            Normalizes a' b'
              (priceB p q (d + 1) (y s) (C (D : ℚ) * A) (C (D : ℚ) * P))
              ((q : ℚ) ^ (d + 1) * balW s d y (C (D : ℚ) * A)) (1 + 1 / (y s : ℚ))

/-- The correspondence of a balanced degree-`d` contact at shift `s`
with the `d-1` window relations on the row `λ_(s+d+1-i) = A_i`: an
admissible `P` exists exactly when the windows vanish. -/
def balancedCorrespondence : Prop :=
  ∀ (s d : ℕ) (e : ℕ → ℤ) (A : ℚ[X]), 1 ≤ d → A.natDegree ≤ d →
    ((∃ P : ℚ[X], P.natDegree ≤ d ∧
        X ^ (2 * d) ∣ A * bitPoly (2 * d) (fun j => e (s + j)) - P) ↔
      ∀ t < d - 1, ∑ i ∈ Finset.range (d + 1),
        A.coeff i * (e (s + d + 1 - i + t) : ℚ) = 0)

/-- The full claim: the window contact with its chart, the balanced
contact at shift `s`, and the correspondence of the two. -/
def statement : Prop :=
  windowContact ∧ balancedContact ∧ balancedCorrespondence

end Collatz.L11295
