---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/adjustable_contact
desc: Fractional contact and complete original images repair homogeneous price estimates while leaving actual-value selection open.
tags: []
sources: []
created: 2026-10-29T15:02:00Z
updated: 2026-10-29T15:02:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/adjustable_contact

This is a supporting calculation for the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/_index|original-source price argument]], using the complete horizontal source in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/point_contact|the literal-point reduction]]. Fix one positive integer orbit and one exit x0, with C=x0+1>=2. Write E_k for cumulative even letters through odd ordinal k, E_-1=0, c_k=2^E_k-2^E_(k-1), F=sum c_k z^k and G=sum 2^E_k z^k. Thus F=(1-z)G-1 and G(2/3)=3(1-C) in Q_2. On an assumed divergent positive orbit, [[theory/g1_tower/L11053_distinct_odd_source_price/_index|the distinct-odd-state bound]] gives sum_(l<=k)c_l(2/3)^l=O_C((k+1)^(1/6)). No argument here substitutes changing finite realizers for this integer.

## A fixed fraction of free contact variables

For d,s>=0 define the integral module

    K_(d,s,N)={S=(S_0,...,S_d): deg S_j<=s+j,
              ord_z(sum S_j(z)G(z)^j)>=N}.

Its variable count is V=(d+1)(s+1)+d(d+1)/2. The complete integer
original image is

    J_S(X)=sum_(j=0..d) 3^(s+j) S_j(2/3)(1-X)^j.          (1)

Every term is integral because deg S_j<=s+j. At the unchanged C,

    J_S(C)=3^s sum S_j(2/3)G(2/3)^j,

so 2^N divides J_S(C). This is the exact image of the mixed point-contact
polynomial with z-cap d+s and source degree d. No formal-u lift is inferred.

Put q=2/3, alpha=log2(3), beta=alpha-1. The positive partial sums obey

    (1-q) sum_(l<=k)g_l q^l
      =1+sum_(l<=k)c_l q^l-g_k q^(k+1)
      <=1+sum_(l<=k)c_l q^l.

Thus for a fixed original divergent positive source there is B_C>=1 with

    [z^k]G^j <= B_C^j(k+1)^(j/6) 2^(beta k).             (2)

The sum of the absolute entries in contact row k is at most
V B_C^d(k+1)^(d/6)2^(beta k). Compare the (H+1)^V integer points of a
coefficient box with the product of the N integer row-image counts. Two
points have the same image once that product is smaller. Their difference
is a nonzero integral contact vector with

    log2 ||S||_1 <= beta N(N-1)/(2(V-N))
                    +O_C(d N log(N+1)/(V-N)+log V).       (3)

This is a direct box argument and does not assume full row rank. Using all
N rows is an upper bound even if some are dependent. Also

    ||J_S||_1 <= 3^(s+d) 2^d ||S||_1.                    (4)

At s=0, N=floor(theta V), fixed 0<theta<1, equations (3)-(4) give

    N-log2 ||J_S||_1
      >= [theta/2-beta theta^2/(4(1-theta))]d^2
          -O_C(d log(d+1)),                              (5)

provided J_S is nonzero. The bracket is positive whenever
theta<2/(2+beta). For theta=1/2 it is exactly

    (3-log2(3))/8 > 0.

The O_C(d) cost of C^d does not consume this quadratic surplus. This repairs
the cubic upper estimate at N=V-d-2: that estimate used only d+2
free coefficients, whereas the present choice leaves a fixed fraction of V.
It does not prove that a useful class lies among the short vectors.

### A zero original polynomial can be removed cheaply

If J_S=0, independence of the powers (1-X)^j gives S_j(2/3)=0 for
every j. By Gauss's lemma every nonzero S_j is integrally divisible by
3z-2. Write S_j=(3z-2)R_j. Since 3z-2 has nonzero constant term, the
exact contact order of sum R_j G^j is unchanged. Moreover

    ||(3z-2)R_j||_1 >= (3-2)||R_j||_1=||R_j||_1.

Division lowers all z-caps by one and never increases the coefficient
norm. Iterate if the new original image is still zero. Negative caps mean
that component is zero. By s=-d only the constant S_d could remain; its
product with G^d has order zero, so it cannot be a nonzero contact when
N>=1. Consequently the division must produce a NONZERO original polynomial
before that endpoint. The bound (4) can only improve as s decreases, and
its image remains integral and has source precision N. Negative s in this
argument is only a cap convention; all nonzero terms have s+j>=0.

Hence the positive allowance (5) can be attained by a nonzero original
polynomial. The remaining distinction is exact and unavoidable:

    J is not the zero polynomial  does not imply  J(C)!=0.

On an actual integer source, a polynomial below the integer-value threshold
must instead have the factor X-C. This proof uses the distinct-state source
envelope, not the H1 run/reset structure, so it cannot by itself supply the
missing H1-specific arithmetic input.

## Removing a universal source root and widening the band

For 0<=r<=d restrict K_(d,s,N) to S_0=...=S_(r-1)=0. Let T_j=S_(j+r).
There is an EXACT integral identification with K_(d-r,s+r,N), because

    sum S_j G^j = G^r sum T_j G^j,
    deg T_j<=s+r+j,
    J_S(X)=(1-X)^r J_T(X).                               (6)

The constant term of G is nonzero. Therefore multiplication by G^r
preserves the condition of having its first N coefficients equal to zero,
even when that constant is not a unit of Z. No saturation is omitted.

This removes an admissibly nonzero factor: C>=2, so C-1 is not zero. For
an arbitrary image J=(1-X)^r Q with precision e at C, division costs
exactly r v2(C-1) in available precision. The coefficient bound

    ||Q||_1 <= binom(deg J,r)||J||_1 <= 2^deg(J)||J||_1   (7)

follows from the truncated coefficients of (1-X)^(-r). For one fixed C
and r<=d this costs O_C(d), below the quadratic allowance. A factor X+1
can be treated with its own paid v2(C+1). Neither is the actual-root factor
X-C. Removing the known inadmissible factors preserves any X-C factor.

Equation (6) describes the restricted module, not every polynomial in the
full image divisible by 1-X. In particular for s>0, J(1)=0 only says
S_0(2/3)=0; it need not mean S_0 is identically zero. No free lift of that
larger image kernel is claimed.

When s is proportional to d the same box proof applies. At near-maximal
contact N=V-d-2 its elementary price is still cubic in d. At fixed fractional
contact it is quadratic with a positive allowance. Thus the widening is a
real change in the integral image, but a crude full-row estimate still does
not pay a selected nonroot at the near-maximal orders.

## Reducing the complete original image before pricing it

Let I be the integer lattice of all coefficient vectors in (1), computed
from the saturated integral contact kernel. The norm in the integer
consumer is the norm of this complete original polynomial, so it is valid
to reduce I directly instead of paying a particular auxiliary lift's norm.
This is not a claim about cheap formal-u representatives.

For full-rank I in Z^(d+1), write its index as 2^a b with b odd. Then

    I_odd=I+2^a Z^(d+1)                                 (8)

is its full odd saturation. In Z^(d+1)/I, multiplication by 2^a has image
exactly the odd-primary subgroup. Consequently [Z^(d+1):I_odd]=2^a.
Every J in I_odd has an odd multiple in I and therefore still satisfies
2^N|J(C). No binary precision is removed for free. After individual
primitive division the binary part of the content is explicitly debited.

The finite computations retain all integer contact rows, certify kernel
nullity and saturation, form the entire image by integer HNF, and perform
unimodular LLL in its ORIGINAL coefficient metric. The outputs are not
claimed to be shortest vectors. Exact source orders are evaluated from a
sufficiently long complete prefix, never from a zero residue interpreted
as infinite order.

For a selected family with no common admissible integer root C>=2, put

    h=min_J (e_J-bit_length(||J||_1))/deg J.               (9)

Every positive integer realizing the declared prefix has C>2^h. Otherwise
all its integer polynomial values would be zero, contrary to the guard.
The guard used in these tests permits a common product of X-1 and X+1:
both roots are inadmissible here, and their exact divisions are checked.
It does not presume a random polynomial has no integer roots.

The formal unit-reset word has c_(R_j)=2^j,
R_j=j(j+3)/2. The second word keeps complete long even blocks, with
E_(R_j)=1+floor(R_j/2) and c_(R_j)=2^E_(R_j)-2^E_(R_(j-1)).
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/point_contact|literal-point argument]] proves positional H1 on these
formal words. They are not asserted to have infinite positive integer
realizers. The two-adic source for each word is fixed across its tests.

| Source | d | s | N | Complete image rank | Certified admissible-root-free h |
| --- | ---: | ---: | ---: | ---: | ---: |
| unit resets | 8 | 0 | 35 | 9 | 5 |
| unit resets | 12 | 0 | 77 | 13 | 29/4 |
| unit resets | 8 | 4 | 71 | 9 | 39/4 |
| unit resets | 8 | 8 | 107 | 9 | 57/4 |
| unit resets | 12 | 6 | 155 | 13 | 57/4 |
| unit resets | 12 | 12 | 233 | 13 | 247/12 |
| unit resets | 16 | 8 | 271 | 17 | 73/4 |
| half-clock resets | 8 | 0 | 35 | 9 | 43/8 |
| half-clock resets | 12 | 0 | 77 | 13 | 31/4 |
| half-clock resets | 8 | 4 | 71 | 9 | 83/8 |
| half-clock resets | 8 | 8 | 107 | 9 | 33/2 |
| half-clock resets | 12 | 6 | 155 | 13 | 49/3 |

All the displayed families need only two of the reduced outputs. The
full basis, primitive coefficients, contents, source orders and exact
guards are retained in the generated witness files. These finite bounds
are stronger than the corresponding auxiliary-coefficient reductions.
They imply no asymptotic rate, eventual normality or arbitrary-H1 acquisition.
Here N is contact order, not the total precision needed for every extra
valuation. Each output records `residue_precision`; take its maximum over
the selected family and retain the complete formulaic word through that
precision, so every omitted source term has at least that binary order.
The displayed gain uses this longer unchanged-source prefix when necessary.

### The attempted cofinal image estimate and its precise break

The intended repair was to convert the small image index and quadratic
homogeneous allowance into a cofinal short family avoiding C. A generic
successive-minimum argument does not do that. The comparison lattice

    Lambda_(e,d)(C)={J in Z[X], deg J<=d: J(C)=0 mod 2^e}

has index exactly 2^e, because its evaluation map is surjective. It
contains the exact direction X-C. Every member with nonzero value obeys

    log2 ||J||_1 >= e-d log2 C.                          (10)

At d of order sqrt(e), this is of order e, not e/(d+1). Thus an
index-to-balanced-basis inference is false even for a full integer image
with every odd factor already removed. This is the growing-degree form
of the existing L1455/root-aware obstruction, not a new no-go theorem for
the literal source. It rules out the generic inference used by this
attempt. It does not rule out a bound using actual H1 reset structure.

The exact ordinary controls confirm the issue in the ACTUAL contact
module, not just the abstract comparison lattice. At d=s=6, N=62:

| Fixed x0 | C | Image rank | Actual-root behavior |
| --- | ---: | ---: | --- |
| 1 | 2 | 6 | Every basis image vanishes at C. |
| 7 | 8 | 6 | Every basis image vanishes at C. |
| 8 | 9 | 6 | Every basis image vanishes at C. |
| 62 | 63 | 7 | Six reduced outputs vanish at C; the remaining nonroot has h=35/6<log2(63). |

These examples are not H1 counterexamples. They refute an automatic root
guard from growing degree, wider bands or complete image reduction. The
root-seven determinant control remains Delta(M)=9(M-7)/4096, with its
zero at M=7. That bank coordinate is not silently replaced by C=8.

## Signed and multiplier controls

The complete cycle sources

    F=z/(1-2z),              a=3, C=2;
    F=z^2/(1-2z^2),          a=3, C=-4;
    F=7z^2/(1-8z^2),         a=5, C=4

satisfy F(2/a)=-C and F(1)=-1. The second is the 3x-1 cycle 5,7,10;
the third is the 5x+1 cycle 1,3,8,4,2. In general the correct coordinate
is C=(a-2)x0/b+1 for the odd map (a*x+b)/2.

Writing F=B/A, the polynomial

    P_D(z,Y)=(A(z)Y-B(z))(Y+1)^(D-1)

has exact source contact at EVERY order, point multiplicity at least D
at (1,-1), and a nonzero original image retaining X-C. The tests check
every mixed point jet and the exact original factor for D=2,4,8,16.
This is an all-order algebraic control, not an extrapolation of a census.

The fractional-contact homogeneous allowance is also positive for a=5
at theta=1/2: its bracket becomes (3-log2(5))/8. The extra powers of a-2
in the original image cost only O(d) for fixed a. Accordingly no claimed
3-versus-5 distinction comes from this homogeneous counting step. The
actual nonroot selection is indispensable. The H1 and positive integer
domain must be used in a future quantitative selection theorem.

## Post-mortem and exact next construction

The near-maximal-contact cubic bound is not an obstruction to every
growing-degree contact construction. Fixed fractional contact repairs it,
and exact division repairs a zero ORIGINAL POLYNOMIAL. These repairs stop
at the actual-value kernel. Universal-root stripping then changes the
integral band exactly, and direct original-image reduction repairs the
finite prices on both complete formal H1 controls. The first generic
cofinal inference after those repairs fails by (10). The actual controls
show that enlarging the band alone does not repair that inference.

The remaining task is precise: at a cofinal sequence of orders in these
full integral modules, use the COMPLETE literal H1 resets to bound one
class outside the evaluation kernel J(C)=0, or a family whose common
admissible roots are excluded, with its original norm and content paid.
An elementary coefficient-box estimate, a larger rank census or a claim
that finite LLL bases are asymptotically balanced does not provide it.
No elementary cofinal selected-value estimate is proved here.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/complete_borders|complete-border calculation]] tests the exact correction in the same image, then retains all mixed Hasse-jet relations and constructs a first nonzero value section. Its bound can track the fixed-source ceiling. The remaining tool must use actual H1 reset structure to price a changing original polynomial outside its exact value kernel. The full actual-H1 supplier remains target-equivalent by the integer consumer and converse vacuity; no independently confirmed strict weakening is claimed.

**Current verification record.** These are author-recorded supporting calculations for the selected-value gap. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/_index|runnable evidence]] regenerates all 40 declared finite triangular systems, full image kernels, guards and signed controls. The two formal source words are not asserted to have infinite ordinary positive realizers. Finite image reduction supplies no all-order normality, cofinal gain or proof of L527.
