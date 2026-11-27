---
name: theory/g1_tower/L10755_stage_pade_cofactor_bound/_proof
desc: Finite-root logarithmic moments bound every stage cofactor; complete prefix forms give a conditional irrationality criterion.
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# theory/g1_tower/L10755_stage_pade_cofactor_bound/_proof

***

## 1. The scalar stage and its exact source

At modified-word stage k put

    p=4^k, h=p/2=2^r, r=2k-1, d=k+8,
    u=a^(d+1), v=2^(d+4), z=v/u, w=2z^2,
    F_h(w)=product_(j=0..r-1)(1-w^(2^j)),
    G_h(w)=(w^(2h)-w^h-1)F_h(w)+2(1+w^h),
    Sigma(z)=(2a+40)+(3a+52)z, Xi(z)=(4-a)z-16.

G_h has 3h coefficients, all +1 or -1. They are the Thue--Morse
signs negated with their first sign flipped, repeated twice, then the
unmodified signs. A block with gap bit b has normalized source
eta*z*(16*2^b+a-4)/16 and multiplier z*2^b. Consequently the sources
of gap pairs 01 and 10 are respectively

    eta*z/16 * [(a+12)+z(a+28)],
    eta*z/16 * [(a+28)+2z(a+12)].

Their half-sum is eta*z*Sigma/32 and their half-difference is
eta*z*Xi/32. Both pairs have multiplier w. Summing the 3h pairs,
whose signs have polynomial G_h, gives the exact normalized source
of the complete A,A,T stage:

    sigma_stage = eta*z/32 *
      [Sigma(z)(1-w^(3h))/(1-w)+Xi(z)G_h(w)].             (P1)

The multiplier of one gap pair is w. This derivation retains the two
swapped pairs; deleting them gives a different polynomial. Direct full
block composition verifies (P1) at k=2,3,4, both signs and a=5.

The scalar recursion is also exact:

    G_(2h)(w)=(1-w)G_h(w^2)+2w(1+w^(2h)).                (P2)

It does not imply that diagonal Padé approximants obey the same degree
bound: the inhomogeneous term raises the numerator degree. That is the
rank/normality issue below, not a failure of (P2).

## 2. A uniform logarithmic moment bound

Let N be a power of two and let Z be uniform among the N roots of a
nontrivial sixth root of unity xi. Then

    E(log|1-Z|)^2 <= 4.                                 (P3)

Here is a direct bound, including points close to one. Write
delta=dist(arg(Z)/(2*pi),Z), so |1-Z|>=4delta and <=2.
The grid offset is at least 1/6. Apart from the two closest grid points,
the two points of rank j have delta>=j/N. Therefore the mean squared
negative logarithm is at most

    2/N * log^+(3N/2)^2 + 2 integral_0^(1/4) log(1/(4x))^2 dx
    <= 12/exp(2)+1 < 3.

The positive part contributes at most (log 2)^2<1. This proves (P3).
The same calculation applies to any dyadic root set ending at -1.

For W uniform among the h roots of xi!=1, put
A_j=log|1-W^(2^j)|, 0<=j<r. Conditional averaging of the two square
roots gives E(A_i | W^(2^j))=2^(-(j-i))*A_j for i<j, because
(1-z)(1+z)=1-z^2. Hence

    E A_i A_j = 2^(-(j-i)) E A_j^2,
    E (sum_j A_j)^2 <= 12r,
    E log^+ |F_h(W)| <= sqrt(12r).                      (P4)

For W^h=1, F_h(W) vanishes except at the h/2 primitive h-th roots.
At those roots its last factor is 2 and the earlier factors are the
same dyadic calculation with terminal point -1. Thus the mean positive
logarithm over this whole root set is at most log 2+sqrt(12r).

No distributional heuristic or external transcendence theorem is used.
The finite grids, their conditional averages and their second moments
are the full argument.

## 3. Every relevant finite minor is at most exp(O(h sqrt(log h)))

Let C_h be the 6h by 6h circulant with first coefficient list G_h
followed by 3h zero coefficients. Its singular values are |G_h(zeta)|
for zeta^(6h)=1, by the unitary finite Fourier transform. On the unit
circle

    |G_h(zeta)| <= 3|F_h(zeta)|+4
                    <= 7 max(1,|F_h(zeta)|).

Split these roots into the six classes zeta^h=xi and use (P4). It gives

    sum_(zeta^(6h)=1) log^+|G_h(zeta)|
       <= 6h (log 14+sqrt(12r)).

The absolute value of ANY square minor is at most the product of the
largest corresponding singular values, and hence at most

    B_h = exp[6h (log 14+sqrt(12r))].                    (P5)

This follows by applying the operator norm to the corresponding
exterior power; row and column coordinate projections have norm one.
It works for singular circulants and for minors of every size.

Let g_j=[w^j]G_h, extended by zero, and take n=D or D+1, where
D=3h/2. The Padé equations are

    QG_h-R=0 mod w^(2n), deg Q<=n, deg R<n.              (P6)

Their n by n+1 coefficient matrix has entries g_(n+i-j). It is an
actual submatrix of C_h: the largest index is 2n-1<=3h+1<6h.
If its rank is s, take s independent rows and s+1 columns of rank s.
Their signed maximal minors give a nonzero integer null vector,
extended by zeros. The selected rows span every row, so it solves
all equations. Each coordinate is bounded by B_h. Setting R to the
low part of QG_h gives

    ||Q||_1+||R||_1 <= (n+1)^2 B_h.                    (P7)

Full coefficient-gcd reduction only decreases this bound. This is an
ALL-ORDER ordinary coefficient bound, including complete finite-minor
effects. It is not a claim that every specialization is primitive.
No estimate of the specialized gcd is needed for this upper bound.

## 4. The exact rank hypothesis and its conditional consequence

Define H_n(g)=det(g_(i+j))_(0<=i,j<n), with the same zero extension.
The following is the remaining fixed-word hypothesis:

    (N) H_D(g) H_(D+1)(g) != 0 for cofinally many k.      OPEN

Under (N), normalized Padé pairs (Q_D,R_D) and (Q_(D+1),R_(D+1))
can be obtained by the cofactor construction, with nonzero constant
denominators. Their cross-product is

    Q_D R_(D+1)-Q_(D+1) R_D = kappa w^(2D), kappa!=0.    (P8)

The contact and degree show it is a scalar monomial. If it were zero,
the common reduced rational function would have contact at least 2D+2;
multiplying its denominator and numerator by w would give a nonzero
homogeneous solution to the invertible order-D+1 Padé system. This is
impossible. Thus (P8) is nonzero at every nonzero rational w, with no
generic-specialization inference.

Keep the COMPLETE prefix before stage k:

    2^s Y_s=a^m Y+A_s,
    m=((3k+23)p-23)/3, s=m+7p/2-3.                       (P9)

For either pair (Q,R) form

    L(Y)=(a^m Y+A_s)Q(w)(1-w)
        +eta*2^s*z/32*[Sigma(z)Q(w)+Xi(z)(1-w)R(w)].     (P10)

For the pair of degree n, multiply (P10) by 32u^(2n+2) to get an
integer affine polynomial. At the compatible bank theta its valuation
is at least

    E0=s+3h(2d+9)+d+4.                                 (P11)

Indeed QG_h-R is divisible by w^(3h); the geometric-series replacement
in (P1) also first changes at w^(3h). The next stage begins at shortcut
time s+3h(2d+9), has depth d+1, and its full source therefore has still
higher valuation after the displayed clearing. No omitted past or
future contribution can reduce the stated floor.

The two integer polynomials are independent. Their cross-product
before clearing is a nonzero scalar times

    z Xi(z)(1-w)^2 kappa w^(3h).

At a=3 or 5 and d>=9, z>0, w<1 and Xi(z)!=0. Thus at least one form
is nonzero at ANY fixed rational bank. No discarded admissible root
or second integral bank is needed.

The full real source on these words is bounded, |A_s|<a^m and
2^s<a^m. Evaluation of the integer polynomials in z at v/u, with
v<u, and (P7) give, for example, the common bound

    ||32u^(2n+2)L||_1
       <=512 a^(m+(d+1)(2D+4)) (D+2)^2 B_h              (P12)

for the two controls a=3,5. Here the uniform source bound and every
prefix factor are paid. Dyadic primitive division subtracts the same
amount from precision and logarithmic norm; odd division improves the
margin. Consequently, with a=3,

    E0-log2||32u^(2n+2)L||_1
       >= [4-(5/2)log2 3] k p - O(p sqrt(k)).            (P13)

The leading coefficient is positive, since 3^5<2^8. For any fixed
rational theta=c/e with e odd, choose the nonzero member of the pair;
e times its value is a nonzero integer of valuation at least E0 and
size at most (|c|+e) times the coefficient norm. Equation (P13)
contradicts this on a cofinal sequence. Therefore (N) implies
irrationality of W_*, not merely exclusion of positive banks.

At five the leading coefficient is 4-(5/2)log2 5<0. Sign reversal
does not affect the norm, rank or content statements. This conditional
fixed-word result is NOT the all-H1 supplier and does not resolve L527.

## 5. Normality repair: an explicit three-block matrix

The following reduces the next test without presuming its answer.
Put t=h/2=4^(k-1), f_j=(-1)^popcount(j), 0<=j<t. Let U be upper
triangular Toeplitz with U_ij=f_(j-i), V=U^transpose, S the lower
shift, R=e_0 e_(t-1)^transpose, P=S+R and C=U-SV.
The sequence f is palindromic because log2(t) is even.

Let H denote the matrix defining H_D, and let J reverse columns within
each t-block. Apply the fixed block row and column change
(T tensor I_t) HJ (T^transpose tensor I_t), with scalar matrix

    T=((1,0,0),(1,1,0),(-1,0,1)).

The resulting 3t by 3t matrix is exactly

    [ -C+2R       2P             0          ]
    [  2P         4P             2S(V-I)    ]           (P14)
    [  0          2S(V-I)         2C-2R      ].

To derive it, the unedited six t-block signs are (-,+,-,+,+,-).
The two edits at scalar indices 0 and 2t contribute corner R and
shift S blocks. Substituting these into T gives (P14). The exact
entrywise identity was checked at t=1,4,16. At t=1 the determinant
is zero, matching the failed order-three Padé test. At t=4,16 it is
nonzero. These checks do not prove (N).

Since P is a permutation, its middle block is invertible. Its Schur
complement is the following 2t by 2t block matrix:

    [ -U+S(V-I)+R        -S(V-I)          ]
    [ -S(V-I)            2U-SV^2-S-2R    ].             (P15)

Use P^(-1)S=I-e_(t-1)e_(t-1)^transpose and (V-I)e_(t-1)=0.
This is the next concrete rank object. Neither invertibility of
(P15) nor the corresponding order-D+1 matrix is proved here.

## 6. Why the coefficient bound does not automatically cover H1

For q=2^r let alpha generate F_q^*, N=q-1, and set
eps_j=(-1)^Tr(alpha^j), 0<=j<N. Its cyclic correlations are N at
zero shift and -1 otherwise: for a nonzero shift, multiplication by
1+alpha^s permutes F_q^*, whose nontrivial additive character sums
to -1. Also sum eps_j=-1.

Its N by N circulant therefore satisfies

    CC^transpose=(N+1)I-J.

The singular values are 1 once and sqrt(N+1) with multiplicity N-1.
In particular

    sum log^+ singular_value = (N-1)/2 log(N+1),
    |det C|=(N+1)^((N-1)/2).                             (P16)

Padding to 6N retains the N-th roots among the Fourier sample points,
so it cannot reduce this lower bound on the logarithmic spectral sum.
Thus O(N sqrt(log N)) is FALSE for arbitrary binary source symbols.

These binary signs occur in legal balanced gap pairs 01/10. Use at
stage k a block of length N=4^k-1 with d=k+8, translating +1 to 01
and -1 to 10. Depth increases by one between stages, all gaps are 2
or 3, and the block-class proof of H1 and bounded source in L10753
applies. No positive integer realizer is asserted. Exact field,
correlation and determinant checks were run at r=2,4,6.

This refutes an attempted ALL-FORMAL-H1 transfer of this particular
small-spectral-sum bound. It does not refute primitive Padé bounds:
complete arithmetic content may reduce large raw minors, and actual
one-bank constraints are additional information. It does not refute
any L527 supplier or L1467. The uniform selection/content problem
remains distinct from the fixed-word rank question (N).

## Verification and remaining input

Author-recorded, tier 0. The all-order estimates follow from the displayed
finite-root moment calculation, circulant minor bound and original-bank
inequalities. The [portable evidence](evidence/main.py) checks the exact
stage composition, Padé contact, adjacent cross monomial, full coefficient
gcd, original-bank precision, block and Schur identities, binary spectral
control and the actual cyclic roots. It does not prove the open cofinal
normality hypothesis (N).

The normality hypothesis passes at k=2,3,4; the base order at k=1 is
singular. Neither this finite set nor the conditional implication proves
irrationality of the modified word. The all-H1 supplier remains a separate
obligation, and the spectral control excludes only the direct raw-minor
extension described above.
