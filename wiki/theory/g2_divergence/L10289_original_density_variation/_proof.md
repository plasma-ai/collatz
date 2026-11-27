---
name: theory/g2_divergence/L10289_original_density_variation/_proof
title: "Original density variation and its retained curvature"
desc: "Exact density identities, certified finite signs, and fixed-source cycle limits rule out specified unsigned payments while retaining the open signed joint estimate."
tags: []
sources: []
created: 2026-10-28T10:53:46Z
updated: 2026-10-28T10:53:46Z
---

# Original density variation and its retained curvature

***

Fix one positive integer orbit of T(x)=x/2 for even x and
(3x+1)/2 for odd x. Let F_N=sum_(t<N)s^t u^(x_t), D_N=sum_(t<N)s^t,
b_N=1+|F_N|^2+|D_N|^2, W_N=integral log b_N, and
M_N=integral log(1+|F_N|^2), with normalized Haar integrals on T^2.
A full-pd cut k satisfies v2(x_(k+h)+1)<=v2(x_k+1)+floor(2h/3)
for every h>=0. The even cuts of source1 are full pd of depth1.
Every assertion below is author-recorded. The finite certificates assume
the stated binary64 arithmetic model and are not formal or independent warrants.

[[theory/g2_divergence/L10287_anchored_source_transport/_index|L10287 supplies the exact reset identity and the bound 0<=W_N-M_N<=log4]].
The integration-by-parts term that motivates the estimates is
sum<w_j,A_(j+1)-A_j>=<w_(J-1),A_J>-<w_0,A_0>
-sum_(1<=j<J)<w_j-w_(j-1),A_j>. No sufficient bound for its joint
contribution with joining and source reinsertion is assumed.

## Pointwise normalization payment and its repair

The attempted repair is explicit: factor the inverse-density weights through
square roots and try to pay their normalization change with the existing
logarithmic curvature, before using the reset transport on the numerator.
This is intended as one way to control the older-row variation in the summation-by-parts weight variation jointly
with h, not as another count of unweighted reset rows.

At m=1 set Z_N=(uF_N,D_N), b_N=1+||Z_N||^2, and r=b_B/b_A. All vectors and
phases remain those of the original source. The attempted pointwise payment is

    ||Z_A||^2 (b_B^(-1/2)-b_A^(-1/2))^2 <= h(r),
    h(r)=r-1-log r.                                        (1)

If available, it would control the drift of normalized old columns by the
curvature already present in the log-density window. It does not by itself
bound every other joining or source term.

### First test: (1) is false on complete sources at full-pd cuts

Take A=4,B=6,s=(3+4i)/5,u=1. For **every** tape F_N(s,1)=D_N(s), so here

    b_A=1277/125, b_B=6997/3125, r=6997/31925.

The left side of (1) is (1-1/b_A)(r^(-1/2)-1)^2. Its value is about
1.1642582803, while h(r) is about 0.7370778457. Rational interval arithmetic
certifies that their difference exceeds 2/5. The proof uses rational square
root enclosures and the convergent atanh series for log, with its geometric
remainder; no quadrature decides this sign.

The cuts 4 and 6 are full pd on source 1 (depth one). They are also the
retained full-pd cuts on source 27. The same test applies to powers of two
2^m with m>=8, to the odd completions (4^j-1)/3 with j>=4, and to the
all-depth-one quadratic non-orbit control. It uses the complete original
prefix at each cut. Hence this is not caused by deleting an old row or the
terminal monomial. It is a pointwise failure only; it does not decide the
corresponding integrated inequality.

### Stronger curvature repair: a valid weighted action, but no permanent bound

The correct orientation is

    (sqrt r-1)^2 <= h(r),                                  (2)

because their difference is 2(sqrt r-1-log sqrt r)>=0. For any complex
old row A with |A|^2<=b, any increment R, b'>0, r=b'/b and epsilon>0,
Cauchy-Schwarz/Young applied to

    alpha=(1-sqrt r) A/sqrt b, beta=R/(r sqrt b)

gives the exact valid estimate

    2 |Re[(b'^(-1/2)-b^(-1/2)) A conjugate(R)/sqrt b']|
      <= epsilon h(r)+epsilon^(-1) b |R|^2/b'^2.             (3)

For a direct inverse-weight change the corresponding estimate is

    2 |Re[(1/b'-1/b) A conjugate(R)]|
      <= epsilon h(r)
           +epsilon^(-1)(1+sqrt r)^2 b |R|^2/b'^2.           (4)

These are genuine true-denominator bounds; no global N^2 denominator or
independent phase average has replaced b or b'. They isolate the cost of the
best elementary curvature absorption. Their application to a complete the summation-by-parts weight variation
weight also has to keep the D change, the reset numerator, joining, and the
source reinsertion. They are not an identity saying those other terms vanish.

Trying to pay the nonnegative action in (3) by a permanent source allowance
fails even for a unit monomial increment on the allowed cycle 1,2. On the
time arcs [pi/3,2pi/3] and [4pi/3,5pi/3], total normalized measure 1/3,
|D_N|<=2 and |F_N|<=5 for every N and every u: expand F_N into its period-two
geometric sum and at most one terminal monomial. Consequently b_N<=30.
For |R|=1 one has, at every step,

    integral b_N |R|^2/b_(N+1)^2 >= 1/2700.                (5)

Thus the unsigned action grows at least linearly. (4) only increases that
cost. This refutes the attempted permanent unsigned payment on the actual H2
class, without refuting a divergence-specific estimate or any signed joint
estimate. The cycle is not to be excluded to rescue a claimed universal
mass supplier.

A separate signed repair keeps the action paired with the
actual cross terms and telescopes the complete B=-J+R correction, as L10287
already does. It bounds that complete anchor correction by outer endpoints,
not the W-bank. No manipulation of (3)-(4) here produced an adequate signed
bound on W_B-W_A. The difficulty is the old-row variation together with
joining and source reinsertion at useful density, not the absence of an
exact reset equation.

This attempt uses no distinction between 3 and 5, and accordingly cannot be
claimed as the missing arithmetic supplier. The ternary finite-pd horizon and the 3/4 spatial-resolution
margin remain available ternary inputs, but neither has been coupled to the
signed action with the required magnitude. The 5/4 control, the non-orbit
controls and positive signed cycles keep their previous scopes.


## Integrated repair and the curvature it leaves behind

For an original window A<B put b=b_A, b'=b_B, r=b'/b, and

    C(b,b')=(b-1)(b'^(-1/2)-b^(-1/2))^2,
    H(b,b')=h(r)=r-1-log r,
    G(b,b')=r-1.

The integrated proposal is

    integral C(b_A,b_B) <= integral H(b_A,b_B).             (6)

This would repair the particular normalization payment in (1). If curvature
is then replaced by that lower payment, the explicit remaining charge is

    e_(A,B)=integral [G(b_A,b_B)-C(b_A,b_B)],
    W_B-W_A <= e_(A,B).                                    (7)

A permanent bound on partial sums of these charges would give the required
W bound. (6) alone does not give that permanent bound. The distinction is
tested below on an entire fixed source, rather than a finite changing family.

### The original integrated test passes on the failed pointwise window

On source 1, cuts A=4,B=6 are full pd. Certified quadrature of the complete
original prefixes gives

    integral (C-H) < -1/5.                                (8)

Thus the pointwise failure of (1) does not refute (6). An exploratory screen
also found negative C-H on the sampled original source27, source9, powers of
two, odd completions, signed-cycle and finite quinary windows, as well as on
the quadratic wrong-forcing tape. Those other numerical signs are not
certified claims and prove no universal inequality. In particular the
512-point spatial grid can alias large control exponents; the long-cycle
screen also has unresolved grid errors. None of these outputs decides an
infinite or arithmetic assertion.

### The permanent charge in (7) fails, even after allowing a fixed source cost

This has an analytic proof on the fixed source 1, without extrapolating the
screen. Write A=2K,B=2K+2, and use the actual 1,2 cycle. For s^2!=1 put

    delta=s^2,
    a(s,u)=|1+s u|^2+|1+s|^2,
    c(s,u)=a(s,u)/|1-s^2|^2,
    z=s^(2K).

Then, exactly, with every terminal included,

    b_A=1+c|1-z|^2,
    b_B=1+c|1-delta z|^2.                                 (9)

For fixed s,u, regard z as a circle variable just to compute the limiting
integral. The involution z -> delta^(-1) conjugate(z) swaps b and b'.
Consequently their limiting joint distribution is exchangeable. This is not
an assumption about a hypothetical orbit; the limit from this one fixed
periodic source is justified explicitly below.

For arbitrary positive b,b', define

    D(b,b')=sqrt r+1/sqrt r-2
                  +(b'^(-1/2)-b^(-1/2))^2 >=0,
    a_skew(r)=1/r-r+sqrt r-1/sqrt r+log r.

Direct expansion gives the exact stronger repair

    H=C+D-a_skew(r).                                      (10)

The function a_skew is antisymmetric: a_skew(1/r)=-a_skew(r).
Thus the exchangeable z integral has mean a_skew=0 and mean log r=0.
Let Delta denote the three-torus integral of D in (9). It follows that

    lim_(K->infinity) integral_(s,u)(C-H) = -Delta,
    lim_(K->infinity) e_(2K,2K+2) = Delta.                 (11)

The latter follows either from (10) or from
G-C=log r+H-C. Delta is strictly positive. The following elementary box
bound supplies a numerical lower bound without quadrature.

Take arg(s) in [pi/3,2pi/3], all u, and arg(z) in [-pi/12,pi/12].
This box has normalized three-torus measure 1/72. On it

    1/4 <= c <= 8/3,
    |1-z|^2 <= pi^2/144 < 5/72,
    |1-delta z|^2 >= 2.

Hence b<=32/27, b'>=3/2 and r>=81/64. The first term of D is at least

    9/8+8/9-2=1/72.

Therefore

    Delta >= 1/5184.                                     (12)

(11)-(12) imply that e_(2K,2K+2)>=1/10368 for all sufficiently large K.
Its partial sums grow linearly on source 1. The unknown onset is harmless:
the limit and strict lower bound prove failure of every finite permanent
allowance. This disproves the specific charge construction (7) on the
actual H2 class, even though its integrated curvature comparison is
asymptotically favorable on this very source.

The cycle's W itself remains bounded by log24. Indeed (1-s^2)F_N
is a boundary polynomial of squared L2 norm at most4. Jensen gives
M_N<=log6, and L10287 gives W_N-M_N<=log4.
The growth comes from discarding the extra curvature D, not from an
unbounded orbit. A divergence-specific construction is outside this
counterexample, and positive signed cycles remain allowed.

### Justification of the fixed-source averaging limit

Let v=sqrt(a)(1-z)/(1-delta). The two densities in (9) are
1+|v|^2 and 1+|v+sqrt(a)z|^2. Since a<=8, each is at most eighteen times
the other, by the elementary two-term square bound. Thus

    1/18 <= r <= 18

uniformly, even as s approaches a period root. Also b,b'>=1. The functions
G,C,H,D,a_skew and |a_skew| used here are uniformly bounded. Away from the
two period roots s=1,-1 they are continuous functions of s,u,z.

First delete time arcs of total measure epsilon around those two roots;
their contribution is bounded by a constant times epsilon, uniformly in K.
Apply a continuous cutoff and uniformly approximate the remaining continuous
function by a finite trigonometric polynomial. For each of its monomials
s^i u^j z^l, substituting z=s^(2K) makes the two-torus integral zero unless
j=0 and i+2Kl=0. For all sufficiently large K in that finite polynomial,
this requires i=j=l=0, exactly its three-torus integral. Taking the
approximation error to zero and then epsilon to zero proves the claimed
limit. This proof preserves the same integer source at every K. The added
phase is only a rigorous way to calculate its limit.

## Full curvature and the signed cubic remainder

(10) is a stronger repair than (6): retain D rather than losing it.
It gives the exact full-window identity

    W_B-W_A = integral [G-C-D] + integral a_skew(r).         (13)

One could try to bound the complete first term through reset transport,
joining and source reinsertion, while paying the last term as a smaller
signed weight-variation remainder. This is a concrete decomposition to test,
not a proved joint estimate. Indeed

    G-C-D = r-1/r-sqrt r+1/sqrt r,

so the decomposition alone adds no arithmetic information. Both terms still
use the actual original density ratio. No surrogate phase law is inserted in
(13) for the target orbit.

The proposed simplifications of the new remainder fail at precise scopes.

### Nonpositive signed remainder: false on an actual shallow window

The same original source1, cuts4->6, satisfies the certified inequality

    integral a_skew(b_6/b_4) > 1/25.                       (14)

It cannot be discarded by a favorable sign. The complete identity (13)
retains this positive term together with its actual other terms.

### Absolute summability from cubic order: false on the fixed cycle

Put ell=log r. Then

    a_skew(exp ell)=-2sinh ell+2sinh(ell/2)+ell
                  =-(7/24)ell^3+O(ell^5).                (15)

Thus the remainder is cubic at r=1. That fact might have suggested summing
its absolute values after treating successive increments as small. The
original unit-circle density ratios are not uniformly close to one.
For ell>=0, three differentiations and the zero value, first derivative and
second derivative at zero give

    -a_skew(exp ell) >= (7/24)ell^3.

Indeed 2cosh ell-(1/4)cosh(ell/2)>=7/4. On the box used for (12),
ell>=2log(9/8)>=2/9, so |a_skew(r)|>=7/2187. The same fixed-source averaging
argument therefore yields

    lim_(K->infinity) integral |a_skew(b_(2K+2)/b_(2K))|
          >= 7/157464 > 0.                               (16)

The sum of those absolute integrals grows linearly. Its signed mean tends
to zero by exchangeability; that does not by itself establish bounded signed
partial sums. This separates a permissible signed amortization from the
false absolute-summability shortcut. Finite signed sums in the exploratory
grid are not evidence for their infinite boundedness.

The strongest repair reached here is consequently (13) with **both**
original signed terms kept. No adequate bound for their joint partial sums
was derived from the reset equation. The exact unpaid input is a comparison
using L10287's reset identity to control those terms jointly with joining and source reinsertion,
without replacing their sum by the positive action of (3), by (7)'s excess,
or by |a_skew|. This remains a source-sensitive arithmetic estimate, not a
cylinder-uniform statement to which a source-uniform finite-word objection applies.

Cubic order, exchangeability on this known cycle, and the density identity
alone distinguish neither three from five nor exact forcing from the relaxed
tapes. The 3/4 versus 5/4 resolution margin and the ternary finite-pd horizon
remain unused in the needed signed bound. No L528 supplier or weaker K claim
has been obtained.

## Warrant for the decisive finite integrated signs

evidence/util/certificate.py recomputes (8) and (14) on source1, A4,B6. The
following certificate accounts for quadrature and arithmetic separately.
The other screen outputs remain exploratory.

Each b_N is a real Laurent polynomial with nonnegative coefficient sum
1+2N^2, absolute time-frequency first moment 2N(N^2-1)/3, and absolute
spatial-frequency first moment N^2/2, for these even cycle cuts. On the
complex strip |Im theta|<=1/512, |Im phi|<=1/96, displacement from its real
value is bounded for N=6 by

    (140/512+18/96)/(1-5/512-1/96)=708/1505<1/2.

For N=4 the analogous bound is
(40/512+8/96)/(1-3/512-1/96)<1/2. This uses
exp(t)-1<=t/(1-t_max) for 0<=t<=t_max<1. Consequently Re b_N>1/2 and
|b_N|<74 throughout the product strip. The analytic square roots and logs
are well defined there. Ratios have modulus at most148, their square-root
ratios at most13, and each logarithm has modulus below7. These estimates
give the deliberately loose common bound1024 for C-H and a_skew.

The tensor trapezoid uses8192 time points and1536 spatial points, giving
strip exponents16 on each axis. Fourier alias summation bounds either
quadrature error by

    4*1024*q/(1-q)^2, q=exp(-16)<1/8800000,

which is less than1/2000. The last exponential comparison is verified with
an exact rational partial sum of its positive Taylor series.

Every root of unity is generated as a100-bit Arb enclosure. The chosen
binary64 real and imaginary components are each checked to be within2^-48
of the enclosure. The code forms only powers through degree6 and sums six
unit monomials. In round-to-nearest binary64 arithmetic, ordinary operation
error bounds give component errors below10^-12 and density errors below
10^-9; these margins exceed the six-step product/sum error by more than an
order of magnitude. For b,b' in[1/2,74], each real partial derivative of
C-H is below2048 in absolute value, and each partial derivative of a_skew
is below512. Thus density input error contributes less than5*10^-6.

Square roots use the standard binary64 square-root operation. Logarithms use
exact power-of-two range reduction to[1,2) and20 terms of the atanh series,
whose remainder is at most

    2*(1/3)^41/[41*(1-1/9)] < 10^-19.

The log2 constant has its own checked Arb enclosure. The remaining bounded
arithmetic contributes less than10^-8 per evaluation. Each block sum contains
at most98304 entries, and blocks are combined by math.fsum. The elementary
gamma_k summation bound, even without assuming pairwise summation inside
NumPy, leaves the total arithmetic error below1/10000. This explicitly stated
floating-point model is an author numerical certificate, not a Lean warrant.

The computed means are approximately-0.2195740740 and0.04627093494. With total
error below0.000565455, the exact asserted margins are respectively<-1/5 and
>1/25. The code checks those inequalities using exact rational representations
of the computed means and the error allowance. No uncertified small sign is
used in any claimed result.
