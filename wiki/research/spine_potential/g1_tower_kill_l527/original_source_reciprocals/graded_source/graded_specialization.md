---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/graded_specialization
desc: "Distinct-odd-state source price, exact graded specialization, finite complete image indices and the unresolved selected-height estimate."
tags: []
sources: []
created: 2026-10-29T02:20:00Z
updated: 2026-10-29T02:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/graded_specialization

L527 remains open. The whole-orbit scalar escape route retains
one original positive integer C=x0+1=3^d0 M at every order. The results below
are author deductions and construction tests, not independent verification.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/native_contacts|native affine determinant identity]] supplies a separate calibrated family.

## The sharp whole-orbit price

Let x_t be a divergent positive shortcut orbit, started at the fixed exit x0.
Write O_t,E_t for its odd and even counts. Distinct states imply distinct
positive odd states at the odd steps. Exact multiplication gives

    2^t x_t/3^O_t = x0 product_odd (1+1/(3x)).                 (P1)

The product is at most the product on the smallest O_t positive odd integers:

    product_(j=1..O) (6j-2)/(6j-3) <= (4/3)max(1,O)^(1/6).

For O>=1 the bound follows by induction. For k>=1 the polynomial

    (k+1)(6k+3)^6-k(6k+4)^6
      =729+5381k+15624k^2+22140k^3+15120k^4+3888k^5

is positive, and the first factor is4/3. The empty product is treated
separately. Since (x_t+1)/x_t<=2, the COMPLETE literal source obeys

    C+F_prefix(2/3)
      =2^t(x_t+1)/3^O_t
      <=(8x0/3)(O_t+1)^(1/6).                              (P2)

Here F includes each internal even letter, with coefficient
c_l=2^E(2^r-1) at a complete block. This is an ordinary real bound on finite
prefixes, alongside F(2/3)=-C in Q_2. It does not identify the two limits.
The bound applies to every divergent positive source, without an H1 profile.

Put alpha=log2(3), beta=alpha-1 and S_k=sum_(l<=k)c_l(2/3)^l. Equation(P2)
gives S_k=O_C((k+1)^(1/6)). Positivity then yields, for 1<=j<=4,

    [z^k]F^j <= (3/2)^k S_k^j
               <= A_C(k+1)^(2/3)2^(beta k).                (P3)

Keep deg Q_j<=n-2 for j1..4, Q0=-[sum Q_jF^j]_<n and all contact equations
at n<=l<N. Use the exact scalar norm sum|q_(j,a)|. For N=floor(t n),
1<t<5, counting integer row images gives a nonzero homogeneous vector with

    log2||q||_1 <= beta(t^2-1)n/(2(5-t))+O_C(log n).         (P4)

There are4(n-1) variables, N-n rows, and the summed binary row exponent is
beta(N(N-1)-n(n-1))/2. The remaining factors contribute O(n log n).

For the integer original polynomial

    A_j=3^(n-1)Q_j(2/3), J(X)=sum_j(-1)^j A_j X^j,

the exact same q has 2^N|J(C). The real sum bound pays the WHOLE image:

    sum|A_j| <=3^(n-1)(1+max(1,S_(n-1)^4))||q||_1,
    |J(C)| <=3^(n-1)(max(1,S_(n-1)^4)+C^4)||q||_1
             <= A_C n^(2/3)3^(n-1)||q||_1.                 (P5)

Thus an escaping vector J(C)!=0 with

    log2||q||_1 <=(t-alpha-epsilon)n                       (P6)

at unbounded SAME orders contradicts integer size. The positive-source
constant is fixed with C; it never licenses a new finite integer at each n.
Complete coefficient-gcd division is optional here and, when used in a
construction, changes both valuation and norm.

The convenient t=8/3 gives a gap between(P4) and(P6) of
(167-97alpha)/42, about0.31568. The corresponding inequality is positive
at multiplier3 and negative at multiplier5. This is a price allowance,
not an escaping-vector theorem.

## A branch with cofinal exact heads

The following normal-order construction is conditional on unbounded
nonsingular leading Hankel orders. Nonrationality of F modulo3 is sufficient,
by the elementary field lemma proved below; no arbitrary-H1 coverage theorem
is assumed. Take N=2n-2. At a normal order M=n-1 of the tail c1,c2,...,
reverse the columns of the nonsingular Hankel matrix. Its first row is

    h(q)=[z^(n-1)]Q1 F,

and the remaining n-2 rows are exactly the contact rows n..2n-3 for
deg Q1<=n-2. Their integer cofactor vector has unit head modulo3. Embed
it in the degree-four system by setting Q2,Q3,Q4 to zero. Replacing the
literal coefficients c_l by their polynomials c_l(u) gives an exact
Z[u] cofactor vector with the same unit head at u=2. If H is the largest
retained even exponent, this proof uses formal cap at most(n-2)H.

Therefore this branch has no missing existence theorem for an exact head at
SOME formal degree. It still lacks an affordable degree and coefficient norm.
At the SAME normal orders, homogeneous(P4) has exponent beta/2 and the
escaping allowance is2-alpha. The difference (5-3alpha)/2 is about0.12256.
These are different vectors until the selected-price theorem is proved.

For completeness, let L(t)=sum_(i>=0)a_i t^(-i-1) be a nonrational
Laurent series over any field. Its formal continued fraction does not
terminate. With coprime convergents p_j/q_j and N_j=deg q_j, the usual
two-term recursions have determinant plus or minus one, N_j tends to
infinity, and deg(q_(j-1)L-p_(j-1))=-N_j. This last equality follows
directly by substituting the next complete quotient: the error numerator
is that determinant, and its denominator has degree N_j.
If the leading Hankel matrix (a_(i+k))_(i,k<N_j) were singular, a
nonzero R of degree less than N_j would have deg(RL-S)<=-N_j-1
for its polynomial part S. Then
q_(j-1)(RL-S)-R(q_(j-1)L-p_(j-1)) is a polynomial of negative
degree, hence zero. Coprimality forces (R,S)=T(q_(j-1),p_(j-1))
for a nonzero polynomial T. Its error has degree deg T-N_j>=-N_j,
a contradiction. Thus the leading Hankel matrices are nonsingular at
unbounded orders. Removing the constant coefficient preserves
nonrationality, so this applies to the tail used above.

The required normal-order hypothesis is not supplied for every actual H1
source. A formal H1 word alone does not supply it. A broader original
polynomial with no admissible source root can bypass that head hypothesis,
but its cofinal price and full actual-H1 acquisition remain open. This
restricted normal-order branch is not by itself the full L527 reduction.

## What specialization actually preserves

Let K_L be the FULL integer polynomial contact kernel, with degree in u at
most L in each q_(j,a)(u). Let S_L be its evaluation at u=2, inside the full
scalar coefficient kernel. Division by the monic u-2 proves the exact sequence

    0 -> K_(L-1) --multiply(u-2)--> K_L --evaluate2--> S_L ->0. (P7)

Indeed a tuple evaluates to zero iff every coordinate is divisible by u-2
over Z[u]. Dividing the complete formal equations preserves zero because
Z[u] is a domain. Hence rank S_L=rank K_L-rank K_(L-1). This does NOT prove
that S_L is saturated in the scalar kernel. The original five-coefficient
image J is a further quotient; its rank and index are different again.

Even unlimited degree can retain an odd index. For a rank-one polynomial
kernel, divide its cofactor vector by the complete polynomial gcd and integer
content to obtain a primitive tuple v(u). Every Z[u] solution is f(u)v(u)
with f in Z[u]: over Q(u) the solution is proportional, polynomial primitivity
removes denominators in u, and integer primitivity removes rational content.
If specialization does not drop the matrix rank, the scalar kernel's primitive
generator is v(2)/g, where g=gcd_a v_a(2). The entire formal image therefore
has index g, irrespective of how much extra formal degree is allowed.

For example the zero-one coefficient row

    [1+u+u^2, 1+u^2+u^3+u^6]

has coprime entries over Q[u]. Its primitive kernel evaluates to(-77,7),
whereas the scalar primitive kernel is generated by(-11,1): the index is7.
This is a polynomial-module control, not a literal-orbit counterexample.
## Full degree-four construction tests

Use the COMPLETE literal word starting with its even block, followed by odd
run lengths d_i=5+i+bitcount(i+1) mod2, i>=0. Set each even block to length1
(`unit`), length3 (`three`), or floor(d_i/2) (`half`). There is no extra initial
constant. Form F(z,u) from every even letter and its first four powers. Impose
EVERY coefficient in u of the contact rows n..floor(7n/3)-1, with
deg_z Q_j<=n-2 and formal cap L. Integral HNF with a unimodular transform gives
the entire formal kernel. Column weights2^a pay specialization before LLL.

For each basis vector the checker retains its complete formal equations,
scalar equations, full original polynomial, full integer gcd, actual dyadic
valuation at the literal source, and complete coefficient norm. HNF of ALL
original images computes the lattice index; it is not inferred from the
selected short rows. A second unimodular coordinate calculation computes
the scalar coefficient-kernel index in the displayed selected cases.

| Literal word | n,L | Formal kernel rank | Original image rank | Original image index | Scalar coefficient image |
| --- | --- | --- | --- | --- | --- |
| unit |12,0|14|3 of5|not full rank|not evaluated here|
| unit |12,2|70|5|1|rank28 of28, index1|
| unit |16,2|90|5|1|rank39 of39, index1|
| unit |16,4|168|5|1|rank39 of39, index1|
| unit |24,4|230|5|1|rank60 of60, index1|
| three |12,2|2|2 of5|not full rank|not evaluated here|
| three |12,4|44|5|32|rank28 of28, index4096|
| three |12,8|156|5|1|rank28 of28, index1|
| half |12,4|20|5|256|rank20 of28|
| half |12,8|132|5|1|rank28 of28, index1|

Every displayed family has a constant common polynomial gcd and at least one
individually guarded row of positive finite gain. In particular rank below5
does not imply a common positive root. Examples after FULL primitive division:

- unit n12,L2: P(C)=2315+1931C, valuation31, norm4246.
- unit n24,L4: P(C)=475785865285+496564554384C+83123218251C^2,
  valuation68, norm1055473637920.
- three n12,L4: P(C)=18893+1163C, valuation39, norm20056.
- half n12,L4: P(C)=(C+7)^3, valuation27, norm512. Here the raw
  contact is28 and the full gcd removes binary precision; claiming primitive
  valuation28 would be wrong. This polynomial also retains a fixed initial
  prefix factor, so its finite gain is not a cofinal improvement.

Increasing L repairs both tested nonunit original-image indices AND their
coefficient-kernel deficiencies at these exact finite inputs. It is not assumed
to repair every source, every order or the height of a chosen lift.
The unit examples do not prove that index1 holds at all orders. The exact
three and half examples refute a free finite-cap saturation shortcut while
leaving an adaptive cap and fully paid image construction live.

## A cheap inverse repair, and its exact limitation

There is an all-order estimate for literal unit words whose successive odd
run lengths are at least h. Write F=1+sum_(i>=1)2^i z^S_i, S_i>=ih. At
rho=6^(-1/h), the tail has absolute value at most1/2. Therefore F has no
zero in that disk and, for each fixed j,

    |[z^k]F^(-j)| <=2^j6^(k/h),
    |[z^k]F^j| <=(3/2)^j6^(k/h).                           (P8)

Both are integral series. The polynomials

    z^a [F^(-j)]_<=n-2-a, 0<=a<=n-2,

form a unit triangular INTEGER basis of all polynomials of degree<=n-2.
The inverse basis change is multiplication by F^j modulo z^(n-1).
Its two operator norms are at most poly(n)2^(O(n/h)) for j<=4. This makes a
cheap low-part normalization possible on a deep unit tail; it does not remove
any of the high contact equations or pick an escaping coset.

The first proposed selector uses only the four unshifted truncations of
F^(-j). At n=12,16,24,48,96 their four residual columns on the FULL high
window have rank4. Thus no nonzero linear combination in that proposed family
satisfies the required contact. Its first failure rows are12,18,24,48,96.
Adding every shift repairs the span, but the integral basis identity above
then returns EXACTLY the original scalar kernel and its unpaid head class.
This is the failure point of the inverse selector, not a universal ban on
using inverse coordinates in a genuinely new construction.

The formal cofactor repair has a different limitation. At cap O(H), its
expanded matrix has dimensions O(nH). Entry sizes for fixed source power are
polynomial in n and H, but a generic maximal-minor/adjugate estimate costs
O(nH log(nH)) bits. For quadratic unit support H is of order sqrt(n), so this
upper estimate does not fit a linear-in-n escaping allowance. It is not a
lower bound on the best selector. Full-rank or index-one results cannot
silently substitute for the missing estimate.

## Exact checks, controls and post-mortem

The portable [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/evidence/_index|evidence]] regenerates all ten complete formal
and scalar images, checks their exact indices, and independently replays
the literal words and full primitive prices. Its finite positive realizers
are used only for a specified finite word. The all-order statements use
the proofs above, not extrapolation from this table.

The bounded positive nonliteral control in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_source|the scalar source argument]] obeys(P2)'s polynomial
envelope and primitive ternary nonrationality. Every escaping vector still
costs at least2^N/((6^4+C^4)3^(n-1)); thus it blocks a price below t-alpha at
the same orders. It fails the literal staircase and is not an H1 integer
counterexample. The ternary, signed and quinary native cycles keep their
roots. The price calculation keeps the multiplier in alpha and in denominator
clearing; the degree-four margins above fail at5. Delta(7)=0 is unchanged.

The original bet was that the literal formal kernel could select a cheap
original image after all specialization losses. The finite results keep that
route live and give explicit successful original-polynomial guards; they also
show why scalar coefficient rank, original image rank, both lattice indices,
and the actual lift norm must be kept separate. The inverse repair settles
neither the high contact nor escape; its full shifted version is just a paid
change of basis. The normal-order branch removes an existence question under
its primitive hypothesis and leaves a precise selected-height problem.

The next mathematical input is a cofinal bound for ONE admissible head class,
or a common-root-free original image family, in the literal graded module at
the SAME supplied orders, with formal cap, integral corrections, every index
and complete coefficient norm paid. An estimate on all H1 sources would imply
L527 through(P5)-(P6); on that full actual-integer domain the supplier is
target-equivalent by converse vacuity. The restricted primitive/unit branch
has separate coverage, and no strictly weaker K claim is made.
