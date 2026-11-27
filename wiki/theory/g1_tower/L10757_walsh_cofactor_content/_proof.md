---
name: theory/g1_tower/L10757_walsh_cofactor_content/_proof
desc: Walsh Smith invariants cancel large raw cofactors, while a symbol flip removes most guaranteed dyadic content.
tags: []
sources: []
created: 2026-10-28T21:55:00Z
updated: 2026-10-28T22:24:20Z
---

# theory/g1_tower/L10757_walsh_cofactor_content/_proof

***

## The complete Smith divisor

Let q=2^r, N=q-1, alpha a generator of F_q^*, and

    epsilon_j=(-1)^Tr(alpha^j), 0<=j<N,
    C_ij=epsilon_(i-j mod N).

Let J be the all-one matrix. Direct additive-character summation gives

    C C^transpose=q I-J,   C J=J C=-J,
    C(C^transpose-J)=q I.                              (W1)

The trace pairing (x,y)->Tr(xy) is nondegenerate over F_2. Indeed
the trace polynomial is nonzero of degree less than q, so its linear
functional is nonzero; multiplication by a nonzero x is a permutation
of the field. Thus the q by q character table, with zero included,
is a column permutation of the r-fold tensor power of

    H_2=((1,1),(1,-1)).

Integer row and column operations put H_2 in Smith form diag(1,2).
Their tensor powers are unimodular, so the full character table has
Smith entries 2^j with multiplicity binom(r,j), 0<=j<=r.

After the zero row and column are placed first, the same table has
block form ((1,1^transpose),(1,C)), up to row and column permutations.
Subtract its first row and column to obtain diag(1,C-J). Therefore
C-J has Smith entries 2^j with multiplicity binom(r,j), 1<=j<=r.
Equation (W1) says q C^(-1)=C^transpose-J. Taking the Smith form
of this inverse identity reverses and complements the exponents.
Consequently the COMPLETE Smith form of C is

    2^j with multiplicity binom(r,j), 0<=j<r.           (W2)

This identifies every prime power in the determinantal divisors, not
only their support. Let e_1<=...<=e_N be the exponent list (W2),
E_r(s)=sum_(i<=s)e_i, and delta_s=2^E_r(s), delta_0=1. Every s by s
minor of C is divisible by delta_s, and delta_s is their positive gcd.

## Small primitive cofactors despite a large raw spectral sum

The singular values of C are 1 once and sqrt(q) N-1 times, by (W1).
Thus every s by s minor has absolute value at most q^(s/2). On
dividing the shared determinantal divisor, its absolute value is at most

    2^(r s/2-E_r(s)) <= 2^(q sqrt(r)/4).                (W3)

To prove the uniform inequality, the largest partial sum of the
decreasing numbers r/2-e_i is at most

    sum_(j<r/2) (r/2-j) binom(r,j)
       = (q/2) E|B-r/2|
       <= (q/2) sqrt(Var B)=q sqrt(r)/4,

where B is the sum of r independent fair binary digits. These identities
are finite binomial sums. The variance computation is r/4, so no limit
or probabilistic premise about a Collatz source enters the estimate.

Consider any rectangular submatrix of C of rank s. A nonsingular pivot
minor and one free column at a time give cofactor vectors spanning its
rational nullspace. Divide every such vector by delta_s. Each vector
is integral, still belongs to the same kernel, and has every entry
bounded by the right side of (W3). These vectors need not constitute a
basis of the full integer kernel; rational spanning is the property used.

In particular let G(z)=sum_(j<N) epsilon_j z^j, 1<=T<=N and 0<=n<T.
The coefficient constraints

    QG-R=0 mod z^T, deg Q<=n, deg R<n                  (W4)

have entries epsilon_(i-j), with rows i=n,...,T-1 and columns j=0,...,n.
They are an actual submatrix of C, with no wrap or omitted coefficient.
The construction gives integer pairs spanning the rational solution
space, each satisfying

    ||Q||_1+||R||_1 <= (n+1)^2 * 2^(q sqrt(r)/4).       (W5)

The low part of QG gives R and costs at most n||Q||_1. Complete
coefficient-gcd division can only improve (W5). All polynomial contact
equations remain exact after division; there is no loss of formal
contact order. This is coefficient content before specialization,
distinct from endpoint content or the gcd of a pulled-back affine form.

The raw positive logarithmic spectral sum is
(N-1)log(q)/2, of order N log N, as in L10755. Equations (W2)--(W5)
prove that this same family nevertheless admits a primitive coefficient
bound exp(O(N sqrt(log N))). Thus its raw spectral obstruction cannot
be promoted to a primitive-coefficient obstruction.

## One symbol destroys the large guaranteed power-of-two divisor

Flip one epsilon_j, and let C' be its circulant. It has the form

    C'=C-2 epsilon_j P_j,

where P_j is a permutation matrix. Write C=J-2T_0, with T_0 the
binary trace-pairing matrix. Over F_2 it has rank r. The binary matrix
U=(J-C')/2 therefore satisfies

    U=T_0+P_j mod2,   rank U>=N-r.

Use the (0,0) entry of C', which is +1 or -1, as a unit pivot. After
integer row and column elimination the remaining (N-1) square block
K has even entries. Modulo two its quotient K/2 has entries

    U_ij+U_i0+U_0j+U_00, 1<=i,j<N.

This is the restriction of U to a codimension-one domain followed by
a projection with one-dimensional kernel. Its rank is at least
N-r-2. Hence C' has one odd Smith entry and at least N-r-2 entries
whose two-valuation is exactly one. For every

    1<=s<=N-r-1,

the exact two-valuation of the gcd delta'_s of all s by s minors is

    v2(delta'_s)=s-1.                                  (W6)

The range is used only when nonempty. No assertion about the odd part
of delta'_s is made. No lower bound on every primitive Padé pair follows
from (W6); selected minors can have additional content, and another
basis or a wider degree band may have smaller vectors.

For a nonzero flipped index j modulo N there is a stronger exact
statement: the two-primary Smith entries of C' are 1,2,...,2.
Thus (W6) holds for every 1<=s<=N. Here is why the index zero is
distinguished, with no assumption about its unresolved higher entries.

Over F_2 the binary trace circulant T_0 is an idempotent. In its
convolution square, the terms from two unequal indices cancel in
pairs; the remaining term at index i is Tr(alpha^(i/2)), equal to
Tr(alpha^i). Its image is the r-dimensional space of functions

    i -> Tr(b alpha^i), b in F_q.

The shift P_j commutes with T_0 and acts on this image by the field
multiplier alpha^(-j). Therefore T_0+P_j is invertible: on the
kernel of T_0 it is P_j, and on the image it is I+P_j, whose field
multiplier 1+alpha^(-j) is nonzero precisely when j!=0 modulo N.

Let U=(J-C')/2 over the integers. The argument proves det U is odd.
Its row sum is q/2+epsilon_j. The rank-one determinant identity gives

    det C' = (-2)^N det U * (1+2epsilon_j)/(q+2epsilon_j).

For r>=2 the numerator factor is odd and the denominator has exact
two-valuation one. Hence v2(det C')=N-1. Since C' modulo two is J,
it has one odd Smith entry and all the others are even; the determinant
valuation forces every remaining entry to have valuation exactly one.
For r=1 there is no nonzero index j. When j=0, I+P_j vanishes on
the trace image, so this stronger argument does not apply.

## Checks, controls, and remaining scope

Exact checks reconstruct finite fields and their generators at r=3,4,5,6,8,10.
They verify (W1), the Smith forms and the one-flip two-primary statement
through r=6, including the zero, first, central and last flip indices.
The trace-circulant idempotence is checked at those orders as well.
Canonical pivot-cofactor pairs at the balanced order are
computed through r=10, with full coefficient gcds, polynomial contact,
the shared Smith divisor and the primitive norm bound retained.

For the r=8 control the clean rank-127 cofactors have shared
two-valuation 368; the displayed one-flip pairs have two-valuation 126.
Their primitive coefficient norms have binary lengths 274 and 273,
compared with 18 and 23 for the clean pairs. At r=10 the corresponding
lengths are 1565 and 1565 after the flip, compared with 137 and 138.
These are exact finite results for the stated cofactor construction,
not asymptotic lower bounds for all approximants.

These symbols translate to legal balanced gap pairs 01/10 for the
block maps of L10753. The entire matrix argument transports unchanged
to a=3,eta=-1 and a=5,eta=1; the multiplier enters the subsequent
clock specialization and height payment. No auxiliary bank is assumed
rational, and the source words are not asserted to have positive integer
realizers. A cofinal contradiction still requires a useful nonzero
form on one fixed original bank, with all prefix factors paid.

The all-H1 supplier is open. The theorem repairs the raw-spectral
transfer failure on this exact structured family. Equation (W6) gives
the precise failure of carrying its large guaranteed dyadic divisor
through an arbitrary symbol perturbation. Arithmetic beyond that
divisor, rank-band selection and the full specialized gcd remain
separate possible inputs.
