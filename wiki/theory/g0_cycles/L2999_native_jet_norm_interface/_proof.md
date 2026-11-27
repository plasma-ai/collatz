---
name: theory/g0_cycles/L2999_native_jet_norm_interface/_proof
desc: "Actual-label native jets give exact determinant divisibility and nonvanishing at coprime totals, with all degree and clearing costs."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# theory/g0_cycles/L2999_native_jet_norm_interface/_proof

***

Let w=(a_0,...,a_(K-1)) be the complete odd word, A=sum a_j,
B_j=sum_(i<j)a_i, and D=2^A-mu^K. The native rows are
mu x_j+c=2^a_j x_(j+1), with x_K=x_0. Assume gcd(A,K)=1 and
gcd(c,2mu)=1. Rotate at a lowest lattice-path vertex so
e_j=K B_j-Aj>=0 and e_0=e_K=0. Put f(z)=sum_(j<K)z^e_j,
beta^K=2 and alpha^A=mu. Both binomials are Eisenstein, so their
power-basis orders embed in fields and a nonzero element has nonzero norm.

The actual beta quotient is

    Theta_beta=sum_j 2^floor(e_j/K) x_j beta^(e_j mod K),
    (beta^A-mu)Theta_beta=c f(beta).                        (J1)

Indeed e_(j+1)+A=e_j+K a_j. Multiplying the j-th row by beta^e_j
and summing gives (J1), since cyclic reindexing preserves the quotient sum.
The exponents e_j are distinct modulo K, and reduction by beta^K=2
therefore gives exactly one actual-label coefficient in each coordinate.

The alpha quotient is also explicit. Expanding every odd row into its
halving steps gives

    Theta_alpha=-sum_j sum_(0<=r<a_j)
       2^r x_(j+1) alpha^(e_j+K(a_j-1-r)),
    (alpha^K-2)Theta_alpha=c f(alpha).                      (J2)

Multiplication of the displayed sum by alpha^K-2 yields
sum_j (2^a_j x_(j+1)alpha^e_j-x_(j+1)alpha^(e_j+K a_j)).
Use 2^a_j x_(j+1)=mu x_j+c and
alpha^(e_j+K a_j)=mu alpha^e_(j+1); the x terms telescope to give
(J2). Its exponents are K*s-A*j at all A distinct shortcut positions
s=B_j,...,B_(j+1)-1. Their residues modulo A are distinct because
gcd(K,A)=1.
Both cyclic seams, the native multiplier and the forcing are retained.

Write either quotient as Theta=sum_i c_i rho^i, rho^n=p, where
(n,p)=(K,2) or (A,mu). The actual labels are native units when c is a
native unit: oddness gives the prime-two assertion, and reduction of the
cyclic row modulo mu gives x_(j+1)=c*2^(-a_j) modulo mu. The rational
closing denominator D is prime to both native primes. Each coefficient
therefore has an exact valuation nu_i,
and the weighted valuations e_i=n*nu_i+i are distinct. The factors
2^r in (J2) are retained units at mu.

Choose a cut E equal to one e_i. On the lower coordinates choose
integer Q_i so c_i-Q_i is divisible by p^ceil((E-i)/n); leave the
coordinate at E and all higher coordinates unchanged. The residues use
the full affine rows and the native inverse of D. No real root or
assumption of ordinary closure selects them. On an ordinary source,

    Xi=(Theta-Q)/rho^E belongs to Z[rho].                   (J3)

Its constant coefficient is the untouched nonzero actual label, with
the retained native-unit multiplier in the alpha case. Thus Xi is
nonzero and |Norm Xi|>=1.

For any nonzero integer power-basis polynomial H(rho)=sum h_i rho^i,

    v_p(Norm H)=min_i(n*v_p(h_i)+i).                        (J4)

The minimizing index is unique. Divide by rho to that power. The
quotient lies in the localized order with unit constant term; modulo p
its multiplication matrix is triangular with unit diagonal. Its norm
is a p-unit, whereas |Norm rho|=p. This proves (J4) without assuming a
maximal order. In the held-out construction the valuation is exactly E.

Let gamma=beta^A-mu or alpha^K-2 and take the integer remainder

    F=c f-gamma Q,       N=|Norm F|,       |Norm gamma|=|D|.

A sufficient exclusion is

    0 < N/(|D| p^E) < 1.                                  (J5)

For mu=3 at unit forcing, the constant represented by Q_i can be
homogenized by the actual seam
identity 1=-x_-1-x_0+2x_1. Thus Norm(Theta-Q) is a homogeneous
determinant of degree n in actual labels. Its support includes the full
original period and that same source's seam. If Omega is the largest
native label weight in (J1) or (J2) and M=max|Q_i|, each multiplication
matrix entry has coefficient l1 norm at most p*(Omega+4M). This is a
coefficient bound, not a maximum-label bound. In each power-basis
coefficient the actual-label term has weight at most Omega and the
homogenized constant contributes at most 4M. Each multiplication-matrix
entry is one such coefficient, possibly multiplied by p. No external
height premise is needed for this coefficient accounting.

This uses the broader homogeneous determinant scope. Membership in a
fixed prescribed-odd-part graph image, or representation as one bare
monomial-evaluation minor, is not asserted.

The transformation rho^-E has determinant factor p^-E, fully paid by
(J4); alternatively use the integer determinant Norm(Theta-Q) with
its established native divisor. No Vandermonde index, factorial or
nonnative denominator is discarded. The degrees are K and A, not the
number of nonzero Q coordinates. Under literal q-clearing the seam
forcing becomes q, Q becomes qQ, and the determinant scales by q^n.

For full-basis Q the congruences only give a lower bound E; (J4) gives
the exact valuation from F. Zero remainders are explicitly rejected.
A nonzero remainder of degree below n cannot vanish at rho because
T^n-p is Eisenstein. This repairs the support restriction, but a
uniform selector must still produce a nonzero remainder with a strict
paid bound.

## Verification scope

This is a complete author-recorded argument at the stated hypotheses. [[research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/_index|The exact evidence declares its finite inputs and arithmetic]]. No independent review or target solution is asserted.
