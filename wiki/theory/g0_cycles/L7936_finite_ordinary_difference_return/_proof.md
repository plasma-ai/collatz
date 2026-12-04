---
name: theory/g0_cycles/L7936_finite_ordinary_difference_return/_proof
desc: "Arbitrarily long ordinary unit paths can retain the complete difference return without the sum return."
tags: []
sources: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:58:29Z
---

# theory/g0_cycles/L7936_finite_ordinary_difference_return/_proof

***

Put t=9, a=15, d=2617, T=32768, c=19683, D=T-c=13085 and
M=T+c=52451. For the word w in the statement, the positive rational
unit cycle has first and opposite values X/d and Y/d with
X=19337 and Y=24571. Its native forcing-d values are positive odd
integers X_j. The cyclic equations, including the full closing edge,
are reconstructed from rho(w)/(DM) by the evidence. They also follow
by eighteen substitutions starting at X/d. Its half-height and
normalized exponent are

    h=(0,-1,-1,-1,-3,-2,-2,-1,-1,0,1,1,1,3,2,2,1,1),
    alpha=(1,3,1,1,2,1,2,1,3).

Normalize P_j=2^max(-h_j,0) x_j and
Q_j=2^max(h_j,0) x_(j+9). Then P,Q exchange after nine steps and

    U_0,...,U_8=(-2,-3,-1,-1,-1,1,3,3,5), U_(j+9)=-U_j,
    S_0=P_0+Q_0=43908/2617.

In particular S_0 is noninteger. Define, for any K>=1,

    B=2^(30K+1), z=-X B^(-1) modulo d in {1,...,d-1},
    delta=Bz/d, x'_0=(X+Bz)/d, y'_0=(Y+Bz)/d.

The inverse exists; gcd(X,d)=1 ensures z is nonzero. Both starts
are positive odd integers because Y-X=2d. Let E_j be the first
path's exponent prefix. For 0<=j<=18K its exact value is

    x'_j=(X_j+3^j 2^(30K+1-E_j) z)/d.

Here E_j<=30K. The second numerator term is even, and the native
recurrence gives X_j=3^j 2^(-E_j) X modulo d. The choice of z
makes the numerator divisible by d, so x'_j is a positive odd
integer. The same proof uses Y congruent to X modulo d for the
other path. Each prescribed next value is odd, hence the exponent
is the exact valuation of 3x'_j+1, not just a permissible division.
This proves all 18K ordinary edges for both paths.

Let A_j be the repeated alpha prefix total. Normalization adds the
same amount to both rows:

    P'_j=P_j+(3^j/2^A_j)delta,
    Q'_j=Q_j+(3^j/2^A_j)delta.

Thus U'_j=U_j at every step, but

    S'_9-S'_0=-2D delta/T != 0,
    P'_9-Q'_0=Q'_9-P'_0=-D delta/T != 0.

At K=1 the starts are 969116625 and 969116627; the nine-step
endpoints are 582126547 and 582126545. The sum defect is
-773980160 and each exchange defect is -386990080. The two
paths are therefore not successive halves of a single closed source.

To exclude the claimed target, let m be the minimum of a positive
nine-step unit cycle of exponent total 15. Multiplying its equations gives

    2^15=product_i(3+1/x_i)<=(3+1/m)^9.

The exact inequality 19^9<2^15*6^9 implies m<6. The only positive
odd possibilities are 1,3,5. Both 3 and 5 enter 1; nine steps at 1
have exponent total 18. None supplies the required target.

An infinite realization of this fixed rational base would make its
integer seam sums converge to the noninteger S_0, since c/T<1.
That is impossible, but the all-K construction precludes a finite
bound independent of the starting values. At a genuinely ordinary
unit closed source the corresponding common deviation is zero and
contraction fixes zero. This argument supplies no contradiction there.
