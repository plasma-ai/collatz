---
name: theory/g1_tower/L3972_signed_branch_function_zero/_proof
desc: "An exact affine function zero estimate for every power-of-two signed branch split and its descent constraint."
tags: []
sources: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3972_signed_branch_function_zero/_proof

***

[[theory/g1_tower/L3972_signed_branch_function_zero/_index|Claim and exact scope]].

Set sigma_n=(-1)^popcount(n) and
S(Q,W)=sum_(n>=0)sigma_n Q^binom(n,2)W^n.

## Branch identity and determinant

For b=2^k, exact splitting n=b ell+j gives

    S(Q,W)=sum_(j=0)^(b-1) sigma_j Q^binom(j,2) W^j
      S(Q^(b^2),Q^(b*j+binom(b,2)) W^b).        (9)

The shifts are 6,10,14,18 at b=4 and 28,36,44,52,60,68,76,84 at b=8.
Every branch and its sign is retained. This repairs any temptation to close
the two branches by identifying their distinct half-shifts.

There is a useful **proved affine function zero estimate** for the branches.
Put

    F_j(Z)=S(Q^(b^2),Q^(b*j+binom(b,2)) Z).

For polynomials P_j of degree at most D, not all zero, the function
`sum_j P_j(Z)F_j(Z)` cannot vanish to order above `D+b(D+1)-1` at Z=0,
for any nonzero rational Q of positive 2-valuation, in particular Q=q^4 with q=2^10/3^8.

Proof. Use the B=b(D+1) coefficient rows n=D,...,D+B-1 and columns (j,h),
0<=j<b, 0<=h<=D. The entry is

    sigma_(n-h) Q^[b^2 binom(n-h,2)+(b*j+binom(b,2))(n-h)].

Strip the nonzero row and column powers of Q. The remaining exponents are
`n s_(j,h)`, where `s_(j,h)=b*j+binom(b,2)-b^2 h`. All B slopes are distinct,
in fact an arithmetic progression of step b. Rearrangement gives a unique
least-valuation determinant term by pairing increasing rows with decreasing
slopes. Its coefficient is a unit, so the determinant cannot vanish. Hence
these B coefficients cannot all be zero for a nonzero vector of P_j.

The exact first tests D=1, b=4 and b=8 at Q=q^4 compute these normalized
rational determinants and obtain valuations 13440 and 217600, respectively, exactly
the unique-minimum values. Formula (9) and its TM signs are checked as well.
The preceding unique-minimum argument, rather than these finite tests, proves
the general zero estimate and the resulting function independence.

## Descent to one source

Let c=(c_1,...,c_b) be a nonzero rational vector. Regard the branch values as algebraically independent variables
Y_1,...,Y_b, and let L=sum c_j Y_j be their specified contribution to the
original source. Without additional special-value relations, a polynomial
A(Y_1,...,Y_b) descends to a polynomial in L precisely when it is invariant
under every translation Y -> Y+t v with sum c_j v_j=0. Indeed, complete L
to linear coordinates L,Z_2,...,Z_b. Translation invariance makes all the
Z derivatives zero in characteristic zero, so A depends only on L.

Consequently the space of descending polynomials of total degree at most d
has dimension d+1, rather than binomial(b+d,d). The extra branch coefficients
in a branch auxiliary cannot be counted as free coefficients of an integer
polynomial. This statement allows new relations among the actual special
values; it says exactly where such relations would enter. It is not an
impossibility theorem for characteristic tracking.
