---
name: theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction/_proof
desc: "Arbitrary natural crossings among identical S3 permutation blocks cannot support a finite upper reset. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:40Z
---

# theory/models_computation/guarded_mod8/L1218_identical_s3_block_obstruction/_proof

Use the shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2
for odd n. Put E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}, and
Omega_H={n>=H: 3 does not divide n and n is outside E4}. A guarded
segment has all its points in Omega_H. Words are canonical finite
binary numerals, read most significant first, unless padding is specified.

If (U,Y) is lexicographically weak on every guarded step, weakness
composes along a segment. Every segment with an increase of Y forces
a strict drop of U. If U has B+1 values there are at most B such
segments. This elementary observation is denoted PA below.

All arguments on this page are author-recorded. The finite evidence
checks the stated arithmetic and examples; it is not independent review.

## Joint group configurations: arbitrary crossings between identical S3 blocks

**Standing: PROVED at author standing, for the stated class.** Let M_0
and M_1 be any finite natural block upper triangular matrices, with
3-by-3 blocks. Every diagonal block is the SAME permutation matrix:
P_0 for (01) and P_1 for (012). The off-diagonal blocks are arbitrary
natural matrices. Fix natural row and column markers alpha,beta, and
put Y(w)=alpha M_w beta on canonical binary numerals.

If an observable positive-degree term occurs in the finite expansion
below, no finite-range U makes (U,Y) weak on every guarded step of
Omega_H. Otherwise Y depends only on the final S3 product and is
finite-valued. This is an arbitrary finite component-itinerary result
within this SAME-diagonal-action class. It includes arbitrary phase-changing crossing matrices, not only crossings that preserve phase.
There are no killed or transient diagonal components in its hypotheses.

#Use the guarded family of L1215 with
m=20,a=1594323,b=4301599,D=545747,P=D-1,s=64:

    n_j=(a^(Rj)2^S_j z-b)/D, S_j=s+20R(L-j),
    z=z0+6DV, V uniform in [2^F,2^(F+1)), F=224RL.

The finite example below uses the separately verified F=42RL; the
universal argument uses 224. In either case z0 is the unique
representative in (0,6D) congruent to 3 modulo 6 and satisfying
2^(s+20RL)z0=b modulo D.

## First test: count a 1 only in prefix phase 0

The initially proposed test counts a digit 1 only when the S3 phase
immediately preceding it is 0. It has two copies of the three phase
states. Every letter acts by its permutation within each copy; there
is one additional 1-edge from phase 0 of the first copy to phase 1
of the second copy. Start in phase 0 of the first copy and accept
all second-copy phases. Thus its value is exactly the stated count,
an actual one-way component crossing with 0/1 internal products.

Read the complete K=6 binary carry period from high to low, starting
the carry cycle at -1 before reversal. Its phase permutation is
(12), fixing 0. The counts of a 1 read in phase 0, for initial
phases 0,1,2, are respectively 90711,91064,91098. Repeated periods
therefore have rates 90711/P or 91081/P, P=545746. The latter
is maximal, and log_2(a)/6-20*(91081/P)>0 by the exact integer
inequality 5151P>30000*91081.

The retained exact chain takes L=2,R=272873,F=42RL,s=64,seed 0.
Here 20R is a multiple of 2P. Its one-crossing values are

    5633504 < 5667004 < 5694622,

at positive integer endpoints with bit lengths
33836320,34001275,34166230. Their divisibility, unit residue and
common guarded suffix are checked exactly. The affine identity and
cyclic parity block certify the long intervening segments, as in
L1215; millions of large-integer shortcut steps are not replayed.
This first test passes. Its general mechanism is the following joint
configuration argument, rather than a supposition of phase independence.

### An exact joint tail-frequency certificate

Use the full group G=S3, not just its action on three phases. At a
position carrying bit e, let the decorated letter be (g,e), where g
is the product of ALL preceding bits. There are twelve such letters.
For a fair independent bit stream, the group walk has uniform
stationary distribution, so each decorated letter has rate 1/12.
Its transition operator has exponentially decaying nontrivial powers
by the Fourier contraction proof of L1216 at Fourier phase 0.

For the rational tail, two complete binary carry periods have identity
group product. With group elements ordered as

    (0,1,2), (0,2,1), (1,0,2), (1,2,0), (2,0,1), (2,1,0),

the exact counts of (g,0),(g,1), in that order, over 2P positions are

    91204,90711, 91204,90711, 90834,91081,
    90834,91081, 90835,91081, 90835,91081.                  (JC)

Changing the initial group permutes the group labels. Rotating the
binary period amounts to starting at a different position of one
of the same joint cycles, with a correspondingly changed initial
group. Consequently every frequency b_c in any allowed tail
configuration is at most 91204/(2P). The exact inequalities

    a^250>2^5151,
    5151*(2P)>60000*91204

give, for EVERY decorated letter c and every tail configuration,

    log_2(a)/12 - 20 b_c > 0.                             (JG)

The full 2P-step group calculation is small. Its result is retained
in `s3_block_configurations.py` and `.json`; this is an exact finite
frequency certificate, not a simulated random-frequency estimate.

### Free words have uniformly small decorated-prefix errors

For each decorated letter c, its centered count on a random bit
stream is a bounded martingale plus a bounded endpoint correction.
To see this directly, let h(g,e)=1_[(g,e)=c]-1/12 and
f(g)=E_e h(g,e). It has stationary mean zero. If P_G is the group
walk's transition operator, its exponential contraction makes

    u=sum_(k>=0) P_G^k f

a bounded solution of u-P_G u=f. The increments
h(g_(t-1),e_t)+u(g_t)-u(g_(t-1)) have conditional mean zero and
are bounded. The martingale maximal inequality therefore bounds the
second moment of the maximum prefix count discrepancy by O(N+1)
on an N-bit word. This bound is uniform over the six initial groups
and the twelve decorated letters.

Apply this to the low uniform F-bit piece of each q_j and to the
random parts of the high-piece dyadic decomposition in the prefix-discrepancy estimate of L1215.
The finite prescribed prefixes contribute only the bounded second
moment of their length, and the progression total-variation error
is still negligible. Take a maximum over all six possible starting
groups before joining the pieces. This handles the correlation of
the starting group with the other piece; no conditional independence
is needed. For the top word q_j, the expected square of its maximum
decorated-prefix discrepancy from rates 1/12 is O(F+RL+1).

For any fixed L, with probability tending to 1 as R grows, every
top word has every such prefix discrepancy at most epsilon R.
Call this event GOOD_G. The tail in a fixed joint configuration has
prefix discrepancy at most O(P+s) from its own frequencies b_c.

### Freeze the actual tail configurations

Restrict R to positive multiples of 2P/gcd(20,2P)=272873. Then
all S_j=s+20R(L-j) have the same residue modulo 2P. Take s=64,
past the finite low preperiod of -b/D. The high-to-low tail word is
an integer number of copies of one fixed length-2P binary word,
followed by a fixed length-s suffix. Each full copy has identity
S3 product. Thus the TOTAL suffix group product K is the same at
every endpoint, and each possible entry group has a fixed frequency
vector b, independent of j. Its discrepancy bound stays O(P+s).

The final group h and tail entry group g satisfy h=gK. Hence for
each final group h there is one actual tail frequency vector b_h,
the same at every endpoint. This is the required matched-endpoint
configuration, obtained from the actual joint process. Treating h
and b_h as independently selectable would be unjustified.

### Ordered decorated counts and their positive directional drift

The summation-by-parts proof of (SD) works for any finite alphabet
and any frequencies p_c: if all prefix counts have errors bounded
by E, then for a fixed word v of length d,

    N_v(w) = (product_(i=1,...,d) p_(v_i)) |w|^d/d! +
                 O_d((E+1)|w|^(d-1)).

For a top word of length A with rates a_c=1/12, followed by a tail
of length B in configuration b, the concatenation identity gives

    H_v(A,B;b) = sum_(t=0,...,d)
       (A^t/t!)(B^(d-t)/(d-t)!)
       (product_(i<=t) a_(v_i)) (product_(i>t) b_(v_i))

as the leading polynomial. The error is
O_d((epsilon R+P+s+1)(A+B)^(d-1)) on GOOD_G. This follows by
splitting each subsequence at the join and telescoping the two
endpoint estimates; it uses no independence of the top and tail.

The directional derivative along A increasing at rate log_2(a)
and B decreasing at rate 20 is

    (log_2(a) partial_A - 20 partial_B) H_v
      = sum_(t=0,...,d-1) (A^t/t!)(B^(d-1-t)/(d-1-t)!)
        (product_(i<=t) a_(v_i))
        (product_(i>=t+2) b_(v_i))
        [log_2(a) a_(v_(t+1))-20 b_(v_(t+1))].             (JD)

Every bracket is strictly positive by (JG). In particular the
t=d-1 term bounds the derivative below by a fixed positive
multiple of A^(d-1), even when B is small. Thus EVERY nonzero
nonnegative combination of these leading degree-d polynomials has
a uniform positive directional derivative at A>0,B>=0.

### Reduction of arbitrary crossing matrices to these counts

Write D_e for the block diagonal matrix consisting of copies of
P_e, and write

    M_e=(I+N_e) D_e,     N_e=M_e D_e^(-1)-I.

The N_e are strictly upper block triangular with nonnegative
entries. If g is a prefix group product, put
Z_(g,e)=D_g N_e D_g^(-1). These matrices are still nonnegative
and strictly upper block triangular. Direct multiplication gives

    M_(e_1)...M_(e_n)
      = product_(t=1,...,n) [I+Z_(g_(t-1),e_t)] D_(g_n).

Expand the product. With r diagonal blocks, products of r of the
Z's vanish. Therefore, for a terminal group h,

    Y(w)=sum_(|v|<=r-1) c_(h,v) N_v(decorated(w)),
    c_(h,v)=alpha Z_(v_1)...Z_(v_d) D_h beta >= 0.

This is an exact identity, including arbitrary phase-changing
crossing blocks and arbitrary nonnegative markers. The maximum
d with a positive coefficient is the observable degree. If it is
zero, the value depends only on h and is bounded, as stated.

Suppose d>=1. For each h, sum the degree-d polynomials H_v with
the coefficients c_(h,v) and the ACTUAL tail vector b_h; call the
result Q_h(A,B). Some Q_h is nonzero. By (JD), every nonzero Q_h
strictly increases in the stated direction. Hence so does their
maximum Q_max(A,B), with a uniform positive gap of order
R(A+B)^(d-1) between successive endpoints. For that bound use a
maximizer at the earlier endpoint and retain it at the later one.
The free length F=224RL makes A a fixed positive fraction of A+B.

At endpoint j choose a group h_j maximizing Q_h at its nominal
lengths A_j=F+Rj log_2(a), B_j=S_j. The actual A_j differs by O(1),
absorbed in the lower-order error. On GOOD_G, with epsilon small
and R sufficiently large, Y(n_j)>Y(n_(j-1)) whenever its actual
final group is h_j, regardless of the predecessor's group. Lower-degree terms and the O(P+s) tail errors are paid by the R gap.

By (S3-AP) that actual group occurs with probability 1/6+o(1).
GOOD_G has probability 1-o(1), so some realization has at least
L/12 such endpoints. Taking L larger than twelve times the number
of possible strict upper-value drops contradicts PA. This completes
the polynomial block theorem at its stated finite-upper scope.

### Verification scope

The checker retains the complete joint-period counts and the strict
integer drift inequality. It checks the matrix factorization on all
511 binary words through length 8 for a three-block natural example
with arbitrary, non-diagonal phase-changing crossing blocks, comparing
the entire 9-by-9 matrices. It also tests the byte counter against
direct evaluation for all integers 1,...,1023 and retains the exact
one-crossing chain above. The proof of the general matrix identity
is the displayed algebra; the finite test is a check against an
incorrect orientation or conjugation convention.

These results settle the running-state first test and its arbitrary-crossing extension within the identical-S3-block class. They do NOT
identify arbitrary 0/1 surviving components with that class. Different
letter actions, partial permutation supports, killed/transient paths
and unbounded upper ranks remain outside it. No full natural-arm
obstruction or termination theorem is asserted.

### First arithmetic-quotient test: a fixed unit mask modulo 3

The product with a value-modulo-3 mask can be treated at its exact
unit scope. The current family has n_j=1 modulo 3. To obtain the
other unit class, take n'_j=T(n_j), using the first odd step of
the repeated block. Then n'_j=2 modulo 3 and

    n'_j = [a^(Rj) 2^(S_j-1) (3z) - b']/D,
    b'=(3b-D)/2=6179525.

Its intervening parity word is the cyclic shift of sigma^R and is
still guarded. The new tail has the same prime denominator D and
a numerator coprime to D, so its eventual binary period is a rotation
of the same full carry cycle. The joint frequency bound (JG) is
unchanged. Taking R in the same progression freezes its suffix group
and tail configuration exactly as before. Its top variable is a
progression with slope 18a^(Rj), to which (S3-AP) applies with only
a fixed constant changed. Length growth and the colored-prefix
moment estimates are unchanged at leading order.

Thus multiplying a positive-observable-degree value from L1218
by either mask 1_[n=1 mod 3] or 1_[n=2 mod 3] still cannot give a
weak pair with finite U: choose the corresponding family, on which
that mask is always 1. The mask 1_[n=0 mod 3] vanishes on Omega_H
and is explicitly excluded. This distinction retains L1214's
literal counterexample.

`rational_tail_certificates.py` tests the shifted formula on a finite
L=2,R=3 family, including every intervening shortcut step and its
E4 lookahead guard. The source and shifted endpoints are retained
in hexadecimal. This is the first fixed arithmetic-quotient test;
no separation theorem for arbitrary resonant finite quotients is
inferred from it. In particular a mask modulo 3^v with large v
can require a genuinely different rational center, whose joint
frequency comparison must be proved rather than assumed.
