---
name: theory/models_computation/L1006_generated_moment_smoothing/_proof
title: "Whole-frequency moments and height-gap smoothing"
desc: "Positive cyclic laws, a quadratic branch bound, exact height-gap resolvents and the remaining full-boundary input."
tags: []
sources: []
created: 2026-10-25T02:30:00Z
updated: 2026-10-25T02:30:00Z
---

# Whole-frequency moments and height-gap smoothing

[[theory/models_computation/L1006_generated_moment_smoothing/_index|..]]

***

The general operator inequality is established by (FM11), (FM13), and
(PQ1)--(PQ5). Their derivations apply to every nonnegative input f; the
generated field is needed only for the proposed sufficient inputs and the
conditional mixing conclusion. The moment exponent p is an integer at least
two. All indicated asymptotic inputs remain open.

## Whole-frequency moments of the paired law

The selected analytic target is EO, the positive supplier for H. The
attempt replaces pointwise arithmetic potentials by moments of the
entire generated frequency function. It keeps the original height law
and one frequency through each path. The exact construction below gives
a positive cyclic-convolution problem and reduces its sufficient
contraction estimate to a quadratic correlation at two heights. Its
required uniform bound is still open. The arbitrary-input norm shortcut
is false, and its positive-definite repair is false as well.

### Exact operator and the stationary positive law

Write

    p(b)=(b-1)2^(-b), b>=2,
    phi(t)=7/8+cos(2*pi*t)/8=1-|1-e(t)|^2/16.

For q=3^n, K_n is the cyclic averaging operator

    K_n g(r)=sum_(b>=2) p(b) g(r*2^(-b) mod q).

The unmarked product from L1171 is

    U_n(r)=E product_(j=1)^floor(n/2)
         phi(r*2^(-B_j)/3^(n-2j+2)),
    B_j=b_1+...+b_j.

This uses r=2*xi in L1171; multiplication by two permutes primitive
frequencies. Every inverse power is modular. In particular this is not
an expectation with a frequency chosen after seeing the heights.

Complete one last phase at conductor three when n is odd. Let F_0=1
and define F_n on all residues by

    F_n=K_n[phi(r/3^n) F_(n-2)(r mod 3^(n-2))],       (FM1)

where the terminal child is 1 for n=1,2. On primitive frequencies,
F_n=U_n for even n, and F_n=(13/16)U_n for odd n: the added last
phase is constant 13/16 on the two units modulo three. Thus the
completion changes no positive-rate question.

There is a single consistent probability law behind (FM1). Let
independent digits epsilon_j have probabilities

    P(epsilon=0)=7/8, P(epsilon=1)=P(epsilon=-1)=1/16,

independently of all b_j. The series

    S=sum_(j>=1) 9^(j-1) 2^(-B_j) epsilon_j           (FM2)

converges in Z_3: its jth term has valuation at least 2j-2.
Let mu_n be its reduction modulo 3^n. Then

    F_n(r)=E e_(3^n)(r*S),
    S = 2^(-b)(epsilon+9*S') in distribution,          (FM3)

with S' independent and of the same law. To verify the first identity,
condition on the heights and multiply the independent digit characters;
each character is exactly phi. Terms beyond ceil(n/2) are trivial.
This proves consistency under every ternary projection, not merely under
the reduction by nine. Also F_n is real, even, and in (0,1] everywhere.

The operator is finite and rational in the probability coordinate.
If 2 has period L on a residue orbit, its cyclic Pascal weights are

    w_L(t)=2^(L-t)*[(t-1)(2^L-1)+L]/(2^L-1)^2,
    1<=t<=L.                                        (FM4)

Indeed summing (t+kL-1)2^(-t-kL), k>=0, gives this expression.
The t=1 term includes the zero mass at b=1 and its later positive
copies. The weights sum to one. One may instead apply the cyclic
geometric resolvent twice; its weights are 2^(L-t)/(2^L-1).
This is an exact computation, with no discarded large-height tail.

### The moment that pays for all primitive frequencies

For an integer p>=1 put

    R_(n,p)=sum_(r mod3^n, 3 does not divide r) F_n(r)^p,
    nu_(n,p)=mu_n convolved with itself p times,
    w_(n,p)=3^n*nu_(n,p)(0).

The Ramanujan sum over units is 2*3^(n-1) at zero, -3^(n-1)
at the two nonzero multiples of 3^(n-1), and zero otherwise.
Consequently

    R_(n,p)=3^n*nu_(n,p)(0)
              -3^(n-1)*nu_(n-1,p)(0)
           =w_(n,p)-w_(n-1,p)>=0.                    (FM5)

Here w_(0,p)=1. Nonnegativity follows from F_n>=0; it is not inferred
from an arbitrary probability law. Formula (FM5) retains the signed
central excess over the coarser cell. Bounding only the probability of
return to zero would discard the cancellation the identity requires.

The sufficient moment input is

    [GAP H-M] For SOME fixed integer p and delta>0,
              R_(n,p)<=C exp(-delta*n), for all n.    (FM6)

As existence statements, (FM6) and a uniform exponential bound for
F_n on primitive frequencies are equivalent. One direction is
max F_n<=R_(n,p)^(1/p). In the other, max F_n<=C0 exp(-c*n)
gives R_(n,p)<=3^n*C0^p exp(-pc*n); choose an integer p>log(3)/c.
This does not assert that p=32 must work.

This is also equivalent to EO as an existence-of-rate statement. If
x=|1-e(t)|^2/16 lies in [0,1/4], then

    exp(-a*x)<=1-x<=exp(-x), a=4*log(4/3).

For Y=exp(-sum x_j), Jensen gives
E product(1-x_j)>=E Y^a>=(E Y)^a. The reverse comparison is
immediate. The constant odd terminal completion is harmless. L1171
therefore turns a proof of (FM6) into H, while H's necessity for this
positive supplier is not claimed. This is an EO-equivalent tool, not a
strictly weaker keystone and not a C-equivalent statement.

The new operation it makes available is exact positive cyclic
convolution and its central one-digit excess. It is not another
all-state potential in the centered depth/core coordinates.

The first moment is explicit. For n>=3, each unit modulo 3^(n-2)
has nine unit lifts and their phi values average to 7/8. K_n preserves
the uniform measure on units. The initial unit means are 7/8 at n=2
and 13/16 at n=1. Thus

    mean_units F_(2j)=(7/8)^j,
    mean_units F_(2j+1)=(13/16)(7/8)^j.               (FM7)

Jensen forces R_(2j,p)>=(2/3)*9^j*(7/8)^(pj).
Therefore (FM6) is impossible when 9*(7/8)^p>=1. In particular
all integer p<=16 fail this necessary test, while p=17 is the first
integer beyond it. This is why p=32 is a sensible initial test rather
than an arbitrary chosen exponent.

### Why an arbitrary-input norm estimate cannot supply the rate

Equip the units at each conductor with normalized counting measure.
For f>=0 at conductor n-2, let g(r)=phi(r/3^n)f(r mod3^(n-2)).
Jensen gives

    ||K_n g||_p^p
      =mean_units g^p - D_(n,p)(f),
    D_(n,p)(f)=mean_units[K_n(g^p)-(K_n g)^p]>=0.      (FM8)

The first term is the old norm weighted by

    C_(n,p)(s)=(1/9)sum_(l=0)^8
                    phi((s+l*3^(n-2))/3^n)^p.

For integer p, phi^p has nonnegative Fourier coefficients, so

    C_(n,p)(s)<=C_p=(1/9)sum_(l=0)^8 phi(l/9)^p.

But C_p>1/9 for every finite p: the l=0 term is one and every
other term is positive. The Jensen bound alone cannot pay for nine
new frequencies. Its missing ingredient is the exact loss D, not a
new normalization of the frequency measure.

More strongly, no uniform arbitrary-input fixed-block estimate can
give a factor below 9^(-m) in the pth power. Fix m and p. At child
modulus q'=3^(n-2m), let L=floor(log_2(q')/4), and let f be the
indicator of the 2L residues

    r=+/-2^e, 0<=e<L.

They are distinct for large n. Consider every old-conductor lift
r=+/-2^e+l*q', 0<=l<9^m, with sqrt(L)<=e<L. On the event that
the total height of the next m pairs is at most sqrt(L), the child
residue is still in the indicated interval. This event has probability
tending to one. At every intermediate phase the ordinary +/-2^e
part contributes O(2^L/q')=o(1), uniformly, while the l*q' part is
exactly the corresponding phase at the fixed conductor 3^(2m).
The full m-step operator on this row therefore has liminf at least
F_(2m)(l), uniformly over the retained e and the finitely many l.
Counting these rows gives

    liminf ||K^[m](phi ... phi f)||_p^p / ||f||_p^p
       >= 9^(-m) sum_(l mod9^m) F_(2m)(l)^p
       >= 9^(-m)[1+(9^m-1)(3/4)^(mp)]
       > 9^(-m).                                    (FM9)

The l=0 term is one; all other terms are at least (3/4)^m.
This is a proof with one genuine input and its lifts, not a concatenation
of incompatible favorable rows. It also excludes every fixed grouping
length and every fixed finite p in this proposed norm strategy.

Requiring positive-definiteness does not repair (FM9). Define a full
frequency function h by h(0)=1, h=epsilon*f on primitive frequencies,
and zero at all other nonzero frequencies, with epsilon=1/(4L).
Its inverse Fourier coefficients satisfy

    mu(x)=(1/q')[1+epsilon*sum_(e<L)
             (e_(q')(-2^e*x)+e_(q')(2^e*x))]>=1/(2q').

Thus h is the nonnegative Fourier transform of a full-support
probability measure. The primitive-input and primitive-output norms
both acquire the same epsilon^p, leaving (FM9) unchanged. These
measures are not claimed to be the actual generated law (FM2).

**[GAP H-MA: supplier false.]** Arbitrary nonnegative inputs, even those
with a positive-definite completion, do not admit the norm estimate
needed for (FM6). A theorem restricted to the actual generated F_n
is outside this counterexample and remains open.

### Testing the actual generated law and its mixed branches

The exact first test uses mu_n from (FM3), not the counterexample input.
For p=32 it gives

    R_(2,32)=0.09195440584604446...,
    R_(4,32)=0.030061405635381327...,
    R_(4,32)/R_(2,32)=0.3269164251434773... <1/3.

The displayed decimals are labels for exact rational calculations.
Without the K_4 smoothing, the corresponding total is
0.16893863871216055..., or 1.8372000466732141... times R_(2,32).
Thus the finite successful comparison actually uses the smoothing
loss; plain lift averaging fails already on this same input.

A full floating census of U_n for 2<=n<=14 has a contracting
dimension-paid p=32 ratio on every consecutive same-parity comparison.
These are finite diagnostics, with unbounded roundoff not certified;
they do not establish eventual contraction. The exact test proves only
the stated n=2 to n=4 inequality. The odd census uses U_n; the fixed
13/16 completion cancels in consecutive same-parity ratios.

There is a more precise decomposition to attack. At modulus 3^n put

    A_n(r)=K_n[F_(n-2)(r mod3^(n-2))],
    B_n(r)=K_n[cos(2*pi*r/3^n)F_(n-2)(r mod3^(n-2))].

Then F_n=(7/8)A_n+(1/8)B_n, A_n>=0 and |B_n|<=A_n.
A_n is the Fourier transform of the zero-digit branch, supported
on 9Z/3^nZ in the probability coordinate. B_n is the Fourier
transform of the symmetric nonzero-digit branch, supported on units.
Expand R_(n,p) by the binomial theorem. For n>=3 the all-zero branch obeys

    (7/8)^p sum_units A_n^p
          <=9*(7/8)^p R_(n-2,p).                     (FM10)

This follows from Jensen and the ninefold lift, retaining the actual
cyclic K at the child conductor. At p=32 its factor is less than
0.125459. The term with exactly one nonzero-digit branch is exactly
zero for n>=2: its convolution is supported on units, where the
primitive-frequency Ramanujan sum vanishes. The terms with two or
more unit branches remain.

At n=4,p=32, the exact all-zero contribution divided by R_(2,32)
is 0.11435749594604988..., while the sum of the remaining terms is
0.21255892919742744.... The two-unit term is the largest remainder,
0.1068842194913726...; the three-unit term is positive too. Every
nonzero term in this finite expansion is positive. A generic claim
that odd unit counts cancel with a favorable sign is therefore false
even at this first actual cell.

The next obvious repair, separate Holder estimates for A and B after
deleting the exact one-unit term, also fails its deciding test. Let

    x=(7/8)*(sum A_4^32/R_(2,32))^(1/32),
    y=(1/8)*(sum B_4^32/R_(2,32))^(1/32).

That bound is (x+y)^32-32*x^31*y. Exact rational lower enclosures
of x and y already make it greater than 1.48858. It cannot certify
contraction even though the true ratio is below one third. This
rejects the bound, not contraction of the actual field.

### A quadratic supplier that pays all higher branch counts

The higher-unit remainder admits a repair that keeps the common
frequency. Put a=7/8, c=1/8 and, for an integer p>=2, define

    T_(n,p)=sum_units A_n^(p-2)*B_n^2,
    W_p=1-a^p-p*a^(p-1)*c.

For every k>=2, A_n^(p-k)*B_n^k<=A_n^(p-2)*B_n^2 pointwise,
because |B_n|<=A_n. This includes odd k when B_n is negative.
The binomial coefficients and a,c are positive; the sum of their
weights for k>=2 is W_p. Deleting the exact zero k=1 term and
using (FM10) therefore gives, for n>=3,

    R_(n,p)<=9*a^p*R_(n-2,p)+W_p*T_(n,p).             (FM11)

There is no separate higher-unit gap in this sufficient estimate.
For p=32 the concrete remaining supplier is

    [GAP H-Q2: OPEN] T_(n,32)<=(4/5)*R_(n-2,32)
                    for all sufficiently large n.    (FM12)

An exact rational comparison gives

    rho=9*(7/8)^32+(4/5)*W_32
       =0.8633266882569034... <7/8.

Thus (FM12) would imply R_(n,32)<=C*(7/8)^(n/2), after absorbing
the finitely many initial conductors into C. Taking the 32nd root
would give a uniform positive exponential rate for F_n, hence EO
and H. The Fourier exponent from this comparison can be taken as
log(8/7)/64. Necessity of this fixed-p quadratic supplier is not
proved, nor is its strict weakness relative to H or C. The general
moment statement H-M is EO-equivalent; (FM12) is a sufficient
specific inequality, with the whole-C density gaps still separate.

The first nontrivial even case passes exactly:

    T_(4,32)/R_(2,32)=0.7574784765265917... <4/5,
    9*a^32+W_32*T_(4,32)/R_(2,32)
       =0.8241075906698837... <1.

The floating first test for all n from 3 to 14 also has T/R<4/5.
These are only finite observations. In particular a control with
base five already fails this p=32 supplier at n=4,6,8, with ratios
approximately 1.562,1.372,1.281 respectively. The stronger analytic
base-five obstruction below applies to every fixed p.

### The exact two-height identity and its remaining coarse phases

The quadratic supplier has an explicit expression with only two new
heights. Let q=3^n=9q', let s be a unit modulo q', let
u_b=2^(-b) mod q be any integer representative, and set

    alpha_b(s)=p(b)*F_(n-2)(s*2^(-b) mod q'),
    A(s)=sum_(b>=2)alpha_b(s).

For the nine lifts r_l=s+l*q', A_n(r_l)=A(s) and
B_n(r_l)=sum_b alpha_b(s)*cos(2*pi*r_l*u_b/q).
Expand this square and sum over l. The sum of the nine characters
is zero unless the coefficient is divisible by nine. Since two
has order six modulo nine, the result is

    sum_(l=0)^8 B_n(r_l)^2
      =(9/2) sum_(b-c=0 mod6) alpha_b(s)*alpha_c(s)
          *cos(2*pi*s*((u_b-u_c)/9)/q')
       +(9/2) sum_(b-c=3 mod6) alpha_b(s)*alpha_c(s)
          *cos(2*pi*s*((u_b+u_c)/9)/q').              (FM13)

The quotients exist in the indicated residue classes and are
well-defined modulo q'. Multiply (FM13) by A(s)^(p-2) and sum
over s to obtain T_(n,p) exactly. All height sums converge
absolutely, since alpha_b>=0 and sum alpha_b<=1. Cyclic Pascal
weights (FM4) can replace the infinite sums without truncation.
The new phase coefficients include (u_2+u_5)/9=2^(-5) and
(u_2-u_8)/9=7*2^(-8) modulo q'. Thus the identity does not
erase the coarser arithmetic correlation.

Dropping these cosines fails at the exact first cell too. Write
beta_h(s)=sum_(b=h mod3)alpha_b(s). The resulting upper estimate is

    T_abs=(9/2)*sum_s A(s)^(p-2)*sum_(h mod3)beta_h(s)^2.

Cauchy gives sum beta_h^2>=A(s)^2/3, so

    T_abs >= (3/2)*sum_s A(s)^p
           =(1/6)*sum_units A_n^p.                  (FM14)

At n=4,p=32 the last quantity divided by R_(2,32) is
1.367274424094901... and is exactly greater than one. It cannot
prove the required 4/5 bound;
even the resulting upper estimate in (FM11) exceeds one. Retaining
only the height residues modulo three is therefore insufficient.
The exact failure point is control of the coarse cosine sum (FM13),
weighted by the actual generated A(s)^30 and alpha_b(s)alpha_c(s).
This is not a failure of (FM12). It isolates the common-frequency
information that its proof must retain.

The next attack should act on these weighted two-height characters
using the recursion of the actual generated law. No estimate for
them is currently supplied. The construction pays all-zero and
higher-unit contributions conditionally on that one bound, while
the coherent arbitrary-input counterexamples explain why the
restriction to the actual law is essential.

### The base-five control rules out extrapolating the census

Replace every 3 by 5 and every 9 by 25 in the positive operator,
keeping the same paired heights and phi. The finite p=32 census
also contracts through n=8. Nevertheless this analogue has no
uniform exponential rate.

For sufficiently large even n put

    J=n/2, M=ceil(10*sqrt(n)), L=J-2M, D=2n-4M,
    r=2^D mod5^n.

The centered walk B_j-4j has variance 4j. The elementary maximal
inequality gives probability at least 1-4L/M^2>=0.98 to the event
|B_j-4j|<=M for every j<=L. To derive this inequality, stop at the
first crossing of +/-M; the remaining independent mean-zero
increments show E(B_L-4L)^2>=M^2 times the crossing probability.

On this event B_L<=D-3M. Hence the numerators through L are the
ordinary positive integers 2^(D-B_j), with no modular wrap. Since
log_2(5)>9/4, the ratio to the current conductor obeys

    log_2[2^(D-B_j)/5^(n-2j+2)]<=-4M, j<=L.

For example, substitute B_j>=4j-M and maximize the resulting
increasing affine function of j at L; using log_2(5)>=9/4 gives
the displayed bound. Therefore the first L phase factors have
product 1-o(1). Every remaining factor is at least 3/4, so

    U_n^(base 5)(r)>=0.9*(3/4)^(2*ceil(10*sqrt(n)))    (FM15)

for all sufficiently large even n. This is subexponential and
refutes the base-five version of (FM6) for every fixed p. The same
construction fails at base three because D is larger than the
available initial binary conductor n*log_2(3). Thus it identifies
the arithmetic distinction that a successful mixed-moment estimate
must use. The finite base-five successes cannot be promoted to an
asymptotic claim.

Negation changes no F_n or moment. These objects are finite
frequency laws, not itineraries of a positive integer. Any whole-C
consumer still needs the separate integrality and density interfaces.

### Source comparison, evidence and post-mortem

The local operator and its H consumer are L1171. Tao's Section 7
explains why a single compatible frequency and the geometry of long
quiet triangles matter; it supplies no exponential estimate consumed
here. A possible direct appeal to a stationary-measure spectral-gap
theorem fails its hypothesis test: the primary statement of Li,
Theorems 1.2 and 1.3 in
[the primary paper](https://jialunli.com/assets/sl2r1108.pdf), concerns Zariski-dense
subgroups of SL_2(R). The affine maps in (FM3) preserve the point
at infinity and are triangular. No such theorem is imported, and
no local-field extension is assumed. A nonlinear coordinate change
also changes the tested Fourier character and does not supply an
estimate for the original phase for free.



### The exact height-gap resolvents

Let m=n-2>=1, q=3^m, f=F_m on the units modulo q, and

    A=K_m f,
    R=sum_units f^p,
    sigma=sum_units A^p/R,  0<sigma<=1.

The operator K and the field F are those of (FM1). The quadratic
quantity T_(n,p) sums over the nine lifts at the next conductor.
For clarity all norms and sums below use unnormalized unit counting;
unit multiplication and every probability convolution preserve this
measure. Define the quarter-geometric operator

    G h(s)=sum_(b>=1) 3*4^(-b)*h(s*2^(-b)).          (PQ1)

For d=3k>0 let

    z_d=(2^d-(-1)^k)/9,
    h_d(s)=f(s)*f(s*2^(-d))
                  *cos(2*pi*z_d*s*2^(-d)/q),
    h_0(s)=f(s)^2.

All inverses and characters are modulo q. The numerator defining
z_d is divisible by nine because 2^3=-1 modulo nine. The cosine
is exactly the sum phase when k is odd and the difference phase
when k is even in (FM13). Put

    N_d=2^(-d)[(2/27)G^3+((d+1)/9)G^2].            (PQ2)

This is a positive operator, though h_d may have either sign.
Its coefficient at height b is p(b)p(b+d). Indeed the coefficients
of G^2 and G^3 are respectively

    9*(b-1)*4^(-b),
    27*binom(b-1,2)*4^(-b),

and 2*binom(b-1,2)+(d+1)*(b-1)=(b-1)*(b+d-1).
Thus (PQ2) sums the entire height tail exactly, without cutting off
b. The cyclic form of G on an orbit of length L has weights
3*4^(L-b)/(4^L-1), 1<=b<=L, and is rational.

Grouping the ordered pairs in (FM13) by their absolute height gap
gives the identity

    T_(n,p)=D_0+sum_(k>=1)D_(3k),
    D_0=(9/2)*sum_s A(s)^(p-2)*(N_0 h_0)(s),
    D_d=9*sum_s A(s)^(p-2)*(N_d h_d)(s), d>0.      (PQ3)

The diagonal has only one orientation, accounting for its factor
9/2. The two off-diagonal orientations give the factor nine.
Absolute convergence follows from the bounds in the next paragraph.

### What can be paid without knowing the generated law

Holder, contraction of probability convolutions on L^(p/2), and
unit dilation invariance give

    |sum A^(p-2) G^j h_d|
       <= ||A||_p^(p-2)*||f||_p^2
       =sigma^((p-2)/p)*R.                          (PQ4)

This holds for every nonnegative f and integer p>=2. Consequently

    D_0/R <= (5/6)*sigma^((p-2)/p),
    |D_d|/R <= [(5+3d)/(3*2^d)]
                         *sigma^((p-2)/p), d=3k>0.

The exact coefficient sums are

    sum_(k>=1)(5+9k)/(3*8^k)=107/147,
    sum_(k>=2)(5+9k)/(3*8^k)=85/588.

It follows that

    T/R <= D_3/R+(575/588)*sigma^((p-2)/p),
    T/R <= (153/98)*sigma^((p-2)/p).                (PQ5)

These are general inequalities, not empirical estimates. In the
first, the diagonal and every gap at least six cost less than one
even if sigma=1. This suggested the closure D_3<=0, or the weaker
constant bound D_3<=(13/588)R. Such a bound would give T<=R and,
at p=64, a strict moment contraction through (FM11).

Both proposed height-three bounds fail on actual boundary-generated
fields, not merely on arbitrary positive-definite inputs:

| Child conductor m | p | D_3/R | sigma |
| --- | --- | --- | --- |
| 2 | 32 | 0.0044787139665195055... | 0.911516282729934... |
| 2 | 64 | 0.00608846250437714... | 0.7172528489347849... |
| 4 | 32 | 0.13131597841204068... | 0.6367017127577083... |
| 4 | 64 | 0.0808008284929932... | 0.24444016162787102... |

Every displayed D_3 is strictly positive by exact rational arithmetic.
At m=4,p=64 it also exceeds 13/588. These facts refute the stated
sign and constant-margin suppliers, not H-Q2 or a uniform estimate
which uses the actual smoothing factor. The nine-gap term even
changes sign between these cells, so there is no generic alternating
height-gap cancellation rule here.

### A repaired sufficient input: smoothing of the generated field

The second inequality in (PQ5) needs no coarse-phase estimate once
sigma is sufficiently small. At p=64 consider

    [GAP H-S64: OPEN]
    sum_units (K_m F_m)^64
        <=(3/5)*sum_units F_m^64
    for every sufficiently large m.                 (PQ6)

Then T_(m+2,64)/R_(m,64)<24/25, because

    (153/98)^32*(3/5)^31 < (24/25)^32.

With a=7/8 and W_64=1-a^64-8*a^63, another rational comparison is

    9*a^64+(24/25)*W_64 <31/32.                     (PQ7)

Equations (FM11) and (PQ7) would therefore give
R_(n,64)<=C*(31/32)^(n/2). This implies a uniform positive Fourier
rate, EO and H, with exponent log(32/31)/128 available for F.
It does not close the separate density interfaces to C.
H-S64 is a sufficient actual-law estimate. Its necessity, equivalence
to EO, and strict weakness relative to H or C are not established.
It changes the moment exponent and need not establish the fixed-p=32
supplier H-Q2 itself.

The claim with all m is false: the exact m=2,p=64 value of sigma
is greater than 3/5. The exact m=4 value is less than 3/5. A full
floating unit census has sigma<3/5 for the generated fields at
m=3,...,12, with the odd completion canceling in the ratio. These
are finite tests only; the all-large-m assertion is still open.

### Positivity plus a short generated history is insufficient

The next proposed induction closure was to prove (PQ6) for fields
which are positive definite and have undergone one or two exact
generation steps. That larger class does not obey the bound.

Fix j=1 or 2. At a large initial modulus q'=3^h choose
L=floor(log_2(q')/4), and let v be the indicator of the distinct
primitive residues +/-2^e, 0<=e<L. Generate j steps by the exact
operator (FM1), starting from v, and call the resulting field x.
Its modulus is 9^j*q'. As in (FM9), for

    r=+/-2^e+l*q', sqrt(L)<=e<L, 0<=l<9^j,

the ordinary part of every phase tends uniformly to zero on the
event that the sum of the j heights is at most sqrt(L). The lift
part gives exactly F_(2j)(l). Hence x on these rows converges to
F_(2j)(l), and K x there converges to K_(2j)F_(2j)(l).

The omitted boundaries contribute o(L) in the pth-power sums.
One way to see this is to restrict the height sums to sqrt(L):
the boundary rows then number O(sqrt(L)), while the remaining tail
has probability tending to zero. On any residue the generated
field is bounded by the corresponding probability convolution of
v, since phi<=1. Summing that bound controls every other row and
justifies the norm limit. For fixed j and p this gives

    sum_units (K x)^p / sum_units x^p
       -> [sum_(l mod9^j)(K_(2j)F_(2j)(l))^p]
             /[sum_(l mod9^j)F_(2j)(l)^p]
       >= 1/[sum_(l mod9^j)F_(2j)(l)^p].            (PQ8)

The numerator's l=0 term is one. Exact p=64 calculations give

| j | All-residue moment in the denominator | Lower bound in (PQ8) |
| --- | --- | --- |
| 1 | 1.0016432823099717... | 0.9983594136365774... |
| 2 | 1.001717389743364... | 0.9982855546275342... |

Both lower bounds are exactly greater than 99/100. Thus the
one- and two-step generated classes fail the 3/5 inequality at
arbitrarily large conductors.

This also survives the positive-definite restriction. Complete v
to h(0)=1, h=epsilon*v on primitive frequencies, and zero at all
other nonzero frequencies, where epsilon=1/(4L). Its inverse
Fourier masses are at least 1/(2q'), as in (FM9). Multiplication
by phi and averaging unit dilations preserve positive definiteness.
On primitive frequencies the completed fields and their K images
are just epsilon times the fields above, so the ratios are unchanged.
These are genuine short generated histories of full-support
probability laws. They do not start from the original F_0=1 at
modulus one. That missing global boundary condition is exactly
what the counterexamples leave available to H-S64.

No assertion about every finite history length is needed or proved
by this two-history calculation. Increasing the history length is
a possible different theorem; it has no supplied invariant or
uniform estimate here.

### Testing the actual boundary near the coherent power family

The short-history counterexample raised a specific concern: could
the actual boundary itself create increasingly flat power profiles,
defeating an estimate based on their smoothing? A separate first test
followed the actual recursion on 2^e through conductor 3^1024.

For each even n, it evaluates F_n(2^e) on a fixed integer window of
exponents by

    F_n(2^e)=sum_(b>=2)p(b)*phi(2^(e-b)/3^n)
                                      *F_(n-2)(2^(e-b)).

Zero extension at the lower end e=-4096 discards only paths whose
total height crosses that end. For a starting e>=0, the omitted
probability is at most

    2^n*(3/4)^(e+4096),                             (PQ9)

by Markov's inequality and E[(4/3)^b]=4. This controls the path
truncation, not the floating arithmetic. The implementation uses
cyclic modular phases and two causal geometric filters, so it does
not replace inverse powers with ordinary division after the binary
exponent becomes negative.

The diagnostic selects powers with
0<=e<=ceil(n*log_2(3))+16, a small part of all primitive frequencies.
Their observed 64th-moment smoothing ratios at n=128,256,512,1024
are approximately 0.221,0.224,0.214,0.212. At n=1024 the largest
value in this window is about 1.34145e-6 at e=1620. No asymptotic
inference is made. This test does not find the anticipated flattening
on that family, but it gives no bound on the moment carried by all
other primitive frequencies. A window ratio is not sigma in (PQ6).



## Evidence and exact remaining gap

The [exact evidence](evidence/_index.md) reconstructs rational probability
laws and cyclic resolvents. It checks conductors one through four, the full
32-branch expansion, the failed sign and constant-margin estimates, and the
rational conditional-rate comparisons. Infinite coherent-family limits and
the base-five obstruction are proved above, not inferred from a census.
The optional floating diagnostics reproduce the stated finite observations;
their arithmetic is uncertified and no global bound is inferred from them.

The attempted sign and constant-margin closures fail on actual fields.
Paying all height gaps absolutely yields the different sufficient input
(PQ6), which requires the full boundary generation. Positive definiteness,
one or two generation steps, and the tested power window do not supply that
input. No estimate on the moment carried by all other primitive frequencies
is established. A proof needs a quantitative property of the full generated
law, or a different supplier. This is an exact open link, not a claim of
nonmixing or a resolution of a Collatz pillar.
