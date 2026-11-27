---
name: theory/g1_tower/L3337_unweighted_term_jet_index/_proof
desc: |
  Marked products give the jet lower divisors; first-block reversals and one cycle attain their product exactly.
tags: []
sources: []
created: 2026-10-26T12:00:00Z
updated: 2026-10-26T12:00:00Z
---

# theory/g1_tower/L3337_unweighted_term_jet_index/_proof

***

Write Y=X-rho and c_j=L_j(rho). Then

    L_j(rho+Y)=a_j Y+c_j,       v2(c_j)=T_j,

with every a_j a dyadic unit. The coefficient of Y^k in a polynomial
Q(rho+Y) is its kth Hasse derivative `Q^[k](rho)`; no factorial
division is taken in the coefficient lattice.

### All jets have the claimed divisibility

In one permutation product, a contribution to Y^k chooses r=n-k
unmarked factors c_(i+pi(i)); the other k factors contribute their
unit slopes. The unmarked row indices are distinct, as are their
column indices. Therefore

    sum_(unmarked i)(i+pi(i)) >= r(r-1).

Since T is increasing and strictly convex, the sum of the corresponding
r clock values is at least rT_(r-1). For r>=2 equality requires all
their indices to equal r-1, and their rows and columns to be precisely
0,...,r-1. Equivalently, the permutation must reverse this first block.
For r=1 the equality condition says its sole index is zero, which
is the same first-block condition. The case r=0 has cost zero.

The convexity assertion follows by transferring one unit from a larger
index to a smaller one whenever they differ by at least two. At fixed
mean this decreases the clock sum strictly; monotonicity handles a
mean larger than r-1. Thus the equality conditions apply to the
individual summands before possible cancellation.

All contributions have valuation at least w_k. This proves the jet
divisibility for each generator and hence for their integer span.

### Explicit witnesses attain the entire index

For 1<=r<=n let pi_r reverse 0,...,r-1 and fix the remaining indices.
Its coefficient of Y^(n-r) has valuation exactly rT_(r-1): only the
choice of those first r unmarked factors attains the minimum. Every
other choice has strictly larger valuation. The minimal product has
unit leading factor after its power of 2 is removed.

For an unmarked count l>=1 different from r, pi_r cannot attain the
clock minimum, since its value at row zero is r-1 rather than l-1.
Its coefficient of Y^(n-l), divided by 2^(lT_(l-1)), is therefore
even. Its leading coefficient, corresponding to l=0, is odd.

For pi_0 use the cycle (1,2,...,n-1,0). It contains none of the
required first-l reversals. Its first value would force l=2, whereas
its second value is 2 rather than 0; this is where n>=3 is used.
Its normalized coefficients at every l>=1 are even, and its leading
coefficient is odd.

Order columns by the unmarked count l=0,...,n and divide column l by
2^(lT_(l-1)), with divisor one at l=0. The n+1 witness rows, ordered
pi_0,pi_1,...,pi_n, form modulo 2 a matrix with a unit first column
and unit diagonal, and zero elsewhere. Its determinant is odd.
Consequently the witness lattice has full rank and dyadic determinant
valuation exactly

    I_n=sum_(r=1..n)rT_(r-1).                               (1)

Translation from X coefficients to Y coefficients is a unit triangular
matrix over Z_2 with determinant one, so it does not change this
valuation. The full lattice contains the witnesses, while the proved
jet divisibilities put it inside the diagonal jet module of index
2^I_n. Equality of these finite indices proves

    U_n tensor Z_2 = direct_sum_(k=0..n)2^w_k Z_2 (X-rho)^k.

This proves both the exact index and all the stated jet assertions.

### Application boundary and controls

For reset forms L_j=3^S_j X+E_j, the compatible dyadic bank gives
v2(L_j(rho))=T_j. Convex sampling can provide the clock hypothesis;
sampling may change every other-prime index and the ordinary size.
The same argument works with any odd multiplier and either carry sign
when those valuation hypotheses hold. It does not use a property
specific to 3x+1.

One may recover each product as an integer combination of entry-weighted
determinants: take the mixed finite difference in its n distinct entries,
changing each entry multiplier from 1 to 3. Multilinearity leaves
exactly 2^n times the signed product. This optional conversion has no
odd index cost, and its scalar multiplies value and norm equally.
There is no need to introduce a convex coefficient clock first.

The localization alone does not give a useful polynomial at an integer.
For example rho=1 and L_j=X-1+2^(j(j+1)/2) satisfy all the hypotheses.
Thus a short-vector claim still needs its ordinary height and admissible
root test, with one original bank retained. No exclusion of that
integer control, of a rational compatible bank, or of an H1 orbit
follows from (1).
