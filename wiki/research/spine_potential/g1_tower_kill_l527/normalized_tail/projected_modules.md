---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/projected_modules
desc: |
  Odd saturation of exact value cosets, the exchange-minor Krylov module, and an all-order positive cyclic-pencil obstruction to a module-only height bound.
tags: []
sources: []
created: 2026-10-26T19:29:13Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/projected_modules

***

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/projected_cosets|joint projected-minor value cosets]]
admit an exact arithmetic simplification: odd saturation preserves their
complete primitive certificates. The resulting local module still does
not determine a useful ordinary height. The positive cyclic pencils
below have the proposed module properties at every order, but their
primitive margins at the same integer bank are never positive. These
are author-recorded arguments. They refute the stated general module
implication, not the supplier restricted to actual H1 reset orbits.

## What odd saturation removes exactly

Let Gamma be a full-rank integer coefficient lattice in degree at most
h. Suppose its values at rho in Z_2 have least finite valuation E, and
write C={F in Gamma: v2(F(rho))=E}. Define

    Gamma^odd={Q in Z[X]: tQ in Gamma for some positive odd t}.

The same least value E and character chi(Q)=Q(rho)/2^E mod 2 extend
to Gamma^odd. Their nonzero value cosets have exactly the same fully
primitive polynomials, up to sign. Indeed an odd lift tQ has the same
dyadic valuation, and its complete coefficient gcd is t times that of
Q. This is the elementary saturation argument used for the different
full-term family in
[[theory/g1_tower/L3339_primitive_affine_value_class/_index|L3339]].
It requires no bound on t. It does not preserve the unprimitive norm.

More explicitly, if P is primitive and v=v2(P(rho)) is finite, then

    P is a primitive direction of C
      iff v<=E and 2^(E-v) P belongs to Gamma^odd.       (1)

For necessity, write an element of C as 2^(E-v)tP with t odd.
For sufficiency, take an odd lift of the displayed polynomial. Thus
all odd-prime indices disappear from this exact primitive-class
question. This says nothing comparable about one prescribed minor.

There is a finite exact construction. If H is an integer row basis of
Gamma and sigma=v2(abs(det H)), then

    Gamma^odd=Gamma+2^sigma Z^(h+1).                    (2)

To prove (2), use the finite group Z^(h+1)/Gamma. Its 2-primary
subgroup has order 2^sigma and is killed by 2^sigma; multiplication
by 2^sigma is invertible on its odd-order subgroup. The inverse image
of the latter is exactly the odd saturation. Alternatively a vector
Q belongs to Gamma^odd iff every coordinate of Q H^(-1) has odd
denominator. These coordinates provide an explicit odd lift.

The finite projected-minor tests, with the same original bank and
complete prefix, give the following bounds after (2). Here sigma is
the index valuation of Gamma, before the value kernel's extra factor
two; H is the bit length of the returned primitive norm.

| tape | n | h | E | sigma | V-H | basis covering margin lower bound |
| --- | --- | --- | --- | --- | --- | --- |
| Thue | 6 | 2 | 126 | 169 | 70 | 68 |
| Thue | 9 | 3 | 369 | 670 | 200 | 199 |
| Thue | 12 | 4 | 805 | 1743 | 455 | 454 |
| Thue | 18 | 6 | 2388 | 7162 | 1363 | 1361 |
| Thue | 24 | 8 | 5370 | 20532 | 3087 | 3084 |
| Random(1) | 6 | 2 | 128 | 180 | 68 | 66 |
| Random(1) | 9 | 3 | 373 | 665 | 203 | 203 |
| Random(1) | 12 | 4 | 787 | 1739 | 438 | 436 |
| Random(1) | 18 | 6 | 2421 | 7296 | 1378 | 1375 |
| Random(1) | 24 | 8 | 5389 | 20674 | 3090 | 3088 |

All use the one-column-exchange family defined on the linked page.
The positive-coefficient construction also gives positive finite
margins throughout. These are useful finite certificates, not a
cofinal bound. Equation (1) verifies their membership in the primitive
class of the original, unsaturated generators.

## The exact exchange coefficient module

For a square base block A(X)=XS+C with S invertible, put

    S^(-1)A=XI-T,  S^(-1)B=XU+V,  W=TU+V,
    f(X)=det(XI-T).

The base minor and one-column exchanges, divided by det S, are f
and the entries of

    f(X)U+adj(XI-T)W.                                  (3)

Let f=X^h+c_(h-1)X^(h-1)+...+c_0. Comparing coefficients in
(XI-T)adj(XI-T)=fI gives

    adj(XI-T)W=sum_(k=0..h-1) X^(h-1-k) R_k W,
    R_k=T^k+c_(h-1)T^(k-1)+...+c_(h-k)I.              (4)

The change from W,TW,...,T^(h-1)W to the matrices R_k W is
triangular with diagonal one. Consequently the rational coefficient
rank of all the minors in (3) is

    1+rank_Q(vec(W),vec(TW),...,vec(T^(h-1)W)).         (5)

The extra dimension comes from the monic degree-h polynomial f;
subtracting its multiples leaves polynomials of degree at most h-1.
Equivalently, the second summand is the degree of the least monic
polynomial mu with mu(T)W=0. Such a polynomial exists by the
characteristic identity; its lower powers are independent and all
later powers reduce by mu. This is a coefficient-rank criterion,
not merely controllability of the columns W,TW,... .

Over any coefficient ring in which these entries lie, the triangular
change in (4) is unimodular. Full primitive normalization of each
original minor introduces a separate rational scalar, however. These
scalars must be retained when using (3) for an integer lattice or a
prime valuation; rational rank does not identify that lattice.

One proposed repair was closure of the quotient lattice under
multiplication by X modulo a chosen primitive base minor f_0. Let L
be the rational remainder lattice of the actual primitive generators
in Q[X]/f_0, let H_L be any row basis, and let C_f be the coefficient
matrix of multiplication by X. Then

    D=min{d>=1: d H_L C_f H_L^(-1) is integral}         (6)

is exactly the least common multiple of its entry denominators.
It is independent of the integral basis of L. On Thue at n=6,9,12,
its bit lengths are 115,321,677; v3(D)=33,69,120 and v2(D)=0.
The parts coprime to 6 have bit lengths 63,211,487. Thus unscaled
integer closure is false already at n=6. The odd denominators are
units after localization at 2, which repairs local closure in these
tests. This does not give a small ordinary integer multiplication
operator or an all-order bound on (6).

## Jet defects must remain in the module

For generators P_j of Gamma put

    w_k=min_j v2(D_k P_j(rho)),   0<=k<=h,
    J(w)={Q in Z[X]_(degree<=h): v2(D_k Q(rho))>=w_k for all k},

where D_k is the kth Hasse derivative and all w_k are finite.
Translation to Taylor coefficients has determinant one over Z_2.
It follows that

    Gamma^odd subset J(w),
    [J(w):Gamma^odd]=2^delta,
    delta=sigma-sum_k w_k >=0.                         (7)

For example use any integer residue of rho modulo 2^max(w_k) to
write an integer triangular basis of J(w) with determinant 2^sum(w_k).
Equality with the diagonal jet module holds exactly when delta=0.
In general 2^delta J(w) is contained in Gamma^odd, but this
inclusion changes the exact value character and cannot silently
replace the value-E class.

For Thue at n=12 the one-exchange minima are
(805,520,293,119,0), whose sum is 1737, whereas sigma=1743.
Thus delta=6 refutes the proposed exact diagonal description there.
For Random(1) at n=9 they are (373,206,83,0), with delta=3.
The other displayed sparse cases have defects 0 for Thue and
0,2,2,2 at n=6,12,18,24 for Random(1). No uniform bound on delta
is claimed. Even delta=0 is insufficient for useful height, as follows.

## The jet profile and the embedded lattice

For every rho in Z_2 and every nonnegative profile w, the Taylor
shift is an automorphism of Z_2^(h+1). Therefore J(w) has index
2^sum(w_k), independently of rho. If rho=M is a positive integer,
an explicit integer basis is

    2^w_k (X-M)^k,  0<=k<=h.                         (7a)

Taylor expansion at the integer M is an integral unimodular change
of coordinates. Each basis vector has just one nonzero Taylor
coefficient, which proves (7a) and attains every jet bound. This
module has full coefficient rank and delta=0 for every profile,
without any monotonicity assumption. Nevertheless, each member F of
its exact value-w_0 class satisfies

    ||F||_1 >= 2^w_0/M^h.                             (7b)

Indeed F(M) is a nonzero odd multiple of 2^w_0 and
|F(M)|<=M^h||F||_1. After primitive division, its nonzero
valuation-minus-height is still at most h log2 M. Thus index,
profile, full rank and zero defect alone cannot give a uniform gain
larger than this ceiling. These Taylor modules are comparison
objects, not claimed reset-selected modules or H1 orbits.

For h>=1 the comparison can also retain any prescribed defect
delta>=1. Write t_k=2^w_k(X-M)^k and impose the congruence
z_0=z_1 modulo 2^delta on the Taylor coordinates of sum_k z_k t_k.
A basis is t_0+t_1, 2^delta t_1, t_2,...,t_h. Its index is
2^(sum(w_k)+delta), every jet minimum is still w_k, and its
least finite value is still w_0. Bound (7b) still applies.
Thus the example can match the index and the nonzero jet defect as
well as the profile. For example, the Thue n=12 profile with defect
six has index 2^1743; its zero-defect Taylor comparison instead has
index 2^1737. These two indices must not be identified.

The *embedded* lattice J(w) does depend on the digits of rho.
Index independence does not make that lattice arithmetically blind.
In particular, no obstruction here removes the possibility of a
height theorem that uses the actual coupled reset recurrence.

The finite projection tests compare a returned representative with
the index scale sigma/(h+1). They do not compute the minimum of
the coset. For a primitive witness P with finite value V<=E, the
representative of the saturated value-E class is

    F=2^(E-V)P,
    B=bitlength(||F||_1)=bitlength(||P||_1)+E-V,
    E-B=V-bitlength(||P||_1).                          (7c)

The dyadic lift must precede a comparison with a value-E class.
Here are representative rows from the full finite domain:

| tape | n | a | eta | E | V | sigma | primitive norm bits | B | sigma/(h+1) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Thue | 6 | 3 | 1 | 126 | 126 | 169 | 56 | 56 | 56.333... |
| Thue | 12 | 3 | 1 | 805 | 803 | 1743 | 348 | 350 | 348.6 |
| Thue | 18 | 3 | 1 | 2388 | 2387 | 7162 | 1024 | 1025 | 1023.142... |
| Thue | 24 | 3 | 1 | 5370 | 5370 | 20532 | 2283 | 2283 | 2281.333... |
| Random(1) | 9 | 3 | 1 | 373 | 372 | 665 | 169 | 170 | 166.25 |
| Random(1) | 24 | 3 | 1 | 5389 | 5388 | 20674 | 2298 | 2299 | 2297.111... |
| Thue | 12 | 3 | -1 | 805 | 803 | 1743 | 348 | 350 | 348.6 |
| Thue | 12 | 5 | 1 | 805 | 803 | 1744 | 348 | 350 | 348.8 |

On all sixteen tested projection records, the primitive norm bit
length is within 2.75 of sigma/(h+1), and the corrected class bit
length B is within 3.75. Both are observations about constructed
witnesses. No lower bound identifies them with a first minimum,
and no Gaussian law or all-order estimate follows. The exact
identity for the comparison scale is only

    E-sigma/(h+1)=mean_k(E-w_k)-delta/(h+1).           (7d)

The driver also reuses the freshly computed Thue profiles at
n=6,12,24 in (7a), with M=1,3,27,2^61-1. It certifies their
index, every jet, zero defect, nonzero value and the exact integer
ceiling for the returned witnesses, and repeats each nonzero-defect
profile with its actual defect. The quick mode uses n=6.
For example the Thue n=24 profile is
(5370,4380,3490,2697,1994,1379,843,379,0); its index is 2^20532
both at the formal bank and at every integer control. At M=1 the
least value-E norm is exactly 2^E, attained by the constant 2^E.
Matching these invariants does not identify the two lattices.

## An all-order positive cyclic-pencil countermodel

Fix an odd integer a>1, an integer h>=1 and L>=1. For 1<=i<=h set

    a_i=a^(L+i),  B_i=bitlength(a_i),
    c_i=2^B_i-a_i,  l_i(X)=a_i X+c_i,
    m_i(X)=a_i X+(2^(B_i+1)-a_i).

All coefficients are positive, c_i is odd, and every l_i and m_i
is primitive, because a_i is odd and coprime to the relevant power
of two. The B_i strictly increase since a>=3. Take the diagonal
base pencil A=diag(l_1,...,l_h) and the extra column B=(m_i)_i.
Its actual base and one-column-exchange minors are

    f=product_i l_i,
    g_i=m_i product_(j!=i) l_j,
    g_i-f=2^B_i product_(j!=i) l_j.                    (8)

Products of primitive integer polynomials are primitive: reduction
modulo any prime is a product of nonzero polynomials over a field.
Therefore (8) is already the complete primitive normalization of
each minor. At the same positive integer bank M=1, with E=sum_i B_i,

    f(1)=||f||_1=2^E,
    g_i(1)=||g_i||_1=2^(E+1).                          (9)

The full coefficient rank is h+1. The roots -c_i/a_i are distinct:
equality would give a nontrivial equality between a power of two and
an odd power of a. Evaluation at these roots proves independence of
the h cofactor polynomials in (8), and f has degree h.

More quantitatively, the absolute coefficient determinant of
f,g_1,...,g_h equals

    (product_i a_i) 2^E product_(i<j)|a_i c_j-a_j c_i|. (10)

To see this, subtract f from each other row and expand along f's
leading coefficient. The determinant of the coefficient rows of
product_(j!=i) l_j is, up to sign, the product of pairwise linear
resultants in (10). This follows by evaluating these polynomials at
the distinct roots: the evaluation matrix is diagonal, and its
Vandermonde determinant cancels the denominators of those roots.
Since B_i<B_j,

    v2(a_i c_j-a_j c_i)=B_i,
    sigma=v2(index Gamma)=sum_(i=1..h)(h-i+1)B_i.       (11)

At X=1+Y the factors are a_i Y+2^B_i. In the kth coefficient of f,
the unique least-valued term retains the smallest h-k exponents B_i.
Replacing one factor by m_i only increases its constant valuation.
Hence every generator satisfies the jet bounds

    w_k=sum_(i=1..h-k)B_i,

and f attains every bound. Their sum is exactly (11), so (7) gives
the full diagonal jet module with delta=0 at every h.

The normalized operator and the exchange vector are particularly small:

    T=diag(-c_i/a_i),   U=(1,...,1)^transpose,
    W=(2^B_i/a_i)_i,
    -1<T_ii<0,   1<W_i<2.                              (12)

Distinct diagonal entries and nonzero W make the Krylov matrix in
(5) invertible. The monic characteristic polynomial has positive
coefficients and coefficient norm less than 2^h. In the quotient by
f, each cofactor in (8) is an eigenvector for multiplication by X,
with eigenvalue -c_i/a_i. Thus the quotient lattice is closed under
X over Z localized at 2; its displayed denominators are powers of
the very same multiplier a. Negative real roots, small rational
operator entries and slope powers of 3 do not prevent the obstruction.

Nevertheless, for the value-E coset C in either Gamma or Gamma^odd,

    ||F||_1 >= |F(1)| >=2^E,   min_(F in C)||F||_1=2^E. (13)

The polynomial f attains equality. After full primitive division,
every nonzero value still satisfies v2(P(1))-log2||P||_1<=0.
The nonnegative-coefficient class already contains f, so choosing
positive coefficients cannot repair this failure.

Meanwhile the mean logarithmic index of the saturated value kernel
is (sigma+1)/(h+1), and

    E-(sigma+1)/(h+1)
      =(sum_i i B_i-1)/(h+1) >=h B_1/2-1/(h+1).       (14)

Taking L=h^2 makes this false predicted gain cubic. This is an
all-order obstruction to inferring a covering bound from the stated
module properties, including exact jets and cyclicity. It also
transports to a=5. No orbit, H1 condition or reset recurrence is
asserted for these pencils.

## Testing Hankel overlap as a repair

Hankel overlap and a formal H1 clock do not by themselves restore
the omitted recurrence. Here is a separate control that keeps both
clocks coupled. Set d_0=20, d_j=j+1 for j>=1, and g_j=1. Then

    S_0=T_0=0,
    S_j=20+(j-1)(j+2)/2,  T_j=j(j+5)/2   (j>=1).

These obey the actual depth/gap clock identities and T is strictly
convex. This run word has formal H1: its successive anchor scores
strictly decrease, and for j>=1 the next anchor attains the clearance
Q_j=3d_(j+1)-2=3j+4. The minimum pd depth therefore tends to
infinity. This is a positional word assertion, not an actual orbit.

For a=3 or a=5 put a_j=a^S_j. Let H_j be the largest odd integer
coprime to a not exceeding (2-2^(-j))a_j/2^T_j, and define

    E_0=0,  E_j=2^T_j H_j-a_j,
    L_j(X)=a_j X+E_j.

All E_j for j>=1 are positive and coprime to a, and u_j=E_j/a_j
strictly increases from zero to one. At most one additional odd
integer must be skipped to obtain coprimality, so the rounding error
is less than four. Therefore

    1-2^(-j)-2^(T_j+2)/a_j < u_j <=1-2^(-j).

The elementary inequality 3^2>2^3 gives
2^(T_j+2)/a_j<2^(-j-2): after multiplying the sufficient exponent
inequality by four it is j^2-11j+98>0. The resulting lower bound
for u_(j+1) exceeds the upper bound for u_j. Thus these forms have
positive bounded real normalized constants as well as positive
power-of-a slopes. Nevertheless they all share the same integer bank:

    L_0(1)=1,  L_j(1)=2^T_j H_j,  v2(L_j(1))=T_j.

Their Hankel matrices have the strict-convex-clock nonvanishing
property. The first test takes the h by 2h rectangle
(L_(i+j)(X)), all its maximal minors, and their complete primitive
normalizations, for h=1,2,3,4 and a=3,5. The coefficient rank is
h+1 in every tested case, every bank value is finite, and none can
beat the integer ceiling at 1. No all-order coefficient-rank claim
is inferred from those finite checks.

The load-bearing orbit input deliberately omitted is:

    E_(j+1)=a^d_j E_j+(2^g_j-1)2^T_j.                  (15)

It already fails at j=0, where (15) requires E_1=1. Thus this
control is not a positive-integer H1 orbit. It refutes a repair based
only on overlap, the clock identities, formal H1, the power-of-3
slopes and positive bounded real tails. Retaining (15), rather than
substituting these weaker conditions for it, remains essential.

## The remaining reset-specific input

The tests and countermodel leave the positive finite projected-coset
certificates intact. They rule out completing their height argument
from rational rank, small operator entries, prime indices and local
multiplication closure alone. Saturation removes an unnecessary
odd-prime estimate; it does not prove the remaining ordinary size bound.

For the actual reset forms the missing additional input is coupled:

    S_(j+1)=S_j+d_j,
    T_(j+1)=T_j+g_j+d_(j+1),
    E_(j+1)=a^d_j E_j+eta(2^g_j-1)2^T_j,
    L_j(X)=a^S_j X+E_j.

The countermodel's positive linear factors do not satisfy this
asserted recurrence. A future bound must exploit it, the overlapping
samples selected from it, and the actual positive-integer H1
hypothesis. Its quantitative obligation remains to construct, in the
original bank with full prefix, finite-valued primitive polynomials
whose valuation-minus-height divided by degree is unbounded.
This is open and is not an independently confirmed weaker keystone.
The general convex-clock nonvanishing argument supplies some finite
value minor, not full coefficient rank h+1. Applying the full-rank
saturation and positive-cone construction on arbitrary selected clocks
requires that additional rank hypothesis to be proved there; a supplier
in a proper coefficient subspace may instead use its own norm bound.

Neither the original three-phase higher-jet problem nor the normalized
affine neighboring-resultant problem is identified with this coefficient
module. Their all-order arithmetic rates remain separate open inputs.
The sign control is X -> -X with the corresponding border sign;
the multiplier-5 integer chart still requires 2^d M=eta modulo 3.
The actual seed-seven test remains s=2^d_0 M-1, d_0=3, M=1 and
Delta(s)=9(s-7)/4096. No admissible root is removed by saturation.

The [driver](evidence/projected_modules.py) recomputes the finite
projection modules, odd lifts, jet defects, corrected value-class
heights, integer Taylor controls and quotient denominators,
and checks the countermodel's determinant, jets and actual exchange
polynomials, together with the Hankel-clock repair control, in its
stated finite domains. The all-order warrant is
the argument (8)-(14), not its finite replay. Run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/projected_modules.py
```
