---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/literal_transport
desc: "Whole reset pullback preserves the mixed Hasse phase; growing degree separates new value classes from actual-root directions."
tags: []
sources: []
created: 2026-10-29T17:35:00Z
updated: 2026-10-29T17:35:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/literal_transport

## Complete literal module

Fix the shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x.
Let E_k count the even steps before odd step k+1, starting at x0,
and put g_k=2^E_k and G(z)=sum_(k>=0)g_k z^k. Complete even blocks,
including any initial one, are retained. For the corresponding even-letter
source F, one has F=(1-z)G-1 and G(2/3)=3(1-C) in Q_2, where C=x0+1.
The real finite-prefix estimate is separate from this two-adic evaluation.
These identities and their fixed-integer scope are established in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/point_contact|literal point-contact argument]].

For nonnegative d,s,N let

    K_(d,s,N)={S=(S_0,...,S_d): S_j in Z[z], deg S_j<=s+j,
                               ord_z sum_j S_j G^j >= N}.

Its integer original-image map is

    J_S(X)=sum_j 3^(s+j) S_j(2/3)(1-X)^j.

The triangular caps make each coefficient integral. At the fixed source,
2^N divides J_S(C). An odd saturation of an image lattice permits only
division by odd integers, so preserves this binary divisibility; binary
primitive content must still be paid when divided out.

## Reset transport and the full phase

Cut immediately after O odd steps, before any following even step.
Write E=E_(O-1), T=O+E, a=3^O, and

    H(z)=sum_(l<O) 2^E_l z^l,
    G(z)=H(z)+2^E z^O G_tail(z),
    c=sum_(l<O) 2^l 3^(O-1-l) 2^E_l,
    Pi=c+2^T-3^O.

Every even toll is retained, Pi>=0, and the states satisfy

    2^T C_tail=a C+Pi.                                      (1)

For a tail contact S in K_(d,s,N), substitute G_tail=(G-H)/(2^E z^O).
Multiplication by (2^E z^O)^d gives the polynomial contact

    sum_i S_i(z)(2^E z^O)^(d-i)(Y-H(z))^i.                  (2)

The coefficient of Y^j has degree at most s+Od+j:
each summand has degree at most
s+i+O(d-i)+(O-1)(i-j)=s+Od-(O-1)j.
Thus (2) belongs to K_(d,s+Od,N+Od). Its source specialization is
2^(Ed) z^(Od) sum_i S_i G_tail^i, so the asserted contact order is exact
as a lower guarantee. Evaluating the original image yields

    A J(X)=2^(dT) J((aX+Pi)/2^T).                           (3)

For example 3^O H(2/3)=3c, which verifies the constants in (3).
In particular an actual root at C_tail remains a root at C.

Let I be a full-rank odd-saturated tail image in Z[X]_(<=d).
At C_tail write its Hasse jets as `J^[r](C_tail)`, let e_r be the
minimum binary orders of these jets, and let [Z^(d+1):I]=2^alpha.
The Hasse transformation is integral unimodular at an integer center.
The normalized jet lattice L consists of the vectors
`(2^(-e_r)J^[r](C_tail))_(0<=r<=d)`, and has index2^kappa, where

    kappa=alpha-sum_r e_r.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/complete_borders|complete mixed-jet membership theorem]] keeps L in addition
to the separate orders e_r. Let I' be the odd saturation of A I.
Differentiating (3) in the Hasse convention gives exactly

    (A J)^[r](C)=a^r 2^((d-r)T) J^[r](C_tail).

Consequently

    e'_r=e_r+(d-r)T,    kappa'=kappa,
    L'=odd_sat(L diag(1,a,...,a^d)).                         (4)

Indeed the binary determinant cost of (3) is
T d(d+1)/2, the sum of the added jet orders. The remaining diagonal
factor is odd and is precisely handled by odd saturation. It cannot
supply a new independent binary phase. For formal sources, the finite
calculation uses compatible integer residues at certified precision;
it does not assert a positive integer orbit with that whole formal tape.

Sixteen reset inputs use the unit-reset tape, half-clock tape, and
ordinary sources x0=62 and27, with (d,O)=(2,2),(3,2),(3,5),(4,5),
s=d and N=(d+1)(s+1)+d(d+1)/2-d-2. Fifteen have full images;
the x0=27,d=2,O=2 image is deficient and is explicitly excluded from
the full-rank assertion. At C=63,d=4,O=5,T=6, the tail orders
(41,3,1,1,0) become (65,21,13,7,0), with kappa=4 unchanged.
The transported image has index2^110, while the entire wider original
module has index2^58. Transport is an inclusion, not equality with the
whole wider module.

## The fixed-source section and changing degree

For a full odd-saturated image at a positive C>=2, put nu=e_0 and
b=kappa+max_(r>=1)e_r. The complete-border argument constructs an
exact-value section and proves

    2^nu/C^d <= min_(J in I, J(C)=2^nu) ||J||_1
      <= 2^nu/C^d + 2^(b-1)(d C+C/(C-1)).                  (5)

If r=1 maximizes the imported nonconstant orders, (4) gives
nu'-b'=T+e_0-e_1-kappa. Conditional on
nu'-b'-(d+1)log2 C-log2(d+2) tending to infinity, (5) approaches
its lower bound in relative error. Its degree-normalized gain then
approaches log2 C, not infinity. This is a conditional consequence of
the exact bound, not an assertion that all reset sequences satisfy it.

Growing source degree is a different operation. At the same s,N,
the full new image contains I+XI from the old degree-d image.
For the second inclusion, multiplying sum S_j G^j by G preserves
contact and fits the next caps; its image is 3(1-X)J.
Odd saturation therefore admits (1-X)J and hence XJ as well.
Let G_d=odd_sat(I+XI) and I_plus be the new full odd-saturated image.
Evaluation at C gives the exact sequence for each image, with root
kernel denoted by a subscript0. Comparing the two sequences gives

    [I_plus:G_d]
      =[I_plus,0:G_d,0] [I_plus(C):G_d(C)]
      =[I_plus,0:G_d,0] 2^(nu-nu_plus).                    (6)

A large new-image quotient may therefore be entirely in the root
kernel. It is not a nonzero-value certificate. Sixteen fixed-order
tests, with the same four sources and (d,N)=(3,17),(4,29),(6,54),(6,62),
retain both factors. For the unit tape at N=54 there is no extra image;
for C=63 at that order all extra directions are in the actual-root
kernel. At C=28,d=6,N=62 the11-bit extra index splits into4 value bits
and7 root bits.

The growing complete bands (d,s,N)=(6,6,45),(7,7,55),(8,8,66)
also pay the least binary conductor taking the *whole* previous I+XI
into the new image. For the unit, half-clock, C63 and C28 inputs the
two conductors are respectively (11,13), (13,15), (13,13), (12,13).
The retained primitive witnesses have conservative normalized gains
as follows; a norm's bit length replaces its logarithm in these bounds.

| Source | First band | Second band | Third band | Guard |
|---|---:|---:|---:|---|
| Unit reset | 8 | 60/7 | 9 | Family has no admissible common integer root |
| Half clock | 26/3 | 62/7 | 39/4 | Same family guard |
| C63 | 35/6 | 41/7 | 47/8 | Actual value is nonzero |
| C28 | 14/3 | 33/7 | 19/4 | Actual value is nonzero |

Only the explicitly inadmissible common roots -1 and1 are removed
in the family guard. The formal tapes are not integer H1 realizations,
and the actual controls respect their fixed-source ceilings. Retained
polynomials, paid content and full-image membership are checked without
requiring a future lattice reduction to return the same basis.

Peeling an actual root does not transfer the original value precision.
If J=(X-C)^r Q, reverse triangle inequality gives
||Q||_1<=(C-1)^(-r)||J||_1, while `Q(C)=J^[r](C)`.
The relevant precision is the r-th Hasse jet order. In the tested
growing actual-root directions, peeling produces monomials with no
new gain: C63 has binary order0, and at C28 the order is2 times the
remaining monomial degree. The separate jet orders already account
for this.

## The literal state quotient

The apparent extra integrality in

    H_C(z)=(G(z)+3x0)/(3z-2)=sum h_k z^k

is exactly the original state recurrence. If y_(k+1) is the state just
after odd step k+1, direct prefix substitution gives

    h_k=-2^E_k y_(k+1),
    2h_k=3h_(k-1)-g_k  (k>=1).                            (7)

On a plateau of g_k=g, this becomes
2(h_k-g)=3(h_(k-1)-g). A plateau of length L therefore forces the
old divisibility 2^L | (h_before-g), with the first plateau position
indexed by this recurrence. It supplies no extra integer constraint.

For the general odd map (a x+b)/2, b in {-1,1}, define
C=1+(a-2)x0/b. The quotient (G+a x0/b)/(az-2) has
h_k=-2^E_k y_(k+1)/b and obeys, on a plateau,

    2((a-2)h_k-g)=a((a-2)h_(k-1)-g).                       (8)

The evidence checks96 odd ordinals for (a,b,x0)=(3,1,62),(3,1,27),
(3,1,7),(3,-1,5),(5,1,1). Thus this quotient identity does not
distinguish the target from the control maps. The real size estimate
for it recovers the existing positive-prefix bound; it provides no
additional H1 price saving.

**Standing.** The algebraic deductions are author-recorded. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/evidence/_index|finite evidence]] checks the stated complete domains.
Neither reset transport, degree growth nor state-quotient integrality
supplies the cofinal selected nonzero-value price.
