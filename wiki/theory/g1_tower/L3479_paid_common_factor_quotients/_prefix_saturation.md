---
name: theory/g1_tower/L3479_paid_common_factor_quotients/_prefix_saturation
desc: Whole-prefix integrality gives an exact all-tape three-saturation index, primitive prefix coordinates and a unit evaluation class, with its cofinal price open.
tags: []
sources: []
created: 2026-10-28T10:21:22Z
updated: 2026-10-28T10:21:22Z
---

# theory/g1_tower/L3479_paid_common_factor_quotients/_prefix_saturation

***

Author-recorded mathematical supplement to L3479. No independent review
or L527 solution is claimed.
The source, common dyadic precision, complete prefix and full ordinary norm
are retained throughout. This enlarges the earlier coefficient lattice; it
does not assert that its new vectors belong to the former integer span.

## 1. The repaired lattice and its consumer

Fix one infinite binary tape delta, and use the original source

    D_k = sum_(i<k) delta_i,
    a(k) = 18k^2+k+3D_k,
    b(k) = 29k(k-1)/2+32k+2D_(k+1)+2,
    h_k = 2^a(k) (3^(14k+2delta_k+2)-2^(21k+3delta_k+3))/3^b(k).

In particular v_3(h_k)=-b(k), b is positive and strictly increasing, and
its second differences are at least 27. The coefficients converge at two
and in the ordinary absolute value. The retained bound is H_R(1)<1/4.

At order n and quotient level 0<=t<=floor(n/2), put

    d=2n-t, M=4n-t, L=5n, N=n+t, r=d+1-N=n+1-2t,
    c(j)=36(4nj+floor((j-1)^2/4)-j(j+1)/2)+19j+21floor(j/2),
    e_j=c(j+t)-c(t),
    f_t=b(2n+t-1)-b(2n-1),
    g_j=b(4n-1-j)-f_t.

The earlier normalized lattice L_t^* consists of Q_j=2^e_j 3^g_j u_j,
u_j integral, satisfying (QH)_k=0 for M<=k<L. Its prefix
P=(QH)_<M is integral term by term.

Define S_t by the weaker, exact requirements

    deg Q<=d,  2^e_j divides Q_j,
    P=(QH)_<M belongs to Z[X],
    (QH)_k=0 for M<=k<L.

Only the sum defining each prefix coefficient must be integral. Individual
summands may have denominators. The following statements are proved:

L_t^* is a finite-index sublattice of S_t, of the same rank r.
In the coordinates (Q_j/2^e_j,P_k), S_t is exactly the three-saturation
of L_t^*. Indeed, multiplying any member of S_t by 3^max(g_j) restores
every old coefficient divisibility. Conversely, dividing an old member
by a power of three is allowed exactly when the displayed coordinates
stay integral. There is no saturation at two and no free division of P.

Every member has the same warranted precision

    E_t=414n^2-10n+3D_(3n)+a(3n+t)-a(3n)-c(t).

This uses only the dyadic coordinate weights and the contacts. For k=L+l,
the minimum of e_j+a(k-j) occurs at j=d and equals
E_t+a(3n+t+l)-a(3n+t). These bounds tend to infinity. Odd division changes
none of them. Thus v_2(Q(1)H_2(1)-P(1))>=E_t.
For Q nonzero the complete norm satisfies

    ||Q||_1+||P||_1 < (5/4)||Q||_1.

This follows from the full ordinary convolution and H_R(1)<1/4, not from
omitting any prefix coefficients. The zero pair satisfies the corresponding
nonstrict inequality.

Consequently the two-direction consumer in the [projected-lift argument](_projected_lifts.md) applies unchanged to
S_t. Two independent evaluated pairs with full norms <=2^(E_t-omega_n),
omega_n tending to infinity, exclude any one fixed rational bank. At an
actual H1 source the bank remains the same fixed -3rho. A nonzero evaluated
pair alone still does not certify nonzero bank error.

## 2. Exact index at three for every tape

The exact index is

    [S_t:L_t^*] = 3^J_t,

where

    J_t = sum_(l=0)^(r-1) b(3n-1-l)
          +sum_(k=0)^(t-1) b(2n+2t-2-2k)
          -sum_(k=0)^(n-t) b(3n-1-2k) - r f_t.            (J)

This is a uniform formula in the actual clock b, including every binary
perturbation. It is not a fit to the finite computations.

Proof. Work at the prime three. The powers 2^e_j are units and can be
carried through every column without altering valuations. A contact minor
on sorted columns j_0<...<j_(N-1) has a unique least-valuation term,
the reversed row-column matching. Strict convexity of b gives

    v_3 det H_contact,J = -sum_(i=0)^(N-1) b(L-1-i-j_i).

For the contact matrix with its old factors 3^g_j, let mu be the minimum
valuation of its maximal minors. The quantity to minimize is

    sum_i [g_(j_i)-b(L-1-i-j_i)].

For i<n, each bracket is strictly increasing in j_i; for i=n it is
constant; for i>n it is strictly decreasing. These monotonicities follow
by writing the difference as b(x)-b(x+n-i)-f_t. The minimizing subset
can therefore be chosen as the first n and the last t columns:

    j_i=i  (i<n),       j_i=i+r  (n<=i<N).

These choices meet all ordering constraints, including the constant
bracket when t>0.

Now include the complete prefix as integer coordinates. The rational
graph/contact matrix is

    B = [ H_(0<=k<L,0<=j<=d)  |  -I_(0<=k<M) ],

with the same dyadic unit column factors understood. Its kernel consists
of the pairs (Q_j/2^e_j,P_k). A maximal minor that uses k Q-columns uses
L-k prefix identity columns, so N<=k<=d+1. After expanding the identity
columns, it is a k by k H-minor. Among all such minors, its least possible
valuation is

    -sum_(i=0)^(k-1) b(L-1-2i).

It is attained by the first k columns and the last k rows. To see the
lower bound without assuming other minors have no zero entries, replace
their sorted rows by the last k rows and their sorted columns by the
first k columns. Every nonzero term's index increases. The replaced
matrix has all indices nonnegative since L-2k+1>=n+2t-1>=0. Reversed
matching then maximizes the sum of b's, uniquely by strict convexity.

Since b is positive, the smallest valuation over all k is attained at
k=d+1. Write

    beta = -sum_(i=0)^d b(L-1-2i).

It remains to compare the exterior-coordinate normalizations. A saturated
integer kernel has primitive maximal minors. This follows by integer
unimodular elimination: extend its basis to a basis of the ambient
integer module, or apply HNF. Its maximal minors are therefore the
complementary equation minors divided by their common divisor. For the
old u-kernel, the three-valuation of that divisor is mu. Multiplying its
coordinates by 3^g_j shows that an old Q-minor on a set I has valuation

    sum_(j=0)^d g_j - mu + v_3 det H_contact,(I complement).

The same complementary-minor proportionality holds in the full graph,
with its prefix coordinates. Hence the minimum valuation of all maximal
minors of an old pair basis is

    J_t = sum_j g_j - mu + beta.

This is exactly the valuation of the index in its primitive pair lattice.
There are no other prime factors in the index, by Section 1. Substituting
the minimizing columns into mu and cancelling the first n summands gives
(J). This proves the formula.

For t/n tending to alpha in [0,1/2], the quadratic part of b gives

    J_t = (29/2)(1-2alpha)(2-3alpha-alpha^2)n^3 + O(n^2)

when t=alpha n+O(1). The O(n^2) is uniform in the binary tape: its
contribution to b(k) is 2D_(k+1)=O(n), across O(n) summands. In particular

    J_floor(n/5) = (1479/125)n^3+O(n^2).

The ordinary covolume, in any fixed normed realization of the coefficient
space, is divided by 3^J_t. This changes the volume bound by a leading
cubic term. It supplies no successive-minimum or coset bound by itself.

## 3. The primitive prefix coordinates and exact image valuation

There is a further uniform consequence of the same minor calculation.
Put

    k0=L-d-1=3n+t-1,        kappa=L-1-2d=n+2t-1.

The last r prefix coordinates P_k0,...,P_(M-1) form a basis for S_t
modulo three; the corresponding r by r minor of any integral basis is
a three-adic unit. All earlier prefix coordinates vanish modulo three.

To verify this, the complementary graph minor is precisely the unique
extremal minor used to define beta: all Q-columns and the prefix identity
columns indexed below k0. Replacing one of the free prefix coordinates
by an earlier prefix coordinate strictly increases its valuation. The
ratio of these minors gives the stated divisibilities.

The coefficient divisibilities can be made more precise. Every member
of S_t satisfies

    v_3(Q_d)>=b(kappa),
    v_3(Q_j)>=b(kappa)
       +sum_(l=1)^(d-j) [b(kappa+2l)-b(kappa+2l-1)]  (j<d).

Moreover, for a fixed three-adic unit u depending on the source,

    Q_d/3^b(kappa) = u P_k0  (mod 3).                    (PIVOT)

Here is the minor comparison. Solve the square H system on rows
k0,...,L-1 for Q from P_k0,...,P_(M-1), with the contacts above M zero.
For the coefficient of P_(k0+e) in Q_j, Cramer's rule deletes column j
and row k0+e from this square H-minor. Its minimum valuation as e varies
is at e=0. Subtracting the full-minor valuation gives exactly the
displayed exponent. For j=d and e=0 this is b(kappa); e>0 strictly
increases it. The unique least terms are units after normalization, so
(PIVOT) follows. Dyadic coordinate factors, if used, are units at three
and do not change this argument.

For r>=2 the evaluated image I_t^sat=ev(S_t) consequently satisfies

    v_3(index(Z^2:I_t^sat)) = b(kappa).                 (IMAGE3)

Indeed Q(1)/3^b(kappa) is u P_k0 modulo three, whereas P(1) is the sum
of the r free prefix coordinates modulo three. These two forms are
independent when r>=2. Their normalized image has rank two modulo
three, and the unnormalized first coordinate always has the claimed
divisibility. For r=1 the evaluated image has rank one; IMAGE3 is not
asserted there.

This is exact control of the three-primary image index, not of its other
prime factors or of a short representative of the P(1) unit class.

## 4. Exact-root recursion survives with only its dyadic scale

When r>=3,

    ker(ev:S_t -> Z^2) = A_t (1-X) S_(t+1),
    A_t=2^(c(t+1)-c(t)).                                (KERNEL)

Proof. If Q(1)=P(1)=0, divide both by 1-X. The quotient coefficient
Q'_j=-sum_(k>j)Q_k is divisible by 2^(c(j+t+1)-c(t)), since e_j
increases. Divide the pair by A_t. The new Q has the next-level dyadic
weights. The divided P is still integral: before dividing by A_t it
is integral by polynomial division; convolution with Q'/A_t has only
odd denominators, so all its original integer coefficients have the
required two-divisibility. The error still starts at degree L. The
new prefix degree is M-2, which is exactly the next contact range.
The reverse multiplication preserves these properties and proves equality.

Compared with the old normalized recursion, its factor
3^(f_(t+1)-f_t) has disappeared by saturation. Therefore, for r>=3,

    [I_t^sat:I_t^old]
       =3^(J_t-J_(t+1)-(r-2)(f_(t+1)-f_t)).             (IMAGE-INDEX)

This follows from the finite-index exact sequences for the kernels and
images: the total index is the kernel index times the image index.
The real coefficient subspace and its projected metric do not change.
Thus the same factor divides its projected covolume exactly. Neither
this identity nor IMAGE3 bounds the ordinary lengths of two image vectors.

## 5. Strict containment and exact first tests

A small explicit witness refutes equality of termwise and whole-prefix
integrality. Take n=1,t=0, the zero tape, and

    q = (3^401/2^91)
        (h_2^2-h_1 h_3, h_1 h_4-h_2 h_3, h_3^2-h_2 h_4).

The exact valuations are

    v_2(q) = (57,148,239),    required dyadic weights = (0,127,239),
    v_3(q) = (182,63,2),      old three-weights = (185,95,34).

P=(QH)_<4 is integral, and coefficients 3 and 4 vanish exactly. Thus
Q lies in S_0 but violates every old three-weight. Its full norm has
487 bits, above E=404: this witness proves strict containment, not an
affordable certificate.

The general construction of a saturated basis is exact. From an old
integral pair basis form the integer matrix F with columns Q_j/2^e_j
and the entire P. If H0 is the nonzero square block of HNF(F^T), then

    S = (H0^T)^(-1) F

is integral and is a primitive basis in that rational graph. The checks
verify H0^T S=F, |det H0|=3^J_t and full rank of S modulo three. The
coefficient basis is then reduced by an exactly certified unimodular
change; P is reconstructed, not merely carried as unchecked data.

At n=10,t=2, J_t=13055 on both the zero tape and the central tape
delta_k=1 iff k>=30. The first two independent evaluated reduced rows
have the following complete ordinary bounds:

| Tape | E_t | Full-norm bit bound | Guaranteed gain |
| --- | ---: | ---: | ---: |
| zero | 40703 | 35528 | 5175 |
| central | 40709 | 36039 | 4670 |

These improve the earlier unrestricted old-lattice bounds 38484 and
38995 (gains 2219 and 1714). They do not turn finite tests into a cofinal
statement. The formula was also checked against exact index calculations
at (n,t)=(4,0),(6,1) on the original test tapes and at (4,1) on prefix
and alternating tapes. The latter give different exponents, 711 and
709; the tape dependence is not suppressed. All source, contact, full
prefix, precision and independence conditions are reconstructed.

The primitive prefix and normalized image statements in Section 3 are
also checked: the indicated prefix determinant is prime to three,
all lower prefix coordinates are divisible by three, the exact Q
divisibilities and PIVOT hold, and the normalized image has rank two
modulo three (rank one at a terminal rank-one level).

## 6. Lifting repairs tested on the enlarged lattice

The fixed Gauss image classes that were costly in the old lattice now
have affordable integral lifts. At n=10,t=2, exact kernel-torus rounding
gives full-norm bit bounds

    zero:    38702, 38702,
    central: 39607, 39606.

This is a genuine change of the allowed integral coefficient lattice.
It does not contradict the old fixed-coset dual obstruction.

The selected-multiple lemma remains valid and gives stronger bounds:

| Tape | Projected mu_2 upper bits | Kernel basis upper bits | Full ray bound | Gain |
| --- | ---: | --- | ---: | ---: |
| zero | 27590 | 38701,38702,38701,38701,38702 | 36856 | 3847 |
| central | 27119 | 39605,39605,39605,39606,39607 | 37531 | 3178 |

Its integer multiplier bounds are 2^9262 and 2^10408. These are proved
existence bounds from exact integer inequalities, not an enumerated
search of the multiplier ranges. The direct reduced pairs above are
smaller still.

Repaired saturation does not make the terminal recursion affordable.
For t=2,3,4 the second projected minimum, measured in starting t=2 units
with only the dyadic scale, has logarithms

    zero:    27589.013, 30035.684, 32808.086,
    central: 27118.406, 29568.562, 32231.000.

The last rank-one layer t=5 has logarithmic Q norm

    zero: 67819.080...,    central: 74425.582...,

both far above 40703 and 40709. Exact rational squared-norm comparisons,
not the displayed decimals, certify this failure. The terminal-seed route
therefore still fails on these inputs. No eventual asymptotic lower bound
for that terminal norm is claimed.

## 7. What is proved, what failed, and the missing cofinal input

PROVED at author standing: the enlarged original-source lattice, its
unchanged dyadic precision and complete norm bound, exact all-tape index
(J), its uniform cubic saving, the primitive prefix description, IMAGE3,
KERNEL and IMAGE-INDEX. All finite lift prices above have exact checks.

FALSE: termwise clearing is equivalent to whole-prefix integrality; the
n=1 witness disproves it. Also false at the tested n=10 inputs: repairing
the three-clearing alone makes the terminal-line recursion affordable.

OPEN: a uniform cofinal price for two independent evaluated lifts in S_t.
The selected-multiple sufficient condition, now in this cheaper lattice,
is still

    m + sum_j max(0,B_j-r0+ceil(log2(2h))) <= r0-1,
    r0+ceil(log2((5/4)sqrt(d+1))) <= E_t-omega_n,

where 2^m bounds two independent projected directions and 2^B_j bounds
an integral basis of the exact evaluation kernel of rank h. The letters
r0 and h here are radius exponent and kernel rank, not the earlier r.
An unbounded omega_n, uniformly over binary tapes, is not proved.

There is a precise obstruction to inferring this positive-part bound
from the newly computed index. For A a power of two, the lattice with rows

    (1,0,0,A^2), (0,1,0,0), (0,0,1,0), (0,0,0,A^4)

is already saturated at three. Projection to the first two coordinates
has unit basis. Every vector with nonzero first projected coordinate has
norm at least A^2. Its kernel lengths are 1 and A^4; the untruncated
product prediction A^(4/3) is false. Starting with 3^v times this lattice
gives an arbitrarily large saturation index without repairing that
failure. This refutes the proposed logical shortcut, not the actual
source-specific bound.

The next meaningful input is an ordinary bound on the expensive kernel
directions, or a direct lift of the P(1) unit class, in S_t using the
actual numerator units. IMAGE3 proves that this unit class exists, not
that it is short. The exact image saving and improved first tests make
this a live repair. A larger census or a product-of-minima assertion
would not supply the missing theorem. The complete-plateau and arbitrary
H1 suppliers remain separate open links.

The [projective repair](_projective_escape.md) applies the retained
full-content rational-lift bridge to this same source. It bypasses the kernel
upper-tail input for a larger usable family and leaves only the paid
actual-image unit-class minimum. It does not prove the stronger small
integral-coefficient-pair statement considered in this section.

## 8. Controls and reconstruction

Three-saturation changes no rational contact or evaluated rank. Actual
3x+1, 3x-1 and 5x+1 geometric cycle controls therefore still have evaluated
rank one and zero bank error, as in the [projected-lift controls](_projected_lifts.md). For every fully integral new
pair the integer norm bound still forbids a genuinely short nonzero
error at its actual cyclic bank. Preserve the original permutation-family
controls and Delta(s)=9(s-7)/4096. The grouped digit-carry rational control
has different clocks; positivity alone remains insufficient.

Run the owning `evidence/main.py`. It calls `util/prefix_saturation.py`,
`util/saturation_witness.py`, `util/saturated_layers.py` and
`util/saturated_phases.py`. Their reports are summaries, not inputs.
All finite comparisons are reconstructed with exact arithmetic. The
all-order assertions rely on the proofs here, not on a finite census.
