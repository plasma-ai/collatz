---
name: theory/g1_tower/L3313_exceptional_contact_exclusion/_proof
desc: |
  Cofactor bounds price a minimal rational approximant; real positivity
  excludes its integer root before dyadic divisibility closes the argument.
created: 2026-10-27T23:27:05Z
updated: 2026-10-27T23:27:05Z
---

# theory/g1_tower/L3313_exceptional_contact_exclusion/_proof

Write xi=2/3. The complex and dyadic evaluations of f are separate.
The dyadic evaluation converges because its coefficients are integers.
The complex evaluations below are inside the stipulated disk of
convergence.

## A complete coefficient bound

Let A/B be a coprime rational approximant of maximum degree D>=1,
with N=ord_Z(Bf-A)>2D. Its denominator has nonzero constant term:
otherwise contact at zero would make Z divide both A and B.
Normalize its coefficients to integers with greatest common divisor
one. Since A is the degree-D truncation of Bf, the denominator
coefficient vector lies in the kernel of the D by D+1 matrix

$$
 M_{k,j}=c_{k-j},\qquad D+1\leq k\leq2D,\quad0\leq j\leq D.
$$

This matrix has rank D over Q. Indeed, a second kernel vector
defines another pair (A',B') of degree at most D and contact at
least 2D+1. Then AB'-A'B has degree at most 2D and vanishes to
order at least 2D+1, so it is zero. Coprimality gives
(A',B')=H(A,B) for a polynomial H. Maximum degree D forces H
to be constant. Thus the kernel has dimension one.

The signed D by D cofactors give a nonzero integer kernel vector.
Each cofactor has absolute value at most D! C_D^D by its
determinant expansion. Divide this vector by its coefficient gcd
and take A to be the truncation of Bf. This gives the primitive
integral pair, with

$$
 |B_j|\leq D!C_D^D,\qquad
 |A_j|\leq(D+1)C_D D!C_D^D.
$$

The integer coefficients of A introduce no new denominator or
content. Summing these bounds proves

$$
 \|A\|_1+\|B\|_1
 \leq(D+1)(1+(D+1)C_D)D!C_D^D=H_D.                 \tag{1}
$$

This bound uses only coefficients through degree 2D, even when the
actual contact N is much larger.

## The real place excludes the zero value

Suppose that f_2(xi)=-Y for one fixed positive integer Y. Define
the ordinary integer image

$$
 u=3^D B(\xi),\qquad v=3^D A(\xi),\qquad W=uY+v.
$$

First assume W=0. If u=0, then v=0 as well. This would make
both A and B vanish at xi, contradicting coprimality. Hence u is
a nonzero integer, and |B(xi)|>=3^(-D).

At the real place f(xi)>=0, so the analytic error E=Bf-A obeys

$$
 |E(\xi)|=|B(\xi)|(f(\xi)+Y)\geq3^{-D}.             \tag{2}
$$

For 2/3<r<1 and |z|=r, positivity of the coefficients gives
|f(z)|<=f(r). Since r<1, (1) implies

$$
 |E(z)|\leq\max(1,f(r))
                  (\|A\|_1+\|B\|_1)\leq K_r H_D.
$$

The function E(z)/z^N is analytic through zero. The maximum
principle on the disk of radius r therefore yields

$$
 |E(\xi)|\leq K_rH_D(\xi/r)^N.                       \tag{3}
$$

The first strict inequality in the statement makes (3) less
than 3^(-D), contradicting (2). Thus it proves W!=0. Positivity
is used to separate a negative dyadic bank from the real value,
not to identify the two values or to assume a sign for A or B.

## The dyadic place excludes the nonzero value

The power series E=Bf-A has integer coefficients and contact N,
so v2(E_2(xi))>=N. The assumed dyadic bank identity gives

$$
 W=-3^D E_2(\xi),\qquad 2^N\mid W.                   \tag{4}
$$

On the other hand, since Y>=1 and xi<1, (1) gives the complete
ordinary price

$$
 |W|\leq Y3^D(\|A\|_1+\|B\|_1)\leq Y3^D H_D.       \tag{5}
$$

If the second strict inequality in the statement holds, (5) is
strictly less than 2^N. This contradicts the nonzero integer W
and (4). No evaluated gcd division or inverse change of source is
needed; both places use the same pair at the same Y.

## Cofinal consequence and its exact scope

Radius at least one implies log C_D=o(D). To see the uniform
maximum explicitly, for every epsilon>0 all sufficiently large k
satisfy c_k<=exp(epsilon k), while the finitely many earlier
coefficients contribute a fixed maximum. Hence
log C_D<=2 epsilon D+O(1). Formula (1) now gives

$$
 \log H_D=D\log C_D+O(D\log D+\log C_D)=o(D^2).        \tag{6}
$$

If limsup N/D^2>0 along a sequence with D tending to infinity,
pass to a subsequence with N>=epsilon D^2 for some fixed
epsilon>0. Fix, for example, r=5/6. Both K_r and Y are fixed.
By (6), each right-hand side in the two logarithmic inequalities
is o(D^2), whereas the corresponding left-hand side is a fixed
positive multiple of N. Both strict inequalities eventually hold,
which is impossible.

For the final assertion, reverse the formal convergents of f(1/X)
at their denominator degrees D=d_i. Coprimality and maximum
degree D are preserved, and
[[theory/g1_tower/L3309_endpoint_pade_rank/_proof|the formal error formula]]
gives contact N=d_i+d_(i+1)>2d_i. A nonrational series has d_i
tending to infinity. The conclusion just proved forces
N/d_i^2 to tend to zero if f_2(xi)=-Y. Since d_i/d_i^2 tends
to zero, this is d_(i+1)=o(d_i^2).

This is not a bounded-ratio theorem: jumps such as d_(i+1) of
order d_i^(3/2) satisfy its conclusion and still leave arbitrarily
large gaps between normal cuts. The real-radius assumption is also
essential to this proof; H1 by itself has not supplied it for the
whole original source.
