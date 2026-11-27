---
name: theory/g1_tower/L3969_bounded_defect_coefficient_lift/_proof
desc: "Uniform real inverse bounds, complete primitive pricing, exact local images and the remaining source arithmetic."
tags: []
sources: []
created: 2026-10-28T16:27:49Z
updated: 2026-10-28T16:27:49Z
---

# theory/g1_tower/L3969_bounded_defect_coefficient_lift/_proof

***

This proof is author-recorded, tier 0, with exact finite evidence. It is a
coefficient-lift theorem, not a nonzero-certificate supplier or a proof of
L527. No independent verification or keystone classification is claimed.

## Statement and source

Fix an integer B>=0 and any sequence 0<=epsilon_i<=B of integers. Use the
complete ordinary blocks

    1^(7+5i+epsilon_i) 0(11010)^(5+i).

Write r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
c0=-51/5, c1=(56/5)(32/27)^5, E_i=sum_(j<=i) epsilon_j, and

    f_i=r^E_i q^binom(i,2) (c0 z0^i+c1 z1^i).

All f_i are positive real rationals, have odd denominators and satisfy

    v_i=nu2(f_i)=5i^2+33i+E_i.

Both the real sum and the 2-adic sum converge. They are sums in different
fields and are never identified. Ordinary affine composition gives the
bank source s=-1-(2/3)^7 Phi_2, where Phi_2=sum f_i in Q_2. This formula
includes epsilon_0: its extra r-power is in f_0 and all subsequent terms.
For the complete fixed prefix s=(27 xi+19)/16, the original formal source
is

    xi=-(35+16r^7 Phi_2)/27.

The real counterpart -(35+16r^7 Phi_R)/27 is negative; this is not an
assertion about the 2-adic source xi.

Choose a fixed block length L as follows: L=1 if B<=1, and L=B if B>=2.
Other L are allowed whenever the curvature and valuation conditions below
hold. Group complete terms, without deleting any deposit:

    mu_i=sum_(h=0)^(L-1) f_(Li+h),
    a_i=nu2(mu_i)=5L^2 i^2+33Li+E_(Li).

For n>=2 put m=4n, k=3n, D=2n. On columns 0<=j<=D set

    C_(i,j)=mu_(m+i-j), 1<=i<=n,
    head_j=sum_(l=0)^(m-j) mu_l,
    E_j=(27,35+16r^7 head_j),
    W_j=62+16r^7 head_j.

Keep only columns n-1,...,2n. There is a rational basis b^-,b^0 of this
two-dimensional contact kernel with free coordinates (1,0),(0,1) at
columns n-1,n. Both basis vectors lie in Z_(2)^(2n+1). Let v^-,v^0 be
their original images, and put

    beta_n=v^-_2/v^-_1,
    tau_n=det(v^-,v^0)/v^-_1,
    H_n=11+(n+1)a_(k+1)-n a_k.

Then v^-_1,v^0_1 lie between 24 and 30, both second coordinates are
positive, and beta_n>0. For every rational pair z=(U,V), its unique lift
b in this section has the full original coefficient price

    2 [|U|+|V-beta_n U|/|tau_n|]
      <= sum_j W_j |b_j|
      <= 250 [|U|+|V-beta_n U|/|tau_n|].                 (1)

The complete kernel and this section have the same two-local image:

    {(U,V) in Z_(2)^2 : U xi+V = 0 mod 2^H_n}.         (2)

Their real quotient norms need not be equal. The complete quotient is at
most the section price in (1), which is the direction needed for a supplier.
No universal lower comparison with the complete quotient is asserted.

Writing T_N(k)=det(mu_(k+i-j))_(0<=i,j<N), one has the exact identity

    |det(v^-,v^0)|=432 r^7 T_(n+1)(k+1)/T_n(k),        (3)

and uniform bounds

    40^(-N) mu_k^N <= T_N(k) <= 3^N mu_k^N.            (4)

Consequently, with constants allowed to depend on B and the fixed L,

    H_n=75 L^2 n^2+O_(B,L)(n),
    log2 |tau_n|=(75-60log2 3)L^2 n^2+O_(B,L)(n),
    (H_n+log2 |tau_n|)/2
       =(75-30log2 3)L^2 n^2+O_(B,L)(n).              (5)

The last leading constant is positive, in fact greater than 27, by
3^5<2^8. These are unconditional geometric and coefficient estimates for
every bounded defect sequence in this grammar. They do not say that a
short integer image has a nonzero value at xi.

## Complete source derivation

Enumerate every odd run, including the shallow runs, by j. If its depth is
D_j and it is followed by one even step, the state x_j+1=2^(D_j)m_j
satisfies

    2^(1+D_(j+1)) m_(j+1)=3^(D_j)m_j+1.

Successive substitution gives the two-adic source sum. Equivalently each
complete parity prefix fixes one residue modulo its elapsed power of two;
these compatible cylinders define a unique two-adic source.

Let R=32/27 and let A_i be the deep-anchor moment, normalized by
A_0=r^(epsilon_0). The two shallow moments in cell h after this anchor
are (8/9)R^h A_i and R^(h+1)A_i. Consequently the complete macroblock is

    A_i [1+(8/9+R) sum_(h=0)^(4+i) R^h]
      = A_i [(56/5) R^(5+i)-51/5].

The next anchor satisfies

    A_(i+1)/A_i = 2 r^(7+5(i+1)+epsilon_(i+1)) R^(5+i)
                = r^(epsilon_(i+1)) z0 q^i.

Thus A_i=r^E_i z0^i q^binom(i,2), proving the displayed f_i and source
formulas with every shallow deposit included. Their positive real weights
are sums of the original positive deposits, so grouping does not discount
any absolute coefficient cost.

An independent exact reconstruction uses whole ordinary affine maps. For
odd multiplier a, the numerator of 11010 is a^2+2a+8 and its multiplier
is a^3, over denominator 32. A deep run of length d followed by the even
step and N shallow cells has numerator

    a^(3N) (a^d-2^d)/(a-2)
      +2^(d+1) (a^2+2a+8) (32^N-a^(3N))/(32-a^3),

multiplier a^(d+3N), and time d+1+5N. With offset eta, multiply the
numerator by eta. The evidence composes these integers modulo a sufficient
power of two before comparing with the grouped source formula.

## 1. Strong curvature, including complete blocking

Put b=27/32 and h_i=c1-|c0|b^i. Then

    f_i=r^E_i q^binom(i,2) z1^i h_i.

The h_i are positive, increasing and strictly log-concave: direct expansion
gives h_(i-1) h_(i+1)-h_i^2<0. For binary defects this yields

    f_(i-1) f_(i+1)/f_i^2 <= q/r = alpha = 512/2187 < 1/4.  (6)

For arbitrary bounded defects and a block length L, the corresponding
sampled ratio is at most q^(L^2) r^(-BL). Also c1>2|c0|, so

    f_(i+1)/f_i <= 2z1 q^i,  2z1<1/10.

Hence mu_i=f_(Li) A_i with 1<=A_i<=1/(1-2z1). Therefore

    mu_(i-1) mu_(i+1)/mu_i^2
        <= q^(L^2) r^(-BL)/(1-2z1)^2.                 (7)

For B>=2 and L=B, the right side is at most
(100/81) alpha^(B^2)<=alpha. For B<=1,L=1 use (6) directly, without
the unnecessary block factor. Moreover mu_1/mu_0<1: the preceding
geometric bound gives at most (2z1)^L/(1-2z1)<1.

The valuations of the f_i strictly increase, so a complete block has the
valuation of its first term. The second difference of a_i is at least
10L^2-BL, positive for the stated L. Thus the block valuation sequence is
strictly increasing and strictly convex.

This also explains the explicit repair test. At defect amplitude 10 the
unblocked ratio at i=14 is approximately 8.989883, so log-concavity fails.
Complete grouping with L=3 has the uniform bound

    q^9 r^(-30)/(1-2z1)^2 < 0.012598 < alpha,

and valuation second difference at least 60. It repairs the real-matrix
hypothesis without a periodic closure or an omitted boundary deposit.

## 2. An elementary uniform inverse bound

This part holds for any positive sequence mu with mu_(i-1) mu_(i+1)
<=alpha mu_i^2, not just the displayed source. The case k=0,N=1
of (4) is immediate. Otherwise k>=N-1 implies k>=1. Fix this central
index k and put ell=mu_k/(2mu_(k-1)). Define

    A_s=mu_(k+s)/(mu_k ell^s),

and set A_s=0 if k+s<0. Then A_0=1 and, for h>=1,

    0<=A_(-h)<=2^(-h) alpha^(h(h-1)/2),
    0<=A_h<=2^h alpha^(h(h+1)/2).                     (8)

These follow by multiplying the successive ratio bounds. Let

    S1=1/2+2alpha,
    S2=alpha/4+4alpha^3,
    T=(alpha^3/8)/(1-alpha^3/2)
         +(8alpha^6)/(1-2alpha^4).

The absolutely convergent symbol p(theta)=sum_s A_s exp(is theta) has

    Re p(theta) > 1/40,  sum_s A_s < 3.               (9)

Here are elementary rational checks proving (9). The absolute contribution
from |s|>=3 is at most T. If cos(2theta)>=0, the second terms are
nonnegative, so Re p>=1-S1-T>1/40. If cos(2theta)<0, then
|cos theta|<1/sqrt(2)<3/4, so Re p>=1-3S1/4-S2-T>1/40. Finally
1+S1+S2+T<3. The three numerical inequalities are exact rational
inequalities at alpha=512/2187, checked by evidence/main.py.

For a finite vector z, integrate Re p(theta) times
|sum_j z_j exp(ij theta)|^2. Orthogonality of the exponentials gives

    Re <z,(A_(i-j))z> >= ||z||_2^2/40.

The upper operator norm is at most sum_s A_s<3, by the triangle inequality
for the shift matrices. Cauchy-Schwarz now gives the inverse operator bound
||(A_(i-j))^(-1)||_2<=40. Along the straight homotopy from the identity
to this real matrix, the real part stays positive, so its determinant
never vanishes and remains positive. Applying the upper norm bounds to
the matrix and its inverse gives determinant between 40^(-N) and 3^N.

The original Toeplitz matrix is

    (mu_(k+i-j))=mu_k diag(ell^i) (A_(i-j)) diag(ell^(-j)).

The diagonal determinants cancel. This proves (4), without an external
total-positivity theorem or a floating eigenvalue calculation.

## 3. Explicit original coefficient lift

Number the pivot columns n+1,...,2n by j=1,...,n. Contact rows have
indices i=1,...,n, so their matrix is P_(i,j)=mu_(k+i-j), k=3n.
The two free columns n-1,n correspond to j=-1,0 in these coordinates.

After the diagonal normalization above, the free column at j=0 has
right side (A_i), and that at j=-1 has right side ell(A_(i+1)). The
positive-index part of (8) has Euclidean norm less than one. The inverse
bound therefore shows that the sums of absolute pivot coefficients in
b^0 and b^- are respectively at most

    40 ell/sqrt(1-ell^2) <=80 ell,
    40 ell^2/sqrt(1-ell^2) <=80 ell^2.

Since mu_1/mu_0<1, ell<=alpha^(k-1)/2. For n>=2, k>=6 and the
latter is less than 1/1000. Both sums are consequently less than 0.08.

The full real sum is bounded by

    Phi_R <= c1/(1-z1)<29,

because c1<27, z1<1/20 and the negative component may be dropped for an
upper bound. Thus 62<=W_j<100. Each basis lift has cost less than 110,
each first original coordinate is between 24 and 30, and each second
coordinate is at least 35-100(0.08)>0.

Write an arbitrary lift in the section as b=t_- b^-+t_0 b^0. Its free
coordinates are exactly t_-,t_0, so its cost is at least
62(|t_-|+|t_0|) and at most 110(|t_-|+|t_0|). The image obeys

    t_0=(V-beta_n U)/tau_n,
    t_-=(U-v^0_1 t_0)/v^-_1.

The bounds 24<=v^-_1,v^0_1<=30 give precisely (1): the model norm is
at most 31(|t_-|+|t_0|), while the cost is at most
5|U|+248|t_0|. No coefficient denominator is omitted by these estimates.

## 4. Exact determinant and two-local image

For a strictly convex valuation sequence a_i, every square Toeplitz minor
with increasing rows and columns has one uniquely least-valued term: match
the increasing rows and columns in their given order. Swapping an inverted
pair strictly lowers the valuation sum. Thus the valuation of the
determinant is the sum on that diagonal. In particular

    nu2 T_n(k)=n a_k.

Replacing pivot column j by the free column at relative index l=-1 or 0
gives a Cramer coefficient of valuation

    a_(k+1-l)-a_k+(j-1)(a_(k+1)-a_k)>0.

Both basis vectors are therefore two-local integral and both sums of
coefficients are odd units. Their first original coordinates are odd units.

To obtain (3), augment the contact matrix with the constant and head rows,
on the consecutive columns n-1,...,2n. Subtract each preceding column from
its successor, performing these operations from right to left. The constant
row then has a single nonzero coordinate. In the remaining columns
j=n,...,2n the head row is -mu_(m+1-j); the contact row with original
index m+i is mu_(m+i-j)-mu_(m+i+1-j). Add the new head row to the first
contact row, then each resulting row to its successor. The rows become
-mu_(m+i+1-j), i=0,...,n. With j=n+u their center is k+1, so their
determinant is T_(n+1)(k+1), up to sign. The bank factor is r^7,
and the original-prefix image map has determinant 27*16=432. Dividing by
the pivot determinant gives (3), up to the irrelevant orientation sign.
Its dyadic valuation is H_n as stated.

Here is a separate source-value check, so an image index is not mistaken
for evaluation precision. The full contact kernel has one free vector for
each original column j=0,...,n, using the same last n pivot columns. For
the vector with free coefficient one at j, the first uncancelled aggregate
tail row has, by the same unique-minimum determinant calculation, valuation

    a_(m+1-j)+n(a_(k+1)-a_k).

Later residual rows strictly increase in valuation: only the last diagonal
index increases in their determinant. Their infinite sum has the first
residual's exact valuation. The bank multiplier r^7 and original prefix
contribute 7+4=11. The minimum is attained at j=n and is H_n; every
earlier j has strictly higher value valuation. Thus all full-kernel images
have source value divisible by 2^H_n, one has exact valuation H_n, and the
two retained basis images have determinant valuation H_n and unit first
coordinates. Elementary two-by-two elimination over Z_(2) now proves (2).

For an integer image z and its rational lift b, clear all coefficients by
T. Its image is Tz, whose full gcd is T*gcd(z). Clearing any intermediate
rational image coordinates gives the same ratio. One may also clear every
original row by a common row denominator; that factor occurs in both the
image gcd and the weighted price and cancels. After full primitive
division the exact price is the corresponding rational weighted cost,
divided by gcd(z). The value valuation loses only nu2(gcd(z)); an odd
divisor improves gain. An even divisor does not give free precision. This
is the same full-content calculation as L3966, now with a uniform estimate
for the rational section. A rational basis vector itself need not have an
affordable primitive integer image.

## 5. Asymptotics and the remaining nonzero condition

Equation (4) gives

    log2 |tau_n|=(n+1)log2 mu_(k+1)-n log2 mu_k+O(n).

The prefactor in (3) and v^-_1 contribute only bounded terms. Write

    mu_i=r^E_(Li) q^binom(Li,2) z1^(Li) h_(Li) A_i.

Both log h_(Li) and log A_i are bounded, and their contribution to the
displayed first difference is O(n). Also
(n+1)E_(L(k+1))-n E_(Lk)=O_(B,L)(n). Since

    (n+1)binom(L(k+1),2)-n binom(Lk,2)
        =(15/2)L^2 n^2+O_L(n),   k=3n,

the real estimate in (5) follows from log2 q=10-8log2 3. The same
calculation with a_i=5L^2 i^2+33Li+E_(Li) gives the exact-precision
asymptotic. All constants are uniform over the defect sequence for fixed B,L.

There is now a precise arithmetic reduction. Let Q_n=2^H_n and let
rho_n be the residue of xi modulo Q_n. In the lattice

    Lambda_n={(U,V) in Z^2: U rho_n+V=0 mod Q_n},

a nonzero vector exists with

    |U|+|V-beta_n U|/|tau_n|
         <= 6 sqrt(Q_n/|tau_n|)                      (10)

for all sufficiently large n. An elementary proof uses pigeonholes:
take 0<=U<=floor(A), |V-beta_n U|<=|tau_n| A, with
A=2sqrt(Q_n/|tau_n|). There are more than Q_n integer points once
Q_n|tau_n| is large. Two have the same value of U rho_n+V modulo Q_n.
Their nonzero difference satisfies (10). Apply (1) to get a full price
at most 1500sqrt(Q_n/|tau_n|).

This vector may have zero value at xi. If its value is nonzero, primitive
division preserves or improves the gain lower bound

    (H_n+log2 |tau_n|)/2-log2(1500),                  (11)

which tends to infinity quadratically. Formula (10) alone does not certify
nonvanishing, a negative root, or a useful second independent vector.

In fact the existence of cofinal nonzero certificates in this family is
equivalent to irrationality of xi. If xi is irrational, every nonzero
integer pair has nonzero value, so (10)-(11) suffice. Conversely, if
xi=u/v is rational in lowest terms with v odd, a nonzero affine form obeys

    2^nu2(U xi+V) <= |uU+vV|
                      <= max(|u|,|v|)(|U|+|V|)
                      <= max(|u|,|v|) (full price).

Thus its nonzero gain is bounded. This does not prove that the displayed
xi is irrational. Independence of the associated functions is not an
irrationality theorem at these particular rational evaluation points.
Nor does L527 imply irrationality of every formal H1 source: it excludes
positive integers. No strictly-weaker claim is made for this reduction.

## 6. Role in the whole sketch

The complete kernel's real coefficient price is now bounded uniformly on
every bounded depth perturbation of the specified mixed-gap grammar, after
fixed complete blocking if needed. Matching a particular cyclotomic content
is not required for this lift. Rational clearing and full primitive image
content are still exact; they do not make every direction useful.

The calibration is open at exclusion of rational source values, or at a
weaker root-aware nonzero supplier sufficient to exclude positive integer
sources. The complete-word score argument below applies to every bounded epsilon
sequence. No positive integer realization follows from that formal fact.
Selection and coefficient control for arbitrary H1 gaps remain open.

The local evidence entry point retains ordinary-word source
reconstruction, rational lifts, coefficient gcd, image gcd, primitive value,
root and full price. Their positive finite values are first tests of the
derived estimates; they do not replace the missing irrationality argument.

## Complete-word formal tending H1

Let c_i be the start of the i-th deep run, e_i its exit, and define the
score at time t by B_t=3d_t-2t, with d_t the remaining consecutive odd
depth. A formal pd time is a time attaining its suffix maximum score.
The complete gap has length G_i=5i+26, and

    Q_i=3d_(i+1)-2G_i=5i-16+3epsilon_(i+1),
    B_(c_i)-B_(c_(i+1))
      =20i+51+5epsilon_i-3epsilon_(i+1).

For bounded defects the latter is eventually positive and grows linearly.
The largest shallow score relative to the exit e_i is four: the first
depth-two point contributes 6-2=4 and each later shallow cell loses ten.
Eventually Q_i>4. Thus every gap lies below its next deep anchor, the
deep-anchor scores strictly decrease to minus infinity, and the largest
future score after e_i is attained at c_(i+1).

A point with remaining depth d in the i-th deep run has score 5d above
the exit. It is pd precisely when 5d>=Q_i. Eventually this gives the
least pd depth ceil(Q_i/5), which tends to infinity, and no late shallow
point is pd. The infinite formal word therefore has tending H1, including
all shallow letters. This is a statement about a single compatible parity
word and its two-adic source, not an integer realization theorem.

## 7. Controls of the new estimate

The seed-seven zero Delta(s)=9(s-7)/4096 remains an exact zero. No rank,
area or inverse-matrix estimate turns its infinite valuation into a useful
nonzero certificate. Its complete-prefix control is retained in L1451 and
is replayed by the local evidence entry point.

The abstract real inverse lemma can also hold on a genuine positive
3x-1 cycle. At seed 5 the depth/gap word is (d,g)=(2,1) repeatedly,
the inverse moment ratio is R=8/9, and the source is

    5=1+(4/9) sum_(i>=0) R^i.

Group the actual moments between indices 8j^2 and 8(j+1)^2. Their
curvature ratio is at most R^16<alpha. Use the correctly signed original
image (B,-B-(4/9)A) and weight 2+(4/9)head. The full primitive first
minimum at n=2 and n=4 is exactly (-1,5), an actual zero at the same
integer 5. The other tested direction has paid gains approximately
-102.81 and -366.54. All coefficient clearing and full image gcds are
checked. The real estimate is valid; a nonzero supplier is absent, and
the actual bounded-depth orbit also fails H1. This is not a finite realizer
chosen independently at each order.

At the 5x+1 cycle through 1, the state is 3s+1, depth 2 and gap 3.
The inverse moment ratio is 32/25>1, so the positive real series diverges.
Its 2-adic sum is 7/(1-32/25)=-25 and gives the actual source 1. The
real-convergence hypothesis of this geometry therefore fails; its bounded
depths also fail H1. The prefix and sign constants of the positive
three-map theorem are not silently reused for either control.

The additional artificial-residue test at rho=7 keeps the three-map
coefficient metric but replaces its actual source residue. It shows only
that an all-residue balance assertion is false: one selected form is
(1,-7) up to sign and has zero value. It does not assert that the bounded
defect word is realized by 7, and it is separate from the actual seed-seven
and actual signed-cycle tests.
