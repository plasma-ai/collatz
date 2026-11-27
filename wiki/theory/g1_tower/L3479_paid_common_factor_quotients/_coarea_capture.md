---
name: theory/g1_tower/L3479_paid_common_factor_quotients/_coarea_capture
desc: Cofinal projected volume bounds give affordable first rows, while transport cancellation and exact bank gcds leave escape from a fixed integer bank open.
tags: []
sources: []
created: 2026-10-28T11:02:41Z
updated: 2026-10-28T11:02:41Z
---

# theory/g1_tower/L3479_paid_common_factor_quotients/_coarea_capture

***

Author derivation, not independent verification. For every sufficiently large
even n and every infinite binary tape, some quotient level
floor(n/5)<=t<n/2 has projected image covolume at most 2^(690 n^2).
Its shortest image has a rational contact lift with complete coefficient
one-norm at most 2^(E_t-56 n^2), with precision independently warranted by
an integral image witness. This does not assert that the row escapes the
actual bank relation or lies in the unit constant class modulo three.

## 1. Metric conventions and the two-dimensional reduction

Use the [whole-prefix lattice](_prefix_saturation.md) and
[projective consumer](_projective_escape.md). For an integral Q-row basis B of S_t set

    G=BB^T, V=ev(B), N=V^T G^(-1)V, Mmetric=N^(-1).

The length of an image v is `sqrt(v Mmetric v^T)`, not `sqrt(v N v^T)`.
This is the least Euclidean Q-coefficient norm of a rational contact lift.
The full P,Q one-norm is at most `(5/4)sqrt(d+1)` times this norm.
An integral image witness still supplies the precision; rational lifting
alone supplies none. All original weights and full bank content are paid
exactly as in the retained projective consumer.

Write C_t for the covolume of the image in this metric, and lambda_1,
lambda_2 for its successive minima. A Gauss basis satisfies

    C_t <= lambda_1 lambda_2 <= (2/sqrt(3)) C_t,
    lambda_1^2 <= (2/sqrt(3)) C_t.                     (1)

The image has a P(1)-unit modulo three. If the first Gauss row has such a
unit, sigma_3=lambda_1. Otherwise its second row has a unit, and
sigma_3=lambda_2. Indeed, in a reduced basis every vector shorter than the
second row belongs to the first primitive line. No unproved class-covering
estimate enters (1).

Suppose a fixed actual integer M realizes the tape and a level has
`(3M+1)(5/4)sqrt(d+1)lambda_1 < 2^E_t`. The integral image's error
`3M q+p` has forced valuation at least E_t and smaller absolute value,
so it is zero. Thus at affordable levels

    v_1=q_b(1,-3M), q_b != 0,
    sigma_3=lambda_2,
    C_t/|v_1| <= sigma_3 <= (2/sqrt(3)) C_t/|v_1|.   (2)

This is the correct conditional capture assertion. Section 2 supplies such
levels cofinally. A sufficient anti-capture lower bound is consequently

    |v_1| >= (2/sqrt(3))(5/4)sqrt(d+1)(3M+1)
                 C_t 2^(omega_n-E_t),               (3)

with omega_n tending to infinity. The sufficient constants in (3) are not
an exact equality of formulations; (2) gives equivalence up to the stated
fixed factor. This remains the unresolved directional half.

## 2. An all-tape cofinal volume bound

Let Delta_t be the Euclidean covolume of S_t in its Q-coefficient space.
Put c0=(29/2)log_2(3). The [termwise quotient proof](_proof.md) gives the *unnormalized*
quotient covolume upper coefficient

    F(theta)=72+(41/3)c0 -(252+13c0)theta
                -(72+7c0)theta^2 -(c0-3)theta^3.

Normalize by `2^c(t)3^f_t` in rank `r=n+1-2t`, then divide the covolume by
the exact whole-prefix index `3^J_t`. These are actual finite indices and
scalar changes, not assumptions about short directions. Using the recorded
all-tape index formula gives, for t=theta*n+O(1),

    log_2 Delta_t <= A(theta)n^3+O(n^2 log n),
    A(theta)=72+(35/3)c0 -(396+10c0)theta
                       +(225-5c0)theta^2 -(15+c0)theta^3.       (4)

To check the simplification: the scalar and saturation three-parts add to
`c0(1-2theta)(2+theta)`, since
`(4theta+theta^2)+(2-3theta-theta^2)=2+theta`.
The dyadic scalar part is `(1-2theta)(144theta-9theta^2)`.
Subtracting these from F gives (4). The error is uniform in the tape.
Only (4) at theta=1/5 is needed, away from the terminal rank change.

For even n, let s=floor(n/5), h=n/2. The exact kernel recursion is

    ker(ev:S_t -> Z^2) = 2^(c(t+1)-c(t))(1-X) S_(t+1).

Let j_t be the real volume multiplier of multiplication by 1-X restricted
to the rank `r_t-2` space of S_(t+1). Its operator norm is at most 2 and
its inverse on its image has norm at most d+1 (cumulative summation).
Therefore `|log_2 j_t|=O(n log n)`. Coarea with the *least-lift metric*
gives exactly

    Delta_t = C_t 2^[(r_t-2)(c(t+1)-c(t))] j_t Delta_(t+1).

Sum for s<=t<h. Delta_h>=1: it is an integral coefficient lattice, so
its Gram determinant is a positive integer, equivalently a sum of squared
integer maximal minors. It follows that

    sum_(t=s)^(h-1) log_2 C_t
      <= n^3 [A(1/5) - integral_(1/5)^(1/2) (1-2x)(144-18x) dx] + O(n^2 log n). (5)

The integral is 6237/500. Since the exact inequality `3^29<2^46` gives
c0<23, and A(1/5) increases with c0,

    A(1/5) < 82211/375,
    [A(1/5)-6237/500]/(3/10) < 310133/450 < 690.      (6)

There are `(3/10)n+O(1)` image layers in (5). Hence at least one has

    log_2 C_t <= (310133/450)n^2+O(n log n)
               <= 690 n^2                           (7)

for all sufficiently large even n, uniformly in the tape. At every layer
in this interval,

    E_t = (414-36theta+27theta^2)n^2+O(n)
         >= (1611/4)n^2-O(n),                        (8)

whose leading lower constant is 402.75. Equations (1), (7) and the full-norm
factor imply, eventually,

    log_2[(5/4)sqrt(d+1)lambda_1] <= 345 n^2+O(log n)
                                  <= E_t-56 n^2.     (9)

Thus the volume half is proved, with a justified selected t rather than
the fixed value floor(n/5). At an assumed fixed actual bank, (9) gives the
capture premise of Section 1. Nothing here bounds lambda_2 or sigma_3.

The first comparison with formal multiplier five changes c0 to
`(29/2)log_2(5)`. Since `5^29>2^67`, the same averaged upper-bound
coefficient is larger than `459107/450 > 1611/2`. This sufficient volume
calculation therefore gives no corresponding margin for five. It is a
test of these formal clocks, not a general obstruction for actual 5x+1.

## 3. Real separation in the Q-coefficient metric

For every rational contact lift, complete contacts allow the real remainder
to be written at cutoff L=5n:

    q H_R(1)-p = sum_j Q_j sum_(k>=L-j) h_k.

The source ratio bound h_(k+1)/h_k<1/100 proves

    |q H_R(1)-p| <= (100/99)h_(3n+t) ||Q||_1
                 <= (100/99)sqrt(d+1)h_(3n+t)||Q||_2. (10)

The weights W_j belong to the integer u-coordinate norm. Introducing
them into (10) while keeping the Q-coefficient norm is invalid.
In addition, actual image integrality proves
`3^b(kappa) | q`, kappa=n+2t-1. On a nonzero bank row this gives

    |v_b| >= 3M 3^b(kappa)
        / [(100/99)sqrt(d+1)h_(3n+t)].               (11)

This is valid for the least rational lift too, because its image is the
same integral pair. With gamma=c0-18, the leading exponent supplied by
(11), apart from the fixed M and polynomial factors, is

    c0(1+2theta)^2 + gamma(3+theta)^2.               (12)

This lower bound has a positive quadratic exponent.
However it is far below what the coarse volume bound (7) would require
in (3). Thus (11) is a proved improvement, not a completion.

The exact first test at n=4,t=0, zero tape has E=6584 and

    log_2 C_t                  = 8272.692590...,
    log_2 lambda_1             = 4136.205071...,
    log_2 lambda_2             = 4136.510199...,
    log_2 bound (11), M=1      = 1065.173754....

Using (11) in the Gauss companion upper bound costs 7207.726355... bits,
above 6584 even before the full-norm factor. The script certifies this
comparison in squared rational arithmetic; decimals are display only.
Computing the exact metric norm of `3^b(kappa)(1,-3)` raises that lower
bound to 1543.517597... bits, still insufficient for this same sufficient
companion test. No asymptotic lower obstruction follows from one order.

## 4. Exact checkpoint form and cancellation of raw growth

Use the complete reset runs of L3473, with depths d_j, clocks S_j,T_j,
and the original fixed positive bank M. Define

    A_j=2^T_j/3^S_(j+1),
    M_J=(3^S_J M + sum_(j<J) 3^[S_J-S_(j+1)]2^T_j)/2^T_J.

For an actual orbit, M_J is its transported positive integer bank. The
finite identity, without any limiting inference, is

    (2^T_J/3^S_J) M_J = M + sum_(j<J) A_j.          (13)

At the first run of binary block b, J=J_b and

    E_b=29 binom(b,2)+18b+2D_b,
    J_b=7 binom(b,2)+b+D_b,
    S_J=E_b-15b, T_J=E_b+J_b.

Summing every run in a complete block gives

    h_b = 3 sum_(j=J_b)^(J_(b+1)-1) A_j.

This is simply the finite geometric sum with ratio 8/9; it does not discard
any shallow terms or change the bank. Therefore, writing `H_<b=sum_(i<b)h_i`,

    (2^[E_b+J_b]/3^[E_b-15b]) M_(J_b)
                       = M + H_<b/3 in [M,M+1/12). (14)

The checkpoint bank itself can grow super-geometrically. Its required
cofactor decreases at the reciprocal leading rate. The products in the
vanishing form are bounded and converge, rather than separating.

In fact a captured pair gives exactly the intended finite form, but with
these bounded coefficients. Since contacts make `(QH)_<L=P`,

    0=q H_2(1)-p
     = -3 sum_(j=0)^d Q_j [M+H_<(L-j)/3].           (15)

The bracket is the transported checkpoint bank in (14). Consecutive
brackets differ by h_k/3. Subtracting their common limit from (15)
therefore recovers the real-tail estimate (10); it adds no independent
dominant-term bound. Imposing q=0 to cancel the common term would force
p=0 for a captured pair and return to the evaluation kernel, not an
escaping image row. Thus raw checkpoint growth supplies no independent dominant-term bound.

As a map-independent check, for odd recurrences
`x_(i+1)=(A x_i+epsilon)/2^nu_i`, K_i=sum_(j<i)nu_j, one has

    2^K_i x_i/A^i = x_0 + epsilon sum_(j<i)2^K_j/A^(j+1).

The same cancellation holds for both signs and for multiplier five.
The script checks it on actual odd cycles: 3x+1 from 1, 3x-1 from 5,
and 5x+1 from 1. It asserts no divergent integer example. The negative
bank/positive real-source separation in (11) is particular to this
3x+1 source; it must not be imported into a control with a coincident
real and dyadic rational value. Delta(s)=9(s-7)/4096 is unchanged.

## 5. Exact bank-line arithmetic

The full metric repair can be expressed without estimating infinite real
tails. Let H be any integral two-row basis of I_t, D=abs(det H), and fix
a candidate positive integer M. Put

    g_M=gcd(3M H_(1,1)+H_(1,2), 3M H_(2,1)+H_(2,2)),
    q_M=D/g_M,
    b_M=q_M(1,-3M),
    F_M^2=(3M,1) N (3M,1)^T.

Integer elimination, or the index of the image of the homomorphism
`(q,p) -> 3M q+p`, proves that b_M generates exactly the intersection
of I_t with the bank line. In particular

    C_t/|b_M| = g_M/F_M.                            (16)

This retains *all* image factors, not merely 3^b(kappa). The exact first
test at n=4,t=0, zero tape, M=1 gives g_M=4 and bank-line length
`2^8273.491367...`, much larger than lambda_1. Its small error gcd shows
that this tape is incompatible with bank 1 at the warranted precision;
it is not an actual orbit counterexample or a theorem for arbitrary M.

For an actual fixed integer bank, all image errors have valuation at least
E_t, so `2^E_t | g_M`. This is exactly where the missing arithmetic resides.
An all-tape/global metric estimate cannot silently replace that congruence.
The gcd criterion is analyzed below. It does not itself supply a new
exclusion estimate. The projected unit-class price and the complete-plateau
and arbitrary-H1 suppliers remain open.

## 6. Dyadic gcd criterion

Take an upper triangular row basis for the image,

    H = ((a,b),(0,d)), a,d positive,
    nu=v2(a), e=v2(d), beta=b/a.

The independently warranted error precision gives

    e>=E_t, v2(a H_2(1)-b)>=E_t.

If nu<E_t, then beta is dyadically integral and

    v2(H_2(1)-beta)>=E_t-nu.

For every integer M the exact bank error gcd is

    g_M=gcd(3M a+b,d),
    v2(g_M)=min(nu+v2(3M+beta),e).                  (17)

Consequently

    2^E_t | g_M
       iff v2(3M+beta)>=E_t-nu
       iff v2(3M+H_2(1))>=E_t-nu.                 (18)

If nu>=E_t, both a and b are divisible by 2^E_t and this gcd test cannot
distinguish any M. Thus there is no independent escape gain hidden in
the valuation of g_M. It states exactly the source congruence at the
precision left after the q-projection divisibility is removed.

For a fixed M with H_2(1) unequal to -3M, (18) eventually fails whenever
E_t-nu tends to infinity. But proving that M is unequal is the point in
dispute. At an actual bank, (18) necessarily holds at every level. This
does not refute the unknown irrationality/exclusion statement; it rejects
treating its gcd reformulation as a new proof mechanism by itself.

The exact zero-tape test has nu=0, e=E_t=6584. For candidate M equal to
1,2,3,5,7,11 the valuations v2(g_M) are respectively 2,0,1,3,1,1,
exactly the source-agreement bits. These are checks on the identity,
not a census of possible original orbits.

## 7. Odd index and the fixed-bank quantifier

The full gcd in Section 5 also controls odd image factors. In this window,

    a=3^185,
    d=2^6584 Omega,
    Omega has 148 bits and is prime to six.

Thus the exact image has a nontrivial factor beyond its two- and
three-primary constraints. At the six small candidate banks just tested,
the odd gcd is small (one bit except a three-bit value at M=3). This
does not prove a cofinal saving in q_M=D/g_M.

The necessary adversarial first test rules out a *uniform-in-M* saving
at this window. Since gcd(3a,d)=1, define the least positive representative

    M_* = -b (3a)^(-1) modulo d.

It is a 6729-bit positive integer and satisfies exactly

    g_(M_*)=d, q_(M_*)=a,
    v2(3M_*+H_2(1))>=6584.

Hence this finite bank absorbs the entire residual factor Omega. The
script reconstructs M_* from the image basis and certifies these
identities; it does not assert that M_* realizes the infinite tape or
satisfies H1. This is a counterexample to excluding complete odd-index
absorption for every positive M at every individual window. It is not
a counterexample to a cofinal statement about one fixed M.

The repair must therefore retain the quantifier order:

    fix the original integer M first;
    then control its actual gcds along cofinally many source windows.

A pointwise CRT construction changes M with the window and cannot
discharge or refute that obligation. Conversely, finite small-M tests
cannot establish it. No odd-part estimate uniform in n for fixed M is
proved here. A bound on that part would still have to be strong enough,
together with the exact metric, to satisfy (3); merely proving that some
factor survives is insufficient.

## 8. Standing and executable checks

The cofinal volume bound, real coefficient bound, transport identities and
gcd reduction are author-recorded. The chosen residue-class price is open.
The finite positive CRT bank is not asserted to realize an infinite tape.

Run the owning `evidence/main.py`. Its `util/coarea_capture.py` and
`util/bank_gcd.py` reconstruct the n=4,t=0 zero-tape lattice, certify all
Gram and squared-norm comparisons, verify the rational leading constants,
and check complete reset grouping and actual cyclic controls. The first
leg also verifies the stronger exact bank-one metric bound still fails
the sufficient companion test. The second reconstructs the CRT witness
without storing a cached success result. Both legs run in quick mode too.
The all-order conclusion relies on the proof in Section 2; finite checks
supply no cofinal residue-class estimate.
